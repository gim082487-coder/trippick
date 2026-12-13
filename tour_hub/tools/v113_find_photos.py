#!/usr/bin/env python3
"""v113 사진 후보 — 위키미디어 커먼즈에서 목적지 사진을 찾아 라이선스·저자·크기를 확인한다.

    python3 tools/v113_find_photos.py

다운로드는 하지 않고 후보만 출력한다(고른 뒤 v113_download_photos.py).
"""
from __future__ import annotations

import json
import urllib.parse
import urllib.request

QUERIES = {
    "malta": "Blue Lagoon Comino Malta",
    "strasbourg": "Petite France Strasbourg",
    "krakow": "Wawel Castle Krakow Vistula",
    "quebec": "Chateau Frontenac Quebec City",
    "karuizawa": "Shiraito Falls Karuizawa",
}

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "trippick-guide-photo/1.0 (contact: gim082487@gmail.com)"}


def get(params: dict) -> dict:
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))


def search(term: str, limit: int = 12) -> list[dict]:
    d = get({
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": f"filetype:bitmap {term}", "gsrnamespace": "6", "gsrlimit": str(limit),
        "prop": "imageinfo", "iiprop": "url|size|extmetadata",
        "iiurlwidth": "1600",
    })
    out = []
    for p in (d.get("query", {}).get("pages") or {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        md = ii.get("extmetadata") or {}
        out.append({
            "title": p.get("title"),
            "w": ii.get("width"), "h": ii.get("height"),
            "license": (md.get("LicenseShortName") or {}).get("value"),
            "artist": (md.get("Artist") or {}).get("value"),
            "url": ii.get("url"),
            "page": ii.get("descriptionurl"),
        })
    return sorted(out, key=lambda x: -(x["w"] or 0))


def main() -> int:
    for key, term in QUERIES.items():
        print(f"=== {key}: {term}")
        for c in search(term):
            if (c["w"] or 0) < 1800:
                continue
            artist = (c["artist"] or "")[:60].replace("\n", " ")
            print(f"  {c['w']}x{c['h']} | {c['license']} | {artist} | {c['title']}")
            print(f"    {c['page']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
