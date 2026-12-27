#!/usr/bin/env python3
"""v128 라이브 확인 — 사이트맵 583 URL 전수 200, 신규 5편, /saipan 허브·사이판 백로그 정비, link_boost 카드, ads.txt·사이트맵 헤더.

    python3 tools/v128_live_check.py

결과는 trippick_repo/v128_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v128_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "chile-santiago-atacama-6n8d-guide",
    "dominican-republic-punta-cana-santo-domingo-5n7d-guide",
    "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
    "greece-athens-delphi-meteora-6n7d-guide",
    "japan-wakayama-koyasan-kumano-3n4d-guide",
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
        if len(urls) == 583:
            break
        print(f"  … sitemap {len(urls)} URL (기대 583) — 20초 대기 ({i + 1}/45)")
        time.sleep(20)
    check(len(urls) == 583 and len(set(urls)) == 583,
          f"sitemap {len(urls)} URL (기대 583, 중복 {len(urls) - len(set(urls))})")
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

    print("[3] 신규 5편·/saipan 허브·사이판 백로그")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, hub = get(f"{SITE}/saipan")
    check(c == 200 and len(hub.encode()) > 50000, f"/saipan {c} · {len(hub.encode()):,}B")
    for tok in ("사이판 3숫자", "무료 G-CNMI ETA 45일 · 마나가하섬 1인 63달러(84,112원) · 공항→가라판 택시 25~30달러(33,378~40,053원)",
                "출발 5일 전까지·전자여권 (하와이·미국 본토 이어갈 때만 ESTA)", "렌터카 안전운전", "9 CMC §5952",
                "스쿨버스 양방향 정지", "켈라구엔", "Ben Ki", "Shirley", "마리아나스 커피", "13.99달러",
                "테니안 핫페퍼", "MADE IN SAIPAN", "2026년 12월 27일 확인"):
        check(tok in hub, f"/saipan 라이브 문구 {tok}")
    check("다음 업데이트에" not in hub and "ESTA 40.62달러(54,230원)" not in hub, f"/saipan 옛 임시·ESTA 문구 없음")

    c, n34 = get(f"{SITE}/guides/saipan-3n4d-course-budget")
    for tok in ("1달러 = 1,335.11원", "1,273,593원", "1,379,304원", "1,563,903원", "168,224원", "약 12km, 20분 안팎",
                "약 110단", "그로토 환경세 5달러", "15~20%", "84,112원"):
        check(tok in n34, f"사이판 3박4일 라이브 {tok}")
    check(all(x not in n34 for x in ("1,344.09", "84,677", "169,355", "1,279,300", "116단", "10~15%", "8km, 15분")),
          "사이판 3박4일 옛 값 없음")
    c, vs = get(f"{SITE}/guides/guam-vs-saipan-comparison")
    check(all(t in vs for t in ("1달러 = 1,335.11원", "약 12km · 20분 안팎", "택시 $25~30", "계단 약 110단", "식당 15~20%"))
          and "110개" not in vs and "11km" not in vs, "괌 vs 사이판 라이브 정비")
    c, rl = get(f"{SITE}/guides/guam-saipan-rental-car-license-guide")
    check("사이판 알라모 CDW 자기부담은" in rl and "하루 7.95달러+세금" in rl and "18~21세" in rl,
          "렌터카 사이판 알라모 라이브")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("529편" in home, "홈 ‘가이드 529편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("529편" in gidx, "/guides/ 529편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["무비자 90일", "Centropuerto", "2,500페소", "26,000페소", "37,900페소", "10,800페소", "50,000페소", "40,000페소", "1.3187원", "6,623,981", "약 662만 원", "29.0℃"],
        NEW[1]: ["무비자 30일", "Tourist Card", "e-Ticket", "40.62달러", "1,469달러", "10.95달러", "11달러", "59~70달러", "329달러", "878달러", "21.9974원", "6,328,411", "약 633만 원", "28.4℃"],
        NEW[2]: ["무비자 최대 180일", "Group 1", "810콜론", "750콜론/km", "4,190~4,300콜론", "33달러", "16.95달러", "20달러", "32달러", "52달러", "29달러", "3.0146원", "6,218,807", "약 622만 원", "20.5℃"],
        NEW[3]: ["솅겐 무비자 90일", "EES", "9유로", "5.50유로", "50유로", "30유로", "18.10유로", "36.30유로", "63.20유로", "5유로", "1,430.62원", "4,752,550", "약 475만 원", "14.4℃"],
        NEW[4]: ["무비자 90일", "1,400엔", "880엔", "920엔", "410엔", "3,980엔", "4,910엔", "1,000엔", "2,500엔", "36,000엔", "17,650엔", "5,300엔", "6.3℃", "825.48원", "1,769,965", "약 177만 원"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[7] link_boost 카드 라이브")
    boost = {
        "us-b1b2-visa-interview-guide": ["이 주제 더 보기", NEW[0]],
        "cuba-havana-varadero-5n7d-guide": ["이 주제 더 보기"],
        "mexico-city-4n5d-teotihuacan-cdmx-guide": ["이 주제 더 보기", NEW[2]],
        "athens-santorini-5n7d-guide": ["이 주제 더 보기", NEW[3]],
        "hotel-booking-timing-refund-tips": ["이 주제 더 보기", NEW[4]],
        NEW[0]: ["이 주제 더 보기", "argentina-buenos-aires-iguazu-6n8d-guide"],
        NEW[1]: ["이 주제 더 보기", "cuba-havana-varadero-5n7d-guide"],
        NEW[2]: ["이 주제 더 보기", "mexico-city-4n5d-teotihuacan-cdmx-guide"],
        NEW[3]: ["이 주제 더 보기", "athens-santorini-5n7d-guide"],
        NEW[4]: ["이 주제 더 보기", "osaka-kyoto-3n4d"],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v128_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v128_live_check] PASS — 583 URL 전부 200 · 사이트맵·ads.txt 헤더 정상 · 신규 5편·사이판 정비·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
