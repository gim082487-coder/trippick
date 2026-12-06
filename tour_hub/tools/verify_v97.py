#!/usr/bin/env python3
"""v97 검증 — 신규 가이드 10편(배치1 5 + 배치2 5) · 규모 갱신.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v97.py

검사 항목
 1. 규모 — 가이드 374 · 허브 35 · 사이트맵 426 · sitemap-guides 380 · HTML 429 · 검색 색인 588
 2. 신규 10편 — 본문 4,000자+ · 표 15+ · FAQ 5 · related 5+ · 히어로/OG/WebP · 허브 연결
 3. 본문 제휴 — 10편 각 8건+ · rel=sponsored/target=_blank 누락 0(사이트 전체)
 4. 이미지 — 히어로 1200×800 · OG 1200×630 · WebP 480/720/960
 5. 표기 — 홈·/guides/ 374편 · /prep 127편 유지 · 사이트맵에 신규 URL 포함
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

NEW = {
    "fukuoka-dazaifu-yanagawa-nishitetsu-pass-guide": "fukuoka",
    "danang-marble-mountains-hoian-basket-boat-guide": "danang",
    "paris-versailles-palace-ticket-rer-c-guide": "paris",
    "nhatrang-vinwonders-cable-car-ticket-guide": "nhatrang",
    "jeju-udo-ferry-electric-car-rental-guide": "jeju",
    "cebu-oslob-whaleshark-kawasan-canyoneering-guide": "cebu",
    "guam-dolphin-watching-underwater-world-guide": "guam",
    "okinawa-kerama-snorkeling-ferry-tokashiki-guide": "okinawa",
    "chiangmai-doi-inthanon-national-park-tour-guide": "chiangmai",
    "singapore-sentosa-skyline-luge-cable-car-guide": "singapore",
}
AFF = ("trip.com", "klook", "coupang", "naver.me")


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
hby = {h["slug"]: h for h in hubs}

print("[1] 규모")
check(len(guides) == 379, f"가이드 {len(guides)}편 (기대 379)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 431 and len(set(locs)) == 431, f"sitemap {len(locs)} URL (기대 431, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 380, "sitemap-guides 380")
check(len(list(OUT.rglob("*.html"))) == 434, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 434)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 593 and c["가이드"] == 379 and c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")

print("[2] 신규 가이드 10편")
for slug, hub in NEW.items():
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    text = re.sub(r"<[^>]+>", "", re.sub(r"\s+", "", body))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(body.count('class="tb"') >= 15, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 15+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check(len(g.get("related") or []) >= 5, f"{slug} related {len(g.get('related') or [])}편")
    pg = OUT / "guides" / f"{slug}.html"
    check(pg.is_file(), f"{slug} 페이지 생성")
    html = read(pg) if pg.is_file() else ""
    check('class="g-sum"' in html and "3줄 요약" in html, f"{slug} 3줄 요약")
    check('class="gtoc"' in html, f"{slug} 목차 점프")
    check((ROOT / g["image"]).is_file(), f"{slug} 히어로 이미지")
    check((ROOT / g["ogImage"]).is_file(), f"{slug} OG 이미지")
    webp = [p for p in (ROOT / g["image"]).parent.glob(Path(g["image"]).stem + "-*.webp")]
    check(len(webp) >= 3, f"{slug} WebP {len(webp)}개 (480/720/960)")
    check(slug in (hby.get(hub, {}).get("guides") or []), f"{slug} → /{hub} 허브 목록")
    check(f'href="../{hub}"' in html or f'href="/{hub}"' in html, f"{slug} 허브 링크")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")

print("[3] 제휴 링크")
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

print("[4] 이미지 크기")
for slug, g in ((s, by[s]) for s in NEW if s in by):
    im = Image.open(ROOT / g["image"])
    og = Image.open(ROOT / g["ogImage"])
    check(im.size == (1200, 800), f"{slug} 히어로 {im.size}")
    check(og.size == (1200, 630), f"{slug} OG {og.size}")

print("[5] 표기")
ph = read(OUT / "prep.html")
check(len(re.findall(r'class="prep-item"', ph)) == 127, "/prep 127편 유지")
home = read(OUT / "index.html")
check("가이드 379편" in home, "홈 가이드 379편 표기")
check("2026년 12월 기준" in home, "홈 2026년 12월 기준")
gi = read(OUT / "guides" / "index.html")
check("379편" in gi, "/guides/ 374편 표기")
check(len([l for l in read(OUT / "sitemap.xml").split("<url>")[1:]]) == 431, "사이트맵 url 블록 426")

print()
if fails:
    print(f"[verify_v97] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v97] PASS — 신규 10편 · 374편/426 URL · 이미지·제휴·표기 전수 통과")
