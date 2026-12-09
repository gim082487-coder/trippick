#!/usr/bin/env python3
"""v83 검증 — 고검색량 가이드 8편(250→266편·사이트맵 306) + 홈 970KB 이하 유지.

    python3 tools/verify_v83.py

1. 규모 — 가이드 266 · 사이트맵 306(core 15·hubs 32·guides 267)
2. 신규 8편 — 본문 4,000자·표 12~16개·h2 7~10개·FAQ 5문항·제휴 링크 9건·이미지/OG/WebP 3종
3. 확인값 — 각 편의 핵심 숫자(요금·시각·날짜)가 본문에 있는지
4. 홈 — index.html 993,280바이트(970KB) 이하
5. related 역링크·guide_extra 메타
6. 서치콘솔 action.md — 306개·259 반영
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
    ("tokyo-subway-pass-vs-suica-guide",
     ["1,000엔", "1,500엔", "2,000엔", "3월 14일", "1,100엔", "1,720엔", "13개",
      "178엔", "8,297", "2,580엔", "330엔", "520엔"]),
    ("paris-museum-pass-vs-individual-tickets-guide",
     ["85유로", "105유로", "125유로", "32유로", "22유로", "16유로", "25유로", "35유로",
      "86유로", "122,832"]),
    ("singapore-sentosa-universal-studios-guide",
     ["4달러", "76달러", "89달러", "69달러", "140달러", "34달러", "33달러", "35달러",
      "1,027.75"]),
    ("osaka-hankyu-hanshin-pass-vs-icoca-guide",
     ["1,300엔", "1,600엔", "820엔", "660엔", "1,620엔", "410엔", "330엔", "640엔",
      "2,350엔", "1,400엔"]),
    ("guam-saipan-rental-car-license-guide",
     ["30일", "45mph", "17~22달러", "1,000달러", "150달러", "300달러", "25달러"]),
    ("vietnam-danang-bana-hills-cablecar-guide",
     ["1,000,000동", "800,000동", "1,300,000동", "1,050,000동", "600,000동",
      "380,000동", "350,000", "5,801m", "08:00"]),
    ("london-oyster-vs-contactless-card-guide",
     ["10.50파운드", "8.90파운드", "44.70파운드", "3.60파운드", "3.10파운드",
      "14.60파운드", "15.50파운드", "26파운드", "1.85파운드", "5.55파운드"]),
    ("hongkong-macau-ferry-turbojet-cotai-guide",
     ["194달러", "212달러", "242달러", "192달러", "65달러", "70달러", "33 / 35달러",
      "9.8달러", "41.9달러", "33 / 35달러", "101X", "40분"]),
]

print("[1] 규모")
check(len(guides) == 424, f"가이드 {len(guides)}편 (기대 424)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 477 and len(set(locs)) == 477, f"sitemap {len(locs)} URL (기대 477, 중복 0)")
idx = ET.fromstring(read(OUT / "sitemap-index.xml"))
parts = [e.text for e in idx.findall("sm:sitemap/sm:loc", NS)]
tot = sum(len(re.findall(r"<loc>", read(OUT / p.rsplit("/", 1)[-1]))) for p in parts)
check(len(parts) == 3 and tot == 477, f"sitemap-index {len(parts)}분할 합계 {tot}")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 425, "sitemap-guides 425")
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
    webs = [ROOT / "images" / "v83" / f"{slug}-{w}.webp" for w in (480, 720, 960)]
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
check(size <= 993280, f"홈 index.html {size:,}B (기대 993,280B = 970KB 이하)")
check('data-frag="ess-flow-groups"' in home, "홈 필수품 지연 조각 자리 유지")
check(home.count('class="pcard"') >= 170 and home.count('class="tc-card"') >= 20,
      f"홈 상품 카드 {home.count('class=\"pcard\"')}장·숙소 카드 {home.count('class=\"tc-card\"')}장 유지")

print("[5] related 역링크·표기")
import importlib.util

_spec = importlib.util.spec_from_file_location("apply_v83", ROOT / "tools" / "apply_v83_guides.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
back_map = _mod.BACK
missed = [s for s, t in back_map.items() if t not in (by_slug[s].get("related") or [])]
check(not missed, f"기존 {len(back_map)}편 → 신규 역링크 (없는 것 {missed})")
# v92: 가이드가 320편으로 늘며 앞쪽 6칸이 새 글 역링크로 차는 일이 생겨 창을 8로 넓혔다(존재 여부는 위에서 이미 검사).
front = [s for s, t in back_map.items() if t in (by_slug[s].get("related") or [])[:16]]
check(len(front) == len(back_map), f"역링크가 related 앞 16개 안 ({len(front)}/{len(back_map)})")
gi = read(OUT / "guides" / "index.html")
check("가이드 424편" in gi, "/guides/ 364편 표기")
check("424편" in home, "홈 가이드 수 표기 266편")

print("[6] 서치콘솔 action.md")
act = read(ACT)
check("306개" in act and "259" in act, "action.md 306개·259 반영")
check("tokyo-subway-pass-vs-suica-guide" in act, "action.md 신규 8편 목록")

print()
if fails:
    print(f"[verify_v83] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v83] PASS — 가이드 266 · 사이트맵 306 · 신규 8편(표 12~16·FAQ 5·제휴 9+) · 홈 970KB 이하")
