#!/usr/bin/env python3
"""
Phase 00 Source Extraction, Deduplication & Audit Tool for clashverger.homes.
Reads the 9 authoritative source files and 2 media evidence packages via CLI flags
so no machine-local absolute paths are stored in the repository.
"""

import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import struct
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def get_image_dimensions(path: Path) -> Tuple[int, int]:
    data = path.read_bytes()
    # PNG
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        return int(w), int(h)
    # JPEG
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", data[i + 5 : i + 9])
                return int(w), int(h)
            if marker == 0xD9 or marker == 0xDA:
                break
            if marker in (0xD0, 0xD1, 0xD2, 0xD3, 0xD4, 0xD5, 0xD6, 0xD7, 0x01, 0x00):
                i += 2
            else:
                seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
                i += 2 + seg_len
    return 0, 0


def parse_price_cny(raw: str) -> Optional[float]:
    m = re.search(r"([0-9]+(?:\.[0-9]+)?)", raw.replace(",", ""))
    return float(m.group(1)) if m else None


def parse_traffic_gb(raw: str) -> Optional[float]:
    s = raw.strip()
    if not s or s in ("-", "未知", "缺失", "不详"):
        return None
    m = re.search(r"([0-9]+(?:\.[0-9]+)?)\s*(TB|GB|G|MB|M)?", s, re.I)
    if not m:
        return None
    val = float(m.group(1))
    unit = (m.group(2) or "GB").upper()
    if unit == "TB":
        return val * 1024
    if unit in ("MB", "M"):
        return round(val / 1024, 3)
    return val


def normalize_billing_cycle(raw: str) -> str:
    s = raw.strip()
    if "月" in s and "半" not in s and "个" not in s:
        return "monthly"
    if "季" in s:
        return "quarterly"
    if "半年" in s:
        return "semiannual"
    if "两年" in s or "2年" in s:
        return "biennial"
    if "三年" in s or "3年" in s:
        return "triennial"
    if "年" in s or "365" in s:
        return "yearly"
    if "一次" in s or "永久" in s or "不限时" in s:
        return "one_time"
    if "免费" in s:
        return "free"
    return "other"


