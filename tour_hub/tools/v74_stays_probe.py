#!/usr/bin/env python3
"""v74 숙소 후보 조사 — 트립닷컴 도시 호텔 목록(SEO)에서 카드(이름·평점·리뷰·1박 최저가)를 읽는다.

    python3 tools/v74_stays_probe.py

결과: /workspace/v74_stays_probe.json
"""
from __future__ import annotations

import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

PAGES = {
    "hawaii": ("honolulu", "757"),
    "lisbon": ("lisbon", "1231"),
    "munich": ("munich", "363"),
    "prague": ("prague", "1288"),
    "istanbul": ("istanbul", "532"),
    "goldcoast": ("gold-coast", "1210"),
    "beijing": ("beijing", "1"),
}


def get(url: str) -> str:
    r = subprocess.run(["curl", "-sSL", "-A", UA, "--max-time", "60", url], capture_output=True)
    return r.stdout.decode("utf-8", "ignore")


def parse(h: str):
    cards = []
    for m in re.finditer(r'<a href="(https://kr\.trip\.com/hotels/[a-z-]+-hotel-detail-(\d+)/[^"]*)"[^>]*class="Template-Grid-Hotel-Cards-hotel-card"', h):
        url, hid = m.group(1), m.group(2)
        seg = h[m.end():m.end() + 4000]
        name = re.search(r'alt="([^"]{2,80})"', seg)
        score = re.search(r'rating-score">([\d.]+)<', seg)
        revs = re.search(r'rating-review[^>]*>\(?\s*([\d,]+)', seg)
        price = re.search(r'([\d,]{4,})\s*원', seg)
        cards.append({
            "id": hid, "url": url,
            "name": name.group(1).strip() if name else "",
            "score": score.group(1) if score else None,
            "reviews": revs.group(1).replace(",", "") if revs else None,
            "price": price.group(1).replace(",", "") if price else None,
        })
    return cards


def main() -> int:
    out = {}
    def job(item):
        key, (slug, cid) = item
        url = f"https://kr.trip.com/hotels/{slug}-hotels-list-{cid}/"
        h = get(url)
        return key, url, parse(h)

    with ThreadPoolExecutor(max_workers=4) as ex:
        for key, url, cards in ex.map(job, PAGES.items()):
            out[key] = {"listUrl": url, "cards": cards}
            print(f"== {key} {url} cards={len(cards)}")
            for c in cards[:12]:
                print(f'   {c["id"]:>10} {c["score"]} {c["reviews"]:>6} {c["price"]:>8} | {c["name"][:44]}')
    Path("/workspace/v74_stays_probe.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
