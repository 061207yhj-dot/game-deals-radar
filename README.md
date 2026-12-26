# 喜加一与史低雷达（GitHub 全自动无人运行 + 联盟返佣站）

0 服务器成本、0 第三方 Python 依赖（纯官方标准库，跑 5 年也不会因为依赖包过期报错）、免 API Key。
上线后由 **GitHub Actions** 每天早晚（北京时间 `08:18` 与 `20:18`）自动抓取 **Epic 官方限时喜加一**、**Steam 国区人民币热销骨折榜** 与 **跨平台白嫖池**，自动编译为对搜索引擎友好的纯静态 HTML + Sitemap + RSS 并发布到 **GitHub Pages**。

---

## 一、3 分钟傻瓜上线教程（配一次，从此 100% 不用管）

### 第 1 步：在 GitHub 新建空仓库
1. 打开 [https://github.com/new](https://github.com/new)
2. `Repository name` 填 `game-deals-radar`（或任意英文名）
3. 必须选 **Public**（公开仓库可永久免费使用 GitHub Pages 和 GitHub Actions 额度）
4. **不要勾选** `Add a README file`，直接点最下方绿色按钮 **Create repository**

### 第 2 步：上传本站代码（二选一）
- **方法 A（推荐，双击脚本）**：双击本文件夹里的 `一键上传到GitHub.bat`，粘贴你刚建好的仓库地址（如 `https://github.com/你的用户名/game-deals-radar.git`）按回车即可。
- **方法 B（纯网页拖拽，无需装 Git）**：在新建好的空仓库页面点击 `uploading an existing file`，把本文件夹内除了 `dist` 以外的文件和文件夹拖进去（注意保留 `.github/workflows/deploy.yml`），点 `Commit changes`。

### 第 3 步：开启 GitHub Pages 自动发布（最关键的一步！）
1. 进入你的仓库顶部的 **Settings**（设置） → 左侧菜单点击 **Pages**
2. 在 **Build and deployment** 下方的 **Source** 下拉框中，把默认的 `Deploy from a branch` 改为 **`GitHub Actions`**
3. 点顶部 **Actions** 标签页，你会看到工作流正在自动运行（约 20 秒变绿勾）。部署完成后，你的专属网址就是：
   `https://你的GitHub用户名.github.io/game-deals-radar/`

> 从这一刻起，就算你把电脑关机去睡大觉，GitHub 云端也会每天两次自动更新全站折扣和喜加一数据。

---

## 二、如何挂上你自己的收钱返佣链接（只改 1 个文件）

你甚至不需要在本地改代码——随时在 GitHub 网页端打开仓库里的 `affiliate.config.json` 点右上角铅笔图标编辑，把 `"enabled": false` 改成 `"enabled": true` 并填入你的推广链接，点保存后 30 秒全站自动生效！

### 4 条大学生个人身份证零门槛返佣渠道（无需营业执照）：

1. **夸克网盘 / UC 网盘达人补贴（白嫖玩家也能给你赚钱，最推荐先开！）**
   - **原理**：领免费游戏的玩家未必花钱，但大多需要免费加速工具和运行库。你把合法开源免费的 `Watt Toolkit (原 Steam++)` + `DirectX/VC++运行库合集` 存进自己的夸克网盘，申请**夸克网盘官方达人推广**生成分享链接。别人每免费转存一次或注册新用户，官方自动给你结算几毛到十来块补贴！
   - **配置位置**：`affiliate.config.json` → `netdisk_pack_affiliate`，将 `"enabled"` 改为 `true`，`"url"` 填入你的夸克推广分享链接。

2. **正版激活码 / 游戏点卡搜索返佣（每张 Steam 游戏卡片自动生成推广按钮）**
   - **渠道**：手机下载 **淘宝联盟 App** 或 **京粉 App（京东联盟）**（个人实名 2 分钟开通），获取“Steam 正版激活码 / 充值卡”商品或搜索推广链接；海外也可用 **Fanatical / Humble Partner / GreenManGaming** 联盟。
   - **配置位置**：`affiliate.config.json` → `key_store_affiliate`，将 `"enabled"` 改为 `true`，`"url_template"` 填入你的推广链接（若链接支持关键词参数，用 `{query}` 代替游戏名，程序会自动为每款游戏生成专属搜索返佣链接；若填固定店铺/会场推广短链也完全支持）。

3. **游戏加速器邀请返利（精准承接“Epic 领不动 / 联机掉线”痛点）**
   - **渠道**：雷神、奇游、AK、UU 等加速器客户端内的“邀请好友返现 / 推广口令”，或各类联盟 CPS。
   - **配置位置**：`affiliate.config.json` → `accelerator_affiliate`，填入 `"promo_code"`（网页支持一键复制口令）和 `"url"`，并将 `"enabled"` 改为 `true`。

4. **京东联盟（京粉 App）学生党游戏外设带货**
   - **渠道**：在 **京粉 App** 里搜高销量百元国产霍尔手柄（如八位堂/飞智/盖世小鸡）、1TB PCIe4.0 固态硬盘、27寸 2K 电竞显示器，点“分享赚”复制你的专属京东短链。出一单固态或显示器佣金约 8～25 元。
   - **配置位置**：`affiliate.config.json` → `hardware_gear_deals`，把 3 个 `"url"` 填上并将 `"enabled"` 改为 `true`。

---

## 三、让搜索引擎自动给你送流量的 1 次性动作（免备案！）

因为国内百度对未备案域名收录较慢，而 **`github.io` 域名在必应（Bing 中国版，国内电脑浏览器默认搜索引擎主力）和 Google 拥有极高权重且完全免备案**：

1. 打开 **Bing Webmaster Tools（必应网站管理员工具）**：[https://www.bing.com/webmasters](https://www.bing.com/webmasters)
2. 添加你的网址 `https://你的用户名.github.io/game-deals-radar/`
3. 在左侧 **Sitemaps（站点地图）** 提交：
   `https://你的用户名.github.io/game-deals-radar/sitemap.xml`

提交一次即可，必应爬虫会自动每天顺着站点地图抓取你更新的“今日喜加一”和“Steam 骨折榜”长尾词。
此外，网站右上角内置了 **「复制今日速报」** 按钮——如果哪天你在宿舍闲着，点一下复制发到贴吧、小红书或游戏群，当天就能直接带一波种子玩家进站收藏！
