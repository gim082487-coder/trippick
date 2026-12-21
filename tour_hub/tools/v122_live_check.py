#!/usr/bin/env python3
"""v122 라이브 확인 — 사이트맵 553 URL 전수 200, 신규 5편, /prague 허브, link_boost 카드.

    python3 tools/v122_live_check.py

결과는 trippick_repo/v122_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v122_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "madeira-funchal-pico-arieiro-4n5d-guide",
    "tunisia-tunis-carthage-sahara-4n5d-guide",
    "albania-tirana-berat-saranda-ksamil-4n5d-guide",
    "alaska-aurora-fairbanks-anchorage-5n7d-guide",
    "saudi-jeddah-alula-hegra-4n5d-guide",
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
        if len(urls) == 553:
            break
        print(f"  … sitemap {len(urls)} URL (기대 553) — 30초 대기 ({i + 1}/24)")
        time.sleep(30)
    check(len(urls) == 553 and len(set(urls)) == 553,
          f"sitemap {len(urls)} URL (기대 553, 중복 {len(urls) - len(set(urls))})")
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

    print("[3] 신규 5편·/prague")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, hub = get(f"{SITE}/prague")
    check(c == 200 and len(hub) > 50000, f"/prague {c} · {len(hub.encode()):,}B")
    check(f"{SITE}/prague" in "\n".join(urls), "/prague 사이트맵 포함")
    for tok in ("1 CZK = 58.55원", "450 CZK", "350 CZK", "150 CZK", "50 CZK", "무비자", "90일",
                "투어·패키지 5개", "찐숙소 4곳", "관련 가이드 10편", "f-cz", "호텔 킹스 코트",
                "guides/prague-3n4d-course-budget-guide", "guides/europe-christmas-market-winter-course",
                "guides/europe-ees-etias-guide", "hub-prague-top", "hub-prague-mid", "hub-prague-bottom"):
        check(tok in hub, f"/prague 라이브 문구 {tok}")
    c, pg = get(f"{SITE}/guides/prague-3n4d-course-budget-guide")
    check(c == 200 and 'href="../prague"' in pg, "프라하 가이드 → ../prague 링크")
    c, cities = get(f"{SITE}/cities/")
    check(c == 200 and 'href="../prague"' in cities, "/cities/ 프라하 링크")
    c, hubs_xml = get(f"{SITE}/sitemap-hubs.xml")
    check(len(re.findall(r"<loc>", hubs_xml)) == 36, "라이브 sitemap-hubs 36")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("499편" in home, "홈 ‘가이드 499편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("499편" in gidx, "/guides/ 499편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["€6.70", "€10.50", "€4.50", "€16", "5,464,110", "546만 원", "94.8mm", "1,434.72원"],
        NEW[1]: ["무비자 90일", "429원", "0.80 TND", "20 TND", "30 TND", "2,821,736", "282만 원", "68.1mm"],
        NEW[2]: ["180일 중 90일", "16,070원", "400레크", "1,000레크", "1,300레크", "3,422,952", "342만 원"],
        NEW[3]: ["40.62달러", "8월 21일~4월 21일", "$20", "$265", "$25", "7,684,971", "768만 원", "1,342.28원"],
        NEW[4]: ["535리얄", "95리얄", "150리얄", "358원", "4,447,630", "445만 원", "14시간 46분", "카스르 알 파리드"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:34]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "europe-pickpocket-tax-refund-guide": ["이 주제 더 보기", NEW[0], 'href="../prague"'],
        "lisbon-porto-4n5d-course": ["이 주제 더 보기", NEW[0]],
        "jordan-amman-petra-wadi-rum-5n7d-guide": ["이 주제 더 보기", NEW[4], NEW[1]],
        "dubrovnik-split-plitvice-croatia-course": ["이 주제 더 보기", NEW[2], 'href="../prague"'],
        "us-esta-application-guide": ["이 주제 더 보기", NEW[3]],
        "tokyo-fuji-tour": ["이 주제 더 보기", "fuji-yoshida-trail-2027-reservation-guide"],
        "travel-packing-minimalist-checklist-guide": ["이 주제 더 보기", NEW[4], 'href="../prague"'],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v122_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v122_live_check] PASS — 553 URL 전부 200 · 사이트맵 헤더 정상 · 신규 5편·/prague·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
