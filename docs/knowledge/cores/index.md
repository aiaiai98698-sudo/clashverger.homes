---
title: "网络内核百科：Mihomo、sing-box 与 Xray-core 底层机制全解析"
seoTitle: "代理网络内核对比｜Mihomo vs sing-box vs Xray-core 架构、规则性能与选型"
description: "深入拆解 Mihomo（原 Clash.Meta）、sing-box 与 Xray-core 三大开源网络内核的架构差异、规则匹配树性能、MRS/SRS 二进制规则集、Memory 开销、客户端映射及常见配置冲突边界。"
categoryLabel: "网络技术百科 · 网络内核"
schemaType: "TechArticle"
answerFirst: "网络内核（Core）与代理客户端（GUI）是“底层发动机 vs 外部操控台”的关系：Mihomo、sing-box 与 Xray-core 是无图形界面的开源路由加密引擎，负责解析规则、劫持 DNS、加解密传输与接管 TUN；而 Clash Verge Rev、FlClash、v2rayN、Shadowrocket 等则是外层窗口壳。购买与配置前，必须确认手中订阅格式与内核版本匹配，不能把停更的原版 Clash 误当 Mihomo。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: 为什么不能直接把图形界面客户端（如 Clash Verge Rev）说成“网络内核”？
    answer: 因为许多客户端支持自由切换不同内核。例如 v2rayN 同时可以调起 Xray-core、sing-box 与 Mihomo；Clash Nyanpasu 支持切换 Mihomo 与 Clash-rs。客户端软件只管界面渲染与启停服务，真正决定是否能连接 VLESS、Hysteria 2 与 AnyTLS 的是后台运行的核心二进制程序版本。
  - question: Mihomo、sing-box 与 Xray-core 哪一个传输速度最快？
    answer: 在同台现代硬件（开启 AES-NI / ARMv8 Crypto 指令集）且使用相同加密算法与节点通道时，三者自身的加密吞吐耗时远低于家庭宽带或跨境传输上限，纯吞吐差距几乎微乎其微。真正拉开体验差距的是“订阅语法生态”“移动端/路由器内存效率”和“DNS 与流式嗅探实现方式”。
  - question: 原版 Clash（Dreamacro）还能用于现代机场订阅吗？
    answer: 不可以。原版 Clash 与 Clash.Premium 早已停止维护归档，彻底缺失 VLESS、XTLS Reality、Hysteria 2、TUIC v5 与现代 Sniffer 语法。导入现代化订阅会直接报 unsupported proxy type 错误。必须迁移至持续更新的 Mihomo 或 sing-box 家族客户端。
  - question: 什么是规则引擎的 MRS（Mihomo）与 SRS（sing-box）二进制规则集？
    answer: 传统纯文本 YAML 或 GeoSite 规则加载几万条域名时，每次启动都要耗时数秒解析字符串并占据大量内存（在 iOS NetworkExtension 50MB 红线或百元软路由上极易崩溃）。MRS 与 SRS 是分别专为 Mihomo 与 sing-box 预编译的紧凑二进制前缀/CIDR 检索树，实现毫秒启动与极低内存查表。
  - question: Mihomo 的 dialer-proxy 和 sing-box 的 detour 字段有什么用？
    answer: 两者均用于在单一内核内部原生配置“链式代理 / 前置跳板落地”（例如流量先经机场高稳专线出境，再作为前置拨号跳板送达自有固定住宅 IP 落地机），无需为了串联节点同时打开两款软件抢端口。
  - question: 为什么路由器 OpenWrt 下的 OpenClash、Nikki 与 HomeProxy 对内核与防火墙要求不同？
    answer: OpenClash 与 Nikki 底层调度 Mihomo（其中新版 Nikki 明确要求 OpenWrt ≥ 24.10 + 内核 ≥ 5.13 + firewall4）；HomeProxy 则定位 ImmortalWrt（ARM64/AMD64）并调度 sing-box 原生路由引擎。内核差异直接决定了它们分别需要 Clash YAML 还是原生配置规则体系。
  - question: 在同一台电脑上同时切换使用多个不同内核的客户端（比如 Clash Verge Rev + v2rayN）要注意什么？
    answer: 严禁同时开启两款客户端的系统代理开关与 TUN 虚拟网卡！必须给两款软件错开混合监听端口（如 Verge 用 7897，v2rayN 用 10808/10809），且只让一个主力软件托管系统路由，另一款仅在特定终端设置环境变量临时测试。
  - question: 怎么查看我当前安装好的客户端里面到底跑的是哪一个版本的底层内核？
    answer: 打开软件左侧“设置 (Settings)”菜单中的“核心版本 / Clash Core”栏，即可看清是否显示为 Mihomo alpha/release 版本号（例如 v1.18+ / v1.19+）或 sing-box 1.10+；若在内核列表仍选中了老旧 Clash，请立即切回 Mihomo 并检查更新。
