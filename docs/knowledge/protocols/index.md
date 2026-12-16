---
title: "代理传输协议：VLESS、Trojan、Shadowsocks、Hysteria 2 与 AnyTLS 全解"
seoTitle: "代理协议解析｜VLESS Reality、Trojan、Shadowsocks、Hysteria 2 与 AnyTLS 区别"
description: "从传输层承载（TCP vs QUIC/UDP）、TLS 握手特征、系统时钟敏感度、移动设备耗电及抗封锁机理深度拆解 Shadowsocks、VMess、VLESS Reality、Trojan、Hysteria 2、TUIC 与 AnyTLS。"
categoryLabel: "网络技术百科 · 代理协议"
schemaType: "TechArticle"
answerFirst: "网络传输协议决定客户端与代理节点之间如何握手鉴权、如何封装加密数据以及是否抵抗深包检测。协议没有绝对的“谁一定比谁快”：内网专线场景下 Shadowsocks/Trojan 极为轻快省电；公网直连抗干扰最突出的是 VLESS Reality；跨境高丢包环境则常由基于 UDP QUIC 的 Hysteria 2 发挥优势，但在严格限速 UDP 的校园网或移动夜网环境下又不如 TCP/TLS 稳定。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: 为什么很多机场宣传采用 VLESS 协议，买了之后在旧版 Clash 客户端上导入不了？
    answer: 原版老旧 Clash 内核从未支持过 VLESS 协议。看到节点使用了 VLESS（包含 WS/gRPC/Reality）或 Hysteria 2 时，本地客户端必须升级切换为搭载 Mihomo、sing-box 或 Xray-core 的现代客户端（如 Clash Verge Rev、FlClash、v2rayN、Shadowrocket 或 Stash）。
  - question: Hysteria 2 协议一定比 Shadowsocks 或 VLESS 更快吗？
    answer: 不一定。Hysteria 2 基于 QUIC (UDP) 与自定义积极拥塞控制（类似暴力抗丢包发包机制），在跨境公网丢包率高达 10%–20% 的劣质线路上确实可能把单线程速度抬高数倍；但如果您的本地校园网、企业网或夜间运营商对 UDP 443 进行了严厉限速甚至阻断（QoS），Hysteria 2 反而会表现卡顿甚至连不上，此时基于 TCP/TLS 的 VLESS 或 Trojan 更稳。
  - question: 什么是 VLESS 的 XTLS Vision 和 Reality 特性？为什么这么热门？
    answer: 普通 TLS-in-TLS（代理流量自身加密外层再嵌套 TLS 加密）存在特有的握手数据包长度特征。XTLS Vision 会检测内层是否为常规 TLS 并及时解除双重加密冗余以提升吞吐；而 Reality 允许节点伪装借用真实知名外部站点的合法 TLS 证书特征，无需自备域名和证书即可让公网防火墙难以识别。
  - question: VMess 协议现在还有什么最容易踩的致命坑？
    answer: 系统时钟强校验。VMess 设计了防重放攻击的时间戳验证机制：客户端设备电脑/手机本地时间与标准协调世界时间（UTC）或北京时间相差只要超过 90 秒，服务器会直接静默丢弃请求导致所有节点全线超时。出现节点莫名全红时第一时间检查系统自动校时。
  - question: 为什么许多 IEPL/IPLC 内网专线机场反而还在主力使用 Shadowsocks（SS）？
    answer: 因为在运营商点对点点播或深港/沪日内网专线干线上，流量本身绕开了公网国际入口的常规深度协议特征检测。选用极简高效的 AEAD / SS-2022 协议不仅能最大化榨干物理网卡加解密性能、降低极轻微的握手延迟，在手机设备上也比嵌套多层 TLS 的重型协议更加省电。
  - question: 什么情况下必须确认协议支持“UDP Relay（UDP 转发）”？
    answer: "普通浏览器浏览网页、看油管与使用文字 AI 对话主要依赖 TCP；但如果您需要通过节点玩 Nintendo Switch / PS5 / PC 联机游戏语音、进行 Telegram 音视频实时通话、或者使用某些基于 QUIC 的服务，则节点协议（如 SS / Trojan / Hysteria 2 / TUIC）与本地 YAML 配置中必须同时满足支持 UDP 转发（`udp: true`）。"
  - question: AnyTLS 协议是什么？在部分实测图里看到它需要准备什么版本的软件？
    answer: AnyTLS 是近期面向缓解特定 TLS 内部握手周期流特征而演进出的新型 TLS 封装传输协议（例如本站归档的 2026-08-19 实测组图里便已出现 VLESS/AnyTLS 70 节点测试批次）。由于属较新协议标准，必须保证 Clash Verge Rev 内的 Mihomo 核心或 sing-box 升级至合入了对应支持 PR 的新版本方可正常解析使用。
  - question: “协议支持”和“套餐能导入 Clash 订阅”能画等号吗？
    answer: 绝对不能。协议（比如 VLESS）只规定了两点之间的流量怎样加密；而机场后台下发配置列表采用的是格式规范（Clash YAML vs Base64 URI vs sing-box JSON）。如果某自研机场虽然底层走 Trojan，却把账号封死在自家闭源客户端不开放链接，通用 Clash 客户端依然无法使用。
