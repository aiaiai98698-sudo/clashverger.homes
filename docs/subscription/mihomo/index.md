---
title: Mihomo 内核深度解析：原 Clash.Meta 演进、协议支持与客户端生态关系
seoTitle: Mihomo内核详解｜Mihomo与Clash区别、VLESS/Hysteria2支持及客户端矩阵
description: 系统阐明Mihomo（原Clash.Meta）与历史原版Clash的演进区别，盘点支持Mihomo内核的8款主流客户端、VLESS/Reality/Hysteria2/AnyTLS现代字段支持及配置语法规范。
categoryLabel: 二级专题 · 网络内核解析
dataStatus: vendor_reported
schemaType: TechArticle
answerFirst: Mihomo（原名 Clash.Meta）是当前中文网络订阅生态中最核心的开源代理内核，全面接替了早已停止维护的初代 Clash 内核。它与 Clash Verge Rev、FlClash 等软件是“底层引擎 vs 图形外壳”的关系：所有现代机场提供的 VLESS、Hysteria 2、TUIC 与 Reality 节点都必须由 Mihomo（或 sing-box/Xray）内核才能解析。切勿将停更的旧 Clash 配置直接混用至最新版 Mihomo 而忽视参数校验。
datePublished: 2026-12-16
dateModified: 2026-12-16
faq:
  - question: Mihomo、Clash.Meta 和最初的原版 Clash 是什么关系？
    answer: 原版 Clash（Dreamacro）是开创 YAML 规则代理标准的初代开源内核，目前已停止维护；Clash.Meta 是在其基础上大幅扩充了 VLESS、Hysteria 2、Sniffer 嗅探与新规则语法的增强分支，随后该项目正式更名为 Mihomo。因此今天的 Mihomo 即代表活跃延续的现代 Clash 生态内核。
  - question: Clash Verge Rev 等于 Mihomo 吗？
    answer: 不相等。Mihomo 是无界面的底层网络内核程序；Clash Verge Rev 则是基于 Tauri 开发的图形界面客户端，默认打包并调用 Mihomo 内核来工作。同样调用 Mihomo 内核的图形软件还有 FlClash、Clash Mi、Clash Nyanpasu、Clash Party、CMFA、OpenClash 与 Nikki。
  - question: 为什么把机场给的新订阅导入停更的旧 Clash 客户端会少掉一半节点？
    answer: 因为旧版 Clash 内核不支持 VLESS、Hysteria 2 与 TUIC 协议字段。遇到这些节点类型时，旧软件要么直接报错无法启动核心，要么将其过滤跳过。因此看到机场节点包含 VLESS 或 Hysteria 2 时，必须升级至搭载 Mihomo 内核的现代客户端。
  - question: Mihomo 内核和 sing-box 内核在日常使用中谁更好？
    answer: 两者均属顶级开源代理内核，没有绝对的“谁更快”。Mihomo 的杀手锏在于无缝兼容中文机场生态 95% 以上的 Clash YAML 订阅格式与丰富的覆写脚本；sing-box 的优势在于极低内存占用的现代化 JSON 统一架构与二进制规则集（.srs），两者按手中机场订阅下发格式选择即可。
  - question: 什么是 Mihomo 的 Geodata（GeoIP / GeoSite）以及为什么更新失败会影响分流？
    answer: Mihomo 依靠 GeoIP.dat（IP 归属库）和 GeoSite.dat（域名分类库，如 cn、geolocation-!cn、openai）以及新版的 MRS 二进制规则集来实现“国内直连、国外代理”。如果这两份数据库文件在初次拉取时因网络阻断下载损坏（呈 0 字节），会导致国内站点误走代理甚至核心启动失败。
  - question: 为什么同样是 Clash YAML，在 Stash 里能跑但 Mihomo 报错，或者反过来？
    answer: Stash（iOS）与 Mihomo 虽然共享绝大部分 Clash 规则与策略组语法，但各自仍在独立演进部分高级特性。例如 Mihomo 支持的特定拨号链代理（dialer-proxy）、部分最新传输层参数以及 JS 覆写扩展脚本并非全部在所有第三方兼容端上逐字一致。
  - question: 开启 Mihomo 的 Sniffer（域名嗅探）有什么副作用吗？
    answer: 域名嗅探在绝大多数情况下能大幅提高分流准确度（特别是对先解析 IP 再发起 TLS 请求的 App），但如果遇到使用不规范自签名证书或内网自定义端口的特定开发/内网软件，嗅探可能引发连接重置。此时可在 sniffer.skip-domain 或 skip-src-address 中将其精准排除。
  - question: 机场资料里写的“支持 AnyTLS”或“VLESS”节点，Mihomo 都能直接支持吗？
    answer: 标准 VLESS（含 TLS / XTLS Vision / Reality）已被主流 Mihomo 版本广泛支持；但诸如 AnyTLS 等较新的实验性传输协议或自定义参数（例如光速云 2026-08-19 珠海联通测试图中出现的 AnyTLS 节点），要求用户的 Mihomo 内核及客户端版本更新至包含对应 PR 的较新发行版，不能靠旧版本强撑。
  - question: "Mihomo 配置中的 tcp-concurrent 和 find-process-mode: strict 到底该不该开？"
    answer: "桌面端建议开启 tcp-concurrent（对域名解析出的多个 IPv4/IPv6 地址并发握手择快连接）以降低首包卡顿；find-process-mode: strict 允许内核精确识别发起连接的具体本地进程（如区分 Chrome 与微信）用于 PROCESS-NAME 规则匹配，不过在低性能嵌入式软路由上可改为 off 或 light 减少开销。"
  - question: 为什么在 Mihomo 中不推荐使用早年老教程里的 fallback-filter 与纯旧版 redir-host？
    answer: 早期 Clash 的 fallback-filter 机制高度依赖静态 GeoIP 判断 DNS 结果是否污染，容易造成国内外解析慢半拍。现代 Mihomo 引入了 respect-rules、nameserver-policy 与直接内嵌 GeoSite 的加密 DoH 协同架构，配合完善的 fake-ip-filter 无论延迟还是防泄漏准确度都显著超越初代机制。
