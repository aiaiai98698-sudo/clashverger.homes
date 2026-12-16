---
title: "系统代理异常与关闭后全网断网恢复指南（ERR_PROXY_CONNECTION_FAILED 急救）"
seoTitle: "关闭Clash后无法上网怎么办｜清理Windows注册表与macOS系统代理残留教程"
description: "彻底解决软件崩溃、强制关机或直接退出 Clash Verge Rev 后微信能聊但 Chrome/Edge 全部断网报错 ERR_PROXY_CONNECTION_FAILED 的系统代理残留问题，提供一分钟恢复命令行。"
categoryLabel: "故障诊断专题 · 系统代理"
schemaType: "TechArticle"
answerFirst: "每次关掉 Clash 或电脑重启之后，突然出现“微信/QQ 照样正常收消息，可 Chrome、Edge、Safari 却打不开任何国内网站并报错 ERR_PROXY_CONNECTION_FAILED”，100% 是“系统代理端口残留”——浏览器仍在傻傻连接已经被关闭停掉的 127.0.0.1:7897。绝不要去重装系统或买新网卡！只需重新打开客户端把“系统代理”开关开一下再手动关掉，或执行一条原生命令清空系统代理注册表/networksetup 开关，3 秒即可秒愈。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: 为什么退出 Clash Verge Rev 之后，微信和下载工具依然通畅，只有浏览器打不开网页报 ERR_PROXY_CONNECTION_FAILED？
    answer: 因为桌面微信等软件默认自带独立直连穿透机制、不受操作系统系统代理设置控制；而 Chrome、Edge、Safari 以及系统更新严格读取操作系统的“手动代理服务器”配置（127.0.0.1:7897）。软件闪退或强关时没来得及把系统代理拨回关闭态，浏览器流量就会全都扑向一个空无一人的本地端口报错失败。
  - question: 如果我刚刚已经强行把代理软件卸载删除了，现在电脑系统代理还残留在 127.0.0.1 上怎么救？
    answer: 不需要重装软件再卸！Windows 只需打开“设置 → 网络和 Internet → 代理”，关闭“使用代理服务器”开关并保存（或在 PowerShell 执行一行 ProxyEnable 归 0 命令）；macOS 打开“系统设置 → 网络 → Wi-Fi → 详细信息 → 代理”，把里面勾选了的网页/安全网页/SOCKS 代理全关掉即可瞬间恢复。
  - question: 为什么我把 Windows/macOS 系统代理明确关掉了，唯独 Chrome 浏览器还是报错连不上，换个 Edge 却正常了？
    answer: 八成是您的 Chrome 里装了代理管理扩展插件（如 Proxy SwitchyOmega、ZeroOmega 或公司安全扩展），而且插件一直死死锁定了之前设置的“127.0.0.1:7890”情景模式！点开浏览器右上角拼图图标，将扩展程序切换回“直接连接”或“系统代理”模式即可恢复。
  - question: 为什么开着代理软件的时候，公司企业内部网地址（如 192.168.10.x 或 oa.company.local）反而不通了？
    answer: 说明系统代理的“绕过列表 (Bypass)”里缺少您的公司内部域名或私有 IP 段。进入客户端“设置 → 系统代理 → 代理绕过”，确保包含 `localhost;127.*;10.*;172.16.*;192.168.*;<local>` 以及您的企业内网域后缀（注意不要贴 YAML 格式，Windows 用分号分隔，macOS 用逗号/逐行）。
  - question: Clash Verge Rev 切换使用过程中，开启“系统代理”和“自动设置代理 (PAC)”有什么区别？
    answer: 默认最稳定推荐的是直接开启“系统代理（HTTP 混合端口 `127.0.0.1:7897`）”配合内核内部的“规则 (Rule)”分流。PAC 模式依赖额外的本地脚本文件响应规则，在部分新版 Windows 与特定杀毒拦截下容易出现加载缓慢或规则失灵，已逐渐被内核直接分流取代。
  - question: 开了 Clash“系统代理”后，为什么系统里面的命令 git、npm、pip 甚至微信内置小程序偶尔不听使唤走代理？
    answer: 因为“系统代理”仅仅是在应用层发出建议，绝大多数控制台命令行（Bash/Zsh/PowerShell）以及采用自写底层网络库的软件压根不会去读系统代理配置。要么在当前终端手动导出 HTTPS_PROXY 环境变量，要么开启内核级 Service Mode + TUN 虚拟网卡。
  - question: 每次电脑正常关机重启前，需要专门右键点“退出”代理软件吗？
    answer: 强烈建议关机或卸载前养成先在软件界面手动点一次“关闭系统代理”或右键系统托盘“退出 (Quit)”的好习惯！当软件以标准信号优雅退出时会自动还原系统代理开关；只有直接断电、蓝屏重启或任务管理器强杀进程才会遗留端口残留。
  - question: 为什么检查 Windows 系统设置代理明明已经是关的，但还是提示代理连接拒绝？
    answer: 请顺手再排查两个容易被忽视的角落：①环境变量（输入 `set | findstr /I proxy` 看是否曾永久在系统环境变量写死了 `HTTP_PROXY`）；② `netsh winhttp show proxy` 查看 Windows 底层 WinHTTP 是否残留了某历史软件写进去的无效配置。
