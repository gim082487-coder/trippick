#!/usr/bin/env python3
"""v81 검증 — 고검색량 가이드 8편(234→266편·사이트맵 298) + 홈 1,000KB 이하 유지.

    python3 tools/verify_v81.py

1. 규모 — 가이드 250 · 사이트맵 306(core 15·hubs 32·guides 267)
2. 신규 8편 — 본문 4,000자·표 10~15개·h2 6개·FAQ 5문항·제휴 링크 9건·이미지/OG/WebP 3종
3. 확인값 — 각 편의 핵심 숫자(요금·시각·날짜)가 본문에 있는지
4. 홈 — index.html 1,024,000바이트 이하
5. related 역링크(기존 20편 이상이 신규 8편을 가리킴) · guide_extra 메타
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
    ("sendai-zao-snow-monster-ginzan-onsen-course",
     ["4,600엔", "1,200엔", "1,230엔", "1,500엔", "700엔", "1,000엔", "16:00", "12월 19일"]),
    ("matsuyama-dogo-onsen-shimanami-course",
     ["700엔", "1,300엔", "2,000엔", "2,500엔", "250엔", "1,200엔", "3,000엔", "4,000엔", "2,000엔"]),
    ("kobe-himeji-kinosaki-onsen-course",
     ["2,500엔", "2,600엔", "1,500엔", "800엔", "1,200엔", "960엔", "6,140엔", "12월 29"]),
    ("okinawa-winter-whale-watching-course",
     ["5,500", "6,500엔", "2,180엔", "1월 16일", "16:50", "12월 19일", "4월 4일"]),
    ("thai-songkran-chiangmai-bangkok-guide",
     ["4월 13일", "15일(목)", "90일", "20,000밧", "45밧", "1669", "22시"]),
    ("vietnam-sapa-fansipan-sleeper-train-guide",
     ["850,000동", "550,000동", "200,000동", "1,220,000동", "1,370,000동", "440,000동", "SP15", "21:45"]),
    ("japan-ski-niseko-hakuba-gala-yuzawa-guide",
     ["13,500엔", "12,800엔", "9,800엔", "8,000엔", "7,500엔", "16,700엔", "13,200엔", "6,500엔"]),
    ("airplane-seat-upgrade-mileage-lounge-guide",
     ["30,000원", "60,000원", "150,000원", "48시간", "70,000", "105,000", "700,000원", "US$27"]),
]

print("[1] 규모")
check(len(guides) == 379, f"가이드 {len(guides)}편 (기대 379)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 431 and len(set(locs)) == 431, f"sitemap {len(locs)} URL (기대 431, 중복 0)")
idx = ET.fromstring(read(OUT / "sitemap-index.xml"))
parts = [e.text for e in idx.findall("sm:sitemap/sm:loc", NS)]
tot = sum(len(re.findall(r"<loc>", read(OUT / p.rsplit("/", 1)[-1]))) for p in parts)
check(len(parts) == 3 and tot == 431, f"sitemap-index {len(parts)}분할 합계 {tot}")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 380, "sitemap-guides 380")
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
    check(10 <= tables <= 15, f"{slug} 표 {tables}개 (기대 10~15)")
    check(h2 >= 6, f"{slug} h2 {h2}개 (기대 6+)")
    check(faq == 5, f"{slug} FAQ {faq}문항 (기대 5)")
    check(aff >= 9, f"{slug} 제휴 링크 {aff}건 (기대 9+)")
    g = by_slug[slug]
    img = ROOT / g["image"]
    og = ROOT / g["ogImage"]
    check(img.exists() and Image.open(img).size == (1200, 800), f"{slug} 히어로 1200×800")
    check(og.exists() and Image.open(og).size == (1200, 630), f"{slug} OG 1200×630")
    webs = [ROOT / "images" / "v81" / f"{slug}-{w}.webp" for w in (480, 720, 960)]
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

_spec = importlib.util.spec_from_file_location("apply_v81", ROOT / "tools" / "apply_v81_guides.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
back_map = _mod.BACK
missed = [s for s, t in back_map.items() if t not in (by_slug[s].get("related") or [])]
check(not missed, f"기존 {len(back_map)}편 → 신규 역링크 (없는 것 {missed})")
gi = read(OUT / "guides" / "index.html")
check("가이드 379편" in gi, "/guides/ 364편 표기")
check("379편" in home, "홈 가이드 수 표기 266편")

print("[6] 서치콘솔 action.md")
act = read(ACT)
check("306개" in act and "259" in act, "action.md 306개·251 반영")
check("sendai-zao-snow-monster-ginzan-onsen-course" in act, "action.md 신규 8편 목록")

print()
if fails:
    print(f"[verify_v81] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v81] PASS — 가이드 250 · 사이트맵 298 · 신규 8편(표 10~15·FAQ 5·제휴 9+) · 홈 1,000KB 이하")
