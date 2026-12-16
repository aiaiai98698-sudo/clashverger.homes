# 部署与上线操作指南 (Deployment Guide)

本指南涵盖 Apache 生产部署与 Cloudflare Pages 零配置静态托管方案。**注意：按项目权限边界，目前仅在本地完成配置与构建验证，正式上线、DNS 调整与搜索引擎提交须待用户明确授权后执行。**

## 一、构建命令与静态产物

- 运行环境：`Node >= 20`（仓库根目录 `.node-version` 已锁定 `22`）
- 安装依赖：`npm install`
- 类型检查：`npm run check`
- 全站构建：`npm run build`（自动执行 `prebuild` -> `vitepress build` -> `Pagefind 中文全文索引` -> `postbuild` 生成 `sitemap.xml` / `rss.xml` / `llms.txt` / `data-summary.json` 并复制 `.htaccess` 至构建产物）
- 构建输出目录：`docs/.vitepress/dist/`

## 二、Apache 静态部署方案

1. **配置示例文件：** `deploy/apache/clashverger.homes.conf` 与 `deploy/apache/.htaccess`
2. **启用必要 Apache 模块：**
   ```bash
   sudo a2enmod rewrite headers expires deflate ssl
   ```
3. **关键检查项：**
   - `DocumentRoot` 指向同步后的 `dist/` 目录；
   - 确认 `DirectoryIndex index.html` 生效，使 `/brands/guangsuyun/` 直接返回 `200 OK`；
   - 确认 `ErrorDocument 404 /404.html` 返回真实 `404` 状态码且页面携带 `noindex, nofollow`；
   - 核验 `/_pagefind/pagefind.js` 与 `.pf_index` 等分片 MIME 类型及可读权限；
   - 将 `www.clashverger.homes` 301 重定向至主域名 `https://clashverger.homes/`。

## 三、Cloudflare Pages 托管参数

- **构建命令：** `npm run build`
- **输出目录：** `docs/.vitepress/dist`
- **安全与缓存头：** `docs/public/_headers` 已内置 `X-Frame-Options: SAMEORIGIN`、`nosniff`、`Referrer-Policy`、`/robots.txt` (300s)、`/sitemap.xml` 与 `/rss.xml` (max-age=0)、`/llms.txt` 与 `/data-summary.json` (3600s)、`/_pagefind/*`（含 `.wasm` MIME）、`/assets/*` (immutable) 及 `/images/*` (30天)。

## 四、索引开关、站长验证与 IndexNow 环境变量

- **生产默认态：** `INDEXABLE` 未设置或非 `'false'` 时，默认开启收录（`index, follow` + 完整 `sitemap.xml` + `Allow: /`）。
- **临时封锁预览态：** 如需在公开测试域名临时阻止收录，构建时传入 `INDEXABLE=false npm run build`（仅在产物 `dist/` 输出 `Disallow: /`、空 Sitemap 与 `X-Robots-Tag: noindex, nofollow`，不会污染仓库追踪源文件，且保留 Pagefind 搜索索引）。
- **零占位符验证钩子：** Meta 验证支持 `SITE_VERIFY_GOOGLE`、`SITE_VERIFY_BING`、`SITE_VERIFY_BAIDU`、`SITE_VERIFY_SHENMA`；文件验证支持构建时环境变量 `SITE_VERIFY_GOOGLE_FILE`、`SITE_VERIFY_BING_XML`、`SITE_VERIFY_BAIDU_FILE` + `SITE_VERIFY_BAIDU_FILE_TOKEN` 与 `INDEXNOW_KEY`（自动写出 `dist/<key>.txt`）。
- **IndexNow 安全增量提交：** `npm run indexnow:dry` 默认执行 `--dry-run` 仅比对变更队列不发外部请求；详见 [reports/search-platform-setup.md](./reports/search-platform-setup.md)。
