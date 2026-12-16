---
title: Clash订阅完全指南：订阅格式、Mihomo内核、配置覆写与隐私保护
seoTitle: Clash订阅指南｜Clash Verge Rev导入、Mihomo内核与YAML分流配置教程
description: 全面拆解Clash订阅的工作机制：区分Clash YAML、sing-box JSON与Base64 URI，提供可直接落地的Mihomo DNS与fake-ip-filter覆写模板、订阅拉取失败排查流程、隐私脱敏规范以及光速云等兼容品牌查询入口。
categoryLabel: 一级支柱 · Clash订阅
dataStatus: vendor_reported
schemaType: TechArticle
answerFirst: Clash 订阅本质上是机场服务商通过受限 HTTPS 接口下发的 YAML 配置文件，内含节点参数（proxies）、选路策略组（proxy-groups）与分流规则（rules）。用好 Clash 订阅的关键有三点：使用支持 Mihomo（原 Clash.Meta）内核的现代客户端以确保支持 VLESS 与 Hysteria 2；善用客户端内置“覆写（Merge/Script）”功能而非手动修改易被刷新覆盖的订阅原文件；把含 Token 的订阅链接视同账号密码严格保密。
datePublished: 2026-12-16
dateModified: 2026-12-16
faq:
  - question: Clash 订阅链接和单个节点链接（vless:// / ss://）有什么区别？
    answer: 节点链接（URI）或 Base64 订阅只包含单台服务器的加密连接参数，不包含分流规则与策略组；而 Clash 订阅下发的是完整 YAML 文件，不仅有节点列表，还带有国内直连、AI 工具定向分组、自动测速组和 DNS 分流配置，导入即具备完整分流体验。
  - question: 为什么把机场提供的订阅地址导入 Clash Verge Rev 时提示解析失败或节点为 0？
    answer: 最常见的原因有三类：一是服务商下发的是 Base64 节点列表或 sing-box JSON 而非 Clash YAML 格式；二是订阅地址实为网页登录地址或包含多余空格；三是旧版核心不识别 VLESS/Hysteria 2 等新字段。可先使用订阅兼容性查询核对格式条件。
  - question: 修改 Clash 订阅里的规则后，下次点击更新订阅会不会被全部覆盖？
    answer: 如果直接修改下载后的配置文件正文，下次更新订阅会被服务端下发的新文件彻底覆盖。正确做法是使用 Clash Verge Rev 或 Stash 提供的“全局/局部覆写（Merge YAML 或 JavaScript 扩展脚本）”，每次拉取新订阅后自动注入自定义分流与 DNS 规则。
  - question: 订阅链接可以直接粘贴到网上的“免费在线订阅转换”网站里吗？
    answer: 强烈不建议将包含个人真实 Token 的订阅链接直接提交给来历不明的公共在线转换后端。公共转换服务器在内存中必然读取您的原始订阅地址与节点密码，存在凭据泄露与流量被盗刷风险。如确需转换，应在本地离线运行受控转换工具或优先选用原生兼容的客户端。
  - question: Clash 订阅更新频率应该设为多久一次？
    answer: 日常使用建议设置 24 小时（1440 分钟）至 72 小时自动更新一次即可。过于频繁的自动更新（如每 10 分钟一次）不仅容易触发部分机场后端防火墙的频率限制（HTTP 429/403），还会频繁重建策略组选择缓存导致正在进行的网络请求瞬断。
  - question: 为什么开启订阅里的“自动选择（Auto / url-test）”后，使用 Gemini 或 ChatGPT 反而报错？
    answer: 自动测速组默认按最低延迟选路，极易选中物理距离最近的香港节点。结合本站归档的实测截图可见，香港节点在部分时段可能存在 OpenAI 仅限 App 端或 Gemini 地区失败的情况；建议在规则中将 AI 域名单独指向新加坡或美国策略组。
  - question: 怎样安全地在社区或向客服截图求助而又不泄露自己的 Clash 订阅？
    answer: 截图中务必遮盖完整的订阅 URL（特别是 ?token=、/api/v1/client/subscribe?token=... 等参数）、节点真实服务器域名/IP、端口与 UUID/密码，以及个人注册邮箱。仅保留客户端内核版本、核心报错日志片段和策略组名称即可定位绝大多数问题。
  - question: 哪些机场品牌在资料中明确标注支持 Clash 第三方订阅？
    answer: 根据本站统一品牌数据库，光速云（支持自研与 Clash/Shadowrocket 第三方订阅）、暮光加速、微风网络（部分/按文档）、大佬云、星岛梦、极连云、速界、隐形人、U1S1、唯兔云、光年梯、二猫云等均在资料中有第三方订阅记载；而快狸仅限一次性套餐支持、飞猫云与无忧链接存在专属客户端约束或资料冲突，购前须先核查。
  - question: 为什么 Clash Verge Rev 里可以看到订阅剩余流量与到期时间，部分软件却不显示？
    answer: 剩余流量和到期时间戳并非 YAML 正文内容，而是服务端在响应订阅 HTTP 请求时通过 Subscription-Userinfo 响应头（upload、download、total、expire 字段）传递的。客户端是否解析并渲染该响应头取决于具体软件设计，以及是否启用了对应 User-Agent 请求头。
  - question: 开启订阅后系统内网域名（如公司 GitLab、NAS .local 域名）打不开怎么办？
    answer: 这是典型的 Fake-IP DNS 劫持或内网网段未走直连导致的冲突。应在 Clash 覆写配置中添加 skip-auth-prefixes 或 fake-ip-filter 白名单（放入 *.local、*.lan 及公司内网域名），并添加私有 IP 段（10.0.0.0/8、172.16.0.0/12、192.168.0.0/16）的 DIRECT 规则。
