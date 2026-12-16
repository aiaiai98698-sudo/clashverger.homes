---
title: "DNS 解析机制、防泄漏与 Fake-IP vs Redir-Host 实操完全指南"
seoTitle: "代理DNS原理｜Fake-IP与Redir-Host区别、fake-ip-filter与DNS防泄漏配置"
description: "系统拆解代理客户端中的 DNS 请求流转路径、Fake-IP 与 Redir-Host 的性能/兼容差异、proxy-server-nameserver 防止鸡生蛋死锁配置、respect-rules 防污染分流及路由器/浏览器 DoH 冲突整治。"
categoryLabel: "网络技术百科 · DNS 与解析"
schemaType: "TechArticle"
answerFirst: "80% 的“节点延迟极低但网页就是转圈打不开”以及“开启代理后公司内网、NAS、校园网失联”问题，根源都出在 DNS 解析环节。现代 Mihomo 内核最佳实践是：开启 fake-ip 模式搭配 respect-rules: true；国内与节点自身解析走阿里/腾讯 DoH（防鸡生蛋死锁且不让淘宝卡顿），海外域名经加密上游或远程节点解析（彻底消除 DNS 泄漏），并将公司内网及认证页列入 fake-ip-filter。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: Fake-IP 和 Redir-Host 模式本质区别在哪里？我到底该用哪个？
    answer: Redir-Host 会等本地 DNS 查到目标真实 IP 地址后再去核对分流规则，兼容全部软件与游戏，但存在首次请求须等真实 DNS 解析以及部分场景下向国内 DNS 发送外网域名查询（DNS 泄漏/投毒）的风险。Fake-IP 则在应用查域名时秒返回一个 198.18.x.x 保留假 IP 并由内核自己匹配域名规则，首包极快且几乎零泄露，唯一代价是极个别内网软件或 P2P 工具不认假 IP 须放进 fake-ip-filter 排除名单。日常桌面与手机优选 Fake-IP，软路由遇极罕见家电/主机异常时再考虑切 Redir-Host。
  - question: 什么是“DNS 泄漏”？为什么连上香港节点后测出来的 DNS 却依然显示是我家江苏电信宽带？
    answer: "这说明虽然您的网页 HTTP 正文流量走代理隧道出国了，但电脑向外界询问“google.com 在哪个 IP”的 UDP 53 域名解析包却直接发给了国内宽带运营商 DNS！一方面暴露了真实访问域名，另一方面常导致境外站点给您返回极慢或不准确地区的节点 IP。在 Mihomo 配置中开启 `respect-rules: true` 并配好 `nameserver-policy`（境外域走远程/加密 DNS）配合 Fake-IP 即可彻底封堵该漏洞。"
  - question: 配置里写的 proxy-server-nameserver 到底是干嘛的？可以删掉吗？
    answer: 绝对不要乱删！如果您的机场节点填的是域名（如 hk1.example.com）而不是纯数字 IP，客户端必须在还没连上代理之前先查出这个节点域名自身的真实物理 IP 才能拨号出去。proxy-server-nameserver 专门用来快速且安全地解析机场服务器节点自身，一般建议设为高速可靠的国内 DoH（如 223.5.5.5 或 dns.alidns.com），若盲目指向只能翻墙才能连上的 8.8.8.8 就会陷入死锁！
  - question: 开启 Fake-IP 模式并启动 TUN 后，为什么公司内网 *.internal、NAS .local 或校园网认证页全打不开了？
    answer: 因为操作系统向代理核心询问内网域名时，Fake-IP 返回了一个虚拟地址 198.18.0.x 而不是真实的 192.168.1.50，或者认证网关劫持被拦截。只需把 *.lan、*.local、*.edu.cn 与公司内部域名写入 dns.fake-ip-filter 过滤列表中，让它们绕过 Fake-IP 获取真实局域网 IP 即可恢复正常。
  - question: 为什么开启代理后 Chrome/Edge 浏览器自带的“使用安全 DNS (DoH)”选项需要关闭？
    answer: 当浏览器独立强制使用自己的内置 DoH 时，它可能会用加密 HTTPS 协议直接向浏览器指定的第三方服务器发 DNS 查询，直接绕过了本地 Clash 内核拦截或对某些本该直连国内站点的分流判定造成干扰。全机由 Clash 接管 DNS 时，关闭浏览器自带安全 DNS 能让规则分流精度大幅提高。
  - question: 为什么在配置 Clash DNS 时，最好不要把 8.8.8.8、1.1.1.1 直接写进 nameserver 第一行而不分流？
    answer: 如果把所有国内域名的 DNS 查询（如 taobao.com、bilibili.com）都发往海外 8.8.8.8，国内网站 CDN 会误以为你在美国，给你返回一个远在美国边缘甚至跨网拥堵的国内节点 IP，导致淘宝刷不出图片、国内网盘龟速。务必严格分治：国内走国内 DoH，境外域名通过 nameserver-policy 走加密代理查询。
  - question: Redir-Host 下如果写了传统 rules 里的 IP-CIDR 规则没加 no-resolve 会怎样？
    answer: 没有加 no-resolve 的 IP 规则会迫使核心在明明还没匹配完域名规则时，强行先通过本地 DNS 把域名解析一遍再对比 IP 段——这不仅拖慢网页首次打开响应，而且极易顺手引发 DNS 污染与泄漏。因此常规内网或 GeoIP 规则应按规范带上 no-resolve。
  - question: 在终端下有什么最快的命令检测自己本地 DNS 目前是不是已经被 Fake-IP 污染卡死了？
    answer: 在终端执行 nslookup github.com 或 dig +short baidu.com：如果在代理关闭后，这两个命令依然返回 198.18.0.x 开头的假地址，说明操作系统还缓存着软件退出前遗留的 DNS 解析缓存，运行 macOS 清理缓存命令或 Windows ipconfig /flushdns 即可秒清恢复。
