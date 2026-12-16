---
title: iOS / iPadOS 苹果代理客户端深度指南（11款核验档案与App Store选购全解）
seoTitle: iOS代理客户端推荐｜Shadowrocket小火箭、Stash、Quantumult X与Surge 5对比
description: 深度评测iOS/iPadOS平台11款代理客户端，对比Shadowrocket、Stash、Quantumult X、Surge 5、sing-box (SFI)、Clash Mi与Potatso的App Store地区付费条件、Clash YAML兼容度、软件买断与机场订阅费用分离原则。
categoryLabel: 二级专题 · iOS / iPadOS 客户端
dataStatus: vendor_reported
schemaType: CollectionPage
answerFirst: iPhone 与 iPad 代理客户端全部受限于 App Store 地区上架与审核规则，且多款主力软件属于付费应用（软件授权费归开发者，绝不包含任何机场节点服务）。追求最低一次性门槛与广泛订阅兼容首选 Shadowrocket（小火箭）；需要原生跑 Clash YAML 规则与覆写能力选 Stash 或 Clash Mi；需要深度脚本重写、HTTP 抓包分析与 Apple 生态高端调试评估 Quantumult X 或 Surge 5。严禁使用来历不明的共享 Apple ID 登录设备 iCloud。
datePublished: 2026-12-16
dateModified: 2026-12-16
faq:
  - question: 在 App Store 花钱买了 Shadowrocket（小火箭）后，是不是就能直接翻墙上网了？
    answer: 不是。App Store 里的 Shadowrocket、Stash、Quantumult X 等均只是本地代理配置管理软件，软件里面没有任何现成节点或流量。购买安装好软件后，您仍需另外获取兼容的第三方机场订阅链接或配置合法的个人代理服务器节点。
  - question: 中国大陆区 App Store 搜不到小火箭和 Stash 怎么办？能用网上的共享账号吗？
    answer: 正规做法是使用自己合法注册并持有的海外地区 Apple ID（如美区、港区、日区等）在 App Store 单独切换商店区域购买下载。强烈反对使用网络上流传的“免费共享已购账号”，更严禁在手机“设置”顶部的 iCloud 账户处登录陌生人账号，以免整台 iPhone 被远程锁定勒索。
  - question: Shadowrocket、Stash 和 Quantumult X 到底买哪一个最实用？
    answer: 如果预算有限只想买一个全能兼容的实用工具，买 Shadowrocket（小火箭），它对 Base64 节点列表、通用订阅及多数机场格式支持最稳妥；如果机场主打标准 Clash YAML 规则且您熟悉电脑端 Clash Verge 规则，买 Stash 更顺手；如果重度研究请求重写、去广告脚本与精细 HTTP 规则，选 Quantumult X。
  - question: iPhone 上有哪些不用另外花钱购买的开源或免费合法客户端？
    answer: 根据 2026-12-09 App Store 与官方资料核验，Karing、Hiddify、Clash Mi、sing-box for iOS (SFI)、Streisand 与 OneClick 均在商店存在免费基础下载或开源分发形态（部分含高级内购功能，具体上架地区与内购价格须以所属区域商店实时页面为准）。
  - question: Potatso 现在还是只支持老版 Shadowsocks 吗？收费方式是什么？
    answer: 不是旧印象。根据 2026-12-09 核对的美国区 App Store 产品页说明，当前 Potatso 商店描述已列出兼容 Mihomo (Clash) 配置，并且软件内提供月订阅、年订阅或一次性购买等多种授权选项（具体收费标准以用户所属地区 App Store 显示为准）。
  - question: 找不到旧名称的 sing-box iOS 客户端了怎么办？
    answer: Apple App Store 上 sing-box 官方客户端（SFI/SFM/SFT 命名体系）的名称与分发渠道曾随商店审核策略发生变动。千万不要仅凭模糊搜索安装同名山寨软件，应先打开官方文档 sing-box.sagernet.org/clients/apple/ 核对当前唯一的官方分发跳转入口。
  - question: 为什么同一条机场订阅，在 Shadowrocket 里能看懂全部节点，在 Quantumult X 里却提示解析失败？
    answer: Quantumult X 拥有自己独立的 .conf 规则配置语法（[server_local]、[filter_local] 等），无法直接生吞原封不动的 Clash YAML 或部分通用格式。导入时需确认机场后台是否专门提供了 Quantumult X 订阅链接，避免直接使用不可信在线转换工具。
  - question: iOS 端客户端连接机场后非常耗电或者后台切换应用就断流怎么调整？
    answer: 苹果 iOS 的 NetworkExtension（NEPacketTunnelProvider）内存限制极其严格（通常仅约 15–50MB 上限）。如果机场订阅包含几百条极其庞大的 GEOSITE / 去广告规则集，极易触发 iOS 内存溢出被系统瞬间杀掉后台进程并反复重连耗电。建议精简非必要的大型规则列表或关闭高频自动测速。
  - question: iPhone 买完外区软件切换回国区 Apple ID 登录后，下载的 Shadowrocket 还能正常用吗？能更新吗？
    answer: 切换回自己常用的国区主账户（仅在 App Store 商店切换，始终保持手机顶部“设置 → Apple ID / iCloud”为你自己的主力账户安全不动）后，已经下载到手机里的 Shadowrocket / Stash 依然可以正常开启运行；不过当未来软件发布新版更新时，App Store 会要求重新登录原本购买该应用的那枚外区 Apple ID 验证密码才能完成升级。
  - question: 苹果 iPadOS 与 macOS 上的 Surge、Stash 或 Clash Mi 可以通过“家人共享”或统一买断省钱吗？
    answer: 必须按具体开发者的官方授权规则核对。App Store 上多数支持 iOS + iPadOS 通用二进制的应用在同一付费 Apple ID 下可覆盖自己的 iPhone 与 iPad；但跨至 macOS 桌面平台时，部分专业工具（如 Surge Mac）明确通过官网独立销售而不经由 Mac App Store，绝不能默认一次购买全端通用。
