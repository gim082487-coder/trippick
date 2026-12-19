#!/usr/bin/env python3
"""v119 라이브 확인 — 사이트맵 537 URL 전수 200, 신규 5편 본문, 발리 정정, link_boost 카드.

    python3 tools/v119_live_check.py

결과는 trippick_repo/v119_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v119_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "sri-lanka-5n7d-colombo-kandy-ella-galle-guide",
    "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
    "mexico-city-4n5d-teotihuacan-cdmx-guide",
    "turkey-pamukkale-ephesus-izmir-guide",
    "cape-town-south-africa-5n7d-table-mountain-guide",
]
HUBS = {}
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
    print("[1] 사이트맵 전수")
    code, xml = get(f"{SITE}/sitemap.xml")
    urls = re.findall(r"<loc>([^<]+)</loc>", xml)
    check(code == 200 and len(urls) == 537 and len(set(urls)) == 537,
          f"sitemap {len(urls)} URL (기대 537, 중복 {len(urls)-len(set(urls))})")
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

    print("[3] 신규 5편")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in xml, f"{s} 사이트맵 포함")

    print("[4] 홈·허브·가이드 목록")
    c, home = get(f"{SITE}/")
    check("484편" in home, "홈 ‘가이드 484편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("484편" in gidx, "/guides/ 484편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and NEW[0] in prep and NEW[4] in prep, "/prep 에 신규 가이드 링크")
    c, bali = get(f"{SITE}/guides/bali-indonesia-travel-tips-essentials-guide")
    check(c == 200 and "무비자가 아닙니다" in bali and "30일 무비자" not in bali,
          "발리 가이드 라이브 정정 반영")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["eta.gov.lk", "11,760루피아", "32,096", "20,000루피아", "2026년 5월 25일", "나누오야"],
        NEW[1]: ["50달러", "2,000루피아", "3,000루피아", "3,210m", "2023년 3월 31일", "TIMS"],
        NEW[2]: ["180일", "210페소", "320페소", "983페소", "13시간 55분", "1,158페소"],
        NEW[3]: ["90일", "€30", "€40", "€15", "600리라", "İZBAN", "2027년 4월 1일"],
        NEW[4]: ["475랜드", "592랜드", "282랜드", "600랜드", "SATMS", "2026년 7월 1일"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(not miss, f"{s[:34]} 라이브 문구 {len(keys)-len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "travel-insurance-guide": ["이 주제 더 보기", NEW[0], NEW[4]],
        "visa-free-stay-duration-guide": ["이 주제 더 보기", NEW[0], NEW[1], NEW[2], NEW[4]],
        "airport-arrival-city-transfer-guide": ["이 주제 더 보기", NEW[0], NEW[4]],
        "europe-ees-etias-guide": ["이 주제 더 보기", NEW[3], NEW[4]],
        "currency-payment-fees": ["이 주제 더 보기", NEW[2]],
        "guam-resorts": ["이 주제 더 보기", NEW[2]],
        "turkey-istanbul-cappadocia-guide": ["이 주제 더 보기", NEW[3]],
        "athens-santorini-5n7d-guide": ["이 주제 더 보기", NEW[3]],
        "egypt-cairo-luxor-tour-guide": ["이 주제 더 보기", NEW[4], NEW[0]],
        "india-golden-triangle-delhi-agra-jaipur-5n7d-guide": ["이 주제 더 보기", NEW[0], NEW[1]],
        "solo-travel-safety-photo-tips-guide": ["이 주제 더 보기", NEW[2], NEW[4], NEW[0]],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src} → 신규 링크 {len(keys)-len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v119_live_check] 실패 {len(fails)}건")
        raise SystemExit(1)
    print("[v119_live_check] PASS — 537 URL 전부 200 · 사이트맵 헤더 정상 · 신규 5편·발리 정정·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
