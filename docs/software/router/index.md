---
title: OpenWrt / 软路由代理客户端深度指南（5款核验档案与固件兼容实战）
seoTitle: 软路由代理插件推荐｜OpenClash、PassWall2、Nikki与HomeProxy教程与对比
description: 深度评测OpenWrt/ImmortalWrt软路由四大主力插件及v2rayA，详解Nikki OpenWrt 24.10+ firewall4硬性门槛、HomeProxy ImmortalWrt ARM64/AMD64定位、Flash空间校验、备份回滚方案与路由器机场套餐设备限制排查。
categoryLabel: 二级专题 · 路由器客户端
dataStatus: vendor_reported
schemaType: CollectionPage
answerFirst: 路由器软路由部署不同于桌面安装软件——一旦依赖冲突或防火墙配置错乱，极易造成全屋断网甚至无法登录路由器后台。动手前必须先导出固件完整备份并核实四项前置条件：固件分支（官方 OpenWrt vs ImmortalWrt）、Linux 内核与防火墙（iptables vs firewall4/nftables）、CPU 架构与剩余 Flash 存储空间，以及所购机场套餐是否提供标准第三方订阅且允许路由器接入。
datePublished: 2026-12-16
dateModified: 2026-12-16
faq:
  - question: OpenClash、PassWall2、Nikki 和 HomeProxy 四款插件应该如何选？
    answer: 如果固件为经典 OpenWrt 且习惯完整 Clash YAML 规则管理与丰富策略界面，首选 OpenClash；如果是 OpenWrt 24.10+ 新版 firewall4 环境且追求更轻量的 Mihomo 透明代理，可评估 Nikki；如果使用的是 ImmortalWrt 官方架构且偏好 sing-box 原生性能，考察 HomeProxy；如果习惯使用 Xray/sing-box 与节点列表精细访问控制，选择 PassWall2。
  - question: OpenWrt 23.05 或更老旧的 21.02 路由器固件可以直接装新版 Nikki 吗？
    answer: 不能直接承诺兼容。根据 2026-12-09 核对的 Nikki 官方项目 README，当前版本明确要求 OpenWrt 24.10 及以上、Linux 内核 5.13 及以上与 firewall4。在旧版本固件上强行安装会导致依赖缺失或透明代理规则失效，应查询对应历史版本或改用兼容该固件的插件。
  - question: 所有的 OpenWrt 路由器都能装 HomeProxy 吗？
    answer: 不能这样假设。HomeProxy 官方仓库定位为 ImmortalWrt 环境，且明确聚焦 ARM64/AMD64 架构设备。对于传统 MIPS 小内存硬路由或非 ImmortalWrt 分支的魔改固件，必须提前核实软件源与内核依赖匹配度。
  - question: 为什么路由器明明成功装上了 OpenClash 界面，开启后全家设备却全部上不了网？
    answer: 常见根因有三类：一是只装了 LuCI 界面壳而未能成功下载对应的 Mihomo/Clash 核心二进制文件；二是路由器可用 Flash 空间不足导致 GeoIP/GeoSite 数据包写入截断损坏；三是 DNS 转发端口（dnsmasq 与代理内核 DNS 监听端口）或 firewall4 规则冲突。
  - question: 把机场订阅放到路由器上全家共用，算几台设备？会触发机场封号吗？
    answer: 取决于具体机场的服务条款。部分不限设备安装的套餐依然可能对同时活跃连接或路由器代理设有限制，另有一些品牌明确列出设备数含路由（例如 Roxi 档案标注 VIP 限 3 台含路由、SVIP 限 5 台含路由）。购买前务必确认套餐条款，并切勿把自研专属客户端服务用于软路由。
  - question: 路由器只有 16MB 或 32MB 闪存（比如普通百元硬路由）能跑 OpenClash 吗？
    answer: 极其勉强且不推荐。Mihomo 核心二进制加上 GeoIP、GeoSite 数据库及 LuCI 依赖往往需要 25–45MB 空间，强行安装会瞬间占满 overlay 分区导致系统配置无法保存甚至重启变砖。百元小闪存硬路由建议保持原厂路由功能，由终端设备运行客户端，或外挂大容量 X86/ARM 旁路由。
  - question: 为什么路由器软路由上运行 PassWall 和 PassWall2 要严格区分？
    answer: PassWall 与 PassWall2 是两个独立维护的插件包，在依赖组件、核心调度与透明代理逻辑上并不相同。不应混同两个安装包名，也切忌在同一台路由器上同时启用两款透明代理插件抢占流量。
  - question: 路由器折腾代理插件最稳妥的安全防范和回滚手段是什么？
    answer: 在 SSH 或 LuCI 动手前，务必通过“系统 → 备份与升级”下载完整配置 tar.gz 备份到本地电脑；同时优先采用“旁路由（单臂路由）”模式部署，万一软路由配置失败断网，只需把手机/电脑网关切回主路由即可秒级恢复全家上网，不影响家人正常用网。
  - question: OpenClash 的 Fake-IP 模式与 Redir-Host 模式在软路由里怎么选？
    answer: 如果家庭网络环境简单、追求网页首包快速响应且没有复杂的内网局域网互通软件（如特定银行组件、游戏主机 NAT 联机异常或部分智能家居冲突），Fake-IP 性能较好且资源开销较低；如果发现局域网内游戏主机（PS5/Switch/Xbox）连接异常或某款智能家电断联，切换为 Redir-Host 兼容模式或将对应网段/域名放入绕过列表最稳妥。
  - question: OpenWrt 固件已经从 opkg 切换为新包管理器 apk 了怎么办？
    answer: 新一代 OpenWrt 24.10 Snapshot 与部分分支正逐步引入 Alpine 系 apk 包管理器替代传统 opkg。安装 OpenClash、Nikki 或 HomeProxy 前务必先查看官方 Releases 同时提供的 .ipk 与 .apk 包格式，绝不能把 .ipk 硬塞进仅支持 apk 的新固件。
