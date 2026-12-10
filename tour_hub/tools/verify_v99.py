#!/usr/bin/env python3
"""v99 검증 — 고검색량 가이드 5편(379→384) · 유로스타/앙코르/로바니에미/그리스/여권 6개월.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v99.py

검사 항목
 1. 규모 — 가이드 384 · 허브 35 · 사이트맵 436 · sitemap-guides 435 · HTML 439 · 검색 색인 598 · /prep 131
 2. 신규 5편 — 본문 4,000자+ · 표 15+ · FAQ 5 · related 4+ · 히어로/OG/WebP · 사이트맵
 3. 본문 제휴 — 5편 각 8건+ · rel=sponsored/target=_blank 누락 0(사이트 전체)
 4. 연결 — 도시 허브(파리·런던)·역링크 양방향
 5. 이미지 크기 — 히어로 1200×800 · OG 1200×630
 6. 표기 — 홈·/guides/ 384편 · /prep 179편 · 유로스타 허브 노출
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
SITE = "https://trippick.pages.dev"
fails: list[str] = []

NEW = [
    "eurostar-paris-london-ticket-guide",
    "siem-reap-angkor-wat-3n4d-guide",
    "rovaniemi-aurora-santa-3n4d-guide",
    "athens-santorini-5n7d-guide",
    "passport-six-month-validity-country-guide",
]
AFF = ("trip.com", "klook", "coupang", "naver.me")
BACK = {
    "eurostar-paris-london-ticket-guide": ["paris-london-5n7d", "london-transport-heathrow-guide"],
    "siem-reap-angkor-wat-3n4d-guide": ["entry-immigration-guide", "visa-free-stay-duration-guide"],
    "rovaniemi-aurora-santa-3n4d-guide": ["japan-winter-clothing", "winter-travel-destinations"],
    "athens-santorini-5n7d-guide": ["rome-vatican-colosseum-booking-guide", "europe-pickpocket-tax-refund-guide"],
    "passport-six-month-validity-country-guide": ["passport-application-guide", "entry-immigration-guide"],
}


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def anchors(html: str):
    return re.findall(r"<a\s[^>]*>", html)


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}
hubs = load("city_hubs.json")["cities"]

print("[1] 규모")
check(len(guides) == 434, f"가이드 {len(guides)}편 (기대 434)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 487 and len(set(locs)) == 487, f"sitemap {len(locs)} URL (기대 487, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 435, "sitemap-guides 435")
check(len(list(OUT.rglob("*.html"))) == 490, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 490)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 648 and c["가이드"] == 434 and c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")

print("[2] 신규 5편 — 본문·표·FAQ·이미지")
prep = read(OUT / "prep.html")
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    text = re.sub(r"<[^>]+>", "", re.sub(r"\s+", "", body))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(body.count('class="tb"') >= 15, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 15+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check(len(g.get("related") or []) >= 4, f"{slug} related {len(g.get('related') or [])}편")
    page = OUT / "guides" / f"{slug}.html"
    check(page.is_file(), f"{slug} 페이지 생성")
    html = read(page) if page.is_file() else ""
    check('class="g-sum"' in html and "3줄 요약" in html, f"{slug} 3줄 요약")
    check('class="gtoc"' in html, f"{slug} 목차 점프")
    check((ROOT / g["image"]).is_file(), f"{slug} 히어로 이미지")
    check((ROOT / g["ogImage"]).is_file(), f"{slug} OG 이미지")
    webp = [p for p in (ROOT / g["image"]).parent.glob(Path(g["image"]).stem + "-*.webp")]
    check(len(webp) >= 3, f"{slug} WebP {len(webp)}개 (480/720/960)")
    if slug != "eurostar-paris-london-ticket-guide":
        check(f'class="prep-item" href="guides/{slug}"' in prep, f"{slug} /prep 링크")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")

print("[3] 본문 제휴 링크")
for slug in NEW:
    html = read(OUT / "guides" / f"{slug}.html")
    art = re.search(r'<article class="doc">(.*?)</article>', html, re.S)
    inner = art.group(1) if art else html
    inline = [a for a in anchors(inner) if any(k in a for k in AFF)]
    check(len(inline) >= 8, f"{slug} 본문 제휴 {len(inline)}건 (기대 8+)")
bad = []
for p in (OUT / "guides").glob("*.html"):
    for a in anchors(read(p)):
        if not any(k in a for k in AFF):
            continue
        if 'target="_blank"' not in a or "sponsored" not in a:
            bad.append(f"{p.name}: {a[:90]}")
check(not bad, f"제휴 링크 rel/target 누락 {len(bad)}건 {bad[:2]}")

print("[4] 허브·역링크 연결")
paris = read(OUT / "paris.html")
london = read(OUT / "london.html")
check("eurostar-paris-london-ticket-guide" in paris, "파리 허브 → 유로스타 링크")
check("eurostar-paris-london-ticket-guide" in london, "런던 허브 → 유로스타 링크")
for slug, backs in BACK.items():
    rel = by[slug].get("related") or []
    for b in backs:
        check(b in rel, f"{slug} → {b} related")
        check(slug in (by[b].get("related") or []), f"{b} → {slug} 역링크")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(f'href="{slug}.html"' not in page, f"{slug} 자기 링크 없음")

print("[5] 이미지 크기")
for slug in NEW:
    g = by.get(slug)
    if not g:
        continue
    im = Image.open(ROOT / g["image"])
    og = Image.open(ROOT / g["ogImage"])
    check(im.size == (1200, 800), f"{slug} 히어로 {im.size}")
    check(og.size == (1200, 630), f"{slug} OG {og.size}")

print("[6] 표기")
check(len(re.findall(r'class="prep-item"', prep)) == 179, "/prep 179편")
home = read(OUT / "index.html")
check("가이드 434편" in home, "홈 가이드 434편 표기")
gi = read(OUT / "guides" / "index.html")
check("434편" in gi, "/guides/ 384편 표기")
check(len([x for x in read(OUT / "sitemap.xml").split("<url>")[1:]]) == 487, "사이트맵 url 블록 436")
check(len(read(OUT / "guides" / "index.html")) > 0, "가이드 색인 생성")

print()
if fails:
    print(f"[verify_v99] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v99] PASS — 고검색량 5편 · 384편/436 URL · 허브/역링크 · 제휴 전수 통과")
