#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zero-dependency Static Site Generator for Epic Freebies & Steam CN Deals Radar.
Runs via GitHub Actions cron twice daily and deploys static SEO HTML to GitHub Pages.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "scripts"))
from templates import APP_JS, FEED_XSL, ICONS, SITEMAP_XSL, STYLE_CSS  # noqa: E402

CONFIG_PATH = ROOT_DIR / "affiliate.config.json"
SNAPSHOT_PATH = ROOT_DIR / "data" / "snapshot.json"
DIST_DIR = ROOT_DIR / "dist"

BEIJING_TZ = dt.timezone(dt.timedelta(hours=8))
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def http_get_json(url: str, timeout: int = 15):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json,text/plain,*/*",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def resolve_base_url(cfg: dict) -> str:
    explicit = (cfg.get("site", {}).get("base_url") or "").strip().rstrip("/")
    if explicit:
        return explicit
    repo_env = os.environ.get("GITHUB_REPOSITORY", "").strip()
    if "/" in repo_env:
        owner, repo = repo_env.split("/", 1)
        if repo.lower() == f"{owner.lower()}.github.io":
            return f"https://{owner}.github.io"
        return f"https://{owner}.github.io/{repo}"
    return ""


def resolve_epic_url(el: dict) -> str:
    slug = (el.get("productSlug") or "").strip()
    if slug:
        slug = slug[:-5] if slug.endswith("/home") else slug
        return f"https://store.epicgames.com/zh-CN/p/{slug}"
    for field in ("offerMappings", "mappings"):
        mappings = el.get(field) or el.get("catalogNs", {}).get(field) or []
        if mappings and isinstance(mappings, list):
            ps = (mappings[0].get("pageSlug") or "").strip()
            if ps:
                ps = ps[:-5] if ps.endswith("/home") else ps
                return f"https://store.epicgames.com/zh-CN/p/{ps}"
    url_slug = (el.get("urlSlug") or "").strip()
    if url_slug and not url_slug.startswith("holidaysale-mystery"):
        return f"https://store.epicgames.com/zh-CN/p/{url_slug}"
    return "https://store.epicgames.com/zh-CN/free-games"


def pick_epic_image(el: dict) -> str:
    preferred = (
        "OfferImageWide",
        "DieselStoreFrontWide",
        "Featured",
        "Thumbnail",
        "OfferImageTall",
        "VaultClosed",
    )
    by_type = {}
    fallback = ""
    for img in el.get("keyImages") or []:
        u = (img.get("url") or "").strip()
        if not u:
            continue
        if not fallback:
            fallback = u
        by_type.setdefault(img.get("type", ""), u)
    for t in preferred:
        if t in by_type:
            return by_type[t]
    return fallback


def fmt_beijing_time(iso_str: str) -> str:
    if not iso_str:
        return ""
    try:
        parsed = dt.datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        bj = parsed.astimezone(BEIJING_TZ)
        return bj.strftime("%m月%d日 %H:%M")
    except ValueError:
        return iso_str[:16]


def fetch_epic_free_games() -> dict:
    url = (
        "https://store-site-backend-static-ipv4.ak.epicgames.com/"
        "freeGamesPromotions?locale=zh-CN&country=CN&allowCountries=CN"
    )
    payload = http_get_json(url)
    elements = (
        payload.get("data", {})
        .get("Catalog", {})
        .get("searchStore", {})
        .get("elements", [])
    )
    active, upcoming = [], []
    for el in elements:
        promos = el.get("promotions")
        if not promos:
            continue
        title = (el.get("title") or "").strip()
        if not title:
            continue
        desc = (el.get("description") or "Epic 官方限时免费喜加一游戏，入库后永久保留。").strip()
        image = pick_epic_image(el)
        store_url = resolve_epic_url(el)
        orig_fmt = (
            el.get("price", {})
            .get("totalPrice", {})
            .get("fmtPrice", {})
            .get("originalPrice")
            or ""
        )

        # Active 100% off offers (discountPercentage == 0 in Epic schema means free)
        active_groups = promos.get("promotionalOffers") or []
        found_active = False
        for grp in active_groups:
            for offer in grp.get("promotionalOffers") or []:
                pct = offer.get("discountSetting", {}).get("discountPercentage")
                if pct == 0:
                    end_iso = offer.get("endDate") or ""
                    active.append(
                        {
                            "title": title,
                            "description": desc,
                            "image": image,
                            "url": store_url,
                            "original_price": orig_fmt if orig_fmt != "0" else "限时白嫖",
                            "start_iso": offer.get("startDate") or "",
                            "end_iso": end_iso,
                            "end_bj": fmt_beijing_time(end_iso),
                            "status": "active",
                        }
                    )
                    found_active = True
                    break
            if found_active:
                break

        if found_active:
            continue

        upcoming_groups = promos.get("upcomingPromotionalOffers") or []
        for grp in upcoming_groups:
            for offer in grp.get("promotionalOffers") or []:
                pct = offer.get("discountSetting", {}).get("discountPercentage")
                if pct == 0:
                    start_iso = offer.get("startDate") or ""
                    end_iso = offer.get("endDate") or ""
                    upcoming.append(
                        {
                            "title": title,
                            "description": desc,
                            "image": image,
                            "url": store_url,
                            "original_price": orig_fmt if orig_fmt != "0" else "即将免费",
                            "start_iso": start_iso,
                            "start_bj": fmt_beijing_time(start_iso),
                            "end_iso": end_iso,
                            "end_bj": fmt_beijing_time(end_iso),
                            "status": "upcoming",
                        }
                    )
                    break

    return {"active": active, "upcoming": upcoming}


def parse_steam_search_html(results_html: str, start_rank: int = 1) -> list[dict]:
    deals = []
    anchor_blocks = re.findall(
        r'<a href="([^"]+)"[^>]*class="search_result_row[^"]*"[^>]*>(.*?)</a>',
        results_html,
        flags=re.DOTALL,
    )
    for idx, (href, inner) in enumerate(anchor_blocks):
        appid_m = re.search(r"/app/(\d+)", href)
        if not appid_m:
            continue
        appid = appid_m.group(1)
        title_m = re.search(r'<span class="title">([^<]+)</span>', inner)
        if not title_m:
            continue
        title = html.unescape(title_m.group(1)).strip()

        disc_m = re.search(r'data-discount="(\d+)"', inner)
        discount_pct = int(disc_m.group(1)) if disc_m else 0
        if discount_pct <= 0:
            continue

        price_final_m = re.search(r'data-price-final="(\d+)"', inner)
        final_cents = int(price_final_m.group(1)) if price_final_m else 0
        final_yuan = round(final_cents / 100.0, 2)

        orig_txt_m = re.search(
            r'<div class="discount_original_price">([^<]+)</div>', inner
        )
        final_txt_m = re.search(
            r'<div class="discount_final_price">([^<]+)</div>', inner
        )
        orig_fmt = html.unescape(orig_txt_m.group(1)).strip() if orig_txt_m else ""
        final_fmt = (
            html.unescape(final_txt_m.group(1)).strip()
            if final_txt_m
            else f"¥{final_yuan:.2f}"
        )

        review_label = "热门特惠"
        review_pct = 0
        review_count = ""
        tip_m = re.search(r'data-tooltip-html="([^"]+)"', inner)
        if tip_m:
            tip_raw = html.unescape(tip_m.group(1))
            parts = tip_raw.split("<br>")
            if parts:
                review_label = parts[0].strip()
            pct_m = re.search(r"(\d+)%\s*为好评", tip_raw)
            if pct_m:
                review_pct = int(pct_m.group(1))
            cnt_m = re.search(r"([\d,]+)\s*篇用户评测", tip_raw)
            if cnt_m:
                review_count = cnt_m.group(1)

        rel_m = re.search(
            r'<div class="search_released[^"]*">([^<]*)</div>', inner
        )
        released = html.unescape(rel_m.group(1)).strip() if rel_m else ""

        deals.append(
            {
                "appid": appid,
                "rank": start_rank + idx,
                "title": title,
                "discount_pct": discount_pct,
                "original_price_fmt": orig_fmt,
                "final_price_fmt": final_fmt,
                "final_price_yuan": final_yuan,
                "review_label": review_label,
                "review_pct": review_pct,
                "review_count": review_count,
                "released": released,
                "image": f"https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/{appid}/header.jpg",
                "fallback_image": f"https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/{appid}/capsule_616x353.jpg",
                "url": f"https://store.steampowered.com/app/{appid}/",
                "steamdb_url": f"https://steamdb.info/app/{appid}/",
            }
        )
    return deals


def fetch_steam_cn_deals() -> list[dict]:
    seen: dict[str, dict] = {}
    for page_idx, start in enumerate((0, 35)):
        url = (
            "https://store.steampowered.com/search/results/"
            f"?query=&start={start}&count=35&specials=1&filter=topsellers"
            "&infinite=1&cc=cn&l=schinese"
        )
        try:
            data = http_get_json(url)
            parsed = parse_steam_search_html(
                data.get("results_html", ""), start_rank=page_idx * 35 + 1
            )
            for item in parsed:
                if item["appid"] not in seen:
                    seen[item["appid"]] = item
        except Exception as exc:
            print(f"[WARN] Steam search page start={start} failed: {exc}")

    # Secondary official fallback/enrichment from featuredcategories
    try:
        cat_data = http_get_json(
            "https://store.steampowered.com/api/featuredcategories?cc=cn&l=schinese"
        )
        for idx, sp in enumerate(cat_data.get("specials", {}).get("items", [])):
            appid = str(sp.get("id") or "")
            pct = int(sp.get("discount_percent") or 0)
            if not appid or pct <= 0 or appid in seen:
                continue
            final_yuan = round(int(sp.get("final_price") or 0) / 100.0, 2)
            orig_yuan = round(int(sp.get("original_price") or 0) / 100.0, 2)
            seen[appid] = {
                "appid": appid,
                "rank": 100 + idx,
                "title": sp.get("name") or f"Steam App {appid}",
                "discount_pct": pct,
                "original_price_fmt": f"¥{orig_yuan:.2f}",
                "final_price_fmt": f"¥{final_yuan:.2f}",
                "final_price_yuan": final_yuan,
                "review_label": "官方精选特惠",
                "review_pct": 85,
                "review_count": "",
                "released": "",
                "image": sp.get("header_image")
                or f"https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/{appid}/header.jpg",
                "fallback_image": sp.get("large_capsule_image") or "",
                "url": f"https://store.steampowered.com/app/{appid}/",
                "steamdb_url": f"https://steamdb.info/app/{appid}/",
            }
    except Exception as exc:
        print(f"[WARN] Steam featuredcategories fallback warning: {exc}")

    return list(seen.values())[:54]


def fetch_cross_platform_giveaways() -> list[dict]:
    url = "https://www.gamerpower.com/api/giveaways?type=game"
    raw = http_get_json(url)
    if not isinstance(raw, list):
        return []
    items = []
    for g in raw[:12]:
        if (g.get("status") or "").lower() != "active":
            continue
        items.append(
            {
                "title": (g.get("title") or "").replace(" Giveaway", "").strip(),
                "worth": (g.get("worth") or "免费").strip(),
                "platforms": (g.get("platforms") or "PC").strip(),
                "image": (g.get("thumbnail") or g.get("image") or "").strip(),
                "url": (g.get("open_giveaway_url") or g.get("gamerpower_url") or "").strip(),
                "end_date": (g.get("end_date") or "").strip()[:10],
                "users": int(g.get("users") or 0),
            }
        )
    return items[:8]


def load_with_snapshot_fallback() -> tuple[dict, list[dict], list[dict]]:
    old_snap = {}
    if SNAPSHOT_PATH.exists():
        try:
            old_snap = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
        except Exception:
            old_snap = {}

    try:
        epic = fetch_epic_free_games()
        if not epic["active"] and not epic["upcoming"]:
            raise RuntimeError("Empty Epic free games response")
    except Exception as exc:
        print(f"[WARN] Epic fetch issue, falling back to snapshot: {exc}")
        epic = old_snap.get("epic") or {"active": [], "upcoming": []}

    try:
        steam = fetch_steam_cn_deals()
        if not steam:
            raise RuntimeError("Empty Steam deals response")
    except Exception as exc:
        print(f"[WARN] Steam fetch issue, falling back to snapshot: {exc}")
        steam = old_snap.get("steam") or []

    try:
        giveaways = fetch_cross_platform_giveaways()
    except Exception as exc:
        print(f"[WARN] GamerPower fetch issue, falling back to snapshot: {exc}")
        giveaways = old_snap.get("giveaways") or []

    SNAPSHOT_PATH.parent.mkdir(parents=True, exist_ok=True)
    SNAPSHOT_PATH.write_text(
        json.dumps(
            {
                "updated_at": dt.datetime.now(BEIJING_TZ).isoformat(),
                "epic": epic,
                "steam": steam,
                "giveaways": giveaways,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    return epic, steam, giveaways


def esc(val: object) -> str:
    return html.escape(str(val or ""), quote=True)


def build_key_affiliate_url(cfg: dict, game_title: str) -> tuple[str, str, bool]:
    ks = cfg.get("key_store_affiliate") or {}
    tpl = (ks.get("url_template") or "").strip()
    if ks.get("enabled") and tpl:
        label = (ks.get("button_label") or "搜低价激活码").strip()
        encoded = urllib.parse.quote(game_title)
        target = tpl.replace("{query}", encoded) if "{query}" in tpl else tpl
        return target, label, True
    return "", "", False


def build_daily_digest_text(epic: dict, steam: list[dict], updated_bj: str) -> str:
    lines = [f"【{updated_bj[:10]} 今日喜加一 & Steam国区骨折速报】"]
    if epic.get("active"):
        names = " / ".join(g["title"] for g in epic["active"])
        end_hint = epic["active"][0].get("end_bj") or ""
        lines.append(f"Epic 限时免费白嫖：{names}（截止：{end_hint}）")
    if epic.get("upcoming"):
        up_names = " / ".join(g["title"] for g in epic["upcoming"])
        lines.append(f"下轮免费预告：{up_names}")
    if steam:
        lines.append("Steam 国区今日热门好价：")
        for s in steam[:5]:
            lines.append(
                f"• {s['title']}：-{s['discount_pct']}% → {s['final_price_fmt']}（原价 {s['original_price_fmt']} · {s['review_label']}）"
            )
    lines.append("实时完整榜单与直达领取入口：__SITE_URL__")
    return "\n".join(lines)


def render_epic_section(epic: dict, cfg: dict) -> str:
    cards_html = []
    for item in epic.get("active", []):
        end_iso = esc(item.get("end_iso"))
        end_bj = esc(item.get("end_bj"))
        cards_html.append(
            f"""
            <article class="epic-card">
              <a class="epic-thumb-wrap" href="{esc(item['url'])}" target="_blank" rel="noopener">
                <img src="{esc(item['image'])}" alt="{esc(item['title'])}" loading="eager">
                <span class="status-tag free-now">正在免费喜加一</span>
              </a>
              <div class="epic-body">
                <div class="epic-title-row">
                  <h3 class="epic-title"><a href="{esc(item['url'])}" target="_blank" rel="noopener">{esc(item['title'])}</a></h3>
                  <span class="epic-price-badge tabular">¥0 免费入库</span>
                </div>
                <p class="epic-desc">{esc(item['description'])}</p>
                <div class="epic-meta">
                  <span class="countdown-text tabular">{ICONS['clock']}<span data-countdown-iso="{end_iso}" data-countdown-prefix="截止剩余">截止于 {end_bj}</span></span>
                  <a class="btn-primary" href="{esc(item['url'])}" target="_blank" rel="noopener">直达白嫖领取 {ICONS['arrow']}</a>
                </div>
              </div>
            </article>
            """
        )

    for item in epic.get("upcoming", []):
        start_iso = esc(item.get("start_iso"))
        start_bj = esc(item.get("start_bj"))
        cards_html.append(
            f"""
            <article class="epic-card">
              <a class="epic-thumb-wrap" href="{esc(item['url'])}" target="_blank" rel="noopener">
                <img src="{esc(item['image'])}" alt="{esc(item['title'])}" loading="lazy">
                <span class="status-tag upcoming">下轮免费预告</span>
              </a>
              <div class="epic-body">
                <div class="epic-title-row">
                  <h3 class="epic-title"><a href="{esc(item['url'])}" target="_blank" rel="noopener">{esc(item['title'])}</a></h3>
                  <span class="epic-price-badge tabular" style="color:var(--accent-amber)">即将开领</span>
                </div>
                <p class="epic-desc">{esc(item['description'])}</p>
                <div class="epic-meta">
                  <span class="countdown-text tabular">{ICONS['clock']}<span data-countdown-iso="{start_iso}" data-countdown-prefix="距离开领">{start_bj} 开启免费</span></span>
                  <a class="btn-secondary" href="{esc(item['url'])}" target="_blank" rel="noopener">查看商店页 {ICONS['arrow']}</a>
                </div>
              </div>
            </article>
            """
        )

    if not cards_html:
        cards_html.append(
            '<div class="pack-strip"><span>当前暂无进行中的 Epic 免费活动，下次定时任务将自动同步最新喜加一。</span></div>'
        )

    acc = cfg.get("accelerator_affiliate") or {}
    accel_html = ""
    if acc.get("enabled") and (acc.get("url") or "").strip():
        code = (acc.get("promo_code") or "").strip()
        code_btn = (
            f'<button type="button" class="promo-chip" data-copy-code="{esc(code)}">{ICONS["copy"]} 口令：{esc(code)}（点击复制）</button>'
            if code
            else ""
        )
        accel_html = f"""
        <div class="accel-bar">
          <div class="accel-info">
            {ICONS['bolt']}
            <div><strong>{esc(acc.get('headline'))}</strong> <span>{esc(acc.get('subtext'))}</span></div>
          </div>
          <div class="card-actions">
            {code_btn}
            <a class="btn-affiliate" href="{esc(acc.get('url'))}" target="_blank" rel="noopener sponsored">{esc(acc.get('button_label') or '免费领加速时长')} {ICONS['arrow']}</a>
          </div>
        </div>
        """

    return f"""
    <section class="section-block" id="epic-free">
      <div class="section-head">
        <h2>{ICONS['gift']} Epic 官方限时喜加一</h2>
        <span class="section-sub">入库即永久拥有 · 倒计时实时同步</span>
      </div>
      <div class="epic-grid">
        {''.join(cards_html)}
      </div>
      {accel_html}
    </section>
    """


def render_steam_section(steam: list[dict], cfg: dict) -> str:
    cards = []
    for s in steam:
        rating_pct = int(s.get("review_pct") or 0)
        chip_cls = (
            "acclaimed"
            if rating_pct >= 92
            else ("positive" if rating_pct >= 80 else "")
        )
        rating_txt = s.get("review_label") or "热销特惠"
        if rating_pct > 0:
            rating_txt = f"{rating_txt} · {rating_pct}%"

        aff_url, aff_label, has_aff = build_key_affiliate_url(cfg, s["title"])
        if has_aff:
            secondary_btn = f'<a class="btn-affiliate" href="{esc(aff_url)}" target="_blank" rel="noopener sponsored">{ICONS["key"]} {esc(aff_label)}</a>'
        else:
            secondary_btn = f'<a class="btn-secondary" href="{esc(s["steamdb_url"])}" target="_blank" rel="noopener" title="查看历史最低价曲线">查史低</a>'

        fallback_attr = (
            f"this.onerror=null;this.src='{esc(s['fallback_image'])}';"
            if s.get("fallback_image")
            else ""
        )
        cards.append(
            f"""
            <article class="deal-card"
              data-title="{esc(s['title'])}"
              data-discount="{int(s['discount_pct'])}"
              data-price="{float(s['final_price_yuan'])}"
              data-rating="{rating_pct}"
              data-rank="{int(s['rank'])}">
              <a class="deal-banner" href="{esc(s['url'])}" target="_blank" rel="noopener">
                <img src="{esc(s['image'])}" alt="{esc(s['title'])}" loading="lazy" onerror="{fallback_attr}">
                <span class="discount-badge tabular">-{int(s['discount_pct'])}%</span>
              </a>
              <div class="deal-content">
                <h3 class="deal-title"><a href="{esc(s['url'])}" target="_blank" rel="noopener">{esc(s['title'])}</a></h3>
                <div class="deal-meta-row">
                  <span class="review-chip {chip_cls} tabular">{esc(rating_txt)}</span>
                  <span class="tabular">{esc(s.get('released') or '')}</span>
                </div>
                <div class="price-action-row">
                  <div class="price-stack tabular">
                    <span class="price-final">{esc(s['final_price_fmt'])}</span>
                    <span class="price-orig">{esc(s['original_price_fmt'])}</span>
                  </div>
                  <div class="card-actions">
                    {secondary_btn}
                    <a class="btn-secondary" href="{esc(s['url'])}" target="_blank" rel="noopener">Steam {ICONS['arrow']}</a>
                  </div>
                </div>
              </div>
            </article>
            """
        )

    return f"""
    <section class="section-block" id="steam-deals">
      <div class="section-head">
        <h2>{ICONS['tag']} Steam 国区热销特惠与骨折榜</h2>
        <span class="section-sub tabular">共聚合 {len(steam)} 款国区人民币实时特惠大作</span>
      </div>
      <div class="filter-bar">
        <div class="filter-pills" role="tablist" aria-label="折扣筛选">
          <button type="button" class="filter-pill active" data-filter="all">全部热销特惠</button>
          <button type="button" class="filter-pill" data-filter="deep">骨折神作 (-75%以上)</button>
          <button type="button" class="filter-pill" data-filter="under20">奶茶价 (¥20内)</button>
          <button type="button" class="filter-pill" data-filter="under50">¥50内必入</button>
          <button type="button" class="filter-pill" data-filter="acclaimed">好评如潮 (92%+)</button>
        </div>
        <div class="filter-controls">
          <div class="search-box">
            {ICONS['search']}
            <input type="search" id="deal-search" class="search-input" placeholder="搜游戏名，如：双人成行 / 博德之门">
          </div>
          <select id="deal-sort" class="sort-select" aria-label="排序方式">
            <option value="rank">按国区热销度</option>
            <option value="discount">按折扣力度最大</option>
            <option value="price_asc">按折后价从低到高</option>
            <option value="rating">按好评率从高到低</option>
          </select>
        </div>
      </div>
      <div class="steam-grid" id="steam-deals-grid">
        {''.join(cards)}
      </div>
      <div class="empty-filter-state" id="empty-filter-state">
        没有匹配当前筛选条件的游戏，试试切换上方筛选标签或清空搜索词。
      </div>
    </section>
    """


def render_giveaways_section(giveaways: list[dict]) -> str:
    if not giveaways:
        return ""
    cards = []
    for g in giveaways:
        cards.append(
            f"""
            <article class="giveaway-card">
              <div class="giveaway-top">
                <img src="{esc(g['image'])}" alt="{esc(g['title'])}" loading="lazy">
                <h3 class="giveaway-title"><a href="{esc(g['url'])}" target="_blank" rel="noopener">{esc(g['title'])}</a></h3>
              </div>
              <div class="giveaway-foot tabular">
                <span>{esc(g['platforms'])} · 价值 {esc(g['worth'])}</span>
                <a class="btn-secondary" style="padding:4px 9px;font-size:0.78rem" href="{esc(g['url'])}" target="_blank" rel="noopener">免费领 {ICONS['arrow']}</a>
              </div>
            </article>
            """
        )
    return f"""
    <section class="section-block" id="global-giveaways">
      <div class="section-head">
        <h2>{ICONS['gift']} 全网跨平台限时白嫖补充池</h2>
        <span class="section-sub">覆盖 Steam / Epic / GOG / 独立游戏限时 100% 免费赠送</span>
      </div>
      <div class="giveaway-grid">
        {''.join(cards)}
      </div>
    </section>
    """


def render_netdisk_strip(cfg: dict) -> str:
    nd = cfg.get("netdisk_pack_affiliate") or {}
    if not (nd.get("enabled") and (nd.get("url") or "").strip()):
        return ""
    return f"""
    <div class="pack-strip">
      <div class="pack-strip-main">
        <div class="pack-icon">{ICONS['box']}</div>
        <div class="pack-text">
          <strong>{esc(nd.get('title'))}</strong>
          <span>{esc(nd.get('description'))}</span>
        </div>
      </div>
      <a class="btn-affiliate" href="{esc(nd.get('url'))}" target="_blank" rel="noopener sponsored">{esc(nd.get('button_label') or '免费高速下载')} {ICONS['arrow']}</a>
    </div>
    """


def render_gear_section(cfg: dict) -> str:
    hw = cfg.get("hardware_gear_deals") or {}
    if not hw.get("enabled"):
        return ""
    valid_items = [
        it for it in (hw.get("items") or []) if (it.get("url") or "").strip()
    ]
    if not valid_items:
        return ""
    cards = []
    for it in valid_items:
        cards.append(
            f"""
            <article class="gear-card">
              <h3>{esc(it.get('title'))}</h3>
              <p>{esc(it.get('reason'))}</p>
              <div class="gear-foot">
                <span class="review-chip positive">{esc(it.get('price_hint'))}</span>
                <a class="btn-affiliate" href="{esc(it.get('url'))}" target="_blank" rel="noopener sponsored">查看京东好价 {ICONS['arrow']}</a>
              </div>
            </article>
            """
        )
    return f"""
    <section class="section-block">
      <div class="section-head">
        <h2>{esc(hw.get('section_title') or '高性价比游戏外设好价榜')}</h2>
        <span class="section-sub">正品自营低价直达</span>
      </div>
      <div class="gear-grid">{''.join(cards)}</div>
    </section>
    """


def build_json_ld(page_title: str, canonical: str, epic: dict, steam: list[dict]) -> str:
    elements = []
    pos = 1
    for g in epic.get("active", []):
        elements.append(
            {
                "@type": "ListItem",
                "position": pos,
                "item": {
                    "@type": "VideoGame",
                    "name": g["title"],
                    "url": g["url"],
                    "image": g["image"],
                    "offers": {
                        "@type": "Offer",
                        "price": "0",
                        "priceCurrency": "CNY",
                        "availability": "https://schema.org/InStock",
                    },
                },
            }
        )
        pos += 1
    for s in steam[:15]:
        elements.append(
            {
                "@type": "ListItem",
                "position": pos,
                "item": {
                    "@type": "VideoGame",
                    "name": s["title"],
                    "url": s["url"],
                    "image": s["image"],
                    "offers": {
                        "@type": "Offer",
                        "price": f"{s['final_price_yuan']:.2f}",
                        "priceCurrency": "CNY",
                        "availability": "https://schema.org/InStock",
                    },
                },
            }
        )
        pos += 1
    schema = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": page_title,
        "url": canonical or "",
        "numberOfItems": len(elements),
        "itemListElement": elements,
    }
    return json.dumps(schema, ensure_ascii=False)


def render_page(
    *,
    rel_root: str,
    active_nav: str,
    page_title: str,
    meta_desc: str,
    h1_text: str,
    intro_desc: str,
    canonical_url: str,
    body_sections: str,
    cfg: dict,
    updated_bj: str,
    digest_text: str,
    json_ld: str,
) -> str:
    brand = cfg.get("site", {}).get("brand_name") or "喜加一与史低雷达"
    notice = (
        cfg.get("site", {}).get("icp_or_notice")
        or "本站每日定时自动同步官方公开折扣信息。"
    )
    canonical_tag = (
        f'<link rel="canonical" href="{esc(canonical_url)}">' if canonical_url else ""
    )
    digest_js_literal = json.dumps(digest_text, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(page_title)}</title>
  <meta name="description" content="{esc(meta_desc)}">
  <meta property="og:title" content="{esc(page_title)}">
  <meta property="og:description" content="{esc(meta_desc)}">
  <meta property="og:type" content="website">
  {canonical_tag}
  <link rel="alternate" type="application/rss+xml" title="{esc(brand)} RSS" href="{rel_root}feed.xml">
  <link rel="stylesheet" href="{rel_root}assets/style.css">
  <script type="application/ld+json">{json_ld}</script>
</head>
<body>
  <header class="topbar">
    <div class="container topbar-inner">
      <a class="brand" href="{rel_root}index.html">
        <span class="brand-mark">{ICONS['radar']}</span>
        <span>{esc(brand)}</span>
      </a>
      <nav class="nav-links" aria-label="主导航">
        <a class="nav-link {'active' if active_nav == 'home' else ''}" href="{rel_root}index.html">今日总览</a>
        <a class="nav-link {'active' if active_nav == 'epic' else ''}" href="{rel_root}epic-free/index.html">Epic 喜加一</a>
        <a class="nav-link {'active' if active_nav == 'steam' else ''}" href="{rel_root}steam-low/index.html">Steam 骨折榜</a>
      </nav>
      <div class="topbar-actions">
        <span class="update-pill tabular"><span class="live-dot"></span>更新于 {esc(updated_bj)}</span>
        <button type="button" class="btn-copy-digest" id="copy-digest-btn" title="一键复制今日喜加一与骨折速报发群或发帖">
          {ICONS['copy']} 复制今日速报
        </button>
      </div>
    </div>
  </header>

  <main class="container">
    <div class="page-intro">
      <div>
        <h1>{esc(h1_text)}</h1>
        <p>{esc(intro_desc)}</p>
      </div>
    </div>

    {render_netdisk_strip(cfg)}
    {body_sections}
    {render_gear_section(cfg)}
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <p>{esc(notice)}</p>
      <div class="footer-links">
        <a href="{rel_root}index.html">今日折扣总览</a>
        <a href="{rel_root}epic-free/index.html">Epic 免费游戏</a>
        <a href="{rel_root}steam-low/index.html">Steam 史低榜单</a>
        <a href="{rel_root}feed.xml">RSS 订阅</a>
        <a href="{rel_root}sitemap.xml">Sitemap</a>
      </div>
    </div>
  </footer>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>
  <script>window.__DAILY_DIGEST_TEXT = {digest_js_literal};</script>
  <script src="{rel_root}assets/app.js"></script>
</body>
</html>
"""


def write_seo_files(base_url: str, now_bj: dt.datetime, epic: dict, steam: list[dict]) -> None:
    today_str = now_bj.strftime("%Y-%m-%d")
    root_prefix = base_url if base_url else "https://example.github.io/game-deals-radar"

    urls = [
        (f"{root_prefix}/", "1.0", "daily"),
        (f"{root_prefix}/epic-free/", "0.9", "daily"),
        (f"{root_prefix}/steam-low/", "0.9", "daily"),
    ]
    sitemap_items = "\n".join(
        f"  <url><loc>{esc(u)}</loc><lastmod>{today_str}</lastmod><changefreq>{freq}</changefreq><priority>{prio}</priority></url>"
        for u, prio, freq in urls
    )
    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<?xml-stylesheet type="text/xsl" href="assets/sitemap.xsl"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{sitemap_items}
</urlset>
"""
    (DIST_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")
    (DIST_DIR / "assets" / "sitemap.xsl").write_text(SITEMAP_XSL.strip(), encoding="utf-8")

    robots_txt = f"User-agent: *\nAllow: /\nSitemap: {root_prefix}/sitemap.xml\n"
    (DIST_DIR / "robots.txt").write_text(robots_txt, encoding="utf-8")

    rss_items = []
    pub_rfc = now_bj.strftime("%a, %d %b %Y %H:%M:%S +0800")
    for g in epic.get("active", []):
        rss_items.append(
            f"""    <item>
      <title>[Epic 免费喜加一] {esc(g['title'])}</title>
      <link>{esc(g['url'])}</link>
      <guid isPermaLink="false">epic-{esc(g['title'])}-{today_str}</guid>
      <pubDate>{pub_rfc}</pubDate>
      <description>{esc(g['description'])}</description>
    </item>"""
        )
    for s in steam[:15]:
        rss_items.append(
            f"""    <item>
      <title>[Steam -{s['discount_pct']}%] {esc(s['title'])} 折后 {esc(s['final_price_fmt'])}</title>
      <link>{esc(s['url'])}</link>
      <guid isPermaLink="false">steam-{s['appid']}-{s['final_price_yuan']}</guid>
      <pubDate>{pub_rfc}</pubDate>
      <description>原价 {esc(s['original_price_fmt'])}，当前折后 {esc(s['final_price_fmt'])}（{esc(s['review_label'])}）</description>
    </item>"""
        )
    rss_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<?xml-stylesheet type="text/xsl" href="assets/feed.xsl"?>
<rss version="2.0">
  <channel>
    <title>喜加一与史低雷达 - 每日免费游戏与 Steam 骨折速报</title>
    <link>{esc(root_prefix)}/</link>
    <description>自动追踪 Epic 免费喜加一与 Steam 国区人民币特惠榜单</description>
    <language>zh-cn</language>
    <lastBuildDate>{pub_rfc}</lastBuildDate>
{chr(10).join(rss_items)}
  </channel>
</rss>
"""
    (DIST_DIR / "feed.xml").write_text(rss_xml, encoding="utf-8")
    (DIST_DIR / "assets" / "feed.xsl").write_text(FEED_XSL.strip(), encoding="utf-8")


def main() -> None:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    base_url = resolve_base_url(cfg)
    now_bj = dt.datetime.now(BEIJING_TZ)
    updated_bj = now_bj.strftime("%Y-%m-%d %H:%M")
    date_cn = now_bj.strftime("%Y年%m月%d日")

    epic, steam, giveaways = load_with_snapshot_fallback()

    (DIST_DIR / "assets").mkdir(parents=True, exist_ok=True)
    (DIST_DIR / "data").mkdir(parents=True, exist_ok=True)
    (DIST_DIR / "epic-free").mkdir(parents=True, exist_ok=True)
    (DIST_DIR / "steam-low").mkdir(parents=True, exist_ok=True)

    (DIST_DIR / ".nojekyll").write_text("", encoding="utf-8")
    (DIST_DIR / "assets" / "style.css").write_text(STYLE_CSS.strip(), encoding="utf-8")
    (DIST_DIR / "assets" / "app.js").write_text(APP_JS.strip(), encoding="utf-8")
    (DIST_DIR / "data" / "deals.json").write_text(
        json.dumps(
            {
                "updated_at_beijing": updated_bj,
                "epic": epic,
                "steam": steam,
                "giveaways": giveaways,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    digest_text = build_daily_digest_text(epic, steam, updated_bj)
    epic_html = render_epic_section(epic, cfg)
    steam_html = render_steam_section(steam, cfg)
    give_html = render_giveaways_section(giveaways)

    active_names = "、".join(g["title"] for g in epic.get("active", [])) or "最新限免大作"
    top_steam_names = "、".join(s["title"] for s in steam[:3]) or "热门 3A 大作"

    # 1. Homepage
    home_title = f"今日喜加一免费领 ({active_names}) & Steam国区史低折扣榜 - {date_cn}更新"
    home_desc = f"{date_cn}实时同步：Epic 正在免费领 {active_names}；Steam 国区特惠含 {top_steam_names} 等 {len(steam)} 款骨折好价与直达领取入口。"
    home_canonical = f"{base_url}/" if base_url else ""
    (DIST_DIR / "index.html").write_text(
        render_page(
            rel_root="./",
            active_nav="home",
            page_title=home_title,
            meta_desc=home_desc,
            h1_text="Epic 免费喜加一 & Steam 国区骨折实时雷达",
            intro_desc=f"每日早晚两次自动抓取官方公开接口，汇总当前可永久入库的免费游戏与 Steam 国区人民币热销特惠（最新同步：{date_cn}）。",
            canonical_url=home_canonical,
            body_sections=epic_html + steam_html + give_html,
            cfg=cfg,
            updated_bj=updated_bj,
            digest_text=digest_text,
            json_ld=build_json_ld(home_title, home_canonical, epic, steam),
        ),
        encoding="utf-8",
    )

    # 2. Dedicated Epic Free SEO Page
    epic_title = f"Epic本周免费游戏喜加一领取入口 ({active_names}) & 下周免费预告 - {date_cn}"
    epic_desc = f"Epic 商城今日免费喜加一：{active_names}，入库即永久保留！同步更新下轮免费游戏预告与跨平台限时白嫖清单。"
    epic_canonical = f"{base_url}/epic-free/" if base_url else ""
    (DIST_DIR / "epic-free" / "index.html").write_text(
        render_page(
            rel_root="../",
            active_nav="epic",
            page_title=epic_title,
            meta_desc=epic_desc,
            h1_text="Epic 本周免费喜加一领取入口与下轮预告",
            intro_desc="点击直达 Epic 官方简体中文商城免费结账入库，支持跨平台 Steam / GOG 限时白嫖一并追踪。",
            canonical_url=epic_canonical,
            body_sections=epic_html + give_html,
            cfg=cfg,
            updated_bj=updated_bj,
            digest_text=digest_text,
            json_ld=build_json_ld(epic_title, epic_canonical, epic, []),
        ),
        encoding="utf-8",
    )

    # 3. Dedicated Steam Fracture Deals SEO Page
    deep_deals = [s for s in steam if s["discount_pct"] >= 50] or steam
    steam_title = f"Steam今日史低特惠与国区骨折神作推荐 ({top_steam_names}) - {date_cn}"
    steam_desc = f"汇总 Steam 国区人民币实时热销折扣：{top_steam_names} 等 {len(deep_deals)} 款好评大作支持按 20 元以下、好评如潮一键筛选。"
    steam_canonical = f"{base_url}/steam-low/" if base_url else ""
    (DIST_DIR / "steam-low" / "index.html").write_text(
        render_page(
            rel_root="../",
            active_nav="steam",
            page_title=steam_title,
            meta_desc=steam_desc,
            h1_text="Steam 国区今日骨折特惠与好评神作榜",
            intro_desc="基于 Steam 国区官方人民币实时价格与玩家好评率聚合，可按一杯奶茶价（¥20内）或 -75% 骨折力度快速筛选。",
            canonical_url=steam_canonical,
            body_sections=render_steam_section(deep_deals, cfg),
            cfg=cfg,
            updated_bj=updated_bj,
            digest_text=digest_text,
            json_ld=build_json_ld(steam_title, steam_canonical, {"active": []}, deep_deals),
        ),
        encoding="utf-8",
    )

    write_seo_files(base_url, now_bj, epic, steam)
    print(
        f"[OK] Built static site in {DIST_DIR} | "
        f"Epic active={len(epic['active'])}, upcoming={len(epic['upcoming'])}, "
        f"Steam CN deals={len(steam)}, Giveaways={len(giveaways)}"
    )


if __name__ == "__main__":
    main()
