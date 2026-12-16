---
title: "订阅与配置格式百科：Clash YAML、sing-box JSON、Base64 URI 与 Conf"
seoTitle: "订阅格式详解｜Clash YAML、sing-box JSON、Base64 URI与Surge Conf结构解析"
description: "深度拆解四大代理配置格式（Clash YAML、sing-box JSON、Base64 URI、Surge/QX Conf）的语法树差异、HTTP User-Agent自适应机制、Rule-Set演化及本地无泄露格式转化边界。"
categoryLabel: "网络技术百科 · 订阅格式"
schemaType: "TechArticle"
answerFirst: "订阅格式决定了“节点参数与分流规则用什么文件语言包装下发”。哪怕两个机场使用的都是完全相同的 VLESS 协议，如果一个下发 Base64 纯节点链接、另一个下发 Clash YAML 完整策略配置，它们对应匹配的客户端就可能截然不同。识别格式不仅要看文件语法（YAML 缩进 vs JSON 花括号 vs URI 前缀），还要理解服务商后台通过 HTTP User-Agent 头部动态吐出对应格式的工作机制。"
datePublished: "2026-12-16"
dateModified: "2026-12-16"
faq:
  - question: 为什么同一条订阅网址复制进浏览器下载是一长串英文字母乱码，放进 Clash Verge Rev 却变成节点和规则？
    answer: 因为绝大多数机场后台面板的订阅接口会根据客户端发起请求时自带的 HTTP User-Agent 头决定返回什么格式。当浏览器请求时，许多后端返回基础的 Base64 编码节点文本；当携带 clash-verge 或 mihomo 请求头访问时，后端才渲染吐出完整的 Clash YAML 配置。
  - question: Base64 URI 节点列表和 Clash YAML 最关键的实用体验差异是什么？
    answer: Base64 解码后只是一行行 vless://、ss:// 等“裸节点连接坐标”，里面没有任何分流规则、DNS 防泄漏策略或测速分组，必须靠软件自己额外补全分流模板；而 Clash YAML 则一次性打包了节点列表、地区策略组、AI 分流、Domestic 直连以及 DNS 策略，导入即可完整运行。
  - question: sing-box JSON 能不能直接改个后缀名叫 .yaml 扔进 Clash Verge Rev 导入？
    answer: 绝对不行。虽然合法的 JSON 在语法上可视为 YAML 子集，但两者的字段命名规则、配置树结构与键值标准完全不通用（例如 Clash 写 proxies + rules，sing-box 写 outbounds + route）。改扩展名没有任何实际意义，只会立刻报错解析失败。
  - question: 在国内用手机端 Surge 5、Quantumult X 或 Stash 时，各自吃哪种配置格式？
    answer: Stash 原生面向 Clash YAML 语法，和电脑端 Clash Verge Rev 无缝对接；Shadowrocket 通吃 Base64 URI、多协议分享链接及部分基础 Clash 配置；而 Surge 5 与 Quantumult X 分别拥有各自独立体系的 .conf 分段配置文件，通常需要机场面板专门生成对应格式订阅入口。
  - question: 为什么从第三方“在线免费订阅转换站点”转化格式有严重隐私安全隐患？
    answer: 因为您输入的完整订阅 URL 中直接包含账户认证 Token；第三方网页后台必须替您向机场接口请求并明文解开全部服务器地址、UUID 与密码才能替您生成目标配置文件。任何不怀好意的转换网站后端日志均可截留您的密钥并偷跑流量。
  - question: 如果手头确实有一个只下发 Base64 / Clash 的订阅想导入原生 sing-box (SFI/HomeProxy) 怎么办？
    answer: 优先检查服务商官网个人中心是否本就带有“复制 sing-box 订阅”或参数后缀（如 ?flag=singbox）；其次推荐选用原生能兼容 Clash 规则与多格式的 Karing 或 Clash Mi 等现成客户端；确需手工格式转换时仅限在自己电脑 127.0.0.1 本地离线容器里运行开源转换后端。
  - question: Clash YAML 里的 rule-providers（规则集）现在推荐使用 yaml 格式还是 mrs 格式？
    answer: 只要使用的是现代 Mihomo 内核客户端（Clash Verge Rev、FlClash、OpenClash 新版、Nikki），强烈优先选用 .mrs（Mihomo Rule Set）二进制格式而非老式 .yaml/.text 规则集，加载速度提升显著且可大幅度降低手机及软路由的内存占用。
  - question: 为什么有的配置文件在导入后会突然出现“剩余流量：XX GB”“官网最新地址”这种无法测速的假节点？
    answer: 这是部分机场后端为了在老旧或不支持读取 Subscription-Userinfo HTTP 响应头的客户端中提醒用户余额，特意在 proxies 列表头部插入的 127.0.0.1 无效公告条目。切忌手工选中它们当作代理出口，可在 Clash Verge Rev 的 JS 脚本里一句正则自动过滤剔除。
