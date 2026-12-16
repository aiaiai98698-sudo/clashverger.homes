---
title: "DNS 故障与域名无法解析排查指南（Fake-IP 污染、内网失联与 DoH 防泄漏修复）"
seoTitle: "Clash已连接但打不开网页怎么办｜Fake-IP缓存清理、DNS泄漏与域名解析故障修复"
description: "彻底诊断代理客户端开启后测速有延迟但网页转圈报错 ERR_NAME_NOT_RESOLVED、关闭代理后依然残留 198.18.x.x、公司内网域名无法访问及浏览器安全 DNS 抢占冲突。"
categoryLabel: "故障诊断专题 · DNS 故障"
schemaType: "TechArticle"
answerFirst: "当代理节点测速全绿且能直连 IP（如能 ping 通公网数字地址），可浏览器打开网页却长时间白屏转圈甚至报错 ERR_NAME_NOT_RESOLVED 时，根因 95% 落在 DNS 链路：包括关闭代理后系统遗留 198.18.x.x Fake-IP 缓存未清、机场配置中 proxy-server-nameserver 缺失导致鸡生蛋死锁、浏览器内置“安全 DNS (DoH)”绕过分流、或企业内网域名忘记列入 fake-ip-filter。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: 为什么节点测速一切正常、软件开关也是绿的，浏览器却弹出 ERR_NAME_NOT_RESOLVED（找不到服务器的 IP 地址）？
    answer: 这说明代理通道本身大概率正常，而是您本地向外部请求“把域名翻译成 IP 地址”这一步卡死。最常见的三大原因：①客户端 DNS 块中的 default-nameserver / nameserver 填了一个在当前国内宽带下打不开的海外纯 UDP IP；②没有配置 proxy-server-nameserver 导致机场节点域名自身都解析不出来（鸡生蛋死锁）；③本地操作系统 DNS 缓存损坏或被路由器旧规则拦截。
  - question: 退出 Clash Verge Rev 之后，为什么国内网站依然打不开，命令行 nslookup 一查域名竟然解析成了 198.18.0.x？
    answer: 这是非常经典的“Fake-IP 缓存残留”现象！代理运行时客户端为了秒级接管，曾返回 198.18.x.x 保留假 IP 并记入了操作系统及浏览器的内存 DNS 缓存；软件退出后，浏览器直接复用那条过期假记录导致连不上网。Windows 运行 ipconfig /flushdns、macOS 运行 dscacheutil -flushcache 清理缓存并重启浏览器即瞬间恢复。
  - question: 开启代理后打开淘宝、网易云音乐或 B 站非常缓慢、图裂了，或者加载出一堆境外 CDN 服务器，怎么排查？
    answer: "典型“国内域名错走了境外 DNS 解析”！由于部分配置把 8.8.8.8 / 1.1.1.1 填进了主 nameserver 第一行且未打开 `respect-rules: true`，国内站点收到海外 DNS 询问后便分配了一个离你家几千公里的海外边缘 CDN IP。在 Mihomo DNS 配置里设置国内 DoH（阿里/腾讯）主导 nameserver 并开启 `respect-rules: true` 即可恢复毫秒同城 CDN 解析。"
  - question: 为什么在校园网 Wi-Fi 或公司上班时一开代理（尤其是 TUN + Fake-IP），内网系统和认证登录弹窗直接失联？
    answer: 因为校园网认证域（如 auth.* / .edu.cn）与公司内网私有后缀（如 .internal / .lan / .corp）需要由内网服务器返回精确局域网 IP。一旦被 Fake-IP 劫持返回 198.18.x.x 假地址，内网应用就会彻底失联。只需将这些内网域或 *.edu.cn 加入 dns.fake-ip-filter+ 并添加对应 DIRECT 规则即可共存。
  - question: 为什么开启了“系统代理”且机场也带规则，但去某些隐私检测站一测依然显示 DNS 泄露到了本地运营商？
    answer: 常见有两处漏网点：一是在仅开“系统代理”而未启用 TUN 的模式下，某些软件（或浏览器自带的 QUIC/WebRTC 探测）绕过系统代理发出了 UDP 53 查询；二是旧配置中的 IP-CIDR 规则没写 no-resolve 强制提前触发了本地 DNS 解析。改用完整 Fake-IP + respect-rules + TUN 或关闭浏览器自带内置 DoH 即可根治。
  - question: Chrome / Edge 设置里的“使用安全 DNS”应该怎么选才不和 Clash 打架？
    answer: 当桌面电脑或手机使用代理软件统管流量分流时，建议关闭浏览器自带的“使用安全 DNS (DoH)”选项。由客户端内核（Mihomo / sing-box）统一按 rules 分流决定哪些域名走国内阿里 DoH、哪些走远程代理，比浏览器自己在外面各自为政发 DoH 查询精确得多。
  - question: 在 OpenWrt 软路由上运行 OpenClash 后 DNS 频繁抽风（时通时断）重点检查什么？
    answer: 最常见原因是 OpenWrt 的原生 dnsmasq 与 OpenClash 内核争抢 53 端口，或者“重定向/上游转发环路”——千万别把 OpenClash 的上游 DNS 设成指向路由器自己网关（192.168.1.1:53），同时检查防泄漏设置中的本地上游确实能直连解析代理节点域。
  - question: 如何在终端里用一条安全命令验证自己目前解析出来的域名究竟是真的公网 IP、国内污染 IP 还是 198.18 假 IP？
    answer: 在终端运行 nslookup openai.com 或 nslookup baidu.com。如果在开启 Mihomo Fake-IP 接管时查国外域名显示 198.18.x.x 属于完全正常的预期行为；而如果在关闭代理后仍然出现 198.18.x.x，就证明需要立刻清理操作系统及浏览器残留缓存。
