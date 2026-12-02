#!/usr/bin/env python3
"""v83: 위키미디어 공용에서 신규 가이드 8편 히어로 사진 후보를 내려받는다.

    python3 tools/v83_fetch_photos.py

images/v83_src/<key>.jpg (1600px 썸네일)와 images/v83_src/credits.json 기록.
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v83_src"
API = "https://commons.wikimedia.org/w/api.php"

TOPICS = {
    "tokyo": "Tokyo Metro Ginza Line platform train",
    "louvre": "Louvre pyramid courtyard Paris",
    "sentosa": "Universal Studios Singapore globe entrance",
    "hankyu": "Hankyu Umeda Station platform Osaka",
    "guam": "Tumon Bay Guam beach",
    "banahills": "Golden Bridge Ba Na Hills Vietnam",
    "london": "London Underground ticket barrier Oyster",
    "sheungwan": "Hong Kong Macau Ferry Terminal Sheung Wan",
}
UA = {"User-Agent": "trippick-guide-builder/1.0 (contact: gim082487@gmail.com)"}


def api(params: dict) -> dict:
    q = urllib.parse.urlencode(params)
    req = urllib.request.Request(f"{API}?{q}", headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)


def search(term: str, limit: int = 12) -> list[dict]:
    d = api({
        "action": "query", "generator": "search",
        "gsrsearch": f"filetype:bitmap {term}", "gsrnamespace": "6", "gsrlimit": str(limit),
        "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": "1600",
        "format": "json",
    })
    out = []
    for page in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = (page.get("imageinfo") or [{}])[0]
        if not ii.get("thumburl"):
            continue
        meta = ii.get("extmetadata", {})
        out.append({
            "title": page.get("title"),
            "width": ii.get("width"), "height": ii.get("height"),
            "thumb": ii.get("thumburl"),
            "artist": re.sub("<[^>]+>", "", meta.get("Artist", {}).get("value", "")).strip(),
            "license": meta.get("LicenseShortName", {}).get("value", ""),
            "desc": re.sub("<[^>]+>", "", meta.get("ImageDescription", {}).get("value", ""))[:160],
        })
    return out


def main() -> int:
    SRC.mkdir(parents=True, exist_ok=True)
    credits = {}
    for key, term in TOPICS.items():
        cands = [c for c in search(term) if (c["width"] or 0) >= 1400 and c["height"] >= 900]
        print(f"[{key}] {term} — 후보 {len(cands)}")
        for c in cands[:4]:
            print("   ", c["title"], c["width"], c["height"], "|", c["artist"][:40], "|", c["license"])
        if not cands:
            continue
        pick = cands[0]
        dst = SRC / f"{key}.jpg"
        req = urllib.request.Request(pick["thumb"], headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r, dst.open("wb") as f:
            f.write(r.read())
        credits[key] = pick
        print(f"    → {dst.relative_to(ROOT)} {dst.stat().st_size // 1024}KB")
    (SRC / "credits.json").write_text(json.dumps(credits, ensure_ascii=False, indent=1) + "\n",
                                      encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