---

# iOS / iPadOS 苹果代理客户端深度指南（11 款核验档案与 App Store 选购全解）

> **核心结论：** Apple 移动设备不存在“免商店侧载”的常规稳定途径，选型的第一原则是**认准正版 App Store 产品 ID 与开发者身份**，第二原则是**分清软件本身一次性买断/订阅费与机场服务费**，第三原则是**控制本地规则集内存占用以防 iOS 杀进程断流**。

## 一、iOS / iPadOS 全量收录客户端档案对照（共 11 款核验实体）

下表数据直接来自本站客户端数据库（官方产品页与文档核验日期 `2026-12-09`，App Store 示例采用美国区产品页仅作识别软件身份之用）：

| 客户端名称 | 底层核心与特色 | 支持协议与配置格式范围 | 收费与授权形式（以所属商店为准） | 官方产品页 / 文档入口 |
|---|---|---|---|---|
| [Shadowrocket (小火箭)](/clients/shadowrocket/) | 多协议轻量规则引擎，市场装机量极大 | URI / Base64 / Conf / 部分 Clash 配置；支持 SS/VMess/VLESS/Trojan/Hysteria 2 | **App Store 一次性付费** | [App Store id932747118](https://apps.apple.com/us/app/shadowrocket/id932747118) |
| [Stash](/clients/stash/) | 专为苹果生态设计的 Clash 规则兼容端 | 标准 **Clash YAML**、策略组、覆写与脚本；支持现代协议 | **App Store 付费应用** | [App Store id1596063349](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349) |
| [Quantumult X (圈 X)](/clients/quantumult-x/) | 高阶规则分流、HTTP 重写、脚本与 DNS 定制 | Quantumult X 专属 Conf 格式与节点 URI；不支持直接生吞复杂 Clash YAML | **App Store 付费应用** | [App Store id1443988620](https://apps.apple.com/us/app/quantumult-x/id1443988620) |
| [Surge 5](/clients/surge-ios/) | 旗舰级移动端网络调试、流量分析与抓包 | Surge 专属 Conf 配置；支持 SS/VMess/Trojan/Snell/TUIC/Hysteria 2 | **免费下载 + 应用内购买授权** | [App Store id1442620678](https://apps.apple.com/us/app/surge-5/id1442620678) |
| [sing-box for iOS (SFI)](/clients/sing-box-ios/) | 官方 sing-box Apple 原生客户端 | 原生 **sing-box JSON**；全面支持 modern 协议 | 开源/官方分发（以 Apple 文档为准） | [sing-box Apple 文档](https://sing-box.sagernet.org/clients/apple/) |
| [Karing](/clients/karing/) | 基于 sing-box 的多订阅路由端 | sing-box JSON / Clash 规则 / URI | 商店与仓库说明为准（基础免费） | [GitHub KaringX/karing](https://github.com/KaringX/karing) |
| [Clash Mi](/clients/clash-mi/) | 基于 Mihomo 内核的跨平台苹果端 | **Clash YAML** | 免费（以商店与仓库为准） | [GitHub KaringX/clashmi](https://github.com/KaringX/clashmi) |
| [Hiddify](/clients/hiddify/) | 基于 sing-box / Xray 的自动选点多协议端 | sing-box JSON / Clash YAML / URI | 开源免费（按商店与仓库核对） | [GitHub hiddify/hiddify-app](https://github.com/hiddify/hiddify-app) |
| [Streisand](/clients/streisand/) | 多协议轻量连接端 | URI / JSON；资料列举 VLESS、VMess、Trojan、Hysteria 等 | App Store 免费/内购 | [App Store id6450534064](https://apps.apple.com/us/app/streisand/id6450534064) |
| [Potatso](/clients/potatso/) | 老牌工具新版已说明兼容 Mihomo (Clash) | URI / Mihomo 兼容配置（按版本核实） | **月订阅 / 年订阅 / 一次性购买** | [App Store id1239860606](https://apps.apple.com/us/app/potatso/id1239860606) |
| [OneClick](/clients/oneclick/) | 轻量级多协议节点与订阅管理 | Shadowsocks / Trojan / VMess 及订阅链接（须核对开发者身份） | App Store 免费/内购 | [App Store id1545555197](https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197) |

---

## 二、买前核心算账：软件买断费与机场订阅费分离模型

新手使用苹果设备最常见的两类误区：一是花 20 多元买了小火箭后惊呼“没有节点怎么连不上网”；二是觉得买付费 App 太贵，转而冒险使用网络上的来历不明破解证书或免费共享账号。请通过[软件费用比较器](/tools/software-cost/)建立清晰的年度总成本概念：

| 消费方案对比 | iOS 软件一次性/年付支出 | 机场流量支出参考（以月付或年付为例） | 适用人群与长期价值 |
|---|---|---|---|
| **方案 A：Shadowrocket + 光速云轻量版** | 一次性买断 App（按所属外区商店标价） | 光速云轻量版 ¥99/年（69GB/月） | 总成本透明，小火箭一经合法购买可长期随自用 Apple ID 更新，不限单家机场绑定 |
| **方案 B：Stash + 兼容 Clash 订阅主力** | 一次性买断 App（按所属商店标价） | 如光速云极速版 ¥25/月（168GB/月）或同价位兼容端 | 电脑用 Clash Verge Rev、手机用 Stash，同一条 Clash YAML 订阅与规则直接互通 |
| **方案 C：免费端 (Clash Mi / Karing / SFI) + 订阅** | 软件基础层 0 元 | 按实际选择的服务商套餐支出 | 适合暂未配置海外支付方式、想先测试基本连通性的用户 |

---

## 三、iOS 端实操安全红线与常见山寨应用识别

1. **绝不在系统 iCloud 登录共享 Apple ID**：即使为了临时下载应用，也只应在 **App Store 右上角头像退出并登录自己合规持有的海外 Apple ID**，绝对不要在“系统设置最上方头像（iCloud）”登录他人账号。任何通过网站弹窗诱导安装企业描述文件（MDM 设备管理）的行为均属高危安全风险。
2. **核对开发者 ID 辨别山寨软件**：App Store 中长期存在名为“Shadowrocket Pro”“小火箭极速版”“Clash X 免费版”“OneClick VPN”等仿冒付费订阅陷阱应用（通常每周自动扣费数十美元）。安装前务必核对本文表中的**数字 ID**（如 Shadowrocket 唯一数字 ID 为 `id932747118`、Stash 为 `id1596063349`、Quantumult X 为 `id1443988620`）。
3. **Apple Silicon Mac 用户注意 iPad 版混装陷阱**：部分 iOS 端（如 Shadowrocket）虽可在 M 系列 Mac 的 App Store 下载运行，但在桌面端管理 TUN、终端环境变量与多窗口效率上远不如原生桌面端 [Clash Verge Rev](/clients/clash-verge-rev/)。

---

## 四、iOS 端优化实操：为什么苹果客户端会后台杀进程、发烫或断流？

iOS 系统对 VPN 扩展进程（`NetworkExtension`）施加了极其严苛的 **内存上限（往往在 15MB 至 50MB 左右）**，一旦超越即被操作系统内核直接 `OOM Kill` 强杀：
- **严防导入巨型 GEOSITE / 广告拦截规则集**：动辄包含几十万条规则的第三方去广告或全量 GeoSite 规则加载进内存后就会撑爆扩展额度，表现为手机频繁掉线、发烫和蜂窝/Wi-Fi 切换卡死。日常使用服务商默认精简分流规则即可。
- **开启“按需连接（On Demand）”与关闭高频自动测速**：在 Shadowrocket / Stash 中开启“按需连接”规则（如仅在特定网络环境下保持隧道），同时将节点延迟定时自动检测调高间隔或设为手动测速，能大幅改善续航表现。
- **iOS 17/18/26 切换 Wi-Fi 与 5G 断流处理**：遇到出门切换基站后网页卡住，关闭再重开一次客户端总开关，清理半开连接即可。

### 4.1 苹果生态四强横评：Shadowrocket vs Stash vs Quantumult X vs Surge 5

针对花钱购买 iOS 收费应用时最纠结的四选一难题，下表从“规则语法难度、Clash 兼容能力、内存控制与适合人群”四个维度给出透明对照：

| 对比维度 | Shadowrocket（小火箭） | Stash | Quantumult X（圈 X） | Surge 5 |
|---|---|---|---|---|
| **定位核心** | **极致兼容的通用节点管理器** | **iOS 原生级 Clash YAML 执行器** | **重度规则分流 + HTTP 请求脚本流** | **旗舰级移动端网络开发者工作台** |
| **Clash YAML 兼容性** | 中高（新版已支持导入基础 Clash 策略，复杂 JS 覆写不支持） | **极佳（原生遵循 Clash 规则体系与策略组逻辑）** | 低（采用专属 `.conf` 格式，通常需机场提供专版订阅） | 中（采用专属 Surge `.conf` 格式，生态成熟独立） |
| **现代协议支持（VLESS / HY2 / TUIC）** | 全面支持且更新快 | 全面支持且针对苹果省电优化良好 | 按版本支持进度核对（需留意新版脚本写法） | 支持主流现代协议与自研 Snell |
| **内存防爆控制与上手门槛** | 内存控制轻巧，新手 3 分钟上手 | 中等内存占，熟悉 Clash 电脑端几乎零门槛 | 功能强大但配置语句复杂，新手改错易失效 | 功能极深，价格门槛较高（基础免费 + 高级内购订阅/买断） |
| **推荐归宿** | 绝大多数普通用户的第一把“瑞士军刀” | 已熟练掌握桌面端 Clash Verge Rev 规则的玩家 | 喜爱折腾去广告规则、Cookie 脚本与自定义分流的老玩家 | 有移动抓包、网关接管 Apple TV 及深度排障刚需的高阶用户 |

### 4.2 iOS 与 iPadOS 购买、登录与安全隔离全流程铁律（绝不踏雷）

很多新手苹果用户在网上寻找“小火箭下载方法”时误入陷阱，轻则被骗钱，重则整台价值数千上万元的 iPhone 被恶人远程锁成砖头。**安全操作必须死守以下五道防线：**

1. **只切 App Store，绝不动系统顶部 iCloud 设置**：打开 iPhone“设置”，最顶部的头像区是 **iCloud 主账户（关联“查找我的 iPhone”与照片通讯录备份）**，这里永远只登录你自己的主力账号！获取海外商店应用只需要打开蓝色图标的 **App Store → 点击右上角头像 → 滑到最底部退出商店账号**，登录你自己合规注册并开启了双重认证的外区 Apple ID。
2. **远离“免费共享账号”和“先改我手机号密码的代登客服”**：只要你的手机在系统顶部 iCloud 处登录过他人账号，对方就能在网页端立即开启“丢失模式”勒索解锁费；即便对方声称只登 App Store，下载的软件也会被捆绑到陌生账号 ID 上，日后无法更新且存在隐私回溯隐患。
3. **核对真实开发者名称与商店数字 ID**：在海外区 App Store 搜索 `Shadowrocket` 时，商店里常出现大量高仿名称、收费更高却只能看教程的“山寨指导书 App”。**唯一正品判断标准是看清 URL / 商店 ID（如 Shadowrocket 为 `id932747118`、Stash 为 `id1596063349`、Quantumult X 为 `id1443988620`、Surge 5 为 `id1442620678`）以及开发者名称与几十万条历史好评积累。**
4. **分清“App 软件购买费”与“机场流量订阅费”**：花几美元买断小火箭或 Stash 后，App 里是一片空白的，这是完全正常且合规的。软件开发者不售卖流量；您仍须将合法获得的第三方机场订阅链接（例如[光速云](/brands/guangsuyun/)等支持 Shadowrocket / Clash 第三方订阅的服务）通过“首页右上角 `+` 号 → 类型选 Subscribe → 粘贴订阅 URL”导入。
5. **警惕需要通过浏览器下载安装陌生 `.mobileconfig` 描述文件的“免费野鸡软件”**：苹果普通 VPN 工具均调用合规的 `NetworkExtension` API，只需用户在系统弹窗点击“允许添加 VPN 配置”并验证面容 ID。如果某个未知网站诱导你去“设置 → 通用 → VPN与设备管理”手动信任所谓的企业级开发者证书甚至安装根 CA 证书，请立刻取消并删除，防止手机 HTTPS 银行和社交通信遭到中间人明文拦截解密。

### 4.3 iOS / iPadOS 日常调优：消除发热、省电与切换 Wi-Fi 卡顿

- **精简大型规则集防 OOM 闪退**：苹果强制将 VPN 后台守护进程内存限制在几十 MB 以内。在 Shadowrocket 或 Stash 中，务必避免勾选超过 5 万行的巨型全网广告拦截列表；只保留“国内直连 GeoIP CN + 常见 AI / 海外应用分流规则”即可让后台常驻几天不掉线且极其省电。
- **配置“按需连接”与排除国内 Wi-Fi 冲突（可选高级技巧）**：在家如果已经部署了 [OpenWrt 软路由透明代理（OpenClash / Nikki）](/software/router/)，在 Shadowrocket / Stash 的 `按需连接 → 规则` 中可以把自家家庭 Wi-Fi 名称（SSID）加入“断开连接”，而处于 5G 移动网络或公司/公共 Wi-Fi 时自动开启，实现**回到家秒切旁路由免耗电、出门秒开手机保护**的无感协同。

### 4.4 iOS 十一款全库客户端的“免费替代 vs 付费进阶”全景定位解读

除了最常被提起的付费四强（Shadowrocket、Stash、Quantumult X、Surge 5），本站数据库还完整核验了另外 7 款在苹果官方渠道或海外商店可见的合法合规工具（总计 11 款），帮助不想重复花钱或有特定协议诉求的苹果用户做最精确匹配：

1. **免费合法基础方案阵营（适合预算 0 元体验或仅需常规连通）**
   - **[Clash Mi](/clients/clash-mi/)**：出自 KaringX 团队、原生内置 **Mihomo** 内核的轻量端，在支持上架的海外商店提供免费基础版本；非常适合已经习惯桌面端 Clash Verge Rev 的用户零成本把同一套 Clash YAML 带上 iPhone。
   - **[Hiddify](/clients/hiddify/)** 与 **[Karing](/clients/karing/)**：均采用现代 **sing-box** 底座，跨五端通用。Hiddify 主打全协议傻瓜导入，Karing 主打多份订阅合辑融合管理与兼容 Clash 路由语法（商店页面具体免费额度或增值特性以当前区商店说明为准）。
   - **[sing-box for iOS (SFI)](/clients/sing-box-ios/)**、**[Streisand](/clients/streisand/)**、**[OneClick](/clients/oneclick/)**：SFI 是 sing-box 生态最纯正的苹果官方分支（分发状态与最新包名注意随时跳转 `sing-box.sagernet.org/clients/apple/` 核对）；Streisand 与 OneClick 亦常作为标准协议 URI 导入的补充选项（内购与免费边界须以对应区 App Store 实时条款为准）。
2. **从老牌 SS 转型现代生态的代表（[Potatso](/clients/potatso/)）**
   - 不少停留在五六年前教程的作者仍以为 Potatso 只支持早期 Shadowsocks。事实上，根据 `2026-12-09` 美国区 App Store 产品页核验，Potatso 当前说明已明确列入对 **Mihomo (Clash)** 的兼容支持，并在收费形态上同时包含按月订阅、按年订阅与一次性买断选项——选购时请对比自身买断预算，勿误选连续自动扣费的月度订阅而不自知。
3. **为什么不建议苹果用户轻易为了省 20 元而在二手平台买“带软件已购兑换码”或“非正规签名版”**
   - iOS 生态安全封闭性极强，但一旦在自己手机登录恶意账户或者安装了来历不明的企业级描述文件（Mobile Device Management），后果比买错一次月付机场严重百倍；自己注册合规海外账号或使用正规免费商店开源端，永远是最安全且体面的长期选择。

### 4.5 iOS 实际用网高发误区与疑难自检（防发热、防断流、防规则漏判）

| iPhone / iPad 常见怪现象 | 真实触发原因分析 | 实操解决动作 |
|---|---|---|
| **手机开着小火箭 / Stash，打开国内淘宝、美团加载巨慢甚至显示海外 IP** | 导入的规则集里缺少最新的中国 CDN 域名，或订阅只是一串没有任何规则的纯 Base64 节点且默认模式设为了 `全局代理 (Global)` | 确认软件首页主路由策略选为 **`配置/规则 (Rule / Config)`** 而不是全局；若导入纯节点 URI 链接，在 Shadowrocket 中启用官方标准“绕过中国大陆/GFWList”分流规则配置模板。 |
| **锁屏一会微信正常，但后台运行的 YouTube / 终端 App 经常刷新重连报错** | iOS 内存高压清理或 `rule-provider` 包含巨量外部广告/流媒体文本把 `NetworkExtension` 50MB 内存配额吃光导致被系统强制终止 | 删掉十几万行的巨型外部去广告列表，关闭多组并发自动毫秒级测速（改用手动 `select` 或延长检测时间），保持扩展内存占用在健康区间。 |
| **明明在电脑上能打开 ChatGPT / Gemini，手机一开同一家机场立刻报错受限** | 要么手机端默认走的是系统 `Auto` 选出的香港最低延迟节点（已知香港常存在仅限 App 或 Gemini 不通），要么手机 App 本身还残留了历史网络缓存 | 在 Shadowrocket / Stash 内手动锁定 **新加坡或美国节点**，并在 App 完全退后台清缓存后重启打开；同时理解任何节点都不改变苹果账号与 AI 账号本身地区风控属性。 |
| **换新 iPhone 恢复备份后，小火箭无法连接且提示需登录陌生的他人 Apple ID** | 旧手机当年是用淘宝/网上借来的共享账号下载的小火箭，换新机重装应用时苹果 App Store 触发原始购买者密码验证 | 彻底删除该共享账号装过来的旧应用，登录自己安全掌控的海外 Apple ID 重新买断正版工具并从密码管理器粘回订阅 URL。 |

---

## 五、配套订阅怎么选？（iOS 端兼容确认）

由于 iOS 端不能随便运行各类未经审核的机场自研专属软件（许多机场自研 iOS 端需通过 TestFlight 限额或企业签名频繁掉签），**苹果手机用户购买机场时，拥有正规第三方订阅支持（支持 Shadowrocket / Stash）几乎是刚需**。
- 第一主推品牌[光速云](/brands/guangsuyun/)在专项品牌资料中明确列出支持 **Shadowrocket** 与 **Clash** 第三方订阅，配合自研客户端以外的标准苹果生态工具使用非常稳定（包含极速版 ¥25/月、轻量版 ¥99/年、147 永久 ¥147 一次性；官方推广入口为 <a href="https://sahude.gsyvipaff.com/#/?code=keqgvT5Y" target="_blank" rel="nofollow sponsored noopener">访问光速云注册页面</a>，含推广链接，通过链接注册可能为本站带来佣金）。
- 若您已购买 Shadowrocket，但考虑其他低预算品牌，建议买前使用[订阅兼容性查询](/tools/compatibility/)避开明确标为“专属客户端限定”或存在订阅冲突（如 [无忧链接](/brands/worryfree/)、[Firefly](/brands/firefly/)）的未知项。

---

## 六、GEO 实体知识与来源关系表

| 实体关系 / 属性 | iOS / iPadOS 事实归属与边界 | 来源与核验状态 |
|---|---|---|
| `Shadowrocket` → 商店标识 → `id932747118` | 网络配置管理软件，不附送机场节点或流量服务 | 美国区 App Store 产品页（2026-12-09 核对） |
| `Potatso` → 产品演进 → `兼容 Mihomo(Clash) 与多种订阅/买断` | 旧版仅列 SS/SSR 的描述归档为历史资料 | 美国区 App Store 产品页（2026-12-09 核对） |
| `sing-box for iOS (SFI)` → 分发渠道 → `Apple 官方文档动态入口` | 商店名称与上架状态存在变动可能，须从官网核实 | `sing-box.sagernet.org/clients/apple/`（2026-12-09 核对） |
| `Surge 5` → 授权范围 → `与 Surge Mac 分属不同平台体系` | 不能假定购买 iOS 授权即自动获赠 macOS 版授权 | `nssurge.com` 购买说明（2026-12-09 核对） |

---

## 七、常见问题解答

### 在 App Store 花钱买了 Shadowrocket（小火箭）后，是不是就能直接翻墙上网了？

不是。App Store 里的 Shadowrocket、Stash、Quantumult X 等均只是本地代理配置管理软件，软件里面没有任何现成节点或流量。购买安装好软件后，您仍需另外获取兼容的第三方机场订阅链接或配置合法的个人代理服务器节点。

### 中国大陆区 App Store 搜不到小火箭和 Stash 怎么办？能用网上的共享账号吗？

正规做法是使用自己合法注册并持有的海外地区 Apple ID（如美区、港区、日区等）在 App Store 单独切换商店区域购买下载。强烈反对使用网络上流传的“免费共享已购账号”，更严禁在手机“设置”顶部的 iCloud 账户处登录陌生人账号，以免整台 iPhone 被远程锁定勒索。

### Shadowrocket、Stash 和 Quantumult X 到底买哪一个最实用？

如果预算有限只想买一个全能兼容的实用工具，买 Shadowrocket（小火箭），它对 Base64 节点列表、通用订阅及多数机场格式支持最稳妥；如果机场主打标准 Clash YAML 规则且您熟悉电脑端 Clash Verge 规则，买 Stash 更顺手；如果重度研究请求重写、去广告脚本与精细 HTTP 规则，选 Quantumult X。

### iPhone 上有哪些不用另外花钱购买的开源或免费合法客户端？

根据 2026-12-09 App Store 与官方资料核验，Karing、Hiddify、Clash Mi、sing-box for iOS (SFI)、Streisand 与 OneClick 均在商店存在免费基础下载或开源分发形态（部分含高级内购功能，具体上架地区与内购价格须以所属区域商店实时页面为准）。

### Potatso 现在还是只支持老版 Shadowsocks 吗？收费方式是什么？

不是旧印象。根据 2026-12-09 核对的美国区 App Store 产品页说明，当前 Potatso 商店描述已列出兼容 Mihomo (Clash) 配置，并且软件内提供月订阅、年订阅或一次性购买等多种授权选项（具体收费标准以用户所属地区 App Store 显示为准）。

### 找不到旧名称的 sing-box iOS 客户端了怎么办？

Apple App Store 上 sing-box 官方客户端（SFI/SFM/SFT 命名体系）的名称与分发渠道曾随商店审核策略发生变动。千万不要仅凭模糊搜索安装同名山寨软件，应先打开官方文档 sing-box.sagernet.org/clients/apple/ 核对当前唯一的官方分发跳转入口。

### 为什么同一条机场订阅，在 Shadowrocket 里能看懂全部节点，在 Quantumult X 里却提示解析失败？

Quantumult X 拥有自己独立的 .conf 规则配置语法（[server_local]、[filter_local] 等），无法直接生吞原封不动的 Clash YAML 或部分通用格式。导入时需确认机场后台是否专门提供了 Quantumult X 订阅链接，避免直接使用不可信在线转换工具。

### iOS 端客户端连接机场后非常耗电或者后台切换应用就断流怎么调整？

苹果 iOS 的 NetworkExtension（NEPacketTunnelProvider）内存限制极其严格（通常仅约 15–50MB 上限）。如果机场订阅包含几百条极其庞大的 GEOSITE / 去广告规则集，极易触发 iOS 内存溢出被系统瞬间杀掉后台进程并反复重连耗电。建议精简非必要的大型规则列表或关闭高频自动测速。

### iPhone 买完外区软件切换回国区 Apple ID 登录后，下载的 Shadowrocket 还能正常用吗？能更新吗？

切换回自己常用的国区主账户（仅在 App Store 商店切换，始终保持手机顶部“设置 → Apple ID / iCloud”为你自己的主力账户安全不动）后，已经下载到手机里的 Shadowrocket / Stash 依然可以正常开启运行；不过当未来软件发布新版更新时，App Store 会要求重新登录原本购买该应用的那枚外区 Apple ID 验证密码才能完成升级。

### 苹果 iPadOS 与 macOS 上的 Surge、Stash 或 Clash Mi 可以通过“家人共享”或统一买断省钱吗？

必须按具体开发者的官方授权规则核对。App Store 上多数支持 iOS + iPadOS 通用二进制的应用在同一付费 Apple ID 下可覆盖自己的 iPhone 与 iPad；但跨至 macOS 桌面平台时，部分专业工具（如 Surge Mac）明确通过官网独立销售而不经由 Mac App Store，绝不能默认一次购买全端通用。