---

# Clash 订阅完全指南：格式标准、Mihomo 内核与安全管理

> **核心结论：** 订阅链接是连接服务商与客户端之间的“配置桥梁”。理解 Clash YAML 的结构、善用本地覆写脚本而非修改源文件、以及保护订阅 Token 隐私，是从入门走向稳定高效使用的分水岭。

## 一、Clash 订阅的底层工作机制与三层结构

很多用户把“订阅”误解成一个软件或一个账号，实际上，**Clash 订阅是一个遵循 YAML 语法的文本配置标准**。当您在 Clash Verge Rev、FlClash 或 Stash 中点击“导入”并填入订阅 URL 时，客户端会向服务商下发接口发起一次 HTTPS `GET` 请求（通常带有识别客户端的 `User-Agent` 如 `clash-verge/v2.x` 或 `mihomo`）：

1. **HTTP 响应头（传递流量配额与到期时间）**：合规机场服务端通常返回 `Subscription-Userinfo: upload=...; download=...; total=...; expire=...`，客户端据此在卡片上渲染“已用流量 / 剩余天数”。
2. **核心节点区块 (`proxies`)**：包含所有可用服务器的类型（`ss`、`vmess`、`vless`、`trojan`、`hysteria2`）、服务器地址、端口、加密方式与传输参数。
3. **策略组与分流规则 (`proxy-groups` & `rules`)**：定义如何将不同应用流量分配给节点（例如 `PROXY`、`Auto`、`AI_Group`、`Streaming`、`DIRECT`、`REJECT`）。这也是 Clash 订阅相比纯节点 Base64 链接最大的体验优势。

---

## 二、可直接落地的 Mihomo / Clash Verge Rev 实用配置模板

直接编辑服务商下发的订阅 YAML 会在下次自动更新时被全部覆盖。**正确工程实践是保持原始订阅只读，通过客户端“全局覆写（Merge）”或“扩展脚本（JavaScript）”按需注入配置。** 以下两套模板均经过规范 YAML 语法校验，可直接用于解决 90% 的 DNS 内网冲突与 AI 地区分流痛点：

### 2.1 防止公司内网与 NAS 失联的 `fake-ip-filter` + `DNS` 覆写模板 (YAML)

```yaml
# 适用于 Clash Verge Rev / Mihomo 内核的全局配置覆写（Merge）
# 用途：保留国内域名直连解析，防止公司内网、NAS .local 与路由器管理页被 Fake-IP 劫持
dns:
  enable: true
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  respect-rules: true
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query
  fake-ip-filter:
    - "*.lan"
    - "*.local"
    - "*.arpa"
    - "localhost.ptlogin2.qq.com"
    - "time.*.com"
    - "ntp.*.com"
    - "+.stun.*.*"
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
    - "router.asus.com"
    - "nas.synology.com"

# 补充基础内网直连兜底规则（优先插入 rules 顶部）
prepend-rules:
  - IP-CIDR,127.0.0.0/8,DIRECT,no-resolve
  - IP-CIDR,10.0.0.0/8,DIRECT,no-resolve
  - IP-CIDR,172.16.0.0/12,DIRECT,no-resolve
  - IP-CIDR,192.168.0.0/16,DIRECT,no-resolve
  - DOMAIN-SUFFIX,local,DIRECT
```

