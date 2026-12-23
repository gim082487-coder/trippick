#!/usr/bin/env python3
"""v124 라이브 확인 — 사이트맵 563 URL 전수 200, 신규 5편, /switzerland 허브 수정, 스위스 요금 정비, link_boost 카드.

    python3 tools/v124_live_check.py

결과는 trippick_repo/v124_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v124_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "naples-amalfi-positano-capri-4n5d-guide",
    "tenerife-costa-adeje-teide-5n7d-guide",
    "guilin-yangshuo-longji-3n4d-guide",
    "toronto-niagara-falls-4n5d-guide",
    "mauritius-port-louis-le-morne-5n7d-guide",
]
SWISS_KEEP = [
    "switzerland-travel-tips-saving-guide",
    "swiss-interlaken-grindelwald-first-guide",
    "switzerland-jungfrau-zermatt-pass",
    "swiss-travel-pass-vs-half-fare-guide",
]
WRONG = "hallstatt-salzkammergut-daytrip-guide"
fails: list[str] = []


def get(url: str, tries: int = 3) -> tuple[int, str]:
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read().decode("utf-8", "ignore")
        except urllib.error.HTTPError as e:
            return e.code, e.read(500).decode("utf-8", "ignore")
        except Exception:
            if i == tries - 1:
                return 0, ""
            time.sleep(2)
    return 0, ""


def head(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return {k.lower(): v for k, v in r.headers.items()}


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def main() -> int:
    print("[1] 사이트맵 반영 대기·전수")
    urls: list[str] = []
    for i in range(24):
        code, xml = get(f"{SITE}/sitemap.xml")
        urls = re.findall(r"<loc>([^<]+)</loc>", xml)
        if len(urls) == 563:
            break
        print(f"  … sitemap {len(urls)} URL (기대 563) — 30초 대기 ({i + 1}/24)")
        time.sleep(30)
    check(len(urls) == 563 and len(set(urls)) == 563,
          f"sitemap {len(urls)} URL (기대 563, 중복 {len(urls) - len(set(urls))})")
    bad = []
    for u in urls:
        c, _ = get(u, tries=2)
        if c != 200:
            bad.append((u, c))
    check(not bad, f"전수 HTTP 200 (실패 {len(bad)} {bad[:3]})")

    print("[2] 사이트맵 헤더·홈")
    for name in ("sitemap-index.xml", "sitemap.xml", "sitemap-guides.xml", "sitemap-hubs.xml", "sitemap-core.xml"):
        try:
            h = head(f"{SITE}/{name}")
            check("x-robots-tag" not in h, f"/{name} X-Robots-Tag 없음")
        except Exception as e:
            check(False, f"/{name} 헤더 확인 실패 {e}")
    try:
        h = head(f"{SITE}/")
        check(h.get("x-robots-tag") == "index, follow", "홈 X-Robots-Tag: index, follow 유지")
    except Exception as e:
        check(False, f"홈 헤더 확인 실패 {e}")

    print("[3] 신규 5편·/switzerland 허브")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, hub = get(f"{SITE}/switzerland")
    check(c == 200 and len(hub.encode()) > 50000, f"/switzerland {c} · {len(hub.encode()):,}B")
    for tok in SWISS_KEEP:
        check(f"guides/{tok}" in hub, f"/switzerland 라이브 가이드 링크 {tok[:26]}")
    for tok in ("관련 가이드 4편", '"numberOfItems":4', "225.60프랑"):
        check(tok in hub, f"/switzerland 라이브 문구 {tok}")
    check(WRONG not in hub, "/switzerland 에 할슈타트 오연결 없음")
    c, hs = get(f"{SITE}/guides/{WRONG}")
    check(c == 200 and 'href="../switzerland"' not in hs, f"{WRONG} → ../switzerland 링크 제거")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("509편" in home, "홈 ‘가이드 509편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("509편" in gidx, "/guides/ 509편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")
    c, cities = get(f"{SITE}/cities/")
    check(c == 200 and "switzerland" in cities, "/cities/ 스위스 링크 유지")

    print("[5] 신규 5편 수치 라이브 + 스위스 정비")
    checks = {
        NEW[0]: ["쉥겐 90/180일 무비자", "Alibus", "€3.30", "€4.60", "€20", "€11.68", "€17.40", "1,432.66원", "3,872,952", "약 387만 원"],
        NEW[1]: ["40·711", "€3.70", "€43", "€15", "€44", "€78", "5,267,279", "약 527만 원", "22.8℃"],
        NEW[2]: ["2028년 12월 31일", "30일 무비자", "215위안", "320위안", "80위안", "100위안", "198.93원", "2,002,812", "약 200만 원"],
        NEW[3]: ["eTA", "CA$7", "CA$9.25", "CA$47", "CA$134.96", "CA$40", "CA$70", "6,092,582", "약 609만 원"],
        NEW[4]: ["무비자 90일", "Rs 2,500", "Rs 3,500", "Rs 800", "Rs 1,600", "Rs 1,950", "28.07원", "5,470,081", "약 547만 원"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")
    c, fi = get(f"{SITE}/guides/swiss-interlaken-grindelwald-first-guide")
    check(c == 200 and "120프랑" not in fi and "150프랑" in fi, "피르스트 가이드 라이브 150프랑 정정")
    c, jf = get(f"{SITE}/guides/switzerland-jungfrau-zermatt-pass")
    check(c == 200 and "225.60프랑" in jf and "112.80프랑" in jf and "100.60프랑부터" not in jf,
          "융프라우 가이드 라이브 겨울 운임 통일")
    c, st = get(f"{SITE}/guides/switzerland-travel-tips-saving-guide")
    check(c == 200 and "281프랑" not in st and "225.60프랑" in st, "스위스 꿀팁 라이브 281프랑 정정")

    print("[6] link_boost 카드 라이브")
    boost = {
        "rome-south-italy-daytrip-guide": ["이 주제 더 보기", NEW[0]],
        "italy-travel-tips-zlt-pickpocket-guide": ["이 주제 더 보기", NEW[0]],
        "italy-florence-uffizi-duomo-ticket-guide": ["이 주제 더 보기", NEW[0]],
        "europe-switzerland-italy-rail-luggage-guide": ["이 주제 더 보기", NEW[0]],
        "spain-barcelona-madrid": ["이 주제 더 보기", NEW[1]],
        "barcelona-gaudi-montserrat-3n4d-guide": ["이 주제 더 보기", NEW[1]],
        "spain-andalusia-seville-granada": ["이 주제 더 보기", NEW[1]],
        "flight-cheap-booking-baggage": ["이 주제 더 보기", NEW[1], NEW[2], NEW[3], NEW[4]],
        "xiamen-gulangyu-2n3d-guide": ["이 주제 더 보기", NEW[2]],
        "hangzhou-2n3d-westlake-highspeed-rail-guide": ["이 주제 더 보기", NEW[2]],
        "beijing-3n4d-course": ["이 주제 더 보기", NEW[2]],
        "quebec-montreal-old-quebec-4n5d-guide": ["이 주제 더 보기", NEW[3]],
        "newyork-usa-travel-tips-tipping-guide": ["이 주제 더 보기", NEW[3]],
        "flight-delay-card-lost-emergency": ["이 주제 더 보기", NEW[3], NEW[4]],
        "seychelles-mahe-praslin-ladigue-5n7d-guide": ["이 주제 더 보기", NEW[4]],
        "travel-card-packing-guide": ["이 주제 더 보기", NEW[4]],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v124_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v124_live_check] PASS — 563 URL 전부 200 · 사이트맵 헤더 정상 · 신규 5편·스위스 정비·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
