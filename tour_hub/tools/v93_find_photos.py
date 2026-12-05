#!/usr/bin/env python3
"""v93 사진 후보 검색 — 위키미디어 커먼즈에서 파일 제목 후보를 찾는다."""
from __future__ import annotations

import json
import subprocess
import sys
import urllib.parse

API = "https://commons.wikimedia.org/w/api.php"
UA = "trippick-guide-builder/1.0 (contact: gim082487@gmail.com)"


def search(term: str, n: int = 6) -> list[str]:
    q = urllib.parse.urlencode({
        "action": "query", "generator": "search", "gsrsearch": f"filetype:bitmap {term}",
        "gsrnamespace": "6", "gsrlimit": str(n), "prop": "imageinfo",
        "iiprop": "url|size", "format": "json"})
    out = subprocess.run(["curl", "-s", "--max-time", "60", "-A", UA, f"{API}?{q}"],
                         capture_output=True, text=True).stdout
    try:
        d = json.loads(out)
    except json.JSONDecodeError:
        return []
    pages = (d.get("query", {}).get("pages") or {})
    res = []
    for p in pages.values():
        ii = (p.get("imageinfo") or [{}])[0]
        w, h = ii.get("width", 0), ii.get("height", 0)
        if w and h and w >= 1400 and w / h > 1.2:
            res.append(f"{p['title'][5:]}  ({w}x{h})")
    return res


for t in sys.argv[1:]:
    print("##", t)
    for x in search(t):
        print("   ", x)
