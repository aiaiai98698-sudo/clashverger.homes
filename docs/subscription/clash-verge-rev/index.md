---
title: Clash Verge Rev 订阅导入、规则覆写与 TUN 实战配置完全教程
seoTitle: Clash Verge Rev订阅教程｜导入订阅、Merge覆写、Service Mode TUN与AI分流实战
description: 从零详解Clash Verge Rev订阅导入、Mihomo内核检查、全局Merge与JS扩展脚本覆写、Service Mode TUN虚拟网卡权限配置、AI地区精准分流及常见拉取超时排查。
categoryLabel: 二级专题 · Clash订阅教程
dataStatus: vendor_reported
schemaType: TechArticle
answerFirst: 在 Clash Verge Rev 中顺畅使用机场订阅有四项核心要领：第一，务必确认软件已启用 Mihomo 内核而非过时核心；第二，不要直接修改拉取下来的订阅 YAML 原文件，而是利用软件内置“全局扩展配置 (Merge)”或“全局扩展脚本 (Script)”叠加自定义 DNS 与 AI 分流；第三，普通浏览开“系统代理”，命令行与 WSL2/Docker 才开启 Service Mode + TUN；第四，拉取订阅超时先检查代理自循环，切勿向陌生网页提交订阅 URL。
datePublished: 2026-12-16
dateModified: 2026-12-16
faq:
  - question: 怎么把机场给的订阅链接安全导入 Clash Verge Rev？
    answer: 打开 Clash Verge Rev 左侧“订阅 (Profiles)”菜单，在顶部输入框粘贴服务商提供的 Clash 订阅 URL，点击右侧“导入 (Import)”按钮即可。导入后应在订阅列表中单击选中该配置卡片使其生效，并在“代理 (Proxies)”页确认策略组为“规则 (Rule)”模式，再打开“设置”中的“系统代理”开关。
  - question: 为什么在 Clash Verge Rev 里导入订阅提示“invalid YAML”或节点列表为空？
    answer: 通常是因为机场下发了 Base64 节点列表或 sing-box JSON 而非 Clash YAML 格式，或者是浏览器打开了登录后的网页网址而不是订阅链接。在订阅卡片右键“编辑信息”将 User-Agent 明确设为 clash-verge 后再次更新，若仍失败须核对服务商是否真的支持 Clash 第三方订阅。
  - question: Clash Verge Rev 的“全局扩展配置 (Merge)”和“全局扩展脚本 (Script)”有什么区别？
    answer: Merge 采用静态 YAML 字段合并语法，适合添加固定的 fake-ip-filter 列表或 prepend-rules 兜底直连规则；Script 采用 JavaScript 函数动态重写 config 对象，适合根据节点名称正则自动筛选“新加坡/美国节点”并动态插入全新策略组。两者都能保证订阅刷新后自定义规则不丢失。
  - question: 开启 Clash Verge Rev 的“系统代理”和“TUN 模式”能同时开吗？会冲突吗？
    answer: 技术上可以同时打开（系统代理走 7897 HTTP 端口，TUN 接管三层网卡数据包），但日常建议按需单开其一。若开了 TUN 模式仍遇到部分老旧桌面应用走代理异常，再辅助打开系统代理即可；不需要 TUN 时建议只开系统代理以减少虚拟网卡开销。
  - question: 为什么点击 Clash Verge Rev 的“服务模式 (Service Mode)”图标一直是灰色或安装失败？
    answer: Service Mode 需要操作系统最高权限写入后台服务（Windows 服务或 macOS LaunchDaemon）。如果被系统杀毒软件拦截，或者使用了没有写入权限的绿色便携目录（如直接放在受保护的 Program Files 未提权），会造成服务安装失败。请从官方 GitHub Releases 核验安装包后以管理员提权授权安装一次。
  - question: 如何让 Clash Verge Rev 自动跳过公司内网域名和本地 NAS（如 192.168.x.x）？
    answer: 在“设置 → 系统代理 → 绕过域/IP”里保留内网网段以应付系统代理模式；同时必须在“全局扩展配置 (Merge)”的 dns.fake-ip-filter 与 prepend-rules 中把 *.local、*.lan、公司内网后缀及私有 IP-CIDR 设为 DIRECT，以应对 TUN 与 Fake-IP 接管。
  - question: Clash Verge Rev 里的 UWP 回环豁免工具怎么用？什么时候需要用？
    answer: 仅当 Windows 上未开启 TUN 模式（仅开系统代理），而 Microsoft Store、微软邮件、Xbox 等 UWP 应用无法联网时使用。在软件“设置”中找到“UWP 工具”打开后勾选对应应用并保存即可解除系统回环限制。
  - question: Clash Verge Rev 怎么选订阅服务商才不会因为协议不兼容踩坑？
    answer: 由于 Clash Verge Rev 采用 Mihomo 内核，支持 VLESS、Trojan、Shadowsocks 与 Hysteria 2，适配度极高。选购前仅需确认一点：机场套餐是否允许导出第三方 Clash 订阅链接。例如第一主推光速云即明确开放了 Clash 第三方订阅（含 25元月付、99元年付、147元永久等档位）。
  - question: Clash Verge Rev 的“全局扩展脚本 (Script)”写错语法导致整个订阅无法启用怎么办？
    answer: 当 JavaScript 覆写脚本抛出语法异常或返回值格式破坏时，Clash Verge Rev 会在订阅右侧显示警告或无法重载核心。排错方法是临时取消勾选“启用全局扩展脚本”，右键打开脚本编辑器点击语法校验或逐段注释测试；在确认原始订阅自身可以启动后，再逐行恢复脚本规则。
  - question: Clash Verge Rev 电脑端休眠唤醒或切换公司/家庭 Wi-Fi 后延迟全爆红怎么快速刷新？
    answer: 休眠唤醒瞬间旧节点 TCP 长连接往往已被中间路由器清理。先确认右下角/菜单栏连接已接入互联网，再在 Clash Verge Rev“代理 (Proxies)”页右上角点击小闪电图标重测延迟，或者在“设置 → Clash 内核”右侧点击“重启核心”一键重建连接池即可。
