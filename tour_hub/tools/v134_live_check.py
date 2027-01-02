#!/usr/bin/env python3
"""v134 라이브 확인 — 사이트맵 613 URL 전수 200, 신규 5편, 47호 하얼빈 정비, link_boost 카드, ads.txt·사이트맵 헤더.

    python3 tools/v134_live_check.py

결과는 trippick_repo/v134_shots/live_check.json 에 남긴다.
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
OUT = ROOT.parent / "v134_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
LU = "luxembourg-city-vianden-mullerthal-3n4d-guide"
MD = "moldova-chisinau-orheiul-vechi-cricova-3n4d-guide"
BN = "brunei-bandar-seri-begawan-ulu-temburong-3n4d-guide"
BW = "botswana-maun-okavango-chobe-kasane-4n5d-guide"
NI = "nicaragua-granada-leon-ometepe-4n5d-guide"
NEW = [LU, MD, BN, BW, NI]
HB = "harbin-ice-festival-3n4d-guide"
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
        if len(urls) == 613:
            break
        print(f"  … sitemap {len(urls)} URL (기대 613) — 20초 대기 ({i + 1}/45)")
        time.sleep(20)
    check(len(urls) == 613 and len(set(urls)) == 613,
          f"sitemap {len(urls)} URL (기대 613, 중복 {len(urls) - len(set(urls))})")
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

    print("[3] 신규 5편·47호 하얼빈 정비")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body.encode()) > 20000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, hb = get(f"{SITE}/guides/{HB}")
    check(c == 200, f"/guides/{HB} {c}")
    hb_plain = re.sub(r"<[^>]+>", "", hb)
    for tok in ("하얼빈 핵심 3숫자", "빙설대세계 성인 328위안", "하얼빈 1월 평균 −18.4℃", "평균 최저 −24℃",
                "인천–하얼빈 직항 평균 2시간 25분", "하루 3~6편", "2027년 1월 2일 09:02 고시",
                "1위안 = 199.88원", "1,329.79원", "1위안 197.51원", "2028년 12월 31일까지",
                "2027년 1월 2일 현재 시즌이 운영 중", "공식 채널 확인"):
        check(tok in hb_plain, f"하얼빈 라이브 문구 {tok}")
    check("<b>빙설대세계 성인 328위안</b>" in hb and "<b>하얼빈 1월 평균 −18.4℃</b>" in hb
          and "<b>인천–하얼빈 직항 평균 2시간 25분</b>" in hb, "하얼빈 3숫자 굵게 표시")
    check(hb.find("하얼빈 핵심 3숫자") < hb.find('<span class="lb">3줄 요약</span>'), "하얼빈 3숫자 블록이 3줄 요약 위")
    stale = [t for t in ("개장일은 아직 공식 발표가 없습니다", "개장일 미발표", "12월 24일 이후만 판다")
             if t in hb]
    check(not stale, "하얼빈 낡은 시점 문구 라이브 잔존 0" + ("" if not stale else f" {stale}"))

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("559편" in home, "홈 ‘가이드 559편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("559편" in gidx, "/guides/ 559편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        LU: ["셴겐 무비자 90일", "16시간 56분", "956,330원", "11유로", "13유로", "1,406.47원",
             "3,438,990", "약 344만 원", "2027년 1월 2일", "비안덴 성", "복 카제마트"],
        MD: ["무비자 90일", "17시간 05분", "1,139,100원", "400레우", "350레우", "6레우",
             "1,406.47원", "70.9원", "3,167,745", "약 317만 원", "2027년 1월 2일", "오르헤이울 베키", "크리코바"],
        BN: ["무비자 30일", "E-Arrival Card", "5시간 20분", "745,800원", "B$5", "B$80~120",
             "1,020.41원", "2,405,479", "약 241만 원", "2027년 1월 2일", "오마르 알리 사이푸딘", "울루 템부롱"],
        BW: ["무비자 90일", "19시간 25분", "2,577,800원", "P270", "BWP 475~498",
             "1,329.79원", "93.48원", "6,451,838", "약 645만 원", "2027년 1월 2일", "오카방고", "초베"],
        NI: ["CA-4 무비자 90일", "관광세 US$10", "38시간 50분", "2,177,769원", "US$4", "C$70~100",
             "1,329.79원", "36.79", "5,398,283", "약 540만 원", "2027년 1월 2일", "오메테페"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "belgium-brussels-bruges-ghent-2n3d-guide": ["이 주제 더 보기", LU],
        "strasbourg-colmar-alsace-2n3d-guide": ["이 주제 더 보기", LU],
        "budapest-3n4d-course-nightview-guide": ["이 주제 더 보기", MD],
        "prague-3n4d-course-budget-guide": ["이 주제 더 보기", MD],
        "malaysia-kuala-lumpur-2n3d-guide": ["이 주제 더 보기", BN],
        "singapore-3n4d-course-budget": ["이 주제 더 보기", BN],
        "morocco-marrakech-fes-sahara-6n8d-guide": ["이 주제 더 보기", BW],
        "egypt-cairo-luxor-tour-guide": ["이 주제 더 보기", BW],
        "cancun-all-inclusive-isla-mujeres-5n7d-guide": ["이 주제 더 보기", NI],
        "peru-lima-cusco-machu-picchu-5n7d-guide": ["이 주제 더 보기", NI],
        "amsterdam-canal-cruise-anne-frank-vangogh-guide": ["이 주제 더 보기", LU, MD],
        "kota-kinabalu-3n4d-course": ["이 주제 더 보기", BN, NI],
        "airport-lounge-card-guide": ["이 주제 더 보기", LU, MD, BN, NI],
        LU: ["이 주제 더 보기", MD],
        MD: ["이 주제 더 보기", LU],
        BN: ["이 주제 더 보기", BW],
        BW: ["이 주제 더 보기", NI],
        NI: ["이 주제 더 보기", LU],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v134_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v134_live_check] PASS — 613 URL 전부 200 · 사이트맵·ads.txt 헤더 정상 · 신규 5편·하얼빈 정비·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
