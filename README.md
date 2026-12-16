<div align="center">
  <img src="docs/public/brand-mark.svg" alt="clash订阅软件 几何标识" width="60" height="60" />
  <h1>clash订阅软件 · clashverger.homes</h1>
  <p><strong>先选对软件，再选适合的订阅服务</strong></p>
  <p>中文网络代理客户端知识库 · Clash / Mihomo / sing-box 兼容研究 · 机场套餐实付对比与故障诊断工作台</p>
  <p>
    <img src="https://img.shields.io/badge/VitePress-1.6.4-087F73?style=flat-square" alt="VitePress 1.6.4" />
    <img src="https://img.shields.io/badge/Vue-3.5-087F73?style=flat-square" alt="Vue 3.5" />
    <img src="https://img.shields.io/badge/TypeScript-Strict-203436?style=flat-square" alt="TypeScript Strict" />
    <img src="https://img.shields.io/badge/Pagefind-zh%2065%2C484%20words-087F73?style=flat-square" alt="Pagefind Chinese Index" />
    <img src="https://img.shields.io/badge/Indexable-true%20(env%20controlled)-087F73?style=flat-square" alt="Public Indexing On" />
    <img src="https://img.shields.io/badge/Node-%3E%3D20%20(CF%20Pages%2022)-203436?style=flat-square" alt="Node 22" />
    <img src="https://img.shields.io/badge/SEO%20%26%20Browser%20Audit-0%20Issues-087F73?style=flat-square" alt="Audit 0 Issues" />
  </p>
</div>

---

## 核心定位与研究方法

**clash订阅软件**（正式域名：`https://clashverger.homes/`）是一个面向中文用户的独立网络代理客户端百科与订阅消费决策平台。与普通“机场榜单堆砌页”不同，全站以软件选型与兼容性事实为入口，坚持**软件授权费用、服务商业推荐、客观价格排序与原始实测证据严格分离**：

```text
设备平台 ──▶ 客户端软件 ──▶ 底层内核 ──▶ 代理协议 ──▶ 订阅格式 ──▶ 品牌套餐 ──▶ 使用条件 ──▶ 消费决策
```

- **第一主推商业合作：** 光速云（公开标明推广关系与 `rel="nofollow sponsored noopener"`，不以商业顺序冒充客观性能排名）
- **数据治理原则：** 缺失字段统一置为 `null`、不补造历史走势、不生成模拟测速图；原始截图证据与文字档逐一可溯源
- **纠错与联系渠道：** Telegram `@XXFF555333`

---

## 核实建设与数据规模

| 资产与检查维度 | 核验数量 | 真实口径与说明 |
|---|---:|---|
| 静态 HTML 页面 | **153 页** | 其中 **151 页**设为公网可索引规范页面（`404.html` 与 `/search/` 精确声明 `noindex, nofollow`） |
| 全站有效中文正文 | **485,040 字** | 含光速云旗舰评测 **9,863 字**、**71 篇**一/二级专题群集、14 重点品牌、10 主力客户端及 10 AI 深评 |
| 机场品牌档案 | **34 家** | 1 家第一主推 + 14 家重点推荐 + 19 家目录收录（含 4 家历史停更归档） |
| 结构化套餐记录 | **231 条** | 区分月付实付、年付折算均价与一次性总流量池，缺失流量保持 `null` |
| 代理客户端档案 | **28 款** | 覆盖 Windows、macOS、Android、iOS/iPadOS、Linux、OpenWrt 六大平台及内核对比 |
| 原始测试截图证据 | **23 份** | 归档于 `docs/public/images/evidence/` 并关联 `data/evidence.json`，页面显式声明宽高 (`CLS = 0`) |
| 扩展专题与工具库 | **133 项** | 45 款通用 AI 工具 + 48 份合法免费资源 + 40 款 AI 短剧/漫剧工具（跨库去重实体复用） |
| 可交互决策工作台 | **10 项** | 客户端选型、订阅兼容查询、软件费用比较、品牌对比、预算筛选、流量/周期计算、故障诊断、证据查询、短剧成本 |
| 全站检索与结构校验 | **100% 通过** | Pagefind 中文索引 **65,484 词**、**937 条** FAQPage 同步、**21,367 条**内链、**2,676 条**对齐关键词 |

---

## 仓库目录结构

```text
├── .node-version                  # Cloudflare Pages 锁定 Node 22
├── package.json                   # engines >= 20 与构建 / 审计 / Playwright 脚本
├── keyword-url-map.csv            # 2,676 条已对齐现行规范 URL 的关键词映射台账
├── deploy/apache/                 # Apache VirtualHost 与 .htaccess 生产配置文件
├── data/                          # 统一结构化 JSON 实体库、TypeScript 类型与兼容矩阵
├── docs/
│   ├── .vitepress/                # config.mts、简白科技工作台自定义主题与 Vue 3 异步组件
│   ├── public/                    # robots.txt、_headers、brand-mark.svg、og-cover.png、原始测试图片
│   └── ...                        # 153 篇静态 Markdown 内容（按 8 大主栏目与专题树组织）
├── reports/                       # SEO/GEO/AEO 全站审计、逐页校验 JSON、平台接入与预上线验收报告
├── scripts/                       # 构建前后钩子、页面生成、技术/内容/预上线审计、IndexNow 与浏览器测试
└── source/                        # 脱敏后的原始资料清单 (source-manifest.json)
```