---

# OpenWrt / 软路由代理客户端深度指南（5 款核验档案与固件兼容实战）

> **核心警示：** 路由器环境没有桌面系统的“卸载重装按钮”。**动手前先做系统配置备份，核实 CPU 架构、固件版本、Flash 剩余空间与 `firewall4` 依赖，绝不盲目从陌生博客复制 `curl | sh` 远程一键脚本直接注入路由器运行。**

## 一、软路由收录代理插件全览（共 5 款核验实体）

| 插件名称 | 底层网络内核 | 核心定位与特色 | 明确前置固件/系统条件（以官方为准） | 官方核验入口 |
|---|---|---|---|---|
| [OpenClash](/clients/openclash/) | Mihomo / Clash | 生态最成熟的全功能 Clash 规则与透明代理插件 | 需配齐 Mihomo 核心、Geo 数据库及防火墙/DNS 依赖 | [vernesong/OpenClash](https://github.com/vernesong/OpenClash) |
| [PassWall2](/clients/passwall2/) | Xray / sing-box | LuCI 界面支持节点分流、多核心与精准局域网访问控制 | 勿与初代 PassWall 安装包混淆 | [Openwrt-Passwall/openwrt-passwall2](https://github.com/Openwrt-Passwall/openwrt-passwall2) |
| [Nikki](/clients/nikki/) | Mihomo | 轻量原生级 Mihomo 透明代理与策略管理 | **README 明确要求：OpenWrt ≥ 24.10、Linux 内核 ≥ 5.13、firewall4** | [nikkinikki-org/OpenWrt-nikki](https://github.com/nikkinikki-org/OpenWrt-nikki) |
| [HomeProxy](/clients/homeproxy/) | sing-box | 基于 sing-box 的现代路由透明代理管理 | **官方定位 ImmortalWrt 环境，明确 ARM64/AMD64** | [immortalwrt/homeproxy](https://github.com/immortalwrt/homeproxy) |
| [v2rayA](/clients/v2raya/) | Xray / v2ray-core | 适合部分具备足够性能与存储的 Linux 路由与网关环境 | 须按目标网关固件确认内核与存储条件 | [v2rayA/v2rayA](https://github.com/v2rayA/v2rayA) |

---

## 二、动手安装前必跑的四条只读体检命令（SSH 登录路由器执行）

在向软路由安装任何代理插件（`.ipk` 或 `.apk`，注意 OpenWrt 24.10+ 与新版快照包管理器变更）前，先通过 SSH 登录路由器执行以下命令，确认硬件是否达标：

```bash
# 1. 查看固件名称与版本号 (核对是 OpenWrt 24.10+、23.05 还是 ImmortalWrt)
cat /etc/openwrt_release

# 2. 查看 Linux 内核版本与 CPU 指令集架构
uname -rm

# 3. 查看剩余可用存储空间 (Overlay 分区至少预留 40MB 以上空间安装核心与数据库)
df -h / /overlay

# 4. 检查当前防火墙架构是否为 nftables / firewall4
which fw4 && nft --version || echo "Legacy iptables environment"
```

**判定标准：**
- 若 `/overlay` 剩余空间低于 `15MB`：**立即停止安装 OpenClash 等大型插件**，小容量路由器强装必爆存储导致断网。
- 若 `cat /etc/openwrt_release` 显示低于 `24.10` 且无 `fw4`：**切勿强装最新版 Nikki**，请核实对应固件兼容版本或改用适配当前防火墙的方案。
- 若存在双插件需求：**绝对禁止同时开启两个透明代理插件**（如同时运行 OpenClash 与 PassWall2），两者的 `nftables` 劫持链条会立刻产生流量环路死锁。

---

## 三、旁路由（单臂网关）安全架构 vs 主路由部署对比

对于有家庭成员同住的用户，强烈建议优先考察“**主路由保持原厂稳定拨号 + 旁路由承担代理网关**”的拓扑方案：

| 对比维度 | 主路由直接集成代理插件 | 独立旁路由（单臂网关）方案 |
|---|---|---|
| **抗故障韧性** | 一旦插件报错或升级失败，全屋有线/Wi-Fi 瞬间彻底瘫痪 | 旁路由宕机时，只需将手机或电视网关改回主路由 IP，30 秒恢复正常上网 |
| **硬件性能与存储** | 普通无线主路由 CPU 与闪存普遍孱弱，跑高强度加密易发烫掉线 | 可采用低功耗 X86 (N100/J4125) 或高性能 ARM 盒子专门处理加密与规则匹配 |
| **精细设备分流** | 需在主路由后台为每台终端配置访问控制 | 只有手动指向旁路由网关的设备（如 Apple TV、游戏主机、工作机）才走旁路由，家人手机完全走主路由直连 |

---

## 四、软路由环境下的机场订阅兼容与设备数硬性约束

并非所有机场都能直接放入路由器长期运行！部署前必须用[订阅兼容性查询](/tools/compatibility/)完成三项核验：
1. **排除所有“专属客户端限定”品牌**：例如飞猫云（主打专属软件）、快狸常规月付（无第三方订阅）等，由于软路由不可能运行服务商定制的 Windows/Android 闭源程序，这类品牌完全无法接入 OpenClash 或 Nikki。
2. **明确核心与协议一致性**：如果采用 OpenClash / Nikki（Mihomo 内核），服务商提供的订阅必须包含有效节点且支持 Clash YAML；如果使用 HomeProxy（sing-box 内核），必须确认服务商后台提供原生 `sing-box` 订阅链接或经过本地安全转换。
3. **检查设备数与路由器条款**：部分品牌在套餐详情中对路由器设备有专门口径（如 Roxi 档案明确注明 VIP 同时在线 3 台含路由、SVIP 同时在线 5 台含路由）；支持第三方订阅的[光速云](/brands/guangsuyun/)资料标注极速版不限设备且支持 Clash 第三方订阅，但在家庭多端高并发使用时仍建议关注官方服务条款与月度流量配额。

---

## 五、软路由排错与安全回滚三步铁律

1. **安装前备份，出事后优先恢复备份**：在 LuCI 后台 `系统 → 备份与升级` 保留完好配置；一旦插件导致 LAN 口断连，先拔掉网线直连或进入 Failsafe 安全模式还原。
2. **禁止在代理插件里直接勾选“覆写全部 DNS 却未保留国内解析”**：路由器端的 DNS 劫持若配置不当，会导致微信、支付 App 与本地宽带 IPTV 机顶盒出现严重异常。务必在插件的访问控制或绕过列表里放行 IPTV 网段与国内直连 DNS。
3. **妥善保管路由器管理后台密码与订阅链接**：如果把家庭路由器开启了外网管理访问（极不推荐），任何人登录 LuCI 后台即可直接查看明文保存的机场订阅 URL，务必严禁把路由器管理端暴露至公网。

### 5.1 软路由安装前只读诊断脚本与“一键止损恢复”操作指南

通过 SSH 登录 OpenWrt / ImmortalWrt 路由器后，先花 30 秒执行下面这组只读环境摸底命令，能直接筛除 90% 的“装完变砖 / 界面打不开 / 内核启动失败”：

```sh
# 1. 检查固件大版本分支与防火墙组件（区分 OpenWrt vs ImmortalWrt 与 firewall4 vs 旧版 firewall3）
cat /etc/openwrt_release
uname -r
which fw4 iptables nft

# 2. 检查精确 CPU 架构（避免下错 x86_64 与 aarch64_cortex-a53 的 Mihomo 核心文件）
opkg print-architecture 2>/dev/null || apk --print-arch 2>/dev/null

# 3. 核对剩余可用 Flash 空间（重点观察 /overlay 的 Available 列！低于 20MB 请立即放弃本地插件方案）
df -h /overlay /tmp

# 4. 安装或调整配置前，现场在终端留存本地网络与防火墙快照
cp /etc/config/network /root/network.bak.$(date +%Y%m%d)
cp /etc/config/dhcp /root/dhcp.bak.$(date +%Y%m%d)
cp /etc/config/firewall /root/firewall.bak.$(date +%Y%m%d)
```

一旦某次调整后全屋无法上网、甚至怀疑插件拖垮了路由 CPU，**在能 SSH 连上的情况下立即执行三步止损回滚**：
1. **停止代理插件服务**：`/etc/init.d/openclash stop`（或 `/etc/init.d/nikki stop` / `/etc/init.d/homeproxy stop`），同时取消开机自启 `disable` 防止重启继续循环；
2. **还原原始 `dhcp` / `firewall` / `network` 配置**：将刚刚留存的 `.bak` 文件覆盖回 `/etc/config/` 并执行 `/etc/init.d/dnsmasq restart && /etc/init.d/firewall restart`；
3. **如果连后台都彻底失联**：利用网线直连路由器 LAN 口并长按硬件 Reset 键进入官方恢复/Failsafe 安全模式，刷回动手前从 LuCI 下载到本地电脑桌面的完整 `.tar.gz` 备份包。

### 5.2 四大软路由插件深层选型与硬件匹配标准（不靠体感靠参数）

| 插件项目 | 底层核心 | 固件与系统硬要求 | 闪存与内存建议门槛 | 最适合的家庭网络场景 |
|---|---|---|---|---|
| **[OpenClash](/clients/openclash/)** | Mihomo / Clash | 兼容性跨度广，须配齐 `dnsmasq-full`、`curl`、iptables/nftables 依赖与内核文件 | **可用 Flash ≥ 35–50MB，内存 ≥ 256MB**（跑大规则集建议 512MB+） | 社区生态最庞大、攻略最多，需要精细控制策略组与多种覆写模板的经典 OpenWrt 设备。 |
| **[Nikki](/clients/nikki/)** | Mihomo | **README 明确要求：OpenWrt ≥ 24.10、Linux 内核 ≥ 5.13、firewall4 (nftables)** | 中等（256MB–512MB 内存即可顺畅运行轻量透明代理） | 已升级到官方最新 OpenWrt 24.10+ 且偏好更原生、现代、结构精简的 Clash 透明代理架构。 |
| **[HomeProxy](/clients/homeproxy/)** | **sing-box** | **官方定位 ImmortalWrt，且主要面向 ARM64 / AMD64** | **内存 ≥ 256MB–512MB，Flash ≥ 30MB** | 采用 ImmortalWrt 固件、希望全屋直接调度 sing-box 原生高性能 JSON 规则与现代传输协议。 |
| **[PassWall2](/clients/passwall2/)** | **Xray / sing-box** | 需严格与早期初代 `PassWall` 包名区分，须配齐对应核心组件 | 中等（按加载节点数与分流列表规模弹性占用） | 惯用节点 URI 列表管理、重点需要细粒度局域网设备分流/访问控制的路由玩家。 |

### 5.3 旁路由单臂网关最稳配置要点（防 Wi-Fi IPv6 泄漏与 IPTV 断播）

将 N100 X86 软路由或 NanoPi R2S/R4S 配置为单臂旁路由（LAN 口设为同网段空闲固定 IP 如 `192.168.1.2`，网关指向主路由 `192.168.1.1`）时，全网最容易被忽略的三个致命细节如下：
1. **关闭旁路由 LAN 口上的“DHCP 服务（勾选忽略此接口）”**：两台路由器同时发 DHCP 租约会引发全屋手机随机抢网关断网。继续由稳定可靠的主路由统一分配局域网 IP；只有测试手机/苹果 TV 手动修改静态网关为 `192.168.1.2` 或主路由 DHCP 下发按需指向。
2. **明确处置家庭 IPv6 与 IPTV 机顶盒流量**：国内大量家庭宽带默认下发原生 IPv6 地址。如果主路由分配了 IPv6 网关而旁路由上的 OpenClash 只接管了 IPv4、或者未接管 IPv6 DNS，手机会直接通过 IPv6 直连导致“明明规则写了代理却依然暴露原 IP 或海外打不开”。**稳妥做法**：在实验旁路由期间先将针对实验终端的 IPv6 设为由代理内核规范接管或按规则明确禁用/分流，同时在主路由独立划出 IPTV 机顶盒 MAC 直连直通，彻底避免晚上家人看电视卡顿。
3. **关闭软路由内的无限制远程外网访问端口**：确认防火墙 WAN 区域（或旁路由单臂安全策略）禁止从外部公网直接连接 LuCI `80/443` 或 Mihomo 面板 `9090` 端口。切记：**路由器后台里明文存放着你购买的所有机场完整订阅 URL！**

### 5.4 OpenWrt 固件升级、闪存清理与 `firewall4` (`nftables`) 高阶避坑全清单

软路由运维和手机 PC 最大区别在于：**手机断网只影响你一个人且 10 秒就能删 App，路由器配坏了整个家庭的智能家居、Wi-Fi、工作电脑甚至电视全会一起断联。** 如果你打算长期在 OpenWrt / ImmortalWrt 中稳定跑通第三方机场订阅，必须吃透以下四项底线工程能力：

1. **辨别路由器软件源到底属于 `opkg`（传统包管理）还是新版 `apk`（Alpine Linux 包格式）**
   从 OpenWrt 24.10 / Snapshot 演进至未来版本过程中，底层包管理工具正逐步由传统 `.ipk` (`opkg`) 向现代更快的 `.apk` 体系迁移。前往 [OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) 或 [HomeProxy](/clients/homeproxy/) 的 GitHub Releases 页下载安装包时，先在 SSH 运行 `which opkg apk` 确认当前固件只认哪一种包扩展名。混装不仅报错失败，强加参数更有可能破坏系统基础共享库 `libc` 或 `firewall4`。
2. **避免百元小内存硬路由强上全量 Clash 规则导致夜间内存溢出重启（OOM Reboot）**
   不少低价百元级硬路由只配了 **128MB 内存和 16MB–32MB 闪存**，勉强扩容装进 Mihomo 内核后，一旦加载包含几万条记录的 `yaml`/`text` 文本格式 GeoSite 规则以及高并发 Web 面板，夜间哪怕几台设备同时开视频缓存就会将 RAM 吃干，触发 Linux Kernel Out-of-Memory 杀手随机踢死 `hostapd`（导致全屋 Wi-Fi 瞬间消失重连）。
   - **硬核优化解法**：第一，确认采用 **MRS / SRS 二进制规则集格式** 而非庞大文本 YAML 规则；第二，若固件内存 ≤ 256MB，**放弃在主路由跑全量插件**，转而在主路由保持纯原厂高速硬件转发，仅在桌面电脑与手机运行第三方客户端，或花小钱添置一台独立 X86 (J4125/N100) / ARM (NanoPi R4S/R5S) 专门跑旁路由。
3. **DNS 分流与国内宽带防污染黄金组合：`dnsmasq` 与代理内核精准分工**
   在路由器上导致“打开 B 站居然卡成幻灯片，测百度 ping 值居然上百毫秒”的常见元凶，不是带宽不够，而是路由器上的 `dnsmasq` 把**全部域名请求一股脑转发给了海外 DNS 解析**！在 OpenClash / Nikki / HomeProxy 界面设置中，务必严格遵循“分域解析”：
   - 国内常见域名（`cn` / `geosite:cn`）必须走本地宽带分配或国内加密 DoH（如 `223.5.5.5` / `https://dns.alidns.com/dns-query` 公共节点），确保抖音、微信图片、网盘和本地 CDN 依然返回同城边缘服务器 IP；
   - `geolocation-!cn` 海外分类域名再交由代理通道内解析或 Fake-IP 接管；
   - 如家里连着运营商机顶盒（IPTV 组播/专网）或智能电表/门锁网段，务必利用插件的“旁路/绕过局域网控制（LAN Access Control）”将它们的内网 IP 或 MAC 设为 **完全不经过代理网关**。
4. **如何在保留现有节点配置下安全测试全新固件升级？**
   OpenWrt 大版本跨级升级（例如从 OpenWrt 23.05 `iptables/fw4` 跨向 24.10+ 或切换 ImmortalWrt）时，**切忌勾选“保留所有第三方插件配置文件并覆盖刷机”**——极容易因为新旧系统架构不匹配引发启动无限重启。安全姿势是：**先导出纯净的三样纯文本**（① 宽带 PPPoE 拨号账号密码、② 内网静态 DHCP 固定 IP 分配表、③ 各家机场订阅链接 URL），以“不保留旧配置”刷入全新干净系统后，先测通普通上网，最后按新系统环境安装纯净的 Nikki / OpenClash / HomeProxy 并填入订阅链接。

---

## 六、GEO 实体知识与来源关系表

| 实体关系 / 属性 | OpenWrt / 软路由事实归属与边界 | 来源与核验状态 |
|---|---|---|
| `Nikki` → 硬性系统条件 → `OpenWrt ≥ 24.10 + 内核 ≥ 5.13 + firewall4` | 不得承诺兼容 23.05 及更早旧固件 | `nikkinikki-org/OpenWrt-nikki` README（2026-12-09 核对） |
| `HomeProxy` → 定位 → `ImmortalWrt + ARM64/AMD64` | 不能描述为通用于全部第三方 OpenWrt 设备 | `immortalwrt/homeproxy` 说明（2026-12-09 核对） |
| `OpenClash` → 依赖 → `Mihomo/Clash 核心 + 足够 Flash + DNS/防火墙协同` | 只装界面缺核心或闪存溢出必导致无法联网 | `vernesong/OpenClash` 项目文档（2026-12-09 核对） |
| `PassWall2` ≠ `PassWall` | 包名、插件结构与依赖相互独立 | `Openwrt-Passwall/openwrt-passwall2`（2026-12-09 核对） |

---

## 七、常见问题解答

### OpenClash、PassWall2、Nikki 和 HomeProxy 四款插件应该如何选？

如果固件为经典 OpenWrt 且习惯完整 Clash YAML 规则管理与丰富策略界面，首选 OpenClash；如果是 OpenWrt 24.10+ 新版 firewall4 环境且追求更轻量的 Mihomo 透明代理，可评估 Nikki；如果使用的是 ImmortalWrt 官方架构且偏好 sing-box 原生性能，考察 HomeProxy；如果习惯使用 Xray/sing-box 与节点列表精细访问控制，选择 PassWall2。

### OpenWrt 23.05 或更老旧的 21.02 路由器固件可以直接装新版 Nikki 吗？

不能直接承诺兼容。根据 2026-12-09 核对的 Nikki 官方项目 README，当前版本明确要求 OpenWrt 24.10 及以上、Linux 内核 5.13 及以上与 firewall4。在旧版本固件上强行安装会导致依赖缺失或透明代理规则失效，应查询对应历史版本或改用兼容该固件的插件。

### 所有的 OpenWrt 路由器都能装 HomeProxy 吗？

不能这样假设。HomeProxy 官方仓库定位为 ImmortalWrt 环境，且明确聚焦 ARM64/AMD64 架构设备。对于传统 MIPS 小内存硬路由或非 ImmortalWrt 分支的魔改固件，必须提前核实软件源与内核依赖匹配度。

### 为什么路由器明明成功装上了 OpenClash 界面，开启后全家设备却全部上不了网？

常见根因有三类：一是只装了 LuCI 界面壳而未能成功下载对应的 Mihomo/Clash 核心二进制文件；二是路由器可用 Flash 空间不足导致 GeoIP/GeoSite 数据包写入截断损坏；三是 DNS 转发端口（dnsmasq 与代理内核 DNS 监听端口）或 firewall4 规则冲突。

### 把机场订阅放到路由器上全家共用，算几台设备？会触发机场封号吗？

取决于具体机场的服务条款。部分不限设备安装的套餐依然可能对同时活跃连接或路由器代理设有限制，另有一些品牌明确列出设备数含路由（例如 Roxi 档案标注 VIP 限 3 台含路由、SVIP 限 5 台含路由）。购买前务必确认套餐条款，并切勿把自研专属客户端服务用于软路由。

### 路由器只有 16MB 或 32MB 闪存（比如普通百元硬路由）能跑 OpenClash 吗？

极其勉强且不推荐。Mihomo 核心二进制加上 GeoIP、GeoSite 数据库及 LuCI 依赖往往需要 25–45MB 空间，强行安装会瞬间占满 overlay 分区导致系统配置无法保存甚至重启变砖。百元小闪存硬路由建议保持原厂路由功能，由终端设备运行客户端，或外挂大容量 X86/ARM 旁路由。

### 为什么路由器软路由上运行 PassWall 和 PassWall2 要严格区分？

PassWall 与 PassWall2 是两个独立维护的插件包，在依赖组件、核心调度与透明代理逻辑上并不相同。不应混同两个安装包名，也切忌在同一台路由器上同时启用两款透明代理插件抢占流量。

### 路由器折腾代理插件最稳妥的安全防范和回滚手段是什么？

在 SSH 或 LuCI 动手前，务必通过“系统 → 备份与升级”下载完整配置 tar.gz 备份到本地电脑；同时优先采用“旁路由（单臂路由）”模式部署，万一软路由配置失败断网，只需把手机/电脑网关切回主路由即可秒级恢复全家上网，不影响家人正常用网。

### OpenClash 的 Fake-IP 模式与 Redir-Host 模式在软路由里怎么选？

如果家庭网络环境简单、追求网页首包快速响应且没有复杂的内网局域网互通软件（如特定银行组件、游戏主机 NAT 联机异常或部分智能家居冲突），Fake-IP 性能较好且资源开销较低；如果发现局域网内游戏主机（PS5/Switch/Xbox）连接异常或某款智能家电断联，切换为 Redir-Host 兼容模式或将对应网段/域名放入绕过列表最稳妥。

### OpenWrt 固件已经从 opkg 切换为新包管理器 apk 了怎么办？

新一代 OpenWrt 24.10 Snapshot 与部分分支正逐步引入 Alpine 系 apk 包管理器替代传统 opkg。安装 OpenClash、Nikki 或 HomeProxy 前务必先查看官方 Releases 同时提供的 .ipk 与 .apk 包格式，绝不能把 .ipk 硬塞进仅支持 apk 的新固件。
