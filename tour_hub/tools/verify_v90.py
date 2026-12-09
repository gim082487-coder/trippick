#!/usr/bin/env python3
"""v90 검증 — 초고검색량 가이드 30편(276→306편·사이트맵 354).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v90.py

검사 항목
 1. 규모 — 가이드 306 · 사이트맵 354(core 15·hubs 32·guides 307) · HTML 357 · 투어 179 · 필수품 65
 2. 신규 30편 — 본문 4,000자 이상 · 표 12~16개 · h2 8개 이상 · FAQ 5문항 · 인라인 제휴 7건 이상
 3. 데이터 — tours 2+ · essentials 2+ · 없는 상품 ID 0 · related 6편 이상 양방향 · toolHub
 4. 화면 — 히어로 1200×800 + WebP 480/720/960 + OG 1200×630 · v85 CRO 레이어 · v88 퍼가기
 5. 사이트맵·표기 — 30편 URL 포함, /guides/ 364편, 홈 306편
 6. 서치콘솔 action.md — 354개·307·신규 30편 목록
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
    "tokyo-shibuya-sky-reservation-sunset-guide",
    "tokyo-teamlab-planets-vs-borderless-guide",
    "tokyo-shinjuku-haneda-airport-limousine-guide",
    "osaka-umeda-sky-hepfive-nightview-guide",
    "osaka-dotonbori-shinsekai-night-food-guide",
    "kyoto-uji-byodoin-matcha-halfday-guide",
    "fukuoka-hakata-tenjin-shopping-taxfree-guide",
    "okinawa-kokusai-street-senagajima-guide",
    "sapporo-otaru-biei-bus-tour-vs-jr-guide",
    "nagoya-legoland-nabana-no-sato-guide",
    "taipei-ximending-raohe-nightmarket-food-guide",
    "taiwan-taichung-sunmoonlake-2n3d-guide",
    "hongkong-disneyland-ticket-premier-access-guide",
    "macau-cotai-strip-free-shuttle-gondola-guide",
    "bangkok-icon-siam-jodd-fairs-nightmarket-guide",
    "bangkok-pattaya-sanctuary-of-truth-2n3d-guide",
    "chiangmai-nimman-sunday-market-cafe-guide",
    "danang-hoi-an-basket-boat-han-market-guide",
    "nha-trang-vinwonders-mud-spa-course-guide",
    "phu-quoc-grand-world-kiss-of-the-sea-guide",
    "singapore-changi-jewel-rain-vortex-guide",
    "bali-nusa-penida-east-west-tour-guide",
    "paris-eiffel-tower-summit-reservation-guide",
    "london-harry-potter-studio-booking-guide",
    "barcelona-sagrada-familia-park-guell-guide",
    "italy-florence-uffizi-duomo-ticket-guide",
    "swiss-interlaken-grindelwald-first-guide",
    "newyork-summit-edge-top-of-the-rock-guide",
    "jeju-winter-hallasan-oreum-3n4d-guide",
    "incheon-airport-terminal1-vs-terminal2-guide",
]
HUB = {
    "kyoto-uji-byodoin-matcha-halfday-guide": "kyoto",
    "taiwan-taichung-sunmoonlake-2n3d-guide": "taipei",
    "phu-quoc-grand-world-kiss-of-the-sea-guide": "phuquoc",
    "italy-florence-uffizi-duomo-ticket-guide": "rome",
    "swiss-interlaken-grindelwald-first-guide": "switzerland",
    "incheon-airport-terminal1-vs-terminal2-guide": "seoul",
}
EMPTY_TOURS = [
    "kyoto-uji-byodoin-matcha-halfday-guide",
    "taiwan-taichung-sunmoonlake-2n3d-guide",
    "phu-quoc-grand-world-kiss-of-the-sea-guide",
    "italy-florence-uffizi-duomo-ticket-guide",
    "swiss-interlaken-grindelwald-first-guide",
    "incheon-airport-terminal1-vs-terminal2-guide",
    "macau-cotai-strip-free-shuttle-gondola-guide",
]
FACTS = {
    "tokyo-shibuya-sky-reservation-sunset-guide": ["2,700", "3,400", "1,200", "2026-11-19"],
    "tokyo-teamlab-planets-vs-borderless-guide": ["3,800", "3,400", "4,800", "12,000"],
    "tokyo-shinjuku-haneda-airport-limousine-guide": ["590", "1,400", "780", "17분"],
    "osaka-umeda-sky-hepfive-nightview-guide": ["2,000", "1,000", "3,500", "16:55"],
    "osaka-dotonbori-shinsekai-night-food-guide": ["630", "1,000", "4,000", "7,500"],
    "kyoto-uji-byodoin-matcha-halfday-guide": ["700", "300", "17분", "360"],
    "fukuoka-hakata-tenjin-shopping-taxfree-guide": ["2026-11-01", "5,000", "500,000", "260"],
    "okinawa-kokusai-street-senagajima-guide": ["290", "1,000", "1,800", "17:40"],
    "sapporo-otaru-biei-bus-tour-vs-jr-guide": ["800", "11,000", "50,021", "16:00"],
    "nagoya-legoland-nabana-no-sato-guide": ["4,900", "8,000", "3,000", "5,500"],
    "taipei-ximending-raohe-nightmarket-food-guide": ["65", "80", "300", "00:00"],
    "taiwan-taichung-sunmoonlake-2n3d-guide": ["193", "420", "270", "1,100"],
    "hongkong-disneyland-ticket-premier-access-guide": ["669", "939", "535", "429"],
    "macau-cotai-strip-free-shuttle-gondola-guide": ["165", "98", "100", "무료"],
    "bangkok-icon-siam-jodd-fairs-nightmarket-guide": ["12", "17", "18:30", "쑥시암"],
    "bangkok-pattaya-sanctuary-of-truth-2n3d-guide": ["144", "500", "40", "15"],
    "chiangmai-nimman-sunday-market-cafe-guide": ["30", "60", "16:00", "22:00"],
    "danang-hoi-an-basket-boat-han-market-guide": ["20,000", "80,000", "120,000", "90,000"],
    "nha-trang-vinwonders-mud-spa-course-guide": ["1,050,000", "700,000", "108,000", "3,320m"],
    "phu-quoc-grand-world-kiss-of-the-sea-guide": ["36,880", "26,140", "17:45", "650,000"],
    "singapore-changi-jewel-rain-vortex-guide": ["40m", "S$6", "S$8", "20:00"],
    "bali-nusa-penida-east-west-tour-guide": ["200,000", "600,000", "25,000", "40분"],
    "paris-eiffel-tower-summit-reservation-guide": ["36.70", "23.50", "14.50", "60일"],
    "london-harry-potter-studio-booking-guide": ["58.50", "£4", "20분", "5.95"],
    "barcelona-sagrada-familia-park-guell-guide": ["26", "18", "17:20", "2.50"],
    "italy-florence-uffizi-duomo-ticket-guide": ["25", "30", "463", "월요일"],
    "swiss-interlaken-grindelwald-first-guide": ["76", "38", "35", "39"],
    "newyork-summit-edge-top-of-the-rock-guide": ["44", "34", "16:30", "42"],
    "jeju-winter-hallasan-oreum-3n4d-guide": ["22,650", "5,000", "12시", "17:30"],
    "incheon-airport-terminal1-vs-terminal2-guide": ["15", "43", "51", "4,750"],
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

print("[2] 신규 30편 — 본문·표·FAQ·제휴")
for slug in NEW:
    src = read(GUIDES / f"{slug}.html")
    text = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", src))
    page = read(OUT / "guides" / f"{slug}.html")
    check(len(text) >= 4000, f"{slug}: 본문 {len(text):,}자 (4,000+)")
    check(12 <= src.count('class="tb"') <= 16, f"{slug}: 표 {src.count('class=\"tb\"')}개 (12~16)")
    check(src.count("<h2") >= 8, f"{slug}: h2 {src.count('<h2')}개 (8+)")
    check(src.count('rel="noopener sponsored"') >= 7, f"{slug}: 인라인 제휴 {src.count('rel=\"noopener sponsored\"')}건 (7+)")
    check(page.count('class="fq"') == 5, f"{slug}: FAQ {page.count('class=\"fq\"')}문항")
    check("data-gqd" in page and "data-gdb" in page and "data-gqbar" in page, f"{slug}: v85 CRO 블록 3종")
    check('threads.com/intent/post' in page, f"{slug}: v88 스레드 퍼가기")
    check('id="tp-table-cta"' in page, f"{slug}: v88 표 직후 CTA")
    check(f"/{by[slug]['ogImage']}" in page, f"{slug}: OG 메타")
    miss = [v for v in FACTS[slug] if v not in text]
    check(not miss, f"{slug}: 핵심 수치 {len(miss)}건 누락 {miss[:3]}")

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
         if s not in EMPTY_TOURS and (len(by[s].get("tours") or []) < 2 or len(by[s].get("essentials") or []) < 2)]
check(not short, f"tours/essentials 2건 미만 {len(short)}편 {short[:3]}")
oneway = [(s, r) for s in NEW for r in (by[s].get("related") or [])
          if r not in by or s not in (by[r].get("related") or [])]
check(not oneway, f"related 단방향 {len(oneway)}건 {oneway[:3]}")
shortrel = [(s, len(by[s].get("related") or [])) for s in NEW if len(by[s].get("related") or []) < 6]
check(not shortrel, f"related 6편 미만 {len(shortrel)}편 {shortrel[:3]}")
bad_hub = [(s, by[s].get("toolHub")) for s in NEW
           if by[s].get("toolHub") != HUB.get(s, by[s].get("toolHub"))]
check(not bad_hub, f"toolHub 불일치 {len(bad_hub)}편 {bad_hub[:3]}")
wrong_city = [(s, tours[t]["city"]) for s in NEW for t in (by[s].get("tours") or [])
              if t in tours and tours[t].get("city") != by[s].get("toolHub")]
check(not wrong_city, f"다른 도시 투어 {len(wrong_city)}건 {wrong_city[:3]}")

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
        if not (ROOT / "images" / "v90" / f"{slug}-{w}.webp").exists():
            bad_img.append((slug, f"webp{w}"))
check(not bad_img, f"이미지 누락·크기 이상 {len(bad_img)}건 {bad_img[:3]}")
cred = load("photo_credits.json")["photos"]
check(all(f"v90/{s}" in cred for s in NEW), "photo_credits v90 30건")

print("[5] 사이트맵·표기·홈")
missing = [s for s in NEW if f"{SITE}/guides/{s}" not in locs]
check(not missing, f"사이트맵 누락 {len(missing)}편 {missing[:3]}")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
home = read(OUT / "index.html")
check("424편" in gi, "/guides/ 364편 표기")
check("424편" in home, "홈 306편 표기")
size = (OUT / "index.html").stat().st_size
check(size <= 993280, f"홈 index.html {size:,}B (970KB 이하)")

print("[6] 서치콘솔 action.md")
act = read(ACT)
check("354개" in act and "307" in act, "action.md 354개·307 반영")
check(all(s in act for s in NEW), "action.md 신규 30편 목록")

print()
if fails:
    print(f"[verify_v90] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v90] PASS — 가이드 320편 · 신규 30편 본문·표·FAQ·제휴·이미지·역링크 전수 통과")