---

# 代理传输协议：VLESS、Trojan、Shadowsocks、Hysteria 2 与 AnyTLS 全解

> **技术中立声明：** 协议决定“数据怎样加密传出去”，而不自带物理带宽；协议选择必须结合底层线路特性（内网专线 vs 公网直连 vs 校园 UDP 受限网）与客户端内核支持版本综合考量。

<ObservatoryChartSuite mode="cores" />

## 一、主流七大加密传输协议核心原理与工程属性全景表

| 协议体系 | 底层传输承载 | 伪装与抗检测逻辑 | 时钟敏感度 | 加解密功耗 & 适合网络环境 |
|---|---|---|---|---|
| **Shadowsocks (AEAD / 2022)** | TCP + UDP | 纯对称加密流，无原生外层 TLS；SS-2022 引入更严格时间戳与前置校验防主动探测 | 低（SS-2022 要求准时） | **极轻省电**。最适配 IEPL/IPLC 专线隧道转发及低性能嵌入式软路由芯片。 |
| **VMess (+ WS/gRPC + TLS)** | TCP / HTTP | 可套用 WebSocket/gRPC 经由 Cloudflare CDN 代理转发隐藏真实落地机 | **极高（±90 秒内必对齐）** | 偏中。曾为 V2Ray 主力，如今在多跳直连中逐渐让位给更轻的 VLESS 与 Trojan。 |
| **Trojan (over TLS)** | **TCP 443** | 彻底模仿正常 HTTPS 服务器（TLS 1.3），先验证哈希密码，非合法密码请求无缝转发给伪装网站 | 低（常规校时） | 稳健中庸。高度兼容几乎所有新老现代客户端及严格企业/校园防火墙放行策略。 |
| **VLESS + XTLS Vision** | TCP 443 | 无冗余二次加密，内层 TLS 流量直接透传免除 TLS-in-TLS 指纹膨胀 | 低 | 吞吐损耗极小、抗检测力强；**需 Mihomo / sing-box / Xray 现代核心方能解析**。 |
| **VLESS + Reality** | TCP 443 | 无需购买域名与配置证书，直接向防火墙呈现知名合法大站真实 TLS 公钥特征 | 低 | **公网直连自建/抗干扰极强**；绝不能在停更老旧 Clash 客户端里尝试导入。 |
| **Hysteria 2 / TUIC v5** | **QUIC (UDP)** | 原生基于 QUIC 协议重构与激进 BBR 拥塞控制 + Salamander UDP 混淆 | 中 | **高丢包劣质公网杀手级提速**；但在高严管 UDP 校园网/移动夜晚易遭限速或手机略耗电。 |
| **AnyTLS** | TCP + TLS | 在外层 TLS 隧道中打散内部嵌套 TLS 握手与周期心跳指纹特征 | 低（须校时） | 现代新晋抗特征传输方案，需随时核对客户端内核更新包含对应支持版本。 |

## 二、深入机制：为什么不同线路对协议的敏感程度截然不同？

### 2.1 内网专线（IPLC / IEPL）vs 公网直连（Direct VPS）的协议选用分化
- **在 IPLC / IEPL 专线上**：由于跨境一段走的是运营商私密点对点内网传输，流量并不经过常规国际公网出入口拦截墙，此时如果还要给流量套上沉重的 WebSocket + 复杂嵌套 TLS，不仅多出一倍以上的 RTT 握手往返耗时，还增加了服务器端 CPU 并发瓶颈。这也是为什么观察本站 `2026-08-19` 与 `2026-08-11` 多批实测截图时，许多成熟专线批次仍大量选用高效的 **Shadowsocks** 或直接走轻量 **Trojan / VLESS**。
- **在公网直连 VPS 与非专线边缘线路上**：裸奔的普通 Shadowsocks 极易在几小时内遭到公网特征识别阻断，此时依托真实浏览器握手指纹拟合的 **VLESS + Reality**、标准 **Trojan**，或在跨境严重丢包链路启用基于 UDP 重传的 **Hysteria 2**，就能起到决定性的可用率提升。

### 2.2 协议排查与客户端对应配置模板特征（Clash YAML 对比片段）

