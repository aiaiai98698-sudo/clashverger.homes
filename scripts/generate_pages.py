#!/usr/bin/env python3
"""
Generates all structured, non-duplicative Markdown pages for clashverger.homes
from the unified JSON database under data/, preserving hand-authored flagship files.
"""

import json
import re
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"

BRANDS = json.loads((DATA / "brands.json").read_text(encoding="utf-8"))
PLANS = json.loads((DATA / "plans.json").read_text(encoding="utf-8"))
CLIENTS = json.loads((DATA / "clients.json").read_text(encoding="utf-8"))
COMPAT = json.loads((DATA / "compatibility.json").read_text(encoding="utf-8"))
EVIDENCE = json.loads((DATA / "evidence.json").read_text(encoding="utf-8"))
AI_TOOLS = json.loads((DATA / "ai-tools.json").read_text(encoding="utf-8"))
FREE_RES = json.loads((DATA / "free-resources.json").read_text(encoding="utf-8"))
SD_TOOLS = json.loads((DATA / "short-drama-tools.json").read_text(encoding="utf-8"))
CONFLICTS = json.loads((DATA / "conflicts.json").read_text(encoding="utf-8"))
TECH = json.loads((DATA / "cores-protocols-formats.json").read_text(encoding="utf-8"))

BRAND_BY_ID = {b["brandId"]: b for b in BRANDS}
BRAND_BY_NAME = {b["name"]: b for b in BRANDS}


def yaml_escape(val: str) -> str:
    s = re.sub(r"\s+", " ", val.replace('"', '\\"')).strip()
    return f'"{s}"'


def clean_md_text(text: str) -> str:
    # Fix raw **Label：**Value patterns imported from TXT where CJK punctuation prevents CommonMark bold closing
    text = re.sub(r"\*\*([^*]+?)[：:]\*\*", r"\1：", text)
    # Remove any bare URL adjacent to CJK punctuation by converting to proper markdown links with surrounding space
    def repl(m: re.Match) -> str:
        url = m.group(0)
        return f" [{url}]({url}) "

    lines = []
    for line in text.splitlines():
        if "`" in line or "](" in line or "href=" in line or line.lstrip().startswith("<"):
            # Even on lines with backticks (like markdown tables), fix bare URLs outside backticks
            if "`" in line and "http" in line and not "href=" in line and not "](" in line:
                parts = line.split("`")
                for i in range(0, len(parts), 2):
                    parts[i] = re.sub(r"https?://[^\s\u4e00-\u9fff，。；！？、（）\"'<>|]+", repl, parts[i])
                line = "`".join(parts)
            lines.append(line)
        else:
            lines.append(re.sub(r"https?://[^\s\u4e00-\u9fff，。；！？、（）\"'<>|]+", repl, line))
    return "\n".join(lines)


PRESERVED_PATHS = {
    "brands/guangsuyun/index.md",
    "software/index.md",
    "software/windows/index.md",
    "software/macos/index.md",
    "software/android/index.md",
    "software/ios/index.md",
    "software/linux/index.md",
    "software/router/index.md",
    "software/third-party-comparison/index.md",
    "software/proprietary-clients/index.md",
    "subscription/index.md",
    "subscription/clash-verge-rev/index.md",
    "subscription/mihomo/index.md",
    "subscription/format-compatibility/index.md",
    "subscription/management/index.md",
    "subscription/client-provider-relation/index.md",
    "subscription/update-issues/index.md",
    "subscription/privacy-protection/index.md",
    "airports/index.md",
    "airports/backup/index.md",
    "airports/beginner/index.md",
    "airports/clash-compatible/index.md",
    "airports/iplc-iepl/index.md",
    "airports/multi-device/index.md",
    "airports/value/index.md",
    "plans/index.md",
    "plans/budget/index.md",
    "plans/deals/index.md",
    "plans/high-traffic/index.md",
    "plans/monthly/index.md",
    "plans/onetime/index.md",
    "plans/price-history/index.md",
    "plans/ranking/index.md",
    "plans/yearly/index.md",
    "knowledge/index.md",
    "knowledge/bgp-transit/index.md",
    "knowledge/cores/index.md",
    "knowledge/dns/index.md",
    "knowledge/formats/index.md",
    "knowledge/iepl-iplc/index.md",
    "knowledge/metrics/index.md",
    "knowledge/protocols/index.md",
    "knowledge/regions-ip/index.md",
    "knowledge/vpn-vs-proxy/index.md",
    "troubleshooting/index.md",
    "troubleshooting/client-startup/index.md",
    "troubleshooting/dns-failure/index.md",
    "troubleshooting/node-timeout/index.md",
    "troubleshooting/proxy-conflict/index.md",
    "troubleshooting/security-privacy/index.md",
    "troubleshooting/subscription-failed/index.md",
    "troubleshooting/system-proxy/index.md",
    "troubleshooting/tun-mode/index.md",
    "troubleshooting/unstable-speed/index.md",
    "tools/index.md",
    "tools/brand-compare/index.md",
    "tools/client-selector/index.md",
    "tools/compatibility/index.md",
    "tools/diagnostics/index.md",
    "tools/evidence-coverage/index.md",
    "tools/onetime-calculator/index.md",
    "tools/plan-filter/index.md",
    "tools/short-drama-cost/index.md",
    "tools/software-cost/index.md",
    "tools/traffic-calculator/index.md",
    "resources/index.md",
    "resources/ai-office/index.md",
    "resources/ai-streaming-conditions/index.md",
    "resources/ai-tools/index.md",
    "resources/dev-tools/index.md",
    "resources/free/index.md",
    "resources/network-testing/index.md",
    "brands/twilight/index.md",
    "brands/flycat/index.md",
    "brands/breezenet/index.md",
    "brands/dalaoyun/index.md",
    "brands/xingdaomeng/index.md",
    "brands/jilianyun/index.md",
    "brands/speedworld/index.md",
    "brands/invisible/index.md",
    "brands/u1s1/index.md",
    "brands/weitu/index.md",
    "brands/guangnianti/index.md",
    "brands/kuaili/index.md",
    "brands/ermaoyun/index.md",
    "brands/roxi/index.md",
    "clients/clash-verge-rev/index.md",
    "clients/clash-nyanpasu/index.md",
    "clients/flclash/index.md",
    "clients/v2rayn/index.md",
    "clients/v2rayng/index.md",
    "clients/shadowrocket/index.md",
    "clients/stash/index.md",
    "clients/openclash/index.md",
    "clients/nikki/index.md",
    "clients/hiddify/index.md",
    "clients/karing/index.md",
    "ai/tools/chatgpt/index.md",
    "ai/tools/claude/index.md",
    "ai/tools/gemini/index.md",
    "ai/tools/deepseek/index.md",
    "ai/tools/kimi/index.md",
    "ai/tools/antigravity/index.md",
    "ai/tools/codex/index.md",
    "ai/tools/runway/index.md",
    "ai/tools/kling-ai/index.md",
    "ai/tools/jimeng/index.md",
}


def write_md(rel_path: str, frontmatter: Dict[str, Any], body: str, overwrite: bool = True) -> None:
    if rel_path in PRESERVED_PATHS:
        return
    target = DOCS / rel_path
    if target.exists() and not overwrite:
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    fm_lines = ["---"]
    for k, v in frontmatter.items():
        if k == "faq":
            fm_lines.append("faq:")
            for item in v:
                fm_lines.append(f"  - question: {yaml_escape(item['question'])}")
                fm_lines.append(f"    answer: {yaml_escape(item['answer'])}")
        elif isinstance(v, bool):
            fm_lines.append(f"{k}: {'true' if v else 'false'}")
        elif isinstance(v, dict):
            fm_lines.append(f"{k}:")
            for sk, sv in v.items():
                fm_lines.append(f"  {sk}: {yaml_escape(str(sv))}")
        else:
            fm_lines.append(f"{k}: {yaml_escape(str(v))}")
    fm_lines.append("---")
    content = "\n".join(fm_lines) + "\n\n" + clean_md_text(body.strip()) + "\n"
    target.write_text(content, encoding="utf-8")


def render_faq_section(qa_list: List[Dict[str, str]]) -> str:
    if not qa_list:
        return ""
    out = ["## 常见问题解答\n"]
    for item in qa_list:
        out.append(f"### {item['question']}\n\n{item['answer']}\n")
    return "\n".join(out)


