---
title: "订阅兼容性查询工作台（34家机场 × 28款客户端 · 五态确定性判定）"
seoTitle: "Clash订阅兼容性查询｜34家机场是否支持Clash Verge Rev/Shadowrocket/软路由核对"
description: "一对一核查 34 家收录品牌与 28 款主流客户端的真实兼容结论：明确划分完全支持、仅限一次性套餐（如快狸）、专属软件限定、资料存在冲突（如无忧链接/Firefly）与待核实五种客观状态。"
categoryLabel: "交互工具工作台 · 兼容性核查"
schemaType: "WebApplication"
answerFirst: "在买单前花 10 秒使用本兼容性查询器，能彻底杜绝“付完款才发现给的链接导入不了 Clash / 路由器或小火箭”。工具严格依据统一数据库的五态兼容模型输出：不会因某个品牌未明确填写软件名单就将其盲判为“不支持”或“完全兼容”，并且会清晰弹出快狸（仅限一次性支持）、无忧链接与 Firefly（存在冲突记录）的重点提醒。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: 兼容性查询输出里的五种状态（支持、条件支持、资料冲突、仅限专属、待核实）分别如何决策？
    answer: 1)“资料明确支持”代表资料清晰列出开放 Clash/Shadowrocket 等第三方订阅（只需核对所用版本为 Mihomo 核心）；2)“条件支持”（代表案例快狸）必须看清其限定条件（仅一次性包给第三方订阅，月付限自研）；3)“资料冲突”（无忧链接、Firefly）说明同一品牌不同源文档矛盾，下单前必向官服求证；4)“仅限专属客户端”代表无法导入 Clash 与 OpenWrt 软路由；5)“待核实”即已知缺少资料，切勿臆测。
  - question: 为什么我查询快狸搭配 Clash Verge Rev 时提示“条件支持 / 仅限一次性套餐”？
    answer: 根据冲突台账 CF-003 核对，快狸常规五档月付产品锁定使用自家专属客户端登录认证，仅在购买其一次性流量包时才开放第三方 Clash 与 Shadowrocket 订阅接口。工具特别做此高亮是为了防止打算买月付塞进软路由或 Clash Verge Rev 的读者踩空。
  - question: 查询框里如果选“光速云 + Clash Verge Rev / Shadowrocket / OpenClash”，结论为何要求注意内核？
    answer: 第一主推光速云专项文档明确提供自研端与 Clash/Shadowrocket 第三方订阅双支持，但它包含 VLESS 及实测中出现的 AnyTLS 等现代协议。因此只要在客户端使用支持新版 Mihomo 内核的 Clash Verge Rev、FlClash 或 OpenClash（或最新版 Shadowrocket / Stash），均可适配；停更的原版旧 Clash 核心无法识别 VLESS。
  - question: 为什么“待核实”品牌在工具里不被直接判定为“不支持（红叉）”？
    answer: 严守事实治理原则：“未知不等于不支持，也不等于默认可用”。当部分品牌（如微风网络、U1S1、唯兔云、二猫云等）原始记录未完整提供到具体每一款第三方软件名录时，系统如实展示待核实与建议下单前查看后台提示，绝不替用户胡乱猜测下结论。
  - question: 这款工具怎么不直接让我贴入自己买的真实订阅链接测试一下兼不兼容？
    answer: 这是本站最高安全与隐私隔离底线。任何在公网上声称能“粘贴真实订阅链接一键诊断格式兼容性”的网页，都会在服务器端或脚本层接触到您私密 Token；我们仅基于公开品牌与客户端特性元数据提供无凭据风险的纯本地规则查验。
  - question: 如果某机场支持第三方 Clash YAML，那我用 Stash、Clash Mi 或 Karing 也全部 100% 通用吗？
    answer: Clash Verge Rev、FlClash、Clash Mi 与 Stash 均高度兼容主流 Mihomo/Clash YAML 规则体系；Karing 虽然也宣称兼容 Clash 路由，但其底层为 sing-box，极少数极端自定义 Mihomo 字段或脚本覆写可能有微小差别；而原生 sing-box (SFI/SFA) 或 Quantumult X 则各自需要对应专属订阅格式，无法直接读取标准 Clash YAML。
  - question: 路由器 OpenWrt 下的 Nikki 和 HomeProxy 怎么在这个工具里看兼容度？
    answer: 选择对应软路由插件时，除了确认目标机场开放第三方订阅并支持相应格式（Nikki/OpenClash 需 Clash YAML，HomeProxy 偏向原生 sing-box 体系）外，工具同时会提醒检查硬件固件前置条件（如 Nikki 强要求 OpenWrt 24.10+ + 内核 5.13+ + firewall4）。
  - question: 如果我在目标机场官网看到最新已经增加支持某款客户端，如何通知本站修正数据库？
    answer: 您可以通过关于页面或底部的反馈入口 Telegram @XXFF555333 提交官方最新支持截图或变更说明，核验后本站将同步更新 `data/compatibility.json` 并留存修订时间戳。