---

# Clash Verge Rev 订阅导入、规则覆写与 TUN 实战配置完全教程

> **软件背景与独立声明：** [Clash Verge Rev](/clients/clash-verge-rev/) 是基于 Tauri 与 Mihomo 内核的主流开源桌面端（仓库：`github.com/clash-verge-rev/clash-verge-rev`）。本教程只讲解标准软件工程配置方法，不提供任何未经核验的第三方修改包或私密订阅节点。

## 一、从安装到联通的标准化六步实操

1. **核对版本与来源**：前往官方 GitHub Releases 下载对应系统架构（Windows `x64`/`arm64`；macOS `aarch64`/`x64`；Linux `.deb`/`.rpm`/`.AppImage`）并校对 SHA-256 哈希值。
2. **确认内核为 Mihomo**：进入软件左侧 `设置 (Settings)` → 查看 `Clash 内核 (Clash Core)`，确认当前选定为 **`Mihomo`**（原 Clash.Meta），切勿切回停止维护的旧版 Clash 内核。
3. **导入服务商 Clash 订阅**：进入 `订阅 (Profiles)`，粘贴机场后台复制的 Clash 订阅链接并点击 `导入`。如果网络环境访问订阅域不稳定，先关闭系统代理尝试直连；若已有备用节点可右键订阅 → `编辑信息` 勾选 `通过代理更新`。
4. **激活配置卡片与分流模式**：单击已导入的订阅卡片使其高亮激活；切入 `代理 (Proxies)` 页面，确认顶部运行模式处于 **`规则 (Rule)`**，展开主代理策略组选择一个低延迟或目标地区节点（避免随意选到开头的流量提示信息行）。
5. **按场景开启接管开关**：普通看网页与使用浏览器 AI 只需打开 `设置 → 系统代理`；开发者运行终端命令行（`git`/`npm`/`docker`）或 WSL2 请安装并启用 `服务模式 (Service Mode)` 后打开 `TUN 模式`。
6. **验证真实连通性**：在 `连接 (Connections)` 面板发起一次网页访问，观察实时连接列表里国内站点是否命中 `DIRECT`、海外站点是否命中目标代理组。

---

## 二、进阶必学：用 Merge 覆写与 Script 扩展脚本实现一劳永逸

