#!/usr/bin/env python3
"""Deterministic pre-scanner for Xiaohongshu (RedNote) graphic notes.

Zero third-party dependencies (Python 3 stdlib only). Inspects:
1. Copy constraints: title length (<= 20 chars), body length (<= 1000 chars),
   hashtag count (3-8 optimal), banned/shadowban words, and AI-slop phrases.
2. Image constraints: dimensions (PNG/JPEG header parsing), 3:4 aspect ratio
   consistency, minimum resolution (>= 720px width), and file size (<= 10 MB).

Usage:
  python3 audit_xhs_note.py --copy note.md --images ./out_cards
  python3 audit_xhs_note.py --copy note.md --json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import struct
import sys
from pathlib import Path
from typing import Any


BANNED_PATTERNS: list[tuple[str, str, str]] = [
    (
        "P0",
        "广告法绝对化用语",
        r"(?:全网最低|全网第一|绝对有效|100%有效|百分之百有效|国家级|顶级权威|史上最强|永久有效|万能通用|包过|必过|零风险|稳赚不赔|闭眼冲稳赚)",
    ),
    (
        "P0",
        "站外引流/限流敏感词",
        r"(?:加微信|加我微信|加V|加v|VX|vx|威信|微芯|绿泡泡|企微|进群领|私信发你微信|搜公众号|关注公众号|二维码扫码|淘宝搜|拼多多搜|抖音搜)",
    ),
    (
        "P0",
        "医疗/财经违规承诺",
        r"(?:根治|包治百病|药到病除|必涨|保本保收益|带你翻倍|稳赚|无脑买入|抄底必赚|内幕消息)",
    ),
    (
        "P1",
        "夸大/诱导互动风险词",
        r"(?:不转不是|不看后悔一辈子|全网疯传|一键三连|求点赞求收藏|点个赞再走|赶紧点赞收藏)",
    ),
]

AI_SLOP_PATTERNS: list[str] = [
    "不仅如此",
    "总而言之",
    "综上所述",
    "值得注意的是",
    "毫无疑问",
    "毋庸置疑",
    "显而易见",
    "赋能",
    "抓手",
    "闭环",
    "颠覆性",
    "全方位",
    "一站式",
    "深度解析",
    "维度",
    "底层逻辑",
    "颗粒度",
    "心智",
    "保姆级教程",
]

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def parse_png_size(data: bytes) -> tuple[int, int] | None:
    if len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", data[16:24])
        return int(w), int(h)
    return None


def parse_jpeg_size(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as f:
        if f.read(2) != b"\xff\xd8":
            return None
        while True:
            byte = f.read(1)
            if not byte:
                return None
            while byte != b"\xff":
                byte = f.read(1)
                if not byte:
                    return None
            while byte == b"\xff":
                byte = f.read(1)
                if not byte:
                    return None
            marker = byte[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                _ = f.read(3)  # length (2) + precision (1)
                dims = f.read(4)
                if len(dims) == 4:
                    h, w = struct.unpack(">HH", dims)
                    return int(w), int(h)
                return None
            if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
                continue
            seg_len_bytes = f.read(2)
            if len(seg_len_bytes) < 2:
                return None
            seg_len = struct.unpack(">H", seg_len_bytes)[0]
            if seg_len < 2:
                return None
            f.seek(seg_len - 2, os.SEEK_CUR)


def parse_webp_size(data: bytes) -> tuple[int, int] | None:
    if len(data) < 30 or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        return None
    chunk = data[12:16]
    if chunk == b"VP8X" and len(data) >= 30:
        w = 1 + int.from_bytes(data[24:27], "little")
        h = 1 + int.from_bytes(data[27:30], "little")
        return w, h
    if chunk == b"VP8 " and len(data) >= 30:
        w = struct.unpack("<H", data[26:28])[0] & 0x3FFF
        h = struct.unpack("<H", data[28:30])[0] & 0x3FFF
        return int(w), int(h)
    if chunk == b"VP8L" and len(data) >= 25:
        bits = struct.unpack("<I", data[21:25])[0]
        w = (bits & 0x3FFF) + 1
        h = ((bits >> 14) & 0x3FFF) + 1
        return int(w), int(h)
    return None


def get_image_dimensions(path: Path) -> tuple[int, int] | None:
    ext = path.suffix.lower()
    try:
        if ext == ".png":
            return parse_png_size(path.read_bytes()[:32])
        if ext in (".jpg", ".jpeg"):
            return parse_jpeg_size(path)
        if ext == ".webp":
            return parse_webp_size(path.read_bytes()[:64])
    except OSError:
        return None
    return None


def extract_copy_fields(copy_path: Path) -> tuple[str, str, list[str]]:
    raw = copy_path.read_text(encoding="utf-8").strip()
    if copy_path.suffix.lower() == ".json":
        obj = json.loads(raw)
        title = str(obj.get("title", "")).strip()
        body = str(obj.get("body", obj.get("content", ""))).strip()
        tags = obj.get("tags", obj.get("hashtags", []))
        if isinstance(tags, str):
            tags = re.findall(r"#([^\s#\[\]]+)", tags)
        return title, body, [str(t).lstrip("#").strip() for t in tags if str(t).strip()]

    lines = [line.rstrip() for line in raw.splitlines()]
    title = ""
    body_lines: list[str] = []
    for line in lines:
        stripped = line.strip()
        if not title and stripped:
            m = re.match(r"^(?:#\s+|标题[:：]\s*|Title[:：]\s*)(.+)$", stripped, re.IGNORECASE)
            if m:
                title = m.group(1).strip()
                continue
            title = stripped
            continue
        body_lines.append(line)

    body_text = "\n".join(body_lines).strip()
    tags = re.findall(r"#([^\s#\[\]，。！？、]+)", raw)
    return title, body_text, tags


def audit_copy(copy_path: Path) -> dict[str, Any]:
    title, body, tags = extract_copy_fields(copy_path)
    full_text = f"{title}\n{body}"
    findings: list[dict[str, str]] = []

    title_len = len(title)
    if title_len == 0:
        findings.append({"severity": "P0", "category": "标题缺失", "detail": "未检测到标题内容。"})
    elif title_len > 20:
        findings.append(
            {
                "severity": "P0",
                "category": "标题超长",
                "detail": f"当前标题 {title_len} 字，超过小红书 20 字上限，会被截断或无法发布。",
            }
        )
    elif title_len < 6:
        findings.append(
            {
                "severity": "P1",
                "category": "标题偏短",
                "detail": f"当前标题仅 {title_len} 字，信息量与搜索词承载偏弱，建议 10-19 字。",
            }
        )

    body_len = len(body)
    if body_len > 1000:
        findings.append(
            {
                "severity": "P0",
                "category": "正文超长",
                "detail": f"正文 {body_len} 字，超过小红书 1000 字上限。",
            }
        )
    elif body_len == 0:
        findings.append({"severity": "P1", "category": "正文为空", "detail": "未检测到正文内容。"})

    tag_count = len(tags)
    if tag_count == 0:
        findings.append(
            {
                "severity": "P1",
                "category": "缺少标签",
                "detail": "未检测到 #话题标签，建议配置 4-7 个分层搜索标签。",
            }
        )
    elif tag_count > 10:
        findings.append(
            {
                "severity": "P1",
                "category": "标签过多",
                "detail": f"检测到 {tag_count} 个标签，超过 10 个易触发堆砌降权，建议精简到 4-7 个。",
            }
        )

    for severity, category, pattern in BANNED_PATTERNS:
        hits = sorted(set(re.findall(pattern, full_text)))
        if hits:
            findings.append(
                {
                    "severity": severity,
                    "category": category,
                    "detail": f"命中高风险词：{', '.join(hits)}",
                }
            )

    slop_hits = [w for w in AI_SLOP_PATTERNS if w in full_text]
    if slop_hits:
        findings.append(
            {
                "severity": "P1",
                "category": "AI 味高频词",
                "detail": f"检测到 {len(slop_hits)} 个 AI 腔表达：{', '.join(slop_hits)}",
            }
        )

    return {
        "file": str(copy_path),
        "title": title,
        "title_len": title_len,
        "body_len": body_len,
        "tag_count": tag_count,
        "tags": tags,
        "findings": findings,
    }


def audit_images(images_target: Path) -> dict[str, Any]:
    if images_target.is_file():
        files = [images_target]
    else:
        files = sorted(
            p for p in images_target.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS
        )

    items: list[dict[str, Any]] = []
    findings: list[dict[str, str]] = []
    ratios: list[float] = []

    if not files:
        findings.append(
            {
                "severity": "P0",
                "category": "未找到图片",
                "detail": f"在 {images_target} 中未找到 PNG/JPG/WEBP 图片。",
            }
        )
        return {"count": 0, "images": [], "findings": findings}

    if len(files) > 18:
        findings.append(
            {
                "severity": "P0",
                "category": "图片数量超限",
                "detail": f"当前 {len(files)} 张图，超过小红书单篇 18 张上限。",
            }
        )

    for idx, img in enumerate(files, start=1):
        size_mb = round(img.stat().st_size / (1024 * 1024), 2)
        dims = get_image_dimensions(img)
        entry: dict[str, Any] = {
            "index": idx,
            "name": img.name,
            "size_mb": size_mb,
            "width": dims[0] if dims else None,
            "height": dims[1] if dims else None,
            "ratio": round(dims[0] / dims[1], 3) if dims and dims[1] else None,
        }
        items.append(entry)

        if size_mb > 10.0:
            findings.append(
                {
                    "severity": "P0",
                    "category": "单图体积过大",
                    "detail": f"{img.name} 为 {size_mb} MB（> 10 MB），建议压缩后再上传。",
                }
            )
        if not dims:
            findings.append(
                {
                    "severity": "P0",
                    "category": "图片头解析失败",
                    "detail": f"无法读取 {img.name} 分辨率，文件可能损坏。",
                }
            )
            continue

        w, h = dims
        ratio = w / h if h else 0.0
        ratios.append(ratio)

        if w < 720:
            findings.append(
                {
                    "severity": "P0",
                    "category": "清晰度不足",
                    "detail": f"{img.name} 尺寸 {w}x{h}，宽度低于 720px，小红书压缩后会发糊。",
                }
            )
        if not (0.72 <= ratio <= 0.78 or 0.97 <= ratio <= 1.03):
            findings.append(
                {
                    "severity": "P1",
                    "category": "画幅非主流比例",
                    "detail": f"{img.name} 尺寸 {w}x{h}（宽高比 {ratio:.2f}），建议统一为 3:4（0.75，如 1080x1440）。",
                }
            )

    if len(ratios) >= 2 and (max(ratios) - min(ratios)) > 0.04:
        findings.append(
            {
                "severity": "P1",
                "category": "系列画幅不统一",
                "detail": f"本组图片宽高比跨度 {min(ratios):.2f} ~ {max(ratios):.2f}，滑动时会跳变裁切。",
            }
        )

    return {"count": len(files), "images": items, "findings": findings}


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic Xiaohongshu graphic note pre-scanner.")
    parser.add_argument("--copy", type=Path, help="Path to note copy (.md, .txt, or .json)")
    parser.add_argument("--images", type=Path, help="Path to rendered slide directory or single image")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output JSON summary")
    args = parser.parse_args()

    if not args.copy and not args.images:
        parser.error("Provide at least one of --copy or --images.")

    report: dict[str, Any] = {"copy": None, "images": None, "summary": {}}
    all_findings: list[dict[str, str]] = []

    if args.copy:
        if not args.copy.exists():
            print(f"ERROR: copy file not found: {args.copy}", file=sys.stderr)
            return 2
        report["copy"] = audit_copy(args.copy)
        all_findings.extend(report["copy"]["findings"])

    if args.images:
        if not args.images.exists():
            print(f"ERROR: images path not found: {args.images}", file=sys.stderr)
            return 2
        report["images"] = audit_images(args.images)
        all_findings.extend(report["images"]["findings"])

    p0_count = sum(1 for f in all_findings if f["severity"] == "P0")
    p1_count = sum(1 for f in all_findings if f["severity"] == "P1")
    report["summary"] = {
        "p0": p0_count,
        "p1": p1_count,
        "status": "FAIL" if p0_count > 0 else ("WARN" if p1_count > 0 else "PASS"),
    }

    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"=== XHS Note Pre-Scan: {report['summary']['status']} (P0={p0_count}, P1={p1_count}) ===")
        if report["copy"]:
            c = report["copy"]
            print(
                f"[Copy] title_len={c['title_len']}/20 | body_len={c['body_len']}/1000 | tags={c['tag_count']}"
            )
        if report["images"]:
            im = report["images"]
            print(f"[Images] count={im['count']}")
            for item in im["images"]:
                print(
                    f"  - #{item['index']:02d} {item['name']}: {item['width']}x{item['height']} "
                    f"(ratio={item['ratio']}, {item['size_mb']}MB)"
                )
        if all_findings:
            print("\nFindings:")
            for f in all_findings:
                print(f"  [{f['severity']}] {f['category']}: {f['detail']}")
        else:
            print("\nNo deterministic P0/P1 issues detected.")

    return 1 if p0_count > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
