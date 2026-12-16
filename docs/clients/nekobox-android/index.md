---
title: "NekoBox for Android下载与使用指南"
seoTitle: "NekoBox for Android下载与使用指南：历史客户端、维护归档及迁移"
h1: "NekoBox for Android客户端详解：历史客户端、维护归档及迁移、安装条件与常见问题"
description: "了解NekoBox for Android的官方入口、历史客户端、维护归档及迁移、支持平台、配置兼容性、安装前检查及故障排查，区分软件功能与机场订阅服务，依据官方资料核对版本。"
categoryLabel: "客户端软件档案"
dataStatus: "vendor_reported"
schemaType: "SoftwareApplication"
softwareApp:
  operatingSystem: "Android"
answerFirst: "NekoBox for Android是面向Android的网络配置与连接管理软件档案。本文重点研究历史客户端、维护归档及迁移，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原项目于2026-11-21归档；原资料亦记录其同名Google Play版本被第三方控制的警告。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: "现在还适合把NekoBox列为首选吗？"
    answer: "不宜无条件推荐原归档项目。可保留历史资料与合法迁移指南，其他同名或分叉项目须单独验证。"
  - question: "NekoBox for Android官方下载入口在哪里？"
    answer: "本次核对的项目或产品页为https://github.com/MatsuriDayo/NekoBoxForAndroid。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。"
  - question: "NekoBox for Android能使用所有机场套餐吗？"
    answer: "不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及NekoBox for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。"
---

> 维护状态警示： NekoBox for Android 原 GitHub 仓库已于 2026-11-21 归档，且官方曾特别警告不要下载第三方控制的同名 Google Play 版本。建议新用户优先考虑仍在活跃维护的 [v2rayNG](/clients/v2rayng/)、[FlClash](/clients/flclash/) 或 [Hiddify](/clients/hiddify/)。

# NekoBox for Android客户端详解：历史客户端、维护归档及迁移、安装条件与常见问题

> 软件独立研究方向： 历史客户端、维护归档及迁移 · 官方入口核对日期： 2026-12-09

## 软件基础档案与核心参数

| 档案字段 | 核验记录内容 |
|---|---|
| **客户端名称与别名** | NekoBox for Android / NekoBox |
| **支持平台** | Android（原文范围：Android） |
| **底层网络内核** | sing-box |
| **支持协议范围** | VLESS、VMess、Trojan、Shadowsocks、Hysteria 2 |
| **配置与订阅格式** | URI/Base64、sing-box JSON |
| **软件授权与价格** | 开源免费 (GPL-3.0) |
| **官方项目 / 商店入口** | [https://github.com/MatsuriDayo/NekoBoxForAndroid](https://github.com/MatsuriDayo/NekoBoxForAndroid) |

事实补充与版本动态： 原项目于2026-11-21归档；原资料亦记录其同名Google Play版本被第三方控制的警告。

## 客户端与服务商费用边界

购买或下载 **NekoBox for Android** 仅解决“本地网络配置与代理连接管理软件”问题，软件本身**不包含任何节点或流量服务**。使用前需要准备兼容该软件配置格式（URI/Base64、sing-box JSON）的合法机场订阅或自建节点配置。

## 分平台安装前核验清单

- **Android 核查要点**：核对设备 CPU ABI（如 `arm64-v8a`）与官方包名；切勿从第三方聚合下载站安装来历不明的同名 APK。

## 常见机场品牌兼容状态参考

| 服务品牌 | 商业定位 | 兼容性状态 | 备注与限制 |
|---|---|---|---|
| [无忧链接](/brands/worryfree/) | 其他收录 | 资料冲突 | [注意：该客户端已于2026-11-21归档] 原始资料存在冲突：详细正文标注专属客户端登录，旧汇总曾提及第三方订阅，需购买前核实。 |
| [Firefly](/brands/firefly/) | 其他收录 | 资料冲突 | [注意：该客户端已于2026-11-21归档] 原始资料存在冲突：详细正文标注专属客户端登录，旧汇总曾提及第三方订阅，需购买前核实。 |

## 安全使用与配置迁移原则

1. **订阅凭据保护**：切勿把含个人 Token 的订阅链接发送给陌生网站做格式转换；如必须转换，应在本地受控环境运行。
2. **仅使用可信官方源**：优先通过上方登记的官方 GitHub Releases 或正版 App Store 产品页获取安装包，本站不托管任何第三方镜像包。
3. **故障排查入口**：遇到启动异常、节点超时或 TUN 冲突时，可配合[网络故障诊断助手](/tools/diagnostics/)分层排查。

## 常见问题解答

### 现在还适合把NekoBox列为首选吗？

不宜无条件推荐原归档项目。可保留历史资料与合法迁移指南，其他同名或分叉项目须单独验证。

### NekoBox for Android官方下载入口在哪里？

本次核对的项目或产品页为 [https://github.com/MatsuriDayo/NekoBoxForAndroid](https://github.com/MatsuriDayo/NekoBoxForAndroid) 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。

### NekoBox for Android能使用所有机场套餐吗？

不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及NekoBox for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。
