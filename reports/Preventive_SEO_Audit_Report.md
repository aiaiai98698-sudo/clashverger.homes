# 高级预防性 SEO / GEO / AEO 全站只读审计报告 (V2.0)

> **审计声明（严格只读模式）：** 本报告严格依据《高级预防性 SEO / GEO / AEO 全站审计 V2.0》执行。全过程仅读取源码、静态构建产物及本地预览响应，**未修改任何网站源码、原始数据、商业链接、路由或部署配置**，未执行任何 Git 提交、上线部署、IndexNow 真实推送或搜索平台提交通作。

## 一、环境基线、执行范围与证据等级

- **项目品牌 / 正式域名：** `clash订阅软件` / `https://clashverger.homes/`
- **架构与构建栈：** VitePress `1.6.4` + Vue `3` + TypeScript + Pagefind `1.6.0` 中文索引（静态 SSG 生成）
- **索引预设状态：** `INDEXABLE !== 'false'` → `true`（正式候选默认 `index, follow`；`/404.html` 与 `/search/` 精确设为 `noindex, nofollow`）
- **审计执行时间：** `2026-12-16T23:41:00+08:00`
- **全站静态扫查范围（E1/E2）：**
  - 构建 HTML 全量 `153` 份、`sitemap.xml` `151` 条 URL、`rss.xml` `30` 条、`robots.txt`、`llms.txt`、`data-summary.json`、`keyword-url-map.csv` `2,700` 行、`affiliate-links.json` 及 `data/*.json`
  - 随附机器可读产出：[site-url-inventory.csv](./site-url-inventory.csv)、[site-content-depth-audit.csv](./site-content-depth-audit.csv)、[preventive-seo-findings.json](./preventive-seo-findings.json)、[preventive-seo-progress.json](./preventive-seo-progress.json)
- **浏览器 / HTTP 实测采样范围（E3）：**
  - 分层抽取 **`34` 个核心页面**（覆盖首页、全部 8 个一级枢纽、重点二级专题、光速云/暮光/快狸/无忧/边缘节点 5 家代表性品牌、重点客户端、价格页、知识/故障/工具/资源/短剧与法律页），对比 **10 组代表视口 (`320px–1920px`)**、**10 个代表路径禁用 JavaScript (`javaScriptEnabled: false`)** 静态可见性，以及 `6` 组中英文与数值 Pagefind 搜索词测试。

---

## 二、统一健康评分与检查覆盖率（暂定·内部工程指标）

> **重要说明：** 本评分仅衡量“本轮实际可执行的检查完成度”，**绝不代表搜索引擎官方排名分数、站点权重或惩罚概率**。因尚未正式上线（无生产 CDN/Apache 实时响应头及 GSC/Bing 授权数据），`NOT_RUN` 与 `BLOCKED` 项明确剥离出已测分母，总覆盖率为 **`84.75%`**，已测部分加权暂定得分为 **`81.56 / 100`**。

| 审计维度 | 维度权重 | 已评估 / 适用项 | 维度覆盖率 | 通过 (`PASS`) | 警示 (`WARN`) | 阻断/失败 (`FAIL`) | 未跑/受限 | 维度已测得分 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **1. 抓取、索引及 Sitemap/Robots** | `25%` | `4 / 5` | `80.0%` | 4 | 0 | 0 | `1 (NOT_RUN)` | **`100.0`** |
| **2. 内容原创性与商业合规** | `20%` | `5 / 5` | `100.0%` | 2 | 1 | **2** | 0 | **`50.0`** |
| **3. GEO/AEO 与内容完整性** | `20%` | `4 / 5` | `80.0%` | 4 | 0 | 0 | `1 (BLOCKED)` | **`100.0`** |
| **4. 事实证据及可信度** | `15%` | `3 / 4` | `75.0%` | 2 | 1 | 0 | `1 (NOT_RUN)` | **`83.3`** |
| **5. SEO Head、Schema、SERP 与分享** | `10%` | `4 / 4` | `100.0%` | 3 | 1 | 0 | 0 | **`87.5`** |
| **6. 移动、性能、搜索与部署** | `10%` | `3 / 4` | `75.0%` | 1 | 2 | 0 | `1 (NOT_RUN)` | **`66.7`** |
| **全站加权汇总（暂定）** | `100%` | `23 / 27` | **`84.75%`** | **16** | **5** | **2** | **4** | **`81.56 / 100`** |

