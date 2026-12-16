---
title: "客户端选型工作台（28款官方核验软件筛选 · 平台/内核/订阅与授权隔离）"
seoTitle: "代理客户端选型工具｜按Windows/macOS/Android/iOS/Linux/OpenWrt筛选28款软件"
description: "100%本地运行客户端筛选器：依照设备平台、网络内核（Mihomo/sing-box/Xray）、配置格式、收费方式及维护状态确定性过滤 28 款代理客户端，无黑盒打分、不采集任何私人凭据。"
categoryLabel: "交互工具工作台 · 客户端选型"
schemaType: "WebApplication"
answerFirst: "本选型工作台直接读取本站 28 款代理客户端结构化核验档案，通过操作系统平台、底层内核、订阅格式与收费模式做确定性布尔过滤。筛选结果绝不输出任何虚构“推荐评分”，且强制标出更名迁移项（如 Mihomo Party 已更名 Clash Party）与归档风险项（如 NekoBox for Android 已于 2026-11-21 归档且官方警示 Google Play 第三方同名风险）。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: 为什么本筛选工具把“操作系统”和“订阅格式”放在一起过滤，而不是只按评分排名？
    answer: 因为决定一款客户端能不能跑通您购买的机场订阅，核心不是所谓网友评分，而是“硬件芯片架构匹配 + 内核支持目标协议 + 订阅格式（YAML vs JSON vs URI）对口”。在本地确定性交集下能精确剔除不兼容项目。
  - question: 选型工作台里如果把平台切到 iOS，为什么结果数量显示为 11 款？其中哪些免费、哪些付费？
    answer: iOS 生态共核验收录了 11 款主流软件。其中 Shadowrocket、Stash 与 Quantumult X 属于海外区 App Store 一次性买断付费应用；Surge 5 属于免费下载含高级内购授权；Potatso 提供月/年订阅或一次性购买；而 Clash Mi、Karing、Hiddify、sing-box (SFI)、Streisand 与 OneClick 则提供对应合法商店或官方开源免费基础获取途径（具体以所属区域商店实时页面为准）。
  - question: 筛选结果为啥明确标注了 NekoBox for Android“已归档”警示，还会留着这条数据？
    answer: 为避免仍在使用旧版或搜索到老教程的安卓用户踩雷。保留实体并显式挂出 2026-11-21 归档公告与 Google Play 第三方接管风险警告，能够引导用户在第一时间平滑迁移到仍在活跃维护的 FlClash、v2rayNG 或 Hiddify。
  - question: 过滤“路由器 / OpenWrt”时，搜出来的 OpenClash、Nikki、HomeProxy 和 PassWall2 怎么选才不踩坑？
    answer: 绝不能混装！首先核对路由器固件系统架构：OpenWrt 24.10 及以上配 firewall4 与 Linux 内核 5.13+ 可评估 Nikki；经典全功能规则社区生态首选 OpenClash；若固件明确是 ImmortalWrt（ARM64/AMD64）且偏爱 sing-box 引擎则选 HomeProxy；偏好节点列表控制选用 PassWall2。
  - question: 这个筛选工具会不会悄悄向外部提交我的电脑系统信息或正在使用的代理 IP？
    answer: 绝对不会。本工具全部逻辑打包在静态 HTML 与本地 Vue 3 前端脚本里，只在您的浏览器内存里对公开 json 做纯前端检索过滤，零后端请求、零表单上传、绝不询问订阅 URL 或密码。
  - question: 选好软件之后，为什么打开官方入口发现有的提供 x64 有的提供 arm64 安装包？
    answer: 例如配备 Apple M1/M2/M3/M4 的 MacBook 以及高通骁龙笔记本必须下载 arm64/aarch64 包以实现原生节能加解密；常规台式机与老款笔记本则用 x64/amd64；安卓近五年旗舰与中端芯片几乎统一选 arm64-v8a。具体下载验签动作可参考对应的平台专题指南。
  - question: 如果我在软件库里选中了免费开源客户端，下一步用什么工具核查自己打算买的机场能导进去？
    answer: 直接跳转使用本站的“订阅兼容性查询工作台”（第二项工具），把刚刚选好的客户端与目标机场品牌放在一起排查“专属软件限制（如快狸月付）”及“资料冲突提示”。
  - question: 客户端维护状态里写着“更名迁移”（例如 Clash Party）是什么意思？
    answer: 代表原作者或核心开发社区只是更改了项目名称和 GitHub 组织路径（原 Mihomo Party 正式更名为 Clash Party，迁移至 mihomo-party-org/clash-party），项目仍在持续开发更新，查阅历史教程时请注意对照新版仓库不要下错源。
---

# 客户端选型工作台

<ClientSelectorWorkbench />

## 一、选型逻辑、数据集透明规范与四维筛选实战指南

本工具页底层绑定本站唯一可审计的 `data/clients.json` 28 款独立软件数据库（最新官方仓库核验日期为 `2026-12-09`）。与网络上常见的广告下载聚合页不同，本工作台采取 **“零评分 + 零网盘托管 + 强制揭示授权归属与维护警告”** 机制：

