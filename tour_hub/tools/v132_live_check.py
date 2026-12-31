#!/usr/bin/env python3
"""v132 라이브 확인 — 사이트맵 603 URL 전수 200, 신규 5편, 45호 청두 정비, link_boost 카드, ads.txt·사이트맵 헤더.

    python3 tools/v132_live_check.py

결과는 trippick_repo/v132_shots/live_check.json 에 남긴다.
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
OUT = ROOT.parent / "v132_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
SK = "slovakia-bratislava-high-tatras-4n5d-guide"
CY = "cyprus-paphos-limassol-ayia-napa-4n5d-guide"
BG = "bulgaria-sofia-plovdiv-rila-4n5d-guide"
UY = "uruguay-montevideo-punta-del-este-colonia-3n4d-guide"
HN = "honduras-roatan-copan-4n5d-guide"
NEW = [SK, CY, BG, UY, HN]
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
        if len(urls) == 603:
            break
        print(f"  … sitemap {len(urls)} URL (기대 603) — 20초 대기 ({i + 1}/45)")
        time.sleep(20)
    check(len(urls) == 603 and len(set(urls)) == 603,
          f"sitemap {len(urls)} URL (기대 603, 중복 {len(urls) - len(set(urls))})")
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

    print("[3] 신규 5편·45호 청두 정비")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body.encode()) > 20000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, cd = get(f"{SITE}/guides/{CD}")
    check(c == 200, f"/guides/{CD} {c}")
    cd_plain = re.sub(r"<[^>]+>", "", cd)
    for tok in ("청두 핵심 3숫자", "① 판다기지 성인 55위안", "② 톈푸공항→청두남역 지하철 18호선 10위안·33분",
                "③ 낙산대불 입장 80위안", "2026년 12월 31일 09:02 고시", "1위안 = 199.36원",
                "1,333.33원", "1위안 201원", "46분~1시간", "51~54위안",
                "80위안(겨울 08:00~17:30)", "70위안(승선 08:30~17:30)", "능운잔도", "大佛旅游",
                "china-jiuzhaigou-huanglong-4n5d-guide", "최단 1시간 39분"):
        check(tok in cd_plain, f"청두 라이브 문구 {tok}")
    check("<b>판다기지 성인 55위안</b>" in cd and "<b>낙산대불 입장 80위안</b>" in cd, "청두 3숫자 굵게 표시")
    check(cd.find("청두 핵심 3숫자") < cd.find("세 줄로 요약"), "청두 3숫자 블록이 세 줄 요약 위")
    check("54위안 선" not in cd and "대불 입장</td><td>—</td><td>2~3시간</td><td>80위안 선" not in cd,
          "청두 낙산대불 옛 '선' 표기 없음")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("549편" in home, "홈 ‘가이드 549편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("549편" in gidx, "/guides/ 549편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        SK: ["셴겐 무비자 90일", "13시간 5분", "1,139,900원", "5.90유로", "14유로", "6유로",
             "4시간 3분", "24시간권 6유로", "42.7mm", "3.6℃", "-1.6℃", "1,414.43원",
             "3,485,939", "약 349만 원", "2026년 12월 31일"],
        CY: ["무비자 90일", "16시간 45분", "834,753원", "4.50유로", "2.50유로", "08:30~17:00",
             "5유로", "10유로", "19℃", "112mm", "1,414.43원", "2,870,553", "약 287만 원",
             "북키프로스", "아프로디테의 바위"],
        BG: ["셴겐 무비자 90일", "16시간 25분", "714,932원", "0.80유로", "5.62유로", "14,144원",
             "10유로", "4.6℃", "-2.4℃", "1,414.43원", "2,454,391", "약 245만 원",
             "유로(EUR)", "릴라 수도원", "보야나 교회"],
        UY: ["무비자 90일", "40시간 45분", "2,196,720원", "600페소", "400페소", "8달러",
             "10~15달러", "2시간 15분", "26.0℃", "16.3℃", "92.7mm", "1,333.33원",
             "5,427,399", "약 543만 원", "카사푸에블로"],
        HN: ["CA-4 무비자 90일", "16시간 18분", "2,275,911원", "20달러", "45달러", "3달러",
             "25~28℃", "150~214mm", "1,333.33원", "6,033,155", "약 603만 원",
             "여행자제 2단계", "로아탄", "코판"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "prague-3n4d-course-budget-guide": ["이 주제 더 보기", SK],
        "vienna-3n4d-course-budget-guide": ["이 주제 더 보기", SK],
        "greece-crete-rhodes-5n7d-guide": ["이 주제 더 보기", CY],
        "malta-valletta-gozo-blue-lagoon-3n4d-guide": ["이 주제 더 보기", CY],
        "romania-bucharest-brasov-bran-4n5d-guide": ["이 주제 더 보기", BG],
        "serbia-belgrade-novi-sad-3n4d-guide": ["이 주제 더 보기", BG],
        "argentina-buenos-aires-iguazu-6n8d-guide": ["이 주제 더 보기", UY],
        "chile-santiago-atacama-6n8d-guide": ["이 주제 더 보기", UY],
        "guatemala-antigua-atitlan-tikal-5n7d-guide": ["이 주제 더 보기", HN],
        "panama-panama-city-san-blas-5n7d-guide": ["이 주제 더 보기", HN],
        "cancun-all-inclusive-isla-mujeres-5n7d-guide": ["이 주제 더 보기", HN],
        "peru-lima-cusco-machu-picchu-5n7d-guide": ["이 주제 더 보기", UY, HN],
        "turkey-istanbul-cappadocia-guide": ["이 주제 더 보기", CY, BG],
        "greece-athens-delphi-meteora-6n7d-guide": ["이 주제 더 보기", CY, BG],
        "munich-neuschwanstein-salzburg-course": ["이 주제 더 보기", SK],
        "nordic-iceland-aurora-ringroad": ["이 주제 더 보기", SK],
        SK: ["이 주제 더 보기", "prague-3n4d-course-budget-guide"],
        CY: ["이 주제 더 보기", "greece-crete-rhodes-5n7d-guide"],
        BG: ["이 주제 더 보기", "romania-bucharest-brasov-bran-4n5d-guide"],
        UY: ["이 주제 더 보기", "argentina-buenos-aires-iguazu-6n8d-guide"],
        HN: ["이 주제 더 보기", "guatemala-antigua-atitlan-tikal-5n7d-guide"],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v132_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v132_live_check] PASS — 603 URL 전부 200 · 사이트맵·ads.txt 헤더 정상 · 신규 5편·청두 정비·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