### 2.2 面向开发与 AI 服务的智能分流脚本示例 (JavaScript 扩展脚本)

当机场默认把所有流量交给最低延迟的“自动选择”组时，香港低延迟节点常会触发 Gemini 地区报错或 OpenAI 网页端限制。以下 JavaScript 覆写脚本可自动识别订阅里的**新加坡/美国节点**并单独建立一个 `AI-专用` 策略组（若订阅中无匹配地区节点则安全回退，不会报错崩溃）：

```javascript
// 适用于 Clash Verge Rev "扩展脚本 (Script)"
function main(config) {
  const proxies = config.proxies || [];
  // 筛选新加坡与美国节点用于 AI 业务分流
  const aiNodes = proxies
    .filter((p) => /新加坡|SG|Singapore|美国|US|United States/i.test(p.name))
    .map((p) => p.name);

  if (aiNodes.length > 0) {
    config["proxy-groups"] = config["proxy-groups"] || [];
    config["proxy-groups"].unshift({
      name: "AI-专用节点",
      type: "select",
      proxies: [...aiNodes, "DIRECT"],
    });

    const aiRules = [
      "DOMAIN-SUFFIX,openai.com,AI-专用节点",
      "DOMAIN-SUFFIX,chatgpt.com,AI-专用节点",
      "DOMAIN-SUFFIX,oaistatic.com,AI-专用节点",
      "DOMAIN-SUFFIX,oaiusercontent.com,AI-专用节点",
      "DOMAIN-SUFFIX,anthropic.com,AI-专用节点",
      "DOMAIN-SUFFIX,claude.ai,AI-专用节点",
      "DOMAIN-SUFFIX,gemini.google.com,AI-专用节点",
      "DOMAIN-SUFFIX,aistudio.google.com,AI-专用节点",
      "DOMAIN-SUFFIX,generativelanguage.googleapis.com,AI-专用节点",
    ];
    config.rules = [...aiRules, ...(config.rules || [])];
  }
  return config;
}
```

### 2.3 一份标准 Clash YAML 订阅的核心区块逐行解剖

很多用户打开机场下发的 YAML 文件后感到无从下手。实际上，只需读懂其中五个顶级字段的职责分工，就能独立判断一份订阅是否健康、是否包含低效或异常规则：

1. **`mixed-port` 与 `allow-lan`**：定义本地混合监听端口（HTTP 与 SOCKS5 合用同一端口，例如 `7897` 或 `7890`）。个人电脑单独使用建议保持 `allow-lan: false`；仅当需要让同一局域网下的手机、Switch 或另一台平板通过这台电脑共享代理时才开启 `allow-lan: true`。
2. **`proxies`（节点清单）**：每一行代表一个境外代理节点，必须包含 `name`、`type`、`server`、`port` 及对应协议密钥。若发现机场订阅内出现大量 `127.0.0.1` 或公告提示节点（例如“剩余流量：XX GB”“官网最新域名：...”），属于服务商在订阅开头插入的信息提示条目，测速显示超时属正常现象，切勿误选为实际代理节点。
3. **`proxy-groups`（策略组）**：常见的策略组类型包括：
   - `select`（手动切换组）：由用户手工点选指定地区节点，稳定性与可控性最高，强烈推荐将主出口或 AI 业务设为 `select`。
   - `url-test`（自动测速最低延迟组）：定期向测试 URL（如 `https://www.gstatic.com/generate_204` 探测端点）发包并自动切换延迟最低的节点。缺点是极易受瞬时丢包触发频繁跳变，导致银行、AI 或直播账号被风控。
   - `fallback`（故障转移组）：按列表顺序优先使用第一个可用节点，仅当主节点彻底无响应时才切至备用节点，兼顾 IP 稳定与高可用。
   - `load-balance`（负载均衡）：将不同请求分散至多个节点，**严禁用于登录类网站、AI 平台与流媒体账号**，否则同一账号在几秒钟内切换多个不同出口 IP 极易触发封号风控。
