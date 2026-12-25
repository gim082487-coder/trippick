#!/usr/bin/env python3
"""v126 라이브 확인 — 사이트맵 573 URL 전수 200, 신규 5편, /cebu 허브·세부 백로그 정비, 클룩 쿠폰, link_boost 카드, ads.txt·사이트맵 헤더.

    python3 tools/v126_live_check.py

결과는 trippick_repo/v126_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v126_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "china-hainan-sanya-4n5d-guide",
    "spain-valencia-3n4d-guide",
    "usa-miami-key-west-4n5d-guide",
    "fiji-nadi-denarau-yasawa-5n7d-guide",
    "indonesia-lombok-gili-4n5d-guide",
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
        if len(urls) == 573:
            break
        print(f"  … sitemap {len(urls)} URL (기대 573) — 20초 대기 ({i + 1}/30)")
        time.sleep(20)
    check(len(urls) == 573 and len(set(urls)) == 573,
          f"sitemap {len(urls)} URL (기대 573, 중복 {len(urls) - len(set(urls))})")
    bad = []
    for u in urls:
        c, _ = get(u, tries=2)
        if c != 200:
            bad.append((u, c))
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
        body = ""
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

    print("[3] 신규 5편·/cebu 허브")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, hub = get(f"{SITE}/cebu")
    check(c == 200 and len(hub.encode()) > 50000, f"/cebu {c} · {len(hub.encode()):,}B")
    for tok in ("세부 3숫자", "MyBus 50페소 · 오션젯 960페소 · 오슬롭 1,000페소", "하우스 오브 레촌", "7D 건망고",
                "관람·스노클링 1,000페소", "하루 10~12편", "피어1 25", "타그빌라란 20", "2026년 12월 25일 확인"):
        check(tok in hub, f"/cebu 라이브 문구 {tok}")
    check("스노클링 1,500페소" not in hub and "다음 업데이트에" not in hub, "/cebu 옛 문구 없음")

    print("[4] 홈·가이드 목록·/prep·/coupons")
    c, home = get(f"{SITE}/")
    check("519편" in home, "홈 ‘가이드 519편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("519편" in gidx, "/guides/ 519편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")
    c, cp = get(f"{SITE}/coupons")
    check(c == 200 and "KLKSHDLDEC" in cp and "KLKEUTOUR20%" in cp and "TNA5223128" in cp, "/coupons 클룩 12/25 코드 3종")
    check("홋카이도투어5%" not in cp and "2026-12-25" in cp, "/coupons 만료 코드 제거·확인일")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["무비자 30일", "우즈저우섬", "144위안", "129위안", "158위안", "199.32원", "1,829,523", "약 183만 원", "28℃"],
        NEW[1]: ["쉥겐 90/180일 무비자", "€4.80", "€39.45", "€9.90", "€12", "€47.75", "1,428.57원", "3,062,550", "약 306만 원", "KLKEUTOUR20%"],
        NEW[2]: ["ESTA", "$40.62", "$2.25", "$5.65", "$35", "$100", "$36", "$12", "1,335.11원", "5,107,203", "약 511만 원"],
        NEW[3]: ["무비자 120일", "FJD 35~45", "08:45", "FJD 100~180", "FJD 215", "575.71원", "4,325,328", "약 433만 원", "31.4℃"],
        NEW[4]: ["무비자 30일", "Rp500,000", "Rp280,000~340,000", "Rp25,000~30,000", "Rp100,000", "Rp250,000", "72.4원", "1,495,864", "약 150만 원"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] 세부 백로그·클룩 쿠폰 라이브")
    c, oslob = get(f"{SITE}/guides/cebu-oslob-whaleshark-kawasan-canyoneering-guide")
    check("관람·스노클링 모두 1,000페소" in oslob and "스쿠버 1,500페소" in oslob and "오전 6시부터 10시까지" in oslob,
          "오슬롭 라이브 관람·스노클링 1,000 / 스쿠버 1,500 / 06~10시")
    check("스노클링하면 1,500" not in oslob, "오슬롭 옛 스노클링 1,500 없음")
    c, ferry = get(f"{SITE}/guides/cebu-bohol-ferry-transfer-guide")
    check("하루 10~12편(05:10~17:40)" in ferry and "피어1 25 / 타그빌라란 20페소" in ferry, "페리 가이드 라이브 정리")
    c, hop = get(f"{SITE}/guides/cebu-bohol-island-hopping-3n4d-budget")
    check("1,440~1,450페소" in hop and "하루 10~12편(05:10~17:40)" in hop and "피어1 25 / 타그빌라란 20페소" in hop, "호핑 가이드 라이브 정리")
    c, bh = get(f"{SITE}/guides/bohol-3n4d-course")
    check("하루 10~12편(05:10~17:40)" in bh and "1,440~1,450페소" in bh and "피어1 25 / 타그빌라란 20페소" in bh, "보홀 가이드 라이브 정리")
    c, c3 = get(f"{SITE}/guides/cebu-3n4d-course")
    check("요금 확인일은 2026년 11월 26일" in c3 and "오슬롭 왕복 차량·투어(2인)" in c3, "cebu-3n4d 라이브 확인일 분리·오슬롭 별도 행")
    c, sh = get(f"{SITE}/guides/shanghai-2n3d-3n4d-course")
    check("KLKSHDLDEC" in sh and "2026-12-25 클룩 제휴 뉴스레터" in sh, "상하이 가이드 라이브 KLKSHDLDEC")
    c, sp = get(f"{SITE}/guides/sapporo-hokkaido-3n4d-winter")
    check("TNA5223128" in sp, "삿포로 가이드 라이브 TNA5223128")
    c, ng = get(f"{SITE}/guides/nagoya-3n4d-course-budget")
    check("TNA5223128" in ng, "나고야 가이드 라이브 TNA5223128")

    print("[7] link_boost 카드 라이브")
    boost = {
        "qingdao-2n3d-course": ["이 주제 더 보기", NEW[0]],
        "spain-travel-tips-siesta-dining-guide": ["이 주제 더 보기", NEW[1]],
        "orlando-5n7d-disney-universal-epic-guide": ["이 주제 더 보기", NEW[2]],
        "sydney-4n5d-course": ["이 주제 더 보기", NEW[3]],
        "bali-driver-nusa-penida-guide": ["이 주제 더 보기", NEW[4]],
        NEW[0]: ["이 주제 더 보기", "china-visa-free-alipay-wechat-pay-guide"],
        NEW[1]: ["이 주제 더 보기", "spain-barcelona-madrid"],
        NEW[2]: ["이 주제 더 보기", "new-york-4n5d-course-budget"],
        NEW[3]: ["이 주제 더 보기", "sydney-4n5d-course"],
        NEW[4]: ["이 주제 더 보기", "bali-ubud-seminyak-3n4d-course"],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v126_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v126_live_check] PASS — 573 URL 전부 200 · 사이트맵·ads.txt 헤더 정상 · 신규 5편·세부 정비·클룩 쿠폰·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
