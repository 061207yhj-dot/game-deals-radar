# -*- coding: utf-8 -*-
"""HTML, CSS, and client-side JS assets for Game Deals Radar static site."""

STYLE_CSS = r"""
:root {
  --bg-canvas: #0b0e13;
  --bg-surface: #121720;
  --bg-elevated: #18202c;
  --bg-subtle: #0f131b;
  --border-subtle: #202a38;
  --border-strong: #2e3d52;
  --text-primary: #ebf0f7;
  --text-secondary: #98a7bc;
  --text-muted: #6e7f96;
  --accent-lime: #9af24b;
  --accent-lime-ink: #091402;
  --accent-lime-tint: rgba(154, 242, 75, 0.12);
  --accent-blue: #58b4ff;
  --accent-blue-ink: #041322;
  --accent-blue-tint: rgba(88, 180, 255, 0.13);
  --accent-amber: #ffc44d;
  --accent-amber-tint: rgba(255, 196, 77, 0.13);
  --shadow-card: 0 10px 28px -10px rgba(3, 6, 12, 0.72);
  --shadow-hover: 0 18px 38px -12px rgba(2, 5, 10, 0.88);
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
  --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);
  color-scheme: dark;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

::selection {
  background: var(--accent-lime);
  color: var(--accent-lime-ink);
}

html {
  background: var(--bg-canvas);
  color: var(--text-primary);
  font-family: "HarmonyOS Sans SC", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", system-ui, -apple-system, sans-serif;
  font-size: 16px;
  line-height: 1.55;
  scrollbar-color: var(--border-strong) var(--bg-canvas);
  -webkit-font-smoothing: antialiased;
}

body {
  min-height: 100vh;
  background-color: var(--bg-canvas);
  background-image: radial-gradient(ellipse 80% 420px at 50% -120px, rgba(88, 180, 255, 0.09), transparent 70%);
}

a {
  color: inherit;
  text-decoration: none;
  text-underline-offset: 0.22em;
}

a:focus-visible,
button:focus-visible,
input:focus-visible,
select:focus-visible {
  outline: 2px solid var(--accent-lime);
  outline-offset: 2px;
}

.tabular {
  font-variant-numeric: tabular-nums;
}

.container {
  max-width: 1220px;
  margin: 0 auto;
  padding: 0 20px;
}

/* Topbar */
.topbar {
  position: sticky;
  top: 0;
  z-index: 40;
  background: rgba(11, 14, 19, 0.88);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border-subtle);
}

.topbar-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  min-height: 62px;
  flex-wrap: wrap;
  padding: 10px 0;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-weight: 700;
  font-size: 1.08rem;
  letter-spacing: -0.01em;
}

.brand-mark {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background: var(--accent-lime);
  color: var(--accent-lime-ink);
}

.nav-links {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}

.nav-link {
  padding: 6px 12px;
  border-radius: var(--radius-sm);
  color: var(--text-secondary);
  font-size: 0.92rem;
  font-weight: 500;
  transition: background-color 0.2s var(--ease-out-expo), color 0.2s var(--ease-out-expo);
}

.nav-link:hover,
.nav-link.active {
  background: var(--bg-elevated);
  color: var(--text-primary);
}

.topbar-actions {
  display: flex;
  align-items: center;
  gap: 10px;
}

.update-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 0.82rem;
  color: var(--text-secondary);
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  padding: 5px 10px;
  border-radius: 999px;
}

.live-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--accent-lime);
}

.btn-copy-digest {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-strong);
  background: var(--bg-elevated);
  color: var(--text-primary);
  font-size: 0.84rem;
  font-weight: 600;
  cursor: pointer;
  font-family: inherit;
  transition: background-color 0.2s var(--ease-out-expo), border-color 0.2s var(--ease-out-expo);
}

.btn-copy-digest:hover {
  background: #212c3d;
  border-color: var(--accent-blue);
}

/* Header Intro */
.page-intro {
  padding: 34px 0 22px;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 20px;
  flex-wrap: wrap;
}

.page-intro h1 {
  font-size: clamp(1.6rem, 2.8vw, 2.25rem);
  line-height: 1.2;
  letter-spacing: -0.025em;
  font-weight: 800;
  max-width: 26ch;
}

.page-intro p {
  margin-top: 8px;
  color: var(--text-secondary);
  font-size: 0.96rem;
  max-width: 66ch;
}

/* Utility / Netdisk Banner */
.pack-strip {
  margin-bottom: 26px;
  padding: 14px 18px;
  border-radius: var(--radius-md);
  background: var(--bg-surface);
  border: 1px solid var(--border-strong);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
}

.pack-strip-main {
  display: flex;
  align-items: center;
  gap: 14px;
  min-width: 240px;
  flex: 1;
}

.pack-icon {
  flex-shrink: 0;
  width: 38px;
  height: 38px;
  border-radius: 9px;
  background: var(--accent-blue-tint);
  color: var(--accent-blue);
  display: flex;
  align-items: center;
  justify-content: center;
}

.pack-text strong {
  display: block;
  font-size: 0.95rem;
  color: var(--text-primary);
}

.pack-text span {
  display: block;
  font-size: 0.84rem;
  color: var(--text-secondary);
  margin-top: 2px;
}

/* Section Heading */
.section-block {
  margin-top: 36px;
}

.section-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 16px;
  flex-wrap: wrap;
}

.section-head h2 {
  font-size: 1.32rem;
  font-weight: 750;
  letter-spacing: -0.015em;
  display: inline-flex;
  align-items: center;
  gap: 9px;
}

.section-sub {
  font-size: 0.88rem;
  color: var(--text-secondary);
}

/* Epic Free Spotlight Grid */
.epic-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 18px;
}

.epic-card {
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: var(--shadow-card);
  display: flex;
  flex-direction: column;
  transition: transform 0.32s var(--ease-out-expo), box-shadow 0.32s var(--ease-out-expo), border-color 0.32s var(--ease-out-expo);
}

.epic-card:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-hover);
  border-color: var(--border-strong);
}

.epic-thumb-wrap {
  position: relative;
  aspect-ratio: 16 / 9;
  background: var(--bg-subtle);
  overflow: hidden;
}

.epic-thumb-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.45s var(--ease-out-expo);
}

.epic-card:hover .epic-thumb-wrap img {
  transform: scale(1.03);
}

.status-tag {
  position: absolute;
  top: 12px;
  left: 12px;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 11px;
  border-radius: var(--radius-sm);
  font-size: 0.8rem;
  font-weight: 700;
  letter-spacing: 0.01em;
}

.status-tag.free-now {
  background: var(--accent-lime);
  color: var(--accent-lime-ink);
}

.status-tag.upcoming {
  background: rgba(15, 19, 27, 0.9);
  color: var(--accent-amber);
  border: 1px solid rgba(255, 196, 77, 0.4);
}

.epic-body {
  padding: 18px;
  display: flex;
  flex-direction: column;
  flex: 1;
  gap: 10px;
}

.epic-title-row {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 12px;
}

.epic-title {
  font-size: 1.15rem;
  font-weight: 700;
  line-height: 1.3;
}

.epic-price-badge {
  flex-shrink: 0;
  font-weight: 800;
  font-size: 1.02rem;
  color: var(--accent-lime);
}

.epic-desc {
  font-size: 0.88rem;
  color: var(--text-secondary);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.epic-meta {
  margin-top: auto;
  padding-top: 12px;
  border-top: 1px solid var(--border-subtle);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
}

.countdown-text {
  font-size: 0.83rem;
  color: var(--text-secondary);
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

/* Buttons */
.btn-primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 8px 15px;
  border-radius: var(--radius-sm);
  background: var(--accent-lime);
  color: var(--accent-lime-ink);
  font-weight: 700;
  font-size: 0.87rem;
  border: none;
  cursor: pointer;
  transition: filter 0.2s var(--ease-out-expo);
}

.btn-primary:hover {
  filter: brightness(1.08);
}

.btn-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 7px 12px;
  border-radius: var(--radius-sm);
  background: var(--bg-elevated);
  color: var(--text-primary);
  border: 1px solid var(--border-strong);
  font-weight: 600;
  font-size: 0.84rem;
  cursor: pointer;
  transition: background-color 0.2s var(--ease-out-expo), border-color 0.2s var(--ease-out-expo);
}

.btn-secondary:hover {
  background: #222e40;
  border-color: var(--accent-blue);
}

.btn-affiliate {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 5px;
  padding: 7px 12px;
  border-radius: var(--radius-sm);
  background: var(--accent-blue-tint);
  color: var(--accent-blue);
  border: 1px solid rgba(88, 180, 255, 0.34);
  font-weight: 650;
  font-size: 0.83rem;
  transition: background-color 0.2s var(--ease-out-expo), border-color 0.2s var(--ease-out-expo);
}

.btn-affiliate:hover {
  background: rgba(88, 180, 255, 0.22);
  border-color: var(--accent-blue);
}

/* Accelerator Helper Banner */
.accel-bar {
  margin-top: 16px;
  padding: 13px 16px;
  border-radius: var(--radius-md);
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  flex-wrap: wrap;
}

.accel-info {
  display: flex;
  align-items: center;
  gap: 11px;
  font-size: 0.88rem;
  color: var(--text-secondary);
}

.accel-info strong {
  color: var(--text-primary);
}

.promo-chip {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  border-radius: var(--radius-sm);
  background: var(--accent-amber-tint);
  color: var(--accent-amber);
  border: 1px solid rgba(255, 196, 77, 0.35);
  font-size: 0.82rem;
  font-weight: 650;
  cursor: pointer;
  font-family: inherit;
}

/* Filter Toolbar */
.filter-bar {
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 13px 15px;
  margin-bottom: 18px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
}

.filter-pills {
  display: flex;
  align-items: center;
  gap: 7px;
  flex-wrap: wrap;
}

.filter-pill {
  padding: 6px 12px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-subtle);
  background: var(--bg-subtle);
  color: var(--text-secondary);
  font-size: 0.84rem;
  font-weight: 600;
  cursor: pointer;
  font-family: inherit;
  transition: all 0.18s var(--ease-out-expo);
}

.filter-pill:hover {
  color: var(--text-primary);
  border-color: var(--border-strong);
}

.filter-pill.active {
  background: var(--accent-lime-tint);
  color: var(--accent-lime);
  border-color: rgba(154, 242, 75, 0.45);
}

.filter-controls {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
  flex: 1;
  justify-content: flex-end;
  min-width: 240px;
}

.search-box {
  position: relative;
  flex: 1;
  max-width: 260px;
  min-width: 180px;
}

.search-box svg {
  position: absolute;
  left: 10px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
  pointer-events: none;
}

.search-input {
  width: 100%;
  padding: 7px 10px 7px 33px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-strong);
  background: var(--bg-subtle);
  color: var(--text-primary);
  font-size: 0.86rem;
  font-family: inherit;
}

.search-input::placeholder {
  color: var(--text-muted);
}

.sort-select {
  padding: 7px 10px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-strong);
  background: var(--bg-subtle);
  color: var(--text-primary);
  font-size: 0.85rem;
  font-family: inherit;
  cursor: pointer;
}

/* Steam Deals Grid */
.steam-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(282px, 1fr));
  gap: 16px;
}

.deal-card {
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: var(--shadow-card);
  transition: transform 0.28s var(--ease-out-expo), border-color 0.28s var(--ease-out-expo), box-shadow 0.28s var(--ease-out-expo);
}

.deal-card:hover {
  transform: translateY(-3px);
  border-color: var(--border-strong);
  box-shadow: var(--shadow-hover);
}

.deal-banner {
  position: relative;
  aspect-ratio: 460 / 215;
  background: var(--bg-subtle);
  overflow: hidden;
}

.deal-banner img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.4s var(--ease-out-expo);
}

.deal-card:hover .deal-banner img {
  transform: scale(1.035);
}

.discount-badge {
  position: absolute;
  top: 10px;
  right: 10px;
  background: var(--accent-lime);
  color: var(--accent-lime-ink);
  font-weight: 800;
  font-size: 0.85rem;
  padding: 3px 8px;
  border-radius: 5px;
}

.deal-content {
  padding: 14px 15px 15px;
  display: flex;
  flex-direction: column;
  flex: 1;
  gap: 10px;
}

.deal-title {
  font-size: 1rem;
  font-weight: 700;
  line-height: 1.35;
  display: -webkit-box;
  -webkit-line-clamp: 1;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.deal-meta-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-size: 0.81rem;
  color: var(--text-secondary);
}

.review-chip {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 2px 7px;
  border-radius: 4px;
  background: var(--bg-elevated);
  color: var(--text-secondary);
  font-weight: 500;
}

.review-chip.acclaimed {
  color: var(--accent-lime);
  background: var(--accent-lime-tint);
}

.review-chip.positive {
  color: var(--accent-blue);
  background: var(--accent-blue-tint);
}

.price-action-row {
  margin-top: auto;
  padding-top: 11px;
  border-top: 1px solid var(--border-subtle);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

.price-stack {
  display: flex;
  align-items: baseline;
  gap: 7px;
}

.price-final {
  font-size: 1.16rem;
  font-weight: 800;
  color: var(--accent-lime);
}

.price-orig {
  font-size: 0.8rem;
  color: var(--text-muted);
  text-decoration: line-through;
}

.card-actions {
  display: flex;
  align-items: center;
  gap: 6px;
}

/* Cross-platform Giveaways List */
.giveaway-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(270px, 1fr));
  gap: 14px;
}

.giveaway-card {
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 13px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  transition: border-color 0.22s var(--ease-out-expo);
}

.giveaway-card:hover {
  border-color: var(--border-strong);
}

.giveaway-top {
  display: flex;
  gap: 12px;
  align-items: center;
}

.giveaway-top img {
  width: 92px;
  height: 54px;
  object-fit: cover;
  border-radius: 6px;
  flex-shrink: 0;
  background: var(--bg-subtle);
}

.giveaway-title {
  font-size: 0.92rem;
  font-weight: 650;
  line-height: 1.35;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.giveaway-foot {
  margin-top: auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.8rem;
  color: var(--text-secondary);
}

/* Gear Strip */
.gear-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 14px;
}

.gear-card {
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.gear-card h3 {
  font-size: 0.98rem;
  font-weight: 700;
}

.gear-card p {
  font-size: 0.85rem;
  color: var(--text-secondary);
}

.gear-foot {
  margin-top: auto;
  padding-top: 10px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.empty-filter-state {
  display: none;
  padding: 38px 20px;
  text-align: center;
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  color: var(--text-secondary);
}

/* Footer */
.site-footer {
  margin-top: 56px;
  padding: 28px 0 40px;
  border-top: 1px solid var(--border-subtle);
  color: var(--text-muted);
  font-size: 0.84rem;
}

.footer-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
}

.footer-links {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
}

.footer-links a:hover {
  color: var(--text-secondary);
}

.toast {
  position: fixed;
  bottom: 22px;
  right: 22px;
  z-index: 90;
  padding: 11px 16px;
  border-radius: var(--radius-sm);
  background: var(--accent-lime);
  color: var(--accent-lime-ink);
  font-weight: 700;
  font-size: 0.88rem;
  box-shadow: var(--shadow-hover);
  transform: translateY(16px);
  opacity: 0;
  pointer-events: none;
  transition: transform 0.25s var(--ease-out-expo), opacity 0.25s var(--ease-out-expo);
}

.toast.visible {
  transform: translateY(0);
  opacity: 1;
}

@media (max-width: 680px) {
  .page-intro {
    padding: 22px 0 16px;
  }
  .filter-controls {
    justify-content: stretch;
  }
  .search-box {
    max-width: none;
  }
}
"""