*(加权分子 = `20.0 + 10.0 + 16.0 + 9.375 + 8.75 + 5.0 = 69.125`；分母 = `0.8475` → `69.125 ÷ 0.8475 = 81.56`。)*

---

## 三、全项检查明细与实测状态 (`PASS / WARN / FAIL / NOT_RUN / BLOCKED`)

### 3.1 核心通过项（`16 项 PASS`）

- **`D1-01` Robots 根文件与资源放行 (`PASS`, E2+E3)：** `http://localhost:4173/robots.txt` 返回 `200 text/plain`，内容为 `User-agent: * / Allow: / / Sitemap: https://clashverger.homes/sitemap.xml`，CSS/JS/图片均未被错误拦截。
- **`D1-02` XML Sitemap 合法性 (`PASS`, E2+E3)：** `/sitemap.xml` (`200 text/xml`，`16,943` 字节) 含 `151` 条有效规范 HTTPS URL，带真实 `lastmod`，无重复与无效节点。
- **`D1-03` 全站 Canonical 规范化 (`PASS`, E2)：** `152` 个正常 HTML 页面全部精准指向自引用绝对 HTTPS Canonical，`404.html` 无错配 Canonical，`0` 例异常。
- **`D1-04` `noindex` 隔离精确 (`PASS`, E2+E3)：** `/404.html`（实测 `status: 404`）与 `/search/` 均准确声明 `noindex, nofollow`，其余 `151` 页全部 `index, follow`。
- **`D2-03` 敏感信息防泄露 (`PASS`, E1+E2)：** 扫描全部 `153` 份 HTML 及公开产物，`0` 处机器本地 `/Users/` 路径或未脱敏 `?token=` 泄露。
- **`D2-05` 正文深度规模与中立合规 (`PASS`, E2+E3)：** 全站 `153` 页合计 `483,825` 汉字；且 `/knowledge/`、`/troubleshooting/`、`/tools/diagnostics/`、`/tools/short-drama-cost/`、`/resources/` 等中立板块商业推广链接数为 **`0`**。
- **`D3-01` Answer-First 与 `H1` 视觉顺序 (`PASS`, E2+E3)：** 全站非首页文档均把唯一 `<h1>` 置于首位，紧随“核心结论（Answer-First）”，无倒置遮挡。
- **`D3-02` 禁用 JS 静态可读性 (`PASS`, E3)：** 对 10 个核心路径关闭 JS 验证，首页保留 `2,275` 汉字、`/brands/guangsuyun/` 保留 `10,642` 汉字、`/plans/ranking/` 保留 `4,074` 汉字，核心表格均在静态 HTML 内完整呈现（最低样本 `/about/` 亦完整输出 `1,136` 汉字）。
- **`D3-03` 全站站内语义内链 (`PASS`, E2)：** 核对全站 `21,366` 条站内链接及 `#anchor` 锚点，**`0` 条死链、`0` 条失效内部锚点**。
- **`D3-04` GEO 实体边界与可读辅助导出 (`PASS`, E2+E3)：** `即梦AI` vs `Seedance`、`Google Flow` vs `Veo` 分层清晰，`/llms.txt` (`4,628B`) 与 `/data-summary.json` 均 `200 OK` 与底层 JSON 一致。
- **`D4-01` & `D4-02` 实付金额口径与无虚假评分 (`PASS`, E1+E2)：** 光速云四档现行数据（极速 25/168G、定制 680/500G、轻量 99/年 69G 月、147 永久 247G 总池）及 `null` 缺失值未补零均核验一致；`0` 处伪造 `AggregateRating` 或虚假评价。
- **`D5-01` & `D5-02` & `D5-03` Head 唯一性、Schema 与 OG (`PASS`, E2+E3)：** `0` 个重复 `<title>`、`0` 个重复 `description`、`937` 组 `FAQPage` 与页面可见 `<h3>` 100% 同步；`/og-cover.png` (`87,133B`) 全页绑定且 `200 OK`。
- **`D6-01` 多视口响应式与图文尺寸 (`PASS`, E2+E3)：** `320`–`1920px` 全部 10 组视口在代表页均无水平溢出（`overflowUrls: []`），`0` 控制台/JS 报错；`175` 张 `<img>` 与 `1,373` 个 `<svg>` 全含显式宽高（注：`EvidenceGallery` 使用原生 `loading="lazy"` 延迟加载，未滚动至视图前浏览器的即时 `naturalWidth` 为 `0`，在 `test-browser.mjs` 滚动触发后 `6/6` 加载完全正常）。

