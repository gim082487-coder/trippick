#!/usr/bin/env python3
"""v131 라이브 확인 — 사이트맵 598 URL 전수 200, 신규 5편, 44호 구채구 정비·청두 보강, link_boost 카드, ads.txt·사이트맵 헤더.

    python3 tools/v131_live_check.py

결과는 trippick_repo/v131_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v131_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
PA = "panama-panama-city-san-blas-5n7d-guide"
GT = "guatemala-antigua-atitlan-tikal-5n7d-guide"
BA = "bosnia-sarajevo-mostar-3n4d-guide"
RO = "romania-bucharest-brasov-bran-4n5d-guide"
KG = "kyrgyzstan-bishkek-issyk-kul-karakol-5n7d-guide"
NEW = [PA, GT, BA, RO, KG]
JZ = "china-jiuzhaigou-huanglong-4n5d-guide"
CD = "chengdu-3n4d-course-guide"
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
        if len(urls) == 598:
            break
        print(f"  … sitemap {len(urls)} URL (기대 598) — 20초 대기 ({i + 1}/45)")
        time.sleep(20)
    check(len(urls) == 598 and len(set(urls)) == 598,
          f"sitemap {len(urls)} URL (기대 598, 중복 {len(urls) - len(set(urls))})")
    with ThreadPoolExecutor(max_workers=12) as pool:
        res = list(pool.map(lambda u: (u, get(u, tries=2)[0]), urls))
    bad = [(u, c) for u, c in res if c != 200]
    check(not bad, f"전수 HTTP 200 (실패 {len(bad)} {bad[:3]})")

    print("[2] 사이트맵·ads.txt·robots 헤더")
    for name in ("sitemap-index.xml", "sitemap.xml", "sitemap-guides.xml", "sitemap-hubs.xml", "sitemap-core.xml"):
        try:
            h = head(f"{SITE}/{name}")
            check("x-robots-tag" not in h and "xml" in h.get("content-type", ""),
                  f"/{name} {h.get('content-type')} · X-Robots-Tag 없음")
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

    print("[3] 신규 5편·44호 구채구 정비·청두 보강")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body.encode()) > 20000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, jz = get(f"{SITE}/guides/{JZ}")
    check(c == 200, f"/guides/{JZ} {c}")
    for tok in ("구채구·황룡 핵심 3숫자", "청두동→황룡구채역 고속철 2등석 141위안",
                "구채구 비수기 160위안", "황룡 비수기 60위안", "12월 16일~5월 31일",
                "2026년 12월 30일 09:02 고시", "1위안 = 200.04원", "2027년 2월 20일~25일 출발",
                "1인 55,910원(2인 111,821원)", "1인 23,962원(2인 47,923원) 더"):
        check(tok in jz, f"구채구 라이브 문구 {tok}")
    check("2인 55,910원으로 23,962원" not in jz, "구채구 옛 1인/2인 혼동 문장 없음")
    c, cd = get(f"{SITE}/guides/{CD}")
    check(c == 200 and "china-jiuzhaigou-huanglong-4n5d-guide" in cd and "최단 1시간 39분" in cd,
          f"/guides/{CD} {c} · 구채구 링크·고속철 1시간 39분")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("544편" in home, "홈 ‘가이드 544편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("544편" in gidx, "/guides/ 544편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        PA: ["무비자 90일", "17시간 35분", "1,438,333원", "17.22달러", "08:00~18:00",
             "110~149달러", "140~250달러", "22달러", "29.2℃", "101mm", "1,331.56원",
             "4,915,893", "약 492만 원"],
        GT: ["무비자 90일", "CA-4", "DJRV", "18시간 15분", "1,738,200원", "KE35", "DL1953",
             "17달러", "Q150", "Q100", "06:00~18:00", "Q25", "26℃", "13℃", "28.7℃", "174.36원",
             "5,341,390", "약 534만 원"],
        BA: ["무비자 90일", "16시간 50분", "943,220원", "1,164,371원", "5마르카", "31마르카",
             "16.90마르카", "27.10마르카", "36마르카", "20마르카", "15마르카", "30마르카", "3~6℃",
             "-4~-2℃", "725.24원", "3,133,738", "약 313만 원"],
        RO: ["무비자 90일", "2025-01-01", "EES", "18시간 30분", "756,414원", "6.50레우", "3레우",
             "85레우", "71~88레우", "30레우", "45레우", "83.50레우", "39.50레우", "100레우",
             "13레우", "12레우", "265.18원", "2,583,466", "약 258만 원"],
        KG: ["무비자 30일", "60일 중 30일", "2025-12-31", "6시간 40분", "651,800원", "800솜",
             "122솜", "250솜", "600솜", "220솜", "1,800솜", "2,000솜", "2,300솜", "15.22원",
             "2,094,233", "약 209만 원"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "guatemala-antigua-atitlan-tikal-5n7d-guide": ["이 주제 더 보기", PA],
        "mauritius-port-louis-le-morne-5n7d-guide": ["이 주제 더 보기", PA, GT],
        "costa-rica-san-jose-arenal-monteverde-6n8d-guide": ["이 주제 더 보기", PA],
        "colombia-bogota-cartagena-5n7d-guide": ["이 주제 더 보기", PA],
        "mexico-city-4n5d-teotihuacan-cdmx-guide": ["이 주제 더 보기", GT],
        "peru-lima-cusco-machu-picchu-5n7d-guide": ["이 주제 더 보기", GT],
        "baltic-riga-vilnius-tallinn-4n5d-guide": ["이 주제 더 보기", BA, RO],
        "belgium-brussels-bruges-ghent-2n3d-guide": ["이 주제 더 보기", BA, RO],
        "edinburgh-scotland-highlands-3n4d-guide": ["이 주제 더 보기", BA],
        "ireland-dublin-cliffs-of-moher-3n4d-guide": ["이 주제 더 보기", BA],
        "nice-monaco-eze-cotedazur-3n4d-guide": ["이 주제 더 보기", RO],
        "tromso-aurora-norway-3n4d-guide": ["이 주제 더 보기", RO],
        "mongolia-ulaanbaatar-terelj-gobi-4n5d-course": ["이 주제 더 보기", KG],
        "armenia-yerevan-3n4d-guide": ["이 주제 더 보기", KG],
        "azerbaijan-baku-3n4d-guide": ["이 주제 더 보기", KG],
        "bhutan-6n7d-paro-thimphu-punakha-guide": ["이 주제 더 보기", KG],
        PA: ["이 주제 더 보기", GT],
        GT: ["이 주제 더 보기", PA],
        BA: ["이 주제 더 보기", "serbia-belgrade-novi-sad-3n4d-guide"],
        RO: ["이 주제 더 보기", "budapest-3n4d-course-nightview-guide"],
        KG: ["이 주제 더 보기", "almaty-kazakhstan-3n4d-guide"],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v131_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v131_live_check] PASS — 598 URL 전부 200 · 사이트맵·ads.txt 헤더 정상 · 신규 5편·구채구 정비·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