---

# DNS 故障与域名无法解析排查指南（Fake-IP 污染、内网失联与 DoH 防泄漏修复）

> **应急诊断逻辑：** 遇到“节点明明全部有延迟，可浏览器打开任意新网页提示 `ERR_NAME_NOT_RESOLVED` 或一直白屏转圈”时，**问题极可能出在域名解析（DNS）而非境外节点速度本身！**

<TroubleshootingAssistant />

## 一、六大典型 DNS 故障分诊对照表

| 实际表现症状 | 真相与底层病灶定位 | 精准立竿见影修复动作 |
|---|---|---|
| **所有节点正常，但关闭代理后浏览器仍然显示无法找到地址** | **Fake-IP (`198.18.x.x`) 残留缓存未清** | 执行系统 DNS 缓存清空命令 + 重开浏览器标签页（或访问 `chrome://net-internals/#dns` 点击 Clear host cache）。 |
| **开启代理瞬间连所有外网域名与机场节点全都报解析失败** | **死锁缺引导**：主 DNS 指向了只允许走代理才能连上的海外 IP (`8.8.8.8`)，却未配 `proxy-server-nameserver` | 在 Merge DNS 里补全 `default-nameserver: [223.5.5.5, 119.29.29.29]` 与 `proxy-server-nameserver: [https://dns.alidns.com/dns-query]` 引导节点。 |
| **国外站点顺滑秒开，但淘宝/微信/国内下载站图片打不开或速度极慢** | **国内域名错走海外 DNS**：`nameserver` 误写了境外服务器且没开 `respect-rules` | 确保 `nameserver` 默认使用国内加密 DoH，开启 `respect-rules: true`，并将境外域名独立分流进 `nameserver-policy`。 |
| **校园网弹窗、公司内网 OA、本地 NAS (`nas.local`) 全连不上** | 内网专属后缀或认证网关被 **Fake-IP 虚拟 IP 段接管截留** | 把 `*.lan`、`*.local`、公司内部后缀、校园网登录域写入 `dns.fake-ip-filter+`，配合私有网段 `DIRECT,no-resolve`。 |
| **手机或电脑在 Chrome 可以上网，换成某个特定桌面应用报找不到主机** | 应用绕过了系统代理发出原始 UDP 53 查询却遭到运营商投毒，或开启了冲突的系统级“私人 DNS” | 桌面端切换开启合规 **TUN + DNS 劫持**；安卓端关闭系统设置里失效或海外不可达的“私人 DNS（Private DNS）”。 |
| **OpenWrt 软路由装完代理全屋网速时断时续，或某台设备频繁失联** | `dnsmasq` 与核心端口 `53` / `1053` 互相转发陷入回环死锁，或者家庭 IPv6 DNS 泄露绕过代理网关 | 检查软路由 DNS 转发端口链路不互指自身；在插件明确按说明统筹或停用冲突 IPv6 解析通告。 |