---

# 订阅兼容性查询工作台

<SubscriptionCompatibilityLookup />

## 一、五态兼容模型工程依据与典型冲突剖析

订阅能不能顺利跑通，是一场 **`客户端所属内核 + 格式标准` 与 `机场服务商订阅策略`** 的双边匹配。很多用户失败的唯一原因就是拿“只看某一方单边参数”去猜测另一方。

### 1.1 五种确定性查询结论及其行动建议

| 工具判定输出结论 | 底层数据库归因标记 | 代表品牌举例 | 消费者的正确下单动作 |
|---|---|---|---|
| **资料支持 / 双通道可用** | `dual_proprietary_and_third_party` 或 `third_party_subscription` | [光速云](/brands/guangsuyun/)、暮光加速、大佬云、星岛梦、速界、光年梯、小明 Cloud | **最稳妥绿灯区间**：确认您选择的客户端版本搭载最新 Mihomo / sing-box / Xray 现代核心，即可直接买月付验证。 |
| **特定条件受限（必须看准周期）** | `conditional_onetime_only` (`CF-003`) | [快狸](/brands/kuaili/) | **警惕条件开关**：仅购买对应允许开放的特定周期（如一次性包），**严禁把受限的常规月付买来给 Clash / 路由器用**。 |
| **资料存在明显冲突（务必查核官网）** | `conflict_proprietary_vs_sub` (`CF-004` / `CF-005`) | [无忧链接](/brands/worryfree/)、[Firefly](/brands/firefly/) | **禁止直接下单假设可用**：两家详细正文均主张使用专属客户端、但旧表出现不同口径，买之前务必确认当前结算面规则。 |
| **仅限自研专属软件（闭源绑定）** | `proprietary_only` | 飞猫云（主打专属）、极连云部分记载、隐形人、灵猫网络、SOGO云、闪跃、全球云、梯子云 | 如果您的目标环境是 OpenClash/Nikki 软路由、Linux 无桌面或仅靠 App Store 小火箭，**请立即跳过改选第三方兼容品牌**。 |
| **暂缺明细或属历史停更档案** | `unknown` / `historical` | 部分品牌未列明具体端名单；以及宇宙云等 4 家历史档案 | 历史档案已排除出推荐；缺明细品牌先花最低月付成本（或客服核实后）再导入测试。 |

### 1.2 三步在购前完成零返工校验流水线
1. 用左侧 **[客户端选型工作台](/tools/client-selector/)** 定下您手中电脑、手机和路由器分别打算装哪款开源或正版软件；
2. 回到本页勾选该软件，遍历挑选候选机场品牌——特别留意提示黄色风险、条件限制或冲突标签的条目；
3. 前往对应品牌详情页确认**支持该协议所需的核心最低版本**（如确认包含 VLESS/AnyTLS 协议时，客户端核心不可停留在过期老版 Clash）。

## 二、常见“看似不兼容、其实只需要三步微调”的工程误判场景

许多用户查出机场标注了“支持第三方 Clash”，但自己下载导入却依然失败——不要直接认定资料有误，先排查这四类经典软硬件细节冲突：

1. **订阅链接 `User-Agent` 协商错配**：机场后台针对浏览器访问返回 Base64 纯节点链接、针对 Clash 客户端才吐出完整 YAML。如果默认导入报错 `cannot unmarshal string`，把客户端订阅设置里的 UA 手动锁成 `clash-verge/v2.0.0` 再更新。
2. **协议代际过旧引发核心拒收**：例如第一主推光速云及多家升级后的服务包含了 **VLESS** 或较新 **AnyTLS** 节点。如果仍使用早已删库停止更新的老版 Clash 核心，客户端会自动过滤或启动即崩溃——只需升级为搭载最新 **Mihomo / sing-box** 核心的客户端。
3. **周期级权限定制冲突（最典型的 `CF-003`）**：例如快狸的档案明文写明了“月付限自研客户端、仅一次性套餐开放 Clash/Shadowrocket 订阅”。买错月付档就算改用什么内核也拿不到通用订阅 URL。
4. **“待核实 (`unknown`)” 品牌切忌一次性买长期年付**：当查询显示尚缺少具体某款客户端测试名单时，正确的策略永远是先花 15–30 元测试最短单月档位并在实战电脑端亲自跑通后再续费。

