#!/usr/bin/env python3
"""v127 라이브 확인 — 사이트맵 578 URL 전수 200, 신규 5편, /nagoya 허브·나고야 백로그 정비, link_boost 카드, ads.txt·사이트맵 헤더.

    python3 tools/v127_live_check.py

결과는 trippick_repo/v127_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v127_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "argentina-buenos-aires-iguazu-6n8d-guide",
    "cuba-havana-varadero-5n7d-guide",
    "china-yunnan-lijiang-dali-4n5d-guide",
    "laos-vientiane-vang-vieng-3n4d-guide",
    "australia-perth-fremantle-rottnest-4n5d-guide",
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
    for i in range(45):
        code, xml = get(f"{SITE}/sitemap.xml")
        urls = re.findall(r"<loc>([^<]+)</loc>", xml)
        if len(urls) == 578:
            break
        print(f"  … sitemap {len(urls)} URL (기대 578) — 20초 대기 ({i + 1}/45)")
        time.sleep(20)
    check(len(urls) == 578 and len(set(urls)) == 578,
          f"sitemap {len(urls)} URL (기대 578, 중복 {len(urls) - len(set(urls))})")
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=12) as pool:
        res = list(pool.map(lambda u: (u, get(u, tries=2)[0]), urls))
    bad = [(u, c) for u, c in res if c != 200]
    check(not bad, f"전수 HTTP 200 (실패 {len(bad)} {bad[:3]})")

    print("[2] 사이트맵·ads.txt·robots 헤더")
    for name in ("sitemap-index.xml", "sitemap.xml", "sitemap-guides.xml", "sitemap-hubs.xml", "sitemap-core.xml"):
        try:
            h = head(f"{SITE}/{name}")
            check("x-robots-tag" not in h and "xml" in h.get("content-type", ""), f"/{name} {h.get('content-type')} · X-Robots-Tag 없음")
        except Exception as e:
            check(False, f"/{name} 헤더 확인 실패 {e}")
    try:
        h = head(f"{SITE}/ads.txt")
        req = urllib.request.Request(f"{SITE}/ads.txt", headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read().decode("utf-8", "ignore")
        check("google.com, pub-9563082990728787, DIRECT, f08c47fec0942fa0" in body and "text/plain" in h.get("content-type", ""),
              f"/ads.txt {len(body)}B · {h.get('content-type')}")
    except Exception as e:
        check(False, f"/ads.txt 실패 {e}")
    try:
        h = head(f"{SITE}/robots.txt")
        check("text/plain" in h.get("content-type", ""), f"/robots.txt {h.get('content-type')}")
    except Exception as e:
        check(False, f"/robots.txt 실패 {e}")
    try:
        h = head(f"{SITE}/")
        check(h.get("x-robots-tag") == "index, follow", "홈 X-Robots-Tag: index, follow 유지")
    except Exception as e:
        check(False, f"홈 헤더 확인 실패 {e}")

    print("[3] 신규 5편·/nagoya 허브")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, hub = get(f"{SITE}/nagoya")
    check(c == 200 and len(hub.encode()) > 50000, f"/nagoya {c} · {len(hub.encode()):,}B")
    for tok in ("나고야 3숫자", "뮤스카이 1,430엔 · 지브리파크 3,300엔 · 시라카와고 3,600엔", "히쓰마부시", "미소카쓰",
                "유카리", "샤치모나카", "아카후쿠", "지브리파크 스탠더드 vs 프리미엄", "7,300/7,800엔",
                "TNA5223128", "~12/31", "2026년 12월 26일 확인"):
        check(tok in hub, f"/nagoya 라이브 문구 {tok}")
    check("다음 업데이트에" not in hub, "/nagoya 옛 임시 문구 없음")

    print("[4] 홈·가이드 목록·/prep·/coupons")
    c, home = get(f"{SITE}/")
    check("524편" in home, "홈 ‘가이드 524편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("524편" in gidx, "/guides/ 524편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")
    c, cp = get(f"{SITE}/coupons")
    check(c == 200 and "TNA5223128" in cp, "/coupons 나고야 겨울 투어 코드 유지")
    check("2026-12-25" in cp, "/coupons 확인일 2026-12-25(최근 확인)")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["무비자 90일", "16,500페소", "1,966페소", "60,000페소", "100,000페소", "Gran Aventura", "0.8193원", "6,439,221", "약 644만 원"],
        NEW[1]: ["e-Visa", "934 CUP", "25~35달러", "15유로", "D'Viajeros", "1,335.11원", "6,833,671", "약 683만 원", "27.0℃"],
        NEW[2]: ["무비자 30일", "2028년 12월 31일", "07:25→11:40", "105~155.5위안", "100위안", "120위안", "75위안", "4,506m", "2,211,785", "약 221만 원"],
        NEW[3]: ["무비자 30일", "LDIF", "10:35→14:00", "15.97~17.82달러", "90,000~120,000킵", "90~135달러", "20,000킵", "59.84원", "993,560", "약 99만 원"],
        NEW[4]: ["ETA", "subclass 601", "20호주달러", "3.50호주달러", "87.50호주달러", "35호주달러", "870.32원", "3,232,195", "약 323만 원", "29.6℃"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] 나고야 백로그 라이브")
    c, n34 = get(f"{SITE}/guides/nagoya-3n4d-course-budget")
    check("메이테츠 직행버스 1,500엔(2026-12-01 개정)" in n34 and "2,900엔(2026-12-01 개정)" in n34
          and "2시간 15~30분" in n34 and "825.58원" in n34 and "57만 4,233원" in n34,
          "3박4일 라이브 개정값·환율·경비")
    check("844.26" not in n34 and "2,800엔" not in n34, "3박4일 옛 값 없음")
    c, lg = get(f"{SITE}/guides/nagoya-legoland-nabana-no-sato-guide")
    check("스탠더드 3,300/3,800엔 · 프리미엄 7,300/7,800엔" in lg and "나고야성 1,000엔(2026년 10월 1일 인상)" in lg
          and "12월 26일~2월 28일은 다시 편의점 3,000엔" in lg and "3,300~4,500엔" not in lg,
          "레고랜드 라이브 정정")
    c, ng = get(f"{SITE}/guides/nagoya-3n4d-course-budget")
    check("TNA5223128" in ng, "나고야 가이드 라이브 TNA5223128")
    c, gh = get(f"{SITE}/guides/nagoya-ghibli-shirakawago-takayama-course")
    check("2,900엔" in gh and "1,500엔" in gh, "지브리 가이드 라이브 개정값")

    print("[7] link_boost 카드 라이브")
    boost = {
        "us-b1b2-visa-interview-guide": ["이 주제 더 보기", NEW[0]],
        "us-esta-application-guide": ["이 주제 더 보기", NEW[1]],
        "guilin-yangshuo-longji-3n4d-guide": ["이 주제 더 보기", NEW[2]],
        "luang-prabang-4n5d-guide": ["이 주제 더 보기", NEW[3]],
        "sydney-4n5d-course": ["이 주제 더 보기", NEW[4]],
        NEW[0]: ["이 주제 더 보기", "brazil-rio-iguazu-5n7d-guide"],
        NEW[1]: ["이 주제 더 보기", "cancun-all-inclusive-isla-mujeres-5n7d-guide"],
        NEW[2]: ["이 주제 더 보기", "chengdu-3n4d-course-guide"],
        NEW[3]: ["이 주제 더 보기", "chiang-mai-3n4d-course"],
        NEW[4]: ["이 주제 더 보기", "melbourne-sydney-6n7d-guide"],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v127_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v127_live_check] PASS — 578 URL 전부 200 · 사이트맵·ads.txt 헤더 정상 · 신규 5편·나고야 정비·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
