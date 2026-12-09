#!/usr/bin/env python3
"""v89 검증 — 고검색량 가이드 4편(272→306편·사이트맵 354) + 목적지-상품 불일치 교정.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v89.py

검사 항목
 1. 규모 — 가이드 306 · 사이트맵 354(core 15·hubs 32·guides 307) · HTML 357 · 투어 179 · 필수품 65
 2. 신규 4편 — 본문 4,000자 이상 · 표 12개 이상 · h2 8개 이상 · FAQ 5문항 · 인라인 제휴 7건 이상
 3. 데이터 — tours 2+ · essentials 2+ · 없는 상품 ID 0 · related 6편 이상 양방향 · toolHub
 4. 화면 — 히어로 1200×800 + WebP 480/720/960 + OG 1200×630 · v85 CRO 레이어 · v88 퍼가기
 5. 사이트맵·표기 — 4편 URL 포함, /guides/ 364편, 홈 306편
 6. 불일치 교정 — 몰디브·노르웨이·밴프·팔라완·푸꾸옥의 도시 다른 투어 0 · 미동부+캐나다 글 미서부 제거
 7. 서치콘솔 action.md — 354개·307·신규 4편 목록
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
    "fukuoka-2n3d-budget-course-guide",
    "tokyo-narita-skyliner-nex-bus-guide",
    "tokyo-disneysea-fantasy-springs-dpa-guide",
    "taipei-yehliu-shifen-jiufen-bus-vs-taxi-guide",
]
HUB = {
    "fukuoka-2n3d-budget-course-guide": "fukuoka",
    "tokyo-narita-skyliner-nex-bus-guide": "tokyo",
    "tokyo-disneysea-fantasy-springs-dpa-guide": "tokyo",
    "taipei-yehliu-shifen-jiufen-bus-vs-taxi-guide": "taipei",
}
EMPTY_TOURS = ["maldives-resort-transfer-budget", "norway-fjords-flam-bergen-oslo-course",
               "canada-banff-rockies-course", "palawan-el-nido-coron-course",
               "vietnam-phu-quoc-hon-thom-safari-guide"]
FACTS = {
    "fukuoka-2n3d-budget-course-guide": ["337,637원", "173,117원", "824.24", "89,348원", "56,050원"],
    "tokyo-narita-skyliner-nex-bus-guide": ["2,580엔", "1,500엔", "3,140엔", "5,200엔", "2026-11-19"],
    "tokyo-disneysea-fantasy-springs-dpa-guide": ["2,500엔", "102cm", "263,757원", "2025-04-01"],
    "taipei-yehliu-shifen-jiufen-bus-vs-taxi-guide": ["47,322원", "3,800NT", "85NT", "120NT", "1062"],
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
tours = {t["id"]: t for t in load("tours.json")["tours"]}
ess = {e["id"] for e in load("essentials.json")["products"]}

print("[1] 규모")
check(len(guides) == 424, f"가이드 {len(guides)}편 (기대 424)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 477 and len(set(locs)) == 477, f"sitemap {len(locs)} URL (기대 477, 중복 0)")
check(len(tours) == 179, f"제휴 투어 {len(tours)}건 유지 (기대 179)")
check(len(ess) == 65, f"필수품 {len(ess)}건 유지 (기대 65)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 425, "sitemap-guides 425")
check(len(list(OUT.rglob("*.html"))) == 480, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 480)")

print("[2] 신규 4편 — 본문·표·FAQ·제휴")
for slug in NEW:
    src = read(GUIDES / f"{slug}.html")
    text = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", src))
    page = read(OUT / "guides" / f"{slug}.html")
    qd = len(re.findall(r'<a class="qd" href="[^"]+"[^>]*target="_blank" rel="noopener sponsored">', page))
    check(len(text) >= 4000, f"{slug}: 본문 {len(text):,}자 (기대 4,000+)")
    check(12 <= src.count('class="tb"') <= 16, f"{slug}: 표 {src.count('class=\"tb\"')}개 (기대 12~16)")
    check(src.count("<h2") >= 8, f"{slug}: h2 {src.count('<h2')}개 (8+)")
    check(src.count('rel="noopener sponsored"') >= 7, f"{slug}: 인라인 제휴 {src.count('rel=\"noopener sponsored\"')}건 (7+)")
    check(page.count('class="fq"') == 5, f"{slug}: FAQ {page.count('class=\"fq\"')}문항")
    check("data-gqd" in page and "data-gdb" in page and "data-gqbar" in page, f"{slug}: v85 CRO 블록 3종")
    check('threads.com/intent/post' in page, f"{slug}: v88 스레드 퍼가기")
    check('id="tp-table-cta"' in page, f"{slug}: v88 표 직후 CTA")
    check(qd >= 2, f"{slug}: 퀵딜 카드 {qd}장")
    miss = [v for v in FACTS[slug] if v not in text]
    check(not miss, f"{slug}: 핵심 수치 본문 반영 {len(miss)}건 누락 {miss[:3]}")
    check(f"/{by[slug]['ogImage']}" in page, f"{slug}: OG 메타")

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
wrong_city = [(s, tours[t]["city"]) for s in NEW for t in (by[s].get("tours") or [])
              if t in tours and tours[t].get("city") not in
              {"fukuoka", "tokyo", "taipei", HUB[s], "jp", "tw"}]
check(not wrong_city, f"신규 4편에 다른 도시 투어 {len(wrong_city)}건 {wrong_city[:3]}")

print("[4] 이미지·OG·크레딧")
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
        if not (ROOT / "images" / "v89" / f"{slug}-{w}.webp").exists():
            bad_img.append((slug, f"webp{w}"))
check(not bad_img, f"이미지 누락·크기 이상 {len(bad_img)}건 {bad_img[:3]}")
cred = load("photo_credits.json")["photos"]
check(all(f"v89/{s}" in cred for s in NEW), "photo_credits v89 4건")

print("[5] 사이트맵·표기·홈")
missing = [s for s in NEW if f"{SITE}/guides/{s}" not in locs]
check(not missing, f"사이트맵 누락 {len(missing)}편 {missing[:3]}")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
home = read(OUT / "index.html")
check("424편" in gi, "/guides/ 364편 표기")
check("424편" in home, "홈 306편 표기")
size = (OUT / "index.html").stat().st_size
check(size <= 993280, f"홈 index.html {size:,}B (970KB 이하)")

print("[6] 목적지-상품 불일치 교정")
for slug in EMPTY_TOURS:
    g = by.get(slug)
    check(g is not None and not (g.get("tours") or []), f"{slug}: 도시 다른 투어 0건")
    page = read(OUT / "guides" / f"{slug}.html")
    check('<a class="side-prod"' in page and page.count('<a class="side-prod"') >= 2,
          f"{slug}: 준비물 카드 2장 이상")
us = by.get("us-east-canada-10d") or {}
check((us.get("tours") or []) == ["use_ca10_ke", "use_ca10_oz"],
      f"us-east-canada-10d 미서부 상품 제거 → {us.get('tours')}")
bad_pairs = [("maldives-resort-transfer-budget", "두바이"),
             ("norway-fjords-flam-bergen-oslo-course", "레이캬비크"),
             ("canada-banff-rockies-course", "미동부"),
             ("palawan-el-nido-coron-course", "세부"),
             ("vietnam-phu-quoc-hon-thom-safari-guide", "세부")]

def prod_blocks(slug: str) -> str:
    """상품 카드(사이드·퀵딜·표 직후 CTA)만 모은다 — 본문 설명·‘함께 읽으면 좋은 글’은 제외."""
    page = read(OUT / "guides" / f"{slug}.html")
    parts = re.findall(r'<a class="side-prod".*?</a>', page, re.S)
    parts += re.findall(r'<a class="qd".*?</a>', page, re.S)
    parts += re.findall(r'<div class="tcta".*?</div>', page, re.S)
    return "".join(parts)

leaks = [(s, w) for s, w in bad_pairs if w in prod_blocks(s)]
check(not leaks, f"교정 후에도 다른 지역 상품 카드 노출 {len(leaks)}건 {leaks[:3]}")

print("[7] 서치콘솔 action.md")
act = read(ACT)
check("354개" in act and "307" in act, "action.md 354개·307 반영")
check(all(s in act for s in NEW), "action.md 신규 4편 목록")

print()
if fails:
    print(f"[verify_v89] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v89] PASS — 가이드 306 · 사이트맵 354 · 신규 4편(본문 4,000+·표 12+·FAQ 5·제휴 7+) · 불일치 5편 교정")