---

# 网络内核百科：Mihomo、sing-box 与 Xray-core 底层机制全解析

> **技术中立声明：** 网络内核属于完全中立的开源网络传输与路由引擎，仅负责加密协议执行、DNS 解析与规则转发。具体跨境通道延迟、IP 信誉及平台可用性均由外部网络基础设施与服务条款决定。

<ObservatoryChartSuite mode="cores" />

## 一、三大开源网络内核架构全景对比

现代个人代理生态 95% 以上的图形客户端（见本站[28款软件收录总库](/software/)）本质上都是在调度下面三大开源内核之一：

| 工程对比维度 | **Mihomo** *(原 Clash.Meta)* | **sing-box** *(SagerNet 通用平台)* | **Xray-core** *(源自 v2fly/XTLS 体系)* |
|---|---|---|---|
| **原生核心配置语言** | **Clash YAML**（强策略组交互与分流语法） | **Strict JSON**（结构化规则集与全栈入出站解耦） | **JSON / 常用 CLI 生成节点 URI** |
| **二进制轻量规则格式** | `.mrs` (Mihomo Rule Set) | `.srs` (sing-box Rule Set) | `.dat` (`geosite.dat` / `geoip.dat`) |
| **加密传输协议覆盖** | SS/SS2022、VMess、VLESS(Vision/Reality)、Trojan、Hysteria 2、TUIC、WireGuard、AnyTLS(新版本) | 全协议统一引擎：SS、VMess、VLESS、Trojan、Hysteria 2、TUIC、WireGuard、SSH 等 | 权威主打 VLESS (XTLS-RPRX-Vision + Reality)、VMess、Trojan、SS |
| **中文机场订阅原生生态** | **极高**（中文服务商后台直接下发标准 YAML，无需任何转换） | **快速普及中**（须看清后台是否提供专属 `.json` 链接或靠 Karing 兼容转换） | 依靠 Base64 节点列表（`vless://`）流通，**本身不含成熟 Clash 策略组语法** |
| **代表图形客户端家族** | Clash Verge Rev、FlClash、Clash Mi、Clash Party、CMFA、OpenClash、Nikki | Hiddify、Karing、SFA/SFI/SFM、sing-box Desktop、HomeProxy | v2rayN、v2rayNG、v2rayA、PassWall2 |
| **链式跳板机制** | 节点字段下写入 `dialer-proxy: "前置组"` | Outbound 对象下写入 `"detour": "前置标签"` | `sockopt.dialerProxy` 配置链式出站标签 |

## 二、内存调度、加密性能与真实工作流机制拆解

### 2.1 数据包在内核内部的四段流水线
当浏览器的一个 HTTPS 请求进入本地客户端混合端口 `7897` 或被 TUN 虚拟网卡截获后，内核在微秒级内按如下流水线流转：
1. **入站接收 (`Inbound`)**：HTTP / SOCKS5 混合端口（`mixed-port`）或 `tun` 虚拟设备读入连接请求；若为 Fake-IP 模式，内核反查 `198.18.x.x` 内存映射表还原出原本访问的域名；
2. **协议与域名嗅探 (`Sniffer`)**：当程序绕过 DNS 直接向目标 IP 发包时，内核截取前几个字节里的明文 TLS ClientHello `SNI` 字段或 HTTP `Host` 头部，精准恢复真实域名；
3. **规则树匹配与 DNS 决策 (`Routing`)**：严格从上到下遍历用户预设规则与 `.mrs`/`.srs` 二进制前缀树；如匹配 `IP-CIDR` 且未加 `no-resolve`，则异步执行保护规则防泄漏 DNS 查询再定夺走 `DIRECT` 还是某个策略组；
4. **出站建立隧道 (`Outbound`)**：选中目标节点执行加密封装、TLS/Reality 握手、多路复用（如开启 Mux 或独立连接池）向远端发送加密数据载荷。

### 2.2 三大内核的典型配置语法对照（只读原理参考）

理解配置差异即可明白为何不能直接把 Mihomo 的 `.mrs` 规则链粘贴进 `sing-box`：