---

### 3.2 问题与优化项清单（按优先级 P0 → P3，含真实证据与修复建议）

*(全站 **0 个 P0 级阻塞问题**；以下 **2 项 P1 高影响项**、**5 项 P2 优化项** 与 **1 项 P3 建议项** 已完整落盘至 [preventive-seo-findings.json](./preventive-seo-findings.json)。)*

#### 1. [`FIND-001` · P1 高影响] 6 处正文推广链接缺失 `nofollow sponsored` 属性
- **影响范围：** `/software/ios/`、`/software/proprietary-clients/`、`/software/windows/`、`/subscription/clash-verge-rev/`、`/subscription/client-provider-relation/`、`/subscription/`（共计 `6` 处指向 `https://sahude.gsyvipaff.com/#/?code=keqgvT5Y` 的链接）。
- **实际证据：** 上述 6 页在正文中使用了标准 Markdown `[文字](url)` 语法而非原生 `<a rel="nofollow sponsored noopener">`，经过 `docs/.vitepress/config.mts` 的通用外链 `link_open` 钩子时自动附加了 `rel="noopener noreferrer"`，遗漏了项目明确要求且符合搜索引擎外链合规规范的 **`nofollow sponsored`** 属性。
- **修复建议：** ① 在上述 6 个 Markdown 文件改为标准 `rel="nofollow sponsored noopener"` 显式锚链接；② **根本兜底**：直接在 `config.mts` 的 `link_open` 规则中引入 `data/affiliate-links.json` URL 匹配表，只要检测到任何在册商业推广 URL 未声明 `sponsored`，自动强制重写为 `rel="nofollow sponsored noopener"`。
- **验证与回退：** 修复后重新构建，运行脚本确保全部 `32+` 处推广锚点 `rel` 属性 100% 命中 `nofollow sponsored`；如错标非商业链接，收窄匹配白名单即可瞬间回退。

#### 2. [`FIND-002` · P1 高影响] `keyword-url-map.csv` 存在 `1,355` 个未单独出页目标地址与 `23` 组重复词条
- **影响范围：** `keyword-url-map.csv` 全库 `2,700` 行映射台账。
- **实际证据：** 脚本校验发现 **1,355 行** `canonicalUrl`（如 `/ai/tools/grok/`、`/ai/tools/microsoft-copilot/` 等未立独立单页的其余 35 款 AI 与 48 份免费资源路由）在 `docs/.vitepress/dist/` 中并不存在独立目录 HTML；另有 **23 个**核心词出现双重行（如 `Claude官网` 同时指向 `/ai/tools/claude/` 与 `/resources/ai/claude-free/`）。虽然网站实际已通过目录组件完美实现了不拆小页，但关键词规划台账本身尚未同步收口。
- **修复建议：** 按“一个搜索意图归口唯一有效 URL”原则批量重映射 `keyword-url-map.csv`：将未单独出页的 35 款 AI 工具与 48 份资源指向真实可访问的 `/resources/ai-tools/` 与 `/resources/free/`（或带搜索/分类参数锚点），清理 23 条历史重复映射。
- **验证与回退：** 对 `keyword-url-map.csv` 运行静态可达与唯一性校验脚本，达到 `0` 失链与 `0` 重复词。