## 二、常用系统清理残留 DNS 缓存 & Chrome 内置缓存清理命令

### 2.1 三端终端清理与只读验证命令
```powershell
# Windows PowerShell：清除本地系统缓存的错误 Fake-IP 记录并重新探测域名解析
ipconfig /flushdns
Resolve-DnsName github.com -ErrorAction SilentlyContinue
```

```bash
# macOS：强制清空 mDNSResponder 系统 DNS 缓存
sudo dscacheutil -flushcache && sudo killall -HUP mDNSResponder

# Ubuntu / Linux (systemd-resolved 环境)：刷新并查看当前活跃 DNS 配置状态
sudo resolvectl flush-caches
resolvectl status | head -n 25
```

### 2.2 切勿忘记浏览器自身的内存级 DNS 缓存
很多用户执行完 `ipconfig /flushdns` 发现浏览器依然报错，原因是现代 Chromium 核浏览器自己独立缓存了一套内部 DNS 表：
- 在 Chrome 地址栏输入 `chrome://net-internals/#dns`（Edge 为 `edge://net-internals/#dns`），点击页面上的 **`Clear host cache`** 按钮；
- 随后在浏览器 `设置 → 隐私和安全 → 安全` 中检查 **“使用安全 DNS (Use secure DNS)”** —— 当长期由 Clash / Mihomo 全面管理规则时，关闭该选项以避免浏览器自发 DoH 绕过分流逻辑。

## 三、一套可直接覆写挽救 95% DNS 死锁的最小安全模板

如果某老机场订阅没有提供健康稳定的 `dns` 段落，直接将以下精简模板放入 Clash Verge Rev 全局 `Merge` 中（已兼容防鸡生蛋与内网直连）：

```yaml
dns:
  enable: true
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  respect-rules: true
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  nameserver-policy:
    "rule-set:geolocation-!cn":
      - https://dns.google/dns-query
      - https://cloudflare-dns.com/dns-query
  fake-ip-filter+:
    - "*.lan"
    - "*.local"
    - "*.internal"
    - "localhost.ptlogin2.qq.com"
    - "time.*.com"
    - "ntp.*.com"
```

## 四、DNS 泄漏在线检测判读与“假内网 / 假外网”排查实战

许多技术使用者会前往 `browserleaks.com/dns` 或 `dnsleaktest.com` 做加密解析核验。看懂检测页结果的工程标准如下：

1. **理想无泄漏状态**：当您处于新加坡或美国节点时，测试结果列出的 DNS 服务器归属地应全部对应海外公共机构（如 Cloudflare / Google）或您的落地出口机房所在地，**绝对不能混杂中国内地某省电信/联通/移动的 DNS 节点**。
2. **出现国内宽带 DNS 混杂的三大高危漏点**：
   - 未关闭 Chrome / Edge 浏览器内置的安全 DNS 开关，或系统仍保留着早期配置好的固定 IPv4/IPv6 DNS 地址；
   - 仅开了局部系统代理而某些浏览器内置 WebRTC / QUIC 连接旁路直发 UDP 53 查询；
   - Mihomo 配置未写 `respect-rules: true` 导致分流前的默认并发测速泄露查询包。
3. **校园网认证弹窗与企业 OA 内网打不开的反查方法**：执行 `nslookup 内网域名` 检查是否返还了 `198.18.0.x` 虚拟假地址。只要出现 `198.18.*`，100% 证实是缺漏写入 `fake-ip-filter+` 名单所致，补上后缀并重载核心立刻恢复。

## 五、技术安全与防复发准则

1. **绝不直接改掉运营商原始静态网关却忘记记录备份**：改任何本地静态 DNS（尤其是路由器后台）前先截图保留原本 `自动获取 (DHCP)` 参数。
2. **禁止泄露敏感凭据**：提交截图或日志求援时打码隐藏订阅链接中的 `?token=` 与真实节点域名。

## 六、关联排查与工具直达

- 返回[故障诊断总览](/troubleshooting/) · [DNS 底层百科全解](/knowledge/dns/)
- 使用[网络故障分层诊断助手](/tools/diagnostics/) · [订阅兼容性查询](/tools/compatibility/)

## 七、常见问题解答

