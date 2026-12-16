---
title: "TUN 虚拟网卡兼容性与权限冲突排除指南（Service Mode、企业 VPN 与路由抢占）"
seoTitle: "Clash TUN模式无法开启或开启即断网｜Service Mode授权与双网卡冲突排查"
description: "深度解决 Windows/macOS/Linux 开启 TUN 虚拟网卡时弹出开关回弹、Service Mode 服务启动失败、开启 TUN 后全网失联以及与公司企业 VPN/游戏加速器路由冲突难题。"
categoryLabel: "故障诊断专题 · TUN 模式"
schemaType: "TechArticle"
answerFirst: "TUN（网络层三层虚拟网卡）模式通过直接接管操作系统全部 IP 数据包解决终端 CLI、Docker 与客户端软件不读系统代理的问题，但也正因触及内核系统路由，它有三条不可逾越的铁律：第一，Windows 与 macOS 必须提前安装好最低权限的 Service Mode 守护服务或授权系统网络扩展；第二，绝对严禁在同一台设备同时启动企业办公 VPN / 游戏加速器与 Clash TUN 模式；第三，启用 TUN 后必须配置完备的 fake-ip-filter 与内网直连段。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: 为什么在 Clash Verge Rev 里每次点击 TUN 模式开关，按钮滑过去两秒又自动弹回关闭状态？
    answer: 操作系统出于安全考虑，不允许无特权的普通用户态桌面程序随随便便创造一张虚拟网卡并修改全局系统路由表。打开客户端左侧“设置 → Clash 设置 → 服务模式 (Service Mode)”，按引导点击安装并确认系统 UAC 授权（macOS 输入开机密码），待服务状态指示灯变为绿色运行中后，TUN 开关即可正常锁定启用。
  - question: 为什么我安装 Service Mode 服务点击了好几次都报错“权限拒绝”或安装失败？
    answer: 常见有三个原因：①您把免安装绿色解压版放在了系统只读保护目录下（例如 `C:\Program Files\` 无写权限区域），请移回常规用户盘或运行官方安装程序；②Windows Defender / 360 / 火绒拦截了后台服务 `clash-verge-service.exe` 注册动作；③旧版残留服务没有彻底卸载干净，建议在服务页点先“卸载服务”，重启系统再装一次新版。
  - question: 为什么我一开启 TUN 模式，不仅外网连不上，连本地微信、百度、公司 OA 内网全部一起瘫痪断网？
    answer: 最常见的两大根因：一是本机同时正开着另一款会建立虚拟网卡的软件（公司内网 VPN 如 AnyConnect / GlobalProtect、各种游戏加速器如 UU / 雷神 / 奇游），两个虚拟网卡争抢 `0.0.0.0/1` 默认路由引发环路死锁；二是订阅下发的 YAML 缺少规范 `dns` 与 `auto-route` 字段，且没有在 `fake-ip-filter` 中放行内网及网关探测地址。
  - question: 开启 TUN 后一切网页都能秒开，唯独开启网盘大文件下载或在线会议时，软件占用了特别多 CPU 并出现卡顿断流怎么办？
    answer: 这与 TUN 模式所用的网络协议栈（Stack）有关。打开客户端内 TUN 配置选项，观察当前 `stack` 参数：桌面推荐选用性能与稳定性平衡的 `mixed` 栈；如果遇到了老网卡驱动兼容问题改用 `gvisor` 兼容栈（注意在极大带宽全速下载时 gvisor 会多耗一点用户态 CPU 转换开销）；部分环境测试原生 `system` 栈最低耗能但须观察防火墙兼容度。
  - question: 我必须为了用终端 git / python / docker 去开 TUN 模式吗？平时公司用 VPN 怎么办？
    answer: 完全不一定非要长期开着 TUN！如果您平时同时挂载企业 VPN 或使用网游加速器，更安全且零路由冲突的做法是“长期关闭 TUN 模式”，仅保留常规浏览器走“系统代理”，在命令行终端窗口用 `export HTTPS_PROXY=http://127.0.0.1:7897` 临时挂上终端代理即可互不干涉！
  - question: 开启 TUN 后，局域网里的 NAS（如 nas.local）或企业域名怎么才能稳妥正常访问？
    answer: 必须双保险配置：第一，在 Merge YAML 覆写里将 `*.lan`、`*.local`、公司内部后缀填进 `dns.fake-ip-filter+`；第二，在 `prepend-rules` 顶部强制把 `10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16` 与 `100.64.0.0/10` 全部写明 `DIRECT,no-resolve`。
  - question: 卸载或关闭 Clash Verge Rev 后，怎么确认之前安装过的 Service Mode 没有在后台残留消耗资源？
    answer: 如果确定短期内不再使用 TUN 或准备更换软件，直接进入软件“设置 → 服务模式”先点击“卸载服务”；Windows 用户亦可在管理员 PowerShell 检查是否仍有 `clash_verge_service` 残留条目。
  - question: 在 Linux 桌面系统下（Ubuntu/Fedora）如何安全开启 TUN 而不必每次用 root 密码启动整个软件？
    answer: 优先通过 Clash Verge Rev 设置里的 Linux Service Mode 向导安装最小化 systemd 守护单元；若使用命令行原版 `mihomo`，在验证二进制官方 SHA-256 哈希无误的前提下，运行一次 `sudo setcap cap_net_admin,cap_net_bind_service=+ep /path/to/mihomo` 细粒度授权即可安全启动 TUN。