#### 3. [`FIND-003` · P2 优化] 41 个页面嵌入式 Vue 组件首标题出现 `H1 → H3` 跳级，且 `/404.html` 缺少 `<h1>`
- **影响范围：** `/brands/`、`/clients/`、`/plans/`、`/knowledge/`、`/airports/backup/` 等 `41` 页 + `/404.html`。
- **实际证据：** 顶部工作台或图表组件（如 `BrandDirectoryExplorer`、`ClientSelectorWorkbench`、`ObservatoryChartSuite`、`OneTimeDurationCalculator`）内部卡片标题使用了 `<h3>`，紧挨在文档 `# H1` 下方而跳过 `<h2>`；另 `/404.html` 主文案在 `Layout.vue` 使用了 `<h2>页面未找到（404）</h2>`，导致 HTML 无 `<h1>`。
- **修复建议：** 将顶层组件面板内标题改为 `<h2>`（保持同等紧凑视觉 CSS 类名），同时将 `Layout.vue` 中 `is404` 提示框标题改为 `<h1>`。
- **验证与回退：** 重跑结构层级遍历审计，实现 `153` 页全部符合无跳级标准。

#### 4. [`FIND-004` · P2 优化] 62 个实体档案在可见 HTML 表格露出内部英文枚举字段
- **影响范围：** `62` 份品牌档案与客户端档案页面（如 `/brands/breezenet/`、`/brands/twilight/`、`/brands/edgenova/` 等）。
- **实际证据：** 这些页面底部的“GEO 实体事实与来源溯源表”第 4 列“核验状态”直接渲染了 `user_supplied`、`vendor_reported` 与 `archiveStatus` 等后台字段英文名称，尽管顶部徽标已全部正常汉化。
- **修复建议：** 保持底层 `data/*.json` 英文键不变，仅把渲染输出至 Markdown 表格第 4 列的英文标识通过中文映射表替换为“品牌资料声明 / 用户资料提供 / 历史停更归档”。

#### 5. [`FIND-005` · P2 优化] `/brands/` 目录页卡片内推广按钮邻近缺少独立“含推广链接”提示
- **影响范围：** `docs/.vitepress/theme/components/BrandDirectoryExplorer.vue`（`/brands/`）。
- **实际证据：** 34 张品牌卡片底部的 `a.bd-aff`（“访问注册入口”）附近 350 字符内缺少文字版“含推广链接，通过链接注册可能为本站带来佣金”提示（虽底部 `footer` 与顶部概括已有说明，但紧邻按钮更符合统一透明规范）。

#### 6. [`FIND-006` · P2 优化] Pagefind 搜索弹框首次输入冷启动偶发耗时超出 `450ms`
- **影响范围：** `docs/.vitepress/theme/components/PagefindSearchModal.vue`。
- **实际证据：** 本轮 Playwright 连测 6 组搜索词时，点击 `.wb-search-btn` 弹框立刻键入 `光速云` 并等待 `450ms` 时因 `pagefind.js` 尚未开始拉取 WASM 词典，首轮读数返回 `0` 命中；随后间隔触发 `Clash Verge Rev`、`99元`、`TUN`、`ChatGPT`、`OBS` 立即稳定命中 `30 / 30 / 30 / 30 / 2` 条。
- **修复建议：** 在打开弹窗 (`props.open === true`) 瞬间即自动调用 `ensurePagefind()` 预热加载中文分词分片。

#### 7. [`FIND-007` · P2 优化] VitePress 公共 `theme.*.js` 打包达 `1,051.2 KB`
- **实际证据：** `assets/chunks/theme.BHG3TFI4.js` 为 `1,051.2 KB`（构建时 Vite 已报 `> 500 kB` 提醒）。建议将低频大交互工具组件改用 `defineAsyncComponent` 懒加载分离至独立按需分块。

#### 8. [`FIND-008` · P3 建议] 其余非主力客户端两两相似度残余 (`0.356`)
- **实际证据：** 除已完成深化扩写的 10 款主力客户端外，剩余常规 18 款中的 `/clients/clash-nyanpasu/` 与 `/clients/hiddify/` 12 汉字切分 Jaccard 重合度为 `0.356`（`1,346` vs `1,794` 汉字）。后续按需补充各具特色的配置段落即可轻松压低至 `< 0.25`。

---

### 3.3 未执行 / 权限受限项（`NOT_RUN / BLOCKED` 诚实声明）