### 为什么节点测速一切正常、软件开关也是绿的，浏览器却弹出 ERR_NAME_NOT_RESOLVED（找不到服务器的 IP 地址）？

这说明代理通道本身大概率正常，而是您本地向外部请求“把域名翻译成 IP 地址”这一步卡死。最常见的三大原因：①客户端 DNS 块中的 default-nameserver / nameserver 填了一个在当前国内宽带下打不开的海外纯 UDP IP；②没有配置 proxy-server-nameserver 导致机场节点域名自身都解析不出来（鸡生蛋死锁）；③本地操作系统 DNS 缓存损坏或被路由器旧规则拦截。

### 退出 Clash Verge Rev 之后，为什么国内网站依然打不开，命令行 nslookup 一查域名竟然解析成了 198.18.0.x？

这是非常经典的“Fake-IP 缓存残留”现象！代理运行时客户端为了秒级接管，曾返回 198.18.x.x 保留假 IP 并记入了操作系统及浏览器的内存 DNS 缓存；软件退出后，浏览器直接复用那条过期假记录导致连不上网。Windows 运行 ipconfig /flushdns、macOS 运行 dscacheutil -flushcache 清理缓存并重启浏览器即瞬间恢复。

### 开启代理后打开淘宝、网易云音乐或 B 站非常缓慢、图裂了，或者加载出一堆境外 CDN 服务器，怎么排查？

典型“国内域名错走了境外 DNS 解析”！由于部分配置把 8.8.8.8 / 1.1.1.1 填进了主 nameserver 第一行且未打开 respect-rules: true，国内站点收到海外 DNS 询问后便分配了一个离你家几千公里的海外边缘 CDN IP。在 Mihomo DNS 配置里设置国内 DoH（阿里/腾讯）主导 nameserver 并开启 respect-rules: true 即可恢复毫秒同城 CDN 解析。

### 为什么在校园网 Wi-Fi 或公司上班时一开代理（尤其是 TUN + Fake-IP），内网系统和认证登录弹窗直接失联？

因为校园网认证域（如 auth.* / .edu.cn）与公司内网私有后缀（如 .internal / .lan / .corp）需要由内网服务器返回精确局域网 IP。一旦被 Fake-IP 劫持返回 198.18.x.x 假地址，内网应用就会彻底失联。只需将这些内网域或 *.edu.cn 加入 dns.fake-ip-filter+ 并添加对应 DIRECT 规则即可共存。

### 为什么开启了“系统代理”且机场也带规则，但去某些隐私检测站一测依然显示 DNS 泄露到了本地运营商？

常见有两处漏网点：一是在仅开“系统代理”而未启用 TUN 的模式下，某些软件（或浏览器自带的 QUIC/WebRTC 探测）绕过系统代理发出了 UDP 53 查询；二是旧配置中的 IP-CIDR 规则没写 no-resolve 强制提前触发了本地 DNS 解析。改用完整 Fake-IP + respect-rules + TUN 或关闭浏览器自带内置 DoH 即可根治。

### Chrome / Edge 设置里的“使用安全 DNS”应该怎么选才不和 Clash 打架？

当桌面电脑或手机使用代理软件统管流量分流时，建议关闭浏览器自带的“使用安全 DNS (DoH)”选项。由客户端内核（Mihomo / sing-box）统一按 rules 分流决定哪些域名走国内阿里 DoH、哪些走远程代理，比浏览器自己在外面各自为政发 DoH 查询精确得多。

### 在 OpenWrt 软路由上运行 OpenClash 后 DNS 频繁抽风（时通时断）重点检查什么？

最常见原因是 OpenWrt 的原生 dnsmasq 与 OpenClash 内核争抢 53 端口，或者“重定向/上游转发环路”——千万别把 OpenClash 的上游 DNS 设成指向路由器自己网关（192.168.1.1:53），同时检查防泄漏设置中的本地上游确实能直连解析代理节点域。

### 如何在终端里用一条安全命令验证自己目前解析出来的域名究竟是真的公网 IP、国内污染 IP 还是 198.18 假 IP？

在终端运行 nslookup openai.com 或 nslookup baidu.com。如果在开启 Mihomo Fake-IP 接管时查国外域名显示 198.18.x.x 属于完全正常的预期行为；而如果在关闭代理后仍然出现 198.18.x.x，就证明需要立刻清理操作系统及浏览器残留缓存。