---

# Mihomo 内核深度解析：原 Clash.Meta 演进、协议支持与客户端生态关系

> **核心定位：** 如果说代理客户端是汽车的方向盘与仪表盘，**Mihomo 就是驱动加密传输、规则路由与 DNS 嗅探的发动机**。认清 Mihomo 与各种图形客户端、旧版 Clash 的层级关系，就能一举消除“哪个软件支持 VLESS”“为什么配置互相不兼容”的全部困惑。

<ObservatoryChartSuite mode="cores" />

---

## 一、历史脉络与术语消歧：Clash → Clash.Meta → Mihomo

新手在搜索引擎查阅教程时，经常同时遇到 `Clash`、`Clash.Meta`、`Mihomo`、`Clash Verge Rev`、`Mihomo Party` 五个近似名词，极易混淆：

| 术语名称 | 真实技术身份 | 当前维护状态 | 核心事实边界 |
|---|---|---|---|
| **原版 Clash** | 初代 YAML 规则代理核心 | **已停止维护归档** | 不支持 VLESS、Hysteria 2、TUIC、Reality；不再安全可靠 |
| **Clash.Meta** | 在原版 Clash 基础上演进的多协议增强内核 | **已更名为 Mihomo** | 早期文档常见 `Clash.Meta` 字样，现已统一指代 Mihomo 内核家族 |
| **Mihomo** | 当前活跃维护的 Clash 生态核心引擎 | **活跃维护中** | 补齐所有现代协议支持，引入 MRS 二进制规则集与强大 Sniffer 嗅探 |
| **Clash Verge Rev / FlClash / OpenClash 等** | 调用 Mihomo 的图形界面客户端 / 路由插件 | **活跃维护中** | 负责提供窗口 UI、订阅拉取管理与系统代理/TUN 调度，**不是内核本身** |
| **Clash Party** | 原名 `Mihomo Party` 的桌面图形客户端 | **已更名持续发布** | 仓库迁移至 `mihomo-party-org/clash-party`，请勿误以为内核也叫 Clash Party |