## 三、常用兼容与配置修复延伸专题

- 遇到支持第三方却提示 `invalid YAML` / 格式有误？阅读[订阅格式兼容性研究](/subscription/format-compatibility/)
- 查核全部自研限制品牌与避坑逻辑 → [自研专属客户端 vs 通用订阅专题](/software/proprietary-clients/)
- 进入主推双支持代表品牌核验实时状态 → <a href="https://sahude.gsyvipaff.com/#/?code=keqgvT5Y" target="_blank" rel="nofollow sponsored noopener">访问光速云注册页面</a>（含推广链接，通过链接注册可能为本站带来佣金；支持自研与 Clash/Shadowrocket 第三方订阅）

## 四、常见问题解答

### 兼容性查询输出里的五种状态（支持、条件支持、资料冲突、仅限专属、待核实）分别如何决策？

1)“资料明确支持”代表资料清晰列出开放 Clash/Shadowrocket 等第三方订阅（只需核对所用版本为 Mihomo 核心）；2)“条件支持”（代表案例快狸）必须看清其限定条件（仅一次性包给第三方订阅，月付限自研）；3)“资料冲突”（无忧链接、Firefly）说明同一品牌不同源文档矛盾，下单前必向官服求证；4)“仅限专属客户端”代表无法导入 Clash 与 OpenWrt 软路由；5)“待核实”即已知缺少资料，切勿臆测。

### 为什么我查询快狸搭配 Clash Verge Rev 时提示“条件支持 / 仅限一次性套餐”？

根据冲突台账 CF-003 核对，快狸常规五档月付产品锁定使用自家专属客户端登录认证，仅在购买其一次性流量包时才开放第三方 Clash 与 Shadowrocket 订阅接口。工具特别做此高亮是为了防止打算买月付塞进软路由或 Clash Verge Rev 的读者踩空。

### 查询框里如果选“光速云 + Clash Verge Rev / Shadowrocket / OpenClash”，结论为何要求注意内核？

第一主推光速云专项文档明确提供自研端与 Clash/Shadowrocket 第三方订阅双支持，但它包含 VLESS 及实测中出现的 AnyTLS 等现代协议。因此只要在客户端使用支持新版 Mihomo 内核的 Clash Verge Rev、FlClash 或 OpenClash（或最新版 Shadowrocket / Stash），均可适配；停更的原版旧 Clash 核心无法识别 VLESS。

### 为什么“待核实”品牌在工具里不被直接判定为“不支持（红叉）”？

严守事实治理原则：“未知不等于不支持，也不等于默认可用”。当部分品牌（如微风网络、U1S1、唯兔云、二猫云等）原始记录未完整提供到具体每一款第三方软件名录时，系统如实展示待核实与建议下单前查看后台提示，绝不替用户胡乱猜测下结论。

### 这款工具怎么不直接让我贴入自己买的真实订阅链接测试一下兼不兼容？

这是本站最高安全与隐私隔离底线。任何在公网上声称能“粘贴真实订阅链接一键诊断格式兼容性”的网页，都会在服务器端或脚本层接触到您私密 Token；我们仅基于公开品牌与客户端特性元数据提供无凭据风险的纯本地规则查验。

### 如果某机场支持第三方 Clash YAML，那我用 Stash、Clash Mi 或 Karing 也全部 100% 通用吗？

Clash Verge Rev、FlClash、Clash Mi 与 Stash 均高度兼容主流 Mihomo/Clash YAML 规则体系；Karing 虽然也宣称兼容 Clash 路由，但其底层为 sing-box，极少数极端自定义 Mihomo 字段或脚本覆写可能有微小差别；而原生 sing-box (SFI/SFA) 或 Quantumult X 则各自需要对应专属订阅格式，无法直接读取标准 Clash YAML。

### 路由器 OpenWrt 下的 Nikki 和 HomeProxy 怎么在这个工具里看兼容度？

选择对应软路由插件时，除了确认目标机场开放第三方订阅并支持相应格式（Nikki/OpenClash 需 Clash YAML，HomeProxy 偏向原生 sing-box 体系）外，工具同时会提醒检查硬件固件前置条件（如 Nikki 强要求 OpenWrt 24.10+ + 内核 5.13+ + firewall4）。

### 如果我在目标机场官网看到最新已经增加支持某款客户端，如何通知本站修正数据库？

您可以通过关于页面或底部的反馈入口 Telegram @XXFF555333 提交官方最新支持截图或变更说明，核验后本站将同步更新 data/compatibility.json 并留存修订时间戳。
