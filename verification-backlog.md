# 待核实数据工单、实测补录与上线前检查清单 (Verification Backlog)

- **文档生成日期：** 2026-12-16
- **用途：** 集中记录受权限边界及客观外部未访问限制而尚未闭环的 11 项台账冲突、13 家活跃无图品牌实测缺口及生产服务器部署检查项。**绝不虚构任何未实测结论。**

## 一、待官方/实盘核实的数据冲突工单（11 项）

| 冲突 ID | 涉及品牌 | 待核实具体问题 | 通过后须同步更新文件 |
|---|---|---|---|
| `CF-001` | 光速云 (`guangsuyun`) | 确认 V2.2 另 3 档（流光 34元、量子 68元、无界 138元）当前在售/下架状态与新人优惠码 `AMM` 最新适用限制 | `data/plans.json`, `data/conflicts.json`, `docs/brands/guangsuyun/index.md` |
| `CF-002` | 光速云 (`guangsuyun`) | 定期追加新周期多网晚高峰测试快照（维持 2026-08-19 图注口径独立不变） | `data/evidence.json`, `docs/public/images/evidence/` |
| `CF-003` | 快狸 (`kuaili`) | 核对一次性流量套餐真实价格与额度；核实年付 30GB（120元）为每月重置还是全年总额；验证 `kl888`/`kuaili101` 条件 | `data/plans.json`, `data/compatibility.json`, `docs/brands/kuaili/index.md` |
| `CF-004` | 无忧链接 (`worryfree`) | 向官方核清当前真实客户端规则（专属客户端 vs 开放第三方 Clash/Shadowrocket）及 `wuyou666` 条件 | `data/compatibility.json`, `docs/brands/worryfree/index.md` |
| `CF-005` | Firefly (`firefly`) | 合并核准双推广入口权重与客户端当前权限；确认 96 元年付当前是否开放第三方订阅 | `data/brands.json`, `data/compatibility.json`, `docs/brands/firefly/index.md` |
| `CF-006` | 唯兔云 (`weitu`) | 复核 14.9 元及 79.90 元节假日限量款当下开放周期与 `weitu666` 条件 | `data/plans.json`, `docs/brands/weitu/index.md` |
| `CF-007` | 小明 Cloud (`xiaoming-cloud`) | 持续核对 365 天 600GB/2000GB 年池最新售价与 `xm688` 优惠细节 | `data/plans.json`, `docs/brands/xiaoming-cloud/index.md` |
| `CF-008` | U1S1 (`u1s1`) | 确认是否仍有在售一次性流量包或保持已下架隔离；明确具体协议及客户端支持白名单与 `akaka` 折扣 | `data/plans.json`, `data/compatibility.json`, `docs/brands/u1s1/index.md` |
| `CF-009` | 宇宙云、灵动云、浪网、边缘节点 | 定期确认这 4 家 2026-08-09 停更快照品牌是彻底退场还是复出重新报价 | `data/brands.json`, `docs/plans/price-history/index.md` |
| `CF-010` | Roxi (`roxi`) | 核清协议名称与第三方 Clash 支持与否、年付划线原价、`48小时退款`完整条款及邀请码 `leon` | `data/brands.json`, `data/compatibility.json`, `docs/brands/roxi/index.md` |
| `CF-011` | 可信云 (`kexinyun`) 等 16 家 | 为 2026-08-11 批次仅显时分秒 `15:32:35` 的截图留存补充最新带完整年月日水印测速复测 | `data/evidence.json` |

## 二、缺失原始实测截图的 13 家活跃品牌补录排期

当前活跃（非历史归档）品牌中，以下 **13 家**在已有原始发布包内缺失图片凭证，需在获得真实账号后于晚高峰（20:30–23:00）在电信、联通、移动宽带环境下补采原始图：
1. 第一梯队重点优先：暮光加速 (`twilight`)、大佬云 (`dalaoyun`)、隐形人 (`invisible`)、Roxi (`roxi`)、小明 Cloud (`xiaoming-cloud`)、Firefly (`firefly`)
2. 目录常规收录补采：闪跃 (`flashleap`)、闪电鼠 (`shandianshu`)、云界线 (`yunjiexian`)、榴莲云 (`liulianyun`)、神行加速 (`shenxing`)、环球梯 (`huanqiuti`)、梯子云 (`tiziyun`)

## 三、生产发布前本地检查与人工授权动作清单

1. **临时预览锁索引：** 若部署在非正式 `clashverger.homes` 的测试域名供团队核校，使用 `INDEXABLE=false npm run build` 关闭收录。
2. **Apache 目标环境检查：** 检查服务器是否已启用 `mod_rewrite`、`mod_headers`、`mod_deflate` 及合法 TLS 证书，执行 `apachectl configtest` 验证 `deploy/apache/clashverger.homes.conf` 与 `.htaccess` 无报错后重载。
3. **Cloudflare Pages 核查：** 确认根目录 `.node-version` (`22`)、`package.json` `engines.node` (`>=20`) 与 `docs/public/_headers`（无全局 `noindex`）已同步。
4. **正式上线后的真指标推送（未获授权前不执行）：** 认领 Google Search Console 与 Bing Webmaster Tools，提交 `sitemap.xml` 后再移除 `--dry-run` 执行 IndexNow 实发通知。
