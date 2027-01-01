#!/usr/bin/env python3
"""v133 라이브 확인 — 사이트맵 608 URL 전수 200, 신규 5편, 46호 시안 정비, link_boost 카드, ads.txt·사이트맵 헤더.

    python3 tools/v133_live_check.py

결과는 trippick_repo/v133_shots/live_check.json 에 남긴다.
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
OUT = ROOT.parent / "v133_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
JM = "jamaica-montego-bay-ocho-rios-kingston-4n5d-guide"
MK = "north-macedonia-skopje-ohrid-3n4d-guide"
BZ = "belize-belize-city-san-ignacio-caye-caulker-4n5d-guide"
SV = "el-salvador-san-salvador-santa-ana-suchitoto-3n4d-guide"
MG = "madagascar-antananarivo-andasibe-4n5d-guide"
NEW = [JM, MK, BZ, SV, MG]
CD = "xian-terracotta-3n4d-guide"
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
        if len(urls) == 608:
            break
        print(f"  … sitemap {len(urls)} URL (기대 608) — 20초 대기 ({i + 1}/45)")
        time.sleep(20)
    check(len(urls) == 608 and len(set(urls)) == 608,
          f"sitemap {len(urls)} URL (기대 608, 중복 {len(urls) - len(set(urls))})")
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

    print("[3] 신규 5편·46호 시안 정비")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body.encode()) > 20000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, cd = get(f"{SITE}/guides/{CD}")
    check(c == 200, f"/guides/{CD} {c}")
    cd_plain = re.sub(r"<[^>]+>", "", cd)
    for tok in ("시안 핵심 3숫자", "병마용 성인 120위안", "성벽 성인 54위안", "지하철 14호선 7위안",
                "여권으로 7일 전 예약", "30~35분", "막차 22:24", "해외 카드 비접촉 불가",
                "관광버스 5번(306)", "시안 동역 출발", "2028-12-31",
                "2027년 1월 1일 09:02 고시", "1위안 = 199.88원", "1,329.79원", "1위안 201원"):
        check(tok in cd_plain, f"시안 라이브 문구 {tok}")
    check("<b>병마용 성인 120위안</b>" in cd and "<b>시안 성벽 성인 54위안</b>" in cd
          and "<b>셴양공항→시내 지하철 14호선 7위안</b>" in cd, "시안 3숫자 굵게 표시")
    check(cd.find("시안 핵심 3숫자") < cd.find("먼저 알아 둘 것"), "시안 3숫자 블록이 먼저 알아 둘 것 위")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("554편" in home, "홈 ‘가이드 554편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("554편" in gidx, "/guides/ 554편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        JM: ["무비자 90일", "17시간 30분", "2,817,500원", "25달러", "J$3,100", "1,329.79원",
             "159.30", "6,995,720", "약 350만 원", "2027년 1월 1일", "Knutsford", "밥 말리 뮤지엄"],
        MK: ["무비자 90일", "15시간 55분", "1,312,300원", "199디나르", "850~980디나르", "150디나르",
             "1,200디나르", "1,406.47원", "22.87원", "3,313,950", "약 331만 원", "2027년 1월 1일", "카네오"],
        BZ: ["무비자 90일", "ESTA", "15시간 55분", "1,996,700원", "BZ$12.75", "BZ$25", "145달러",
             "31달러", "1,329.79원", "664.89원", "6,116,317", "약 612만 원", "2027년 1월 1일", "수난투니치"],
        SV: ["CA-4 무비자 90일", "24시간 35분", "2,050,800원", "6달러", "5달러", "10달러",
             "1,329.79원", "5,067,081", "약 507만 원", "2027년 1월 1일", "수치토토", "푸푸사"],
        MG: ["€30 / US$35", "19시간 40분", "1,877,884원", "45,000아리아리", "25,000아리아리",
             "1,329.79원", "4,400아리아리", "4,966,819", "약 497만 원", "2027년 1월 1일", "안다시베", "인드리"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "dominican-republic-punta-cana-santo-domingo-5n7d-guide": ["이 주제 더 보기", JM],
        "cuba-havana-varadero-5n7d-guide": ["이 주제 더 보기", JM],
        "usa-miami-key-west-4n5d-guide": ["이 주제 더 보기", JM],
        "cancel": [],
        "albania-tirana-berat-saranda-ksamil-4n5d-guide": ["이 주제 더 보기", MK],
        "serbia-belgrade-novi-sad-3n4d-guide": ["이 주제 더 보기", MK],
        "bosnia-sarajevo-mostar-3n4d-guide": ["이 주제 더 보기", MK],
        "guatemala-antigua-atitlan-tikal-5n7d-guide": ["이 주제 더 보기", BZ, SV],
        "honduras-roatan-copan-4n5d-guide": ["이 주제 더 보기", BZ, SV],
        "seychelles-mahe-praslin-ladigue-5n7d-guide": ["이 주제 더 보기", MG],
        "mauritius-port-louis-le-morne-5n7d-guide": ["이 주제 더 보기", MG],
        "airport-checkin-customs-guide": ["이 주제 더 보기", JM, BZ, SV, MG],
        JM: ["이 주제 더 보기", "dominican-republic-punta-cana-santo-domingo-5n7d-guide"],
        MK: ["이 주제 더 보기", "albania-tirana-berat-saranda-ksamil-4n5d-guide"],
        BZ: ["이 주제 더 보기", "guatemala-antigua-atitlan-tikal-5n7d-guide"],
        SV: ["이 주제 더 보기", "honduras-roatan-copan-4n5d-guide"],
        MG: ["이 주제 더 보기", "seychelles-mahe-praslin-ladigue-5n7d-guide"],
    }
    boost.pop("cancel")
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v133_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v133_live_check] PASS — 608 URL 전부 200 · 사이트맵·ads.txt 헤더 정상 · 신규 5편·시안 정비·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
