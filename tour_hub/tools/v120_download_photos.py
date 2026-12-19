#!/usr/bin/env python3
"""v120 사진 내려받기 — 위키미디어 커먼즈의 지정 파일에서 받아 images/v120_src/ 에 저장하고 메타를 남긴다.

    python3 tools/v120_download_photos.py

검색 API(cirrussearch)가 2026-12-19 오후 "too busy"로 자주 막혀, 골라 둔 파일명으로 직접 받는다.
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v120_src"
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "trippick-guide-photo/1.0 (contact: gim082487@gmail.com)"}

# 저장 이름 → 커먼즈 파일명
FILES = {
    "uyuni.jpg": "File:Reflection on the Salar de Uyuni, bolivia.jpg",
    "xiamen.jpg": "File:Gulangyu Island 20191130144138.jpg",
    "bhutan.jpg": "File:Bhutan-Paro-136-Taktshang-Tigernest-gje.jpg",
    "borabora.jpg": "File:Bora Bora - Mt Otemanu.jpg",
    "serengeti.jpg": "File:Great Migration in Kogatende, Serengeti by Tanzania GET Safaris.jpg",
}


def api(params: dict) -> dict:
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def strip(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


def info(title: str) -> dict:
    for attempt in range(4):
        d = api({
            "action": "query", "format": "json", "titles": title,
            "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": "2600",
        })
        pages = list((d.get("query") or {}).get("pages", {}).values())
        if pages and "imageinfo" in pages[0]:
            p = pages[0]
            ii = p["imageinfo"][0]
            md = ii.get("extmetadata") or {}
            return {
                "title": p["title"],
                "artist": strip((md.get("Artist") or {}).get("value")),
                "license": (md.get("LicenseShortName") or {}).get("value") or "",
                "page": ii.get("descriptionurl"),
                "size": [ii.get("width"), ii.get("height")],
                "thumb": ii.get("thumburl") or ii.get("url"),
            }
        time.sleep(8)
    raise SystemExit(f"파일 정보를 못 받음: {title}")


def main() -> int:
    SRC.mkdir(parents=True, exist_ok=True)
    meta = {}
    for name, title in FILES.items():
        m = info(title)
        dest = SRC / name
        req = urllib.request.Request(m["thumb"], headers=UA)
        with urllib.request.urlopen(req, timeout=180) as r:
            dest.write_bytes(r.read())
        meta[name] = m
        print(f"{name}: {m['title']} | {m['artist']} | {m['license']} | {m['size']} | {dest.stat().st_size//1024}KB")
        time.sleep(3)
    (SRC / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