### 1.1 四大过滤控件背后的真实判定边界

| 工具筛选字段 | 可选范围与数据结构映射 | 严格边界说明（防过度推断） |
|---|---|---|
| **目标平台 (`platforms[]`)** | Windows、macOS、Android、iOS、Linux、OpenWrt | 对同时覆盖跨平台但架构/分发通道特殊的项目（如 Surge Mac 不在 Mac App Store、Nikki 仅限 OpenWrt 24.10+）均有独立说明提示。 |
| **底层内核 (`cores[]`)** | `Mihomo`、`sing-box`、`Xray / v2fly`、独立专有引擎 | **底层内核决定协议上限**：导入 VLESS / Reality / Hysteria 2 / AnyTLS 时必须避开早已删库归档的原版 Clash 核心。 |
| **配置生态 (`configFormats[]`)** | `Clash YAML`、`sing-box JSON`、`Base64 URI`、`Conf` | 同协议不代表同格式！例如选定 `sing-box for iOS (SFI)` 就要求机场提供原生 JSON 或经本地可靠工具转化，无法直接生吞 Clash YAML。 |
| **授权与分发 (`pricingModel`)** | 开源免费 (GPL-3.0 / AGPL-3.0)、买断付费、混合内购 | 所有工具自身 **100% 不附带任何境外服务器流量**；收费软件的授权费仅交付软件开发者（详见[软件与服务拆账专题](/subscription/client-provider-relation/)）。 |

### 1.2 三类典型人群的确定性快速勾选配方

1. **普通跨端办公人群（Windows/Mac + iPhone/Android）**：
   - 在桌面勾选 `Windows` 或 `macOS` + `Mihomo` → 锁定 **[Clash Verge Rev](/clients/clash-verge-rev/)** 或 **[FlClash](/clients/flclash/)**；
   - 安卓勾选 `Android` + `Mihomo` → 锁定 **[FlClash](/clients/flclash/)** 或 **[Clash Meta for Android](/clients/clash-meta-for-android/)**；
   - 苹果 iOS 勾选 `iOS` + `Clash YAML` → 锁定 **[Stash](/clients/stash/)** 或 **[Clash Mi](/clients/clash-mi/)**（若追求通吃各格式与低买断门槛则选 **[Shadowrocket](/clients/shadowrocket/)**）。
2. **Linux 无桌面 NAS / 软路由部署**：
   - 勾选 `Linux` → 无桌面远程浏览器控制台评估 **[v2rayA](/clients/v2raya/)**；
   - 勾选 `OpenWrt` → 根据硬件固件年分和 `firewall4` 条件在 **[OpenClash](/clients/openclash/)**、**[Nikki](/clients/nikki/)**、**[HomeProxy](/clients/homeproxy/)**、**[PassWall2](/clients/passwall2/)** 之间择一（动手前必看[软路由专题前置核对指南](/software/router/)）。
3. **重度协议与自建节点极客**：
   - 勾选 `Xray` 或 `sing-box` → 桌面 **[v2rayN](/clients/v2rayn/)** / 移动 **[v2rayNG](/clients/v2rayng/)**、**[Hiddify](/clients/hiddify/)**、**[Karing](/clients/karing/)**。

## 二、选中客户端后的安全下载验签两步动作

无论工作台帮您定位到哪一款开源软件，前往官方页面点击下载后，建议多花 15 秒验证其完整官方身份：
```bash
# macOS / Linux 校验官方下载 DMG 或 AppImage 的 SHA-256 指纹
shasum -a 256 ~/Downloads/客户端安装包名
```
```powershell
# Windows PowerShell 计算 SHA-256 指纹并对照官方 GitHub Release SHA256 值
Get-FileHash "$env:USERPROFILE\Downloads\客户端安装包名" -Algorithm SHA256
```

## 三、不同硬件生态“踩坑避雷对照表”与迁移替代路径

即使在工作台上勾选出看似正确的系统，仍有不少读者会在“版本分支”和“架构差异”上反复折腾。选定前对照本表复核：