4. **`rule-providers` 与 `rules`（规则集合与匹配顺序）**：Clash 采用“自上而下、首次命中即止”的匹配原则。也就是说，排在第一行的规则优先级最高。如果把 `MATCH,PROXY`（兜底规则）写在了最上面，后面的所有直连规则都会彻底失效。同理，利用 `prepend-rules` 插入规则时，就是在最顶部抢占最高优先级。
5. **`sniffer`（域名嗅探，Mihomo 特性）**：开启嗅探后，即便某些应用（如部分手机 App 或游戏）直接向远程 IP 发起请求而不先发域名 DNS 查询，Mihomo 仍能从 TLS ClientHello SNI 或 HTTP Host 中还原真实域名并匹配域名分流规则，大幅减少“明明配了域名规则却依然直连或走错线路”的问题。

---

## 三、兼容 Clash 订阅的服务品牌与条件核查

选择机场套餐时，**“能连上”与“支持 Clash 第三方订阅”是两件完全不同的事**。下表从本站统一数据库中提取代表性品牌，清晰区分全系支持、条件支持、冲突与专属客户端：

| 品牌名称 | 客户端与订阅政策分类 | 核验要点与使用建议 |
|---|---|---|
| [光速云](/brands/guangsuyun/) | **双支持（自研 + Clash/Shadowrocket 第三方订阅）** | 第一主推品牌。极速版（25元/月 168GB）、轻量版（99元/年 69GB/月）、147元一次性（247GB）及定制版资料均明确支持第三方订阅；需注意 VLESS/AnyTLS 节点要求使用 Mihomo 内核客户端。 |
| [暮光加速](/brands/twilight/) | 资料记载第三方订阅支持 | 9 档产品、BGP 调度与不限时流量包，导入 Clash 前核对对应套餐协议。 |
| [大佬云](/brands/dalaoyun/) / [星岛梦](/brands/xingdaomeng/) | 资料记载第三方订阅支持 | 适合对比低预算年付（60GB）或多设备 1 倍流量方案。 |
| [极连云](/brands/jilianyun/) / [光年梯](/brands/guangnianti/) | 资料记载第三方订阅支持 | 均列有 VLESS 与 18 元月付入门档，须用 Mihomo/sing-box 客户端。 |
| [快狸](/brands/kuaili/) | **特定条件支持（仅限一次性套餐）** | 常规 5 档月付仅限专属客户端登录，只有一次性流量套餐提供第三方订阅链接。 |
| [无忧链接](/brands/worryfree/) / [Firefly](/brands/firefly/) | **资料存在冲突** | 详细正文主打专属客户端登录，旧汇总曾出现第三方订阅描述，购买前必须向官方确认。 |
| [飞猫云](/brands/flycat/) | **主打专属客户端** | 面向新手与学生群体（84元学生版），买前需确认自身是否接受不使用第三方 Clash。 |

<SubscriptionCompatibilityLookup />

> **光速云合规参考入口：** 若您正在寻找同时具备第三方 Clash 订阅、月付/年付/一次性多周期覆盖且留有公开测速截图的服务商，可查阅[光速云万字旗舰评测](/brands/guangsuyun/)，或经由保留的官方推广入口前往核对实时页面：<a href="https://sahude.gsyvipaff.com/#/?code=keqgvT5Y" target="_blank" rel="nofollow sponsored noopener">访问光速云注册页面</a>（含推广链接，通过链接注册可能为本站带来佣金；新人优惠码 `AMM` 不适用于轻量版与 147 元永久套餐）。

---

## 四、订阅拉取异常排查剧本与安全隐私底线

### 4.1 订阅更新失败时的五步标准化排查

1. **检查基础连通性（关闭系统代理直连测试）**：部分机场主域与订阅接口在国内运营商环境直连缓慢或间歇阻断；若当前软件开着系统代理且节点已失效，更新请求会陷入本地死循环超时。可先关闭系统代理与 TUN，在浏览器无痕模式验证订阅 URL 是否能正常返回文本或触发下载。
2. **开启“通过代理更新订阅”**：如果保留有一份仍可连通的旧节点配置，切勿直接删除它！在 Clash Verge Rev 订阅条目设置中勾选 `通过代理更新（Use Proxy）`，即可借由现有通道拉取最新节点清单。
3. **核对 User-Agent 与协议支持**：如果服务商后端依据 `User-Agent` 判断下发 Base64 还是 Clash YAML，在软件里将请求 UA 明确为 `clash-verge` 或 `mihomo`。
4. **排查本地时间偏差**：系统时间与标准北京时间（CST）偏差超过 90 秒会导致 HTTPS TLS 握手失败（报 `x509: certificate has expired or is not yet valid`），立即启用操作系统自动对时。
5. **保护配置回滚**：定期前往客户端配置文件夹备份 `profiles` 目录，避免更新出错后丢失自己积累的本地分流规则。