---

## 二、搭载 Mihomo 内核的 8 款核验客户端全景矩阵

根据本站 28 款客户端数据库，以下 8 款独立软件明确以 Mihomo (Clash.Meta) 为主核心或核心之一：

| 客户端名称 | 覆盖操作系统平台 | 独特工程优势与差异 | 官方项目仓库 |
|---|---|---|---|
| [Clash Verge Rev](/clients/clash-verge-rev/) | Windows / macOS / Linux | 桌面综合主力，Service Mode TUN 与 Merge/Script 覆写最成熟 | [clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev) |
| [FlClash](/clients/flclash/) | Windows / macOS / Linux / Android | 基于 Flutter，桌面与安卓界面体验高度统一 | [concord-net/FlClash](https://github.com/concord-net/FlClash) |
| [Clash Mi](/clients/clash-mi/) | Win / Mac / Linux / Android / iOS | KaringX 出品的五端全平台纯 Mihomo/YAML 客户端 | [KaringX/clashmi](https://github.com/KaringX/clashmi) |
| [Clash Party](/clients/clash-party/) | Windows（macOS/Linux 按发行版核对） | 覆写管理灵活，适合配置重度定制者 | [mihomo-party-org/clash-party](https://github.com/mihomo-party-org/clash-party) |
| [Clash Nyanpasu](/clients/clash-nyanpasu/) | Windows / macOS / Linux | 支持多内核切换（Mihomo / Clash-rs）与配置增强 | [LibNyanpasu/clash-nyanpasu](https://github.com/LibNyanpasu/clash-nyanpasu) |
| [Clash Meta for Android](/clients/clash-meta-for-android/) | Android | 安卓经典原生规则隧道端（包名 `com.github.metacubex.clash.meta`） | [MetaCubeX/ClashMetaForAndroid](https://github.com/MetaCubeX/ClashMetaForAndroid) |
| [OpenClash](/clients/openclash/) | OpenWrt | 软路由最成熟 Clash 生态管理界面 | [vernesong/OpenClash](https://github.com/vernesong/OpenClash) |
| [Nikki](/clients/nikki/) | OpenWrt (≥ 24.10) | 现代 `firewall4` 轻量透明代理插件 | [nikkinikki-org/OpenWrt-nikki](https://github.com/nikkinikki-org/OpenWrt-nikki) |

---

## 三、Mihomo 独有现代化配置能力拆解（对比旧 Clash 强在哪里？）

### 3.1 `MRS` 二进制规则集与低内存分流

传统 Clash 加载上万条域名文本规则（`RULE-SET` classical/domain）时，既占内存又拖慢启动速度。Mihomo 引入了高性能的 `.mrs`（Mihomo Rule Set）格式：将海量中国域名列表（`cn`）或广告域名压缩编译为紧凑的二进制树结构，**在 50MB 以内的极低内存下实现微秒级分流匹配**——这对 RAM 有限的硬路由与 iOS/Android 移动端尤为关键。

### 3.2 `dialer-proxy` 链式落地代理（跨节点跳转不靠第三方工具）

在高级办公场景中，用户有时希望“先通过机场极速 IPLC 香港节点接入，再将其作为跳板转发给某台自有固定原生住宅 IP 节点”。在 Mihomo 中，只需在落地节点参数下增加一行 `dialer-proxy: "香港主力组"` 即可在单一内核内部完成链式转发，无需串联两款软件。

### 3.3 `unified-delay` 统一延迟测速口径

旧版 Clash 的节点测速结果易受 TCP 首次建连握手时间干扰，导致某些实际数据传输极慢的中转节点在测速表上看似延迟极低。Mihomo 提供 `unified-delay: true` 配置项，通过测量剔除初始握手的连续请求耗时，使测速数值更真实反映网页请求体感。

```yaml
# Mihomo 推荐全局核心增强参数示例（可放入 Clash Verge Rev 全局 Merge 覆写）
unified-delay: true
tcp-concurrent: true
find-process-mode: strict
geodata-mode: true
geo-auto-update: true
geo-update-interval: 168
```

### 3.4 生产级 Mihomo 现代 `dns`、`sniffer` 与 `rule-providers` (.mrs) 参考结构

理解 Mihomo 相对于原版 Clash 的压倒性优势，最有效的方式是看懂下面这份现代配置骨架如何协调 **MRS 二进制规则集**、**域名防泄漏 DNS 分流** 与 **TUN 栈优化**：

```yaml
# 1. 域名嗅探配置：还原纯 IP 连接的真实 TLS SNI 与 HTTP Host
sniffer:
  enable: true
  force-dns-mapping: true
  parse-pure-ip: true
  sniff:
    HTTP:
      ports: [80, 8080-8880]
      override-destination: true
    TLS:
      ports: [443, 8443]
    QUIC:
      ports: [443]
  # 排除容易因为嗅探引发自签名认证异常的内网/P2P 域名
  skip-domain:
    - "Mijia Cloud"
    - "+.push.apple.com"

# 2. 现代防泄漏 DNS 架构（Proxy 解析域 vs 直连域严格分离）
dns:
  enable: true
  listen: 0.0.0.0:1053
  ipv6: false
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  respect-rules: true
  # 专门用于解析“机场节点服务器本身域名”的上游，防死锁
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  # 未命中规则时的基础国内解析
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29
  nameserver:
    - https://dns.alidns.com/dns-query
  # 针对境外分类域名使用境外加密上游，从根本消除境内 DNS 投毒
  nameserver-policy:
    "rule-set:geolocation-!cn":
      - https://dns.google/dns-query
      - https://cloudflare-dns.com/dns-query
  fake-ip-filter:
    - "*.lan"
    - "*.local"
    - "+.msftconnecttest.com"
    - "time.*.com"
    - "ntp.*.com"

# 3. 轻量极速 MRS 二进制规则集合（比文本规则内存占用下降 70%+）
rule-providers:
  cn_domain:
    type: http
    behavior: domain
    format: mrs
    url: "https://github.com/MetaCubeX/meta-rules-dat/raw/meta/geo/geosite/cn.mrs"
    path: ./ruleset/cn_domain.mrs
    interval: 86400
  cn_ip:
    type: http
    behavior: ipcidr
    format: mrs
    url: "https://github.com/MetaCubeX/meta-rules-dat/raw/meta/geo/geoip/cn.mrs"
    path: ./ruleset/cn_ip.mrs
    interval: 86400
```

### 3.5 `rule-providers` 格式演进对比：`yaml` vs `text` vs `mrs`

| 规则集合存储格式 | 加载速度与 CPU 耗时 | 内存占用特征（以全量 CN 域名库为例） | 适用环境建议 |
|---|---|---|---|
| **传统 `yaml` 列表** | 慢（需完整 YAML 语法树解析） | 高（常占据数倍原始文本体积） | 仅适合不足千条的小型个人临时补充规则 |
| **`text` 纯域名文本** | 中等 | 中等（仍须逐行构建运行时前缀树） | 适合几百条到数千条自定义规则维护 |
| **`mrs` (Mihomo Rule Set)** | **毫秒级热映射（近乎零解析）** | **极低（高度紧凑二进制前缀树/CIDR 树）** | **全平台尤其 OpenWrt 软路由、iOS Stash/CMFA 首选规则载体** |

---

## 四、Mihomo 常见内核级报错与升级核验要点

3. **`mixed-port` 与 `dns.listen` 在无桌面 Linux / 路由器上的端口碰撞**：如果在同一台机器既开了 `systemd-resolved` / `dnsmasq`（默认占用 UDP/TCP 53 端口）又尝试把 Mihomo `dns.listen` 设为 `0.0.0.0:53`，内核启动瞬间就会报 `listen udp4 :53: bind: address already in use`。在桌面端与辅助监听中固定使用高位端口（如 `1053` 或 `7874`），再由系统转发层按需对接。
4. **旧版规则关键字兼容性警示（`SCRIPT` 与旧 `RULE-SET` 写法迁移）**：原版 Clash 时代的部分民间魔改或 `clash-premium` 独有的脚本规则语法已由现代 Mihomo `SUB-RULE`、`AND/OR/NOT` 逻辑规则与 `GEOIP` / `RULE-SET` 彻底取代。遇到十年前流传的网络老规则表直接贴入报错时，建议改写为标准布尔组合规则。

### 4.1 常见布尔组合逻辑规则（Mihomo `AND / OR / NOT` 实战用法）

除了传统的单一 `DOMAIN-SUFFIX` 规则，现代 Mihomo 允许在一个规则条目里结合端口、协议、进程与网络类型做精准判定，极大减少误伤：
- **屏蔽浏览器 QUIC UDP 443 避免 4K 卡死**：`AND,((NETWORK,UDP),(DST-PORT,443)),REJECT`
- **禁止特定高耗流下载软件走付费机场流量**：`OR,((PROCESS-NAME,qbittorrent.exe),(PROCESS-NAME,aria2c.exe)),DIRECT`
- **非 80/443 端口的境外流量定向策略（防止游戏或冷门 P2P 走错链路）**：`AND,((NOT,((DST-PORT,80/443))),(GEOIP,!CN)),DIRECT`

### 4.2 支持 Mihomo 内核的跨平台主流客户端选型导图

正因为 Mihomo 内核把路由与加解密能力标准化，用户可以在完全不改写底层思维的情况下实现全设备同步：桌面工作站选 [Clash Verge Rev](/clients/clash-verge-rev/) 或 [Clash Party](/clients/clash-party/)，安卓选 [FlClash](/clients/flclash/) 或 [CMFA](/clients/clash-meta-for-android/)，苹果选原生支持同规则的 [Clash Mi](/clients/clash-mi/) 或 [Stash](/clients/stash/)，软路由则选 [OpenClash](/clients/openclash/) 或 [Nikki](/clients/nikki/)——一套标准 Mihomo YAML 即可贯通全场景（前提依然是先在[订阅兼容性查询](/tools/compatibility/)确认您所购买的服务品牌提供标准第三方订阅，例如主推的[光速云](/brands/guangsuyun/)）。

### 4.3 Mihomo 策略组高级机制深度对比：`select` / `url-test` / `fallback` / `load-balance` / `smart`

打开机场下发的一份 Mihomo YAML 配置，`proxy-groups`（策略组）是核心的选路大脑。不同类型决定节点出问题或晚高峰拥塞时内核如何反应：

| 策略组类型 (`type`) | 选路决策逻辑 | 对 AI/银行/登录风控的影响 | 实战推荐使用定位 |
|---|---|---|---|
| **`select`（手动挑选）** | 完全由用户点击选定某个节点或某个地区分组，除非手动点改否则永不跳走 | **最安全（出口 IP 恒定不变）** | **主代理大组、ChatGPT/Claude/Gemini 专用 AI 分组及支付跨境业务的首选**。 |
| **`url-test`（自动择最低延迟）** | 按 `interval` 定期向测试 URL（如 `generate_204`）并发测试，谁延迟最低用谁（可配 `tolerance` 容忍差值防抖） | **中等风控风险**：若 `tolerance` 设得太小（如 20ms），出口 IP 几分钟换一次极易触发平台验证码 | 若必须用于自动测速看油管，务必加上 **`tolerance: 100` 至 `150` 且 `interval >= 600`**，减少无意义横跳。 |
| **`fallback`（故障保底转移）** | 严格按数组顺序优先使用列表第 1 个节点，**只有第 1 个彻底超时失败时才自动顺延切换至第 2 个** | **低风控（主节点不挂 IP 就不变）** | 最适合用于“**主用机场主力节点 → 备用一次性不限时节点**”的自动高可用容灾。 |
| **`load-balance`（负载均衡）** | 按 `consistent-hashing`（一致性哈希）或 `round-robin`（轮询）把并发请求分发给多节点 | **极高风控（`round-robin` 下秒换 N 个国家/机房 IP）** | **严禁挂载到需要登录账号的网页、AI 或银行组**；仅适合并发下载纯静态开源大文件且同一地区相同 IP 出口做聚合测试（一般日常无需开启）。 |

### 4.4 Mihomo 配置性能体检与规则匹配提速四要点

随着使用年限增长，很多用户手里的 YAML 规则越积越厚（动辄五六万行手工域名列表），导致软路由打开网页首包卡顿或电脑重启内核要等十秒。利用 Mihomo 原生特性执行以下四步减负，启动速度通常可压缩至 1 秒以内：
1. **用 `DOMAIN-SUFFIX` / `MRS` 二进制规则替代散乱的 `DOMAIN-KEYWORD`**：`DOMAIN-KEYWORD`（关键字模糊匹配）每次请求都要遍历全表，时间复杂度远高于前缀树（Trie）查找；把能改用精确域名或 `.mrs` 规则集（`format: mrs`）的部分统一升级，匹配耗时呈数量级下降。
2. **明确在高频局域网 CIDR 规则结尾加上 `,no-resolve`**：对于 `IP-CIDR,192.168.0.0/16,DIRECT,no-resolve` 与 `GEOIP,CN,DIRECT` 的排列——规则队列遇到普通 `IP-CIDR` 时若未加 `no-resolve`，Mihomo 会强行先发起一次真实 DNS 解析把域名转成 IP 再来比对 CIDR，造成严重的 DNS 泄漏与首包拖延！**凡在域名匹配规则之前出现的 IP 段规则，全部加上 `,no-resolve` 参数。**
3. **利用 `sub-rules` 组织多分支复杂规则而非平面铺开上千条重复逻辑**：当需要把特定公司内网子域、开发工具与流媒体分层路由时，善用 Mihomo 的规则结构化聚合可以显著增强配置可读性与排错速度。
4. **验证配置完整性再重启核心**：每次自己大改 Mihomo YAML 后，可先用内置语法校验模式（如桌面客户端自动校验，或在 Linux/Mac 终端运行 `mihomo -t -f config.yaml`）确保无缩进错格和字段拼写错误再热加载，杜绝“改错一个空格全屋断网”。

---

## 五、GEO 实体知识与来源关系表

| 实体关系 / 属性 | Mihomo 内核事实边界 | 来源与核验状态 |
|---|---|---|
| `Mihomo` → 曾用名 → `Clash.Meta` | 统一指代支持现代协议的开源 Clash 分支内核 | 各主流客户端仓库文档（2026-12-09 核对） |
| `Mihomo` → 支持协议 → `VLESS / Hysteria 2 / TUIC / Trojan / SS / VMess` | 具体新特性（如 AnyTLS）依实际内核发行版本核实 | 开源协议规范与测试实录 |
| `OpenClash` / `Nikki` → 调度对象 → `Mihomo` | 路由器插件须在足够存储空间下完整加载核心文件 | OpenWrt 插件 README |

---

## 六、常见问题解答

### Mihomo、Clash.Meta 和最初的原版 Clash 是什么关系？

原版 Clash（Dreamacro）是开创 YAML 规则代理标准的初代开源内核，目前已停止维护；Clash.Meta 是在其基础上大幅扩充了 VLESS、Hysteria 2、Sniffer 嗅探与新规则语法的增强分支，随后该项目正式更名为 Mihomo。因此今天的 Mihomo 即代表活跃延续的现代 Clash 生态内核。

### Clash Verge Rev 等于 Mihomo 吗？

不相等。Mihomo 是无界面的底层网络内核程序；Clash Verge Rev 则是基于 Tauri 开发的图形界面客户端，默认打包并调用 Mihomo 内核来工作。同样调用 Mihomo 内核的图形软件还有 FlClash、Clash Mi、Clash Nyanpasu、Clash Party、CMFA、OpenClash 与 Nikki。

### 为什么把机场给的新订阅导入停更的旧 Clash 客户端会少掉一半节点？

因为旧版 Clash 内核不支持 VLESS、Hysteria 2 与 TUIC 协议字段。遇到这些节点类型时，旧软件要么直接报错无法启动核心，要么将其过滤跳过。因此看到机场节点包含 VLESS 或 Hysteria 2 时，必须升级至搭载 Mihomo 内核的现代客户端。

### Mihomo 内核和 sing-box 内核在日常使用中谁更好？

两者均属顶级开源代理内核，没有绝对的“谁更快”。Mihomo 的杀手锏在于无缝兼容中文机场生态 95% 以上的 Clash YAML 订阅格式与丰富的覆写脚本；sing-box 的优势在于极低内存占用的现代化 JSON 统一架构与二进制规则集（.srs），两者按手中机场订阅下发格式选择即可。

### 什么是 Mihomo 的 Geodata（GeoIP / GeoSite）以及为什么更新失败会影响分流？

Mihomo 依靠 GeoIP.dat（IP 归属库）和 GeoSite.dat（域名分类库，如 cn、geolocation-!cn、openai）以及新版的 MRS 二进制规则集来实现“国内直连、国外代理”。如果这两份数据库文件在初次拉取时因网络阻断下载损坏（呈 0 字节），会导致国内站点误走代理甚至核心启动失败。

### 为什么同样是 Clash YAML，在 Stash 里能跑但 Mihomo 报错，或者反过来？

Stash（iOS）与 Mihomo 虽然共享绝大部分 Clash 规则与策略组语法，但各自仍在独立演进部分高级特性。例如 Mihomo 支持的特定拨号链代理（dialer-proxy）、部分最新传输层参数以及 JS 覆写扩展脚本并非全部在所有第三方兼容端上逐字一致。

### 开启 Mihomo 的 Sniffer（域名嗅探）有什么副作用吗？

域名嗅探在绝大多数情况下能大幅提高分流准确度（特别是对先解析 IP 再发起 TLS 请求的 App），但如果遇到使用不规范自签名证书或内网自定义端口的特定开发/内网软件，嗅探可能引发连接重置。此时可在 sniffer.skip-domain 或 skip-src-address 中将其精准排除。

### 机场资料里写的“支持 AnyTLS”或“VLESS”节点，Mihomo 都能直接支持吗？

标准 VLESS（含 TLS / XTLS Vision / Reality）已被主流 Mihomo 版本广泛支持；但诸如 AnyTLS 等较新的实验性传输协议或自定义参数（例如光速云 2026-08-19 珠海联通测试图中出现的 AnyTLS 节点），要求用户的 Mihomo 内核及客户端版本更新至包含对应 PR 的较新发行版，不能靠旧版本强撑。

### Mihomo 配置中的 tcp-concurrent 和 find-process-mode: strict 到底该不该开？

桌面端建议开启 tcp-concurrent（对域名解析出的多个 IPv4/IPv6 地址并发握手择快连接）以降低首包卡顿；find-process-mode: strict 允许内核精确识别发起连接的具体本地进程（如区分 Chrome 与微信）用于 PROCESS-NAME 规则匹配，不过在低性能嵌入式软路由上可改为 off 或 light 减少开销。

### 为什么在 Mihomo 中不推荐使用早年老教程里的 fallback-filter 与纯旧版 redir-host？

早期 Clash 的 fallback-filter 机制高度依赖静态 GeoIP 判断 DNS 结果是否污染，容易造成国内外解析慢半拍。现代 Mihomo 引入了 respect-rules、nameserver-policy 与直接内嵌 GeoSite 的加密 DoH 协同架构，配合完善的 fake-ip-filter 无论延迟还是防泄漏准确度都显著超越初代机制。
