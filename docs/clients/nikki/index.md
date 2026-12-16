---
title: "Nikki下载与使用指南"
seoTitle: "Nikki下载与使用指南：Mihomo透明代理与固件前置条件"
h1: "Nikki客户端详解：Mihomo透明代理与固件前置条件、安装条件与常见问题"
description: "了解Nikki的官方入口、Mihomo透明代理与固件前置条件、支持平台、配置兼容性、安装前检查及故障排查，区分软件功能与机场订阅服务，依据官方资料核对版本。"
categoryLabel: "客户端软件档案"
dataStatus: "vendor_reported"
schemaType: "SoftwareApplication"
softwareApp:
  operatingSystem: "OpenWrt / 路由器"
answerFirst: "Nikki是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究Mihomo透明代理与固件前置条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次项目README列出OpenWrt不低于24.10、Linux内核不低于5.13及firewall4。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: "OpenWrt 23.05可以直接使用当前Nikki吗？"
    answer: "当前所查README要求OpenWrt 24.10及以上，不能按当前版本直接承诺兼容23.05；历史版本单独核实。"
  - question: "Nikki官方下载入口在哪里？"
    answer: "本次核对的项目或产品页为https://github.com/nikkinikki-org/OpenWrt-nikki。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。"
  - question: "Nikki能使用所有机场套餐吗？"
    answer: "不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Nikki当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。"
---

# Nikki客户端详解：Mihomo透明代理与固件前置条件、安装条件与常见问题

> 软件独立研究方向： Mihomo透明代理与固件前置条件 · 官方入口核对日期： 2026-12-09

## 软件基础档案与核心参数