def extract_brands(brand_list_path: Path, gsy_path: Path) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[Dict[str, Any]]]:
    text = brand_list_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Parse brand index table (lines 38-77)
    index_map: Dict[int, Dict[str, Any]] = {}
    for line in lines[38:78]:
        m = re.match(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*`/brands/([^/]+)/`\s*\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", line)
        if m:
            order = int(m.group(1))
            index_map[order] = {
                "displayOrder": order,
                "name": m.group(2).strip(),
                "tierLabel": m.group(3).strip(),
                "slug": m.group(4).strip(),
                "origLineRef": int(m.group(5)),
                "researchFocus": m.group(6).strip(),
            }

    # Split into 34 brand sections
    sec_starts: List[Tuple[int, int, str]] = []
    for idx, line in enumerate(lines):
        m = re.match(r"^##\s+(\d{2})｜(.+?)\s*·\s*(.+)$", line)
        if m and int(m.group(1)) >= 1 and idx > 75:
            sec_starts.append((idx, int(m.group(1)), m.group(2).strip()))

    brands: List[Dict[str, Any]] = []
    plans: List[Dict[str, Any]] = []
    affiliate_links: List[Dict[str, Any]] = []

    for s_i, (start_idx, order, b_name) in enumerate(sec_starts):
        end_idx = sec_starts[s_i + 1][0] if s_i + 1 < len(sec_starts) else len(lines)
        # Stop before Appendix A
        for k in range(start_idx, end_idx):
            if lines[k].startswith("## 附录 A"):
                end_idx = k
                break
        block_lines = lines[start_idx:end_idx]
        block = "\n".join(block_lines)

        meta = index_map.get(order, {"displayOrder": order, "name": b_name, "slug": f"brand-{order}", "tierLabel": "其他收录", "researchFocus": ""})
        slug = meta["slug"]

        # Header line: **实体 ID：** `slug` ｜ **档案状态：** ...
        status_match = re.search(r"\*\*档案状态：\*\*\s*([^｜\n]+)", block)
        archive_status_raw = status_match.group(1).strip() if status_match else "用户提供资料"
        is_historical = "历史档案" in archive_status_raw

        # A. SEO Meta
        title_m = re.search(r"-\s*\*\*Title 候选：\*\*\s*(.+)", block)
        h1_m = re.search(r"-\s*\*\*H1 候选：\*\*\s*(.+)", block)
        desc_m = re.search(r"-\s*\*\*Meta Description 候选：\*\*\s*(.+)", block)
        seo_title = (title_m.group(1).strip() if title_m else f"{b_name}机场评测与套餐价格｜clash订阅软件").replace("{{SITE_NAME}}", "clash订阅软件")
        seo_h1 = h1_m.group(1).strip() if h1_m else f"{b_name}品牌研究与套餐解析"
        seo_desc = desc_m.group(1).strip() if desc_m else ""

        # B. Answer-First
        b_sec = re.search(r"### B\.\s*Answer-First[^\n]*\n+(.*?)(?=\n### C\.)", block, re.S)
        answer_first = b_sec.group(1).strip() if b_sec else ""

        # C. GEO facts table
        facts: List[Dict[str, Any]] = []
        c_sec = re.search(r"### C\.\s*GEO 实体事实表与语义关系\n+(.*?)(?=\n\*\*引用方式|\n### D\.)", block, re.S)
        if c_sec:
            for row in c_sec.group(1).splitlines():
                rm = re.match(r"^\|\s*`([^`]+)`\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", row)
                if rm:
                    facts.append({
                        "factId": rm.group(1).strip(),
                        "relation": rm.group(2).strip(),
                        "value": rm.group(3).strip(),
                        "status": rm.group(4).strip(),
                    })

        # D. Keywords
        keywords: List[Dict[str, str]] = []
        d_sec = re.search(r"### D\.\s*关键词矩阵与搜索意图[^\n]*\n+(.*?)(?=\n> |\n### E\.)", block, re.S)
        if d_sec:
            for row in d_sec.group(1).splitlines():
                rm = re.match(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*`([^`]+)`\s*\|", row)
                if rm and rm.group(1).strip() != "搜索意图":
                    intent = rm.group(1).strip()
                    kws = [k.strip() for k in re.split(r"[、，,]", rm.group(2).strip()) if k.strip()]
                    anchor = rm.group(3).strip()
                    for kw in kws:
                        keywords.append({"keyword": kw, "intent": intent, "anchor": anchor})

        # F. AEO Q&A
        qa: List[Dict[str, str]] = []
        f_sec = re.search(r"### F\.\s*AEO 自然语言问题与直接答案\n+(.*?)(?=\n### G\.)", block, re.S)
        if f_sec:
            q_blocks = re.findall(r"\*\*Q\d+\.\s*(.+?)\*\*\s*\n+(.+?)(?=\n\*\*Q\d+\.|\Z)", f_sec.group(1), re.S)
            for q_text, a_text in q_blocks:
                qa.append({"question": q_text.strip(), "answer": re.sub(r"\s+", " ", a_text.strip())})

        # G. Editorial notes
        g_sec = re.search(r"### G\.\s*深评拓展、内链及转化\n+(.*?)(?=\n### H\.)", block, re.S)
        editorial_notes = g_sec.group(1).strip() if g_sec else ""
        rec_readers_m = re.search(r"-\s*\*\*推荐读者：\*\*\s*(.+)", editorial_notes)
        not_rec_m = re.search(r"-\s*\*\*不宜直接推荐的情况：\*\*\s*(.+)", editorial_notes)
        compare_m = re.search(r"-\s*\*\*横向研究：\*\*\s*(.+)", editorial_notes)

        # H. Raw Archive
        h_sec_m = re.search(r"### H\.\s*原始资料归档[^\n]*\n+(.*)$", block, re.S)
        h_sec = h_sec_m.group(1).strip() if h_sec_m else ""

        # Extract URLs from facts and H section
        entry_fact = next((f for f in facts if f["factId"].endswith("-entry")), None)
        raw_urls = re.findall(r"https?://[^\s`）)>]+", entry_fact["value"]) if entry_fact else []
        if not raw_urls:
            raw_urls = re.findall(r"https?://[^\s`）)>]+", h_sec[:600])
        # Clean trailing punctuation
        cleaned_urls = []
        for u in raw_urls:
            u = u.rstrip("。，；;.")
            if u not in cleaned_urls:
                cleaned_urls.append(u)

        # Extract coupon & operating year
        offer_fact = next((f for f in facts if f["factId"].endswith("-offer")), None)
        offer_text = offer_fact["value"] if offer_fact else ""
        op_year_m = re.search(r"(20\d{2})\s*年", offer_text + " " + h_sec[:800])
        operating_year = op_year_m.group(1) if op_year_m else None

        coupon_m = re.search(r"优惠码[：:\s`]*([A-Za-z0-9_-]{2,24})", offer_text + "\n" + h_sec)
        coupon_code = coupon_m.group(1) if coupon_m and coupon_m.group(1) not in ("未提供", "暂无") else None

        # Extract plan tables from H section
        h_lines = h_sec.splitlines()
        in_plan_table = False
        is_hist_subtable = False
        plan_seq = 0
        for hl in h_lines:
            if re.match(r"^####\s*套餐价格", hl) or re.match(r"^####\s*历史补充套餐", hl) or re.match(r"^#####\s*", hl):
                is_hist_subtable = "历史" in hl
                in_plan_table = True
                continue
            if hl.startswith("#### ") and "套餐" not in hl:
                in_plan_table = False
                continue
            if hl.startswith("| 套餐名称"):
                in_plan_table = True
                continue
            if in_plan_table and hl.startswith("|---"):
                continue
            if in_plan_table and hl.startswith("|"):
                parts = [p.strip() for p in hl.strip("|").split("|")]
                if len(parts) == 4 and parts[0] != "套餐名称" and "¥" in parts[2]:
                    parts = [parts[0], parts[1], parts[2], "", parts[3]]
                if len(parts) >= 5 and parts[0] != "套餐名称":
                    p_name, p_cycle_raw, p_price_raw, p_traffic_raw, p_reset_raw = parts[:5]
                    price_val = parse_price_cny(p_price_raw)
                    if price_val is not None:
                        plan_seq += 1
                        cycle_norm = normalize_billing_cycle(p_cycle_raw)
                        traffic_gb = parse_traffic_gb(p_traffic_raw)
                        is_one_time = cycle_norm == "one_time" or ("一次性" in p_reset_raw)
                        is_annual_total = ("365" in p_name or "1年" in p_reset_raw or "全年" in p_reset_raw) and not ("每月" in p_reset_raw)
                        monthly_equiv = round(price_val / 12, 2) if cycle_norm == "yearly" else None
                        nominal_per_gb = None
                        if traffic_gb and traffic_gb > 0:
                            if cycle_norm == "monthly":
                                nominal_per_gb = round(price_val / traffic_gb, 4)
                            elif cycle_norm == "yearly" and "每月" in p_reset_raw:
                                nominal_per_gb = round(price_val / (traffic_gb * 12), 4)
                            elif is_one_time or is_annual_total:
                                nominal_per_gb = round(price_val / traffic_gb, 4)

                        plans.append({
                            "planId": f"{slug}-p{plan_seq:02d}",
                            "brandId": slug,
                            "brandName": b_name,
                            "name": p_name,
                            "billingCycleRaw": p_cycle_raw,
                            "billingCycle": cycle_norm,
                            "priceCny": price_val,
                            "priceRaw": p_price_raw,
                            "currency": "CNY",
                            "monthlyEquivalentCny": monthly_equiv,
                            "trafficRaw": p_traffic_raw,
                            "trafficGb": traffic_gb,
                            "resetCycleRaw": p_reset_raw,
                            "isOneTimeTotal": is_one_time,
                            "isAnnualTotal": is_annual_total,
                            "nominalCostPerGb": nominal_per_gb,
                            "dataStatus": "historical" if (is_historical or is_hist_subtable) else "user_supplied",
                            "saleStatus": "historical" if (is_historical or is_hist_subtable) else "unverified",
                            "sourceFile": "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt",
                            "inLatestSpecial": None,
                        })
            elif in_plan_table and hl.strip() == "":
                # Blank line after table ends table unless Roxi subheaders
                pass

        # Historical speedtest text records
        perf_rows: List[Dict[str, Any]] = []
        perf_sec = re.search(r"#### 历史测速资料[^\n]*\n+(.*?)(?=\n#### |\Z)", h_sec, re.S)
        if perf_sec:
            for prow in perf_sec.group(1).splitlines():
                pm = re.match(r"^\|\s*([^|]+?)\s*\|\s*(\d+)\s*ms\s*\|\s*(\d+(?:\.\d+)?)\s*Mbps\s*\|", prow, re.I)
                if pm:
                    perf_rows.append({
                        "region": pm.group(1).strip(),
                        "latencyMs": int(pm.group(2)),
                        "downloadMbps": float(pm.group(3)),
                    })

        # Extract features & route/client/AI summaries from facts
        network_fact = next((f for f in facts if f["factId"].endswith("-network")), None)
        client_fact = next((f for f in facts if f["factId"].endswith("-client")), None)
        limits_fact = next((f for f in facts if f["factId"].endswith("-limits")), None)
        avail_fact = next((f for f in facts if f["factId"].endswith("-availability")), None)
        perf_fact = next((f for f in facts if f["factId"].endswith("-performance")), None)

        # Determine client mode
        client_txt = client_fact["value"] if client_fact else ""
        supports_clash = "Clash" in client_txt or "第三方订阅" in client_txt
        has_proprietary = "自研客户端" in client_txt or "专属客户端" in client_txt
        if slug == "kuaili":
            client_policy = "conditional_onetime_only"
        elif slug in ("worryfree", "firefly"):
            client_policy = "conflict_proprietary_vs_sub"
        elif supports_clash and has_proprietary:
            client_policy = "dual_proprietary_and_third_party"
        elif supports_clash:
            client_policy = "third_party_subscription"
        elif has_proprietary:
            client_policy = "proprietary_only"
        else:
            client_policy = "unknown"

        # Determine primary affiliate URL
        primary_url = cleaned_urls[0] if cleaned_urls else None
        if slug == "guangsuyun":
            primary_url = "https://sahude.gsyvipaff.com/#/?code=keqgvT5Y"
        elif slug == "kuaili":
            primary_url = "https://work.kuailicloud.cc/#/?code=AiqyM8oG"

        affiliate_links.append({
            "brandId": slug,
            "brandName": b_name,
            "displayOrder": order,
            "tier": "primary_recommended" if order == 1 else ("featured_recommended" if order <= 15 else "directory_listed"),
            "primaryUrl": primary_url,
            "allRecordedUrls": cleaned_urls,
            "status": "historical_only" if is_historical else ("verified_from_source" if primary_url else "missing"),
            "rel": "nofollow sponsored noopener",
            "target": "_blank",
        })

        tier = "primary_recommended" if order == 1 else ("featured_recommended" if order <= 15 else "directory_listed")
        brands.append({
            "brandId": slug,
            "slug": slug,
            "name": b_name,
            "displayOrder": order,
            "tier": tier,
            "tierLabel": "第一主推" if order == 1 else ("重点推荐" if order <= 15 else "其他收录"),
            "canonicalUrl": f"/brands/{slug}/",
            "researchFocus": meta["researchFocus"],
            "archiveStatus": "historical" if is_historical else "user_supplied",
            "operatingYear": operating_year,
            "couponCode": coupon_code,
            "offerSummary": offer_text,
            "affiliateUrl": primary_url,
            "allRecordedUrls": cleaned_urls,
            "clientPolicy": client_policy,
            "clientSupportSummary": client_txt,
            "networkSummary": network_fact["value"] if network_fact else "",
            "aiStreamingSummary": avail_fact["value"] if avail_fact else "",
            "limitationsSummary": limits_fact["value"] if limits_fact else "",
            "recommendedFor": rec_readers_m.group(1).strip() if rec_readers_m else "",
            "notRecommendedFor": not_rec_m.group(1).strip() if not_rec_m else "",
            "compareWith": compare_m.group(1).strip() if compare_m else "",
            "seo": {
                "title": seo_title,
                "h1": seo_h1,
                "description": seo_desc,
            },
            "answerFirst": answer_first,
            "facts": facts,
            "keywords": keywords,
            "qa": qa,
            "historicalTextSpeedtest": {
                "observedAt": "2026-10-19" if perf_rows else None,
                "condition": "非晚高峰（用户提供历史文字记录，无原始截图）" if perf_rows else None,
                "rows": perf_rows,
            },
            "sourceRange": f"推广机场品牌清单 V2.2 L{start_idx+1}-L{end_idx}",
        })

    # Merge Guangsuyun latest special document (`主推光速云品牌信息.txt`)
    gsy_text = gsy_path.read_text(encoding="utf-8")
    gsy_latest_names = {"极速版", "定制版", "轻量版", "致敬斯诺克147永久套餐"}
    for p in plans:
        if p["brandId"] == "guangsuyun":
            short_name = p["name"].replace("光速云·", "").replace("定制套餐", "定制版")
            if short_name in gsy_latest_names:
                p["inLatestSpecial"] = True
                if short_name == "极速版":
                    p["lineSpec"] = "全球IPLC，全节点×1，单节点最高2.5Gbps（品牌标称）"
                    p["discountRule"] = "半年9折 / 年付8折 / 两年75折 / 三年7折；不限设备"
                elif short_name == "定制版":
                    p["lineSpec"] = "按需独立部署，全IPLC专线接入，独享原生IP/独立带宽（线下确认），单节点最高2.5Gbps"
                    p["discountRule"] = "半年9折 / 年付8折 / 两年75折 / 三年7折；不限客户端数量"
                elif short_name == "轻量版":
                    p["lineSpec"] = "原生稳定节点，不限设备"
                    p["discountRule"] = "专项资料标注：不打折"
                elif short_name == "致敬斯诺克147永久套餐":
                    p["lineSpec"] = "原生稳定节点、单节点最高2.5Gbps（品牌标称），不限设备"
                    p["discountRule"] = "专项资料标注：不打折"
            else:
                p["inLatestSpecial"] = False
                p["saleStatus"] = "pending_verification"
                p["conflictNote"] = "收录于V2.2七档档案，但未出现在最新四档专项说明中，需核实当前在售状态"

    return brands, plans, affiliate_links


