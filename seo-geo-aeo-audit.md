# SEO / GEO / AEO 技术审计报告

- **审计命令：** `npm run audit` & `npm run indexnow:dry`
- **审计日期：** 2026-12-16
- **审计结论：** 通过（0 项技术 SEO 异常）

## 一、核心技术指标实测

| 审计项目 | 实测结果 |
|---|---|
| 索引开关默认态 (`INDEXABLE !== 'false'`) | `true` (`index, follow`)；测试环境可切为 `INDEXABLE=false` |
| 静态 HTML 页面总数 | 153 页 |
| `sitemap.xml` 收录规范 URL 数 | 151 条（精确排除了 `404.html` 与 `/search/`） |
| 逐页 `canonical` 与主域名一致性 | 100% 匹配 `https://clashverger.homes/...` |
| 每页唯一 `<h1>` 检查 | 通过 |
| `FAQPage` JSON-LD 与页面可见 `<h3>` 逐字同步 | 937 组问答全部核对一致（0 错位） |
| `<img>` 显式 `width`/`height` 防布局跳动检查 | 175 张图片全部合格 |
| `<svg>` 显式 `width`/`height` 检查 | 1,373 个 SVG 全部合格 |
| 全站内部链接有效性检查 | 21,366 条内部链接全部有效（0 死链） |
| 本机绝对路径 (`/Users/...`) 泄露检查 | 0 泄露 |
| Pagefind 中文全文检索索引 | 已生成（151 页 / 65,385 词，排除重复导航与页脚） |
| IndexNow `--dry-run` 校验 | 通过（151 条 URL 演练正常，未发外部请求） |

## 二、GEO / AEO 实体与答案体系

- 全部品牌档案、客户端档案、技术百科与 AI 短剧专题均配置独立 Answer-First 核心结论、实体来源溯源表与可提取的静态 HTML 表格。
- 严格区分了产品与模型边界（如 `即梦AI` vs `Seedance`、`Google Flow` vs `Veo`），并生成了辅助 `llms.txt` 与 `data-summary.json`。