### 4.2 订阅安全与隐私红线

- **Token 即密码**：任何形如 `https://example.com/sub?token=abc123...` 的链接均直接绑定账户流量计费权限。切勿将截图或原始链接发往公开微信群、QQ 群或不明论坛。
- **拒绝未知在线订阅转换站**：公共在线转换站点在解析时会记录完整订阅与节点凭据。如需在本地转换，可使用开源本地后端工具在 `127.0.0.1` 本机回环运行。
- **警惕免费来历不明订阅**：网络上流传的所谓“免费公共 Clash 订阅池”不仅可用率极低，还存在被中间人劫持 DNS、注入恶意广告或记录未加密 HTTP 明文流量的风险。

### 4.3 多设备协同与订阅流量优化策略

在多终端（电脑 + 手机 + 平板 + 软路由）共享同一份机场订阅时，合理配置订阅参数能显著延长流量使用周期并降低风控风险：

1. **关闭不必要的“定期自动测速”**：部分客户端默认每 5 分钟对全列表 60–100 个节点发起一次 HTTP 并发测速。这不仅在后台白白消耗订阅流量（特别是按小时累积的轻量年付或一次性流量包），还会在移动端导致显著的额外电量损耗。建议将 `url-test` 检测间隔设为 `600` 秒以上，或改用手动 `select` 策略组。
2. **明确分离“直连国内”与“海外下载”规则**：许多开发包管理器（如 `npm`、`pip`、`cargo`、`brew`）与系统更新（Windows Update、macOS Software Update、Steam 游戏下载）动辄消耗数十 GB。若在 Clash 订阅中已配置国内镜像源或确保国内 CDN 域名命中 `DIRECT`，可避免误将本地千兆宽带流量白白计入机场套餐额度。
3. **跨客户端配置同步的安全做法**：不要把包含私人订阅链接的 `profiles.yaml` 上传至公开 GitHub 仓库或未加密的网盘共享目录。如需在更换电脑时转移个人规则，只导出自定义的 `Merge YAML` 或 `Script` 覆写代码片段，订阅 URL 本身应在登录机场官网后通过密码管理器安全粘贴导入。

### 4.4 订阅格式转换的工程化方案与常见字段损失对照

当您手中的机场只下发了一种订阅格式（例如仅提供 Clash YAML），而您希望在 `sing-box` 客户端或 `Quantumult X` 上使用时，必须清楚格式转换并不是“无损翻译”，不同格式在策略组、DNS 与规则集层面存在天然的信息差异：

| 源格式 → 目标格式 | 可完整保留的要素 | 极易丢失或需要人工重写的部分 | 安全实施建议 |
|---|---|---|---|
| **Clash YAML → sing-box JSON** | 基础服务器地址、端口、加密密码、UUID、TLS SNI 与 WebSocket/gRPC 路径 | `url-test` 容错阈值、部分复杂正则 `RULE-SET`、自定义 JS 覆写逻辑与 Mihomo 专属 `dialer-proxy` 链式代理 | 优先查看服务商官网后台是否直接提供 `sing-box` 专属订阅地址；如必须转换，应在本地离线容器运行成熟转换工具，严禁使用陌生公网转换页。 |
| **Base64 URI → Clash YAML** | 单台节点的裸连接参数 | **完全不含任何分流规则、国内直连清单与策略组**，若直接导入需自己补全完整默认规则模板 | 使用 Clash Verge Rev 内置默认合并规则模板，或改选直接下发 Clash 订阅的服务品牌。 |
| **Clash YAML → Shadowrocket** | Shadowsocks / VMess / VLESS / Trojan 节点与基础规则 | 部分高级策略组（如 `fallback` 嵌套 `url-test`）与 Mihomo 特有字段 | 小火箭新版已增强部分 Clash 配置解析，但仍建议直接采用服务商针对 Shadowrocket 优化的独立订阅链接。 |

### 4.5 订阅网络请求头的真实作用：为什么不同软件拉到的节点数量可能不一样？