---

## 本地运行与自动化验收 (`Node.js >= 20`)

```bash
# 1. 安装依赖与启动本地开发服务器
npm install
npm run dev

# 2. 严格类型检查与完整生产构建（含 Pagefind 中文索引、sitemap.xml、rss.xml、llms.txt）
npm run check
npm run build

# 3. 运行全套单元测试、SEO/内容/预上线审计与浏览器实测
npm run test             # 数据边界与 10 项计算器/筛选逻辑单元测试
npm run audit            # 技术 SEO（robots/sitemap/canonical/937 FAQ/推广 rel/2,456 标题层级/内链/关键词）
npm run audit:content    # 正文规范（0 未解析 **、0 重复 <h2>、0 裸 URL 贴标点、0 英文枚举泄露）
npm run audit:prelaunch  # V6.0 逐页校验与首页 BFS 点击深度（0 孤立页，最大深度 2）
npm run test:browser     # Playwright 真实浏览器验收（320–1920px 10 视口 0 溢出、搜索、图加载与 404）
npm run indexnow:dry     # IndexNow 增量变更队列 --dry-run 安全预览（不发网络请求）
```

> **代码分包与首屏优化：** 通过 `defineAsyncComponent` 懒加载与 Vite `manualChunks` 数据拆包，主运行时 `app.js` 保持约 `83 KB`，最大按需数据分块 `285 KB`（构建过程无 `>500 KB` 分块体积告警）。

---

## 正式部署上线与公网索引配置

### 1. Cloudflare Pages（零配置首选）

- **构建命令：** `npm run build`
- **构建输出目录：** `docs/.vitepress/dist`
- **Node 版本：** 仓库根目录 `.node-version` (`22`) 与 `package.json` `"engines": { "node": ">=20" }` 已就绪，无需在面板手填环境变量即可自动采用 Node 22。
- **响应头策略：** [docs/public/_headers](docs/public/_headers) 已配置全局安全头（`X-Frame-Options: SAMEORIGIN`、`nosniff`、`Referrer-Policy`）、`/robots.txt` (`300s`)、`/sitemap.xml` 与 `/rss.xml` (`max-age=0`)、`/_pagefind/*`（含 `.wasm` MIME）、`/assets/*`（长期 `immutable`）与 `/images/*`（30 天缓存），且默认不包含 `X-Robots-Tag: noindex`。

### 2. Apache 静态托管

- 可直接使用 [deploy/apache/clashverger.homes.conf](deploy/apache/clashverger.homes.conf) 与 [deploy/apache/.htaccess](deploy/apache/.htaccess)（构建阶段由 `scripts/postbuild.mjs` 自动将 `.htaccess` 复制到 `docs/.vitepress/dist/.htaccess`）。
- 上线前请启用 `rewrite`、`headers`、`expires`、`deflate` 与 `ssl` 模块，并将 `DocumentRoot` 指向同步后的构建输出目录。

### 3. 公网索引开关与站长验证环境变量（零占位符）

- **公网索引默认开启：** 站点采用 `process.env.INDEXABLE !== 'false'` 作为默认发布逻辑，仓库根目录 `docs/public/robots.txt` 与默认构建产物均输出：
  - `robots.txt`: `User-agent: *` / `Allow: /` / `Sitemap: https://clashverger.homes/sitemap.xml`
  - 全站 `151` 个规范页输出 `<meta name="robots" content="index, follow">`；`/404.html` 与 `/search/` 保持 `noindex, nofollow`。
- **临时封锁预览态：** 如需在公开测试域名临时阻止抓取与收录，构建时传入 `INDEXABLE=false npm run build`（仅作用在 `dist/`，不污染仓库追踪源文件）。
- **零占位符站长验证钩子：** 获得真实 token 后直接在构建环境变量配置即可生效：
  - Meta 标签：`SITE_VERIFY_GOOGLE`、`SITE_VERIFY_BING`、`SITE_VERIFY_BAIDU`、`SITE_VERIFY_SHENMA`
  - 校验文件：`SITE_VERIFY_GOOGLE_FILE`、`SITE_VERIFY_BING_XML`、`SITE_VERIFY_BAIDU_FILE` + `SITE_VERIFY_BAIDU_FILE_TOKEN`、`INDEXNOW_KEY`

更多关于 Google Search Console、Bing Webmaster Tools、百度搜索资源平台、神马站长与增量 IndexNow 推送步骤，请查阅 [reports/search-platform-setup.md](reports/search-platform-setup.md) 与 [deployment-guide.md](deployment-guide.md)。