---

# TUN 虚拟网卡兼容性与权限冲突排除指南（Service Mode、企业 VPN 与路由抢占）

> **边界警示：** **系统只能有一张接管全网路由的虚拟网卡处于工作状态！** 一旦出现“开了 TUN 全机断网”或“开了加速器后网页报错”，80% 的故障只要退掉另一张打架的虚拟网卡就能立刻秒通。

<TroubleshootingAssistant />

## 一、TUN 失败与开启即断网五步排查清单

| 报错或断网场景 | 底层真因定位 | 唯一正确解决姿势 |
|---|---|---|
| **点击 TUN 开关 2 秒自动弹回 Off** | 普通桌面进程无权操作操作系统虚拟路由设备 | 在客户端 `设置` 安装并启动 **Service Mode**（状态图标绿灯）；Linux 检查 `setcap` 权限或 systemd 服务单元。 |
| **开 TUN 后外网和国内网同时断连，但关闭 TUN 只开“系统代理”完全正常** | **1. DNS 与 `auto-route` 缺失**；**2. 与企业 VPN / 游戏加速器冲突**；**3. MTU 过大触发空洞丢包** | 1. 退出另一款 VPN/加速器；2. 套用现代 Mihomo `dns`（含 `respect-rules` + `default-nameserver`）覆写模板；3. 在 `tun` 段测试加入 `mtu: 1400`。 |
| **开 TUN 后浏览器全正常，唯独局域网打印机 / NAS / 公司 OA 连不上** | `Fake-IP` 错误地将企业或局域网域名解析成了 `198.18.x.x` 虚拟 IP 或内网网段被吸入代理 | 将公司后缀、`*.lan`、`*.local` 写入 `fake-ip-filter+`，并在 `prepend-rules` 首行写入全部私有网段 `DIRECT,no-resolve`。 |
| **Windows 报错 `Service installation failed`** | 安全软件拦停注册系统服务、无写入权限或旧版卸载残留冲突 | 将解压便携包放至个人用户目录非系统保护区，放行官方签名校验过的主程序并先卸载旧服务再装新版。 |
| **开启 TUN 后 Docker / WSL2 还是偶尔连不上外网或 DNS 失灵** | 宿主机防火墙拦截了虚拟网卡转发表、或 `strict-route` 与本地容器子网打架 | Win11 启用 `.wslconfig` `mirrored` 镜像网络；Linux 为 `docker0` 子网放行端口并核对 `tun.auto-detect-interface: true`。 |

## 二、安全、不引发断网死锁的现代 Clash TUN 标准配置段（Global Merge）

如果您选用的老旧机场订阅配置文件自身根本没给全标准 `tun` 和 `dns` 设置，只需将下面这段经受住三端检验的配置追加进 Clash Verge Rev 全局 `Merge` 覆写中即可大幅提升稳态兼容性：

```yaml
# 稳妥且抗内网断连冲突的 TUN 默认覆写推荐参数
tun:
  enable: true
  stack: mixed          # 兼具原生内核低耗时与 gvisor 对异常并发包的高兼容性
  dns-hijack:
    - "any:53"
    - "tcp://any:53"
  auto-route: true      # 自动把默认路由导进虚拟网卡
  auto-detect-interface: true
  strict-route: false   # 若开启导致本地局域网设备访问异常或 WSL/Docker 隔离异常，保持 false 更稳妥

prepend-rules:
  - IP-CIDR,10.0.0.0/8,DIRECT,no-resolve
  - IP-CIDR,172.16.0.0/12,DIRECT,no-resolve
  - IP-CIDR,192.168.0.0/16,DIRECT,no-resolve
  - IP-CIDR,100.64.0.0/10,DIRECT,no-resolve
  - DOMAIN-SUFFIX,local,DIRECT
```

