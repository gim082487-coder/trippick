#!/usr/bin/env python3
"""v113 사진 내려받기 — 위키미디어 커먼즈 원본을 images/v113_src/ 로 받고 메타를 남긴다.

    python3 tools/v113_download_photos.py
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v113_src"
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "trippick-guide-photo/1.0 (contact: gim082487@gmail.com)"}

PICK = {
    "malta.jpg": "File:Malta - Ghajnsielem - Comino - Blue Lagoon (Comino) 01 ies.jpg",
    "strasbourg.jpg": "File:Straßburg (Frankreich), Petite France -- 2011 -- 1759.jpg",
    "krakow.jpg": "File:Krakow - Wawel from Vistula - 4.jpg",
    "quebec.jpg": "File:Chateau Frontenac at dusk in Quebec City.jpg",
    "karuizawa.jpg": "File:Shiraito Falls (Nagano) 01.jpg",
}


def strip(html: str) -> str:
    return re.sub(r"<[^>]+>", "", html or "").strip()


def info(title: str) -> dict:
    params = {
        "action": "query", "format": "json", "titles": title,
        "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": "2600",
    }
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        d = json.loads(r.read().decode("utf-8"))
    page = next(iter(d["query"]["pages"].values()))
    ii = page["imageinfo"][0]
    md = ii.get("extmetadata") or {}
    return {
        "title": title,
        "artist": strip((md.get("Artist") or {}).get("value")),
        "license": (md.get("LicenseShortName") or {}).get("value"),
        "page": ii.get("descriptionurl"),
        "size": [ii.get("width"), ii.get("height")],
        "thumb": ii.get("thumburl") or ii.get("url"),
    }


def main() -> int:
    SRC.mkdir(parents=True, exist_ok=True)
    meta = {}
    for name, title in PICK.items():
        m = info(title)
        dest = SRC / name
        req = urllib.request.Request(m["thumb"], headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r:
            dest.write_bytes(r.read())
        meta[name] = {k: m[k] for k in ("title", "artist", "license", "page", "size")}
        print(f"  {name} {dest.stat().st_size//1024}KB | {m['license']} | {m['artist'][:50]} | {m['size']}")
    (ROOT / "tools" / "v113_photo_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
