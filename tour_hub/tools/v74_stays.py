#!/usr/bin/env python3
"""v74 찐숙소 28곳 — 하와이(호놀룰루)·리스본·뮌헨·프라하·이스탄불·골드코스트·베이징 (7개 지역 × 4곳).

    python3 tools/v74_stays.py

트립닷컴 호텔 상세 페이지(HTTP 200, 2026-12-10~11 · 성인 2명 · KRW)에서 한국어명·영문명·주소·성급·평점·리뷰 수·1박 최저가를 읽고
대표 이미지를 images/stays/{region}-{id}.jpg (600×600) 로 저장한다. 결과: /workspace/v74_stays_scraped.json
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

CITY = {"hawaii": "757", "lisbon": "1231", "munich": "363", "prague": "1288",
        "istanbul": "532", "goldcoast": "1210", "beijing": "1"}
SEL = {
    "hawaii": ["729855", "1504760", "1460899", "1565894"],
    "lisbon": ["2150176", "2144967", "2560309", "2564068"],
    "munich": ["2543784", "2115418", "123335471", "2157535"],
    "prague": ["748860", "2546889", "78349630", "2195751"],
    "istanbul": ["2509594", "81422548", "744251", "3929075"],
    "goldcoast": ["737803", "72683167", "92037588", "82209022"],
    "beijing": ["80920781", "8986081", "127375463", "443694"],
}


def fetch(url: str) -> str:
    r = subprocess.run(["curl", "-sS", "-A", UA, "--max-time", "60", url], capture_output=True)
    return r.stdout.decode("utf-8", "ignore")


def unesc(s: str) -> str:
    return s.replace("\\u003c", "<").replace("\\u003e", ">").replace('\\"', '"').replace("&amp;", "&").strip()


def main() -> int:
    out = {}
    for region, ids in SEL.items():
        out[region] = []
        for hid in ids:
            url = (f"https://kr.trip.com/hotels/detail/?cityId={CITY[region]}&hotelId={hid}&curr=KRW"
                   f"&checkIn=2026-12-10&checkOut=2026-12-11&adult=2"
                   f"&Allianceid=11407530&SID=336341874&trip_sub1=stays_{region}_{hid}&trip_sub3=D21372570")
            html = fetch(url)
            name = re.search(r'"hotelName\\?":\\?"([^"\\]{2,60})', html)
            en = re.search(r'"hotelEnName\\?":\\?"([^"\\]{2,80})', html)
            addr = re.search(r'address\\":\\"([^"\\]{4,120})', html)
            star = re.search(r'\\"star\\":(\d)', html)
            score = re.search(r'ratingValue\\\\*":\\\\*"([\d.]+)', html)
            revs = re.search(r'reviewCount\\\\*":\\\\*"(\d+)', html)
            price = re.search(r'\\"answer\\":\\"KRW(\d+)\\"', html)
            ogm = re.search(r"(https://ak-d\.tripcdn\.com/images/[^\"'\\\s]+?\.(?:jpg|webp))", html)
            row = {
                "id": hid,
                "name": unesc(name.group(1)) if name else "",
                "en": unesc(en.group(1)).replace("-", " ") if en else "",
                "address": unesc(addr.group(1)) if addr else "",
                "star": int(star.group(1)) if star else None,
                "score": float(score.group(1)) if score else None,
                "reviews": int(revs.group(1)) if revs else None,
                "price": int(price.group(1)) if price else None,
                "img_src": ogm.group(1) if ogm else "",
                "http": 200 if len(html) > 100000 else len(html),
            }
            if row["img_src"]:
                dst = ROOT / "images" / "stays" / f"{region}-{hid}.jpg"
                tmp = ROOT / "images" / "stays" / f"_tmp_{hid}"
                subprocess.run(["curl", "-sS", "-A", UA, "--max-time", "60", "-o", str(tmp), row["img_src"]],
                               capture_output=True)
                try:
                    im = Image.open(tmp).convert("RGB")
                    w, h = im.size
                    s = min(w, h)
                    im = im.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2)).resize((600, 600), Image.LANCZOS)
                    im.save(dst, "JPEG", quality=82, optimize=True, progressive=True)
                    row["img"] = f"images/stays/{region}-{hid}.jpg"
                except Exception as e:  # noqa: BLE001
                    row["img_error"] = str(e)
                finally:
                    tmp.unlink(missing_ok=True)
            out[region].append(row)
            print(f'{region:10} {hid:>10} {row["http"]} {row["name"][:24]:24} | {row["score"]} {row["reviews"]} | '
                  f'{row["price"]} | {row["address"][:40]} | {row.get("img", "-")}')
            sys.stdout.flush()
    Path("/workspace/v74_stays_scraped.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
