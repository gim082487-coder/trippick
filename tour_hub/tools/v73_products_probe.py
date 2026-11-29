#!/usr/bin/env python3
"""v73 상품 조사 — 트립닷컴 액티비티 목록(서버 렌더)에서 상품 ID를 모으고, 각 상세 페이지에서 값 확인.

    python3 tools/v73_products_probe.py

결과: /workspace/v73_products_probe.json
"""
from __future__ import annotations

import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
AID = "Allianceid=11407530&SID=336341874"

PAGES = {
    "lisbon": "https://kr.trip.com/things-to-do/lisbon-district-1445871/",
    "munich": "https://kr.trip.com/things-to-do/experiences/munich/",
    "goldcoast": "https://kr.trip.com/things-to-do/experiences/goldcoast/",
    "paris": "https://kr.trip.com/things-to-do/experiences/paris/",
    "tokyo": "https://kr.trip.com/things-to-do/experiences/tokyo/",
    "fukuoka": "https://kr.trip.com/things-to-do/experiences/fukuoka/",
    "maldives": "https://kr.trip.com/things-to-do/experiences/maldives/",
    "cairo": "https://kr.trip.com/things-to-do/experiences/cairo/",
    "seville": "https://kr.trip.com/things-to-do/experiences/seville/",
    "banff": "https://kr.trip.com/things-to-do/experiences/banff/",
    "reykjavik": "https://kr.trip.com/things-to-do/experiences/reykjavik/",
    "elnido": "https://kr.trip.com/things-to-do/experiences/el-nido/",
}


def get(url: str) -> str:
    r = subprocess.run(["curl", "-sS", "-A", UA, "--max-time", "45", url], capture_output=True)
    return r.stdout.decode("utf-8", "ignore")


def detail(pid: str):
    url = f"https://kr.trip.com/things-to-do/detail/{pid}/?{AID}&trip_sub1=v73_{pid}&trip_sub3=D21285812"
    h = get(url)
    title = re.search(r"<title>([^<]*)</title>", h)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
    price = re.search(r'"price"\s*:\s*([\d.]+)', h)
    rating = re.search(r'ratingValue\\*":\\*"([\d.]+)', h.replace("\\\\", "")) or \
        re.search(r'"score"\s*:\s*"?([\d.]+)', h)
    revs = re.search(r'reviewCount\\*":\\*"(\d+)', h.replace("\\\\", ""))
    img = re.search(r"(https://ak-d\.tripcdn\.com/images/[^\"'\\\s]+?\.(?:jpg|webp))", h)
    return {
        "id": pid,
        "http": 200 if len(h) > 50000 else len(h),
        "title": (h1.group(1).strip() if h1 else (title.group(1).strip() if title else "")).replace("\n", " ")[:120],
        "price": int(float(price.group(1))) if price else None,
        "rating": float(rating.group(1)) if rating else None,
        "reviews": int(revs.group(1)) if revs else None,
        "img": img.group(1) if img else "",
        "url": url,
    }


def main() -> int:
    ids: dict[str, list[str]] = {}
    for k, u in PAGES.items():
        h = get(u)
        found = list(dict.fromkeys(re.findall(r"things-to-do/detail/(\d+)", h)))
        ids[k] = found[:26]
        print(k, len(h), len(found))
    all_ids = [(k, i) for k, v in ids.items() for i in v]
    print("total candidates", len(all_ids))
    out = {}
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(detail, i): k for k, i in all_ids}
        for f, k in futs.items():
            try:
                d = f.result()
            except Exception as e:  # noqa: BLE001
                print("ERR", e)
                continue
            out.setdefault(k, []).append(d)
    Path("/workspace/v73_products_probe.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, rows in out.items():
        print("==", k)
        for r in sorted(rows, key=lambda x: -(x["reviews"] or 0))[:10]:
            print(f'  {r["id"]} {r["http"]} {r["price"]} {r["rating"]} {r["reviews"]} | {r["title"][:60]}')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
