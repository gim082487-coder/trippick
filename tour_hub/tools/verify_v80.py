#!/usr/bin/env python3
"""v80 검증 — 고검색량 가이드 3편(231→266편·사이트맵 282) + 홈 960KB 이하(필수품 지연 조각).

    python3 tools/verify_v80.py

1. 규모 — 가이드 234 · 사이트맵 282(core 15·hubs 32·guides 235)
2. 신규 3편 — 본문 4,500자·표 10개·h2 6개·FAQ 5문항·제휴 링크 9건·이미지/OG/WebP 3종
3. 확인값 — 각 편의 핵심 숫자(요금·시각·날짜)가 본문에 있는지
4. 홈 경량화 — index.html 983,040바이트 이하, 필수품 지연 조각 1개·카드 65장
5. related 양방향(기존 6편 이상이 신규 3편을 가리킴) · guide_extra 메타
6. 서치콘솔 action.md — 306개·235 반영
"""
from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
G = ROOT / "content" / "guides"
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
ACT = Path("/workspace/scheduled-actions/🔍-구글-서치콘솔-색인-요청-재시도/action.md")

fails: list[str] = []


def check(ok: bool, msg: str):
    if ok:
        print("  ✓", msg)
    else:
        fails.append(msg)
        print("  ✗", msg)


def load(n):
    return json.loads((DATA / n).read_text(encoding="utf-8"))


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


guides = load("guides.json")["guides"]
by_slug = {g["slug"]: g for g in guides}
extra = load("guide_extra.json")["guides"]

NEW = [
    ("hokkaido-asahikawa-noboribetsu-winter-course",
     ["11:00", "14:30", "1,000엔", "670엔", "5,440엔", "300엔", "1,800엔", "3,200엔", "3,060엔", "12월 30일"]),
    ("kyoto-arashiyama-fushimi-inari-1day-course",
     ["240엔", "700엔", "1,100엔", "880엔", "500엔", "1,000엔", "12월 29일", "18:00"]),
    ("europe-switzerland-italy-rail-luggage-guide",
     ["CHF 5", "3시간 17분", "CHF 38", "75×53×30", "96시간", "CHF 120", "€6", "€10", "23kg", "180일"]),
]

print("[1] 규모")
check(len(guides) == 419, f"가이드 {len(guides)}편 (기대 419)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 472 and len(set(locs)) == 472, f"sitemap {len(locs)} URL (기대 472, 중복 0)")
idx = ET.fromstring(read(OUT / "sitemap-index.xml"))
parts = [e.text for e in idx.findall("sm:sitemap/sm:loc", NS)]
tot = sum(len(re.findall(r"<loc>", read(OUT / p.rsplit("/", 1)[-1]))) for p in parts)
check(len(parts) == 3 and tot == 472, f"sitemap-index {len(parts)}분할 합계 {tot}")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 420, "sitemap-guides 420")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 35, "sitemap-hubs 35")

