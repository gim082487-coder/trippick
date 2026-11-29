#!/usr/bin/env python3
"""v74 상품 조사 — 트립닷컴 액티비티 도시 목록(서버 렌더 JSON-LD)에서 상품 후보를 모은다.

    python3 tools/v74_products_probe.py

결과: /workspace/v74_products_probe.json
목록 페이지의 ItemList(Product) JSON-LD 에서 상품 ID·한국어명·KRW 최저가·평점·리뷰수를 읽는다.
상세 페이지 확인은 tools/apply_v74_products.py 에서 한다.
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
    "okinawa": "naha",
    "okinawa_north": "okinawa-main-island",
    "bali": "bali",
    "chiangmai": "chiangmai",
    "phuquoc": "duong-dong",
    "cebu": "cebu",
    "sydney": "sydney",
    "dubai": "dubai",
    "newyork": "newyork",
    "nagoya": "nagoya",
    "istanbul": "istanbul",
    "cappadocia": "goreme",
    "prague": "prague",
    "london": "london",
    "barcelona": "barcelona",
    "hongkong": "hongkong",
}


def get(url: str) -> str:
    r = subprocess.run(["curl", "-sSL", "-A", UA, "--max-time", "60", url], capture_output=True)
    return r.stdout.decode("utf-8", "ignore")


def harvest(slug: str):
    url = f"https://kr.trip.com/things-to-do/experiences/{slug}/"
    h = get(url)
    rows = []
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        try:
            d = json.loads(m.group(1))
        except Exception:  # noqa: BLE001
            continue
        for it in d.get("itemListElement", []) or []:
            p = it.get("item") or {}
            if p.get("@type") != "Product":
                continue
            ar = p.get("aggregateRating") or {}
            off = p.get("offers") or {}
            pid = re.search(r"detail/(\d+)", p.get("url", ""))
            rows.append({
                "id": pid.group(1) if pid else "",
                "title": p.get("name", ""),
                "price": off.get("price"),
                "rating": ar.get("ratingValue"),
                "reviews": ar.get("reviewCount"),
                "img": p.get("image", ""),
                "listUrl": url,
            })
    return slug, len(h), rows


def main() -> int:
    out = {}
    with ThreadPoolExecutor(max_workers=5) as ex:
        for slug, size, rows in ex.map(harvest, PAGES.values()):
            out[slug] = rows
            print(f"{slug:16} html={size:8} products={len(rows)}")
    Path("/workspace/v74_products_probe.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    seen = set()
    for slug, rows in out.items():
        print("==", slug)
        for r in sorted(rows, key=lambda x: -(x["reviews"] or 0))[:12]:
            print(f'  {r["id"]:>10} {r["price"]:>8} {r["rating"]} {r["reviews"]:>6} | {r["title"][:70]}')
            seen.add(r["id"])
    print("unique", len(seen))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