直接双击编辑机场下发的 YAML 文件，一旦点下“更新订阅”所有心血立刻清零。**Clash Verge Rev 最强大的设计在于“订阅源文件只读 + 每次更新后自动叠加 Merge/Script 覆写”。**

### 2.1 实用 Merge YAML 覆写模板（解决内网冲突 + 开启 DNS 嗅探）

在左侧 `订阅 (Profiles)` 界面右上角找到 **`全局扩展配置 (Global Merge)`**，右键编辑并粘贴以下经验证的规范 YAML（不会覆盖您的机场节点，仅安全注入规则与 DNS 优化）：

```yaml
# Clash Verge Rev 全局扩展配置 (Merge)
# 1. 开启域名嗅探，修复仅通过 IP 连接的应用无法命中域名分流的问题
sniffer:
  enable: true
  parse-pure-ip: true
  sniff:
    HTTP:
      ports: [80, 8080-8880]
      override-destination: true
    TLS:
      ports: [443, 8443]
    QUIC:
      ports: [443]

# 2. 注入内网与常见开发/对时域名的 Fake-IP 排除名单
dns:
  respect-rules: true
  fake-ip-filter+:
    - "*.lan"
    - "*.local"
    - "*.internal"
    - "+.weixin.qq.com"
    - "+.work.weixin.qq.com"
    - "time.*.com"
    - "ntp.*.com"
    - "+.pool.ntp.org"

# 3. 插入最高优先级直连规则，确保私有内网 IP 段永不走代理
prepend-rules:
  - IP-CIDR,10.0.0.0/8,DIRECT,no-resolve
  - IP-CIDR,172.16.0.0/12,DIRECT,no-resolve
  - IP-CIDR,192.168.0.0/16,DIRECT,no-resolve
  - DOMAIN-SUFFIX,local,DIRECT
```
*(说明：`fake-ip-filter+` 中的 `+` 号是 Clash Verge Rev Merge 语法中的“数组追加前缀”指令，代表把这些域名追加到机场原配置已有列表后面，而不会删掉原列表内容。)*

### 2.2 实用 JavaScript 扩展脚本（自动剔除信息行 + AI 节点智能分组）

结合本站归档的[光速云 2026-08-19 实测截图](/brands/guangsuyun/)规律：香港低延迟节点常仅限 OpenAI App 或对 Gemini 报失败，而新加坡节点表现最全。以下 `全局扩展脚本 (Global Script)` 每次刷新订阅时，会自动提取包含“新加坡 / SG / 美国 / US”的节点组成专用 AI 组，并自动关闭机场默认的“每 5 分钟盲目自动测速”以省电省流量：

```javascript
// Clash Verge Rev 全局扩展脚本 (JavaScript)
function main(config) {
  const proxies = config.proxies || [];
  // 1. 过滤出真实非信息提示节点
  const validProxies = proxies.filter(
    (p) => !/剩余流量|套餐到期|官网|重置|Traffic|Expire/i.test(p.name)
  );

  // 2. 筛选新加坡与美国节点供 ChatGPT / Claude / Gemini 专用
  const aiCandidates = validProxies
    .filter((p) => /新加坡|SG|Singapore|美国|US|United/i.test(p.name))
    .map((p) => p.name);

  if (aiCandidates.length > 0) {
    config["proxy-groups"] = config["proxy-groups"] || [];
    config["proxy-groups"].unshift({
      name: "AI-新加坡与美国专用",
      type: "select",
      proxies: aiCandidates,
    });

    const aiRules = [
      "DOMAIN-SUFFIX,openai.com,AI-新加坡与美国专用",
      "DOMAIN-SUFFIX,chatgpt.com,AI-新加坡与美国专用",
      "DOMAIN-SUFFIX,anthropic.com,AI-新加坡与美国专用",
      "DOMAIN-SUFFIX,claude.ai,AI-新加坡与美国专用",
      "DOMAIN-SUFFIX,gemini.google.com,AI-新加坡与美国专用",
      "DOMAIN-SUFFIX,aistudio.google.com,AI-新加坡与美国专用",
    ];
    config.rules = [...aiRules, ...(config.rules || [])];
  }

  // 3. 将高频 url-test 测速间隔拉长至 600 秒，减少无意义的流量损耗
  if (Array.isArray(config["proxy-groups"])) {
    for (const g of config["proxy-groups"]) {
      if (g.type === "url-test" && (!g.interval || g.interval < 600)) {
        g.interval = 600;
      }
    }
  }
  return config;
}
```

