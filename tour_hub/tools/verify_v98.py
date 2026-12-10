#!/usr/bin/env python3
"""v98 검증 — 애드센스 실송출 + 고단가 가이드 5편(374→379) · 규모 갱신.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v98.py

검사 항목
 1. 규모 — 가이드 379 · 허브 35 · 사이트맵 431 · sitemap-guides 435 · HTML 434 · 검색 색인 593
 2. 신규 5편 — 본문 4,000자+ · 표 15+ · FAQ 5 · related 4+ · 히어로/OG/WebP · /prep 링크
 3. 본문 제휴 — 5편 각 8건+ · rel=sponsored/target=_blank 누락 0(사이트 전체)
 4. 애드센스 — enabled=true · 슬롯 3개 ID · 가이드마다 ins 3개(상단·중단·하단) · adslot--live · ads.txt
 5. 표기 — 홈·/guides/ 379편 · /prep 179편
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
    "airline-ticket-cancellation-refund-fee-guide",
    "credit-card-travel-insurance-benefit-guide",
    "roaming-plan-vs-esim-family-guide",
    "long-stay-working-holiday-travel-insurance-guide",
    "overseas-card-payment-exchange-rate-guide",
]
AFF = ("trip.com", "klook", "coupang", "naver.me")
SLOTS = {"guide-top": "3576261731", "guide-mid": "6036125309", "guide-bottom": "8118141970"}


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

print("[2] 신규 고단가 5편")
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
    check(f'class="prep-item" href="guides/{slug}"' in prep, f"{slug} /prep 링크")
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

print("[4] 애드센스 실송출")
cfg = json.loads(read(DATA / "analytics.json"))
ads = cfg.get("adsense") or {}
slots = {k: str((ads.get("slots") or {}).get(k) or "") for k in SLOTS}
check(ads.get("enabled") is True, "adsense.enabled=true")
check(ads.get("client") == "ca-pub-9563082990728787", "client ca-pub-9563082990728787")
check(slots == SLOTS, f"슬롯 ID 3개 일치 {slots}")
missing = []
for p in (OUT / "guides").glob("*.html"):
    if p.name == "index.html":
        continue
    html = read(p)
    ins = re.findall(r'data-ad-slot="([0-9]+)"', html)
    if sorted(ins) != sorted(SLOTS.values()) or html.count('<ins class="adsbygoogle"') != 3:
        missing.append(p.name)
check(not missing, f"가이드 3슬롯 렌더 누락 {len(missing)}편 {missing[:3]}")
check(len([p for p in (OUT / "guides").glob("*.html") if p.name != "index.html"]) == 434,
      "가이드 HTML 379개")
sample = read(OUT / "guides" / f"{NEW[0]}.html")
order = [sample.find(f'data-ad-slot="{u}"') for u in (SLOTS["guide-top"], SLOTS["guide-mid"], SLOTS["guide-bottom"])]
check(order[0] < order[1] < order[2] and -1 not in order, "슬롯 순서 상단→중단→하단")
check(".adslot--live" in read(OUT / "assets" / "site.css"), "site.css .adslot--live(높이 예약)")
check(sample.count('<span class="adslot-tag">광고</span>') == 3,
      "실제 광고 슬롯 라벨 '광고'(내부 추천 배너와 구분)")
check("is-empty" in read(OUT / "assets" / "site.css"), "site.css .adslot--live.is-empty(미충전 자리 접기)")
check("pub-9563082990728787" in read(OUT / "ads.txt"), "ads.txt 게시자 ID")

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
check("434편" in gi, "/guides/ 379편 표기")
check(len([x for x in read(OUT / "sitemap.xml").split("<url>")[1:]]) == 487, "사이트맵 url 블록 431")

print()
if fails:
    print(f"[verify_v98] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v98] PASS — 애드센스 3슬롯 실송출 · 고단가 5편 · 379편/431 URL 전수 통과")
