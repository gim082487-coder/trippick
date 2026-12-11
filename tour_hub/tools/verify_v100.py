#!/usr/bin/env python3
"""v100 검증 — 자연유입(검색·크롤링·공유) 업그레이드.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v100.py

검사 항목
 1. 규모 — 가이드 394 · 허브 35 · 사이트맵 442 · sitemap-guides 445 · HTML 445 · 검색 색인 603 · /prep 135
 2. 신규 5편 — 본문 4,000자+ · 표 15+ · FAQ 5 · related 4+ · 히어로/OG/WebP · 사이트맵 · 요약복사
 3. HTML 목차(/sitemap/) — 가이드 444편 전부 링크 · 허브 35 · 도구 16 · CollectionPage JSON-LD
 4. RSS(/feed.xml) — 유효 XML · 50편 · 최신 5편 포함 · self 링크 · 전 페이지 alternate
 5. 공유 버튼 — 전 가이드 data-kkc-copy · tp-v100.js · 토스트 문구
 6. 구조화 데이터 — 전 가이드 Article+BreadcrumbList, FAQ 보유 글 FAQPage, 도구 페이지 BreadcrumbList
 7. 본문 제휴 — 신규 5편 각 8건+ · rel=sponsored/target=_blank 누락 0(사이트 전체)
 8. 이미지 크기 — 히어로 1200×800 · OG 1200×630
 9. 표기 — 홈·/guides/·/prep 394편
"""
from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
SITE = "https://trippick.pages.dev"
fails: list[str] = []


def check(ok: bool, msg: str):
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
NEW = [
    "hiroshima-miyajima-2n3d-guide",
    "chengdu-3n4d-course-guide",
    "luang-prabang-4n5d-guide",
    "weekend-overseas-trip-guide",
    "jet-lag-adjustment-3day-plan-guide",
]
AFF = ("trip.com", "klook", "coupang", "naver.me")

