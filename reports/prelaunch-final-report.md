# 上线前搜索引擎 SEO/GEO/AEO 基础设施终版验收报告 (V6.0)

- **报告生成日期：** 2026-12-16
- **前置审计继承：** 已完整继承 [Preventive_SEO_Audit_Report.md](./Preventive_SEO_Audit_Report.md)（含只读基线与授权后 `FIND-001` 至 `FIND-008` 二次回归清零结果），未覆盖或重写任何既有合格正文与品牌母数据。
- **阶段结论：** **`local-pass` / `awaiting-deployment`**（全部本地技术基础设施、双环境索引开关、逐页 SEO 审计、浏览器渲染与静态产物已通过验收；因权限边界未执行部署及外部站长提交，线上生产响应与平台收录状态诚实标记为 `NOT_RUN` / 待人工操作）。

---

## 【网站】基础架构与主域名基线

- **中文品牌 / 正式主域：** `clash订阅软件` / `https://clashverger.homes/`（来源：项目 V41.0 总控配置及 [config.mts](../docs/.vitepress/config.mts) `SITE_URL`）。
- **技术栈与构建命令：** `VitePress 1.6.4` + `Vue 3.5` + `TypeScript 5.7` + `Pagefind 1.3.0 (zh Extended)`；包管理器 `npm`；构建命令 `npm run build`（自动串联 `prebuild.mjs` → `vitepress build docs` → `search:build` → `postbuild.mjs`）；静态输出目录 [docs/.vitepress/dist/](../docs/.vitepress/dist/)。
- **目标托管配置：**
  - **Cloudflare Pages：** `.node-version` 锁定 `22`、`package.json` `engines >= 20`、[docs/public/_headers](../docs/public/_headers) 覆盖 `/robots.txt`、`/sitemap.xml`、`/rss.xml`、`/llms.txt`、`/data-summary.json`、`/_pagefind/*`（含 `.wasm`）、`/assets/*`、`images/*`。
  - **Apache 静态托管：** 已提供 [deploy/apache/clashverger.homes.conf](../deploy/apache/clashverger.homes.conf)（已修正 `<VirtualHost>` 重写规则避免双斜杠拼接）与 [deploy/apache/.htaccess](../deploy/apache/.htaccess)（含双斜杠折叠与目录尾斜杠重写），且在 `postbuild.mjs` 自动复制到构建产物根目录 `dist/.htaccess`。

---

## 【URL】规范路径、双环境隔离与历史资产保护

- **规范路径体系：** 统一使用 `https://clashverger.homes/` 目录尾斜杠格式（根目录 `/`、实体页 `/brands/<slug>/`、`/clients/<slug>/`、错误页 `/404.html`），共 `153` 个静态 HTML 页面（`151` 页可索引 + `/404.html`、` /search/` 设 `noindex, nofollow`）。
- **双环境索引切换校验（已实测）：**
  - **预览封锁态（`INDEXABLE=false`）：** `dist/robots.txt` 输出 `Disallow: /`、`dist/sitemap.xml` 为空 `<urlset>`、`153` 份构建 HTML 均输出 `noindex, nofollow`、`dist/_headers` 附加 `X-Robots-Tag: noindex, nofollow`，同时保持追踪源文件 `docs/public/robots.txt` 与 `_headers` 不被污染，且 Pagefind 全文搜索索引（`151` 页 / `65,484` 词）保持可用。
  - **生产候选态（`INDEXABLE` 默认非 `'false'`）：** `dist/robots.txt` 输出 `Allow: /` + Sitemap 声明，`dist/_headers` 无 `noindex` 拦截，`151` 个规范页输出 `index, follow`。

---

## 【SEO Head】Meta、Canonical、OG 与 Schema 结构化数据