---

# 系统代理异常与关闭后全网断网恢复指南（`ERR_PROXY_CONNECTION_FAILED` 急救）

> **应急诊断结论：** `微信正常 + 浏览器全部报 ERR_PROXY_CONNECTION_FAILED` = **99.9% 操作系统“代理设置开关未复位”或“浏览器插件锁死旧端口”**，完全不是网卡坏了、也不用修补操作系统内核！

<TroubleshootingAssistant />

## 一、Windows 10/11：三招秒杀系统代理残留断网

### 方法 1：图形设置界面直接手动拨回（零技术门槛）
1. 按键盘 `Win + I` 打开 **Windows 设置**；
2. 点击 **网络和 Internet** → 点击 **代理 (Proxy)**；
3. 找到底部的 **“手动设置代理 → 使用代理服务器”**，点击 **编辑**，将开关拨为 **关 (Off)** 并点击保存，刷新浏览器瞬间通网。

### 方法 2：PowerShell 一键核查并清除残留（最快且同时排查环境变量 & WinHTTP）
```powershell
# 1. 查看当前 WinINet（浏览器系统代理）是否仍卡死指向 127.0.0.1
Get-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings" | Select-Object ProxyEnable, ProxyServer

# 2. 一键安全复位关闭系统代理开关（不破坏其它网络设置）
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings" -Name ProxyEnable -Value 0

# 3. 顺便检查是否曾误加过 WinHTTP 代理或全局用户级代理环境变量
netsh winhttp show proxy
# 如果上面返回非“直接访问”，再执行复位：netsh winhttp reset proxy
[Environment]::GetEnvironmentVariable("HTTPS_PROXY", "User")
```

## 二、macOS：原生 `networksetup` 强力复位工具

在 MacBook 强杀进程或核心卡死崩溃退出后，Safari 与系统更新会彻底失联。打开系统内置“终端 (Terminal)”依次粘贴运行以下只读查验与清理语句：

```bash
# 1. 先看看自己当前连的是哪个网络服务名称（一般为 "Wi-Fi" 或 "USB 10/100/1000 LAN"）
networksetup -listallnetworkservices

# 2. 检查当前 Wi-Fi 下三大代理开关的残留状态
networksetup -getwebproxy "Wi-Fi"
networksetup -getsecurewebproxy "Wi-Fi"
networksetup -getsocksfirewallproxy "Wi-Fi"

# 3. 一键清零全套手动系统代理状态（立即恢复纯物理直连！）
networksetup -setwebproxystate "Wi-Fi" off
networksetup -setsecurewebproxystate "Wi-Fi" off
networksetup -setsocksfirewallproxystate "Wi-Fi" off

# 4. 如果设置了 PAC 自动代理文件，一并重置关闭
networksetup -setautoproxystate "Wi-Fi" off
```
*(提示：如果您的苹果电脑连接的是有线网线扩展坞而非 Wi-Fi，只需把上面命令双引号里的 `"Wi-Fi"` 替换成第一步打印出的真实有线网卡名字即可。)*

