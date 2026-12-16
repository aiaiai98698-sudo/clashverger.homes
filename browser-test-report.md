# Playwright 真实浏览器端到端验收报告 (Browser Test Report)

- **执行命令：** `npm run test:browser`（基于本机系统空闲端口临时静态预览服务，未占 `4173`）
- **测试日期：** 2026-12-16
- **测试结论：** 通过

## 一、10 组代表性视口响应式与溢出检查

测试页面：首页 `/`、旗舰评测 `/brands/guangsuyun/`、工具页 `/tools/plan-filter/`。

| 视口宽度 | 横向溢出检测 (`scrollWidth > innerWidth`) | 控制台错误 / 运行异常 | 状态 |
|---|---|---|---|
| 320px | 0 溢出 | 0 错误 | PASS |
| 360px | 0 溢出 | 0 错误 | PASS |
| 375px | 0 溢出 | 0 错误 | PASS |
| 390px | 0 溢出 | 0 错误 | PASS |
| 414px | 0 溢出 | 0 错误 | PASS |
| 768px | 0 溢出 | 0 错误 | PASS |
| 1024px | 0 溢出 | 0 错误 | PASS |
| 1280px | 0 溢出 | 0 错误 | PASS |
| 1440px | 0 溢出 | 0 错误 | PASS |
| 1920px | 0 溢出 | 0 错误 | PASS |

## 二、核心交互功能实测结果

| 功能模块 | 测试操作与断言 | 实测输出 | 状态 |
|---|---|---|---|
| Pagefind 中文检索 | 搜索“光速云” | 命中并渲染 30 条结果 | PASS |
| Pagefind 英文检索 | 搜索“Clash Verge Rev” | 命中并渲染 30 条结果 | PASS |
| 客户端选型工作台 | 筛选 iOS 平台 | 实时渲染 11 款 iOS 客户端 | PASS |
| 订阅兼容性查询 | 查询“快狸” | 返回条件性支持（仅限一次性套餐） | PASS |
| 光速云实测图加载 | 滚动触发全部 6 张证据图 | 6 / 6 张 `complete && naturalWidth > 0` | PASS |
| 光速云推广链接属性 | 检查主推广按钮 `rel` | `nofollow sponsored noopener` | PASS |
| AI 短剧成本计算器 | 默认参数总预算输出 | `¥1990.00` | PASS |
| 移动端折叠抽屉 | 375px 点击菜单按钮 | `.wb-mobile-drawer` 正常展开 | PASS |
| 代码块一键复制 | `/clients/clash-verge-rev/` 点击首块复制 | 检测到 3 枚复制按钮，点击反馈“已复制” | PASS |
| 目录、分页与 OG 卡片 | 检查 `/brands/guangsuyun/` 布局与元标签 | 24 条 TOC 目录、上下篇分页、`H1` 在摘要前、`og-cover.png` | PASS |
| 真实 404 与索引控制 | 访问不存在路径 | HTTP `404` + `noindex, nofollow` | PASS |