| 档案字段 | 核验记录内容 |
|---|---|
| **客户端名称与别名** | Nikki / luci-app-nikki |
| **支持平台** | OpenWrt / 路由器（原文范围：OpenWrt） |
| **底层网络内核** | Mihomo |
| **支持协议范围** | Shadowsocks、VMess、VLESS、Trojan、Hysteria 2 |
| **配置与订阅格式** | Clash YAML |
| **软件授权与价格** | 开源免费 (MIT/GPL，以仓库为准) |
| **官方项目 / 商店入口** | [https://github.com/nikkinikki-org/OpenWrt-nikki](https://github.com/nikkinikki-org/OpenWrt-nikki) |

事实补充与版本动态： 本次项目README列出OpenWrt不低于24.10、Linux内核不低于5.13及firewall4。

## 客户端与服务商费用边界

购买或下载 **Nikki** 仅解决“本地网络配置与代理连接管理软件”问题，软件本身**不包含任何节点或流量服务**。使用前需要准备兼容该软件配置格式（Clash YAML）的合法机场订阅或自建节点配置。

## 分平台安装前核验清单

- **OpenWrt 软路由核查要点**：动手前务必备份当前固件与网络配置；确认路由器 CPU 架构、可用闪存空间、防火墙后端（`firewall4` / `nftables`）与内核依赖。

## 常见机场品牌兼容状态参考

| 服务品牌 | 商业定位 | 兼容性状态 | 备注与限制 |
|---|---|---|---|
| [光速云](/brands/guangsuyun/) | 第一主推 | 资料支持 | 品牌资料记载支持第三方订阅，实际可用字段与套餐权限仍须以导入配置为准。 |
| [暮光加速](/brands/twilight/) | 重点推荐 | 资料支持 | 品牌资料记载提供第三方订阅，需核对协议（如 VLESS/Trojan/SS）与客户端内核版本。 |
| [飞猫云](/brands/flycat/) | 重点推荐 | 资料支持 | 品牌资料记载支持第三方订阅，实际可用字段与套餐权限仍须以导入配置为准。 |
| [大佬云](/brands/dalaoyun/) | 重点推荐 | 资料支持 | 品牌资料记载支持第三方订阅，实际可用字段与套餐权限仍须以导入配置为准。 |
| [星岛梦](/brands/xingdaomeng/) | 重点推荐 | 资料支持 | 品牌资料记载提供第三方订阅，需核对协议（如 VLESS/Trojan/SS）与客户端内核版本。 |
| [速界](/brands/speedworld/) | 重点推荐 | 资料支持 | 品牌资料记载支持第三方订阅，实际可用字段与套餐权限仍须以导入配置为准。 |
| [光年梯](/brands/guangnianti/) | 重点推荐 | 资料支持 | 品牌资料记载支持第三方订阅，实际可用字段与套餐权限仍须以导入配置为准。 |
| [快狸](/brands/kuaili/) | 重点推荐 | 条件支持 | 注意限制：快狸资料注明仅一次性流量套餐提供第三方订阅链接，常规月付使用专属客户端。 |
| [小明 Cloud](/brands/xiaoming-cloud/) | 其他收录 | 资料支持 | 品牌资料记载提供第三方订阅，需核对协议（如 VLESS/Trojan/SS）与客户端内核版本。 |
| [无忧链接](/brands/worryfree/) | 其他收录 | 资料冲突 | 原始资料存在冲突：详细正文标注专属客户端登录，旧汇总曾提及第三方订阅，需购买前核实。 |
| [Firefly](/brands/firefly/) | 其他收录 | 资料冲突 | 原始资料存在冲突：详细正文标注专属客户端登录，旧汇总曾提及第三方订阅，需购买前核实。 |

## Nikki (`OpenWrt-nikki`) 现代防火墙前置条件与 OpenClash 差异对比

### 1. 为什么部署 Nikki 前先要检查 `OpenWrt 24.10+` 与内核版本？

与兼容多代老固件的 OpenClash 不同，**Nikki**（`nikkinikki-org/OpenWrt-nikki`）生而专为新时代纯净化 `nftables (firewall4)` 透明代理设计，对宿主机环境存在**硬性版本准入门槛**：
- **OpenWrt 发行版本要求**：当前文档明确要求 **OpenWrt `24.10` 及以上** 稳定分支或官方快照版（强行装进仍在用老版 `fw3/iptables` 的 21.02 / 22.03 或部分 23.05 魔改固件会出现依赖缺包或 TProxy/TUN 规则链报错失效）；
- **Linux 内核要求**：要求 Linux Kernel **≥ `5.13`** 及以上原生支持完整 `nftables` socket / tproxy 机制，常见于现代 x86_64 软路由与主流 ARM64 路由器固件（如 R4S/R5S/R6S、MT7981/MT7986 系列设备）。

### 2. Nikki vs OpenClash 架构选型对照表

| 比较指标 | Nikki (`OpenWrt-nikki`) | OpenClash (`vernesong/OpenClash`) |
|---|---|---|
| **界面与架构定位** | **极简轻量现代 `fw4` 适配**，深度还原直接调配 Mihomo 原生配置体验 | **全能老牌大生态**，可视化覆写开关极多、老旧固件兼容性最广 |
| **规则引擎性能开销** | 原生配合 **`.mrs` 二进制规则集**与简洁 `nftables`，内存与 CPU 占用更克制 | 功能开关丰富，若同时开启大量传统列表规则对弱 CPU 较吃力 |
| **迁移切换注意事项** | 同一台路由器上**绝不能同时启用 OpenClash 与 Nikki** 抢接 DNS 53 端口与 TProxy 链；迁入前须完整停用并清理旧插件残留防火墙规则。 | 若目前稳跑于 OpenWrt 23.05 及以下稳定版固件，维持 OpenClash 往往更加稳妥省心。 |

## 安全使用与配置迁移原则

1. **订阅凭据保护**：切勿把含个人 Token 的订阅链接发送给陌生网站做格式转换；如必须转换，应在本地受控环境运行。
2. **仅使用可信官方源**：优先通过上方登记的官方 GitHub Releases 或正版 App Store 产品页获取安装包，本站不托管任何第三方镜像包。
3. **故障排查入口**：遇到启动异常、节点超时或 TUN 冲突时，可配合[网络故障诊断助手](/tools/diagnostics/)分层排查。

## 常见问题解答

### OpenWrt 23.05可以直接使用当前Nikki吗？

当前所查README要求OpenWrt 24.10及以上，不能按当前版本直接承诺兼容23.05；历史版本单独核实。

### Nikki官方下载入口在哪里？

本次核对的项目或产品页为 [https://github.com/nikkinikki-org/OpenWrt-nikki](https://github.com/nikkinikki-org/OpenWrt-nikki) 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。

### Nikki能使用所有机场套餐吗？

不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Nikki当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。