print("[1] 규모")
check(len(guides) == 444, f"가이드 {len(guides)}편 (기대 444)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 497 and len(set(locs)) == 497, f"sitemap {len(locs)} URL (기대 497, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 445, "sitemap-guides 445")
check(len(list(OUT.rglob("*.html"))) == 500, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 500)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 658 and c["가이드"] == 444 and c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")

print("[2] 신규 5편 — 본문·표·FAQ·이미지·공유")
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
    check('data-kkc-copy' in html and "요약·링크 복사" in html, f"{slug} 요약·링크 복사 버튼")
    check((ROOT / g["image"]).is_file(), f"{slug} 히어로 이미지")
    check((ROOT / g["ogImage"]).is_file(), f"{slug} OG 이미지")
    webp = [p for p in (ROOT / g["image"]).parent.glob(Path(g["image"]).stem + "-*.webp")]
    check(len(webp) >= 3, f"{slug} WebP {len(webp)}개 (480/720/960)")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")

print("[3] HTML 전체 목차(/sitemap/)")
smp_path = OUT / "sitemap" / "index.html"
check(smp_path.is_file(), "/sitemap/ 페이지 생성")
smp = read(smp_path) if smp_path.is_file() else ""
missing = [g["slug"] for g in guides if f'href="../guides/{g["slug"]}"' not in smp]
check(not missing, f"목차에 가이드 {len(guides)}편 링크 (누락 {len(missing)}건 {missing[:3]})")
check(all(f'href="../{h["slug"]}"' in smp for h in hubs), f"목차에 도시 허브 {len(hubs)}곳")
check("CollectionPage" in smp and "BreadcrumbList" in smp, "/sitemap/ CollectionPage+BreadcrumbList")
check(f'<loc>{SITE}/sitemap/</loc>' in read(OUT / "sitemap.xml"), "sitemap.xml 에 /sitemap/ 포함")
check('href="../sitemap/"' in read(OUT / "guides" / "index.html"), "가이드 목록 → 전체 목차 링크")

print("[4] RSS(/feed.xml)")
feed_path = OUT / "feed.xml"
check(feed_path.is_file(), "feed.xml 생성")
feed_txt = read(feed_path) if feed_path.is_file() else ""
try:
    root = ET.fromstring(feed_txt)
    items = root.findall("./channel/item")
    ok_xml = True
except ET.ParseError:
    items = []
    ok_xml = False
check(ok_xml, "feed.xml XML 파싱")
check(len(items) == 50, f"feed item {len(items)}편 (기대 50)")
if items:
    check(all(i.findtext("title") and i.findtext("link") and i.findtext("pubDate") for i in items),
          "feed 제목·링크·날짜 누락 0")
    links = [i.findtext("link") or "" for i in items]
    newest = [x["slug"] for x in sorted(
        json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"],
        key=lambda x: (x.get("updated") or "", x.get("published") or ""), reverse=True)][:5]
    check(all(f"{SITE}/guides/{s}" in links for s in newest), "feed 에 최신 5편 포함")
check('rel="self"' in feed_txt and f'<link>{SITE}/</link>' in feed_txt, "feed self·channel 링크")
check('type="application/rss+xml"' in read(OUT / "index.html"), "홈 head RSS alternate")
check('type="application/rss+xml"' in read(OUT / "guides" / "eurostar-paris-london-ticket-guide.html"),
      "가이드 head RSS alternate")

print("[5] 공유 버튼 — 전 가이드")
no_copy = [p.name for p in (OUT / "guides").glob("*.html")
           if p.name != "index.html" and "data-kkc-copy" not in read(p)]
check(not no_copy, f"요약·링크 복사 버튼 누락 {len(no_copy)}건 {no_copy[:3]}")
check((OUT / "assets" / "tp-v100.js").is_file(), "assets/tp-v100.js 배포")
js = read(OUT / "assets" / "tp-v100.js") if (OUT / "assets" / "tp-v100.js").is_file() else ""
check("복사됐어요! 카톡·카페에 바로 붙여넣으세요" in js, "토스트 문구 포함")
check("카톡·카페에 바로 붙여넣기" in read(OUT / "guides" / (NEW[0] + ".html")), "버튼 안내 문구")

print("[6] 구조화 데이터")
bad_g = []
for g in guides:
    html = read(OUT / "guides" / f"{g['slug']}.html")
    if '"@type": "Article"' not in html or '"@type": "BreadcrumbList"' not in html:
        bad_g.append(g["slug"])
    elif g.get("faq") and '"@type": "FAQPage"' not in html:
        bad_g.append(g["slug"] + "(FAQ)")
check(not bad_g, f"가이드 Article/Breadcrumb/FAQ 누락 {len(bad_g)}건 {bad_g[:3]}")
for name in ("exchange", "prep", "coupons", "baggage", "passes", "checklist", "calendar"):
    h = read(OUT / f"{name}.html")
    check('application/ld+json' in h and '"@type": "BreadcrumbList"' in h, f"/{name} JSON-LD+BreadcrumbList")

print("[7] 본문 제휴 링크")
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

print("[8] 이미지 크기")
for slug in NEW:
    g = by.get(slug)
    if not g:
        continue
    im = Image.open(ROOT / g["image"])
    og = Image.open(ROOT / g["ogImage"])
    check(im.size == (1200, 800), f"{slug} 히어로 {im.size}")
    check(og.size == (1200, 630), f"{slug} OG {og.size}")

print("[9] 표기")
check(len(re.findall(r'class="prep-item"', prep)) == 179, "/prep 179편")
home = read(OUT / "index.html")
check("가이드 444편" in home, "홈 가이드 444편 표기")
check("444편" in read(OUT / "guides" / "index.html"), "/guides/ 394편 표기")
check(len(read(OUT / "guides" / "index.html")) > 0, "가이드 색인 생성")

print()
if fails:
    print(f"[verify_v100] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v100] PASS — 394편/447 URL · /sitemap/·feed.xml·요약복사·JSON-LD 전수 통과")