def generate_brand_pages() -> None:
    for b in BRANDS:
        bid = b["brandId"]
        if bid == "guangsuyun":
            continue  # Hand-authored S-grade flagship
        b_plans = [p for p in PLANS if p["brandId"] == bid]
        b_ev = [e for e in EVIDENCE if e["brandId"] == bid]
        b_conf = [c for c in CONFLICTS if bid in c["brandId"]]
        is_hist = b["archiveStatus"] == "historical"

        # Plans table
        plan_rows = []
        for p in b_plans:
            eq = f"¥{p['monthlyEquivalentCny']}/月" if p["monthlyEquivalentCny"] else "—"
            tr = p["trafficRaw"] if p["trafficRaw"] else "待核实（缺失）"
            nom = f"¥{p['nominalCostPerGb']}/GB" if p["nominalCostPerGb"] else "未知"
            st = "历史记录" if p["dataStatus"] == "historical" else "用户提供资料"
            plan_rows.append(f"| {p['name']} | {p['billingCycleRaw']} | {p['priceRaw']} | {eq} | {tr} ({p['resetCycleRaw']}) | {nom} | {st} |")

        plans_table = (
            "| 套餐名称 | 付款周期 | 实付价格 | 年付折算/月 | 流量与重置口径 | 名义单价 | 资料状态 |\n"
            "|---|---|---:|---:|---|---:|---|\n" + "\n".join(plan_rows)
            if plan_rows
            else "当前原始资料未提供完整结构化套餐价格表。"
        )

        # Compatibility summary for 6 representative clients
        rep_cids = ["clash-verge-rev", "flclash", "v2rayn", "shadowrocket", "stash", "openclash"]
        compat_rows = []
        st_cn = {
            "vendor_reported": "品牌资料声明支持",
            "conditional": "特定条件支持",
            "not_supported": "不支持通用订阅",
            "conflict": "资料存在冲突",
            "unverified": "待核实",
        }
        for cid in rep_cids:
            rec = next((r for r in COMPAT if r["brandId"] == bid and r["clientId"] == cid), None)
            cl = next((c for c in CLIENTS if c["clientId"] == cid), None)
            if rec and cl:
                compat_rows.append(f"| [{cl['name']}]({cl['canonicalUrl']}) | {', '.join(cl['cores'])} | {st_cn.get(rec['status'], rec['status'])} | {rec['note']} |")

        # Conflicts block
        conf_block = ""
        if b_conf:
            conf_lines = [f"- **{c['conflictId']} ({c['field']})**：{c['summary']} 处理原则：{c['resolution']}" for c in b_conf]
            conf_block = "## 数据冲突与口径说明\n\n" + "\n".join(conf_lines) + "\n\n"

        # Historical banner
        hist_banner = ""
        if is_hist:
            hist_banner = (
                "> **历史档案提示：** 该品牌在当前资料库中标记为历史记录（2026-08-09），"
                "当前在售状态、官网入口与实际服务能力均未获得最新核验，不纳入本站现行推荐与客观价格排行榜，亦不提供现行购买引导。\n\n"
            )

        # CTA block (only for non-historical brands with affiliate URL)
        cta_block = ""
        if not is_hist and b["affiliateUrl"]:
            cta_block = (
                f"## 官方注册与推广入口核验\n\n"
                f"如需查看 {b['name']} 的实时结算页面与最新服务条款，可通过保留的原始链接前往。"
                f"优惠代码与折扣适用周期请在结账页面逐项核对（当前记录优惠码：`{b['couponCode'] or '未提供'}`）。\n\n"
                f'<div class="wb-card" style="margin:12px 0;">\n'
                f'  <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:10px;">\n'
                f'    <div><strong>{b["name"]} 原始注册入口</strong><div style="font-size:12.5px; color:#657574;">含推广链接，通过链接注册可能为本站带来佣金。</div></div>\n'
                f'    <a href="{b["affiliateUrl"]}" target="_blank" rel="nofollow sponsored noopener" class="wb-btn wb-btn-primary">访问 {b["name"]} 注册页面</a>\n'
                f'  </div>\n'
                f'</div>\n\n'
            )

        # Evidence section
        ev_block = "## 实测截图与历史性能记录\n\n"
        if b_ev:
            ev_block += (
                f"本站归档了 {b['name']} 的 **{len(b_ev)} 张原始测试截图**。"
                "请注意，单日截图仅代表当次测试工具、后端网络与时间点下的延迟与吞吐快照，不能推导为长期稳定或 AI/流媒体永久解锁。\n\n"
                f'<EvidenceGallery brand-id="{bid}" />\n\n'
            )
        if b["historicalTextSpeedtest"]["rows"]:
            h_rows = "\n".join(
                f"| {r['region']} | {r['latencyMs']}ms | {r['downloadMbps']}Mbps |"
                for r in b["historicalTextSpeedtest"]["rows"]
            )
            ev_block += (
                f"### 历史文字测速记录（{b['historicalTextSpeedtest']['observedAt']} · {b['historicalTextSpeedtest']['condition']}）\n\n"
                "| 地区 | 延迟 | 下载速度 |\n|---|---:|---:|\n"
                f"{h_rows}\n\n"
                "提示：上述表格源自用户提供的文字记录，缺少原始截图与完整并发条件，不纳入跨品牌性能排名。\n\n"
            )
        if not b_ev and not b["historicalTextSpeedtest"]["rows"]:
            ev_block += f"{b['name']} 当前尚未纳入本站原始测速截图库，故不绘制速度柱状图或延迟对比图。\n\n"

        # Compare links
        compare_links = []
        for other in BRANDS:
            if other["brandId"] != bid and other["name"] in b["compareWith"]:
                compare_links.append(f"[{other['name']}]({other['canonicalUrl']})")
        compare_str = "、".join(compare_links) if compare_links else b["compareWith"]

        # Facts table
        fact_rows = "\n".join(
            f"| `{f['factId']}` | {f['relation']} | {f['value'].replace('`；`', '` / `')} | {f['status']} |"
            for f in b["facts"]
        )

        body = f"""{hist_banner}# {b['seo']['h1']}

> **研究位置：** 商业展示序第 {b['displayOrder']:02d} 位（{b['tierLabel']}） · **研究主轴：** {b['researchFocus']} · **来源：** `{b['sourceRange']}`

## 品牌基础资料与研究切入点

{b['answerFirst']}

- **开业时间（资料记载）：** {f"{b['operatingYear']}年" if b['operatingYear'] else "资料未提供"}
- **线路与协议资料：** {b['networkSummary'] or "待核实"}
- **客户端与订阅政策：** {b['clientSupportSummary'] or "待核实"}
- **优惠与活动信息：** {b['offerSummary'] or "未提供优惠码"}
- **AI 与流媒体记载：** {b['aiStreamingSummary'] or "尚未核实"}

<a id="pricing"></a>
## 套餐价格与流量周期解析

本站对 {b['name']} 的所有套餐均按“实际付款金额”、“付款周期”与“流量重置周期”分别展示。年付折算月价仅作财务参考，不代表支持单月按此价购买。

{plans_table}

<a id="compatibility"></a>
## Clash 与第三方客户端兼容性核查

“协议支持”不等于“提供通用第三方订阅”。以下是 {b['name']} 在本站统一兼容性数据库中的状态摘要，如需查验其余 22 款客户端，请访问[订阅兼容性查询工作台](/tools/compatibility/)。

| 客户端 | 底层内核 | 兼容性状态 | 条件与说明 |
|---|---|---|---|
{chr(10).join(compat_rows)}

<a id="network"></a>
<a id="evidence"></a>
{ev_block}

{conf_block}<a id="scenarios"></a>
<a id="conditions"></a>
## 适用人群、限制条件与横向对比

- **适合重点考察的用户：** {b['recommendedFor'] or "待核实"}
- **暂不建议直接下单的情况：** {b['notRecommendedFor'] or b['limitationsSummary'] or "缺乏当前在售与兼容性核实证据时"}
- **建议横向比较对象：** {compare_str}（可使用[机场品牌比较器](/tools/brand-compare/)进行同维度对照）
- **关键限制摘要：** {b['limitationsSummary'] or "需在购买前向服务商确认最新在售与退款条款"}

<a id="offers"></a>
<a id="registration"></a>
{cta_block}## GEO 实体事实与来源溯源表

| 事实 ID | 实体属性 | 资料记录内容 | 核验状态 |
|---|---|---|---|
{fact_rows}

{render_faq_section(b['qa'])}"""

        write_md(
            f"brands/{bid}/index.md",
            {
                "title": f"{b['name']}评测与套餐价格",
                "seoTitle": b["seo"]["title"],
                "h1": b["seo"]["h1"],
                "description": b["seo"]["description"],
                "categoryLabel": "历史品牌档案" if is_hist else f"{b['tierLabel']}品牌档案",
                "dataStatus": b["archiveStatus"],
                "schemaType": "TechArticle",
                "answerFirst": b["answerFirst"],
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
                "faq": b["qa"],
            },
            body,
        )


def generate_client_pages() -> None:
    plat_cn = {
        "windows": "Windows",
        "macos": "macOS",
        "android": "Android",
        "ios": "iOS / iPadOS",
        "linux": "Linux",
        "openwrt": "OpenWrt / 路由器",
    }
    for c in CLIENTS:
        cid = c["clientId"]
        plats = "、".join(plat_cn.get(p, p) for p in c["platforms"])

        # Maintenance alert
        alert = ""
        if c["maintenanceStatus"] == "archived_2026_11_21":
            alert = (
                "> **维护状态警示：** NekoBox for Android 原 GitHub 仓库已于 2026-11-21 归档，且官方曾特别警告不要下载第三方控制的同名 Google Play 版本。"
                "建议新用户优先考虑仍在活跃维护的 [v2rayNG](/clients/v2rayng/)、[FlClash](/clients/flclash/) 或 [Hiddify](/clients/hiddify/)。\n\n"
            )
        elif c["maintenanceStatus"] == "renamed_from_mihomo_party":
            alert = (
                "> **项目更名说明：** 原 Mihomo Party 已更名为 Clash Party 并迁移至 `mihomo-party-org/clash-party` 发布；参考旧教程时请核对版本号并在升级前备份本地配置。\n\n"
            )

        # Platform install checks
        checks = []
        if "windows" in c["platforms"]:
            checks.append("- **Windows 核查要点**：核对 `x64` 与 `ARM64` 架构匹配；安装前验证 GitHub Releases 发布者与文件校验值；开启 TUN 模式需安装服务模式或管理员权限。")
        if "macos" in c["platforms"]:
            checks.append("- **macOS 核查要点**：明确区分 Apple Silicon (`arm64`) 与 Intel (`x86_64`) 安装包；保留系统 Gatekeeper 安全提示检查，勿运行来源不明脚本。")
        if "android" in c["platforms"]:
            checks.append("- **Android 核查要点**：核对设备 CPU ABI（如 `arm64-v8a`）与官方包名；切勿从第三方聚合下载站安装来历不明的同名 APK。")
        if "ios" in c["platforms"]:
            checks.append("- **iOS / iPadOS 核查要点**：注意区分外区 App Store 上架地区与收费模式（部分软件为一次性付费或应用内购买），本站严禁共享账号或越狱破解包。")
        if "linux" in c["platforms"]:
            checks.append("- **Linux 核查要点**：依据发行版选择 `DEB`、`RPM` 或 `AppImage`，并注意桌面端 GUI 与无桌面服务端的权限差异。")
        if "openwrt" in c["platforms"]:
            checks.append("- **OpenWrt 软路由核查要点**：动手前务必备份当前固件与网络配置；确认路由器 CPU 架构、可用闪存空间、防火墙后端（`firewall4` / `nftables`）与内核依赖。")

        # Compatible brands sample (brands that list vendor_reported or conditional for this client)
        compat_brands = []
        for b in BRANDS[:18]:
            rec = next((r for r in COMPAT if r["brandId"] == b["brandId"] and r["clientId"] == cid), None)
            if rec and rec["status"] in ("vendor_reported", "conditional", "conflict"):
                st_txt = "资料支持" if rec["status"] == "vendor_reported" else ("条件支持" if rec["status"] == "conditional" else "资料冲突")
                compat_brands.append(f"| [{b['name']}]({b['canonicalUrl']}) | {b['tierLabel']} | {st_txt} | {rec['note']} |")

        compat_table = (
            "| 服务品牌 | 商业定位 | 兼容性状态 | 备注与限制 |\n|---|---|---|---|\n" + "\n".join(compat_brands)
            if compat_brands
            else "当前品牌库中多以 Clash YAML 与 Shadowrocket 作为标称订阅格式，本客户端在具体品牌上的兼容性需按实际订阅格式核对，可使用[订阅兼容性查询工具](/tools/compatibility/)查看完整列表。"
        )

        body = f"""{alert}# {c['seo']['h1']}

> **软件独立研究方向：** {c['researchFocus']} · **官方入口核对日期：** {c['checkedAt']}

## 软件基础档案与核心参数

| 档案字段 | 核验记录内容 |
|---|---|
| **客户端名称与别名** | {' / '.join(c['aliases'])} |
| **支持平台** | {plats}（原文范围：{c['platformsRaw']}） |
| **底层网络内核** | {'、'.join(c['cores'])} |
| **支持协议范围** | {'、'.join(c['protocols'])} |
| **配置与订阅格式** | {'、'.join(c['configFormats'])} |
| **软件授权与价格** | {c['pricingModel']} |
| **官方项目 / 商店入口** | [{c['officialUrl']}]({c['officialUrl']}) |

**事实补充与版本动态：** {c['factsAndUpdates']}

## 客户端与服务商费用边界

购买或下载 **{c['name']}** 仅解决“本地网络配置与代理连接管理软件”问题，软件本身**不包含任何节点或流量服务**。使用前需要准备兼容该软件配置格式（{'、'.join(c['configFormats'])}）的合法机场订阅或自建节点配置。

## 分平台安装前核验清单

{chr(10).join(checks)}

## 常见机场品牌兼容状态参考

{compat_table}

## 安全使用与配置迁移原则

1. **订阅凭据保护**：切勿把含个人 Token 的订阅链接发送给陌生网站做格式转换；如必须转换，应在本地受控环境运行。
2. **仅使用可信官方源**：优先通过上方登记的官方 GitHub Releases 或正版 App Store 产品页获取安装包，本站不托管任何第三方镜像包。
3. **故障排查入口**：遇到启动异常、节点超时或 TUN 冲突时，可配合[网络故障诊断助手](/tools/diagnostics/)分层排查。

{render_faq_section(c['qa'])}"""

        write_md(
            f"clients/{cid}/index.md",
            {
                "title": f"{c['name']}下载与使用指南",
                "seoTitle": c["seo"]["title"],
                "h1": c["seo"]["h1"],
                "description": c["seo"]["description"],
                "categoryLabel": "客户端软件档案",
                "dataStatus": "vendor_reported",
                "schemaType": "SoftwareApplication",
                "softwareApp": {"operatingSystem": plats},
                "answerFirst": c["answerFirst"],
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
                "faq": c["qa"],
            },
            body,
        )