```yaml
# Mihomo (Clash YAML) 链式落地 + Sniffer 典型片段
sniffer:
  enable: true
  parse-pure-ip: true
proxies:
  - name: "自建固定IP落地"
    type: socks5
    server: target-landing.example.com
    port: 1080
    dialer-proxy: "机场专线中转组"
```

```json
// sing-box JSON 对应 detour 链式落地与嗅探路由典型结构
{
  "route": {
    "rules": [
      { "action": "sniff" },
      { "protocol": "dns", "action": "hijack-dns" }
    ]
  },
  "outbounds": [
    {
      "type": "socks",
      "tag": "自建固定IP落地",
      "server": "target-landing.example.com",
      "server_port": 1080,
      "detour": "机场专线中转组"
    }
  ]
}
```

## 三、按硬件与用户需求选择内核的确定性矩阵

| 运行环境与首要考量 | 最匹配的底层内核 | 工程依据与注意点 |
|---|---|---|
| **Windows / macOS / Linux 桌面且手头主要是机场订阅** | **Mihomo** | 直接挂载机场规则集、用 Clash Verge Rev 轻松实现 JS 脚本扩充与局部覆写，调试连接透明极强。 |
| **Apple iOS 严格受限于 50MB NetworkExtension 内存上限** | **Mihomo (配合 .mrs)** 或 **sing-box (配合 .srs)** | 拒绝加载巨型老文本 `yaml` 去广告规则，尽量使用已预编译二进制 `.mrs`/`.srs` 防手机后台强杀重启。 |
| **高自由度纯单节点测试 + 自建 VLESS Reality VPS** | **Xray-core** 或 **sing-box** | 原生配合 `v2rayN` / `v2rayNG`，免写整套 YAML 框架，复制一条 URI 即可测试单节点连通与延迟。 |
| **OpenWrt / ImmortalWrt 嵌入式路由器网关** | **Mihomo** (OpenClash / Nikki) 或 **sing-box** (HomeProxy) | 依据路由器架构与版本挑选：OpenWrt 24.10+ 适配 Nikki；ImmortalWrt ARM64/AMD64 适配 HomeProxy；经典固件选 OpenClash。 |

## 四、数据包在现代内核中的完整生命周期（进站 → 嗅探 → DNS → 规则 → 出站）

理解内核运作顺序，就能解释 90% 的“配置明明写了，为什么结果不对”现象：

1. **进站拦截 (Inbound Capture)**：流量通过本机 HTTP/SOCKS5 混合端口（如 `7897`）或虚拟网卡 `TUN` 进入核心引擎。
2. **协议与域名嗅探 (Traffic Sniffer)**：若流量来自 `TUN` 且应用层原本只给了物理 IP（或者使用了 Chrome 安全 DNS 绕过了常规 DNS 劫持），内核会安全窥探 TLS 握手的 **SNI 扩展字段**与 HTTP `Host` 头，把裸 IP 实时还原回真实目标域名。
3. **DNS 映射与 Fake-IP 分配 (DNS Subsystem)**：若走常规域名查询，内核依据 `respect-rules` 和 `nameserver-policy` 返回虚拟地址（Fake-IP 模式）或真实目标 IP（Redir-Host 模式）。
4. **自上而下规则匹配 (Rule Engine)**：核心从第 1 行向下逐条匹配规则（`DOMAIN-SUFFIX` → `DOMAIN-KEYWORD` → `GEOSITE` → `IP-CIDR` → `MATCH` 兜底）；**一旦命中即停止向下继续扫描**。因此 `prepend-rules` 一定要写最前面的放行/屏蔽例外规则（如内网直连与拦截 QUIC UDP 443）。
5. **策略组选路与链式出站 (Outbound & Proxy Provider)**：命中规则指派的策略组（`select` / `url-test` / `fallback`），如配置了 `dialer-proxy` / `detour`，流量先通过中转出口建立加密隧道，再经由该隧道拨号连接第二跳固定落地节点发向目标服务器。

### 4.1 极端受限环境（iOS 50MB 内存红线 & 64MB RAM 路由器）内核调优要点

- **彻底禁用全量未压缩 TXT 域名库**：把几十万行老式 `Rule-Provider` 文本切为编译过的 `.mrs` 或 `.srs`，可将路由表常驻内存瞬间从 `75MB+` 压降到 `8MB–14MB`。
- **开启统一延迟而非高频多组并发探测**：把全局健康检查周期设到 `600s` 及以上，避免手机端每隔几十秒后台唤醒千个连接吃光系统内存配额并引发发热掉线。

## 五、技术实体关系边界与自检命令

