#!/usr/bin/env python3
"""v123 사진 내려받기 — 위키미디어 커먼즈의 지정 파일에서 받아 images/v124_src/ 에 저장하고 메타를 남긴다.

    python3 tools/v124_download_photos.py
"""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v124_src"
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "trippick-guide-photo/1.0 (contact: gim082487@gmail.com)"}

# 저장 이름 → 커먼즈 파일명
FILES = {
    "naples.jpg": "File:Positano, Italia, 2023-03-26, DD 13.jpg",
    "tenerife.jpg": "File:Teide Volcano, Teide National Park, Tenerife, Canary Islands, Spain, December 2025.jpg",
    "guilin.jpg": "File:Yangshuo-Li-River-2019-Luka-Peternel.jpg",
    "toronto.jpg": "File:Sunset Toronto Skyline Panorama Crop from Snake Island.jpg",
    "mauritius.jpg": "File:Le Morne Beach with Le Morne Brabant Mountain in the background, Mauritius (53698223315).jpg",
}


def api(params: dict) -> dict:
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def strip(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


def info(title: str) -> dict:
    for attempt in range(5):
        try:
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
        except Exception as e:  # noqa: BLE001
            print(f"  … 재시도 {attempt + 1}: {e}")
        time.sleep(8)
    raise SystemExit(f"파일 정보를 못 받음: {title}")


def main() -> int:
    SRC.mkdir(parents=True, exist_ok=True)
    meta = {}
    for name, title in FILES.items():
        m = info(title)
        dest = SRC / name
        for attempt in range(4):
            try:
                req = urllib.request.Request(m["thumb"], headers=UA)
                with urllib.request.urlopen(req, timeout=180) as r:
                    dest.write_bytes(r.read())
                break
            except Exception as e:  # noqa: BLE001
                print(f"  … 다운로드 재시도 {name}: {e}")
                time.sleep(6)
        meta[name] = m
        print(f"{name}: {m['title']} | {m['artist']} | {m['license']} | {m['size']} | {dest.stat().st_size // 1024}KB")
        time.sleep(3)
    (SRC / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