## 三、常见残留陷阱对照（为什么全关了依然浏览器报错？）

| 特殊盲区症状 | 隐蔽真正诱因 | 处理姿势 |
|---|---|---|
| Edge 能打开国内网页了，唯独 **Chrome / Firefox** 报错 | 浏览器自身安装并启用了 **SwitchyOmega / ZeroOmega**，或 Firefox 独立开启了非系统代理设置 | Chrome 插件栏切至“直接连接 / 系统代理”；Firefox 打开设置搜索“代理”改为“不使用代理”或“使用系统代理设置”。 |
| 终端（`curl` / `git` / `npm`）关闭 Clash 后一直连不上 `127.0.0.1:7897` | 用户以前在 `~/.zshrc`、`~/.bash_profile` 或 Windows 高级系统属性环境变量写死了固定 `HTTP_PROXY` | 临时终端执行 `unset http_proxy https_proxy all_proxy`，并清理 shell 启动脚本或 Windows 用户环境变量里的固定代理行。 |
| 刚打开软件时一切好使，运行几分钟自动把系统代理关闭掉了 | 同一台电脑还装了老旧杀软（或第二个代理软件的后台服务定时巡检改写恢复网络设置） | 卸载多余重复代理类软件；检查安全软件记录是否自动重置了代理注册表项。 |

## 四、WinHTTP 底层残留与命令行终端（Git/npm/pip）代理断连专题整治

即便浏览器已经恢复正常，开发者或重度办公用户也极常碰到 **Windows `winget`、Office 激活、Git 推拉代码、Docker 拉镜像** 与浏览器完全表现不一致的现象——核心原因是 Windows 系统内部其实并存着 **WinINET（IE/Edge/Chrome 读取的用户注册表）** 与 **WinHTTP（底层系统服务进程读取的独立通道）** 两套配置：

```powershell
# 1. 查看 Windows 系统服务层 (WinHTTP) 是否被历史旧软件偷偷写死了无效代理地址
netsh winhttp show proxy

# 2. 若显示指向 127.0.0.1:7890/7897 且当前并不打算走代理，以管理员 PowerShell 一键清空还原为直连：
netsh winhttp reset proxy
```

### 4.1 验证终端当前实际生效的 HTTP 代理通道（macOS / Linux / Windows）

```bash
# macOS / Linux 查看当前 Shell 是否意外写死了失效的固定代理环境变量
env | grep -i -E "http_proxy|https_proxy|all_proxy|no_proxy"
# 若想在当前终端窗口立刻恢复全直连（不改动全局软件），运行以下一行注销变量：
unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY
```

- **养成开发与浏览分离习惯**：无需为了让终端走代理而长期硬塞固定环境变量进 `~/.zshrc`；建立两个简短的终端别名函数 `proxy_on` 与 `proxy_off`，仅在执行 GitHub 同步时随手打开，平时保持纯净直连即可彻底消除终端假死。

## 五、技术安全与防复发准则

1. **绝不使用不明来历“网络重置修复 EXE”**：这类第三方网传软件经常强行修改系统的 LSP/Winsock 目录导致原本正常的局域网打印机或内网办公失效；系统自带的 `Settings`、`PowerShell` 和 `networksetup` 已足够解决 100% 系统代理开关残留。
2. **禁止泄露敏感凭据**：求助截图需打码隐藏任何订阅 `?token=` 与服务器地址。

## 六、关联排查与工具直达

- 返回[故障诊断总览](/troubleshooting/) · [多软件端口冲突处理](/troubleshooting/proxy-conflict/)
- 阅读[Windows 代理指南](/software/windows/) · [macOS 代理指南](/software/macos/)
- 使用[网络故障分层诊断助手](/tools/diagnostics/)