APP_JS = r"""
(function () {
  function showToast(msg) {
    var toast = document.getElementById('toast');
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add('visible');
    clearTimeout(window.__toastTimer);
    window.__toastTimer = setTimeout(function () {
      toast.classList.remove('visible');
    }, 2600);
  }

  // Live countdown for Epic freebies
  function updateCountdowns() {
    var nodes = document.querySelectorAll('[data-countdown-iso]');
    var now = Date.now();
    nodes.forEach(function (el) {
      var iso = el.getAttribute('data-countdown-iso');
      var prefix = el.getAttribute('data-countdown-prefix') || '截止剩余';
      if (!iso) return;
      var target = Date.parse(iso);
      if (isNaN(target)) return;
      var diff = target - now;
      if (diff <= 0) {
        el.textContent = '本轮活动已切换，等待下次定时刷新';
        return;
      }
      var days = Math.floor(diff / 86400000);
      var hours = Math.floor((diff % 86400000) / 3600000);
      var mins = Math.floor((diff % 3600000) / 60000);
      var parts = [];
      if (days > 0) parts.push(days + '天');
      parts.push(String(hours).padStart(2, '0') + '小时');
      parts.push(String(mins).padStart(2, '0') + '分');
      el.textContent = prefix + ' ' + parts.join(' ');
    });
  }
  updateCountdowns();
  setInterval(updateCountdowns, 30000);

  // Promo code copy
  document.querySelectorAll('[data-copy-code]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var code = btn.getAttribute('data-copy-code');
      if (!code) return;
      navigator.clipboard.writeText(code).then(function () {
        showToast('已复制加速口令：' + code);
      });
    });
  });

  // One-click daily digest copy for groups / Xiaohongshu / Tieba
  var digestBtn = document.getElementById('copy-digest-btn');
  if (digestBtn) {
    digestBtn.addEventListener('click', function () {
      var text = window.__DAILY_DIGEST_TEXT || '';
      if (!text) return;
      var full = text.replace('__SITE_URL__', window.location.href);
      navigator.clipboard.writeText(full).then(function () {
        showToast('今日喜加一与史低简报已复制，可直接发群或发帖！');
      });
    });
  }

  // Filtering and sorting on Steam Deals grid
  var grid = document.getElementById('steam-deals-grid');
  if (!grid) return;
  var cards = Array.prototype.slice.call(grid.querySelectorAll('.deal-card'));
  var emptyState = document.getElementById('empty-filter-state');
  var pills = document.querySelectorAll('[data-filter]');
  var searchInput = document.getElementById('deal-search');
  var sortSelect = document.getElementById('deal-sort');

  var currentFilter = 'all';
  var currentQuery = '';

  function applyFilterAndSort() {
    var visibleCount = 0;
    cards.forEach(function (card) {
      var title = (card.getAttribute('data-title') || '').toLowerCase();
      var pct = parseInt(card.getAttribute('data-discount') || '0', 10);
      var price = parseFloat(card.getAttribute('data-price') || '9999');
      var rating = parseInt(card.getAttribute('data-rating') || '0', 10);

      var matchFilter = true;
      if (currentFilter === 'deep') matchFilter = pct >= 75;
      else if (currentFilter === 'under20') matchFilter = price <= 20;
      else if (currentFilter === 'under50') matchFilter = price <= 50;
      else if (currentFilter === 'acclaimed') matchFilter = rating >= 92;

      var matchQuery = !currentQuery || title.indexOf(currentQuery) !== -1;
      if (matchFilter && matchQuery) {
        card.style.display = '';
        visibleCount++;
      } else {
        card.style.display = 'none';
      }
    });

    if (sortSelect) {
      var mode = sortSelect.value;
      var sorted = cards.slice().sort(function (a, b) {
        if (mode === 'discount') {
          return parseInt(b.getAttribute('data-discount'), 10) - parseInt(a.getAttribute('data-discount'), 10);
        }
        if (mode === 'price_asc') {
          return parseFloat(a.getAttribute('data-price')) - parseFloat(b.getAttribute('data-price'));
        }
        if (mode === 'rating') {
          return parseInt(b.getAttribute('data-rating'), 10) - parseInt(a.getAttribute('data-rating'), 10);
        }
        return parseInt(a.getAttribute('data-rank'), 10) - parseInt(b.getAttribute('data-rank'), 10);
      });
      sorted.forEach(function (c) { grid.appendChild(c); });
    }

    if (emptyState) {
      emptyState.style.display = visibleCount === 0 ? 'block' : 'none';
    }
  }

  pills.forEach(function (pill) {
    pill.addEventListener('click', function () {
      pills.forEach(function (p) { p.classList.remove('active'); });
      pill.classList.add('active');
      currentFilter = pill.getAttribute('data-filter') || 'all';
      applyFilterAndSort();
    });
  });

  if (searchInput) {
    searchInput.addEventListener('input', function (e) {
      currentQuery = (e.target.value || '').trim().toLowerCase();
      applyFilterAndSort();
    });
  }

  if (sortSelect) {
    sortSelect.addEventListener('change', applyFilterAndSort);
  }
})();
"""