很多读者好奇：同一个订阅地址，为什么复制进浏览器下载是一串 Base64 乱码，放进 Clash Verge Rev 却变成规范的 YAML 配置文件，放进 v2rayN 又能弹出节点？这背后的关键机制是机场后端面板（如常见开源面板的订阅转换中间件）会根据客户端发起请求时携带的 **HTTP `User-Agent` 请求头** 自动识别软件身份：
- 当请求头包含 `Clash`、`clash-verge` 或 `mihomo` 时，服务端下发完整的 Clash YAML 配置；
- 当请求头包含 `Shadowrocket` 时，服务端可能下发兼容小火箭的 Base64 或专用规则链接；
- 当请求头识别为普通浏览器（`Mozilla/5.0`）时，部分机场为了保护配置不被随意泄露或便于通用读取，要么返回纯节点 Base64 字符串，要么直接提示错误或要求明确携带软件 UA。

因此，当您在 Clash Verge Rev 中发现“明明地址没错，拉取下来却只有 Base64 乱码导致解析失败”时，只需打开该订阅条目的属性编辑窗口，检查并把 `User-Agent` 手动设定为 `clash-verge/v2.0.0` 或 `mihomo` 后再次点击刷新即可解决。

### 4.6 不同网络环境（校园网、企业内网与家宽三网）下的 Clash 订阅精细化调优

即便同一份机场 Clash YAML 订阅文件，在中国电信/中国联通/中国移动家庭宽带、高校校园网（IPv4/IPv6 双栈与计费认证网关）以及企业内网（多级 NAT + 内网域名代理）中表现也会截然不同。与其不断花钱更换机场，不如通过一套**环境感知型本地覆写配置**消除 80% 的本地网络掣肘：

#### 1. 校园网与认证弹窗网络专项适配
校园网（如 Dr.COM、深澜认证等）在接入初期必须先访问明文或本地网关认证页面才能放行外网。一旦客户端开启 TUN 或全局 Fake-IP，未放行的校园网认证网关很容易陷入解析死循环。**解决核心：** 在本地覆写中加入完整的 `fake-ip-filter` 与认证页面 CIDR `DIRECT` 规则，且不要开启强制全局 IPv6 代理（部分高校校园网仅开放免费 IPv6 教育网出站而封锁了 IPv4）。

```yaml
# 校园网与公司内网防失联推荐局部覆写（仅注入不篡改原始节点列表）
dns:
  enable: true
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  respect-rules: true
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query
  fake-ip-filter:
    - "*.lan"
    - "*.local"
    - "*.localdomain"
    - "localhost.ptlogin2.qq.com"
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
    - "time.*.com"
    - "ntp.*.com"
    - "+.stun.*.*"
    - "captive.apple.com"
    - "connectivitycheck.gstatic.com"
    - "*.edu.cn"
    - "*.corp.internal"

prepend-rules:
  - IP-CIDR,10.0.0.0/8,DIRECT,no-resolve
  - IP-CIDR,172.16.0.0/12,DIRECT,no-resolve
  - IP-CIDR,192.168.0.0/16,DIRECT,no-resolve
  - IP-CIDR,100.64.0.0/10,DIRECT,no-resolve
  - DOMAIN-SUFFIX,local,DIRECT
  - DOMAIN-SUFFIX,lan,DIRECT
```

#### 2. 电信、联通与移动宽带的节点地区优选纪律
国内三大运营商出境国际出口链路与省内城域网互联策略长期存在差异：
- **电信宽带**：普通直连境外线路在晚高峰极易出现丢包波动，对支持 **IEPL / IPLC 内网专线** 的服务（如[光速云极速版](/brands/guangsuyun/)等标称采用内网专线转发的服务）与国内高质量 BGP 入口尤为敏感；节点策略组应优先选择同省或华南（广州/深圳）、华东（上海）入口转发至香港、新加坡或日本节点。
- **联通宽带**：北方联通访问日本、韩国、美国西海岸以及高质量香港中转节点往往拥有相对较低的物理延迟与较高单线程带宽；可结合本站归档的[光速云 2026-08-19 珠海联通实测参考截图](/brands/guangsuyun/)观察节点并发表现。
- **移动宽带**：移动夜间常针对部分常规 UDP 与非标准端口实施 QoS 限速，使用支持 **VLESS + TLS**、**Trojan** 或与中转入口深度协同的传输协议（避免对公网直连采用裸非加密或被特征识别的旧传输），并将 `tun` 模式中的 `udp: true` 与 `gso` 参数按实测情况微调，往往比盲目调高 `url-test` 频率更有效。