---

## 三、Service Mode 服务模式与 TUN 虚拟网卡避坑实战

| 典型场景与问题 | 原因解析 | 标准操作解法 |
|---|---|---|
| 点击 TUN 模式立刻回弹关闭 | 缺少操作系统级底层网卡创建权限 | 进入 `设置 → Service Mode` 安装并启动系统服务（图标变绿后再开 TUN）。 |
| 安装 Service Mode 提示权限拒绝或报错 | 杀毒软件拦截了服务注册，或使用绿色版存放于受保护系统目录 | 核验安装包 SHA-256 与官方一致，移至常规用户目录后右键以管理员身份安装服务一次。 |
| 开启 TUN 后部分国内会议软件或校园网认证断连 | TUN 接管了三层全流量且 Fake-IP 拦截了认证域名 | 将校园网认证域（如 `auth.*`）和会议工具段写入上文 `fake-ip-filter+` 与 `prepend-rules` 直连。 |
| 电脑重启后 TUN 异常或与企业 VPN 冲突 | 多块虚拟网卡互相改写默认 `0.0.0.0/1` 路由表 | 需连公司 VPN 时先关闭 Clash TUN，改用仅浏览器走“系统代理”并绕过内网段。 |

### 3.1 Clash Verge Rev 局部扩展 vs 全局扩展、桌面硬件资源控制与规则调试技巧

在长期使用 Clash Verge Rev 处理多机场或复杂分流时，掌握下面四项高阶工程细节能直接减少 80% 的配置返工：

1. **正确区分“局部覆写（绑定单一订阅）”与“全局覆写（作用于全部订阅）”**
   - 当您同时拥有主力机场与备用机场两张订阅卡片时，切忌把仅包含某个机场特定节点名字（例如硬编码 `"节点1"`）的规则放进**全局扩展**中——切换至另一家没有该节点名称的备用机场时核心会直接启动失败！
   - **最佳实践分配**：把通用直连安全保护（`fake-ip-filter+`、局域网私有 IP `DIRECT`、屏蔽 QUIC `UDP 443`、国内镜像源直连）放入**全局扩展配置 (Global Merge)**；而基于动态节点正则分组的脚本（例如前文自动提取“新加坡 / 美国节点”组建 `AI-专用` 组）则使用通用正则匹配，或者仅右键绑定为具体订阅的**局部脚本**。
2. **用“连接 (Connections)”实时抓包级观测定位漏分流域名**
   很多新手加一条规则全靠百度盲搜。实际上 Clash Verge Rev 左侧“连接 (Connections)”面板就是一台精准的本地分流调试仪：
   - 打开您想观察的网页或桌面客户端；
   - 在 Connections 顶部搜索栏输入关键词（如 `github`、`cursor`、`openai`、`corp`），即可瞬间看见当前正在流转的连接记录：
     - **Chain 列**：显示实际走过的节点名称或直接命中 `DIRECT`；
     - **Rule 列**：精确展示命中了哪一条 `rules`（例如 `DOMAIN-SUFFIX,openai.com` 还是末尾兜底的 `MATCH`）；
     - **RulePayload / Host 列**：显示被嗅探还原出的真实目标域名和进程名称（如 `Code.exe`、`git-remote-https`）。
   - 如果发现国内软件误走了国外流量，直接记住该行显示出的 **Host 域名** 或 **Process 进程名**，往全局 Merge 的 `prepend-rules` 添加一行 `DOMAIN-SUFFIX,<域名>,DIRECT` 或 `PROCESS-NAME,<进程名>,DIRECT` 即可精准解决。
3. **关闭不必要的高频内核重启与日志膨胀（降低笔记本发热与磁盘写入）**
   - 在 `设置 → Verge 设置` 中，将 `日志等级 (Log Level)` 维持在 `info` 或 `warning`，除非正在排障，**绝对不要长期开着 `debug` 级别日志**（高速下载时单小时日志写入可达数百 MB）；
   - 将订阅列表内不必要的 `定期自动测速` 周期拉长至 `600–1800 秒`，既减少移动热点流量消耗，也让老款笔记本风扇明显安静。