# Authored 1.75px stroke SVG icons (consistent stroke/weight, zero emoji)
ICONS = {
    "radar": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 12 18.2 5.8"/><circle cx="12" cy="12" r="2.5"/></svg>',
    "gift": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5C10 3 12 8 12 8s2-5 4.5-5a2.5 2.5 0 0 1 0 5"/></svg>',
    "tag": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12.586 2.586A2 2 0 0 0 11.172 2H4a2 2 0 0 0-2 2v7.172a2 2 0 0 0 .586 1.414l8.704 8.704a2.426 2.426 0 0 0 3.42 0l6.58-6.58a2.426 2.426 0 0 0 0-3.42z"/><circle cx="7.5" cy="7.5" r="1.2"/></svg>',
    "clock": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "search": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "copy": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>',
    "arrow": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg>',
    "box": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/></svg>',
    "bolt": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 3 14h8l-1 8 10-12h-8l1-8z"/></svg>',
    "key": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="7.5" cy="15.5" r="4.5"/><path d="m21 2-9.6 9.6"/><path d="m15.5 7.5 3 3L22 7l-3-3"/></svg>',
}

FEED_XSL = r"""<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="html" encoding="UTF-8" indent="yes"/>
  <xsl:template match="/">
    <html lang="zh-CN">
      <head>
        <meta charset="UTF-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
        <title><xsl:value-of select="/rss/channel/title"/> - RSS 订阅源</title>
        <style>
          body { margin: 0; background: #0b0e13; color: #ebf0f7; font-family: "HarmonyOS Sans SC", "PingFang SC", "Microsoft YaHei", system-ui, sans-serif; line-height: 1.6; }
          .wrap { max-width: 880px; margin: 0 auto; padding: 36px 20px 60px; }
          .banner { background: #121720; border: 1px solid #2e3d52; border-radius: 12px; padding: 20px 22px; margin-bottom: 24px; }
          .banner h1 { margin: 0 0 8px; font-size: 1.45rem; }
          .banner p { margin: 0 0 14px; color: #98a7bc; font-size: 0.92rem; }
          .actions { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
          .btn { display: inline-block; padding: 8px 14px; border-radius: 7px; font-size: 0.86rem; font-weight: 700; text-decoration: none; cursor: pointer; border: none; font-family: inherit; }
          .btn-primary { background: #9af24b; color: #091402; }
          .btn-ghost { background: #18202c; color: #ebf0f7; border: 1px solid #2e3d52; }
          .feed-url { font-family: ui-monospace, Consolas, monospace; font-size: 0.82rem; color: #58b4ff; background: #0f131b; border: 1px solid #202a38; padding: 6px 10px; border-radius: 6px; word-break: break-all; }
          .list { display: flex; flex-direction: column; gap: 12px; }
          .item { background: #121720; border: 1px solid #202a38; border-radius: 10px; padding: 15px 18px; }
          .item h2 { margin: 0 0 6px; font-size: 1.02rem; }
          .item h2 a { color: #ebf0f7; text-decoration: none; }
          .item h2 a:hover { color: #9af24b; }
          .item p { margin: 0; color: #98a7bc; font-size: 0.88rem; }
          .meta { margin-top: 8px; font-size: 0.78rem; color: #6e7f96; }
        </style>
      </head>
      <body>
        <div class="wrap">
          <div class="banner">
            <h1><xsl:value-of select="/rss/channel/title"/></h1>
            <p>这是标准 RSS 2.0 订阅源（不是乱码，也不会影响阅读器抓取）。你可以把当前网址复制到 Follow、Feedly、Inoreader 或微信/QQ 机器人里，实现每天自动推送免费喜加一。</p>
            <div class="actions">
              <a class="btn btn-primary" href="./index.html">返回网站首页</a>
              <button class="btn btn-ghost" type="button" id="copy-rss-btn">复制本页 RSS 订阅地址</button>
              <span class="feed-url"><xsl:value-of select="/rss/channel/link"/>feed.xml</span>
            </div>
          </div>
          <div class="list">
            <xsl:for-each select="/rss/channel/item">
              <article class="item">
                <h2>
                  <a target="_blank" rel="noopener">
                    <xsl:attribute name="href"><xsl:value-of select="link"/></xsl:attribute>
                    <xsl:value-of select="title"/>
                  </a>
                </h2>
                <p><xsl:value-of select="description"/></p>
                <div class="meta">同步时间：<xsl:value-of select="pubDate"/></div>
              </article>
            </xsl:for-each>
          </div>
        </div>
        <script>
          (function () {
            var btn = document.getElementById('copy-rss-btn');
            if (!btn) return;
            btn.addEventListener('click', function () {
              navigator.clipboard.writeText(window.location.href).then(function () {
                btn.textContent = '已复制 RSS 地址';
              });
            });
          })();
        </script>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
"""