---

# DNS 解析机制、防泄漏与 Fake-IP vs Redir-Host 实操完全指南

> **核心逻辑：** 网络通信永远是“**先查地址（DNS），再连通路（Routing & Proxy）**”。如果第一步解析出来的目标 IP 就已经错了、污染了、或者漏向了本地运营商，后面无论买多贵的 IEPL 专线都会感觉处处卡顿。

## 一、Fake-IP 与 Redir-Host 底层工作原理工程对比

| 对比维度 | **Fake-IP（虚拟地址映射，现代主力推荐）** | **Redir-Host（真实解析先查模式）** |
|---|---|---|
| **应用请求到达瞬间发生什么** | 内核**立刻秒回**一个保留地址池里的假 IP（如 `198.18.0.52`），同时内存中登记“198.18.0.52 = github.com”；完全免等待远端查 IP。 | 内核必须先向配置的外部 DNS 服务器发出查询、等待得到真实公网 IP 返回给应用后，才能继续下一步路由转发。 |
| **首包延迟与页面打开体感** | **零解析等待耗时（最快）**，由远端机场节点在落地侧按域名直接完成最终解析。 | 存在至少一个完整 DNS RTT 往返延时，遇境外慢 DNS 解析时体验滞后明显。 |
| **防 DNS 泄漏与防投毒能力** | **极高**：外网域名真实解析动作全程留在远程节点出口侧，本地完全不发外网明文解析请求。 | 中等偏低：国内防污染配置复杂，一旦写错回退策略极易把境外请求泄露给国内 DNS。 |
| **核心短板与排错重点** | 极少数局域网工具、NAS `.local`、游戏反作弊或校内计费认证页面看到 `198.18.x.x` 会罢工，**必须配合完善的 `fake-ip-filter`**。 | 相对兼容全部冷门局域网服务与某些老旧游戏主机联机；在现代复杂分流下配置极易踩空。 |

## 二、标准无泄漏 Mihomo DNS 生产模板（可直接粘贴进 Global Merge）

下面这份配置直接遵循当前最新 Mihomo 规范：明确分离“节点域名解析（`proxy-server-nameserver`）”“国内安全直连解析”“境外防投毒加密解析”以及“必须跳过 Fake-IP 的局域网与校验域名”：

```yaml
dns:
  enable: true
  listen: 0.0.0.0:1053
  ipv6: false
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  # 严格要求 DNS 分流引擎与 rules 保持协同一致
  respect-rules: true
  # 1. 解析“机场节点自身域名”，防止代理未建先死锁
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  # 2. 解析加密 DoH 服务本身域名用的纯 IP 引导服务器
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29
  # 3. 常规国内直连域名默认走快速清洁的国内 DoH
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  # 4. 境外域名走高可信海外加密 DNS，彻底根治 DNS 泄漏
  nameserver-policy:
    "rule-set:geolocation-!cn":
      - https://dns.google/dns-query
      - https://cloudflare-dns.com/dns-query
  # 5. 极其重要的保命排除表：拒绝给内网、对时、腾讯登录与网关认证返回假 IP
  fake-ip-filter:
    - "*.lan"
    - "*.local"
    - "*.internal"
    - "+.stun.*.*"
    - "time.*.com"
    - "ntp.*.com"
    - "+.pool.ntp.org"
    - "localhost.ptlogin2.qq.com"
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
    - "captive.apple.com"
    - "connectivitycheck.gstatic.com"
```