4. **Windows / macOS / Linux 下安全导出与重装前的三件套保留目录**
   Clash Verge Rev 的数据存放目录通常可在客户端 `设置 → 打开配置目录` 直接打开。在重装系统或迁移至另一台电脑前，切勿暴力复制整个文件夹里的 `verge-mihomo` 二进制或 `service` 临时缓存，只需挑出并加密留存以下三项即可：
   - 自定义扩展脚本与 Merge YAML 文件（位于配置目录 `profiles` 子目录内用户创建的合并规则文本）；
   - 纯净脱敏记在密码管理器中的机场订阅 URL（`https://...` 格式）；
   - 若自建了局部静态直连列表，仅备份对应的 `.txt` 或 `.yaml` 片段。

### 3.2 一键安全备份与脱敏检查脚本（适用 Clash Verge Rev 配置目录）

当您遇到软件疑难报错想向技术社区或 Telegram `@XXFF555333` 求助，但又担心贴出的 YAML 配置文件里夹杂了真实机场域名、UUID 或加密密码时，可以在本地终端使用纯文本规则审查自己的导出片段（不依赖任何第三方网络接口）：

```bash
# macOS / Linux 终端：只查看自定义扩展文件中的规则部分，过滤掉任何含 url/password/uuid/server 敏感字段的行
grep -iEv "url:|password:|uuid:|server:|secret:" ~/Library/Application\ Support/io.github.clash-verge-rev.clash-verge-rev/profiles/*.yaml 2>/dev/null | head -n 60
```

```powershell
# Windows PowerShell：只输出自定义规则片段并剔除包含 server/uuid/password/url 的敏感行
Get-Content "$env:APPDATA\io.github.clash-verge-rev.clash-verge-rev\profiles\*.yaml" |
  Where-Object { $_ -notmatch "(?i)(url|password|uuid|server|secret)\s*:" } |
  Select-Object -First 60
```

### 3.3 Clash Verge Rev 生产环境高频工程配方集（直接复制到 Global Merge / Script）

除了前文的 AI 节点脚本与基础内网排除，下面再分享四组最受开发者与跨国远程办公人群欢迎的实用覆写配方，帮助您将 Clash Verge Rev 从“凑合能用”调校为“零感知高精度分流工作台”：

1. **配方一：全局强制固定开发者常用工具与企业软件走高速通道或绝对直连**
   在实际工作中，GitHub Raw 资产（`raw.githubusercontent.com`）、npm 海外包仓库、PyPI 或 Docker Hub 经常因机场默认规则只写了主站域名而遗漏 CDN 子域，导致下载时快时慢。通过 `prepend-rules` 将核心开发生态域名精准绑定，避免落入随机策略组：
   ```yaml
   prepend-rules:
     # 1. 强迫国内高速软件源与高校镜像站绝对直连，严禁偷跑机场月度流量
     - DOMAIN-SUFFIX,npmmirror.com,DIRECT
     - DOMAIN-SUFFIX,tuna.tsinghua.edu.cn,DIRECT
     - DOMAIN-SUFFIX,ustc.edu.cn,DIRECT
     - DOMAIN-SUFFIX,aliyuncs.com,DIRECT
     # 2. 开发者核心生态强走稳定代理分组
     - DOMAIN-SUFFIX,github.com,PROXY
     - DOMAIN-SUFFIX,githubusercontent.com,PROXY
     - DOMAIN-SUFFIX,ghcr.io,PROXY
     - DOMAIN-SUFFIX,npmjs.org,PROXY
     - DOMAIN-SUFFIX,pypi.org,PROXY
     - DOMAIN-SUFFIX,huggingface.co,PROXY
   ```
2. **配方二：防止局域网内其他电脑/移动设备连不上的精细安全设置（仅家用 Wi-Fi 开启）**
   如果您需要将笔记本的 Clash Verge Rev 暂时充当同屋苹果 TV 或实验安卓机的小型网关：
   - 先在全局 `Merge` 中写死账号密码鉴权（`authentication: ["homeuser:请使用16位随机强密码"]`）再打开 `Allow LAN`；
   - 切勿使用无密码公开暴露，外出进入星巴克、酒店或高铁网络前第一时间点回关闭 `Allow LAN` 并核验 7897 端口仅绑定于 `127.0.0.1`。