## 七、常见问题解答

### 为什么退出 Clash Verge Rev 之后，微信和下载工具依然通畅，只有浏览器打不开网页报 ERR_PROXY_CONNECTION_FAILED？

因为桌面微信等软件默认自带独立直连穿透机制、不受操作系统系统代理设置控制；而 Chrome、Edge、Safari 以及系统更新严格读取操作系统的“手动代理服务器”配置（127.0.0.1:7897）。软件闪退或强关时没来得及把系统代理拨回关闭态，浏览器流量就会全都扑向一个空无一人的本地端口报错失败。

### 如果我刚刚已经强行把代理软件卸载删除了，现在电脑系统代理还残留在 127.0.0.1 上怎么救？

不需要重装软件再卸！Windows 只需打开“设置 → 网络和 Internet → 代理”，关闭“使用代理服务器”开关并保存（或在 PowerShell 执行一行 ProxyEnable 归 0 命令）；macOS 打开“系统设置 → 网络 → Wi-Fi → 详细信息 → 代理”，把里面勾选了的网页/安全网页/SOCKS 代理全关掉即可瞬间恢复。

### 为什么我把 Windows/macOS 系统代理明确关掉了，唯独 Chrome 浏览器还是报错连不上，换个 Edge 却正常了？

八成是您的 Chrome 里装了代理管理扩展插件（如 Proxy SwitchyOmega、ZeroOmega 或公司安全扩展），而且插件一直死死锁定了之前设置的“127.0.0.1:7890”情景模式！点开浏览器右上角拼图图标，将扩展程序切换回“直接连接”或“系统代理”模式即可恢复。

### 为什么开着代理软件的时候，公司企业内部网地址（如 192.168.10.x 或 oa.company.local）反而不通了？

说明系统代理的“绕过列表 (Bypass)”里缺少您的公司内部域名或私有 IP 段。进入客户端“设置 → 系统代理 → 代理绕过”，确保包含 `localhost;127.*;10.*;172.16.*;192.168.*;<local>` 以及您的企业内网域后缀（注意不要贴 YAML 格式，Windows 用分号分隔，macOS 用逗号/逐行）。

### Clash Verge Rev 切换使用过程中，开启“系统代理”和“自动设置代理 (PAC)”有什么区别？

默认最稳定推荐的是直接开启“系统代理（HTTP 混合端口 127.0.0.1:7897）”配合内核内部的“规则 (Rule)”分流。PAC 模式依赖额外的本地脚本文件响应规则，在部分新版 Windows 与特定杀毒拦截下容易出现加载缓慢或规则失灵，已逐渐被内核直接分流取代。

### 开了 Clash“系统代理”后，为什么系统里面的命令 git、npm、pip 甚至微信内置小程序偶尔不听使唤走代理？

因为“系统代理”仅仅是在应用层发出建议，绝大多数控制台命令行（Bash/Zsh/PowerShell）以及采用自写底层网络库的软件压根不会去读系统代理配置。要么在当前终端手动导出 HTTPS_PROXY 环境变量，要么开启内核级 Service Mode + TUN 虚拟网卡。

### 每次电脑正常关机重启前，需要专门右键点“退出”代理软件吗？

强烈建议关机或卸载前养成先在软件界面手动点一次“关闭系统代理”或右键系统托盘“退出 (Quit)”的好习惯！当软件以标准信号优雅退出时会自动还原系统代理开关；只有直接断电、蓝屏重启或任务管理器强杀进程才会遗留端口残留。

### 为什么检查 Windows 系统设置代理明明已经是关的，但还是提示代理连接拒绝？

请顺手再排查两个容易被忽视的角落：①环境变量（输入 set | findstr /I proxy 看是否曾永久在系统环境变量写死了 HTTP_PROXY）；② netsh winhttp show proxy 查看 Windows 底层 WinHTTP 是否残留了某历史软件写进去的无效配置。