#### 3. 阻止 HTTP/3 (QUIC UDP 443) 抢占导致的YouTube 卡顿或代理穿透失效
Chrome、Edge 与新版 YouTube App 默认会优先通过 UDP 443 端口发起 QUIC（HTTP/3）请求，以绕过传统 TCP 握手耗时。但在不少网络受限或仅转发 TCP、对高并发 UDP 包敏感的代理通道中，QUIC 并发握手反而会引发“视频 4K 突然卡死转圈”或浏览器后台大量丢包重传。在 Mihomo 订阅覆写头部添加下面这条置顶拦截规则，强制浏览器与主流视频站点回退到稳定的 TLS over TCP 通道，常常立刻让 4K 缓冲恢复顺滑：

```yaml
prepend-rules:
  - AND,((NETWORK,UDP),(DST-PORT,443)),REJECT
```

### 4.7 机场下发配置健康度人工审计 6 大指标

导入任何一家新服务商的 Clash 订阅后，建议在 Clash Verge Rev 中点击该配置文件右侧的“编辑文件（只读浏览模式）”，花 60 秒扫描以下六项结构健康指标：

1. **检查 `rules` 顶部是否存在恶意覆盖 Rule**：正常机场配置的顶部应优先处理局域网私有 IP（`192.168.0.0/16` 等）、广告/追踪拦截规则或用户关注的 AI/流媒体分流，底部才是 `GEOIP,CN,DIRECT` 与 `MATCH,PROXY`。若发现配置开头就把某个不明域名强制映射到可疑未知代理组，须立即停用。
2. **核查节点名称中的真实倍率标注**：留意节点命名尾部是否隐藏着 `x2`、`x3`、`x5` 或 `[高倍率]` 字样。对于需要每月严格控制消耗的套餐，如果自动 `url-test` 组里混入了高倍率 IPLC 极速节点，一次大文件拉取可能按三倍扣除配额。
3. **核对 `external-controller` 安全暴露风险**：第三方机场下发的配置**绝对不应将 `external-controller` 设为 `0.0.0.0:9090` 且不设 `secret`**，否则同一 Wi-Fi（咖啡厅/酒店/校园网）下的任何陌生人都可以接管您的客户端核心、修改您的代理指向甚至窃取配置。安全值应当为 `127.0.0.1:9097`（仅本机回环访问）或交由客户端自动接管生成强随机密钥。
4. **审查 `tun.stack` 与本地平台兼容性**：若机场下发配置强行写入了 `tun: { enable: true, stack: gvisor }` 或固定了错误的网卡名，可能与苹果电脑或 Windows Service Mode 预期冲突。最佳实践是让本地 Clash Verge Rev 的“全局设置”控制开关，而非允许远程订阅随时覆写全局开关。
5. **检查分组结构是否将“香港”和“OpenAI/Gemini”强行绑定**：通过查看 `AI` 或 `ChatGPT` 策略组内包含的节点列表，若默认把香港节点放在首位自动测速，应立刻用上文 2.2 节的 JS 覆写脚本将其过滤为新加坡/日本/美国节点组。
6. **核实 `Subscription-Userinfo` 与官网到期时间是否一致**：初次导入刷新后，对照软件界面显示的剩余 GB 与到期日期是否与官网控制台一致，防止导入过期旧 Token 或被他人误绑账号的测试链接。

---

## 五、Clash 订阅二级专题矩阵导读

- [Clash Verge Rev 订阅配置与调优实战](/subscription/clash-verge-rev/)：系统代理 vs TUN 服务模式、全局覆写与规则测试
- [Mihomo 内核演进与生态关系](/subscription/mihomo/)：为什么原 Clash.Meta 成为主流、与旧版 Clash 的不兼容点解析
- [订阅格式兼容性深度研究](/subscription/format-compatibility/)：Clash YAML vs sing-box JSON vs Base64 URI 字段拆解
- [订阅管理、多机场切换与备份迁移](/subscription/management/)：Profiles 版本管理与跨设备同步安全姿势
- [客户端软件与服务商费用分离边界](/subscription/client-provider-relation/)：拆解软件授权费与流量服务费
- [订阅更新失败全面排查手册](/subscription/update-issues/) · [订阅隐私保护与脱敏指南](/subscription/privacy-protection/)

