#!/usr/bin/env python3
"""v87 검증 — 오사카·후쿠오카·일본꿀팁·선물리스트 6편(266→276편·사이트맵 324).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v87.py

검사 항목
 1. 규모 — 가이드 276 · 사이트맵 324(core 15·hubs 32·guides 277) · 투어 179 · 필수품 65
 2. 신규 6편 — 본문 4,000자 이상 · 표 14~16개 · h2 8개 이상 · FAQ 5문항 · 인라인 제휴 7건 이상
 3. 데이터 — tours 2+ · essentials 2+ · 없는 상품 ID 0 · related 6편 이상 양방향 · toolHub 규칙
 4. 화면 — 히어로 1200×800 + WebP 480/720/960 + OG 1200×630 · v85 CRO 레이어
 5. 사이트맵·표기 — 6편 URL 포함, /guides/ 276편, 홈 276편, HTML 327
 6. 서치콘솔 action.md — 324개·277·신규 6편 목록
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
ACT = Path("/workspace/scheduled-actions/🔍-구글-서치콘솔-색인-요청-재시도/action.md")
SITE = "https://trippick.pages.dev"

NEW = [
    "osaka-travel-tips-mistake-prevention-guide",
    "fukuoka-travel-tips-local-guide",
    "japan-travel-tips-2026-essentials-guide",
    "osaka-fukuoka-local-gift-list-guide",
    "japan-budget-gift-list-coworker-parents-guide",
    "japan-travel-apps-qr-checklist-guide",
]
HUB = {
    "osaka-travel-tips-mistake-prevention-guide": "osaka",
    "fukuoka-travel-tips-local-guide": "fukuoka",
    "osaka-fukuoka-local-gift-list-guide": "osaka",
    "japan-travel-tips-2026-essentials-guide": None,
    "japan-budget-gift-list-coworker-parents-guide": None,
    "japan-travel-apps-qr-checklist-guide": None,
}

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
by = {g["slug"]: g for g in guides}
tours = {t["id"] for t in load("tours.json")["tours"]}
ess = {e["id"] for e in load("essentials.json")["products"]}

print("[1] 규모")
check(len(guides) == 276, f"가이드 {len(guides)}편 (기대 276)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 324 and len(set(locs)) == 324, f"sitemap {len(locs)} URL (기대 324, 중복 0)")
check(len(tours) == 179, f"제휴 투어 {len(tours)}건 유지 (기대 179)")
check(len(ess) == 65, f"필수품 {len(ess)}건 유지 (기대 65)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 277, "sitemap-guides 277")

print("[2] 신규 6편 — 본문·표·FAQ·제휴")
for slug in NEW:
    src = read(GUIDES / f"{slug}.html")
    text = re.sub(r"<[^>]+>", "", src)
    text = re.sub(r"\s+", "", text)
    page = read(OUT / "guides" / f"{slug}.html")
    qd = len(re.findall(r'<a class="qd" href="[^"]+"[^>]*target="_blank" rel="noopener sponsored">', page))
    check(len(text) >= 4000, f"{slug}: 본문 {len(text):,}자 (기대 4,000+)")
    check(14 <= src.count('class="tb"') <= 16, f"{slug}: 표 {src.count('class=\"tb\"')}개 (기대 14~16)")
    check(src.count("<h2") >= 8, f"{slug}: h2 {src.count('<h2')}개")
    check(src.count('rel="noopener sponsored"') >= 7, f"{slug}: 인라인 제휴 {src.count('rel=\"noopener sponsored\"')}건 (7+)")
    check(page.count('class="fq"') == 5, f"{slug}: FAQ {page.count('class=\"fq\"')}문항")
    check("data-gqd" in page and "data-gdb" in page and "data-gqbar" in page, f"{slug}: v85 CRO 블록 3종")
    check(qd >= 2, f"{slug}: 퀵딜 카드 {qd}장")

print("[3] 데이터 — 상품 ID·related 양방향·toolHub")
bad_id = []
for slug in NEW:
    g = by[slug]
    for i in (g.get("tours") or []):
        if i not in tours:
            bad_id.append((slug, i))
    for i in (g.get("essentials") or []):
        if i not in ess:
            bad_id.append((slug, i))
check(not bad_id, f"없는 상품 ID {len(bad_id)}건 {bad_id[:3]}")
short = [(s, len(by[s].get("tours") or []), len(by[s].get("essentials") or [])) for s in NEW
         if len(by[s].get("tours") or []) < 2 or len(by[s].get("essentials") or []) < 2]
check(not short, f"tours/essentials 2건 미만 {len(short)}편 {short[:3]}")
oneway = [(s, r) for s in NEW for r in (by[s].get("related") or [])
          if r not in by or s not in (by[r].get("related") or [])]
check(not oneway, f"related 단방향 {len(oneway)}건 {oneway[:3]}")
shortrel = [(s, len(by[s].get("related") or [])) for s in NEW if len(by[s].get("related") or []) < 6]
check(not shortrel, f"related 6편 미만 {len(shortrel)}편 {shortrel[:3]}")
bad_hub = [(s, by[s].get("toolHub")) for s in NEW if by[s].get("toolHub") != HUB[s]]
check(not bad_hub, f"toolHub 불일치 {len(bad_hub)}편 {bad_hub[:3]}")

print("[4] 이미지·OG")
bad_img = []
for slug in NEW:
    g = by[slug]
    hero = ROOT / g["image"]
    og = ROOT / g["ogImage"]
    if not hero.exists() or not og.exists():
        bad_img.append((slug, "missing"))
        continue
    if Image.open(hero).size != (1200, 800):
        bad_img.append((slug, Image.open(hero).size))
    if Image.open(og).size != (1200, 630):
        bad_img.append((slug, "og", Image.open(og).size))
    for w in (480, 720, 960):
        if not (ROOT / "images" / "v87" / f"{slug}-{w}.webp").exists():
            bad_img.append((slug, f"webp{w}"))
check(not bad_img, f"이미지 누락·크기 이상 {len(bad_img)}건 {bad_img[:3]}")
og_used = [slug for slug in NEW if f"/{by[slug]['ogImage']}" in read(OUT / "guides" / f"{slug}.html")]
check(len(og_used) == 6, f"OG 메타 반영 {len(og_used)}편 (기대 6)")
cred = load("photo_credits.json")["photos"]
check(all(f"v87/{s}" in cred for s in NEW), "photo_credits v87 6건")

print("[5] 사이트맵·표기·홈")
missing = [s for s in NEW if f"{SITE}/guides/{s}" not in locs]
check(not missing, f"사이트맵 누락 {len(missing)}편 {missing[:3]}")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
home = read(OUT / "index.html")
check("276편" in gi, "/guides/ 276편 표기")
check("276편" in home, "홈 276편 표기")
size = (OUT / "index.html").stat().st_size
check(size <= 993280, f"홈 index.html {size:,}B (970KB 이하)")
check(len(list(OUT.rglob("*.html"))) == 327, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 327)")

print("[6] 서치콘솔 action.md")
act = read(ACT)
check("324개" in act and "277" in act, "action.md 324개·277 반영")
check(all(s in act for s in NEW), "action.md 신규 6편 목록")

print()
if fails:
    print(f"[verify_v87] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v87] PASS — 가이드 276 · 사이트맵 324 · 신규 6편(본문 4,000+·표 14~16·FAQ 5·제휴 7+)")