阅读服务商下发的 Clash YAML 节点参数时，只需认出 `type` 和关键嵌套对象就能立刻知道该协议能否在本地客户端跑通：

```yaml
proxies:
  # 1. VLESS + Reality：核心特征为 network: tcp, flow: xtls-rprx-vision 与 reality-opts
  - name: "示例-VLESS-Reality"
    type: vless
    server: reality.example.com
    port: 443
    uuid: 00000000-0000-0000-0000-000000000000
    network: tcp
    tls: true
    udp: true
    flow: xtls-rprx-vision
    servername: www.apple.com
    client-fingerprint: chrome
    reality-opts:
      public-key: EXAMPLE_PUBLIC_KEY_BASE64
      short-id: 1a2b

  # 2. Hysteria 2：核心特征为 UDP QUIC 与上/下行带宽参数声明
  - name: "示例-Hysteria2"
    type: hysteria2
    server: hy2.example.com
    port: 443
    password: example_password
    up: "50 Mbps"
    down: "200 Mbps"
    sni: bing.com
    alpn:
      - h3
```

## 三、UDP 转发、NAT 类型与联机/语音场景边界

当查阅测速分析中的 UDP 字段（`FullCone` / `RestrictedCone` / `PortRestrictedCone` / `Unknown`）时，工程边界清晰如下：
- **网页与流媒体不受影响**：浏览网页、GitHub、YouTube 与 AI 对话绝大多数走纯 TCP，只要确认上文说的 **QUIC UDP 443 阻断不会卡死浏览器** 即可；
- **主机联机与 VoIP 语音通话必须看 UDP**：如 Switch / PS5 联机加速或实时点对点语音，需要节点明确支持 `udp: true` 且偏向 `FullCone` NAT 映射；如果仅显示 `Unknown` 仅代表当次测试未获知明确 NAT 映射或节点未启用对应探测，须独立向服务商核实游戏联机适配能力。

## 四、五种传输层封装形态（TLS / Reality / WebSocket / gRPC / QUIC）选型拆解

同一核心加密协议（如 VLESS 或 Trojan）往往叠加不同的底层“外衣传输模式”，不同传输方式在复杂校园网、CDN 中转与手机省电方面截然不同：

| 传输封装方式 | 核心技术原理 | 最大工程优势 | 典型短板与常见故障坑 |
|---|---|---|---|
| **TCP + Vision + TLS / Reality** | 原生 TCP 长连接叠加真/借用 TLS 证书指纹伪装 | **最高吞吐与最低额外延迟**，彻底避免 `TLS-in-TLS` 双重加密开销 | 依赖直连链路路由质量；Reality 必须确保 `client-fingerprint` 与 `servername` 参数在目标端可探测可达 |
| **WebSocket (WS) + TLS** | 把代理加密字节流塞进标准 HTTP WebSocket 报文帧 | **无缝穿透 Cloudflare CDN 与各种企业级反向代理防火墙** | 每次小包通信携带 HTTP 升级帧头开销；早年若 `early-data` 参数未对齐容易造成首包小幅延迟 |
| **gRPC + TLS (HTTP/2 多路复用)** | 基于标准 HTTP/2 双向流通道承载数据 | 可绕开传统非多路复用单连接拦截，兼容现代反向代理网关 | **在长距离高丢包线路上容易触发 HTTP/2 队头阻塞（HOL Blocking）**，一处丢包导致整条通道多连接同卡 |
| **QUIC (Hysteria 2 / TUIC)** | 绕开传统 TCP 拥塞控制，直接在 UDP 上跑自定义拥塞算法 | 在 5%–15% 公网严重物理丢包环境下强行把单线程下载速率拔高数倍 | **对运营商/校园网晚高峰 UDP 443 限速 QoS 极为敏感**；必须预留 TCP/VLESS 协议组作备选兜底 |
| **AEAD Shadowsocks / SS-2022** | 轻量对称流密码直接载荷传输（不强制嵌套 TLS） | **加密极度轻量、移动设备极其省电、极适合跑在 IEPL/IPLC 内网专线内部** | 不适合直接暴露在公网裸连抗主动探测环境，需依赖高质量合规内网转发或前置加密入口保护 |

> **工程记忆口诀**：走 **IEPL/IPLC 专线内网中转** 的机场，用极简 Shadowsocks/Trojan 往往比叠加复杂传输层更轻快稳；走 **公网直连或复杂高校/公司出口**，优先考验基于 TLS / Reality / WS 的抗阻断线路；公网高丢包但 UDP 畅通时才请出 Hysteria 2。

## 五、技术实体关系边界与自检命令