| 常见硬件或旧版本误选坑 | 真实后果与症状 | 工作台推荐替换路线（均 100% 开源或正版商店获取） |
|---|---|---|
| **M1/M2/M3/M4 Mac 误装 x86_64/x64 版** | 触发 Rosetta 转译，全速下载风扇狂吼、电池续航掉半、偶发卡慢 | 下载文件名带 **`arm64` / `aarch64` / `Universal`** 的官方原包（[macOS 专题](/software/macos/)）。 |
| **Apple 设备还停在 ClashX / 原版 Clash** | 无法识别 VLESS、XTLS Reality、Hysteria 2 与 AnyTLS，导入节点缺半或报错误 | 立即保留订阅链接并迁移至持续活跃更新的 **Clash Verge Rev** 或 **Stash**（macOS/iOS）。 |
| **Android 搜索下载到 NekoBox for Android** | 原项目已于 `2026-11-21` 归档，且商店同名版本已被第三方接管带来信任风险 | 立刻停用商店第三方版并卸载迁往 GitHub 官方发布的 **FlClash**、**v2rayNG** 或 **Hiddify**。 |
| **OpenWrt 旧固件硬装 Nikki** | Nikki 明确依赖 OpenWrt 24.10+ / 内核 5.13+ / firewall4，老系统依赖全面报错 | 经典固件改用 **OpenClash**；ImmortalWrt ARM64/x64 原生 sing-box 用户可选 **HomeProxy**。 |
| **精简版 Win10/11 运行 Tauri 客户端白屏** | 缺乏 Edge WebView2 组件导致窗口无法渲染界面 | 补装微软官方 WebView2 Evergreen Bootstrapper，或暂用无 WebView 依赖的 **FlClash** (Flutter) / **v2rayN**。 |

## 四、联动下一步工作台与专题直达

- 选定软件后 → 立即打开[订阅兼容性查询工作台](/tools/compatibility/)确认目标机场是否给对应订阅
- 计算预算前 → 打开[软件费用与服务费比较器](/tools/software-cost/)拆分账单
- 查看六大系统安装完整攻略 → [Windows](/software/windows/) · [macOS](/software/macos/) · [Android](/software/android/) · [iOS](/software/ios/) · [Linux](/software/linux/) · [路由器](/software/router/)

## 五、常见问题解答

### 为什么本筛选工具把“操作系统”和“订阅格式”放在一起过滤，而不是只按评分排名？

因为决定一款客户端能不能跑通您购买的机场订阅，核心不是所谓网友评分，而是“硬件芯片架构匹配 + 内核支持目标协议 + 订阅格式（YAML vs JSON vs URI）对口”。在本地确定性交集下能精确剔除不兼容项目。

### 选型工作台里如果把平台切到 iOS，为什么结果数量显示为 11 款？其中哪些免费、哪些付费？

iOS 生态共核验收录了 11 款主流软件。其中 Shadowrocket、Stash 与 Quantumult X 属于海外区 App Store 一次性买断付费应用；Surge 5 属于免费下载含高级内购授权；Potatso 提供月/年订阅或一次性购买；而 Clash Mi、Karing、Hiddify、sing-box (SFI)、Streisand 与 OneClick 则提供对应合法商店或官方开源免费基础获取途径（具体以所属区域商店实时页面为准）。

### 筛选结果为啥明确标注了 NekoBox for Android“已归档”警示，还会留着这条数据？

为避免仍在使用旧版或搜索到老教程的安卓用户踩雷。保留实体并显式挂出 2026-11-21 归档公告与 Google Play 第三方接管风险警告，能够引导用户在第一时间平滑迁移到仍在活跃维护的 FlClash、v2rayNG 或 Hiddify。

### 过滤“路由器 / OpenWrt”时，搜出来的 OpenClash、Nikki、HomeProxy 和 PassWall2 怎么选才不踩坑？

绝不能混装！首先核对路由器固件系统架构：OpenWrt 24.10 及以上配 firewall4 与 Linux 内核 5.13+ 可评估 Nikki；经典全功能规则社区生态首选 OpenClash；若固件明确是 ImmortalWrt（ARM64/AMD64）且偏爱 sing-box 引擎则选 HomeProxy；偏好节点列表控制选用 PassWall2。

### 这个筛选工具会不会悄悄向外部提交我的电脑系统信息或正在使用的代理 IP？

绝对不会。本工具全部逻辑打包在静态 HTML 与本地 Vue 3 前端脚本里，只在您的浏览器内存里对公开 json 做纯前端检索过滤，零后端请求、零表单上传、绝不询问订阅 URL 或密码。

### 选好软件之后，为什么打开官方入口发现有的提供 x64 有的提供 arm64 安装包？

例如配备 Apple M1/M2/M3/M4 的 MacBook 以及高通骁龙笔记本必须下载 arm64/aarch64 包以实现原生节能加解密；常规台式机与老款笔记本则用 x64/amd64；安卓近五年旗舰与中端芯片几乎统一选 arm64-v8a。具体下载验签动作可参考对应的平台专题指南。

### 如果我在软件库里选中了免费开源客户端，下一步用什么工具核查自己打算买的机场能导进去？

直接跳转使用本站的“订阅兼容性查询工作台”（第二项工具），把刚刚选好的客户端与目标机场品牌放在一起排查“专属软件限制（如快狸月付）”及“资料冲突提示”。

### 客户端维护状态里写着“更名迁移”（例如 Clash Party）是什么意思？

代表原作者或核心开发社区只是更改了项目名称和 GitHub 组织路径（原 Mihomo Party 正式更名为 Clash Party，迁移至 mihomo-party-org/clash-party），项目仍在持续开发更新，查阅历史教程时请注意对照新版仓库不要下错源。