---

# 订阅与配置格式百科：Clash YAML、sing-box JSON、Base64 URI 与 Conf

> **核心界定：** 订阅格式是“配置语言标准”，而不是代理加密协议本身。选错配置格式即使节点在线也无法导入；同时须严格保护订阅链接中的认证密钥，不在不受信任的公网第三方转换器中暴露真实 URL。

## 一、四大主流配置生态格式全景拆解

| 配置格式标准 | 语法外观特征 | 携带的信息结构粒度 | 原生支持该格式的代表客户端 |
|---|---|---|---|
| **Clash / Mihomo YAML** | `2 空格` 严格层级缩进，包含 `proxies`、`proxy-groups`、`rules`、`dns`、`sniffer` | **全功能集成**（节点 + 分组策略 + 分流逻辑 + 防泄漏 DNS + 二进制 MRS 引索） | [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Stash](/clients/stash/)、[Clash Mi](/clients/clash-mi/)、[CMFA](/clients/clash-meta-for-android/)、[OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) |
| **sing-box JSON** | `{ ... }` 严格树状 JSON 对象，核心块为 `dns`、`inbounds`、`outbounds`、`route` | **全栈现代化工程结构**（内置 `.srs` 二进制规则、Action DNS/Sniff 分流动作、兼容统一引擎） | [sing-box (SFI/SFA/SFM/Desktop)](/clients/sing-box-ios/)、[Hiddify](/clients/hiddify/)、[HomeProxy](/clients/homeproxy/)、[Karing](/clients/karing/) |
| **Base64 节点列表 (URI)** | 经 Base64 编码的多行文本，解码后为 `vless://`、`ss://`、`trojan://`、`hy2://` | **极简裸节点集合**（只包含服务器 IP/域名与密码密钥，**完全不含分流规则或测速分组**） | [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[Shadowrocket](/clients/shadowrocket/)、[v2rayA](/clients/v2raya/)、[PassWall2](/clients/passwall2/) |
| **Surge / Quantumult X `.conf`** | `[General]` / `[Proxy]` / `[Rule]` 或 `[server_local]` / `[filter_local]` 分段 INI | **Apple 生态专有深度规则**（偏重请求改写 Rewrite、脚本 Script 与独立网络模块体系） | [Surge 5 / Surge Mac](/clients/surge-ios/)、[Quantumult X](/clients/quantumult-x/) |

## 二、协议与格式的“同一实体多语言表达”实证对照

以同一台支持 VLESS + WebSocket + TLS 的新加坡示例服务器为例，直观展示四种包装写法在结构上的巨大差异：

### 2.1 Base64 解码前的标准 URI 分享行（v2rayNG / 小火箭直接扫码读取）
```text
vless://00000000-0000-0000-0000-000000000000@sg.example.com:443?encryption=none&security=tls&sni=sg.example.com&type=ws&host=sg.example.com&path=%2Fvless#示例-新加坡WS
```

### 2.2 Clash / Mihomo YAML 节点结构（Clash Verge Rev / Stash 原生识别）
```yaml
proxies:
  - name: "示例-新加坡WS"
    type: vless
    server: sg.example.com
    port: 443
    uuid: 00000000-0000-0000-0000-000000000000
    network: ws
    tls: true
    servername: sg.example.com
    ws-opts:
      path: /vless
      headers:
        Host: sg.example.com
```

### 2.3 `sing-box` JSON Outbound 结构（SFI / SFA / HomeProxy 原生识别）
```json
{
  "type": "vless",
  "tag": "示例-新加坡WS",
  "server": "sg.example.com",
  "server_port": 443,
  "uuid": "00000000-0000-0000-0000-000000000000",
  "tls": { "enabled": true, "server_name": "sg.example.com" },
  "transport": { "type": "ws", "path": "/vless", "headers": { "Host": "sg.example.com" } }
}
```

## 三、HTTP `User-Agent` 自适应分发与本地无泄露验证技巧

同一条标准机场链接（如 `https://sub.example.com/api/v1/client/subscribe?token=...` 链接地址）放进不同软件竟然能拉回对应格式，完全归功于 HTTP 请求头里的 `User-Agent` 路由：
- 当您在 **Clash Verge Rev** 或 **FlClash** 导入却意外弹出格式错误（常见于拉回了纯 Base64 节点文字）时，打开订阅卡片属性编辑窗，将自定义 `User-Agent` 明确锁定为 `clash-verge/v2.0.0` 或 `mihomo` 后再次刷新即可正确切回 YAML；
- **终端快速解码调试一个只含 URI 的匿名 Base64 文本文件**（在纯本地执行，不经任何公网在线 Base64 解码站！）：
  ```bash
  # macOS / Linux 本地安全解码查看下载到的文本究竟是 URI 节点还是错误 HTML 页面
  head -c 300 ~/Downloads/downloaded_sub.txt | base64 -d 2>/dev/null || head -n 10 ~/Downloads/downloaded_sub.txt
  ```

## 四、二进制规则集 (`.mrs` / `.srs`)、Sub-Store 与安全转换防失真指南

面对成千上万条国内外分流域名，格式规范不仅决定了软件能不能读懂配置文件，更直接决定了**路由器小内存设备是否会瞬间溢出死机**。

### 4.1 `.yaml` / `.list` 文本规则 vs `.mrs` / `.srs` 编译二进制规则性能对比

| 维度 | 传统 `.yaml` / `.list` 文本规则 | Mihomo `.mrs` 二进制规则集 | sing-box `.srs` 二进制规则集 |
|---|---|---|---|
| **文件体积（以 Geosite 2 万域名为例）** | 约 `800 KB – 2.5 MB` | **压缩后约 `150 KB – 400 KB`** | **压缩后约 `120 KB – 350 KB`** |
| **首次加载与正则编译耗时** | `1.5s – 8s`（弱 CPU 软路由显著卡顿） | **毫秒级直接映射到内存前缀树** | **毫秒级直接加载查表** |
| **iOS NetworkExtension (50MB 上限) 安全性** | 极易触碰内存墙触发断流杀后台 | **安全友好，强烈推荐** | **安全友好，强烈推荐** |
| **排查可读性与手工增删便捷度** | 高，任何文本编辑器打开就能加减单条域名 | 二进制不可直接肉眼读改，须通过 `prepend-rules` 局部覆写追加 | 同左，须通过 `route.rules` 前置覆写追加单行 |

### 4.2 安全跨格式转换的 4 条工程师底线

1. **绝不使用不明来历公网“在线订阅转换网页”输入生产 Token**：任何把 `?token=xxx` 贴进他人网页后台表单的操作，本质上等同于将账号全量服务器明细与凭证主动托付给第三方日志。确有格式转换需要时，必须在 **自己本机回环地址 `127.0.0.1`**（Docker 容器或本地 Sub-Store / subconverter 实例）运行离线转换。
2. **禁止手动给 `url-test` / `fallback` 混写过期内核字段**：老旧 Clash.Premium 时代的 `experimental`、`interface-name` 硬绑定或者过时的 `fallback-filter` 参数导入新版 Mihomo / sing-box 时极易产生警告或阻断启动，应遵循对应内核当前规范精简字段。
3. **跨格式转 `sing-box` 时务必补全 DNS Hijack 与 Sniffer 嗅探**：纯 URI Base64 清单在转换成 sing-box JSON 时不会自动包含安全的分流策略与 `sniff` 嗅探规则，务必套用完整客户端模板（如 Karing / SFI 官方推荐模板）而非拿裸转换文件直接跑全局。
4. **始终用本地编辑器校验缩进与编码**：YAML 对 Tab 制表符（`\t`）零容忍、且中文节点名必须保存为 **UTF-8（无 BOM）** 编码；遇到整份订阅读取失败时，用 VS Code 或 `python3 -c` 先查文件首部是不是其实返回了一段 Cloudflare 403 拦截 HTML 页面。

## 五、技术实体关系边界

- **软件与服务分离**：配置格式（YAML / JSON / URI）属于标准本地语法规范；某家服务商是否同时维护这几种订阅分发端属于其后台产品策略，买前须在兼容性查询台核验。
- **不作绝对保证**：任何跨格式离线转换工具在复杂策略组（如 `dialer-proxy` 与正则组过滤）上均存在字段损耗边界，优先选用原生输出对应格式的服务或原生解析该格式的客户端。

## 六、关联专题与工具直达

- 查看[28款客户端支持格式总表](/software/)
- 阅读[订阅格式兼容性深度实战](/subscription/format-compatibility/)
- 使用[订阅兼容性查询工作台](/tools/compatibility/)
- 返回[网络百科总览](/knowledge/)

## 七、常见问题解答

### 为什么同一条订阅网址复制进浏览器下载是一长串英文字母乱码，放进 Clash Verge Rev 却变成节点和规则？

因为绝大多数机场后台面板的订阅接口会根据客户端发起请求时自带的 HTTP User-Agent 头决定返回什么格式。当浏览器请求时，许多后端返回基础的 Base64 编码节点文本；当携带 clash-verge 或 mihomo 请求头访问时，后端才渲染吐出完整的 Clash YAML 配置。

### Base64 URI 节点列表和 Clash YAML 最关键的实用体验差异是什么？

Base64 解码后只是一行行 vless://、ss:// 等“裸节点连接坐标”，里面没有任何分流规则、DNS 防泄漏策略或测速分组，必须靠软件自己额外补全分流模板；而 Clash YAML 则一次性打包了节点列表、地区策略组、AI 分流、Domestic 直连以及 DNS 策略，导入即可完整运行。

### sing-box JSON 能不能直接改个后缀名叫 .yaml 扔进 Clash Verge Rev 导入？

绝对不行。虽然合法的 JSON 在语法上可视为 YAML 子集，但两者的字段命名规则、配置树结构与键值标准完全不通用（例如 Clash 写 proxies + rules，sing-box 写 outbounds + route）。改扩展名没有任何实际意义，只会立刻报错解析失败。

### 在国内用手机端 Surge 5、Quantumult X 或 Stash 时，各自吃哪种配置格式？

Stash 原生面向 Clash YAML 语法，和电脑端 Clash Verge Rev 无缝对接；Shadowrocket 通吃 Base64 URI、多协议分享链接及部分基础 Clash 配置；而 Surge 5 与 Quantumult X 分别拥有各自独立体系的 .conf 分段配置文件，通常需要机场面板专门生成对应格式订阅入口。

### 为什么从第三方“在线免费订阅转换站点”转化格式有严重隐私安全隐患？

因为您输入的完整订阅 URL 中直接包含账户认证 Token；第三方网页后台必须替您向机场接口请求并明文解开全部服务器地址、UUID 与密码才能替您生成目标配置文件。任何不怀好意的转换网站后端日志均可截留您的密钥并偷跑流量。

### 如果手头确实有一个只下发 Base64 / Clash 的订阅想导入原生 sing-box (SFI/HomeProxy) 怎么办？

优先检查服务商官网个人中心是否本就带有“复制 sing-box 订阅”或参数后缀（如 ?flag=singbox）；其次推荐选用原生能兼容 Clash 规则与多格式的 Karing 或 Clash Mi 等现成客户端；确需手工格式转换时仅限在自己电脑 127.0.0.1 本地离线容器里运行开源转换后端。

### Clash YAML 里的 rule-providers（规则集）现在推荐使用 yaml 格式还是 mrs 格式？

只要使用的是现代 Mihomo 内核客户端（Clash Verge Rev、FlClash、OpenClash 新版、Nikki），强烈优先选用 .mrs（Mihomo Rule Set）二进制格式而非老式 .yaml/.text 规则集，加载速度提升显著且可大幅度降低手机及软路由的内存占用。

### 为什么有的配置文件在导入后会突然出现“剩余流量：XX GB”“官网最新地址”这种无法测速的假节点？

这是部分机场后端为了在老旧或不支持读取 Subscription-Userinfo HTTP 响应头的客户端中提醒用户余额，特意在 proxies 列表头部插入的 127.0.0.1 无效公告条目。切忌手工选中它们当作代理出口，可在 Clash Verge Rev 的 JS 脚本里一句正则自动过滤剔除。