- [audit-prelaunch-seo.mjs](../scripts/audit-prelaunch-seo.mjs) 逐页检验全站 `153` 份 HTML 输出结果写入 [prelaunch-seo-validation.json](./prelaunch-seo-validation.json)：
  - `<title>` 唯一且非空、`description` 准确、`html[lang="zh-CN"]`、`viewport` 声明、`151` 个规范页 Canonical 精确自引用 `https://clashverger.homes/...`（`urlFailCount: 0`）。
  - `og:type`、`og:title`、`og:url`、`og:image`（`https://clashverger.homes/og-cover.png`，`1200×630`）与 `twitter:card` 由静态 SSR 构建直出。
  - JSON-LD：`WebSite`、`Organization`、`BreadcrumbList`、`TechArticle`/`WebPage`、`SoftwareApplication` 及 `937` 条 `FAQPage` 问题与页面可见 `<h3>` 100% 一致，`0` 例虚假 `AggregateRating` 或 `Review`。
  - 浏览器实测 `/nonexistent-probe-v2/` 返回状态码 `404` 并呈现唯一 `<h1>404 — 页面未找到</h1>`。

---

## 【Sitemap】XML 网站地图、HTML 地图与 RSS

- **XML Sitemap：** `dist/sitemap.xml` 包含 **`151`** 条真实规范 HTTPS URL（含按 Frontmatter 输出的逐页真实 `lastmod`），严格排除 `/404.html` 与 `/search/`。
- **HTML 网站地图与 RSS：** `/sitemap/` 页面按全站栏目分组呈现可点击静态链接；`dist/rss.xml` 包含 `30` 条规范绝对 URL 更新记录。

---

## 【Robots/抓取】抓取控制与多爬虫兼容状态

- **本地 Robots 验证：** 生产候选态 `dist/robots.txt` 内容为 `User-agent: *` / `Allow: /` / `Sitemap: https://clashverger.homes/sitemap.xml`；未屏蔽 CSS、JS、字体、图片及 Pagefind 静态资源。
- **线上爬虫验证（Googlebot / bingbot / Baiduspider / yisouspider）：** `NOT_RUN` — 本机尚未部署公网 CDN 与域名 DNS，真线上状态与 WAF/Cloudflare 规则须待上线后以实测及站长平台日志为准。

---

## 【内容】分级正文保护与实体数据回归

- 全站核心构建正文总计 **`485,040`** 汉字（其中光速云旗舰评测 **`9,863`** 汉字，详见证 [site-content-depth-audit.csv](./site-content-depth-audit.csv)），`100%` 非 404 页面正文在禁用 JavaScript 时可直接阅读（最低抽样 `/about/` 为 `1,136` 汉字，光速云达 `10,642` 汉字）。
- [audit-content.mjs](../scripts/audit-content.mjs) 核验：`0` 未解析 `**`、`0` 重复 `<h2>`、`0` 裸 URL 贴中文标点、`0` 前台表格内部英文枚举泄漏、`0` 本地路径 `/Users/` 泄露；[test-calculators.mjs](../scripts/test-calculators.mjs) 验证缺失流量保持 `null`、四档光速云实付与年付折算口径无混同。

---

## 【内链】站内图、孤立页与关键词归属

- **BFS 点击深度验证：** 从首页 `/` 出发遍历全站 `21,367` 条有效内部 `href` 与 `#anchor` 锚点，**孤立页 (`orphanUrlCount`) = `0`**，最大点击深度 **`maxClickDepth = 2`**（所有 `151` 个规范页均在 2 次点击内可达，死链与失效锚点均为 `0`）。
- **关键词台账对齐：** [keyword-url-map.csv](../keyword-url-map.csv) 共 `2,676` 条规范映射，`0` 重复词条、`0` 失效目标路由。
- **推广合规：** 全站 `91` 处已知商业推广锚点 `100%` 具备 `target="_blank" rel="nofollow sponsored noopener"` 及邻近佣金披露提示，中立技术/故障版块 `0` 商业跳转植入。

---

## 【构建】命令执行、产物清单与分块体积

