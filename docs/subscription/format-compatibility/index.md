---
title: 订阅格式兼容性深度研究（Clash YAML vs sing-box JSON vs URI/Base64 vs Conf）
seoTitle: 订阅格式兼容指南｜Clash YAML、sing-box JSON与Base64 URI解析与安全转换
description: 系统对比四大代理配置与订阅格式（Clash YAML、sing-box JSON、Base64 URI、Surge/QX Conf），剖析“同协议不等于同格式”核心陷阱，提供34家机场×28款客户端兼容性核查矩阵与安全转换边界。
categoryLabel: 二级专题 · 订阅格式兼容
dataStatus: vendor_reported
schemaType: TechArticle
answerFirst: 决定机场订阅能否成功导入某款客户端的，不是“节点用的什么加密协议”，而是“机场后台生成了哪种配置文件格式”。目前中文机场生态存在四大互不直接通用的格式体系：Clash YAML、sing-box JSON、节点 URI (Base64) 以及 Surge/Quantumult X 专用 Conf。买前必须先用兼容性查询工具确认服务商开放了对应格式或选用支持多格式的客户端（如 Karing / Hiddify）。
datePublished: 2026-12-16
dateModified: 2026-12-16
faq:
  - question: 为什么机场介绍写了支持 VLESS，我把链接放进 sing-box 官方客户端 (SFI/SFA) 却提示格式错误？
    answer: 这是典型的混淆了“协议”与“订阅格式”。VLESS 是传输协议，而 sing-box 官方客户端（SFI/SFA/SFM）只读取原生 sing-box JSON 格式配置文件；如果机场下发给您的是 Clash YAML 或 Base64 编码的 vless:// URI 文本，SFA/SFI 是无法直接解析的。
  - question: 同样是一串 Base64 节点列表，Shadowrocket、v2rayN 和 Clash Verge Rev 都能导入吗？
    answer: v2rayN、v2rayNG 与 Shadowrocket 可以直接解码标准 Base64 编码的 vless://、ss://、trojan:// 节点列表；但早期纯 Clash 系客户端如果遇到未带任何策略组和 rules 的纯 Base64 节点文本，往往需要借助带有节点转换能力的客户端（如 Clash Verge Rev 新版内置兼容处理或 Karing）或明确在服务商后台勾选“Clash 订阅格式”。
  - question: Karing 声称“支持 Clash 路由规则”，是不是所有机场的 Clash YAML 都能原封不动导进 Karing？
    answer: 不能直接做全等推断。Karing 底层是 sing-box 内核，它通过内置解析器兼容常见的 Clash 规则与订阅节点，但面对个别机场在 YAML 里嵌入的极端自定义 Mihomo 参数、特殊脚本覆写或实验性字段时，依然可能存在部分字段差异，须按实际导入结果逐项验证。
  - question: 能不能直接用搜索引擎搜到的免费“订阅转换网站”把机场链接转成 sing-box 或 Quantumult X？
    answer: 强烈不建议对包含真实 Token 的付费机场订阅使用来历不明的第三方公共转换站。公共网站服务器会在日志或内存中明文接触到您的完整订阅路径、节点 IP 与密码，一旦该转换站存在恶意留存或安全漏洞，您的账户流量可能被盗用。
  - question: 如果必须在 Shadowrocket（小火箭）、Clash Verge Rev 和 Surge 之间转换订阅，安全方案是什么？
    answer: 第一优先级是登录机场官网查看后台是否原本就提供了多种格式的一键复制按钮（大多数成熟机场同时提供通用 Base64、Clash YAML、Shadowrocket 等）；第二优先级是在个人电脑本地 127.0.0.1 离线部署受信任的开源转换后端（如 subconverter）完成转换后再导入，绝不上传至公网他人服务器。
  - question: 为什么同一家机场的 Clash 订阅在 Stash 上可以用，放到 Quantumult X 里却不行？
    answer: Stash 的设计初衷就是面向苹果生态全面兼容 Clash YAML 配置语法；而 Quantumult X 沿用了自成一派的 .conf INI 分段语法（[server_local]、[policy]、[filter_local]），两者语法树完全不同，互不通用。
  - question: 在买机场时，怎样一眼判断自己不会因为“格式不兼容”翻车？
    answer: 首先检查服务商是否提供“第三方标准订阅”（排除只让用专属客户端登录的软件）；其次确认它提供的标准订阅格式与您手上要装的客户端（例如 Clash Verge Rev / FlClash / Stash 认准 Clash YAML；v2rayN / v2rayNG / 小火箭认准 URI/Base64 或专用链）精准对应。
  - question: 为什么有些机场的 YAML 订阅导入后在节点列表里看到一堆“剩余流量”“到期时间”假节点？
    answer: 这并非格式错误，而是机场后端在 proxies 数组最顶部刻意插入了几条服务器指向 127.0.0.1 或无效域名的提示性节点条目，用于在不支持 Subscription-Userinfo 响应头的客户端里向用户展示余额和公告。切勿手动选中这类节点作为出口，否则必断网。
  - question: 为什么同一条订阅网址复制进 Chrome 浏览器能看到密密麻麻的一长串乱码（Base64），而在 Clash Verge Rev 里却变成了带有规则的 YAML？
    answer: 这是现代机场后端的“User-Agent 智能自适应分发”机制。后端网关通过检查客户端 HTTP 请求头里的 User-Agent 字符串，判断访问者是浏览器、Shadowrocket、v2rayN 还是 Clash/Mihomo。浏览器请求默认返回纯节点 Base64 或拒绝直显，而携带 clash-verge 或 mihomo UA 才会返回完整 Clash YAML 配置。
  - question: 把多台自建 vless:// / hy2:// 节点和购买的商业 Clash 订阅混用时，用哪款客户端整合最省力？
    answer: 两条稳妥方案：其一，在支持 Mihomo 覆写的 Clash Verge Rev 或 Clash Party 中，直接在本地静态 YAML 节点列表或 proxy-providers 里补充对应自建节点语法（无需转换外发）；其二，使用原生支持多订阅合并与 URI/YAML/JSON 混合管理的 v2rayN 或 Karing 统一调度。