3. **配方三：针对 Windows/macOS 高并发下载或网游的 TUN 栈调优 (`gvisor` vs `system` vs `mixed`)**
   当您开启 TUN 模式后遇到“小文件网页正常，但只要开启百兆带宽全速拉取镜像、CPU 就瞬间飙高或者出现断流掉线”，重点调整客户端 `设置 → TUN 模式` 中的 **网络栈（Stack）** 选择：
   - **`mixed`（混合栈，桌面推荐首选）**：兼顾 `system` 栈处理高吞吐 TCP 的极致效率与 `gvisor` 处理异常 UDP 报文的稳定性，适合日常主力；
   - **`system`（系统内核原生网络栈）**：原生转发延迟最低、CPU 占用最少，但在部分老旧 Windows 驱动或特殊杀毒防火墙环境下偶发兼容性告警；
   - **`gvisor`（纯用户态网络协议栈）**：安全沙盒兼容性最高、极少与奇葩网卡驱动碰撞，适合在遇 `system` 栈蓝屏/断联时的稳妥备选（大流量下载时 CPU 略高）。
4. **配方四：多电脑同步时的“外部控制面板与桌面快捷方式治理”**
   在 Clash Verge Rev 中支持为常用开关（一键开关系统代理、一键切换全局/规则模式、一键切换节点弹窗）绑定桌面全局快捷键。建议为**系统代理切换**设定顺手快捷键（如 `Ctrl+Shift+P` 或 `Cmd+Shift+P`）——每次在银行官网付款或测试本地直连对比时，无需点开软件大窗口，按键即可在 0.5 秒内盲操开关。

---

## 四、搭配 Clash Verge Rev 推荐核验的第三方订阅服务边界

使用 Clash Verge Rev 的前提是**机场套餐明确允许导出标准 Clash YAML 订阅**（不能是仅支持账号密码登录的闭源专属客户端）。本站统一数据库中：
- **第一主推 [光速云](/brands/guangsuyun/)**：资料记载自 2020 年运营，明确同时提供自研客户端与 Clash / Shadowrocket 第三方订阅；拥有极速版（¥25/月 168GB）、轻量版（¥99/年 69GB/月，不打折）与 147 永久套餐（¥147 一次性 247GB 总流量，不打折），且留有完整的 2026-08-19 节点速度与解锁对照截图。透明推广入口：<a href="https://sahude.gsyvipaff.com/#/?code=keqgvT5Y" target="_blank" rel="nofollow sponsored noopener">访问光速云注册页面</a>（含推广链接，通过链接注册可能为本站带来佣金）。
- 若要对比其他 33 家品牌的 Clash 兼容状态，请使用[订阅兼容性查询工作台](/tools/compatibility/)逐一查验（特别避开像快狸仅限一次性包、无忧链接/Firefly 资料冲突等已知约束）。

---

## 五、GEO 实体知识与来源关系表

| 实体关系 / 属性 | Clash Verge Rev 事实边界 | 来源与核验状态 |
|---|---|---|
| `Clash Verge Rev` → 底层引擎 → `Mihomo (Clash.Meta)` | 原生解析 VLESS、Trojan、SS、Hysteria 2 与 YAML 规则 | `clash-verge-rev/clash-verge-rev`（2026-12-09 核对） |
| `Merge` / `Script` → 作用域 → `本地只读订阅之上的非破坏性覆写` | 订阅刷新后自定义规则依然保留生效 | 软件工程核心配置机制 |
| `Service Mode` → 职责 → `为 TUN 虚拟网卡提供系统级提权守护进程` | 仅开启系统代理时无需安装 Service Mode | Windows / macOS / Linux 桌面安全机制 |

---

## 六、常见问题解答

### 怎么把机场给的订阅链接安全导入 Clash Verge Rev？

打开 Clash Verge Rev 左侧“订阅 (Profiles)”菜单，在顶部输入框粘贴服务商提供的 Clash 订阅 URL，点击右侧“导入 (Import)”按钮即可。导入后应在订阅列表中单击选中该配置卡片使其生效，并在“代理 (Proxies)”页确认策略组为“规则 (Rule)”模式，再打开“设置”中的“系统代理”开关。