- **软件与服务分离**：网络内核（Mihomo / sing-box / Xray）与协议属于开源技术规范；具体节点速度、可用性与合规边界由实际服务网络决定。
- **不作绝对保证**：任何线路类型（IEPL/IPLC/BGP）或 IP 属性均无法向特定第三方平台提供“永久解锁”或“零风控”保证。

```bash
# Linux / macOS 本地检查核心二进制版本与配置静态语法校验（不发起任何网络连接）
mihomo -v
mihomo -t -f /path/to/sanitized-config.yaml
sing-box version
sing-box check -c /path/to/sanitized-config.json
```

## 六、关联专题与工具直达

- 查看[28款客户端支持内核总表](/software/)
- 使用[客户端选型工作台](/tools/client-selector/)按核心过滤软件
- 使用[订阅兼容性查询工作台](/tools/compatibility/)
- 返回[网络百科总览](/knowledge/)

## 七、常见问题解答

### 为什么不能直接把图形界面客户端（如 Clash Verge Rev）说成“网络内核”？

因为许多客户端支持自由切换不同内核。例如 v2rayN 同时可以调起 Xray-core、sing-box 与 Mihomo；Clash Nyanpasu 支持切换 Mihomo 与 Clash-rs。客户端软件只管界面渲染与启停服务，真正决定是否能连接 VLESS、Hysteria 2 与 AnyTLS 的是后台运行的核心二进制程序版本。

### Mihomo、sing-box 与 Xray-core 哪一个传输速度最快？

在同台现代硬件（开启 AES-NI / ARMv8 Crypto 指令集）且使用相同加密算法与节点通道时，三者自身的加密吞吐耗时远低于家庭宽带或跨境传输上限，纯吞吐差距几乎微乎其微。真正拉开体验差距的是“订阅语法生态”“移动端/路由器内存效率”和“DNS 与流式嗅探实现方式”。

### 原版 Clash（Dreamacro）还能用于现代机场订阅吗？

不可以。原版 Clash 与 Clash.Premium 早已停止维护归档，彻底缺失 VLESS、XTLS Reality、Hysteria 2、TUIC v5 与现代 Sniffer 语法。导入现代化订阅会直接报 unsupported proxy type 错误。必须迁移至持续更新的 Mihomo 或 sing-box 家族客户端。

### 什么是规则引擎的 MRS（Mihomo）与 SRS（sing-box）二进制规则集？

传统纯文本 YAML 或 GeoSite 规则加载几万条域名时，每次启动都要耗时数秒解析字符串并占据大量内存（在 iOS NetworkExtension 50MB 红线或百元软路由上极易崩溃）。MRS 与 SRS 是分别专为 Mihomo 与 sing-box 预编译的紧凑二进制前缀/CIDR 检索树，实现毫秒启动与极低内存查表。

### Mihomo 的 dialer-proxy 和 sing-box 的 detour 字段有什么用？

两者均用于在单一内核内部原生配置“链式代理 / 前置跳板落地”（例如流量先经机场高稳专线出境，再作为前置拨号跳板送达自有固定住宅 IP 落地机），无需为了串联节点同时打开两款软件抢端口。

### 为什么路由器 OpenWrt 下的 OpenClash、Nikki 与 HomeProxy 对内核与防火墙要求不同？

OpenClash 与 Nikki 底层调度 Mihomo（其中新版 Nikki 明确要求 OpenWrt ≥ 24.10 + 内核 ≥ 5.13 + firewall4）；HomeProxy 则定位 ImmortalWrt（ARM64/AMD64）并调度 sing-box 原生路由引擎。内核差异直接决定了它们分别需要 Clash YAML 还是原生配置规则体系。

### 在同一台电脑上同时切换使用多个不同内核的客户端（比如 Clash Verge Rev + v2rayN）要注意什么？

严禁同时开启两款客户端的系统代理开关与 TUN 虚拟网卡！必须给两款软件错开混合监听端口（如 Verge 用 7897，v2rayN 用 10808/10809），且只让一个主力软件托管系统路由，另一款仅在特定终端设置环境变量临时测试。

### 怎么查看我当前安装好的客户端里面到底跑的是哪一个版本的底层内核？

打开软件左侧“设置 (Settings)”菜单中的“核心版本 / Clash Core”栏，即可看清是否显示为 Mihomo alpha/release 版本号（例如 v1.18+ / v1.19+）或 sing-box 1.10+；若在内核列表仍选中了老旧 Clash，请立即切回 Mihomo 并检查更新。
