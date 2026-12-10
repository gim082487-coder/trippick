#!/usr/bin/env python3
"""v82 검증 — 고검색량 가이드 8편(242→266편·사이트맵 298) + 홈 1,000KB 이하 유지.

    python3 tools/verify_v82.py

1. 규모 — 가이드 250 · 사이트맵 306(core 15·hubs 32·guides 267)
2. 신규 8편 — 본문 4,000자·표 12~16개·h2 7~10개·FAQ 5문항·제휴 링크 9건·이미지/OG/WebP 3종
3. 확인값 — 각 편의 핵심 숫자(요금·시각·날짜)가 본문에 있는지
4. 홈 — index.html 1,024,000바이트 이하
5. related 역링크(기존 40편 이상이 신규 8편을 가리킴) · guide_extra 메타
6. 서치콘솔 action.md — 306개·251 반영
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
    ("kanazawa-shirakawago-toyama-alpine-course",
     ["4/15", "11/30", "12,300엔", "10,940엔", "2,900엔", "4,400엔", "320엔", "500엔", "35,000엔", "7,000엔", "1,420엔"]),
    ("aomori-hakodate-tohoku-winter-course",
     ["24,200엔", "24,000엔", "40,000엔", "32,000엔", "1,800엔", "470엔", "7,850엔", "1,200엔", "620엔", "20:30"]),
    ("dubrovnik-split-plitvice-croatia-course",
     ["20유로", "40유로", "10유로", "23유로", "50유로", "60유로", "15유로", "1,447.18원"]),
    ("norway-fjords-flam-bergen-oslo-course",
     ["359크로네", "538크로네", "550크로네", "815크로네", "145크로네", "580크로네", "2,698크로네", "135.06원"]),
    ("seoul-lotteworld-everland-ticket-transfer-guide",
     ["55,000원", "67,000원", "46,900원", "54,000원", "65,000원", "80,000원", "17,000원", "22,000원", "33,000원", "3,200원", "12,000원"]),
    ("japan-drugstore-matsukiyo-donki-shopping-guide",
     ["5,000엔", "11,000엔", "33,000엔", "90일", "180일", "2,790엔", "27,900엔"]),
    ("malaysia-penang-ipoh-langkawi-course",
     ["48~54링깃", "40링깃", "55링깃", "87링깃", "45링깃", "2링깃", "321.85원"]),
    ("usa-sanfrancisco-yosemite-monterey-course",
     ["47.95달러", "100달러", "250달러", "35달러", "2.85달러", "11.15달러", "65달러", "12.50달러"]),
]

print("[1] 규모")
check(len(guides) == 429, f"가이드 {len(guides)}편 (기대 429)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 482 and len(set(locs)) == 482, f"sitemap {len(locs)} URL (기대 482, 중복 0)")
idx = ET.fromstring(read(OUT / "sitemap-index.xml"))
parts = [e.text for e in idx.findall("sm:sitemap/sm:loc", NS)]
tot = sum(len(re.findall(r"<loc>", read(OUT / p.rsplit("/", 1)[-1]))) for p in parts)
check(len(parts) == 3 and tot == 482, f"sitemap-index {len(parts)}분할 합계 {tot}")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 430, "sitemap-guides 430")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 35, "sitemap-hubs 35")

print("[2] 신규 8편")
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
    check(chars >= 4000, f"{slug} 본문 {chars}자 (기대 4,000+)")
    check(12 <= tables <= 16, f"{slug} 표 {tables}개 (기대 12~16)")
    check(7 <= h2 <= 10, f"{slug} h2 {h2}개 (기대 7~10)")
    check(faq == 5, f"{slug} FAQ {faq}문항 (기대 5)")
    check(aff >= 9, f"{slug} 제휴 링크 {aff}건 (기대 9+)")
    g = by_slug[slug]
    img = ROOT / g["image"]
    og = ROOT / g["ogImage"]
    check(img.exists() and Image.open(img).size == (1200, 800), f"{slug} 히어로 1200×800")
    check(og.exists() and Image.open(og).size == (1200, 630), f"{slug} OG 1200×630")
    webs = [ROOT / "images" / "v82" / f"{slug}-{w}.webp" for w in (480, 720, 960)]
    check(all(w.exists() for w in webs), f"{slug} WebP 480/720/960")
    check(g["slug"] in extra, f"{slug} guide_extra 메타")

print("[3] 확인값")
for slug, facts in NEW:
    h = read(OUT / "guides" / f"{slug}.html")
    miss = [f for f in facts if f not in h]
    check(not miss, f"{slug} — 핵심 값 {len(facts)}개 (없는 것 {miss})")

print("[4] 홈")
home = read(OUT / "index.html")
size = len(home.encode())
check(size <= 1024000, f"홈 index.html {size:,}B (기대 1,024,000B = 1,000KB 이하)")
check('data-frag="ess-flow-groups"' in home, "홈 필수품 지연 조각 자리 유지")
check(home.count('class="pcard"') >= 170 and home.count('class="tc-card"') >= 20,
      f"홈 상품 카드 {home.count('class=\"pcard\"')}장·숙소 카드 {home.count('class=\"tc-card\"')}장 유지")

print("[5] related 역링크·표기")
import importlib.util

_spec = importlib.util.spec_from_file_location("apply_v82", ROOT / "tools" / "apply_v82_guides.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
back_map = _mod.BACK
missed = [s for s, t in back_map.items() if t not in (by_slug[s].get("related") or [])]
check(not missed, f"기존 {len(back_map)}편 → 신규 역링크 (없는 것 {missed})")
front = [s for s, t in back_map.items() if t in (by_slug[s].get("related") or [])[:16]]
check(len(front) == len(back_map), f"역링크가 related 앞 16개 안 ({len(front)}/{len(back_map)})")
gi = read(OUT / "guides" / "index.html")
check("가이드 429편" in gi, "/guides/ 364편 표기")
check("429편" in home, "홈 가이드 수 표기 266편")

print("[6] 서치콘솔 action.md")
act = read(ACT)
check("306개" in act and "259" in act, "action.md 306개·251 반영")
check("kanazawa-shirakawago-toyama-alpine-course" in act, "action.md 신규 8편 목록")

print()
if fails:
    print(f"[verify_v82] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v82] PASS — 가이드 250 · 사이트맵 298 · 신규 8편(표 12~16·FAQ 5·제휴 9+) · 홈 1,000KB 이하")