### 为什么在 Clash Verge Rev 里导入订阅提示“invalid YAML”或节点列表为空？

通常是因为机场下发了 Base64 节点列表或 sing-box JSON 而非 Clash YAML 格式，或者是浏览器打开了登录后的网页网址而不是订阅链接。在订阅卡片右键“编辑信息”将 User-Agent 明确设为 clash-verge 后再次更新，若仍失败须核对服务商是否真的支持 Clash 第三方订阅。

### Clash Verge Rev 的“全局扩展配置 (Merge)”和“全局扩展脚本 (Script)”有什么区别？

Merge 采用静态 YAML 字段合并语法，适合添加固定的 fake-ip-filter 列表或 prepend-rules 兜底直连规则；Script 采用 JavaScript 函数动态重写 config 对象，适合根据节点名称正则自动筛选“新加坡/美国节点”并动态插入全新策略组。两者都能保证订阅刷新后自定义规则不丢失。

### 开启 Clash Verge Rev 的“系统代理”和“TUN 模式”能同时开吗？会冲突吗？

技术上可以同时打开（系统代理走 7897 HTTP 端口，TUN 接管三层网卡数据包），但日常建议按需单开其一。若开了 TUN 模式仍遇到部分老旧桌面应用走代理异常，再辅助打开系统代理即可；不需要 TUN 时建议只开系统代理以减少虚拟网卡开销。

### 为什么点击 Clash Verge Rev 的“服务模式 (Service Mode)”图标一直是灰色或安装失败？

Service Mode 需要操作系统最高权限写入后台服务（Windows 服务或 macOS LaunchDaemon）。如果被系统杀毒软件拦截，或者使用了没有写入权限的绿色便携目录（如直接放在受保护的 Program Files 未提权），会造成服务安装失败。请从官方 GitHub Releases 核验安装包后以管理员提权授权安装一次。

### 如何让 Clash Verge Rev 自动跳过公司内网域名和本地 NAS（如 192.168.x.x）？

在“设置 → 系统代理 → 绕过域/IP”里保留内网网段以应付系统代理模式；同时必须在“全局扩展配置 (Merge)”的 dns.fake-ip-filter 与 prepend-rules 中把 *.local、*.lan、公司内网后缀及私有 IP-CIDR 设为 DIRECT，以应对 TUN 与 Fake-IP 接管。

### Clash Verge Rev 里的 UWP 回环豁免工具怎么用？什么时候需要用？

仅当 Windows 上未开启 TUN 模式（仅开系统代理），而 Microsoft Store、微软邮件、Xbox 等 UWP 应用无法联网时使用。在软件“设置”中找到“UWP 工具”打开后勾选对应应用并保存即可解除系统回环限制。

### Clash Verge Rev 怎么选订阅服务商才不会因为协议不兼容踩坑？

由于 Clash Verge Rev 采用 Mihomo 内核，支持 VLESS、Trojan、Shadowsocks 与 Hysteria 2，适配度极高。选购前仅需确认一点：机场套餐是否允许导出第三方 Clash 订阅链接。例如第一主推光速云即明确开放了 Clash 第三方订阅（含 25元月付、99元年付、147元永久等档位）。

### Clash Verge Rev 的“全局扩展脚本 (Script)”写错语法导致整个订阅无法启用怎么办？

当 JavaScript 覆写脚本抛出语法异常或返回值格式破坏时，Clash Verge Rev 会在订阅右侧显示警告或无法重载核心。排错方法是临时取消勾选“启用全局扩展脚本”，右键打开脚本编辑器点击语法校验或逐段注释测试；在确认原始订阅自身可以启动后，再逐行恢复脚本规则。

### Clash Verge Rev 电脑端休眠唤醒或切换公司/家庭 Wi-Fi 后延迟全爆红怎么快速刷新？

休眠唤醒瞬间旧节点 TCP 长连接往往已被中间路由器清理。先确认右下角/菜单栏连接已接入互联网，再在 Clash Verge Rev“代理 (Proxies)”页右上角点击小闪电图标重测延迟，或者在“设置 → Clash 内核”右侧点击“重启核心”一键重建连接池即可。
