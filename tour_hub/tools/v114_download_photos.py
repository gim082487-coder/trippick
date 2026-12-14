#!/usr/bin/env python3
"""v114 사진 내려받기 — 위키미디어 커먼즈 원본을 images/v114_src/ 로 받고 메타를 남긴다.

    python3 tools/v114_download_photos.py
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v114_src"
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "trippick-guide-photo/1.0 (contact: gim082487@gmail.com)"}

PICK = {
    "tokyo_hp.jpg": "File:Warner Bros. Studio Tour Tokyo entrance (1) 2023-08-17.jpg",
    "shizuoka.jpg": "File:Mount Fuji from Nihondaira.JPG",
    "hallstatt.jpg": "File:Hallstatt village and mountain reflections on Lake Hallstatt, Austria.jpg",
    "aomori.jpg": "File:Sukayu Onsen Winter.jpg",
    "sagrada.jpg": "File:Nativity towers, Sagrada Familia, Barcelona 08.jpg",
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
            data = r.read()
        dest.write_bytes(data)
        m["file"] = name
        m["bytes"] = len(data)
        meta[name] = m
        print(f"  {name}: {len(data):,}B · {m['license']} · {m['artist'][:40]}")
    (ROOT / "images" / "v114_src" / "meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