def generate_software_hub_pages() -> None:
    # /software/
    rows = "\n".join(
        f"| [{c['name']}]({c['canonicalUrl']}) | {', '.join(c['platforms'])} | {' / '.join(c['cores'])} | {' / '.join(c['configFormats'])} | {c['pricingModel']} |"
        for c in CLIENTS
    )
    write_md(
        "software/index.md",
        {
            "title": "订阅软件与代理客户端大全（28款档案）",
            "seoTitle": "订阅软件推荐｜Windows/Mac/iOS/Android/Linux/OpenWrt客户端大全",
            "description": "汇总28款跨平台代理客户端档案，覆盖Clash Verge Rev、FlClash、v2rayN、Shadowrocket、Stash、Hiddify与OpenClash，区分软件收费、内核与订阅格式。",
            "categoryLabel": "订阅软件枢纽",
            "schemaType": "CollectionPage",
            "answerFirst": "选择订阅软件应先看设备平台、底层内核（Mihomo / sing-box / Xray）与所需订阅格式（Clash YAML / JSON / URI），再确认机场套餐是否提供对应的第三方订阅链接。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
            "faq": [
                {"question": "为什么不建议新手再安装旧版 Clash for Windows？", "answer": "原版 Clash 内核及旧版 Clash for Windows 已停止维护，既缺少现代协议（如 VLESS、Hysteria 2）支持，也存在安全更新滞后风险。桌面端建议选择仍在维护的 Clash Verge Rev 或 FlClash。"},
                {"question": "自研机场客户端和 Clash 通用客户端有什么区别？", "answer": "自研客户端由机场服务商定制，只需账号登录即可连接，但往往无法导入其他机场订阅或自定义分流规则；Clash 等通用客户端支持统一管理多份第三方订阅与精细分流，但前提是所购套餐提供第三方订阅链接。"},
            ],
        },
        f"""# 订阅软件选型中心：六大平台与 28 款客户端核验数据库

<ClientSelectorWorkbench />

## 全部 28 款代理客户端总览表

| 客户端名称 | 支持平台 | 底层内核 | 配置与订阅格式 | 授权与收费 |
|---|---|---|---|---|
{rows}

## 分平台专题入口

- [Windows 电脑代理软件专题](/software/windows/)：Clash Verge Rev、v2rayN、FlClash、Clash Party 等
- [macOS 苹果电脑客户端专题](/software/macos/)：区分 Apple Silicon 与 Intel 架构安装包与 Surge Mac 独立授权
- [Android 安卓代理客户端专题](/software/android/)：v2rayNG、FlClash、CMFA 与 NekoBox 归档提醒
- [iOS / iPadOS 客户端专题](/software/ios/)：Shadowrocket、Stash、Quantumult X、Surge 5 与商店地区说明
- [Linux 桌面与主机客户端专题](/software/linux/)：DEB/RPM/AppImage 格式与 v2rayA Web 管理
- [OpenWrt 软路由客户端专题](/software/router/)：OpenClash、PassWall2、Nikki 与 HomeProxy 固件前置条件
- [第三方通用客户端横向比较](/software/third-party-comparison/) · [自研专属客户端研究](/software/proprietary-clients/)

## 常见问题解答

### 为什么不建议新手再安装旧版 Clash for Windows？

原版 Clash 内核及旧版 Clash for Windows 已停止维护，既缺少现代协议（如 VLESS、Hysteria 2）支持，也存在安全更新滞后风险。桌面端建议选择仍在维护的 Clash Verge Rev 或 FlClash。

### 自研机场客户端和 Clash 通用客户端有什么区别？

自研客户端由机场服务商定制，只需账号登录即可连接，但往往无法导入其他机场订阅或自定义分流规则；Clash 等通用客户端支持统一管理多份第三方订阅与精细分流，但前提是所购套餐提供第三方订阅链接。
""",
    )

    platform_specs = [
        ("windows", "Windows 代理软件与 Clash 客户端专题", "windows", "Windows 平台优先核对系统版本、x64/ARM64 架构、安装包数字签名及 TUN 服务模式权限；切勿将已停更的 Clash for Windows 混同于 Clash Verge Rev。"),
        ("macos", "macOS 苹果电脑代理客户端专题", "macos", "macOS 选型必须先确认芯片架构是 Apple Silicon (M 系列) 还是 Intel (x86_64)；其中 Surge Mac 通过官网独立销售而非 Mac App Store 分发。"),
        ("android", "Android 安卓机场客户端专题", "android", "安卓安装需核对 CPU ABI（arm64-v8a 等）与官方 GitHub 发布签名；切勿使用第三方的同名聚合站点下载 APK，NekoBox 已于 2026-11-21 归档须注意迁移。"),
        ("ios", "iOS / iPadOS 代理客户端专题", "ios", "iPhone 与 iPad 客户端受所属 App Store 地区与付费模式限制（Shadowrocket、Stash、Quantumult X 为付费应用）；软件费用与机场节点服务费独立计算，切勿使用陌生共享账号。"),
        ("linux", "Linux 代理客户端与 Web 管理专题", "linux", "Linux 环境须区分桌面发行版（DEB / RPM / AppImage）与无桌面服务器或网关设备（可评估 v2rayA），并注意系统权限与本地端口冲突。"),
        ("router", "OpenWrt 软路由代理客户端专题", "openwrt", "路由器部署 OpenClash、PassWall2、Nikki 或 HomeProxy 前必须检查固件版本（如 Nikki 要求 OpenWrt 24.10+）、firewall4、CPU 架构及可用存储空间，并先行备份恢复配置。"),
    ]
    for slug, title, pkey, intro in platform_specs:
        p_clients = [c for c in CLIENTS if pkey in c["platforms"]]
        p_rows = "\n".join(
            f"| [{c['name']}]({c['canonicalUrl']}) | {' / '.join(c['cores'])} | {' / '.join(c['configFormats'])} | {c['pricingModel']} | [{c['officialUrl']}]({c['officialUrl']}) |"
            for c in p_clients
        )
        write_md(
            f"software/{slug}/index.md",
            {
                "title": title,
                "seoTitle": title,
                "description": intro,
                "categoryLabel": "分平台客户端指南",
                "schemaType": "CollectionPage",
                "answerFirst": intro,
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
            },
            f"""# {title}

## 平台收录音录客户端（共 {len(p_clients)} 款）

| 客户端 | 网络内核 | 配置与订阅格式 | 授权模式 | 官方入口 |
|---|---|---|---|---|
{p_rows}

## 平台实操与安全提醒

1. 请务必通过上表登记的官方 GitHub Releases 或正版应用商店进入下载，不轻信搜索引擎竞价广告中的仿冒中文官网。
2. 在确认安装完成并能正常开启界面后，再结合[订阅兼容性查询](/tools/compatibility/)确认服务商是否提供对应格式订阅。
3. 需要对比全部平台？可查看[全平台客户端支持矩阵](/tools/client-selector/)。
""",
        )

    # Third-party comparison & proprietary clients studies
    write_md(
        "software/third-party-comparison/index.md",
        {
            "title": "第三方通用代理客户端横向比较研究",
            "seoTitle": "第三方客户端比较｜Clash Verge Rev vs FlClash vs v2rayN vs Shadowrocket",
            "description": "从底层内核、支持平台、订阅格式、软件收费及维护状态五个维度横向比较主流第三方通用代理客户端。",
            "categoryLabel": "软件比较研究",
            "schemaType": "TechArticle",
            "answerFirst": "第三方通用客户端的核心差异在于底层内核阵营（Mihomo 系 vs sing-box 系 vs Xray 系）与订阅格式兼容性，而非单纯界面美观度。多设备协同优先考虑跨平台 Mihomo（Clash Verge Rev / FlClash / Clash Mi）或 sing-box（Hiddify / Karing）。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        """# 第三方通用代理客户端横向比较研究

<ObservatoryChartSuite mode="platforms" />

## 三大主流内核生态对比

1. **Mihomo（Clash.Meta）生态代表**：[Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Mi](/clients/clash-mi/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Clash Party](/clients/clash-party/)、[Clash Meta for Android](/clients/clash-meta-for-android/)、[OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/)。共同优势是国内机场提供的 Clash YAML 订阅兼容性最高，规则策略组与覆写体系成熟。
2. **sing-box 生态代表**：[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[sing-box 官方客户端](/clients/sing-box-android/)、[HomeProxy](/clients/homeproxy/)。优势是单二进制现代架构与跨平台统一性，但在直接导入复杂 Clash YAML 时，各客户端解析能力存在差异（如 Karing 支持多订阅规则，原生 SFI/SFA 偏重 sing-box JSON）。
3. **Xray / 独立引擎代表**：[v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[v2rayA](/clients/v2raya/) 与 iOS 端的 [Shadowrocket](/clients/shadowrocket/)、[Quantumult X](/clients/quantumult-x/)、[Surge](/clients/surge-ios/)。其中 Shadowrocket 兼具节点 URI 与部分 Clash 配置解析能力，是 iOS 端兼容性极广的工具之一。
""",
    )

    prop_brands = [b for b in BRANDS if "proprietary" in b["clientPolicy"] or "conflict" in b["clientPolicy"] or "conditional" in b["clientPolicy"]]
    prop_rows = "\n".join(
        f"| [{b['name']}]({b['canonicalUrl']}) | {b['tierLabel']} | {b['clientSupportSummary']} | {b['limitationsSummary'] or '需购买前核实客户端政策'} |"
        for b in prop_brands
    )
    write_md(
        "software/proprietary-clients/index.md",
        {
            "title": "机场自研专属客户端与通用订阅客户端研究",
            "seoTitle": "自研客户端研究｜专属客户端 vs Clash第三方订阅对比与限制",
            "description": "盘点机场自研专属客户端的利弊，列出资料中主打专属客户端或仅部分套餐提供第三方订阅的品牌清单。",
            "categoryLabel": "客户端政策研究",
            "schemaType": "TechArticle",
            "answerFirst": "自研专属客户端降低了新手的订阅导入门槛，但通常存在无法自由切换第三方规则软件、不能多机场混用以及路由器（OpenWrt）部署受限等约束。购买前务必确认所需套餐是否附带标准第三方订阅链接。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        f"""# 机场自研专属客户端与通用订阅比较研究

## 什么时候适合用自研客户端，什么时候必须用 Clash？

- **适合自研客户端的情况**：仅在手机与常规电脑上简单登录使用、完全不打算折腾 YAML 分流规则、且明确接受单一服务商软件生态。
- **必须核对第三方订阅的情况**：需要在 OpenWrt 软路由运行 [OpenClash](/clients/openclash/) / [Nikki](/clients/nikki/)、在 iOS 上长期使用自己已购买的 [Shadowrocket](/clients/shadowrocket/) / [Stash](/clients/stash/)、或需要通过 [Clash Verge Rev](/clients/clash-verge-rev/) 统一管理主备多条机场线路的用户。

## 资料中涉及专属客户端或受限订阅的品牌记录

| 品牌 | 商业定位 | 客户端与订阅记载 | 关键使用限制与冲突说明 |
|---|---|---|---|
{prop_rows}
""",
    )


def generate_subscription_knowledge_troubleshooting_pages() -> None:
    sub_topics = [
        ("index", "Clash订阅知识总览", "Clash订阅完全指南：Clash Verge Rev、Mihomo内核与订阅格式兼容", "Clash订阅是将机场服务商提供的节点与分流规则清单通过 HTTPS 链接同步到本地客户端的机制。用好 Clash 订阅的核心前提是选对支持 Mihomo 内核的客户端，并严格保护订阅链接中的个人凭据不被泄露。"),
        ("clash-verge-rev", "Clash Verge Rev 订阅导入与配置教程", "Clash Verge Rev订阅导入教程：Mihomo内核、系统代理与TUN模式", "Clash Verge Rev 是基于 Mihomo 内核的主流跨平台桌面代理客户端。导入机场订阅时应确认套餐提供 Clash YAML 链接，并区分系统代理与 TUN 虚拟网卡接管范围。"),
        ("mihomo", "Mihomo 内核解析与 Clash 演进关系", "Mihomo内核详解：原Clash.Meta与各图形客户端兼容关系", "Mihomo（原 Clash.Meta）是目前绝大多数活跃 Clash 图形客户端的底层网络引擎，在原版 Clash 停止更新后补齐了 VLESS、Hysteria 2 与 TUIC 等现代协议支持。"),
        ("format-compatibility", "订阅格式兼容性研究", "订阅格式兼容指南：Clash YAML、sing-box JSON与节点URI区别", "相同协议（如 VLESS）并不代表订阅格式互通。Clash YAML 包含代理节点、策略组与分流规则；sing-box JSON 仅适用于 sing-box 内核家族；Base64/URI 仅含基础节点列表。"),
        ("management", "订阅管理、配置备份与跨设备迁移", "Clash订阅管理指南：多订阅切换、覆写规则与配置备份", "在切换客户端或升级大版本前，应先行导出本地 Profiles 与覆写脚本备份；多机场备用建议分别独立管理 Profile 而非混入未经审查的公共远程规则。"),
        ("client-provider-relation", "客户端软件与机场服务商的关系辨析", "客户端与机场关系：为什么买了小火箭还需要另买订阅服务", "代理客户端软件（如 Shadowrocket、Clash Verge Rev）与机场服务商是彼此独立的实体。软件费用只购买本地工具授权，节点带宽与流量必须由服务商套餐或自建服务器提供。"),
        ("update-issues", "订阅更新失败原因与解决路径", "Clash订阅更新失败怎么办：格式错误、超时与代理循环排查", "订阅拉取失败通常由本地系统代理循环阻断、服务商临时更换订阅域名、或软件本身不支持该订阅格式引起。排查时切忌把私人订阅链接贴入陌生在线转换站点。"),
        ("privacy-protection", "订阅链接隐私保护与脱敏规范", "Clash订阅隐私保护：防范Token泄露与假冒客户端下载", "订阅 URL 末尾通常附带等同于账户通行证的 Token 密钥。任何向他人求助排错、公开截图或使用网页工具时，都必须对完整订阅链接与节点秘钥进行打码脱敏。"),
    ]
    for slug, title, seo_title, ans in sub_topics:
        rel = "subscription/index.md" if slug == "index" else f"subscription/{slug}/index.md"
        extra = ""
        if slug == "format-compatibility":
            extra = "\n\n<SubscriptionCompatibilityLookup />\n"
        elif slug == "client-provider-relation":
            extra = "\n\n<SoftwareCostComparator />\n"
        elif slug == "index":
            extra = (
                "\n\n## 专题深度导读\n\n"
                "- [Clash Verge Rev 订阅配置教程](/subscription/clash-verge-rev/)\n"
                "- [Mihomo 内核演进与图形客户端关系](/subscription/mihomo/)\n"
                "- [订阅格式兼容：Clash YAML vs sing-box JSON vs URI](/subscription/format-compatibility/)\n"
                "- [订阅管理、备份与迁移规范](/subscription/management/)\n"
                "- [软件授权与服务费用的独立边界](/subscription/client-provider-relation/)\n"
                "- [订阅更新失败排查](/subscription/update-issues/) · [订阅隐私保护](/subscription/privacy-protection/)\n"
            )
        write_md(
            rel,
            {
                "title": title,
                "seoTitle": seo_title,
                "description": ans,
                "categoryLabel": "Clash订阅专题",
                "schemaType": "TechArticle",
                "answerFirst": ans,
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
            },
            f"""# {title}

## 核心原则与前置条件

{ans}

## 实操核查重点

1. **区分软件层与服务层**：先在[订阅软件中心](/software/)核实客户端与底层内核版本，再去[机场品牌数据库](/brands/)确认对应套餐是否开放第三方订阅。
2. **保护配置与凭据**：修改任何规则覆写或清理订阅缓存前，保留一份本地导出备份；公开排错时务必隐藏订阅 URL 中的 Token 参数。
3. **验证链路连通性**：导入订阅后应先测试节点延迟与本地 DNS 解析，再判断实际网页与流媒体可用性。{extra}""",
        )

    know_topics = [
        ("index", "网络技术与订阅原理百科", "网络百科｜代理内核、传输协议、IEPL专线与性能指标详解", "本百科按“内核 → 协议 → 订阅格式 → 传输线路 → 路由机制 → DNS → IP属性 → 性能指标”八层结构拆解网络代理技术原理，杜绝概念混用。"),
        ("cores", "网络内核百科：Mihomo、sing-box 与 Xray", "代理内核对比｜Mihomo vs sing-box vs Xray-core 技术解析", "网络内核负责执行实际加密通信与路由分流，而图形界面客户端负责调度与交互。Mihomo、sing-box 与 Xray 各自对应不同的配置语法与协议生态。"),
        ("protocols", "代理传输协议：VLESS、Trojan、Shadowsocks 与 Hysteria 2", "代理协议解析｜VLESS、Shadowsocks、Trojan与Hysteria 2区别", "代理协议决定数据包的加密与传输方式。支持某协议不等于性能必然更好，仍受线路质量、拥塞控制与客户端内核版本制约。"),
        ("formats", "订阅与配置格式解析：YAML、JSON 与 URI", "订阅格式详解｜Clash YAML、sing-box JSON与Base64 URI对比", "Clash YAML 侧重完整策略组与分流规则；sing-box JSON 为 sing-box 原生配置；Base64 URI 仅传递裸节点连接参数。"),
        ("iepl-iplc", "IEPL 与 IPLC 专线技术原理及标称边界", "IEPL与IPLC区别｜内网专线原理、倍率与2.5Gbps标称辨析", "IPLC（国际私有租用线路）与 IEPL（国际以太网专线）属于跨境企业级传输通道机制。资料标注专线或 2.5Gbps 带宽上限，不能直接推定单用户晚高峰永远满速或永不波动。"),
        ("bgp-transit", "BGP 调度与中转线路机制解析", "BGP中转线路是什么｜多线入口与跨境传输原理", "BGP 负责跨运营商路由选路优化，中转线路通过国内或边缘入口转发流量至境外落地节点；实际效果取决于入口带宽、运营商互联与负载状况。"),
        ("dns", "DNS 解析机制、防泄漏与 Fake-IP", "代理DNS原理｜Fake-IP与Redir-Host模式及解析异常排查", "本地代理软件的 DNS 配置决定了域名由本地还是远程节点解析。Fake-IP 可加速响应并配合规则分流，但部分局域网或开发工具可能对其产生兼容性冲突。"),
        ("regions-ip", "节点地区、原生 IP 与机房 IP 辨析", "节点地区与IP属性｜原生IP、家宽与广播IP对AI及流媒体的影响", "节点名称标注的地区仅代表服务商标识，不必然等同于物理服务器所在位置或目标平台识别的 IP 归属与风控等级。"),
        ("metrics", "网络性能指标与测速图读法", "测速指标怎么看｜TLS RTT、HTTPS延迟、Mbps与MB/s换算说明", "在十进制换算下 1 MB/s = 8 Mbps。测速图中的 TLS RTT 反映单次握手交换延迟，HTTPS 延迟反映体感请求延迟；单日测速截图不能代表长期稳定性。"),
        ("vpn-vs-proxy", "VPN 软件与机场代理客户端的核心区别", "VPN与代理软件区别｜工作层级、分流精度与收费模式对比", "传统 VPN 多以全局虚拟网卡接管系统流量并绑定单一服务商；Clash 等代理客户端偏向应用层/规则级智能分流，并允许用户自由对接不同订阅服务。"),
    ]
    for slug, title, seo_title, ans in know_topics:
        rel = "knowledge/index.md" if slug == "index" else f"knowledge/{slug}/index.md"
        extra = ""
        if slug in ("index", "cores", "protocols"):
            extra = "\n\n<ObservatoryChartSuite mode=\"cores\" />\n"
        elif slug in ("iepl-iplc", "bgp-transit"):
            extra = "\n\n<ObservatoryChartSuite mode=\"topology\" />\n"
        write_md(
            rel,
            {
                "title": title,
                "seoTitle": seo_title,
                "description": ans,
                "categoryLabel": "网络技术百科",
                "schemaType": "TechArticle",
                "answerFirst": ans,
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
            },
            f"""# {title}

## 核心概念定义

{ans}

## 技术实体关系边界

- **软件与服务分离**：网络内核（Mihomo / sing-box / Xray）与协议属于开源技术规范；具体节点速度、可用性与合规边界由实际服务网络决定。
- **不作绝对保证**：任何线路类型（IEPL/IPLC/BGP）或 IP 属性均无法向特定第三方平台提供“永久解锁”或“零风控”保证。

## 关联专题导航

- 查看[28款客户端支持内核总表](/software/)
- 使用[订阅兼容性查询工作台](/tools/compatibility/)
- 返回[网络百科总览](/knowledge/){extra}""",
        )

    tr_topics = [
        ("index", "网络故障排查与消费避坑总览", "Clash故障排查大全｜订阅失败、节点超时、TUN冲突与退款避坑", "代理故障应按“本地基础网络 → 账户/套餐有效性 → 订阅格式与软件版本 → 代理接管模式（系统代理/TUN）→ DNS解析”五层顺序排查，切勿盲目关闭系统防护或泄漏私人订阅链接。"),
        ("client-startup", "客户端启动异常与闪退排查", "代理客户端打不开或闪退怎么办｜权限、运行库与端口占用检查", "桌面客户端无法启动或闪退，通常源自缺失系统运行库（如 Windows WebView2）、配置文件语法损坏或核心进程残留占用了控制端口。"),
        ("subscription-failed", "订阅更新失败与拉取错误排查", "Clash订阅更新失败怎么办｜超时、TLS报错与格式不兼容处理", "核对订阅 URL 有效性、本地系统时间是否准确、是否开启了自循环系统代理，以及目标客户端是否兼容服务商下发的配置格式。"),
        ("node-timeout", "节点全部超时或无法握手指纹检查", "Clash节点超时怎么办｜系统时间误差、内核过旧与套餐额度检查", "节点大面积超时首先核查套餐流量是否耗尽或到期，其次校准系统时钟（误差须小于 90 秒），最后确认客户端内核支持节点所用最新协议（如 VLESS/Hysteria 2）。"),
        ("system-proxy", "系统代理异常与关闭后断网恢复", "关闭Clash后无法上网怎么办｜清理系统代理端口残留", "若软件异常退出未自动清除 Windows/macOS 系统代理设置，浏览器仍会试图连接 127.0.0.1 失效端口导致断网。重新打开软件关闭“系统代理”开关或在系统网络设置中关闭代理服务器即可恢复。"),
        ("tun-mode", "TUN 虚拟网卡兼容性与权限冲突", "Clash TUN模式无法开启或无网络｜Service权限与双网卡冲突", "TUN 模式需要系统级虚拟网卡与管理员/服务模式权限；若同时运行企业 VPN、Docker 网桥或游戏加速器，极易触发路由表抢占冲突。"),
        ("dns-failure", "DNS 故障与域名无法解析排查", "Clash已连接但打不开网页｜Fake-IP与本地DNS冲突排查", "当 IP 可通而域名无法访问时，多为 DNS 接管异常或 Fake-IP 缓存未刷新所致；可临时切换 DNS 模式或清空系统 DNS 缓存验证。"),
        ("unstable-speed", "晚高峰速度波动与丢包诊断方法", "机场速度慢、晚高峰卡顿怎么办｜区分本地宽带与跨境拥塞", "排查速度异常需固定测试条件（时段、运营商、单线程/多线程、测速目标），并参考 MB/s 与 Mbps 换算，避免把测速工具端口瓶颈误判为实际体验。"),
        ("proxy-conflict", "多款代理软件同时运行的端口冲突处理", "多个代理软件冲突怎么办｜端口抢占与浏览器插件排查", "同一时间只保留一款代理客户端接管系统流量；同时检查浏览器扩展（如 SwitchyOmega）是否固定指向旧端口。"),
        ("security-privacy", "假冒客户端识别、隐私保护与消费避坑", "机场与Clash安全避坑｜识别假冒下载站、共享账号与虚假测速风险", "切勿在非官方 GitHub 或非正版 App Store 渠道下载客户端；不轻信未标明时间、工具与局限的“满速榜单”，购买前核对退款条款与年付资金绑定风险。"),
    ]
    for slug, title, seo_title, ans in tr_topics:
        rel = "troubleshooting/index.md" if slug == "index" else f"troubleshooting/{slug}/index.md"
        extra = "\n\n<TroubleshootingAssistant />\n" if slug in ("index", "subscription-failed", "node-timeout", "tun-mode") else ""
        write_md(
            rel,
            {
                "title": title,
                "seoTitle": seo_title,
                "description": ans,
                "categoryLabel": "故障诊断专题",
                "schemaType": "TechArticle",
                "answerFirst": ans,
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
            },
            f"""# {title}

## 分层定位结论

{ans}

## 安全排查与配置保护准则

1. **先备份再操作**：改动配置文件或卸载客户端前，导出已有可连通配置并保存。
2. **禁止泄露敏感凭据**：向他人或社区提问截图时，务必打码隐藏订阅链接中的 token 参数、账号邮箱与真实节点服务器域名。
3. **保留回滚路径**：修改路由器或系统网络配置前，记录原始网关与 DNS 设置。{extra}""",
        )


def generate_airports_plans_tools_resources_pages() -> None:
    # /brands/ directory
    write_md(
        "brands/index.md",
        {
            "title": "34家机场品牌数据库与研究索引",
            "seoTitle": "机场品牌数据库｜34家订阅服务商档案、价格口径与实测证据总览",
            "description": "汇总34家机场品牌研究档案（含光速云等15家重点推荐及19家收录品牌，区分4家历史档案），提供自主筛选排序与真实证据状态查询。",
            "categoryLabel": "机场品牌数据库",
            "schemaType": "CollectionPage",
            "answerFirst": "本站共收录 34 家机场品牌档案，按固定商业展示顺序（光速云第一主推 + 14家重点推荐 + 19家收录，含4家历史档案）统一治理；用户可按实际月付价格或截图证据数主动重排。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        """# 34 家机场品牌数据库与研究索引

<BrandDirectoryExplorer />
""",
    )

    # /airports/ & 6 subtopics
    featured_rows = "\n".join(
        f"| {b['displayOrder']:02d} | [{b['name']}]({b['canonicalUrl']}) | {b['tierLabel']} | {b['researchFocus']} | {b['clientSupportSummary'] or '待核实'} | {b['networkSummary'] or '待核实'} |"
        for b in BRANDS[:15]
    )
    write_md(
        "airports/index.md",
        {
            "title": "综合机场推荐与透明商业披露专栏",
            "seoTitle": "机场推荐｜2026高性价比与Clash兼容机场评测及商业披露",
            "description": "依据项目指定商业顺序与真实资料边界展示15家重点推荐品牌（第一主推光速云），区分商业展示与客观价格及实测证据。",
            "categoryLabel": "综合机场推荐",
            "schemaType": "CollectionPage",
            "answerFirst": "本站机场推荐按商业合作展示位次排列（第一主推为光速云，后接14家重点推荐品牌），且公开披露推广佣金关系；同时提供独立于商业排名的客观预算筛选与品牌横向比较工具。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        f"""# 综合机场推荐专栏（含透明商业披露）

> **商业披露与独立原则：** 以下推荐位次遵循本站商业推荐顺序（光速云为第一主推）；部分页面含推广链接，通过链接注册可能为本站带来佣金。商业推荐顺序不代表实测性能第一名，未测速品牌亦不参与虚假性能排名。

<GuangsuyunPlanCards />

## 15 家重点推荐品牌结构化总览

| 序 | 品牌 | 推荐层级 | 核心研究方向 | 客户端条件 | 线路与协议资料 |
|---:|---|---|---|---|---|
{featured_rows}

## 细分场景选购入口

- [Clash 兼容机场专题](/airports/clash-compatible/) · [性价比机场专题](/airports/value/)
- [高速与 IEPL/IPLC 专线机场](/airports/iplc-iepl/) · [新手订阅服务指南](/airports/beginner/)
- [多设备机场专题](/airports/multi-device/) · [备用与不限时流量机场](/airports/backup/)
""",
    )

    airport_subs = [
        ("clash-compatible", "Clash 兼容机场专题", "筛选资料明确记载提供 Clash / 第三方订阅链接的服务品牌，下单前结合兼容性查询工具复核具体套餐限制。", lambda b: "Clash" in b["clientSupportSummary"] or "第三方" in b["clientSupportSummary"]),
        ("value", "性价比机场研究专题", "关注实际月付金额、年付折算及名义每 GB 成本，提醒区分月度重置流量与 365 天全年总流量。", lambda b: b["archiveStatus"] != "historical" and b["displayOrder"] <= 20),
        ("iplc-iepl", "高速与 IEPL/IPLC 专线机场研究", "整理资料中标明采用 IEPL、IPLC 或企业内网专线的品牌；标称专线与 2.5Gbps 带宽均属品牌资料，不等于全网满速保证。", lambda b: "IEPL" in b["networkSummary"] or "IPLC" in b["networkSummary"] or "专线" in b["networkSummary"]),
        ("beginner", "新手订阅服务指南", "针对首次接触代理工具的用户，说明客户端下载、自研软件与第三方订阅差异以及先月付试用的避坑原则。", lambda b: b["displayOrder"] <= 10),
        ("multi-device", "多设备机场研究专题", "重点区分“不限安装设备数”与“限制同时在线设备数”（如 Roxi 明确限定 3 台或 5 台同时在线），避免多终端使用触发账号限制。", lambda b: "设备" in b["researchFocus"] or "多" in b["researchFocus"] or b["brandId"] in ("guangsuyun", "xingdaomeng", "roxi", "worryfree")),
        ("backup", "备用与不限时流量机场专题", "对比一次性不限时流量包（如光速云 147元 247GB、无忧链接 108元 100GB 等）与低价轻量年付的真实持有成本。", lambda b: any(p["isOneTimeTotal"] for p in PLANS if p["brandId"] == b["brandId"]) and b["archiveStatus"] != "historical"),
    ]
    for slug, title, desc, pred in airport_subs:
        matched = [b for b in BRANDS if pred(b) and b["archiveStatus"] != "historical"]
        m_rows = "\n".join(
            f"| {b['displayOrder']:02d} | [{b['name']}]({b['canonicalUrl']}) | {b['researchFocus']} | {b['clientSupportSummary'] or '待核实'} | {b['limitationsSummary'] or '需核实最新在售'} |"
            for b in matched
        )
        write_md(
            f"airports/{slug}/index.md",
            {
                "title": title,
                "seoTitle": f"{title}｜clash订阅软件",
                "description": desc,
                "categoryLabel": "场景选型专题",
                "schemaType": "CollectionPage",
                "answerFirst": desc,
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
            },
            f"""# {title}

## 符合该研究条件的服务商档案（共 {len(matched)} 家非历史品牌）

| 商业序 | 品牌 | 研究切入点 | 客户端与订阅条件 | 重点注意事项 |
|---:|---|---|---|---|
{m_rows}

## 自主比较与工具入口

- 使用[多品牌横向比较器](/tools/brand-compare/)并排核对参数
- 使用[套餐预算筛选器](/tools/plan-filter/)按实付金额筛选
""",
        )

    # /plans/ & 8 subtopics
    write_md(
        "plans/index.md",
        {
            "title": "机场套餐价格数据库（231条记录统一口径）",
            "seoTitle": "机场套餐价格数据库｜月付、年付折算与一次性流量成本对照",
            "description": "统一维护34家品牌共231条原始价格记录，严格区分实际月付、年付折算月价与一次性总流量，历史档案与缺失流量单独隔离。",
            "categoryLabel": "价格数据库",
            "schemaType": "CollectionPage",
            "answerFirst": "阅读机场套餐表必须坚持三条规则：年付折算月价不等于支持按月购买；一次性流量包的总GB不按月重置；历史档案（4家）与未核实冲突档不混入现行低价榜。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        """# 机场套餐价格数据库

<ObservatoryChartSuite mode="pricing" />

<PlanBudgetFilter />

## 细分周期专题

- [月付套餐数据库](/plans/monthly/) · [年付套餐与折算月价](/plans/yearly/) · [不限时一次性流量包](/plans/onetime/)
- [低价机场边界分析](/plans/budget/) · [大流量套餐对比](/plans/high-traffic/) · [客观套餐价格排行榜](/plans/ranking/)
- [历史价格快照](/plans/price-history/) · [优惠码与适用限制台账](/plans/deals/)
""",
    )

    def render_plan_table(subset: List[Dict[str, Any]]) -> str:
        rows = []
        for p in subset[:80]:
            b = BRAND_BY_ID.get(p["brandId"], {})
            eq = f"¥{p['monthlyEquivalentCny']}/月" if p["monthlyEquivalentCny"] else "—"
            tr = p["trafficRaw"] or "未知"
            nom = f"¥{p['nominalCostPerGb']}/GB" if p["nominalCostPerGb"] else "未知"
            rows.append(f"| [{p['brandName']}]({b.get('canonicalUrl', '/brands/')}) | {p['name']} | {p['billingCycleRaw']} | ¥{p['priceCny']} | {eq} | {tr} ({p['resetCycleRaw']}) | {nom} |")
        return "| 品牌 | 套餐名称 | 周期 | 实付金额 | 年付折算/月 | 流量口径 | 名义每GB |\n|---|---|---|---:|---:|---|---:|\n" + "\n".join(rows)

    active_plans = [p for p in PLANS if p["dataStatus"] != "historical" and BRAND_BY_ID.get(p["brandId"], {}).get("archiveStatus") != "historical" and not (p["brandId"] == "guangsuyun" and p.get("inLatestSpecial") is False)]
    hist_plans = [p for p in PLANS if p["dataStatus"] == "historical" or BRAND_BY_ID.get(p["brandId"], {}).get("archiveStatus") == "historical"]

    plan_subs = [
        ("monthly", "月付套餐对比表", sorted([p for p in active_plans if p["billingCycle"] == "monthly"], key=lambda x: x["priceCny"]), "按单月实际支付金额升序排列，适合新手首月验证本地网络与客户端兼容性。"),
        ("yearly", "年付套餐与折算月价对比", sorted([p for p in active_plans if p["billingCycle"] == "yearly"], key=lambda x: x["priceCny"]), "年付须一次性支付全年总价；请特别区分“每月重置流量”与“365天全年总流量”（如小明 Cloud）。"),
        ("onetime", "不限时与一次性流量套餐专题", sorted([p for p in active_plans if p["isOneTimeTotal"]], key=lambda x: x["priceCny"]), "一次性流量包适合备用链路与低频出差用户；“不过期”指流量不按月清零，不代表永久运营保证。"),
        ("budget", "低价机场与低预算套餐研究", sorted([p for p in active_plans if p["priceCny"] <= 20 and p["billingCycle"] == "monthly"], key=lambda x: x["priceCny"]), "梳理单月 20 元以内套餐，购买前务必核实是否支持第三方订阅、节点倍率与是否有最低流量保障。"),
        ("high-traffic", "大流量机场套餐研究 (300GB+)", sorted([p for p in active_plans if (p["trafficGb"] or 0) >= 300], key=lambda x: x["priceCny"]), "汇总月度或总量在 300GB 以上的套餐，注意区分 4K 视频高频消耗与多设备共享场景。"),
        ("ranking", "客观套餐价格排行榜（按实际付款升序）", sorted([p for p in active_plans if p["trafficGb"] is not None], key=lambda x: x["priceCny"]), "仅纳入非历史档案且具备明确流量与周期的活跃记录；本榜单纯按客观标价金额升序排列，与商业推荐位置无关。"),
        ("price-history", "历史价格档案与多周期快照", hist_plans, "集中存档宇宙云、灵动云、浪网、边缘节点以及 Firefly 2026-08-09 历史多周期价格，供研究参考，不代表现行在售报价。"),
    ]
    for slug, title, subset, desc in plan_subs:
        extra = "\n\n<OneTimeDurationCalculator />\n" if slug == "onetime" else ""
        write_md(
            f"plans/{slug}/index.md",
            {
                "title": title,
                "seoTitle": f"{title}｜clash订阅软件",
                "description": desc,
                "categoryLabel": "套餐价格研究",
                "schemaType": "CollectionPage",
                "answerFirst": desc,
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
            },
            f"""# {title}

## 统一数据底座价格对照表（共 {len(subset)} 档）

{render_plan_table(subset)}{extra}""",
        )

    # /plans/deals/
    deal_rows = "\n".join(
        f"| {b['displayOrder']:02d} | [{b['name']}]({b['canonicalUrl']}) | `{b['couponCode'] or '未提供'}` | {b['offerSummary']} |"
        for b in BRANDS if b["couponCode"]
    )
    write_md(
        "plans/deals/index.md",
        {
            "title": "机场优惠码与活动规则核查台账",
            "seoTitle": "机场优惠码汇总｜适用套餐限制与历史折扣核查",
            "description": "汇总资料记录的品牌新人优惠码及明确限制条件（如光速云 AMM 不适用于轻量版与147永久版），禁止擅自套用全部套餐。",
            "categoryLabel": "优惠活动核查",
            "schemaType": "CollectionPage",
            "answerFirst": "优惠码通常附带适用周期或新人首单限制（例如光速云 AMM 不可用于 99 元轻量版与 147 元一次性版，Firefly 优惠码不适用于年付版），下单结算前请以官方页面显示折扣为准。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        f"""# 机场优惠码与活动适用条件台账

| 序 | 品牌 | 资料记载优惠码 | 原始说明与限制条件 |
|---:|---|---|---|
{deal_rows}
""",
    )

    # /tools/ & 10 interactive tools
    tools_meta = [
        ("index", "交互式决策工具工作台总览", "选择工具中心｜10项客户端选型、兼容查询、预算与诊断工具", "本站共建设 10 项真实可运行的消费决策与技术诊断工具，所有计算均基于公开公式与用户自主输入，不收集任何私人订阅链接或账户凭据。", ""),
        ("client-selector", "客户端选型工作台", "代理客户端选型工具｜按平台/内核/订阅格式筛选28款软件", "根据目标设备操作系统、底层内核与收费方式确定性筛选 28 款代理客户端。", "<ClientSelectorWorkbench />"),
        ("compatibility", "订阅兼容性查询工作台", "Clash订阅兼容性查询｜34家机场与28款客户端支持核对", "选择机场品牌与客户端，立即查看已知兼容性结论、条件限制及冲突提醒。", "<SubscriptionCompatibilityLookup />"),
        ("software-cost", "软件费用与服务费比较器", "软件费用计算器｜拆分客户端买断费与机场月费预算", "清晰区分软件一次性授权/订阅费与机场服务流量费，避免购买付费 App 后误以为自带节点。", "<SoftwareCostComparator />"),
        ("brand-compare", "机场品牌横向比较器", "机场品牌对比工具｜多品牌套餐、线路与证据并排比较", "最多同时选择 4 家机场品牌，按套餐、客户端政策、线路资料与实测截图覆盖率并排比较。", "<BrandComparatorTool />"),
        ("plan-filter", "套餐预算与流量筛选器", "机场套餐预算筛选器｜按月付/年付/一次性与实付上限筛选", "按实际付款预算、最低流量与是否要求 Clash 第三方订阅进行筛选排序。", "<PlanBudgetFilter />"),
        ("traffic-calculator", "月度流量需求计算器", "机场流量计算器｜按视频画质、日常使用与倍率估算月用量", "输入每日浏览与流媒体时长、视频分辨率与节点倍率，估算合理的月度流量套餐额度。", "<TrafficCalculator />"),
        ("onetime-calculator", "一次性流量使用周期计算器", "不限时流量可用多久｜一次性流量包月均消耗周期计算器", "根据剩余总流量、预计月耗与节点倍率估算可用月数；结果仅反映额度计算，不代表运营年限保证。", "<OneTimeDurationCalculator />"),
        ("diagnostics", "网络故障分层诊断助手", "Clash网络故障诊断助手｜订阅失败/超时/TUN冲突自检", "依据故障现象、系统平台与代理接管模式提供安全的分步排查路径与配置备份提醒。", "<TroubleshootingAssistant />"),
        ("evidence-coverage", "事实证据完整度查询", "机场事实证据覆盖查询｜区分原始截图、历史档案与待核实字段", "透明展示 34 家品牌的已知字段、原始测试截图与冲突数量；覆盖度不等于服务质量评分。", "<EvidenceCoverageExplorer />"),
        ("short-drama-cost", "AI短剧制作成本估算计算器", "AI短剧制作成本计算器｜集数、生成秒数、返工系数与会员分摊", "依据用户输入参数透明估算 AI 短剧与漫剧的生成消耗与整体预算，区分估算模型与实际账单。", "<ShortDramaCostCalculator />"),
    ]
    for slug, title, seo_title, ans, comp in tools_meta:
        rel = "tools/index.md" if slug == "index" else f"tools/{slug}/index.md"
        extra_links = ""
        if slug == "index":
            extra_links = (
                "\n\n## 全部 10 项实用工具直达\n\n"
                "1. [客户端选型工作台](/tools/client-selector/)\n"
                "2. [订阅兼容性查询](/tools/compatibility/)\n"
                "3. [软件费用比较器](/tools/software-cost/)\n"
                "4. [机场品牌比较器](/tools/brand-compare/)\n"
                "5. [套餐预算筛选器](/tools/plan-filter/)\n"
                "6. [流量需求计算器](/tools/traffic-calculator/)\n"
                "7. [一次性流量使用周期计算器](/tools/onetime-calculator/)\n"
                "8. [网络故障诊断助手](/tools/diagnostics/)\n"
                "9. [事实证据完整度查询](/tools/evidence-coverage/)\n"
                "10. [AI短剧制作成本计算器](/tools/short-drama-cost/)\n"
            )
        write_md(
            rel,
            {
                "title": title,
                "seoTitle": seo_title,
                "description": ans,
                "categoryLabel": "交互工具工作台",
                "schemaType": "WebApplication" if slug != "index" else "CollectionPage",
                "answerFirst": ans,
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
            },
            f"# {title}\n\n{comp}{extra_links}",
        )

    # /resources/ & /ai/short-drama/ & priority AI tool archives
    write_md(
        "resources/index.md",
        {
            "title": "实用资源、AI工具与免费软件扩展中心",
            "seoTitle": "实用资源中心｜45款AI工具、48份免费资源与AI短剧专题",
            "description": "整合45款AI工具使用条件、48份合法免费网络/SEO/建站/开源资源，以及独立的AI短剧与AI漫剧制作专题。",
            "categoryLabel": "扩展实用资源",
            "schemaType": "CollectionPage",
            "answerFirst": "实用资源栏目服务于主站用户的开发、办公与网络检测延伸需求，所有资源均核对合法入口与许可边界，不提供盗版软件、破解资源或强行绑定机场购买。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        """# 实用资源与扩展知识中心

## 专栏模块入口

- [AI 工具大全与使用条件研究（45款）](/resources/ai-tools/)
- [免费资源与合法开源工具目录（48份）](/resources/free/)
- [AI 与流媒体使用条件与地区政策边界](/resources/ai-streaming-conditions/)
- [AI 办公知识与工作流](/resources/ai-office/)
- [静态建站与开发工具指南](/resources/dev-tools/)
- [合法网络检测与测速资源](/resources/network-testing/)
- [AI 短剧与 AI 漫剧制作独立支柱页（40款工具去重映射）](/ai/short-drama/)
""",
    )

    write_md(
        "resources/ai-tools/index.md",
        {
            "title": "AI 工具大全与使用条件数据库（45款）",
            "seoTitle": "AI工具大全｜45款对话/编程/图像/视频/本地AI使用条件库",
            "description": "汇总45款主流AI工具档案，明确区分产品、底层模型与API，记录官方入口与地区/账户限制，不虚构版本价格或解锁保证。",
            "categoryLabel": "AI工具知识库",
            "schemaType": "CollectionPage",
            "answerFirst": "AI 工具的可用性受官方服务地区、账户资格、年龄、组织策略与支付方式共同约束；代理网络连通性不能改变或绕过平台账户本身的合规条件。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        """# AI 工具大全与使用条件数据库（45款）

<AiToolsExplorer />

## 重点工具深度档案入口

- [ChatGPT](/ai/tools/chatgpt/) · [Claude](/ai/tools/claude/) · [Gemini](/ai/tools/gemini/) · [DeepSeek](/ai/tools/deepseek/) · [Kimi](/ai/tools/kimi/)
- [Google Antigravity](/ai/tools/antigravity/) · [OpenAI Codex](/ai/tools/codex/) · [Runway](/ai/tools/runway/) · [可灵AI](/ai/tools/kling-ai/) · [即梦AI](/ai/tools/jimeng/)
""",
    )

    write_md(
        "resources/free/index.md",
        {
            "title": "免费资源与合法开源工具目录（48份）",
            "seoTitle": "免费资源分享大全｜网络检测、SEO站长、建站开发与开源软件",
            "description": "收录8大类48份合法免费资源与开源软件档案，明确区分开源协议、免费公共服务与免费基础额度，严禁盗版与破解。",
            "categoryLabel": "免费资源目录",
            "schemaType": "CollectionPage",
            "answerFirst": "“免费”不等于“可无限制商用”或“永久免费”。本站将 48 份资源明确区分为开源软件、免费公共服务、免费基础计划与免费额度，并逐项标明官方合法入口。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        """# 免费资源与合法开源工具目录（48份）

<FreeResourcesExplorer />
""",
    )

    for rslug, rtitle, rdesc, filter_cats in [
        ("ai-office", "AI 办公知识与生产力应用研究", "梳理对话助手、文档处理、演示文稿生成与翻译工具的合法使用边界，区分免费版额度、团队席位与数据处理隐私政策。", ["对话助手", "办公翻译"]),
        ("dev-tools", "静态建站与开发工具资源", "汇总 GitHub、Cloudflare Pages、Astro、VitePress 与 Pagefind 等零成本部署与静态全文检索基础设施指南。", ["编程开发", "本地与自动化"]),
        ("network-testing", "合法免费网络测速与诊断资源", "介绍 Cloudflare Speed Test、FAST.com、Google Public DNS 与 RIPEstat 等合法网络检测工具的正确测试口径与局限。", ["搜索研究"]),
    ]:
        matched_fr = [r for r in FREE_RES if ("开发" in r["category"] or "网络" in r["category"] or "SEO" in r["category"])]
        fr_list = "\n".join(f"- **{r['name']}**（{r['category']} · {r['freeType']}）：{r['answerFirst']} — [官方入口]({r['officialUrl']})" for r in matched_fr[:12])
        write_md(
            f"resources/{rslug}/index.md",
            {
                "title": rtitle,
                "seoTitle": f"{rtitle}｜clash订阅软件",
                "description": rdesc,
                "categoryLabel": "实用资源专题",
                "schemaType": "TechArticle",
                "answerFirst": rdesc,
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
            },
            f"""# {rtitle}

## 相关工具与资源线索

{fr_list}

更多条目可前往 [48份免费资源完整目录](/resources/free/) 或 [45款AI工具库](/resources/ai-tools/) 检索。
""",
        )

    write_md(
        "resources/ai-streaming-conditions/index.md",
        {
            "title": "AI 与流媒体使用条件及平台合规边界",
            "seoTitle": "AI与流媒体使用条件｜ChatGPT/Claude/Gemini支持地区与HTTP错误排查",
            "description": "说明OpenAI、Anthropic与Google官方支持地区政策，区分HTTP 401/403/429错误码成因，不保证任何网络服务改变账户资格。",
            "categoryLabel": "应用条件研究",
            "schemaType": "TechArticle",
            "answerFirst": "访问 ChatGPT、Claude 或 Gemini 遇到拦截，不能全部归因于代理节点：HTTP 401 属于认证问题、403 多为地区或权限风控、429 属于请求限额、5xx 为服务端异常。官方支持地区与账户资格均独立于代理网络。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        """# AI 与流媒体使用条件及平台合规边界

## 常见错误状态码区分（避免盲目归因于节点）

| HTTP 状态码 | 官方常见含义 | 优先核查方向 |
|---|---|---|
| `401 Unauthorized` | 登录凭证或 API Key 无效 | 检查账户登录状态、密钥权限与请求头 |
| `403 Forbidden` | 权限不足或地区/组织策略受限 | 核对官方支持国家与地区列表、账户风控状态 |
| `429 Too Many Requests` | 触发速率限制或免费额度耗尽 | 查看账号配额重置时间与并发频率 |
| `500 / 502 / 503` | 上游服务临时异常 | 查阅平台官方 Status 状态页 |

## 官方公开地区政策参考入口

- [OpenAI 支持的国家与地区说明](https://help.openai.com/en/articles/7947663-chatgpt-and-openai-api-supported-countries-and-territories)
- [Anthropic (Claude) 支持地区法律条款](https://www.anthropic.com/legal/supported-regions)
- [Google Gemini 应用支持地区帮助页](https://support.google.com/gemini/answer/13575153)
""",
    )

    # /ai/short-drama/ pillar page
    sd_faq = [
        {"question": "即梦AI 与 Seedance 是同一个产品吗？", "answer": "不是同一实体。即梦AI 是创作工作室平台，而 Seedance 是视频生成模型系列；具体接入版本、积分扣费与商用权限需按官方说明分别核对。"},
        {"question": "Google Flow 与 Veo 有什么区别？", "answer": "Google Flow 是视频创作工作室环境，Veo 是关联的底层视频生成模型系列；实际可用模型与配额受所在账户与支持地区约束。"},
        {"question": "制作一分钟 AI 短剧只需要按一分钟计费生成吗？", "answer": "通常不是。最终成片时长与实际计费生成总量并不相等，废片抽卡、动作重试、镜头前后冗余以及剪辑裁剪都会显著放大总生成秒数。"},
        {"question": "AI 生成的短剧画面一定自动具备完整商用版权吗？", "answer": "不一定。输出商用权利取决于适用法律、人类创作贡献、具体平台服务条款（免费额度与付费档往往不同）以及输入参考素材（小说改编、肖像、声音）的原始授权。"},
    ]
    write_md(
        "ai/short-drama/index.md",
        {
            "title": "AI短剧与AI漫剧制作专题：工作流、40款去重工具与成本预算",
            "seoTitle": "AI短剧与AI漫剧制作指南｜工作流、工具数据库、角色一致性与成本计算",
            "description": "整合40款AI短剧与漫剧制作工具（完成跨库去重），系统讲解六大制作环节、14步实操工作流、角色一致性检查、版权合规与交互式预算计算工具。",
            "categoryLabel": "AI短剧与漫剧专题",
            "schemaType": "TechArticle",
            "answerFirst": "AI短剧与AI漫剧不是“一键生成整部剧”，而是由剧本策划、角色与场景资产、分镜预演、单镜头视频生成、配音音效、后期剪辑及权利审核组成的工程化链路。新手应先通过 30—60 秒原创样片验证成本与角色连续性，再决定是否扩产。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
            "faq": sd_faq,
        },
        f"""# AI 短剧与 AI 漫剧制作专题：全流程工作流、工具数据库与成本治理

## 一、核心概念辨析（先分清形态与产品边界）

- **AI 短剧 vs AI 漫剧**：AI 短剧侧重真人影视感或混合短篇叙事；AI 漫剧则以漫画、插画或动画视觉构建连续故事（可采用动态分镜或全动画，不必等同）。
- **平台 vs 模型严格区分**：[即梦AI](/ai/tools/jimeng/) 是创作工作室，**Seedance** 是视频生成模型；**Google Flow** 是工作室入口，**Veo** 是视频模型；**剪映** 与 **CapCut** 属不同版本发行体系，不可混为一谈。

## 二、40 款制作工具数据库（已完成跨库去重）

<ShortDramaToolsExplorer />

## 三、从零制作 30 秒原创样片的 14 步标准工作流

1. **立项与权利界定** → 2. **故事梗概与冲突大纲** → 3. **分场剧本（固定角色称谓）** → 4. **角色设定卡（三视图/服装/音色授权）** → 5. **场景空间资产卡** → 6. **镜头级分镜表** → 7. **静态分镜 + 临时对白动态预演**（先验证节奏再花积分生成视频） → 8. **关键镜头分批视频生成与日志记录** → 9. **角色与道具一致性复核** → 10. **授权配音与口型校对** → 11. **独立音轨混音** → 12. **后期调色、字幕与 AI 合成标识** → 13. **平台合规交付** → 14. **有效镜头率与成本复盘**。

> **原创示范分镜结构（《最后一班灯》，仅作结构演示，非实际已成片案例）：** SH01 远景5秒（黄昏书店关灯） → SH02 中景5秒（林禾清点书架） → SH03 特写4秒（书签从书中落下） → SH04 近景6秒（发现手绘图案） → SH05 中景5秒（望向门口拿外套） → SH06 特写5秒（门铃响起画面切黑）。

## 四、角色一致性与常见生成故障排查

- **角色漂移/换脸**：核对参考图清晰度、固定人物关键服饰道具描述，并拆短单个镜头动作复杂度（单纯复用随机种子不能保证跨镜头一致）。
- **版权与肖像/声音红线**：禁止未经授权改编受保护小说、搬运影视片段或克隆真人声音与肖像；按实际发行平台政策保留显式 AI 合成标识。

## 五、AI 短剧制作预算计算工具

<ShortDramaCostCalculator />

{render_faq_section(sd_faq)}""",
    )

    # Priority 10 AI Tool Detail Pages (reused by both AI tools & Short Drama!)
    priority_ai_slugs = {"chatgpt", "claude", "gemini", "deepseek", "kimi", "antigravity", "codex", "runway", "kling-ai", "jimeng"}
    for t in AI_TOOLS:
        if t["slug"] not in priority_ai_slugs:
            continue
        sd_match = next((s for s in SD_TOOLS if s.get("existingAiEntityId") == t["toolId"]), None)
        sd_sec = ""
        if sd_match:
            sd_sec = (
                f"\n## AI 短剧与漫剧垂直应用场景（跨库复用同一主实体）\n\n"
                f"- **所属制作环节：** {sd_match['category']}（{sd_match['productType']}）\n"
                f"- **垂直定位：** {sd_match['corePositioning']}\n"
                f"- **可复现验证任务：** {sd_match['testTask']}\n"
                f"- **返回短剧专题：** [AI 短剧与漫剧制作专题](/ai/short-drama/)\n"
            )
        write_md(
            f"ai/tools/{t['slug']}/index.md",
            {
                "title": f"{t['name']}使用指南与条件说明",
                "seoTitle": t["seo"]["title"],
                "h1": t["seo"]["h1"],
                "description": t["seo"]["description"],
                "categoryLabel": "AI工具档案",
                "dataStatus": t["sourceStatus"],
                "schemaType": "TechArticle",
                "answerFirst": t["answerFirst"],
                "datePublished": "2026-12-16",
                "dateModified": "2026-12-16",
                "faq": t["qa"],
            },
            f"""# {t['seo']['h1']}

## 基础资料与合规条件

| 字段 | 核验记录 |
|---|---|
| **工具实体 ID** | `{t['toolId']}` |
| **所属分类** | {t['category']} |
| **提供方** | {t['provider']} |
| **官方入口** | [{t['officialUrl']}]({t['officialUrl']}) |
| **资料核验状态** | {t['statusRaw']}（整理日期：{t['checkedAt']}） |
| **对比参考对象** | {t['compareWith'] or '无'} |

## 核心研究任务与使用限制

- **建议评估任务：** {t['researchTask']}
- **使用边界与限制：** {t['limitations']}
- **网络与合规说明：** 账户资格、支持地区、API 计费与网页会员相互独立；本站不提供绕过平台地区限制的操作方法，亦不强制绑定机场购买。
{sd_sec}
{render_faq_section(t['qa'])}""",
        )


    # Parent directory indexes for breadcrumb continuity (/clients/, /ai/, /ai/tools/)
    client_links = "\n".join(f"- [{c['name']}]({c['canonicalUrl']}) — {c['platformsRaw']} ({' / '.join(c['cores'])})" for c in CLIENTS)
    write_md(
        "clients/index.md",
        {
            "title": "28款代理客户端档案索引",
            "seoTitle": "客户端档案总览｜Clash Verge Rev、v2rayN、Shadowrocket等28款软件",
            "description": "汇总全站28款跨平台代理客户端档案页，含官方仓库与商店入口、底层内核、支持协议与安装前核验清单。",
            "categoryLabel": "客户端档案目录",
            "schemaType": "CollectionPage",
            "answerFirst": "本目录汇总 28 款独立代理客户端档案；如需按平台、内核与订阅格式筛选，请使用客户端选型工作台。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        f"# 28 款代理客户端档案总览\n\n<ClientSelectorWorkbench />\n\n## 全客户端直达列表\n\n{client_links}\n",
    )

    write_md(
        "ai/index.md",
        {
            "title": "AI工具与AI短剧专题导航",
            "seoTitle": "AI专题中心｜45款AI工具库、使用条件与AI短剧制作指南",
            "description": "AI工具应用、支持地区与账户条件、以及AI短剧与AI漫剧制作专题总入口。",
            "categoryLabel": "AI扩展专题",
            "schemaType": "CollectionPage",
            "answerFirst": "本栏目整合通用 AI 工具应用条件（45款）与 AI 短剧及漫剧制作全流程（40款去重工具），不强行绑定机场订阅购买。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        """# AI 工具与 AI 短剧专题导航

- [AI 工具大全与使用条件数据库（45款）](/resources/ai-tools/)
- [AI 工具重点深度档案（10款）](/ai/tools/)
- [AI 与流媒体支持地区及 HTTP 错误排查](/resources/ai-streaming-conditions/)
- [AI 短剧与 AI 漫剧制作独立支柱页（40款工具去重 + 预算计算）](/ai/short-drama/)
""",
    )

    ai_priority_links = "\n".join(
        f"- [{t['name']}]({t['canonicalUrl']}) — {t['category']} ({t['provider']})"
        for t in AI_TOOLS if t["slug"] in priority_ai_slugs
    )
    write_md(
        "ai/tools/index.md",
        {
            "title": "重点 AI 工具深度档案目录",
            "seoTitle": "重点AI工具档案｜ChatGPT、Claude、Gemini、Codex、Runway、可灵、即梦",
            "description": "展示已完成独立建档的10款高关注AI工具使用指南，并与AI短剧专题复用统一实体ID。",
            "categoryLabel": "AI工具目录",
            "schemaType": "CollectionPage",
            "answerFirst": "以下 10 款重点 AI 工具档案已完成独立建档并与 AI 短剧制作流程复用统一主实体；其余 35 款工具可在 AI 工具数据库检索。",
            "datePublished": "2026-12-16",
            "dateModified": "2026-12-16",
        },
        f"# 重点 AI 工具深度档案\n\n{ai_priority_links}\n\n查看全部 45 款工具与地区政策：前往 [AI 工具大全数据库](/resources/ai-tools/)。\n",
    )


def main() -> None:
    generate_brand_pages()
    generate_client_pages()
    generate_software_hub_pages()
    generate_subscription_knowledge_troubleshooting_pages()
    generate_airports_plans_tools_resources_pages()

    md_files = list(DOCS.rglob("*.md"))
    print(f"Total Markdown pages in docs/: {len(md_files)}")


if __name__ == "__main__":
    main()