---

## 六、常见问题解答

### Clash 订阅链接和单个节点链接（vless:// / ss://）有什么区别？

节点链接（URI）或 Base64 订阅只包含单台服务器的加密连接参数，不包含分流规则与策略组；而 Clash 订阅下发的是完整 YAML 文件，不仅有节点列表，还带有国内直连、AI 工具定向分组、自动测速组和 DNS 分流配置，导入即具备完整分流体验。

### 为什么把机场提供的订阅地址导入 Clash Verge Rev 时提示解析失败或节点为 0？

最常见的原因有三类：一是服务商下发的是 Base64 节点列表或 sing-box JSON 而非 Clash YAML 格式；二是订阅地址实为网页登录地址或包含多余空格；三是旧版核心不识别 VLESS/Hysteria 2 等新字段。可先使用订阅兼容性查询核对格式条件。

### 修改 Clash 订阅里的规则后，下次点击更新订阅会不会被全部覆盖？

如果直接修改下载后的配置文件正文，下次更新订阅会被服务端下发的新文件彻底覆盖。正确做法是使用 Clash Verge Rev 或 Stash 提供的“全局/局部覆写（Merge YAML 或 JavaScript 扩展脚本）”，每次拉取新订阅后自动注入自定义分流与 DNS 规则。

### 订阅链接可以直接粘贴到网上的“免费在线订阅转换”网站里吗？

强烈不建议将包含个人真实 Token 的订阅链接直接提交给来历不明的公共在线转换后端。公共转换服务器在内存中必然读取您的原始订阅地址与节点密码，存在凭据泄露与流量被盗刷风险。如确需转换，应在本地离线运行受控转换工具或优先选用原生兼容的客户端。

### Clash 订阅更新频率应该设为多久一次？

日常使用建议设置 24 小时（1440 分钟）至 72 小时自动更新一次即可。过于频繁的自动更新（如每 10 分钟一次）不仅容易触发部分机场后端防火墙的频率限制（HTTP 429/403），还会频繁重建策略组选择缓存导致正在进行的网络请求瞬断。

### 为什么开启订阅里的“自动选择（Auto / url-test）”后，使用 Gemini 或 ChatGPT 反而报错？

自动测速组默认按最低延迟选路，极易选中物理距离最近的香港节点。结合本站归档的实测截图可见，香港节点在部分时段可能存在 OpenAI 仅限 App 端或 Gemini 地区失败的情况；建议在规则中将 AI 域名单独指向新加坡或美国策略组。

### 怎样安全地在社区或向客服截图求助而又不泄露自己的 Clash 订阅？

截图中务必遮盖完整的订阅 URL（特别是 ?token=、/api/v1/client/subscribe?token=... 等参数）、节点真实服务器域名/IP、端口与 UUID/密码，以及个人注册邮箱。仅保留客户端内核版本、核心报错日志片段和策略组名称即可定位绝大多数问题。

### 哪些机场品牌在资料中明确标注支持 Clash 第三方订阅？

根据本站统一品牌数据库，光速云（支持自研与 Clash/Shadowrocket 第三方订阅）、暮光加速、微风网络（部分/按文档）、大佬云、星岛梦、极连云、速界、隐形人、U1S1、唯兔云、光年梯、二猫云等均在资料中有第三方订阅记载；而快狸仅限一次性套餐支持、飞猫云与无忧链接存在专属客户端约束或资料冲突，购前须先核查。

### 为什么 Clash Verge Rev 里可以看到订阅剩余流量与到期时间，部分软件却不显示？

剩余流量和到期时间戳并非 YAML 正文内容，而是服务端在响应订阅 HTTP 请求时通过 Subscription-Userinfo 响应头（upload、download、total、expire 字段）传递的。客户端是否解析并渲染该响应头取决于具体软件设计，以及是否启用了对应 User-Agent 请求头。

### 开启订阅后系统内网域名（如公司 GitLab、NAS .local 域名）打不开怎么办？

这是典型的 Fake-IP DNS 劫持或内网网段未走直连导致的冲突。应在 Clash 覆写配置中添加 skip-auth-prefixes 或 fake-ip-filter 白名单（放入 *.local、*.lan 及公司内网域名），并添加私有 IP 段（10.0.0.0/8、172.16.0.0/12、192.168.0.0/16）的 DIRECT 规则。
