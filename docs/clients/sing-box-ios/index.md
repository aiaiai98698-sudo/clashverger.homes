---
title: "sing-box for iOS下载与使用指南"
seoTitle: "sing-box for iOS下载与使用指南：Apple官方客户端、配置及分发状态"
h1: "sing-box for iOS客户端详解：Apple官方客户端、配置及分发状态、安装条件与常见问题"
description: "了解sing-box for iOS的官方入口、Apple官方客户端、配置及分发状态、支持平台、配置兼容性、安装前检查及故障排查，区分软件功能与机场订阅服务，依据官方资料核对版本。"
categoryLabel: "客户端软件档案"
dataStatus: "vendor_reported"
schemaType: "SoftwareApplication"
softwareApp:
  operatingSystem: "iOS / iPadOS"
answerFirst: "sing-box for iOS是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究Apple官方客户端、配置及分发状态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: "找不到旧名称的sing-box应用怎么办？"
    answer: "先检查项目官方Apple分发文档及当前商店入口；不能仅凭名称安装同名应用，也不建议使用来历不明的安装包。"
  - question: "sing-box for iOS官方下载入口在哪里？"
    answer: "本次核对的项目或产品页为https://sing-box.sagernet.org/clients/apple/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。"
  - question: "sing-box for iOS能使用所有机场套餐吗？"
    answer: "不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for iOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。"
---

# sing-box for iOS客户端详解：Apple官方客户端、配置及分发状态、安装条件与常见问题

> 软件独立研究方向： Apple官方客户端、配置及分发状态 · 官方入口核对日期： 2026-12-09

## 软件基础档案与核心参数

| 档案字段 | 核验记录内容 |
|---|---|
| **客户端名称与别名** | SFI / sing-box（SFI） |
| **支持平台** | iOS / iPadOS（原文范围：iOS/iPadOS） |
| **底层网络内核** | sing-box |
| **支持协议范围** | VLESS、VMess、Trojan、Shadowsocks、Hysteria 2 |
| **配置与订阅格式** | sing-box JSON |
| **软件授权与价格** | 开源/免费分发（以Apple官方文档为准） |
| **官方项目 / 商店入口** | [https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/) |

事实补充与版本动态： 官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。

## 客户端与服务商费用边界

购买或下载 **sing-box for iOS** 仅解决“本地网络配置与代理连接管理软件”问题，软件本身**不包含任何节点或流量服务**。使用前需要准备兼容该软件配置格式（sing-box JSON）的合法机场订阅或自建节点配置。

## 分平台安装前核验清单

- **iOS / iPadOS 核查要点**：注意区分外区 App Store 上架地区与收费模式（部分软件为一次性付费或应用内购买），本站严禁共享账号或越狱破解包。

## 常见机场品牌兼容状态参考

| 服务品牌 | 商业定位 | 兼容性状态 | 备注与限制 |
|---|---|---|---|
| [无忧链接](/brands/worryfree/) | 其他收录 | 资料冲突 | 原始资料存在冲突：详细正文标注专属客户端登录，旧汇总曾提及第三方订阅，需购买前核实。 |
| [Firefly](/brands/firefly/) | 其他收录 | 资料冲突 | 原始资料存在冲突：详细正文标注专属客户端登录，旧汇总曾提及第三方订阅，需购买前核实。 |

## 安全使用与配置迁移原则

1. **订阅凭据保护**：切勿把含个人 Token 的订阅链接发送给陌生网站做格式转换；如必须转换，应在本地受控环境运行。
2. **仅使用可信官方源**：优先通过上方登记的官方 GitHub Releases 或正版 App Store 产品页获取安装包，本站不托管任何第三方镜像包。
3. **故障排查入口**：遇到启动异常、节点超时或 TUN 冲突时，可配合[网络故障诊断助手](/tools/diagnostics/)分层排查。

## 常见问题解答

### 找不到旧名称的sing-box应用怎么办？

先检查项目官方Apple分发文档及当前商店入口；不能仅凭名称安装同名应用，也不建议使用来历不明的安装包。

### sing-box for iOS官方下载入口在哪里？

本次核对的项目或产品页为 [https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/) 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。

### sing-box for iOS能使用所有机场套餐吗？

不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for iOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。