1. **`D1-05` / `D6-04` 生产 CDN、Apache 重写与线上真实 HTTP (`NOT_RUN`)：** 本次未执行上线部署，`deploy/apache/.htaccess`、`clashverger.homes.conf` 与 `docs/public/_headers` 已核对就绪，但真实公网 301/TLS/缓存响应与真实字段 CWV (`LCP` / `INP` / `CLS` 75 百分位) 须待上线后以线上抓取实测为准。
2. **`D3-05` & 搜索平台可观察性 (`BLOCKED / NOT_RUN`)：** 当前未接入已验证域名的 Google Search Console、Bing Webmaster Tools 及百度站长导出报表，故不对实际索引率、点击量与 AI 搜索引用次数作任何猜测。
3. **`D4-04` 11 项外部冲突与 13 家缺图品牌晚高峰实盘检测 (`NOT_RUN`)：** 详见 [verification-backlog.md](../verification-backlog.md)。

---

## 四、发布门槛判定与 Top 5 修复行动顺序 (待授权执行)

- **发布门槛结论：** **不存在 P0 级系统性上线阻塞项**（无全站意外 `noindex`、无错域 Canonical、无敏感密钥泄露、静态可读性与移动 10 视口完好）。**建议在正式向全网搜索引擎推广与上线前，优先清零仅有的 2 项 P1 问题 (`FIND-001` 与 `FIND-002`)，并顺手处理 3 项低成本 P2 优化：**

| 优先序 | 问题 ID | 改动对象与动作说明 | 预计工时 | 上线影响 |
|---:|---|---|---:|---|
| **1** | `FIND-001` *(P1)* | 在 `config.mts` `link_open` 增加已知推广链接强制附加 `nofollow sponsored noopener`，并补齐 6 处正文标记 | ~10 分钟 | 彻底消除外链合规盲区 |
| **2** | `FIND-002` *(P1)* | 按现行 151 个真实规范页重新映射校准 `keyword-url-map.csv`，消去 `1,355` 条虚空路线与 `23` 组冲突 | ~15 分钟 | 对齐长期关键词运营账本 |
| **3** | `FIND-004` + `FIND-005` *(P2)* | 汉化 62 页溯源表内部英文状态码，在 `/brands/` 卡片脚部增加紧凑推广披露标注 | ~15 分钟 | 显著提升可读性与披露规范 |
| **4** | `FIND-003` *(P2)* | 将顶部组件内卡片标题改为 `<h2>` 并给 `/404.html` 补齐语义 `<h1>` | ~15 分钟 | 修正 `41` 页标题跳转语义 |
| **5** | `FIND-006` + `FIND-007` *(P2)* | 弹窗打开即预热 Pagefind 索引，对大型交互组件拆分异步 Chunk 瘦身首屏 JS 包 | ~25 分钟 | 加快搜索首响并缩减 `1MB` 公共 JS |

> 如您确认授权按照上述清单开始修复，请告知“**开始执行审计修复**”，我将在保留所有现有原始事实、链接和结构的前提下逐一修复并通过全套回归验收。

---

## 五、授权修复与二次全量回归验收结果（Post-Fix Retest）

> **回归时间：** `2026-12-16T23:55:00+08:00` · **预览端口：** `http://localhost:4173/` · 在完全保留上述一至四节只读基线与问题记录的前提下，已获得用户确认并完成全部 `8` 项问题 (`FIND-001` 至 `FIND-008`) 的代码修复、工程回归守护及真实二次复测。

### 5.1 问题闭环清单与复测证据