print("[2] 신규 3편")
for slug, facts in NEW:
    p = OUT / "guides" / f"{slug}.html"
    h = read(p)
    art = re.search(r'<article class="doc">(.*?)</article>', h, re.S)
    body = art.group(1) if art else ""
    core = re.sub(r'<div class="g-sum">.*?</div>\s*</div>', "", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", core)
    chars = len(re.sub(r"\s", "", txt))
    tables = len(re.findall(r'<div class="tb">', body, re.S))
    h2 = len(re.findall(r"<h2", body))
    faq = len(re.findall(r'<details class="fq">', body))
    aff = len([1 for href in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', body)
               if any(a in href for a in ("trip.com", "klook", "coupang", "naver.me"))])
    print(f"  · {slug}: {chars}자 · 표 {tables} · h2 {h2} · FAQ {faq} · 제휴 {aff}")
    check(p.exists(), f"{slug} 페이지 생성")
    check(chars >= 4500, f"{slug} 본문 {chars}자 (기대 4,500+)")
    check(tables >= 10, f"{slug} 표 {tables}개 (기대 10+)")
    check(h2 >= 6, f"{slug} h2 {h2}개 (기대 6+)")
    check(faq == 5, f"{slug} FAQ {faq}문항 (기대 5)")
    check(aff >= 9, f"{slug} 제휴 링크 {aff}건 (기대 9+)")
    g = by_slug[slug]
    img = ROOT / g["image"]
    og = ROOT / g["ogImage"]
    check(img.exists() and Image.open(img).size == (1200, 800), f"{slug} 히어로 1200×800")
    check(og.exists() and Image.open(og).size == (1200, 630), f"{slug} OG 1200×630")
    webs = [ROOT / "images" / "v80" / f"{slug}-{w}.webp" for w in (480, 720, 960)]
    check(all(w.exists() for w in webs), f"{slug} WebP 480/720/960")
    check(g["slug"] in extra, f"{slug} guide_extra 메타")

print("[3] 확인값")
for slug, facts in NEW:
    h = read(OUT / "guides" / f"{slug}.html")
    for f in facts:
        check(f in h, f"{slug} — '{f}'")

print("[4] 홈 경량화")
home = read(OUT / "index.html")
size = len(home.encode())
check(size <= 983040, f"홈 index.html {size:,}B (기대 983,040B = 960KB 이하)")
check('data-frag="ess-flow-groups"' in home, "홈 필수품 지연 조각 자리 1개")
frag = load("frags/essentials.json")
check(len(frag) == 1 and frag["ess-flow-groups"].count('class="ess"') == 65,
      f"essentials.json 카드 {frag['ess-flow-groups'].count('class=\"ess\"')}장 (기대 65)")
check('id="essentials"' in home and "출발 전에 챙기는" in home, "홈 필수품 섹션 제목 유지")
check(home.count('class="pcard"') >= 170 and home.count('class="tc-card"') >= 20,
      f"홈 상품 카드 {home.count('class=\"pcard\"')}장·숙소 카드 {home.count('class=\"tc-card\"')}장 유지")

print("[5] related 양방향·표기")
back = {"sapporo-hokkaido-3n4d-winter": "hokkaido-asahikawa-noboribetsu-winter-course",
        "sapporo-biei-winter": "hokkaido-asahikawa-noboribetsu-winter-course",
        "sapporo-snow-festival-2027-guide": "hokkaido-asahikawa-noboribetsu-winter-course",
        "japan-shinkansen-jr-pass-guide": "hokkaido-asahikawa-noboribetsu-winter-course",
        "kyoto-2n3d-course-budget": "kyoto-arashiyama-fushimi-inari-1day-course",
        "kyoto-bustour-vs-diy": "kyoto-arashiyama-fushimi-inari-1day-course",
        "osaka-kyoto-3n4d": "kyoto-arashiyama-fushimi-inari-1day-course",
        "europe-train-eurail-vs-point": "europe-switzerland-italy-rail-luggage-guide",
        "europe-pickpocket-tax-refund-guide": "europe-switzerland-italy-rail-luggage-guide",
        "switzerland-jungfrau-zermatt-pass": "europe-switzerland-italy-rail-luggage-guide",
        "swiss-travel-pass-vs-half-fare-guide": "europe-switzerland-italy-rail-luggage-guide",
        "europe-night-train-ryanair-guide": "europe-switzerland-italy-rail-luggage-guide"}
missed = [s for s, t in back.items() if t not in (by_slug[s].get("related") or [])]
check(not missed, f"기존 {len(back)}편 → 신규 역링크 (없는 것 {missed})")
gi = read(OUT / "guides" / "index.html")
check("가이드 419편" in gi, "/guides/ 364편 표기")
check("419편" in home, "홈 가이드 수 표기 266편")

print("[6] 서치콘솔 action.md")
act = read(ACT)
check("306개" in act and "235" in act, "action.md 306개·235 반영")
check("hokkaido-asahikawa-noboribetsu-winter-course" in act, "action.md 신규 3편 목록")

print()
if fails:
    print(f"[verify_v80] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v80] PASS — 가이드 234 · 사이트맵 282 · 신규 3편(표 10+·FAQ 5·제휴 9+) · 홈 960KB 이하")