## 三、常见 DNS 怪现象排查与终端快速清理命令

1. **退出软件后网站全报错“无法访问，解析出 `198.18.x.x` 虚拟 IP”**
   - **成因**：操作系统底层或浏览器内存还缓存着代理运行期间签发的 Fake-IP 记录。
   - **一键修复命令**：
   ```bash
   # macOS 彻底刷新系统 DNS 缓存
   sudo dscacheutil -flushcache && sudo killall -HUP mDNSResponder
   ```
   ```powershell
   # Windows 清空本地系统 DNS 缓存（以普通或管理员 PowerShell 执行）
   ipconfig /flushdns
   ```
2. **国内 App 突然开屏图片半天出不来，或定位飘到几百公里外**
   - 检查是不是某段陈旧配置把 `nameserver` 误写成 `8.8.8.8` 第一顺位，或忘了开启 `respect-rules: true`，立刻切回阿里/腾讯 DoH 主导国内解析即可恢复同城边缘速度。

## 四、加密 DNS 协议（DoH / DoT / DoQ）选型与全平台浏览器冲突清单

### 4.1 四类现代加密上游 DNS 协议对比

| DNS 协议类型 | 默认传输协议与端口 | 核心工程特点 | Mihomo `dns` 块书写写法示例 |
|---|---|---|---|
| **传统 UDP/TCP 明文 DNS** | UDP / TCP `53` | 无任何传输加密，在公共 Wi-Fi 与运营商骨干网上最易被劫持篡改与监控 | `223.5.5.5` *(仅作 `default-nameserver` 冷启动引导用)* |
| **DNS-over-HTTPS (DoH)** | TCP `443` + TLS/HTTPS | **穿墙与防拦截兼容性最强**，外在特征与正常 HTTPS 网页完全一致 | `https://dns.alidns.com/dns-query` |
| **DNS-over-TLS (DoT)** | TCP `853` + TLS | 比明文多出独立 TLS 加密隧道，但标准 `853` 端口部分企业防火墙会拦截 | `tls://dns.alidns.com:853` |
| **DNS-over-QUIC (DoQ)** | UDP `853` | 首包握手极省 RTT 且无 TCP 队头阻塞，适合高可用节点内加速 | `quic://dns.adguard.com:853` |

### 4.2 关闭跨平台客户端隐藏内置 DNS 开关（杜绝旁路泄漏）

即使您在客户端配置写得天衣无缝，下列 3 个隐藏软件设置仍会偷偷架空 Clash 的分流解析：
1. **Chrome / Edge / Brave“使用安全 DNS”**：进入浏览器 `设置 → 隐私与安全 → 安全`，**强制关闭“使用安全 DNS”开关**，避免浏览器自己发加密包绕过系统 Clash 拦截。
2. **Firefox 独立 DoH 与自定义代理隔离**：打开 Firefox `设置 → 隐私与安全 → 基于 HTTPS 的 DNS`，切换为 **“关闭（使用系统默认解析）”**，并确认代理设置选定“使用系统代理设置”。
3. **macOS / iOS “iCloud 专用代理 (Private Relay)” 与 Android “私人 DNS”**：Android 系统若在 Wi-Fi/移动网络里手填了境外私人 DNS（如 `dns.google`），会造成在打开国内 APP 时因未经过规则分流先查境外 DNS 而变卡；建议交由现代代理核心统一托管解析。

## 五、技术实体关系边界

- **软件与服务分离**：DNS 解析分流逻辑由客户端内核本地执行；国内公共 DoH 仅负责普通规范域名解析，不承载境外流量传输。
- **不作绝对保证**：修改 DNS 仅能确保域名获取准确无污染的出口地址，不能突破目标平台自身账号地域风控、IP 段黑名单或网络物理断开约束。

## 六、关联专题与工具直达

- 查看[28款客户端支持内核总表](/software/)
- 阅读[DNS 故障专门排查剧本](/troubleshooting/dns-failure/)
- 使用[网络故障分层诊断助手](/tools/diagnostics/) · [订阅兼容性查询](/tools/compatibility/)
- 返回[网络百科总览](/knowledge/)

## 七、常见问题解答