## 三、三端查看是否发生“多张虚拟网卡打架”的只读自检命令

```powershell
# Windows PowerShell：列出当前所有处于“Up (启用)”状态的网络适配器，看清有没有两张虚拟卡同时抢路由
Get-NetAdapter | Where-Object { $_.Status -eq "Up" } | Select-Object Name, InterfaceDescription, InterfaceIndex

# 查看当前默认路由到底走哪张网卡（RouteMetric 数值最低的拥有最高优先权）
Get-NetRoute -DestinationPrefix "0.0.0.0/0","0.0.0.0/1","128.0.0.0/1" -ErrorAction SilentlyContinue |
  Select-Object DestinationPrefix, NextHop, InterfaceAlias, RouteMetric
```

```bash
# macOS / Linux：检查当前激活的虚拟网卡与默认分流路由归属
ifconfig | grep -E "^[a-zA-Z0-9]+"
netstat -rn | head -n 20   # macOS 查看 0/1 与 128.0/1 劫持网卡指向谁
ip route show              # Linux 查看路由表是否残留了其他旧版 VPN tun 接口
```

## 四、主流虚拟网卡冲突场景“精准对症隔离表”（办公 VPN / WSL2 / Docker / 加速器）

不同虚拟化或网络加速组件在开启 **Clash TUN 模式** 后产生故障的物理机制不同，必须按场景精准开刀，不能盲目全关全开：

| 冲突组合对象 | 真实底层冲突机制 | 标准工程师级稳态处置办法 |
|---|---|---|
| **公司企业办公 VPN** *(AnyConnect / GlobalProtect / EasyConnect / iOA)* | 双方同时争抢操作系统默认 `0.0.0.0/1` 虚拟网卡网关路由优先级 | **绝对关闭 Clash TUN**，仅保留 Clash“系统代理”工作（或仅在有办公需求时关闭 Clash 系统代理并将公司内网网段写进绕过清单）。 |
| **Windows WSL2 (Ubuntu) 与 Docker Desktop** | Windows 宿主开启 `strict-route: true` 时可能截断 WSL 虚拟子网发回宿主的本地通信 | 在 `tun` 配置段明确设 `strict-route: false`；并在 `prepend-rules` 首部放行 `172.16.0.0/12` 与 `192.168.0.0/16`。WSL2 如需极简连通建议切 `networkingMode=mirrored`。 |
| **网游联机加速器** *(UU / 雷神 / 奇游等)* | 加速器同时拉起虚拟底层驱动与 UDP 路由劫持栈，极易与 TUN 发生回环丢包 | 玩游戏前完整退出 Clash TUN 并关闭系统代理；全屋路由透明代理场景需根据主机规则谨慎分流，避免叠套加速。 |
| **Windows UWP / Microsoft Store 应用无法联网** | Windows 安全沙盒禁止现代商店应用直接访问本地 `127.0.0.1` 回环地址 | 这正是 Clash Verge Rev 提供 **“UWP 回环解除（Loopback Utility）”** 按钮的用意——全选对应 UWP 应用保存一次即可恢复商店与原生邮件同步。 |

### 4.1 Windows Service Mode 守护服务常见卸载重装步骤

如果升级软件后遇到“服务模式开关死活变绿不了”：进入软件设置先点击 **卸载服务 (Uninstall Service)**，等 3 秒彻底重启软件后再点击 **安装服务 (Install Service)** 并通过系统 UAC 授权；若曾把绿色免安装文件夹放进需要管理员写权限的 `Program Files`，请挪回常规用户目录再操作。

## 五、技术安全与防复发准则

1. **绝不使用全局“关防火墙”排查法**：TUN 打不开或 Docker 超时应核查端口绑定的内部子网放行与服务模式权限，绝不应整个禁用 Windows Defender 防火墙或 Linux `ufw`。
2. **明确工作 vs 娱乐场景切换**：使用公司 VPN 办公及打外服加速器游戏期间，手动拨回关闭 Clash TUN 开关，仅保留普通“系统代理”或暂时切换直连是最清净的做法。

## 六、关联排查与工具直达

