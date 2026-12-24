#!/usr/bin/env python3
"""v125 라이브 확인 — 사이트맵 568 URL 전수 200, 신규 5편, /guam 허브·괌 6편 정비, link_boost 카드.

    python3 tools/v125_live_check.py

결과는 trippick_repo/v125_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v125_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "manila-tagaytay-3n4d-guide",
    "turkey-antalya-fethiye-4n5d-guide",
    "greece-crete-rhodes-5n7d-guide",
    "portugal-algarve-faro-lagos-4n5d-guide",
    "italy-sicily-palermo-catania-taormina-4n5d-guide",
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
    for i in range(30):
        code, xml = get(f"{SITE}/sitemap.xml")
        urls = re.findall(r"<loc>([^<]+)</loc>", xml)
        if len(urls) == 568:
            break
        print(f"  … sitemap {len(urls)} URL (기대 568) — 20초 대기 ({i + 1}/30)")
        time.sleep(20)
    check(len(urls) == 568 and len(set(urls)) == 568,
          f"sitemap {len(urls)} URL (기대 568, 중복 {len(urls) - len(set(urls))})")
    bad = []
    for i, u in enumerate(urls):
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

    print("[3] 신규 5편·/guam 허브")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, hub = get(f"{SITE}/guam")
    check(c == 200 and len(hub.encode()) > 50000, f"/guam {c} · {len(hub.encode()):,}B")
    for tok in ("무료 G-CNMI ETA", "54,378원", "괌 3숫자", "10~11달러", "49~52달러", "45mph", "2026년 11월 29일 조회 기준"):
        check(tok in hub, f"/guam 라이브 문구 {tok}")
    check("54,230" not in hub, "/guam 옛 ESTA 54,230원 없음")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("514편" in home, "홈 ‘가이드 514편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("514편" in gidx, "/guides/ 514편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")
    c, cities = get(f"{SITE}/cities/")
    check(c == 200 and "guam" in cities, "/cities/ 괌 링크 유지")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["무비자 30일", "eTravel", "₱300~500", "₱75", "₱150", "20.83원", "1,295,529", "약 130만 원", "30.3℃"],
        NEW[1]: ["180일 중 90일 무비자", "AntRay", "₺42", "€11", "€15", "₺890", "26.00원", "2,862,903", "약 286만 원"],
        NEW[2]: ["쉥겐 90/180일 무비자", "€20", "€1.30", "€6.00", "€21~26.50", "1,428.57원", "3,809,999", "약 381만 원", "17.0℃"],
        NEW[3]: ["쉥겐 90/180일 무비자", "€2.85", "€8.30", "€19~25", "€10", "€2.80", "3,290,857", "약 329만 원", "17.1℃"],
        NEW[4]: ["쉥겐 90/180일 무비자", "€4", "€6.50", "€17.20", "€14", "€82", "€54", "3,605,143", "약 361만 원"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] 괌 정비 라이브")
    c, g4 = get(f"{SITE}/guides/guam-4n5d-course")
    for tok in ("54,378원", "10~11달러", "49~52달러 + CDW 17달러", "130달러", "2027년 봄", "휴관 전 성인 23달러",
                "1,338.69원", "국제운전면허증은 법적으로 필요 없지만", "1,665,459", "약 167만 원"):
        check(tok in g4, f"4n5d 라이브 {tok}")
    for tok in ("9~11달러", "1일 28달러", "54,500원", "1,342.28"):
        check(tok not in g4, f"4n5d 옛 값 없음 {tok}")
    c, hgw = get(f"{SITE}/guides/hawaii-guam-travel-tips-resort-fee-guide")
    check("10~11달러" in hgw and "20~25달러" not in hgw and "49~52달러" in hgw and "50~70달러" not in hgw,
          "hawaii-guam 라이브 택시·렌터카 정비")
    c, vs = get(f"{SITE}/guides/guam-vs-saipan-comparison")
    check("약 $10~11" in vs and "$30 안팎" not in vs and "49~52" in vs and "$77" not in vs, "vs-saipan 라이브 정비")
    c, dl = get(f"{SITE}/guides/guam-dolphin-watching-underwater-world-guide")
    check("10~11달러" in dl and "$25 안팎" not in dl and "49~52달러" in dl and "$50~80" not in dl, "dolphin 라이브 정비")
    c, rl = get(f"{SITE}/guides/guam-saipan-rental-car-license-guide")
    check("차종별 24시간 요금 — 타코·원스 공식" in rl and "113,788" in rl and "307,898" in rl and "112,882" not in rl,
          "rental 라이브 요금표·예산 재계산")

    print("[7] link_boost 카드 라이브")
    boost = {
        "cebu-3n4d-course": ["이 주제 더 보기", NEW[0]],
        "sea-grab-taxi-scam-guide": ["이 주제 더 보기", NEW[0]],
        "greece-crete-rhodes-5n7d-guide": ["이 주제 더 보기", NEW[1]],
        "turkey-antalya-fethiye-4n5d-guide": ["이 주제 더 보기", NEW[2]],
        "madeira-funchal-pico-arieiro-4n5d-guide": ["이 주제 더 보기", NEW[3]],
        "naples-amalfi-positano-capri-4n5d-guide": ["이 주제 더 보기", NEW[4]],
        "venice-dolomites-northern-italy-course": ["이 주제 더 보기", NEW[4]],
        "spain-portugal-9-vs-11": ["이 주제 더 보기", NEW[3]],
        "overseas-roaming-esim-install-troubleshooting": ["이 주제 더 보기", NEW[0], NEW[2], NEW[3], NEW[4]],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v125_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v125_live_check] PASS — 568 URL 전부 200 · 사이트맵 헤더 정상 · 신규 5편·괌 정비·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