### Fake-IP 和 Redir-Host 模式本质区别在哪里？我到底该用哪个？

Redir-Host 会等本地 DNS 查到目标真实 IP 地址后再去核对分流规则，兼容全部软件与游戏，但存在首次请求须等真实 DNS 解析以及部分场景下向国内 DNS 发送外网域名查询（DNS 泄漏/投毒）的风险。Fake-IP 则在应用查域名时秒返回一个 198.18.x.x 保留假 IP 并由内核自己匹配域名规则，首包极快且几乎零泄露，唯一代价是极个别内网软件或 P2P 工具不认假 IP 须放进 fake-ip-filter 排除名单。日常桌面与手机优选 Fake-IP，软路由遇极罕见家电/主机异常时再考虑切 Redir-Host。

### 什么是“DNS 泄漏”？为什么连上香港节点后测出来的 DNS 却依然显示是我家江苏电信宽带？

这说明虽然您的网页 HTTP 正文流量走代理隧道出国了，但电脑向外界询问“google.com 在哪个 IP”的 UDP 53 域名解析包却直接发给了国内宽带运营商 DNS！一方面暴露了真实访问域名，另一方面常导致境外站点给您返回极慢或不准确地区的节点 IP。在 Mihomo 配置中开启 respect-rules: true 并配好 nameserver-policy（境外域走远程/加密 DNS）配合 Fake-IP 即可彻底封堵该漏洞。

### 配置里写的 proxy-server-nameserver 到底是干嘛的？可以删掉吗？

绝对不要乱删！如果您的机场节点填的是域名（如 hk1.example.com）而不是纯数字 IP，客户端必须在还没连上代理之前先查出这个节点域名自身的真实物理 IP 才能拨号出去。proxy-server-nameserver 专门用来快速且安全地解析机场服务器节点自身，一般建议设为高速可靠的国内 DoH（如 223.5.5.5 或 dns.alidns.com），若盲目指向只能翻墙才能连上的 8.8.8.8 就会陷入死锁！

### 开启 Fake-IP 模式并启动 TUN 后，为什么公司内网 *.internal、NAS .local 或校园网认证页全打不开了？

因为操作系统向代理核心询问内网域名时，Fake-IP 返回了一个虚拟地址 198.18.0.x 而不是真实的 192.168.1.50，或者认证网关劫持被拦截。只需把 *.lan、*.local、*.edu.cn 与公司内部域名写入 dns.fake-ip-filter 过滤列表中，让它们绕过 Fake-IP 获取真实局域网 IP 即可恢复正常。

### 为什么开启代理后 Chrome/Edge 浏览器自带的“使用安全 DNS (DoH)”选项需要关闭？

当浏览器独立强制使用自己的内置 DoH 时，它可能会用加密 HTTPS 协议直接向浏览器指定的第三方服务器发 DNS 查询，直接绕过了本地 Clash 内核拦截或对某些本该直连国内站点的分流判定造成干扰。全机由 Clash 接管 DNS 时，关闭浏览器自带安全 DNS 能让规则分流精度大幅提高。

### 为什么在配置 Clash DNS 时，最好不要把 8.8.8.8、1.1.1.1 直接写进 nameserver 第一行而不分流？

如果把所有国内域名的 DNS 查询（如 taobao.com、bilibili.com）都发往海外 8.8.8.8，国内网站 CDN 会误以为你在美国，给你返回一个远在美国边缘甚至跨网拥堵的国内节点 IP，导致淘宝刷不出图片、国内网盘龟速。务必严格分治：国内走国内 DoH，境外域名通过 nameserver-policy 走加密代理查询。

### Redir-Host 下如果写了传统 rules 里的 IP-CIDR 规则没加 no-resolve 会怎样？

没有加 no-resolve 的 IP 规则会迫使核心在明明还没匹配完域名规则时，强行先通过本地 DNS 把域名解析一遍再对比 IP 段——这不仅拖慢网页首次打开响应，而且极易顺手引发 DNS 污染与泄漏。因此常规内网或 GeoIP 规则应按规范带上 no-resolve。

### 在终端下有什么最快的命令检测自己本地 DNS 目前是不是已经被 Fake-IP 污染卡死了？

在终端执行 nslookup github.com 或 dig +short baidu.com：如果在代理关闭后，这两个命令依然返回 198.18.0.x 开头的假地址，说明操作系统还缓存着软件退出前遗留的 DNS 解析缓存，运行 macOS 清理缓存命令或 Windows ipconfig /flushdns 即可秒清恢复。
