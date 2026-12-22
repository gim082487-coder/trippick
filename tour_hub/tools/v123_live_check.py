#!/usr/bin/env python3
"""v123 라이브 확인 — 사이트맵 558 URL 전수 200, 신규 5편, /amsterdam 허브 수정, link_boost 카드.

    python3 tools/v123_live_check.py

결과는 trippick_repo/v123_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v123_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "azerbaijan-baku-3n4d-guide",
    "armenia-yerevan-3n4d-guide",
    "colombia-bogota-cartagena-5n7d-guide",
    "seychelles-mahe-praslin-ladigue-5n7d-guide",
    "brazil-rio-iguazu-5n7d-guide",
]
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
        if len(urls) == 558:
            break
        print(f"  … sitemap {len(urls)} URL (기대 558) — 30초 대기 ({i + 1}/24)")
        time.sleep(30)
    check(len(urls) == 558 and len(set(urls)) == 558,
          f"sitemap {len(urls)} URL (기대 558, 중복 {len(urls) - len(set(urls))})")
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

    print("[3] 신규 5편·/amsterdam 허브")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, hub = get(f"{SITE}/amsterdam")
    check(c == 200 and len(hub.encode()) > 50000, f"/amsterdam {c} · {len(hub.encode()):,}B")
    for tok in ("guides/amsterdam-i-amsterdam-city-card-vs-gvb-guide",
                "guides/amsterdam-canal-cruise-anne-frank-vangogh-guide",
                "관련 가이드 2편", '"numberOfItems":2'):
        check(tok in hub, f"/amsterdam 라이브 문구 {tok}")
    check("poland-krakow" not in hub and "helsinki-tallinn" not in hub,
          "/amsterdam 에 폴란드·헬싱키 오연결 없음")
    for s in ("poland-krakow-warsaw-auschwitz-3n4d-guide", "helsinki-tallinn-ferry-2n3d-guide"):
        c, pg = get(f"{SITE}/guides/{s}")
        check(c == 200 and 'href="../amsterdam"' not in pg, f"{s} → ../amsterdam 링크 제거")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("504편" in home, "홈 ‘가이드 504편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("504편" in gidx, "/guides/ 504편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")
    c, cities = get(f"{SITE}/cities/")
    check(c == 200 and "amsterdam" in cities, "/cities/ 암스테르담 링크 유지")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["무비자 3회·1회 30일", "1.30 AZN", "19 AZN", "24 AZN", "25 AZN", "35 AZN", "784.31원", "2,802,466", "약 280만 원"],
        NEW[1]: ["180일", "500드람", "150드람", "1,500드람", "5,500드람", "3,728원", "3,510,565", "약 351만 원"],
        NEW[2]: ["90일", "3,550페소", "35,000페소", "21,000페소", "125,000페소", "38,000페소", "31,500페소", "5,925,647", "약 593만 원"],
        NEW[3]: ["Travel Authorisation", "€12.06", "€56", "€68", "€15", "450루피", "150루피", "5,782,117", "약 578만 원"],
        NEW[4]: ["90일", "R$139", "R$210", "134", "60,000페소", "R$7.90", "R$5.00", "6,057,802", "약 606만 원"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "turkey-pamukkale-ephesus-izmir-guide": ["이 주제 더 보기", NEW[0], NEW[1]],
        "flight-layover-transit-tips-guide": ["이 주제 더 보기", NEW[0], NEW[2], NEW[4]],
        "travel-adapter-voltage-world-guide": ["이 주제 더 보기", NEW[3], NEW[4]],
        "ecuador-galapagos-quito-6n8d-guide": ["이 주제 더 보기", NEW[2], NEW[4]],
        "bora-bora-tahiti-5n7d-guide": ["이 주제 더 보기", NEW[3]],
        "saudi-jeddah-alula-hegra-4n5d-guide": ["이 주제 더 보기", "oman-muscat-wahiba-nizwa-3n4d-guide"],
        "shizuoka-fuji-view-2n3d-guide": ["이 주제 더 보기", "fuji-yoshida-trail-2027-reservation-guide"],
        "busan-fukuoka-ferry-new-camellia-guide": ["이 주제 더 보기", "tsushima-1n2d-ferry-hitakatsu-izuhara-guide"],
        "sri-lanka-5n7d-colombo-kandy-ella-galle-guide": ["이 주제 더 보기", "indonesia-java-yogyakarta-borobudur-3n4d-guide", "bhutan-6n7d-paro-thimphu-punakha-guide"],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:38]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v123_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v123_live_check] PASS — 558 URL 전부 200 · 사이트맵 헤더 정상 · 신규 5편·/amsterdam 수정·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