SITEMAP_XSL = r"""<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  xmlns:sm="http://www.sitemaps.org/schemas/sitemap/0.9">
  <xsl:output method="html" encoding="UTF-8" indent="yes"/>
  <xsl:template match="/">
    <html lang="zh-CN">
      <head>
        <meta charset="UTF-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
        <title>网站站点地图 (Sitemap) - 喜加一与史低雷达</title>
        <style>
          body { margin: 0; background: #0b0e13; color: #ebf0f7; font-family: "HarmonyOS Sans SC", "PingFang SC", "Microsoft YaHei", system-ui, sans-serif; line-height: 1.6; }
          .wrap { max-width: 880px; margin: 0 auto; padding: 36px 20px 60px; }
          .banner { background: #121720; border: 1px solid #2e3d52; border-radius: 12px; padding: 20px 22px; margin-bottom: 22px; }
          .banner h1 { margin: 0 0 8px; font-size: 1.4rem; }
          .banner p { margin: 0 0 14px; color: #98a7bc; font-size: 0.92rem; }
          .btn { display: inline-block; padding: 8px 14px; border-radius: 7px; font-size: 0.86rem; font-weight: 700; text-decoration: none; background: #9af24b; color: #091402; }
          table { width: 100%; border-collapse: collapse; background: #121720; border: 1px solid #202a38; border-radius: 10px; overflow: hidden; }
          th, td { text-align: left; padding: 12px 14px; border-bottom: 1px solid #202a38; font-size: 0.9rem; }
          th { background: #18202c; color: #98a7bc; font-weight: 600; }
          td a { color: #58b4ff; text-decoration: none; word-break: break-all; }
          td a:hover { text-decoration: underline; }
          .num { font-variant-numeric: tabular-nums; color: #9af24b; font-weight: 600; }
        </style>
      </head>
      <body>
        <div class="wrap">
          <div class="banner">
            <h1>站点地图 (XML Sitemap)</h1>
            <p>本文件供必应（Bing）、Google 等搜索引擎爬虫自动发现和收录全站页面。当前共收录 <strong class="num"><xsl:value-of select="count(sm:urlset/sm:url)"/></strong> 个核心入口。</p>
            <a class="btn" href="./index.html">返回网站首页</a>
          </div>
          <table>
            <thead>
              <tr>
                <th>页面地址 (URL)</th>
                <th>更新频率</th>
                <th>权重</th>
                <th>最后同步日期</th>
              </tr>
            </thead>
            <tbody>
              <xsl:for-each select="sm:urlset/sm:url">
                <tr>
                  <td>
                    <a>
                      <xsl:attribute name="href"><xsl:value-of select="sm:loc"/></xsl:attribute>
                      <xsl:value-of select="sm:loc"/>
                    </a>
                  </td>
                  <td><xsl:value-of select="sm:changefreq"/></td>
                  <td class="num"><xsl:value-of select="sm:priority"/></td>
                  <td class="num"><xsl:value-of select="sm:lastmod"/></td>
                </tr>
              </xsl:for-each>
            </tbody>
          </table>
        </div>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
"""