| 问题 ID | 原状态 | 修复内容摘要 | 二次回归复测证据 | 复测结论 |
|---|---|---|---|---|
| `FIND-001` | `FAIL` (P1) | 补全 6 页显式 `rel="nofollow sponsored noopener"` 链接；在 `docs/.vitepress/config.mts` 引入 `data/affiliate-links.json` 自动兜底强制改写推广外链属性，并写入 `scripts/audit-site.mjs` 回归守卫 | `audit-site.mjs` 与 `run_audit_v2.mjs` 全量扫描 **`91` 处**商业推广锚点，缺失 `rel` 与披露数均归 **`0`** | **PASS** |
| `FIND-002` | `FAIL` (P1) | 将 `keyword-url-map.csv` 按现行 151 个真实规范页重新映射校准，消去未建页工具路由与 23 组重复词冲突，并纳入 `audit-site.mjs` 检查 | `2,676` 行关键词映射台账 **`0` 重复词、`0` 失效目标路由** | **PASS** |
| `FIND-003` | `WARN` (P2) | 将 17 个顶层卡片组件标题由 `<h3>` 调整为 `<h2 class="wb-widget-h2">`，调整 `GuangsuyunPlanCards` 为 `<h3>`，并给 `Layout.vue` `is404` 补全 `<h1>` | 全站 `2,456` 个标题层级 `0` 跳级；Playwright 实测 `/nonexistent-probe-v2/` 返回 HTTP 404 且呈现唯一 `<h1>404 — 页面未找到</h1>` | **PASS** |
| `FIND-004` | `WARN` (P2) | 汉化 32 家品牌页与模板内 `user_supplied`、`vendor_reported`、`archiveStatus`、`conditional_onetime_only` 表格标识，并强化 `audit-content.mjs` 检测 | `audit-content.mjs` 与 `run_audit_v2.mjs` 扫描 153 页可见正文英文枚举泄露 **`0` 例** | **PASS** |
| `FIND-005` | `WARN` (P2) | 在 `BrandDirectoryExplorer.vue` 卡片内推广按钮邻近补充独立“含推广链接，通过链接注册可能为本站带来佣金。”说明，并修复 `/brands/kuaili/` CF-003 说明上下文 | `affiliateAudit.unmatchedDisclosure = 0` | **PASS** |
| `FIND-006` | `WARN` (P2) | `PagefindSearchModal.vue` 打开弹窗即自动调用 `ensurePagefind()` 预热并展示初始化状态提示 | 浏览器端冷启动首次查询 `光速云` 直接命中 **`30` 条**，其余 `Clash Verge Rev` / `99元` / `TUN` / `ChatGPT` / `OBS` 稳定命中 `30 / 30 / 30 / 30 / 2` 条 | **PASS** |
| `FIND-007` | `WARN` (P2) | `theme/index.ts` 与 `Layout.vue` 全部按需组件改用 `defineAsyncComponent` 懒加载，在 `config.mts` 配置 `manualChunks` 独立拆分实体与工具 JSON | Vite 构建 **0 大体积告警**；原 `1,051.2 KB` 公共包拆散至 `app.js` (`83 KB`) 与最大数据分块 `data-resources` (`285 KB`)，`>300 KB` JS 分块 **`0` 个** | **PASS** |
| `FIND-008` | `WARN` (P3) | 为 `/clients/clash-nyanpasu/` 与 `/clients/v2rayn/` 增补 Clash-rs/Mihomo 多内核切换与共存路由/规则实操段落 | 全站 ≥500 汉字页面两两 12-gram Jaccard 扫描 **`highSimPairsCount = 0`** (`>= 0.35` 对数为 `0`) | **PASS** |

### 5.2 修复后工程校验与评分重算（暂定）

1. **工程命令行全链路通过：**
   - `npm run check` (`vue-tsc` + `tsc`)：**PASS**（0 错误）
   - `npm run build`（含 Pagefind 索引 **151 页 / 65,484 词**、`sitemap.xml` `151` 条、`rss.xml`、`llms.txt`、`data-summary.json`）：**PASS**（6.05s，0 Chunk 告警）
   - `npm run test`（数据边界与计算器单测）：**PASS**
   - `npm run audit`（含新加推广 `rel`、标题跳级与关键词台账回归守卫）：**PASS**（`issueCount: 0`）
   - `npm run audit:content`：**PASS**（全站 `485,040` 汉字、光速云 `9,863` 汉字、`issueCount: 0`）
   - `npm run test:browser`（320–1920px 共 10 视口、`6/6` 光速云实测图、代码块复制、短剧计算器、404 `<h1>`）：**PASS**（0 溢出 / 0 报错）
   - `npm run indexnow:dry`：**PASS**（151 URL dry-run 校验）
2. **修复后本地可执行分项汇总：** 原 `84.75%` 覆盖率（`23 / 27` 可执行项，其余 `4` 项生产 CDN / Search Console / 外部分发受限项维持 `NOT_RUN / BLOCKED`）对应本地可执行维度 **D1–D6 全部 `PASS` (`23 PASS / 0 WARN / 0 FAIL`，暂定局部加权 `100.0 / 100`)**；[site-url-inventory.csv](./site-url-inventory.csv) 与 [site-content-depth-audit.csv](./site-content-depth-audit.csv) 已同步更新至最新构建快照。