| 检查脚本 | 运行命令 | 结果 | 关键产出/度量 |
|---|---|---|---|
| 类型检查 | `npm run check` | **PASS** | `vue-tsc` + `tsc` `0` 错误 |
| 预览隔离态构建 | `INDEXABLE=false npm run build` | **PASS** | `Disallow: /` + 空 Sitemap + `X-Robots-Tag: noindex` + Pagefind 完好 |
| 生产候选态构建 | `npm run build` | **PASS** | `5.97s` 完成、`0` Chunk 体积告警、最大 JS 块 `285 KB`（`data-resources`） |
| 数据边界单测 | `npm run test` | **PASS** | 全部计算与 `null` 边界通过 |
| 技术 SEO 审计 | `npm run audit` | **PASS** | `issueCount: 0`（含 `rel`、标题层级、关键词守卫） |
| 正文规范审计 | `npm run audit:content` | **PASS** | `issueCount: 0` |
| 上线前逐页 V6.0 | `npm run audit:prelaunch` | **PASS** | `153/153` URL 校验通过、输出 [prelaunch-seo-validation.json](./prelaunch-seo-validation.json) |
| 浏览器全端验收 | `npm run test:browser` | **PASS** | `320px–1920px` 全 10 视口 `0` 溢出、`0` 报错、Pagefind / 图片 / 404 全通 |
| IndexNow 安全演练 | `npm run indexnow:dry` | **PASS** | 队列 `151/151`，无网络外发 |

---

## 【搜索平台】Google / Bing / 百度 / 神马准备度

- 已实现零占位符环境变量构建钩子（Meta + 文件验证 + IndexNow 密钥文件自动写入 `dist/`）及增量 diff 队列版 [scripts/indexnow.mjs](../scripts/indexnow.mjs)。
- **线上平台验证与提交状态：** `NOT_RUN` — 待完成部署后按 [search-platform-setup.md](./search-platform-setup.md) 手工操作。

---

## 【发布门槛】分环境验收判定

| 阶段 | 状态 | 判定说明 |
|---|---|---|
| 本地开发 / 预览预览态 (`INDEXABLE=false`) | **PASS** | 构建、Pagefind 搜索与防收录隔离全部实测通过 |
| 本地生产候选态 (`INDEXABLE=true` 默认) | **PASS** | 四重验收 A/B/C/D 全部 `PASS`，V2.0 审计 `FIND-001..FIND-008` 归零 |
| 生产线上 HTTP 与 CDN 验证 | **`NOT_RUN`** | 需等待用户授权正式部署至 Apache / Cloudflare Pages |
| 搜索引擎站长验证与提交 | **`NOT_RUN`** | 需完成线上验收后由用户提供站长凭据或在平台后台提交 |

---

## 【需要用户人工完成】上线前与上线后实操步骤

1. **确认并执行部署授权：** 选择使用 Cloudflare Pages（连接仓库根目录，构建 `npm run build`，输出 `docs/.vitepress/dist`）或将 `docs/.vitepress/dist/` 全量上传至 Apache 虚拟主机并加载 `deploy/apache/clashverger.homes.conf`（需启用 `rewrite`、`headers`、`expires`、`deflate`、`ssl`）。
2. **域名与 HTTPS 重定向配置：** 确认 `clashverger.homes` 与 `www.clashverger.homes` DNS 解析指向目标平台，并启用 HTTPS 与 `www` → 根域 `301` 跳转。
3. **上线后只读响应复核：** 执行 [search-platform-setup.md](./search-platform-setup.md) 第三节 `curl -I` 命令，确认首页、`robots.txt`、`sitemap.xml`、真实 `404` 及 `_pagefind/` 均返回正确状态码与 `Content-Type`。
4. **站长所有权验证与站点地图提交：** 将各平台获取的真实 token 配入对应环境变量重新构建，完成 Google Search Console / Bing Webmaster Tools / 百度搜索资源平台 / 神马验证并提交 `https://clashverger.homes/sitemap.xml`（及按需使用增量 IndexNow 提交）。
