#!/usr/bin/env python3
"""v130 라이브 확인 — 사이트맵 593 URL 전수 200, 신규 5편, 충칭 백로그 정비, link_boost 카드, ads.txt·사이트맵 헤더.

    python3 tools/v130_live_check.py

결과는 trippick_repo/v130_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v130_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
JZ = "china-jiuzhaigou-huanglong-4n5d-guide"
PR = "france-provence-avignon-arles-aix-marseille-4n5d-guide"
PN = "cambodia-phnom-penh-kampot-kep-3n4d-guide"
UL = "australia-uluru-red-centre-4n5d-guide"
BG = "serbia-belgrade-novi-sad-3n4d-guide"
NEW = [JZ, PR, PN, UL, BG]
CQ = "china-chongqing-3n4d-guide"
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
        if len(urls) == 593:
            break
        print(f"  … sitemap {len(urls)} URL (기대 593) — 20초 대기 ({i + 1}/45)")
        time.sleep(20)
    check(len(urls) == 593 and len(set(urls)) == 593,
          f"sitemap {len(urls)} URL (기대 593, 중복 {len(urls) - len(set(urls))})")
    from concurrent.futures import ThreadPoolExecutor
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

    print("[3] 신규 5편·충칭 백로그 정비")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body.encode()) > 20000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, cq = get(f"{SITE}/guides/{CQ}")
    check(c == 200, f"/guides/{CQ} {c}")
    for tok in ("충칭 핵심 3숫자", "중국 무비자 30일", "2028년 12월 31일",
                "장강 케이블카 편도 30위안·왕복 50위안", "우룽 천생삼교 비수기 125위안",
                "2026-12 정비 완료 · 겨울 08:00~21:00", "2026년 12월 29일 09:02 고시",
                "1위안 = 199.68원", "1달러 = 1,338.69원"):
        check(tok in cq, f"충칭 라이브 문구 {tok}")
    check(all(x not in cq for x in ("정비 12/7~21 휴무", "12/22 재개", "2026년 12월 7~21일은 연례 정비로 운휴")),
          "충칭 옛 정비 문구 없음")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("539편" in home, "홈 ‘가이드 539편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("539편" in gidx, "/guides/ 539편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        JZ: ["무비자 30일", "2028년 12월 31일", "CA402", "333,400원", "18호선", "1시간 39분",
             "141위안", "51~60위안", "160위안", "60위안", "2,977m", "9℃", "199.68원",
             "1,626,895", "약 163만 원"],
        PR: ["솅겐 무비자 90일", "EES", "AF267", "947,242원", "14유로", "2시간 35~40분", "16유로",
             "교황청", "19.50유로", "10.60유로", "11유로", "16.50유로", "17.70유로", "10.90유로",
             "13.9℃", "1,430.62원", "4,347,102", "약 435만 원"],
        PN: ["e비자 36달러", "e-Arrival Card", "591,344원", "5시간 50분", "KE689", "1,500리엘",
             "491원", "10~20달러", "테코", "10달러", "5달러", "6달러", "10:51", "8~15달러",
             "31℃", "1,338.69원", "2,029,288", "약 203만 원"],
        UL: ["ETA", "20호주달러", "17,422원", "607,200원", "10시간 20분", "210,500원",
             "38호주달러", "50호주달러", "30호주달러", "2019년 10월 26일", "121~150호주달러",
             "109호주달러", "295호주달러", "36.5℃", "19:32", "871.08원", "4,029,964", "약 403만 원"],
        BG: ["무비자 90일", "16시간 32분", "774,634원", "72번", "400디나르", "3,500디나르",
             "2025년 1월 1일", "800디나르", "679디나르", "38분", "47분", "899디나르", "6.0℃",
             "-1.2℃", "12.16원", "2,299,148", "약 230만 원"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "guilin-yangshuo-longji-3n4d-guide": ["이 주제 더 보기", JZ],
        "zhangjiajie-special-terms": ["이 주제 더 보기", JZ],
        "nice-monaco-eze-cotedazur-3n4d-guide": ["이 주제 더 보기", PR],
        "siem-reap-angkor-wat-3n4d-guide": ["이 주제 더 보기", PN],
        "bangkok-3n4d-course": ["이 주제 더 보기", PN],
        "edinburgh-scotland-highlands-3n4d-guide": ["이 주제 더 보기", BG],
        "tromso-aurora-norway-3n4d-guide": ["이 주제 더 보기", BG],
        "paris-metro-navigo-guide": ["이 주제 더 보기", PR],
        "us-west-4canyons": ["이 주제 더 보기", UL],
        "berlin-3n4d-guide": ["이 주제 더 보기", BG],
        JZ: ["이 주제 더 보기", "chengdu-3n4d-course-guide"],
        PR: ["이 주제 더 보기", "paris-4n5d-budget"],
        PN: ["이 주제 더 보기", "siem-reap-angkor-wat-3n4d-guide"],
        UL: ["이 주제 더 보기", "sydney-4n5d-course"],
        BG: ["이 주제 더 보기", "budapest-3n4d-course-nightview-guide"],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v130_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v130_live_check] PASS — 593 URL 전부 200 · 사이트맵·ads.txt 헤더 정상 · 신규 5편·충칭 정비·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