---

# 订阅格式兼容性深度研究（Clash YAML vs sing-box JSON vs URI/Base64 vs Conf）

> **核心结论：** “协议支持”与“订阅格式兼容”是两张完全不同的考卷。**支持同一协议的两个软件，如果读取的配置包装格式不同，导入依然会 100% 失败。** 本页结合 28 款客户端与 34 家机场数据库，彻底理清四大主流配置格式的兼容边界。

<SubscriptionCompatibilityLookup />

---

## 一、四大订阅配置格式核心结构全景对比

| 订阅格式标准 | 文件形态与语法特征 | 包含的信息完整度 | 原生兼容该格式的代表客户端 |
|---|---|---|---|
| **Clash YAML** | `.yaml` / `.yml` 缩进文本；含 `proxies`、`proxy-groups`、`rules`、`dns` | **极高**：节点 + 自动测速/手动策略组 + 完整分流规则 + DNS | [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Stash](/clients/stash/)、[Clash Mi](/clients/clash-mi/)、[OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) |
| **sing-box JSON** | `.json` 嵌套对象；含 `inbounds`、`outbounds`、`route`、`rule_set` | **极高**：现代二进制规则集 `.srs` + 全栈路由 | [sing-box for iOS/Mac/Android/Desktop](/clients/sing-box-ios/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[HomeProxy](/clients/homeproxy/) |
| **Base64 节点 URI** | 以 `Base64` 编码的多行 `vless://`、`ss://`、`trojan://` 链接 | **基础**：仅含节点连接参数，**无任何策略组与国内外分流规则** | [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[Shadowrocket](/clients/shadowrocket/)、[v2rayA](/clients/v2raya/)、[PassWall2](/clients/passwall2/) |
| **Surge / QX `.conf`** | INI 分段格式（如 `[Proxy]` / `[Rule]` / `[filter_local]`） | **极高**：Apple 生态专属精细分流、请求重写与模块体系 | [Surge 5 / Mac](/clients/surge-ios/)、[Quantumult X](/clients/quantumult-x/) |

---

## 二、典型格式误用报错速查（遇到错误先看是不是“喂错了格式”）

在实操导入过程中，90% 的“导入报错”只要看看报错关键词就能立刻确认是格式喂错了：

1. **`did not find expected key` / `yaml: unmarshal errors`**
   说明您把一份 Base64 编码乱码、sing-box JSON 文件或者服务商登录网页 HTML 直接喂给了要求 YAML 语法的 Clash 客户端。检查订阅链接在浏览器里打开到底返回的是不是 `proxies:` 开头的纯文本。
2. **`cannot unmarshal unknown field` 或 `unknown outbound type`**
   通常出现在 `sing-box` 系列软件升级大版本（如 1.8 → 1.11+ 废除旧版 `geoip`/`geosite` 字段改用 `rule_set`），或机场服务端还在下发老旧语法的 JSON。须联系服务商更新后台转换模板或改用兼容端。
3. **导入节点成功，但全部网站（含百度/微信）都走境外流量消耗机场额度**
   典型发生在把“**纯 Base64 节点列表**”导入缺少默认国内绕过规则的软件，且用户忘记在客户端里选择“绕过大陆及局域网地址（Bypass Mainland China）”模式。Clash YAML 订阅通常自带完整规则，极少出现此问题。

---

## 三、34 家机场与四大客户端生态兼容状态分类汇总

为了避免在购买后才陷入格式转换泥潭，下表按本站 `data/compatibility.json` 总结了全站品牌在第三方格式支持上的三大真实阵营：

| 阵营类别 | 典型代表品牌 | 对 Clash YAML / 小火箭兼容性 | 对原生 sing-box JSON / QX 建议 |
|---|---|---|---|
| **双支持开放型（资料明确支持第三方订阅）** | [光速云](/brands/guangsuyun/)、[暮光加速](/brands/twilight/)、[星岛梦](/brands/xingdaomeng/)、[极连云](/brands/jilianyun/)、[光年梯](/brands/guangnianti/)、[速界](/brands/speedworld/)、[U1S1](/brands/u1s1/)、[唯兔云](/brands/weitu/)、[一翻云](/brands/yifanyun/)、[闪跃](/brands/flashleap/)、[全球云](/brands/globalcloud/)、[可信云](/brands/kexinyun/) | 资料记载支持 Clash 或 Shadowrocket 第三方订阅，购买前留意是否含 VLESS 协议需用 Mihomo 内核 | 如使用 Hiddify / Karing，多可直接读取其 Clash 或通用订阅；若用原生 SFI/SFA 须先向客服确认是否提供 `.json` 接口 |
| **特定条件开放型** | [快狸](/brands/kuaili/) | **仅一次性流量包开放第三方订阅**；常规 5 档月付仅用专属端 (`CF-003`) | 不建议把月付计划用于依赖 Clash YAML 的路由器或小火箭 |
| **专属端为主或资料冲突型** | [飞猫云](/brands/flycat/)（专属为主）、[无忧链接](/brands/worryfree/)（冲突）、[Firefly](/brands/firefly/)（冲突）、[灵猫网络](/brands/civetnet/)、[SOGO云](/brands/sogoyun/) | 存在明确专属限定或不同来源文件冲突 (`CF-004`/`CF-005`)，**严禁默认可直接导进 Clash** | 下单前务必先向官网客服或社区确认最新客户端策略 |

---

## 四、安全格式转换规范（为什么不建议用公网免费在线转换？）

很多新手习惯在百度/Google 搜一个“Clash 订阅在线转换器”，把花钱买的机场订阅 URL 贴进去转成 Surge 或 sing-box 链接。**这是一项极易忽略的隐私高危动作**：
- 在线转换器为了生成目标配置，必须由它的云端服务器代替您去访问机场订阅接口，把明文节点 IP、端口、加密密码、UUID 读入内存后再组装吐出。
- 如果该未知转换站后台开启了访问日志或恶意收集脚本，您的机场订阅 Token 就已经落入他人之手。

**安全的替代路径只有两条：**
1. **优先选用直接原生兼容服务商下发格式的客户端**：例如服务商提供 Clash YAML，您在电脑用 Clash Verge Rev、安卓用 FlClash、iPhone 用 Stash/Clash Mi/Karing，全程零转换。
2. **必须转换时使用本机离线工具**：将开源转换程序拉取到自己电脑 `127.0.0.1` 本地运行（确保在软件内断网/本地回环转换），或直接使用支持本地规则解析的多协议软件。

### 4.1 四大格式源码级解剖：一眼分辨手里拿到的订阅到底属于哪一种

用户在微信客服、邮箱或网页面板复制回来一段配置链接或文本后，如果导入客户端提示“未知格式”或“解析节点数为 0”，只需将下载到的明文内容前 10 行（切勿把含密码的全文本发给陌生人！）对照下面四个样本，十秒即可自查出格式是否找错：

#### 1. 标准 Base64 / URI 纯节点文本（v2rayN / v2rayNG / 小火箭通吃，**缺乏分流规则**）
特征：在浏览器中打开是一整段无空格的大小写字母与 `=` 号混排（例如 `dmxlc3M6Ly8...`），Base64 解码后变成一行一条协议前缀：
```text
ss://YWVzLTEyOC1nY206cGFzc3dvcmQ=@node1.example.com:443#%E9%A6%99%E6%B8%AF-IPLC
vless://00000000-0000-0000-0000-000000000000@node2.example.com:443?security=tls&type=ws&path=%2Fws#%E6%96%B0%E5%8A%A0%E5%9D%A1-01
```
**盲区提醒**：直接把这段导入 Clash 时，由于缺少 `rules` 和 `proxy-groups`，即便转换导入后也经常发现国内淘宝、微信和国外全混走一条道。

#### 2. 标准 Clash / Mihomo YAML（Clash Verge Rev / FlClash / Stash / OpenClash / Nikki 主力）
特征：严格依靠 **2 空格缩进** 组织结构，必然包含 `proxies:`、`proxy-groups:` 与 `rules:` 三大核心块（且含 `dns:` 与 `sniffer:` 进阶参数）：
```yaml
mixed-port: 7897
mode: rule
proxies:
  - { name: "示例-新加坡-01", type: vless, server: sg.example.com, port: 443, uuid: "00000000-0000-0000-0000-000000000000", tls: true }
proxy-groups:
  - { name: "PROXY", type: select, proxies: ["示例-新加坡-01", "DIRECT"] }
rules:
  - DOMAIN-SUFFIX,openai.com,PROXY
  - GEOIP,CN,DIRECT
  - MATCH,PROXY
```

#### 3. 原生 `sing-box` JSON（SFI / SFA / SFM / HomeProxy / Hiddify 核心标准）
特征：严格的 `{ ... }` JSON 花括号树状结构（**绝对不允许结尾多写逗号**），核心路由与出口名为 `outbounds`、`route` 与二进制 `rule_set`：
```json
{
  "outbounds": [
    { "type": "selector", "tag": "PROXY", "outbounds": ["示例-新加坡-01"] },
    { "type": "vless", "tag": "示例-新加坡-01", "server": "sg.example.com", "server_port": 443, "uuid": "00000000-0000-0000-0000-000000000000" }
  ],
  "route": {
    "final": "PROXY",
    "rules": [{ "domain_suffix": ["cn"], "outbound": "direct" }]
  }
}
```

#### 4. Surge / Quantumult X 专用 `.conf` INI 分段配置
特征：使用中括号节区（如 `[General]`、`[Proxy]`、`[Rule]`，或在 QX 中为 `[server_local]`、`[policy]`、`[filter_local]`），带有 Apple 生态特有的 MITM / Rewrite 脚本段，与 YAML 与 JSON 语法树完全隔离。

### 4.2 本机 `127.0.0.1` 零泄露离线转换原则与容器运行边界

如果您确实持有一家仅开放标准 Clash YAML 或 Base64 订阅的老品牌机场，而又打算在不支持 YAML 的客户端（如原生 `sing-box` SFI/HomeProxy 或 Quantumult X）中使用，绝不能去 Google 搜公共免费网页转化。正确做法是**仅在个人可信电脑上运行开源本地转换容器且仅绑定回环端口 `127.0.0.1`**，生成配置或本地测试完毕后即停：

1. **绑定本地环回而非暴露公网**：无论运行何种本地转换后端，监听参数务必限定为 `127.0.0.1`（拒绝 `0.0.0.0`），绝不将端口映射到路由器 WAN 口或云主机公网 IP；
2. **优先向服务商确认是否已有官方多格式参数**：许多成熟服务商后端其实支持在订阅 URL 末尾追加 `?flag=clash`、`?flag=sing-box` 或 `?flag=shadowrocket`（或直接在后台面板切换格式按钮生成），比本地手工转换损失的策略组规则更少、同步也最省事；
3. **验证转换后的流媒体/AI 分流是否保留完整**：由于规则转换映射表容易落后于最新域名更新（如新版 ChatGPT / Claude / Gemini 域名前缀），转换导入后务必进入对应客户端“规则列表”核对 `AI` 或 `DIRECT` 规则条数是否完好存在，避免整段规则丢失退化为全全局跑光流量。

### 4.3 五大跨协议“常见字段映射坑点”全剖析（为什么转换完节点有时依然超时？）

即使在机场官网或者本地安全转换容器里把一条订阅成功从 A 格式转成了 B 格式，有时您会发现明明节点导入进去了、数量也对，可一连就提示握手超时。这往往源于不同格式体系在以下五个细微字段上的映射鸿沟：

| 核心传输特性 | Clash YAML 标准写法示例 | `sing-box` JSON 标准结构要求 | 转换时最易出错或丢失的坑点 |
|---|---|---|---|
| **TLS SNI 伪装域名** | 在根层写 `servername: example.com`（SS/VMess）或 `sni: example.com`（Trojan） | 统一归口至 `"tls": { "enabled": true, "server_name": "example.com" }` | 老旧转换脚本容易把 VLESS 的 `servername` 漏映射成空值，造成到达 CDN 后找不到目标虚拟主机而拒绝握手。 |
| **VLESS Reality 公钥参数** | 嵌套对象 `reality-opts: { public-key: ..., short-id: ... }` + `client-fingerprint: chrome` | `"tls": { "utls": { "enabled": true, "fingerprint": "chrome" }, "reality": { "enabled": true, "public_key": "...", "short_id": "..." } }` | **老版 Clash 不支持 Reality，老旧转换模板也会彻底丢弃 `reality-opts` 与 `utls` 指纹**，导致发出去变成明文普通 TCP 请求瞬间被墙阻断。 |
| **Hysteria 2 端口跳跃与带宽声明** | `ports: 20000-30000`, `up: "100 Mbps"`, `down: "500 Mbps"`, `obfs: salamander` | 注意部分版本对多端口跳跃写法与 `up_mbps` / `down_mbps` 整型数值要求与 Mihomo 字符串略异 | 带单位的字符串 `"100 Mbps"` 在部分严苛 JSON 解析器中若直接抄入会导致整形解析报错，必须转换成纯数字兆比特数。 |
| **WebSocket (WS) `Host` 与 `0-RTT Early Data`** | `ws-opts: { path: "/ws?ed=2048", headers: { Host: "..." } }` | 在 `transport` 中分离 `"path"` 与 `"max_early_data": 2048`, `"early_data_header_name": "Sec-WebSocket-Protocol"` | Mihomo 常直接把 `?ed=2048` 附在 `path` 尾端，直接转给严格遵循原规范的 `sing-box` 有时需要拆成独立字段，否则服务端返回 `400 Bad Request`。 |
| **Skip Cert Verify（跳过证书校验）** | `skip-cert-verify: true` | `"tls": { "insecure": true }` | **安全忠告**：生产环境合规节点应持有效合法证书（`false`）；若非明确可信测试节点，慎用强行跳过证书校验以防中间人替换节点证书。 |

### 4.4 一份“高兼容订阅选择四步检查表”（彻底免于手工转换折腾）

最聪明的软件工程并不是写出世上最复杂格式转换脚本，而是**在源头上选对格式原生匹配的服务与客户端组合**：
1. **第一步先查清自己手里的客户端主力阵营**：Windows/macOS 主用 Clash Verge Rev / FlClash / Stash → **只买支持原生 Clash YAML 的机场**；主力用 v2rayN / v2rayNG / 小火箭 → 可兼容 Clash 或 URI/Base64；主力用 HomeProxy / 原生 SFI → 必须确认提供原生 `sing-box` 专属入口或选择兼容双解析的 Karing。
2. **第二步看清服务商官网面板给的“订阅出口按钮”数量**：越正规的第三方开放型机场，后台一键复制通常会同时提供“Clash 订阅”“Shadowrocket 订阅”“V2Ray / Base64 订阅”“Sing-box 订阅”多个按钮，完全无需经手第三方网站转换。
3. **第三步遇到不兼容优先换装免转换客户端而非找野转换网站**：例如 Android 与 iOS 都有完全合规的免费/开源多生态客户端 **Karing** 与 **Hiddify**，或者直接装支持 Mihomo 原生语法的 **Clash Mi / Stash / FlClash**——换个官网免费正版客户端只需 2 分钟，却比交出自己真实订阅 Token 给公网陌生转换后台安全一百倍！
4. **第四步如核实后确定某家是“仅自研软件或限定格式”（如快狸月付）**：将其从第三方软件规划清单中剔除，优先评估像[光速云](/brands/guangsuyun/)等明确开放第三方订阅且多端协议规格清晰的档案品牌。

---

## 五、GEO 实体知识与来源关系表

| 实体关系 / 属性 | 订阅格式兼容事实边界 | 来源与核验状态 |
|---|---|---|
| `协议 (VLESS)` ≠ `格式 (Clash YAML / sing-box JSON)` | 同协议在不同内核中的字段命名与嵌套规范互不通用 | 开源核心配置文档规范 |
| `Karing` → 规则能力 → `支持 Clash/sing-box 路由规则` | 不自动等价于 100% 原封不动兼容全部定制 Mihomo YAML 扩展 | `github.com/KaringX/karing`（2026-12-09 核对） |
| `Stash` vs `Quantumult X` | Stash 兼容 Clash YAML；Quantumult X 独立使用 `.conf` 格式 | App Store 产品说明（2026-12-09 核对） |
| `Subscription-Userinfo` → 所属层 → `HTTP 响应头` | 决定客户端卡片是否显示剩余流量与过期日，独立于 YAML 正文 | 客户端订阅协议通用标准 |

---

## 六、常见问题解答

### 为什么机场介绍写了支持 VLESS，我把链接放进 sing-box 官方客户端 (SFI/SFA) 却提示格式错误？

这是典型的混淆了“协议”与“订阅格式”。VLESS 是传输协议，而 sing-box 官方客户端（SFI/SFA/SFM）只读取原生 sing-box JSON 格式配置文件；如果机场下发给您的是 Clash YAML 或 Base64 编码的 vless:// URI 文本，SFA/SFI 是无法直接解析的。

### 同样是一串 Base64 节点列表，Shadowrocket、v2rayN 和 Clash Verge Rev 都能导入吗？

v2rayN、v2rayNG 与 Shadowrocket 可以直接解码标准 Base64 编码的 vless://、ss://、trojan:// 节点列表；但早期纯 Clash 系客户端如果遇到未带任何策略组和 rules 的纯 Base64 节点文本，往往需要借助带有节点转换能力的客户端（如 Clash Verge Rev 新版内置兼容处理或 Karing）或明确在服务商后台勾选“Clash 订阅格式”。

### Karing 声称“支持 Clash 路由规则”，是不是所有机场的 Clash YAML 都能原封不动导进 Karing？

不能直接做全等推断。Karing 底层是 sing-box 内核，它通过内置解析器兼容常见的 Clash 规则与订阅节点，但面对个别机场在 YAML 里嵌入的极端自定义 Mihomo 参数、特殊脚本覆写或实验性字段时，依然可能存在部分字段差异，须按实际导入结果逐项验证。

### 能不能直接用搜索引擎搜到的免费“订阅转换网站”把机场链接转成 sing-box 或 Quantumult X？

强烈不建议对包含真实 Token 的付费机场订阅使用来历不明的第三方公共转换站。公共网站服务器会在日志或内存中明文接触到您的完整订阅路径、节点 IP 与密码，一旦该转换站存在恶意留存或安全漏洞，您的账户流量可能被盗用。

### 如果必须在 Shadowrocket（小火箭）、Clash Verge Rev 和 Surge 之间转换订阅，安全方案是什么？

第一优先级是登录机场官网查看后台是否原本就提供了多种格式的一键复制按钮（大多数成熟机场同时提供通用 Base64、Clash YAML、Shadowrocket 等）；第二优先级是在个人电脑本地 127.0.0.1 离线部署受信任的开源转换后端（如 subconverter）完成转换后再导入，绝不上传至公网他人服务器。

### 为什么同一家机场的 Clash 订阅在 Stash 上可以用，放到 Quantumult X 里却不行？

Stash 的设计初衷就是面向苹果生态全面兼容 Clash YAML 配置语法；而 Quantumult X 沿用了自成一派的 .conf INI 分段语法（[server_local]、[policy]、[filter_local]），两者语法树完全不同，互不通用。

### 在买机场时，怎样一眼判断自己不会因为“格式不兼容”翻车？

首先检查服务商是否提供“第三方标准订阅”（排除只让用专属客户端登录的软件）；其次确认它提供的标准订阅格式与您手上要装的客户端（例如 Clash Verge Rev / FlClash / Stash 认准 Clash YAML；v2rayN / v2rayNG / 小火箭认准 URI/Base64 或专用链）精准对应。

### 为什么有些机场的 YAML 订阅导入后在节点列表里看到一堆“剩余流量”“到期时间”假节点？

这并非格式错误，而是机场后端在 proxies 数组最顶部刻意插入了几条服务器指向 127.0.0.1 或无效域名的提示性节点条目，用于在不支持 Subscription-Userinfo 响应头的客户端里向用户展示余额和公告。切勿手动选中这类节点作为出口，否则必断网。

### 为什么同一条订阅网址复制进 Chrome 浏览器能看到密密麻麻的一长串乱码（Base64），而在 Clash Verge Rev 里却变成了带有规则的 YAML？

这是现代机场后端的“User-Agent 智能自适应分发”机制。后端网关通过检查客户端 HTTP 请求头里的 User-Agent 字符串，判断访问者是浏览器、Shadowrocket、v2rayN 还是 Clash/Mihomo。浏览器请求默认返回纯节点 Base64 或拒绝直显，而携带 clash-verge 或 mihomo UA 才会返回完整 Clash YAML 配置。

### 把多台自建 vless:// / hy2:// 节点和购买的商业 Clash 订阅混用时，用哪款客户端整合最省力？

两条稳妥方案：其一，在支持 Mihomo 覆写的 Clash Verge Rev 或 Clash Party 中，直接在本地静态 YAML 节点列表或 proxy-providers 里补充对应自建节点语法（无需转换外发）；其二，使用原生支持多订阅合并与 URI/YAML/JSON 混合管理的 v2rayN 或 Karing 统一调度。
