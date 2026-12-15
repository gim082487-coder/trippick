#!/usr/bin/env python3
"""v115 사진 내려받기 — 위키미디어 커먼즈에서 검색으로 골라 images/v115_src/ 에 받고 메타를 남긴다.

    python3 tools/v115_download_photos.py

커먼즈 API 로 키워드 검색 → 폭 2,000px 이상 첫 파일을 고른다(라이선스·저작자 메타 함께 저장).
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v115_src"
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "trippick-guide-photo/1.0 (contact: gim082487@gmail.com)"}

# 저장 이름 → (검색어, 선호 파일명 조각)
PICK = {
    "cinque_terre.jpg": ("Monterosso al Mare Cinque Terre", ("monterosso",)),
    "mallorca.jpg": ("Port de Sóller Mallorca", ("soller", "sóller", "port")),
    "koh_samui.jpg": ("Ang Thong National Marine Park", ("ang", "thong")),
    "cairns.jpg": ("Great Barrier Reef Cairns aerial", ("reef", "cairns")),
    "georgia.jpg": ("Gergeti Trinity Church Kazbegi", ("gergeti", "trinity")),
}


def get(params: dict) -> dict:
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def strip(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


def search(query: str, hints: tuple[str, ...]) -> dict:
    d = get({
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": f"filetype:bitmap {query}", "gsrnamespace": "6", "gsrlimit": "30",
        "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": "2600",
    })
    pages = list((d.get("query") or {}).get("pages", {}).values())
    cands = []
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii.get("thumburl"):
            continue
        w, h = ii.get("width") or 0, ii.get("height") or 0
        if w < 2000 or h < 1200 or w < h:  # 가로 사진만
            continue
        md = ii.get("extmetadata") or {}
        lic = (md.get("LicenseShortName") or {}).get("value") or ""
        title = p["title"]
        score = 0
        low = title.lower()
        if any(x in low for x in hints):
            score += 2
        if "cc" in lic.lower() or "public domain" in lic.lower() or "cc0" in lic.lower():
            score += 1
        cands.append((score, -w, title, ii, md, lic))
    if not cands:
        raise SystemExit(f"검색 결과 없음: {query}")
    cands.sort(reverse=True)
    _, _, title, ii, md, lic = cands[0]
    return {
        "title": title,
        "artist": strip((md.get("Artist") or {}).get("value")),
        "license": lic,
        "page": ii.get("descriptionurl"),
        "size": [ii.get("width"), ii.get("height")],
        "thumb": ii.get("thumburl") or ii.get("url"),
    }


def main() -> int:
    SRC.mkdir(parents=True, exist_ok=True)
    meta = {}
    for name, (query, hints) in PICK.items():
        m = search(query, hints)
        dest = SRC / name
        req = urllib.request.Request(m["thumb"], headers=UA)
        with urllib.request.urlopen(req, timeout=180) as r:
            dest.write_bytes(r.read())
        meta[name] = m
        print(f"{name}: {m['title']} | {m['artist']} | {m['license']} | {m['size']}")
    (SRC / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