- 返回[故障诊断总览](/troubleshooting/) · [VPN 与代理区别](/knowledge/vpn-vs-proxy/)
- 阅读[Windows 服务模式说明](/software/windows/) · [Linux 透明权限配置](/software/linux/)
- 使用[网络故障分层诊断助手](/tools/diagnostics/)

## 七、常见问题解答

### 为什么在 Clash Verge Rev 里每次点击 TUN 模式开关，按钮滑过去两秒又自动弹回关闭状态？

操作系统出于安全考虑，不允许无特权的普通用户态桌面程序随随便便创造一张虚拟网卡并修改全局系统路由表。打开客户端左侧“设置 → Clash 设置 → 服务模式 (Service Mode)”，按引导点击安装并确认系统 UAC 授权（macOS 输入开机密码），待服务状态指示灯变为绿色运行中后，TUN 开关即可正常锁定启用。

### 为什么我安装 Service Mode 服务点击了好几次都报错“权限拒绝”或安装失败？

常见有三个原因：①您把免安装绿色解压版放在了系统只读保护目录下（例如 `C:\Program Files\` 无写权限区域），请移回常规用户盘或运行官方安装程序；②Windows Defender / 360 / 火绒拦截了后台服务 `clash-verge-service.exe` 注册动作；③旧版残留服务没有彻底卸载干净，建议在服务页点先“卸载服务”，重启系统再装一次新版。

### 为什么我一开启 TUN 模式，不仅外网连不上，连本地微信、百度、公司 OA 内网全部一起瘫痪断网？

最常见的两大根因：一是本机同时正开着另一款会建立虚拟网卡的软件（公司内网 VPN 如 AnyConnect / GlobalProtect、各种游戏加速器如 UU / 雷神 / 奇游），两个虚拟网卡争抢 `0.0.0.0/1` 默认路由引发环路死锁；二是订阅下发的 YAML 缺少规范 `dns` 与 `auto-route` 字段，且没有在 `fake-ip-filter` 中放行内网及网关探测地址。

### 开启 TUN 后一切网页都能秒开，唯独开启网盘大文件下载或在线会议时，软件占用了特别多 CPU 并出现卡顿断流怎么办？

这与 TUN 模式所用的网络协议栈（Stack）有关。打开客户端内 TUN 配置选项，观察当前 `stack` 参数：桌面推荐选用性能与稳定性平衡的 `mixed` 栈；如果遇到了老网卡驱动兼容问题改用 `gvisor` 兼容栈（注意在极大带宽全速下载时 gvisor 会多耗一点用户态 CPU 转换开销）；部分环境测试原生 `system` 栈最低耗能但须观察防火墙兼容度。

### 我必须为了用终端 git / python / docker 去开 TUN 模式吗？平时公司用 VPN 怎么办？

完全不一定非要长期开着 TUN！如果您平时同时挂载企业 VPN 或使用网游加速器，更安全且零路由冲突的做法是“长期关闭 TUN 模式”，仅保留常规浏览器走“系统代理”，在命令行终端窗口用 `export HTTPS_PROXY=http://127.0.0.1:7897` 临时挂上终端代理即可互不干涉！

### 开启 TUN 后，局域网里的 NAS（如 nas.local）或企业域名怎么才能稳妥正常访问？

必须双保险配置：第一，在 Merge YAML 覆写里将 `*.lan`、`*.local`、公司内部后缀填进 `dns.fake-ip-filter+`；第二，在 `prepend-rules` 顶部强制把 `10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16` 与 `100.64.0.0/10` 全部写明 `DIRECT,no-resolve`。

### 卸载或关闭 Clash Verge Rev 后，怎么确认之前安装过的 Service Mode 没有在后台残留消耗资源？

如果确定短期内不再使用 TUN 或准备更换软件，直接进入软件“设置 → 服务模式”先点击“卸载服务”；Windows 用户亦可在管理员 PowerShell 检查是否仍有 `clash_verge_service` 残留条目。

### 在 Linux 桌面系统下（Ubuntu/Fedora）如何安全开启 TUN 而不必每次用 root 密码启动整个软件？

优先通过 Clash Verge Rev 设置里的 Linux Service Mode 向导安装最小化 systemd 守护单元；若使用命令行原版 `mihomo`，在验证二进制官方 SHA-256 哈希无误的前提下，运行一次 `sudo setcap cap_net_admin,cap_net_bind_service=+ep /path/to/mihomo` 细粒度授权即可安全启动 TUN。
