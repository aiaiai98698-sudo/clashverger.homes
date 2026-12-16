# 搜索引擎接入准备与上线后人工验证清单 (Search Platform Setup)

> **当前状态：** 已完成全部本地技术底座与零占位符验证钩子建设；按权限边界尚未连接外部站长账户、DNS 控制台或提交在线 Sitemap。以下仅列真实入口、已实现配置变量与待上线后执行步骤（不包含虚构验证码或未经证实的平台收录承诺）。

---

## 一、零占位符构建时验证与 IndexNow 环境变量接口

仓库不提交任何假 token 或占位验证文件。获得各平台提供的真实校验值后，在 Cloudflare Pages 构建环境变量或本地发布构建命令中注入即可自动生效：

| 环境变量 | 输出位置 | 用途说明 |
|---|---|---|
| `INDEXABLE` | `dist/robots.txt`, `sitemap.xml`, `robots` meta, `dist/_headers` | 默认非 `'false'` 为生产候选（允许索引）；临时封锁公开测试预览时传入 `INDEXABLE=false` |
| `SITE_VERIFY_GOOGLE` | `<meta name="google-site-verification">` | Google Search Console HTML Meta 标签验证 |
| `SITE_VERIFY_GOOGLE_FILE` | `dist/google<token>.html` | Google 网址前缀资源 HTML 文件校验（仅传入完整文件名如 `google1234abcd.html`） |
| `SITE_VERIFY_BING` | `<meta name="msvalidate.01">` | Bing Webmaster Tools HTML Meta 标签验证 |
| `SITE_VERIFY_BING_XML` | `dist/BingSiteAuth.xml` | Bing XML 文件验证（仅传入 `<user>` 授权码） |
| `SITE_VERIFY_BAIDU` | `<meta name="baidu-site-verification">` | 百度搜索资源平台 HTML Meta 标签验证 |
| `SITE_VERIFY_BAIDU_FILE` + `SITE_VERIFY_BAIDU_FILE_TOKEN` | `dist/baidu_verify_<id>.html` | 百度 HTML 文件验证（文件名与文件内容 token） |
| `SITE_VERIFY_SHENMA` | `<meta name="shenma-site-verification">` | 神马站长平台 Meta 验证（仅当当前平台提供该字段时启用） |
| `INDEXNOW_KEY` | `dist/<key>.txt` | IndexNow 站点公开所有权校验文件（仅允许 `8-128` 位字母数字或连字符，仅作公开协议校验文件，绝非账户密码或私密 API 令牌） |

---

## 二、各平台人工接入路径（上线完成 HTTP 核查后执行）

### 1. Google Search Console
- **官方入口：** `https://search.google.com/search-console`
- **操作顺序：**
  1. 选择「网域 (Domain)」方式（通过 Cloudflare DNS TXT 验证）或「网址前缀 (URL prefix)」方式添加 `https://clashverger.homes/`；如使用 HTML Meta/文件验证，将真实 token 配入 `SITE_VERIFY_GOOGLE` 或 `SITE_VERIFY_GOOGLE_FILE` 后重新构建部署。
  2. 完成所有权验证。
  3. 仅在确认线上 `https://clashverger.homes/sitemap.xml` 返回 `200 application/xml` 后，在「索引 → Sitemap」提交 `https://clashverger.homes/sitemap.xml`。
  4. 使用「网址检查」抽查 `/`、`/software/`、`/brands/guangsuyun/` 等核心页实时抓取状态。
  - *说明：不要通过 IndexNow 向 Google 推送普通内容页面。*

### 2. Bing Webmaster Tools & IndexNow
- **官方入口：** `https://www.bing.com/webmasters`
- **操作顺序：**
  1. 添加站点 `https://clashverger.homes/`（可通过已验证 Google Search Console 导入、DNS TXT，或配入 `SITE_VERIFY_BING` / `SITE_VERIFY_BING_XML` 验证）。
  2. 在「Sitemaps」提交 `https://clashverger.homes/sitemap.xml`。
  3. （可选）配置 `INDEXNOW_KEY` 重新构建并上线，核验 `https://clashverger.homes/<key>.txt` 返回 `200 text/plain` 后，使用安全增量脚本：
     ```bash
     # 1. 先检查增量变更队列（默认 dry-run，不发外部请求）
     INDEXNOW_KEY=<你的真实key> npm run indexnow:dry

     # 2. 确认后执行增量通知（基于 reports/indexnow-state.json 比对新增/变更/删除 URL）
     INDEXNOW_KEY=<你的真实key> node scripts/indexnow.mjs --submit
     ```
     *脚本内置归属校验、去重、单批 10,000 上限分片、`429/5xx` 重试及运行日志 `reports/indexnow-last-run.json`。*

### 3. 百度搜索资源平台
- **官方入口：** `https://ziyuan.baidu.com/`
- **操作顺序：**
  1. 添加站点 `https://clashverger.homes/`，选择 HTTPS 与对应验证方式（`SITE_VERIFY_BAIDU` / `SITE_VERIFY_BAIDU_FILE` + `SITE_VERIFY_BAIDU_FILE_TOKEN` / CNAME）。
  2. 按照平台当前账户实际开放权限提交 `https://clashverger.homes/sitemap.xml` 或常规资源提交，不假定特定配额默认开通。

### 4. 神马站长平台 / UC / 夸克发现核查
- **状态：** 当前无实时接入权限。上线后请前往神马站长平台官方门户核对当时可用验证方式；若平台仍提供 `shenma-site-verification` 元标签，配入 `SITE_VERIFY_SHENMA` 环境变量构建即可。对 UC / 夸克的抓取发现按平台公开规则核查，不承诺固定收录时间或结果。

---

## 三、上线后生产响应抽检命令清单

正式部署完成后，在终端运行以下只读 HTTP 检查命令，全部正常后再行向各搜索引擎提交：

```bash
# 规范首页与 301 重定向检查
curl -I https://clashverger.homes/
curl -I http://clashverger.homes/
curl -I https://www.clashverger.homes/

# 基础发现文件与 MIME 类型检查
curl -fsSL https://clashverger.homes/robots.txt
curl -I https://clashverger.homes/sitemap.xml
curl -I https://clashverger.homes/rss.xml
curl -I https://clashverger.homes/llms.txt
curl -I https://clashverger.homes/data-summary.json

# 真实 404 状态码与 Pagefind 静态分片放行检查
curl -I https://clashverger.homes/nonexistent-check-404/
curl -I https://clashverger.homes/_pagefind/pagefind.js
```