- **软件与服务分离**：协议标准与加密机制属公开技术规范，同一协议在不同机场落地与服务器负载下的实际速度差异巨大。
- **排错先校时钟**：任何依赖 TLS 1.3 或 VMess/SS-2022 的协议均要求本地时钟误差在允许区间，遇到全线报错超时可先执行对时命令：
  ```bash
  # macOS 快速检查当前 UTC 标准时间同步情况
  date -u
  ```
  ```powershell
  # Windows 立即同步微软网络时间服务器
  w32tm /resync
  ```

## 六、关联专题与工具直达

- 查看[28款客户端支持内核与协议总表](/software/)
- 使用[订阅兼容性查询工作台](/tools/compatibility/)
- 阅读[网络内核深度对比](/knowledge/cores/) · [订阅格式对比](/knowledge/formats/)
- 返回[网络百科总览](/knowledge/)

## 七、常见问题解答

### 为什么很多机场宣传采用 VLESS 协议，买了之后在旧版 Clash 客户端上导入不了？

原版老旧 Clash 内核从未支持过 VLESS 协议。看到节点使用了 VLESS（包含 WS/gRPC/Reality）或 Hysteria 2 时，本地客户端必须升级切换为搭载 Mihomo、sing-box 或 Xray-core 的现代客户端（如 Clash Verge Rev、FlClash、v2rayN、Shadowrocket 或 Stash）。

### Hysteria 2 协议一定比 Shadowsocks 或 VLESS 更快吗？

不一定。Hysteria 2 基于 QUIC (UDP) 与自定义积极拥塞控制（类似暴力抗丢包发包机制），在跨境公网丢包率高达 10%–20% 的劣质线路上确实可能把单线程速度抬高数倍；但如果您的本地校园网、企业网或夜间运营商对 UDP 443 进行了严厉限速甚至阻断（QoS），Hysteria 2 反而会表现卡顿甚至连不上，此时基于 TCP/TLS 的 VLESS 或 Trojan 更稳。

### 什么是 VLESS 的 XTLS Vision 和 Reality 特性？为什么这么热门？

普通 TLS-in-TLS（代理流量自身加密外层再嵌套 TLS 加密）存在特有的握手数据包长度特征。XTLS Vision 会检测内层是否为常规 TLS 并及时解除双重加密冗余以提升吞吐；而 Reality 允许节点伪装借用真实知名外部站点的合法 TLS 证书特征，无需自备域名和证书即可让公网防火墙难以识别。

### VMess 协议现在还有什么最容易踩的致命坑？

系统时钟强校验。VMess 设计了防重放攻击的时间戳验证机制：客户端设备电脑/手机本地时间与标准协调世界时间（UTC）或北京时间相差只要超过 90 秒，服务器会直接静默丢弃请求导致所有节点全线超时。出现节点莫名全红时第一时间检查系统自动校时。

### 为什么许多 IEPL/IPLC 内网专线机场反而还在主力使用 Shadowsocks（SS）？

因为在运营商点对点点播或深港/沪日内网专线干线上，流量本身绕开了公网国际入口的常规深度协议特征检测。选用极简高效的 AEAD / SS-2022 协议不仅能最大化榨干物理网卡加解密性能、降低极轻微的握手延迟，在手机设备上也比嵌套多层 TLS 的重型协议更加省电。

### 什么情况下必须确认协议支持“UDP Relay（UDP 转发）”？

普通浏览器浏览网页、看油管与使用文字 AI 对话主要依赖 TCP；但如果您需要通过节点玩 Nintendo Switch / PS5 / PC 联机游戏语音、进行 Telegram 音视频实时通话、或者使用某些基于 QUIC 的服务，则节点协议（如 SS / Trojan / Hysteria 2 / TUIC）与本地 YAML 配置中必须同时满足支持 UDP 转发（udp: true）。

### AnyTLS 协议是什么？在部分实测图里看到它需要准备什么版本的软件？

AnyTLS 是近期面向缓解特定 TLS 内部握手周期流特征而演进出的新型 TLS 封装传输协议（例如本站归档的 2026-08-19 实测组图里便已出现 VLESS/AnyTLS 70 节点测试批次）。由于属较新协议标准，必须保证 Clash Verge Rev 内的 Mihomo 核心或 sing-box 升级至合入了对应支持 PR 的新版本方可正常解析使用。

### “协议支持”和“套餐能导入 Clash 订阅”能画等号吗？

绝对不能。协议（比如 VLESS）只规定了两点之间的流量怎样加密；而机场后台下发配置列表采用的是格式规范（Clash YAML vs Base64 URI vs sing-box JSON）。如果某自研机场虽然底层走 Trojan，却把账号封死在自家闭源客户端不开放链接，通用 Clash 客户端依然无法使用。