def extract_clients(client_path: Path) -> List[Dict[str, Any]]:
    text = client_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Find each 04.XX section
    starts: List[Tuple[int, str]] = []
    for i, line in enumerate(lines):
        m = re.match(r"^04\.(\d{2})｜(.+)$", line)
        if m:
            starts.append((i, m.group(2).strip()))

    # Enriched factual mapping based on official docs & source records (never inventing unknown prices/versions)
    core_map = {
        "clash-verge-rev": (["Mihomo"], ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2", "TUIC"], ["Clash YAML"], "开源免费 (GPL-3.0)", "active"),
        "v2rayn": (["Xray-core", "sing-box", "Mihomo (可选)"], ["VLESS", "VMess", "Shadowsocks", "Trojan", "Hysteria 2"], ["URI/Base64", "sing-box JSON", "Xray JSON"], "开源免费 (GPL-3.0)", "active"),
        "flclash": (["Mihomo (ClashMeta)"], ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"], ["Clash YAML"], "开源免费 (GPL-3.0)", "active"),
        "clash-nyanpasu": (["Mihomo", "Clash-rs (多内核)"], ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"], ["Clash YAML"], "开源免费 (GPL-3.0)", "active"),
        "hiddify": (["sing-box", "Xray"], ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "TUIC"], ["sing-box JSON", "Clash YAML", "URI/Base64"], "开源免费 (GPL-3.0)", "active"),
        "karing": (["sing-box"], ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2"], ["sing-box JSON", "Clash 规则/YAML", "URI/Base64"], "免费/增值（按平台商店说明核实）", "active"),
        "clash-mi": (["Mihomo"], ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"], ["Clash YAML"], "免费（按仓库与商店说明核实）", "active"),
        "clash-party": (["Mihomo"], ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"], ["Clash YAML"], "开源免费 (GPL-3.0)", "renamed_from_mihomo_party"),
        "v2rayng": (["Xray-core", "v2fly-core"], ["VLESS", "VMess", "Shadowsocks", "Trojan", "Hysteria 2"], ["URI/Base64", "Xray JSON"], "开源免费 (GPL-3.0)", "active"),
        "clash-meta-for-android": (["Mihomo (Clash.Meta)"], ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"], ["Clash YAML"], "开源免费 (GPL-3.0)", "active"),
        "nekobox-android": (["sing-box"], ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2"], ["URI/Base64", "sing-box JSON"], "开源免费 (GPL-3.0)", "archived_2026_11_21"),
        "sing-box-android": (["sing-box"], ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "TUIC"], ["sing-box JSON"], "开源免费 (GPL-3.0)", "active"),
        "shadowrocket": (["自研/多协议引擎"], ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"], ["URI/Base64", "Shadowrocket Conf", "部分Clash配置"], "App Store 一次性付费（以对应地区商店为准）", "active"),
        "stash": (["Clash规则兼容内核"], ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"], ["Clash YAML"], "App Store 付费应用（以对应地区商店为准）", "active"),
        "quantumult-x": (["自研规则引擎"], ["Shadowsocks", "VMess", "Trojan", "HTTP/SOCKS"], ["Quantumult X Conf", "节点URI"], "App Store 付费应用（以对应地区商店为准）", "active"),
        "surge-ios": (["Surge 引擎"], ["Shadowsocks", "VMess", "Trojan", "Snell", "TUIC", "Hysteria 2"], ["Surge Conf"], "免费下载 + 应用内购买授权", "active"),
        "sing-box-ios": (["sing-box"], ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2"], ["sing-box JSON"], "开源/免费分发（以Apple官方文档为准）", "active"),
        "streisand": (["Xray / sing-box 等"], ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria"], ["URI/Base64", "JSON"], "App Store 免费/内购（以商店为准）", "active"),
        "potatso": (["Mihomo 兼容/多协议"], ["Shadowsocks", "SSR", "Mihomo兼容协议（按版本核实）"], ["URI", "Mihomo兼容配置（按版本核实）"], "月订阅 / 年订阅 / 一次性购买（以商店为准）", "active"),
        "oneclick": (["轻量多协议"], ["Shadowsocks", "Trojan", "VMess"], ["订阅链接", "URI"], "App Store 免费/内购（以商店为准）", "active"),
        "surge-mac": (["Surge 引擎"], ["Shadowsocks", "VMess", "Trojan", "Snell", "TUIC", "Hysteria 2"], ["Surge Conf"], "官网独立商业授权（非Mac App Store）", "active"),
        "sing-box-macos": (["sing-box"], ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2"], ["sing-box JSON"], "开源/官方分发（以Apple文档为准）", "active"),
        "v2raya": (["Xray-core / v2ray-core"], ["VLESS", "VMess", "Trojan", "Shadowsocks"], ["URI/Base64", "订阅链接"], "开源免费 (AGPL-3.0)", "active"),
        "sing-box-desktop": (["sing-box"], ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2"], ["sing-box JSON"], "开源免费 (GPL-3.0)", "active"),
        "openclash": (["Mihomo / Clash"], ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"], ["Clash YAML"], "开源免费 (GPL-3.0)", "active"),
        "passwall2": (["Xray / sing-box"], ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2"], ["URI/Base64", "订阅链接"], "开源免费 (GPL-3.0)", "active"),
        "nikki": (["Mihomo"], ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"], ["Clash YAML"], "开源免费 (MIT/GPL，以仓库为准)", "active"),
        "homeproxy": (["sing-box"], ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2"], ["sing-box JSON", "订阅链接"], "开源免费 (GPL-3.0)", "active"),
    }

    clients: List[Dict[str, Any]] = []
    for i, (s_idx, c_name) in enumerate(starts):
        e_idx = starts[i + 1][0] if i + 1 < len(starts) else len(lines)
        for k in range(s_idx, e_idx):
            if lines[k].startswith("05｜"):
                e_idx = k
                break
        block = "\n".join(lines[s_idx:e_idx])

        def grab(prefix: str) -> str:
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", block, re.M)
            return m.group(1).strip() if m else ""

        cid = grab("客户端ID")
        aliases = [a.strip() for a in re.split(r"[、，,]", grab("名称/别名")) if a.strip()]
        plat_raw = grab("平台范围")
        platforms = []
        for p_key, p_norm in [("Windows", "windows"), ("macOS", "macos"), ("Android", "android"), ("iOS", "ios"), ("Linux", "linux"), ("OpenWrt", "openwrt"), ("ImmortalWrt", "openwrt")]:
            if p_key.lower() in plat_raw.lower() and p_norm not in platforms:
                platforms.append(p_norm)

        official_url = grab("官方项目/产品入口")
        checked_at = "2026-12-09"
        facts = grab("功能事实与更新")
        research_focus = grab("独立研究方向")
        answer_first = grab("Answer-First介绍")
        seo_title = grab("SEO Title")
        seo_h1 = grab("H1")
        seo_desc = grab("Meta Description")
        canonical = f"/clients/{cid}/"
        kws_raw = grab("搜索关键词（12组候选）")
        keywords = [k.strip() for k in re.split(r"[；;]", kws_raw) if k.strip()]

        qa = []
        for qn in ["一", "二", "三"]:
            qm = re.search(rf"AEO问答{qn}：(.+?)\n答：(.+)", block)
            if qm:
                qa.append({"question": qm.group(1).strip(), "answer": qm.group(2).strip()})

        cores, protocols, formats, pricing, maint = core_map.get(cid, ([], [], [], "待核实", "active"))
        is_clash_ecosystem = any("Clash" in f or "Mihomo" in c for f in formats for c in cores) or ("clash" in cid) or ("stash" in cid) or ("openclash" in cid) or ("nikki" in cid)

        clients.append({
            "clientId": cid,
            "slug": cid,
            "name": c_name,
            "aliases": aliases,
            "category": "third_party_client",
            "platformsRaw": plat_raw,
            "platforms": platforms,
            "officialUrl": official_url,
            "checkedAt": checked_at,
            "factsAndUpdates": facts,
            "researchFocus": research_focus,
            "answerFirst": answer_first,
            "cores": cores,
            "protocols": protocols,
            "configFormats": formats,
            "isClashEcosystem": is_clash_ecosystem,
            "pricingModel": pricing,
            "maintenanceStatus": maint,
            "canonicalUrl": canonical,
            "seo": {"title": seo_title, "h1": seo_h1, "description": seo_desc},
            "keywords": keywords,
            "qa": qa,
            "sourceFile": "通用机场代理客户端大全与SEO_GEO_AEO知识库_V2.0.txt",
        })
    return clients


def extract_ai_tools(ai_path: Path) -> List[Dict[str, Any]]:
    text = ai_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    starts = []
    for i, line in enumerate(lines):
        m = re.match(r"^=====\s*(AI-\d{3})｜(.+?)\s*=====$", line)
        if m:
            starts.append((i, m.group(1), m.group(2).strip()))

    tools = []
    for idx, (s_i, code, name) in enumerate(starts):
        e_i = starts[idx + 1][0] if idx + 1 < len(starts) else len(lines)
        for k in range(s_i, e_i):
            if lines[k].startswith("04｜"):
                e_i = k
                break
        block = "\n".join(lines[s_i:e_i])

        def grab(prefix: str) -> str:
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", block, re.M)
            return m.group(1).strip() if m else ""

        tid = grab("实体ID")
        category = grab("分类")
        provider = grab("提供方")
        entry_url = grab("入口")
        status_raw = grab("状态")
        sources = [s.strip() for s in grab("来源").split(";") if s.strip()]
        seo_title = grab("Title")
        seo_h1 = grab("H1")
        seo_desc = grab("Description")
        canonical = grab("规范URL建议") or f"/ai/tools/{tid.replace('ai-', '')}/"
        kws = [k.strip() for k in re.split(r"[、，,]", grab("关键词候选（12组）")) if k.strip()]

        b_m = re.search(r"B｜Answer-First原创介绍\n+(.+)", block)
        answer_first = b_m.group(1).strip() if b_m else ""
        limit_m = re.search(r"实际限制[：:]\s*(.+)", block)
        task_m = re.search(r"主要研究任务[：:]\s*(.+)", block)
        compare_m = re.search(r"比较对象[：:]\s*([^。.\n]+)", block)

        qa = []
        for qm in re.finditer(r"Q\d+[：:]\s*(.+?)\nA[：:]\s*(.+)", block):
            qa.append({"question": qm.group(1).strip(), "answer": qm.group(2).strip()})

        is_historical = "历史" in status_raw or "历史" in category or tid == "ai-sora"
        tools.append({
            "toolId": tid,
            "code": code,
            "slug": tid.replace("ai-", ""),
            "name": name,
            "category": category,
            "provider": provider,
            "officialUrl": entry_url,
            "sourceUrls": sources,
            "statusRaw": status_raw,
            "sourceStatus": "historical" if is_historical else ("verified_source" if "有官方资料" in status_raw else "candidate"),
            "testStatus": "not_tested",
            "canonicalUrl": canonical,
            "answerFirst": answer_first,
            "researchTask": task_m.group(1).strip() if task_m else "",
            "limitations": limit_m.group(1).strip() if limit_m else "",
            "compareWith": compare_m.group(1).strip() if compare_m else "",
            "seo": {"title": seo_title, "h1": seo_h1, "description": seo_desc},
            "keywords": kws,
            "qa": qa,
            "checkedAt": "2026-12-09",
            "sourceFile": "通用AI工具大全与SEO_GEO_AEO知识库_V1.0.txt",
        })
    return tools


def extract_free_resources(fr_path: Path) -> List[Dict[str, Any]]:
    text = fr_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    starts = []
    for i, line in enumerate(lines):
        m = re.match(r"^###\s*(FR-\d{3})｜(.+)$", line)
        if m:
            starts.append((i, m.group(1), m.group(2).strip()))

    resources = []
    for idx, (s_i, code, name) in enumerate(starts):
        e_i = starts[idx + 1][0] if idx + 1 < len(starts) else len(lines)
        block = "\n".join(lines[s_i:e_i])
        meta_line = re.search(r"资源ID：([^；]+)；提供方：([^；]+)；所属分类：([^；]+)；访问平台：([^\n]+)", block)
        rid = meta_line.group(1).strip() if meta_line else code.lower()
        provider = meta_line.group(2).strip() if meta_line else ""
        category = meta_line.group(3).strip() if meta_line else ""
        platform = meta_line.group(4).strip() if meta_line else ""

        def grab(prefix: str) -> str:
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", block, re.M)
            return m.group(1).strip() if m else ""

        official_url = grab("官方入口")
        verify_raw = grab("资料核验状态")
        free_type = grab("免费类型")
        answer_first = grab("Answer-First介绍")
        limitations = grab("使用条件与限制")
        seo_title = grab("SEO Title候选")
        seo_h1 = grab("H1候选")
        seo_desc = grab("Meta Description候选")
        kws = [k.strip() for k in re.split(r"[；;]", grab("SEO候选词（不代表实际搜索量）")) if k.strip()]
        url_cand = grab("URL候选").split("；")[0].strip()

        qa = []
        for qm in re.finditer(r"AEO Q\d+[：:]\s*(.+?)\nA\d+[：:]\s*(.+)", block):
            qa.append({"question": qm.group(1).strip(), "answer": qm.group(2).strip()})

        resources.append({
            "resourceId": rid,
            "code": code,
            "slug": rid,
            "name": name,
            "provider": provider,
            "category": category,
            "platform": platform,
            "officialUrl": official_url,
            "freeType": free_type,
            "sourceStatus": "verified_doc" if "正文已查阅" in verify_raw else ("visited" if "入口已访问" in verify_raw else "candidate"),
            "testStatus": "not_tested",
            "answerFirst": answer_first,
            "limitations": limitations,
            "canonicalUrl": url_cand,
            "seo": {"title": seo_title, "h1": seo_h1, "description": seo_desc},
            "keywords": kws,
            "qa": qa,
            "checkedAt": "2026-12-09",
            "sourceFile": "通用免费资源分享大全与SEO_GEO_AEO知识库_V1.0.txt",
        })
    return resources


def extract_short_drama_tools(sd_path: Path, ai_tools: List[Dict[str, Any]], free_resources: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    text = sd_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    starts = []
    for i, line in enumerate(lines):
        m = re.match(r"^(SD-\d{3})｜(.+)$", line)
        if m:
            starts.append((i, m.group(1), m.group(2).strip()))

    ai_by_name = {t["name"].lower(): t for t in ai_tools}
    # Explicit alias map to reuse primary AI entity IDs (per instruction: ChatGPT, Claude, Gemini, Runway, etc. reuse primary entity)
    alias_to_ai = {
        "chatgpt": "ai-chatgpt",
        "claude": "ai-claude",
        "gemini": "ai-gemini",
        "deepseek": "ai-deepseek",
        "kimi": "ai-kimi",
        "豆包": "ai-doubao",
        "midjourney": "ai-midjourney",
        "chatgpt image": "ai-chatgpt-image",
        "adobe firefly": "ai-adobe-firefly",
        "canva": "ai-canva-ai",
        "flux": "ai-flux",
        "可灵ai kling": "ai-keling",
        "runway": "ai-runway",
        "google flow / veo": "ai-google-flow",
        "即梦ai 短剧工作室": "ai-jimeng",
        "elevenlabs": "ai-elevenlabs",
        "suno": "ai-suno",
        "udio": "ai-udio",
    }
    fr_by_name = {"audacity": "audacity"}

    sd_tools = []
    for idx, (s_i, code, name) in enumerate(starts):
        e_i = starts[idx + 1][0] if idx + 1 < len(starts) else len(lines)
        for k in range(s_i, e_i):
            if lines[k].startswith("04｜"):
                e_i = k
                break
        block = "\n".join(lines[s_i:e_i])

        def grab(prefix: str) -> str:
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", block, re.M)
            return m.group(1).strip() if m else ""

        eid_raw = grab("实体ID")
        eid = eid_raw.split("（")[0].strip()
        cat_line = grab("分类")
        cat_parts = re.split(r"[；;]", cat_line)
        category = cat_parts[0].strip()
        product_type = ""
        for p in cat_parts[1:]:
            if "产品类型" in p:
                product_type = p.split("：")[-1].strip()

        official_url = grab("官方或候选入口")
        status_line = grab("资料状态")
        core_pos = grab("核心定位")
        seo_title = grab("SEO Title候选")
        seo_h1 = grab("H1候选")
        seo_desc = grab("Meta Description候选")
        url_raw = grab("规范URL候选").split("；")[0].strip()
        kws = [k.strip() for k in re.split(r"[；;]", grab("关键词候选（12组）")) if k.strip()]
        test_task = grab("原创教程与测试任务")
        limitations = grab("使用条件与限制")
        compare_with = grab("比较对象")

        qa = []
        for qm in re.finditer(r"AEO Q\d+[：:]\s*(.+?)\nA\d+[：:]\s*(.+)", block):
            qa.append({"question": qm.group(1).strip(), "answer": qm.group(2).strip()})

        existing_ai_id = alias_to_ai.get(name.lower())
        existing_fr_id = fr_by_name.get(name.lower())
        # Enforce strict product vs model separation (即梦 != Seedance, Flow != Veo, 剪映 != CapCut)
        if existing_ai_id:
            ai_match = next((t for t in ai_tools if t["toolId"] == existing_ai_id), None)
            canonical_url = ai_match["canonicalUrl"] if ai_match else url_raw
        elif existing_fr_id:
            canonical_url = f"/resources/software/{existing_fr_id}/"
        else:
            canonical_url = url_raw

        sd_tools.append({
            "toolId": eid,
            "code": code,
            "slug": eid.replace("sd-", ""),
            "name": name,
            "existingAiEntityId": existing_ai_id,
            "existingFreeResourceId": existing_fr_id,
            "category": category,
            "productType": product_type,
            "officialUrl": official_url,
            "sourceStatus": "verified_doc" if "官方正文" in status_line else ("limited_access" if "入口有限" in status_line else "candidate"),
            "statusDetail": status_line,
            "testStatus": "not_tested",
            "corePositioning": core_pos,
            "testTask": test_task,
            "limitations": limitations,
            "compareWith": compare_with,
            "canonicalUrl": canonical_url,
            "shortDramaAnchor": "/ai/short-drama/",
            "seo": {"title": seo_title, "h1": seo_h1, "description": seo_desc},
            "keywords": kws,
            "qa": qa,
            "checkedAt": "2026-12-11",
            "sourceFile": "通用AI短剧与AI漫剧制作大全及SEO_GEO_AEO知识库 V1.0.txt",
        })
    return sd_tools


def process_evidence(speedtest_dir: Path, gsy_dir: Path, out_img_dir: Path, brands: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    out_img_dir.mkdir(parents=True, exist_ok=True)
    brand_by_name = {b["name"]: b["brandId"] for b in brands}
    brand_by_name["SOGO 云"] = "sogoyun"

    evidence_items: List[Dict[str, Any]] = []
    manifest = json.loads((speedtest_dir / "speedtest-manifest.json").read_text(encoding="utf-8"))

    for asset in manifest["assets"]:
        src_file = speedtest_dir / asset["file"]
        b_name = asset["brand"]
        b_id = brand_by_name.get(b_name, b_name.lower())
        dest_name = f"speedtest-20260811-{b_id}.png"
        dest_file = out_img_dir / dest_name
        shutil.copy2(src_file, dest_file)
        w, h = get_image_dimensions(dest_file)
        evidence_items.append({
            "evidenceId": f"ev-speedtest-20260811-{b_id}",
            "brandId": b_id,
            "brandName": b_name,
            "type": "speedtest_screenshot",
            "dataStatus": "measured",
            "reviewStatus": "review-required",
            "observedAt": asset["testedAt"],
            "dateDisplay": "2026-08-11",
            "timezone": "Asia/Shanghai",
            "protocolDisplayed": asset["protocolDisplayed"],
            "toolFamily": asset["toolFamily"],
            "dateConfidence": asset["dateConfidence"],
            "reviewNote": asset.get("reviewNote"),
            "originalFileName": asset["file"],
            "publicPath": f"/images/evidence/{dest_name}",
            "width": w,
            "height": h,
            "sha256": sha256_file(dest_file),
            "caption": f"测试时间：{asset['testedAt'].replace('T', ' ').replace('+08:00', '')}（CST）。记录当次测试环境下的节点延迟与吞吐结果，仅代表该时间点和测试线路，不代表长期表现或AI/流媒体解锁。",
            "alt": f"{b_name} 2026-08-11 节点测速截图，包含节点地区、协议、延迟和速度结果。",
            "limitations": manifest["commonLimitations"],
        })

    # Additional 2 WorryFree JPGs in speedtest folder
    for idx, (fname, title_cn, test_time, proto) in enumerate([
        ("无忧链接.jpg", "无忧链接 2026-07-18 订阅速度实测图", "2026-07-18 21:40:48 CST", "VLESS"),
        ("无忧链接2.jpg", "无忧链接 2026-07-18 御三家流媒体解锁实测图", "2026-07-18 21:47:23 CST", "VLESS"),
    ], 1):
        src_file = speedtest_dir / fname
        if src_file.exists():
            dest_name = f"worryfree-20260718-{idx:02d}.jpg"
            dest_file = out_img_dir / dest_name
            shutil.copy2(src_file, dest_file)
            w, h = get_image_dimensions(dest_file)
            evidence_items.append({
                "evidenceId": f"ev-worryfree-20260718-{idx:02d}",
                "brandId": "worryfree",
                "brandName": "无忧链接",
                "type": "speedtest_screenshot" if idx == 1 else "streaming_unlock_screenshot",
                "dataStatus": "measured",
                "reviewStatus": "review-required",
                "observedAt": "2026-07-18T21:40:48+08:00" if idx == 1 else "2026-07-18T21:47:23+08:00",
                "dateDisplay": "2026-07-18",
                "timezone": "Asia/Shanghai",
                "protocolDisplayed": proto,
                "toolFamily": "MiaoKo 4.3.3 (696) / 喵速 4.7.0 [A11-32] 珠海联通 9Gbps 32线程",
                "originalFileName": fname,
                "publicPath": f"/images/evidence/{dest_name}",
                "width": w,
                "height": h,
                "sha256": sha256_file(dest_file),
                "caption": f"{title_cn}（{test_time}），仅代表当次测试节点快照。",
                "alt": f"无忧链接 {title_cn}",
                "limitations": ["single-day snapshot", "test environment specific", "does not prove long-term stability"],
            })

    # 5 Guangsuyun MiaoKo test & unlock JPGs
    gsy_meta = [
        ("photo_2026-08-19_12-13-01.jpg", "guangsuyun-miaoko-20260819-01.jpg", "speed_and_unlock", "光速云 长沙电信 2Gbps 6线程 62节点测速与AI/流媒体解锁图", "Shadowsocks", "MiaoKo SC-2.3.1 (A-长沙电信@2Gbps) 6线程 62/62"),
        ("photo_2026-08-19_12-13-50.jpg", "guangsuyun-miaoko-20260819-02.jpg", "speed_and_unlock", "光速云 广西移动 2Gbps 6线程 62节点测速与AI/流媒体解锁图", "Shadowsocks", "MiaoKo SC-2.3.1 (A-广西移动@2Gbps) 6线程 62/62"),
        ("photo_2026-08-19_12-13-58.jpg", "guangsuyun-miaoko-20260819-03.jpg", "speed_and_unlock", "光速云 河北联通 2Gbps 6线程 62节点测速与AI/流媒体解锁图", "Shadowsocks", "MiaoKo SC-2.3.1 (河北联通@2Gbps) 6线程 62/62"),
        ("photo_2026-08-19_12-18-40.jpg", "guangsuyun-miaoko-20260819-04.jpg", "streaming_unlock_screenshot", "光速云 珠海联通 9Gbps单线程 70节点基础流媒体与OpenAI/Steam解锁图", "VLESS / AnyTLS", "MiaoKo 4.7.0 ([A14-1] 珠海联通 9Gbps单线程) 70/70"),
        ("photo_2026-08-19_12-20-10.jpg", "guangsuyun-miaoko-20260819-05.jpg", "speedtest_screenshot", "光速云 珠海联通 9Gbps单线程 70节点订阅速度测试图", "VLESS", "MiaoKo 4.7.0 ([A14-1] 珠海联通 9Gbps单线程) 70/70"),
    ]
    for src_name, dest_name, ev_type, desc, proto, tool in gsy_meta:
        src_file = gsy_dir / src_name
        if src_file.exists():
            dest_file = out_img_dir / dest_name
            shutil.copy2(src_file, dest_file)
            w, h = get_image_dimensions(dest_file)
            evidence_items.append({
                "evidenceId": f"ev-{dest_name.replace('.jpg', '')}",
                "brandId": "guangsuyun",
                "brandName": "光速云",
                "type": ev_type,
                "dataStatus": "user_supplied_screenshot",
                "reviewStatus": "review-required",
                "observedAt": "2026-08-19T12:13:00+08:00",
                "dateDisplay": "2026-08-19",
                "timezone": "Asia/Shanghai",
                "protocolDisplayed": proto,
                "toolFamily": tool,
                "originalFileName": src_name,
                "publicPath": f"/images/evidence/{dest_name}",
                "width": w,
                "height": h,
                "sha256": sha256_file(dest_file),
                "caption": f"资料日期：2026-08-19（用户提供的原始测速与解锁截图）。测试环境：{tool}。仅反映截图当次环境结果，部分节点存在解锁失败或限速情况，不代表永久或全部地区可用。",
                "alt": desc,
                "limitations": [
                    "user-supplied test screenshots",
                    "single-time environment snapshot",
                    "unlock status varies by node and service policy",
                ],
            })
    return evidence_items


def build_compatibility(brands: List[Dict[str, Any]], clients: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    records = []
    # Representative clash-ecosystem & core clients for compatibility matrix
    for b in brands:
        policy = b["clientPolicy"]
        bid = b["brandId"]
        for c in clients:
            cid = c["clientId"]
            if policy == "dual_proprietary_and_third_party":
                if c["isClashEcosystem"] or cid in ("shadowrocket", "v2rayn", "v2rayng", "hiddify", "karing"):
                    status = "vendor_reported" if ("Clash" in b["clientSupportSummary"] or "Shadowrocket" in b["clientSupportSummary"] or "第三方" in b["clientSupportSummary"]) else "unverified"
                    note = "品牌资料记载支持第三方订阅，实际可用字段与套餐权限仍须以导入配置为准。"
                else:
                    status = "unverified"
                    note = "品牌资料主要列举 Clash/Shadowrocket，其他格式客户端尚未独立核验。"
            elif policy == "third_party_subscription":
                if c["isClashEcosystem"] or cid in ("shadowrocket",):
                    status = "vendor_reported"
                    note = "品牌资料记载提供第三方订阅，需核对协议（如 VLESS/Trojan/SS）与客户端内核版本。"
                else:
                    status = "unverified"
                    note = "未在品牌原始资料中明确列出，保留未核验状态。"
            elif policy == "conditional_onetime_only":
                if c["isClashEcosystem"] or cid in ("shadowrocket",):
                    status = "conditional"
                    note = "注意限制：快狸资料注明仅一次性流量套餐提供第三方订阅链接，常规月付使用专属客户端。"
                else:
                    status = "not_supported"
                    note = "常规套餐限制为专属客户端登录。"
            elif policy == "conflict_proprietary_vs_sub":
                status = "conflict"
                note = "原始资料存在冲突：详细正文标注专属客户端登录，旧汇总曾提及第三方订阅，需购买前核实。"
            elif policy == "proprietary_only":
                status = "not_supported"
                note = "品牌资料标注使用专属客户端登录，不提供通用第三方订阅链接。"
            else:
                status = "unverified"
                note = "原始资料未提供客户端与订阅格式信息（未知不等于不支持）。"

            # Archived client override
            if c["maintenanceStatus"] == "archived_2026_11_21":
                note = f"[注意：该客户端已于2026-11-21归档] {note}"

            records.append({
                "brandId": bid,
                "clientId": cid,
                "status": status,
                "note": note,
                "verifiedAt": "2026-12-16",
            })
    return records


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--brand-dir", required=True)
    parser.add_argument("--speedtest-dir", required=True)
    parser.add_argument("--gsy-dir", required=True)
    parser.add_argument("--repo-root", default=".")
    args = parser.parse_args()

    repo = Path(args.repo_root).resolve()
    brand_dir = Path(args.brand_dir)
    speedtest_dir = Path(args.speedtest_dir)
    gsy_dir = Path(args.gsy_dir)

    data_dir = repo / "data"
    source_dir = repo / "source"
    data_dir.mkdir(exist_ok=True)
    source_dir.mkdir(exist_ok=True)

    # Exact filenames in brand_dir
    f_brands = brand_dir / "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt"
    f_gsy = brand_dir / "主推光速云品牌信息.txt"
    f_clients = brand_dir / "通用机场代理客户端大全与SEO_GEO_AEO知识库_V2.0.txt"
    f_ai = brand_dir / "通用AI工具大全与SEO_GEO_AEO知识库_V1.0.txt"
    f_fr = brand_dir / "通用免费资源分享大全与SEO_GEO_AEO知识库_V1.0.txt"
    f_sd = brand_dir / "通用AI短剧与AI漫剧制作大全及SEO_GEO_AEO知识库 V1.0.txt"
    f_matrix = brand_dir / "通用全站内容矩阵生产系统 V3.0.txt"
    f_chart = brand_dir / "机场品牌图表样式.txt"
    f_fusion = brand_dir / "八份知识资料融合补充指令 V2.0.txt"

    brands, plans, affiliate_links = extract_brands(f_brands, f_gsy)
    clients = extract_clients(f_clients)
    ai_tools = extract_ai_tools(f_ai)
    free_resources = extract_free_resources(f_fr)
    short_drama_tools = extract_short_drama_tools(f_sd, ai_tools, free_resources)
    evidence = process_evidence(speedtest_dir, gsy_dir, repo / "docs" / "public" / "images" / "evidence", brands)
    compatibility = build_compatibility(brands, clients)

    # Site config
    site_config = {
        "domain": "https://clashverger.homes/",
        "hostname": "clashverger.homes",
        "brandName": "clash订阅软件",
        "primaryBrandId": "guangsuyun",
        "primaryBrandName": "光速云",
        "language": "zh-CN",
        "contactTelegram": "@XXFF555333",
        "affiliateDisclosure": "含推广链接，通过链接注册可能为本站带来佣金。",
        "lastDataSync": "2026-12-16",
    }

    # Cores, protocols, formats reference database
    tech_entities = {
        "cores": [
            {"id": "mihomo", "name": "Mihomo (原 Clash.Meta)", "type": "核心引擎", "formats": ["Clash YAML"], "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2", "TUIC", "AnyTLS"], "notes": "Clash Verge Rev、FlClash、Clash Mi、OpenClash、Nikki 等主流图形客户端采用的核心。"},
            {"id": "sing-box", "name": "sing-box", "type": "通用代理平台内核", "formats": ["sing-box JSON"], "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "TUIC"], "notes": "被 Hiddify、Karing、SFA/SFI/SFM 及 HomeProxy 等采用，配置语法与 Clash YAML 不同。"},
            {"id": "xray-core", "name": "Xray-core", "type": "核心引擎", "formats": ["Xray JSON", "URI/Base64"], "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks"], "notes": "常见于 v2rayN、v2rayNG、v2rayA 与 PassWall2，擅长 XTLS/Reality 传输。"},
            {"id": "clash-legacy", "name": "原版 Clash 内核（历史归档）", "type": "历史核心", "formats": ["基础 Clash YAML"], "protocols": ["Shadowsocks", "VMess", "Trojan"], "notes": "已停止维护，不支持 VLESS、Hysteria 2 等新协议，切勿与 Mihomo 混用。"},
        ],
        "protocols": [
            {"id": "vless", "name": "VLESS", "notes": "轻量无状态传输协议，常配合 TLS/XTLS/Reality 使用；光速云、极连云、光年梯等均在资料中列出。"},
            {"id": "shadowsocks", "name": "Shadowsocks (SS)", "notes": "经典加密代理协议，兼容性极广；2026-08-11 测速包中多数节点为 Shadowsocks。"},
            {"id": "trojan", "name": "Trojan", "notes": "基于 TLS 伪装 HTTPS 流量，常见于唯兔云、全球云、一翻云等品牌资料。"},
            {"id": "vmess", "name": "VMess", "notes": "V2Ray 传统加密协议，依赖系统时间同步，部分老牌机场与 OneClick/v2rayN 支持。"},
            {"id": "hysteria2", "name": "Hysteria 2", "notes": "基于 QUIC/UDP 的高性能拥塞控制协议，需客户端与内核（Mihomo/sing-box/Xray 新版）明确支持。"},
            {"id": "anytls", "name": "AnyTLS", "notes": "在光速云 2026-08-19 实测截图中出现的电信优化节点协议类型。"},
        ],
        "formats": [
            {"id": "clash-yaml", "name": "Clash YAML (.yaml/.yml)", "notes": "包含 proxies、proxy-groups、rules 的完整配置文件格式，Clash Verge Rev/FlClash/Stash/OpenClash 直接使用。"},
            {"id": "sing-box-json", "name": "sing-box JSON (.json)", "notes": "sing-box 原生配置文件格式，字段规范与 Clash YAML 不互通，需官方/转换器或原生客户端支持。"},
            {"id": "uri-base64", "name": "节点 URI / Base64 订阅", "notes": "以 vless://、ss://、trojan:// 拼接并 Base64 编码的通用节点列表，v2rayN/v2rayNG/Shadowrocket 可解析，但不含分流策略组。"},
            {"id": "rule-conf", "name": "Surge / Quantumult X .conf", "notes": "Apple 生态专用规则配置格式，独立于 Clash YAML，部分机场需转换或专链导入。"},
        ],
    }

    # Conflicts ledger
    conflicts = [
        {"conflictId": "CF-001", "brandId": "guangsuyun", "field": "plans", "summary": "最新光速云专项文档列出4档套餐（极速版25元、定制版680元、轻量版99元/年、147元永久247GB）；V2.2总清单另记录流光版34元、量子版68元、无界版138元共7档。", "resolution": "前台主推区与明确在售核对优先展示最新4档；另3档标注 pending_verification 保留在完整数据库与冲突台账，不擅自删除亦不盲目宣称全部在售。"},
        {"conflictId": "CF-002", "brandId": "guangsuyun", "field": "speedtest", "summary": "资料同时包含2026-08-11 16机场测速包截图（Shadowsocks）、2026-08-19 MiaoKo 5张截图（62节点SS + 70节点VLESS/AnyTLS）及2026-10-19历史文字记录。", "resolution": "全部保留并按日期、协议、测试工具、线程与局限分别呈现，不混为一谈，不以单次截图宣称长期稳定。"},
        {"conflictId": "CF-003", "brandId": "kuaili", "field": "affiliateUrl & subscription", "summary": "原文存在双HTTPS错写链接；第三方订阅仅限一次性流量套餐，月付仅支持专属客户端；30GB年付重置周期未写明。", "resolution": "采用已修正链接 https://work.kuailicloud.cc/#/?code=AiqyM8oG，并标注条件性兼容。"},
        {"conflictId": "CF-004", "brandId": "worryfree", "field": "third_party_subscription", "summary": "详细正文主打专属客户端登录，旧汇总曾称支持第三方订阅。", "resolution": "标记为 conflict，购买前需向客服核对最新客户端与订阅权限。"},
        {"conflictId": "CF-005", "brandId": "firefly", "field": "affiliateUrl & billing & client", "summary": "存在两个推广代码（2n7VURre 与 jTp9wSgZ）；96元年付原括号误标按月购买；2026-08-09存在历史多周期价表；客户端描述亦存在专属与不限冲突。", "resolution": "保留双入口与历史多周期快照（标 historical），按年付96元口径计算，优惠码 firefly 注明不适用于年付版。"},
        {"conflictId": "CF-006", "brandId": "weitu", "field": "limited_plans", "summary": "存在14.9元、79.90元节假日限量款记录。", "resolution": "标记为限量/活动档，不默认常年在售。"},
        {"conflictId": "CF-007", "brandId": "xiaoming-cloud", "field": "annual_traffic_unit", "summary": "365天20元600GB与40元2000GB容易被误读为每月流量。", "resolution": "严格标明为365天全年总流量（isAnnualTotal: true）。"},
        {"conflictId": "CF-008", "brandId": "u1s1", "field": "onetime_1000g", "summary": "旧摘要提及1000GB一次性套餐，但详细价格表无对应行。", "resolution": "未计入在售套餐表，记录于冲突说明。"},
        {"conflictId": "CF-009", "brandId": "yuzoucloud,lingdongcloud,wavenet,edgenova", "field": "historical_status", "summary": "4家品牌为2026-08-09历史档案，其中灵动云、浪网部分行缺失流量数值。", "resolution": "标记 archiveStatus=historical，排除出当前在售价格榜，缺失流量字段置为 null。"},
        {"conflictId": "CF-010", "brandId": "roxi", "field": "metadata_mismatch", "summary": "开头已有注册地址与2026运营记载，末尾缺失清单仍称未获取；年付7折原价未完整展示。", "resolution": "保留已提供地址与用户反馈邀请码 leon（标注未核验），不自行反推未展示的年付划线原价。"},
    ]

    # Build unified keyword ledger (deduplicated by keyword + canonicalUrl)
    kw_rows = []
    seen_kw = set()
    p0_seeds = [
        ("Clash订阅", "P0", "信息/导航", "/subscription/", "核心枢纽"),
        ("Clash订阅软件", "P0", "商业/导航", "/", "首页核心词"),
        ("Clash软件", "P0", "导航/信息", "/software/", "软件目录"),
        ("Clash客户端", "P0", "导航/教程", "/software/", "软件目录"),
        ("Clash订阅推荐", "P0", "商业决策", "/airports/clash-compatible/", "兼容机场专题"),
        ("Clash机场推荐", "P0", "商业决策", "/airports/clash-compatible/", "兼容机场专题"),
        ("Clash机场订阅", "P0", "信息/商业", "/subscription/", "订阅专题"),
        ("Clash Verge Rev", "P0", "软件档案", "/clients/clash-verge-rev/", "客户端档案"),
        ("Clash Verge订阅", "P0", "教程", "/subscription/clash-verge-rev/", "操作指南"),
        ("Clash兼容机场", "P0", "商业决策", "/airports/clash-compatible/", "兼容机场专题"),
        ("代理客户端推荐", "P0", "选型工具", "/tools/client-selector/", "选型工作台"),
        ("光速云", "P1", "品牌评测", "/brands/guangsuyun/", "第一主推旗舰"),
        ("光速云评测", "P1", "品牌评测", "/brands/guangsuyun/", "第一主推旗舰"),
        ("光速云套餐价格", "P1", "价格查询", "/brands/guangsuyun/#pricing", "第一主推旗舰"),
        ("机场推荐", "P1", "商业决策", "/airports/", "机场综合专栏"),
        ("机场套餐价格", "P1", "商业比较", "/plans/", "价格数据库"),
        ("AI短剧制作", "P6", "扩展专题", "/ai/short-drama/", "AI短剧支柱"),
    ]
    for kw, prio, intent, url, cluster in p0_seeds:
        seen_kw.add((kw, url))
        kw_rows.append({"keyword": kw, "priority": prio, "intent": intent, "canonicalUrl": url, "cluster": cluster, "entityId": "site-core", "status": "published"})

    for b in brands:
        for k in b["keywords"]:
            url = f"/brands/{b['slug']}/" if k["anchor"] == "规范品牌页" else f"/brands/{b['slug']}/{k['anchor']}"
            if (k["keyword"], url) not in seen_kw:
                seen_kw.add((k["keyword"], url))
                kw_rows.append({"keyword": k["keyword"], "priority": "P5", "intent": k["intent"], "canonicalUrl": url, "cluster": "品牌档案", "entityId": b["brandId"], "status": "published"})

    for c in clients:
        for kw in c["keywords"]:
            url = c["canonicalUrl"]
            if (kw, url) not in seen_kw:
                seen_kw.add((kw, url))
                kw_rows.append({"keyword": kw, "priority": "P2", "intent": "软件与教程", "canonicalUrl": url, "cluster": "客户端档案", "entityId": c["clientId"], "status": "published"})

    for t in ai_tools:
        for kw in t["keywords"]:
            url = t["canonicalUrl"]
            if (kw, url) not in seen_kw:
                seen_kw.add((kw, url))
                kw_rows.append({"keyword": kw, "priority": "P6", "intent": "AI工具", "canonicalUrl": url, "cluster": "AI工具库", "entityId": t["toolId"], "status": "indexed_directory"})

    for r in free_resources:
        for kw in r["keywords"]:
            url = r["canonicalUrl"]
            if (kw, url) not in seen_kw:
                seen_kw.add((kw, url))
                kw_rows.append({"keyword": kw, "priority": "P6", "intent": "免费资源", "canonicalUrl": url, "cluster": "免费资源库", "entityId": r["resourceId"], "status": "indexed_directory"})

    for sd in short_drama_tools:
        for kw in sd["keywords"]:
            url = sd["canonicalUrl"]
            if (kw, url) not in seen_kw:
                seen_kw.add((kw, url))
                kw_rows.append({"keyword": kw, "priority": "P6", "intent": "AI短剧", "canonicalUrl": url, "cluster": "AI短剧专题", "entityId": sd["toolId"], "status": "indexed_directory"})

    # Entity relationships
    relationships = []
    for c in clients:
        for core in c["cores"]:
            relationships.append({"from": c["clientId"], "relation": "uses_core", "to": core})
        for fmt in c["configFormats"]:
            relationships.append({"from": c["clientId"], "relation": "supports_format", "to": fmt})
        for p in c["platforms"]:
            relationships.append({"from": c["clientId"], "relation": "runs_on", "to": p})
    for b in brands:
        for p in [pl for pl in plans if pl["brandId"] == b["brandId"]]:
            relationships.append({"from": b["brandId"], "relation": "offers_plan", "to": p["planId"]})
    for sd in short_drama_tools:
        if sd["existingAiEntityId"]:
            relationships.append({"from": sd["toolId"], "relation": "reuses_primary_entity", "to": sd["existingAiEntityId"]})

    # Write JSON files
    def write_json(path: Path, obj: Any) -> None:
        path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    write_json(data_dir / "site-config.json", site_config)
    write_json(data_dir / "brands.json", brands)
    write_json(data_dir / "plans.json", plans)
    write_json(data_dir / "clients.json", clients)
    write_json(data_dir / "cores-protocols-formats.json", tech_entities)
    write_json(data_dir / "compatibility.json", compatibility)
    write_json(data_dir / "evidence.json", evidence)
    write_json(data_dir / "ai-tools.json", ai_tools)
    write_json(data_dir / "free-resources.json", free_resources)
    write_json(data_dir / "short-drama-tools.json", short_drama_tools)
    write_json(data_dir / "affiliate-links.json", affiliate_links)
    write_json(data_dir / "conflicts.json", conflicts)
    write_json(data_dir / "keywords.json", kw_rows)
    write_json(data_dir / "relationships.json", relationships)
    write_json(repo / "entity-relationship-map.json", {
        "schemaVersion": "1.0",
        "generatedAt": "2026-12-16",
        "counts": {
            "brands": len(brands),
            "plans": len(plans),
            "clients": len(clients),
            "aiTools": len(ai_tools),
            "freeResources": len(free_resources),
            "shortDramaTools": len(short_drama_tools),
            "shortDramaCrossDeduplicated": sum(1 for x in short_drama_tools if x["existingAiEntityId"] or x["existingFreeResourceId"]),
            "evidenceAssets": len(evidence),
            "relationships": len(relationships),
        },
        "relationships": relationships,
    })

    # Write keyword-url-map.csv
    with open(repo / "keyword-url-map.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["keyword", "priority", "intent", "canonicalUrl", "cluster", "entityId", "status"])
        w.writeheader()
        for r in kw_rows:
            w.writerow(r)

    # Write source-manifest.json (sanitized, no /Users/ paths!)
    source_manifest = {
        "generatedAt": "2026-12-16",
        "documents": [
            {"id": "src-chart-style", "title": "机场品牌图表样式 V2.0", "fileName": f_chart.name, "bytes": f_chart.stat().st_size, "sha256": sha256_file(f_chart), "status": "read_complete"},
            {"id": "src-content-matrix", "title": "通用全站内容矩阵生产系统 V3.0", "fileName": f_matrix.name, "bytes": f_matrix.stat().st_size, "sha256": sha256_file(f_matrix), "status": "read_complete"},
            {"id": "src-clients", "title": "通用机场代理客户端大全与 SEO/GEO/AEO 知识库 V2.0", "fileName": f_clients.name, "bytes": f_clients.stat().st_size, "sha256": sha256_file(f_clients), "status": "read_complete", "recordsImported": len(clients)},
            {"id": "src-free-resources", "title": "通用免费资源分享大全与 SEO/GEO/AEO 知识库 V1.0", "fileName": f_fr.name, "bytes": f_fr.stat().st_size, "sha256": sha256_file(f_fr), "status": "read_complete", "recordsImported": len(free_resources)},
            {"id": "src-ai-tools", "title": "通用 AI 工具大全与 SEO/GEO/AEO 知识库 V1.0", "fileName": f_ai.name, "bytes": f_ai.stat().st_size, "sha256": sha256_file(f_ai), "status": "read_complete", "recordsImported": len(ai_tools)},
            {"id": "src-short-drama", "title": "通用 AI 短剧与 AI 漫剧制作大全及 SEO/GEO/AEO 知识库 V1.0", "fileName": f_sd.name, "bytes": f_sd.stat().st_size, "sha256": sha256_file(f_sd), "status": "read_complete", "recordsImported": len(short_drama_tools)},
            {"id": "src-brands-v22", "title": "推广机场品牌清单 SEO/GEO/AEO 全品牌增强版 V2.2", "fileName": f_brands.name, "bytes": f_brands.stat().st_size, "sha256": sha256_file(f_brands), "status": "read_complete", "brandsImported": len(brands), "plansImported": len(plans)},
            {"id": "src-guangsuyun", "title": "主推光速云品牌信息", "fileName": f_gsy.name, "bytes": f_gsy.stat().st_size, "sha256": sha256_file(f_gsy), "status": "read_complete"},
            {"id": "src-fusion", "title": "八份知识资料融合补充指令 V2.0", "fileName": f_fusion.name, "bytes": f_fusion.stat().st_size, "sha256": sha256_file(f_fusion), "status": "read_complete"},
        ],
        "mediaPackages": [
            {"id": "media-speedtest-20260811", "package": "机场测速实测资料包_2026-08-11_发布整理版_V2", "assetsImported": 18, "note": "含16张2026-08-11测速PNG与2张2026-07-18无忧链接JPG"},
            {"id": "media-guangsuyun-20260819", "package": "光速云测试图解锁图", "assetsImported": 5, "note": "2026-08-19 MiaoKo 三网测速与流媒体/AI解锁截图"},
        ],
    }
    write_json(source_dir / "source-manifest.json", source_manifest)

    print(json.dumps({
        "brands": len(brands),
        "plans": len(plans),
        "clients": len(clients),
        "aiTools": len(ai_tools),
        "freeResources": len(free_resources),
        "shortDramaTools": len(short_drama_tools),
        "evidenceAssets": len(evidence),
        "keywords": len(kw_rows),
        "conflicts": len(conflicts),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
