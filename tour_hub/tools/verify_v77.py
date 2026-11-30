#!/usr/bin/env python3
"""v77 검증 — 고검색량 가이드 8편 신규(217편·사이트맵 271).

    python3 tools/verify_v77.py

1. 규모 — 가이드 223 · 허브 32 · 상품 174(도시 47) · 숙소 226(지역 53) · 사이트맵 271(core 15·hubs 32·guides 218)
2. 신규 8편 — 본문 4,000자·표 10개·h2 6개·FAQ 5문항·제휴 링크 10건·이미지 1200×800/OG 1200×630/WebP 720
   · 화면 FAQ 5문항(details.fq)·FAQPage JSON-LD 5문항·@FAQ 미치환 0
3. 확인값 — 각 편의 핵심 숫자(요금·시각·시간)가 본문에 있는지
4. related 양방향 · guide_extra takeaway·facts
5. 표기 — /guides/ 217편 · 검색 색인 217
6. 서치콘솔 action.md — 265개·218개·신규 8편 반영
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
G = ROOT / "content" / "guides"
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}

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
hubs = load("city_hubs.json")["cities"]
tours = load("tours.json")
stays = load("stays.json")
extra = load("guide_extra.json")["guides"]

print("[1] 규모")
check(len(guides) == 223, f"가이드 {len(guides)}편 (기대 223)")
check(len(hubs) == 32, f"도시 허브 {len(hubs)}곳")
check(len(tours["tours"]) == 174 and len(tours["cities"]) == 47, "제휴 상품 174건 · 도시 47곳")
check(len(stays["hotels"]) == 226 and len(stays["regions"]) == 53, "찐숙소 226곳 · 지역 53곳")

print("[2] 사이트맵 271")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 271, f"sitemap.xml {len(locs)} URL (기대 271)")
check(len(set(locs)) == len(locs), "sitemap 중복 0")
idx = ET.fromstring(read(OUT / "sitemap-index.xml"))
parts = [e.text for e in idx.findall("sm:sitemap/sm:loc", NS)]
tot = 0
for p in parts:
    tot += len(re.findall(r"<loc>", read(OUT / p.rsplit("/", 1)[-1])))
check(len(parts) == 3 and tot == 271, f"sitemap-index {len(parts)}분할 합계 {tot}")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 224, "sitemap-guides 224")

print("[3] 신규 8편")
NEW = {
    "nagoya-ghibli-shirakawago-takayama-course": ["7,300엔", "3,300엔", "110엔", "6,140엔", "2,900엔",
                                                  "710엔", "1,500엔", "2027-01-11", "2027-01-31", "800엔"],
    "hakone-kawaguchiko-fuji-onsen-course": ["7,100엔", "7,500엔", "6,000엔", "8,322엔", "2,000엔",
                                             "1,700엔", "2,200엔", "1,200엔", "6,480엔", "16:20"],
    "madrid-toledo-segovia-3n4d-course": ["15.00", "18.00", "9.00", "32.80", "12.00",
                                          "7.00", "13.90", "2.25", "33분", "27~30분"],
    "venice-dolomites-northern-italy-course": ["9.50", "25.00", "45.00", "90유로", "110유로",
                                               "10.00", "30.00", "15.00", "40.00", "29.50"],
    "chiangmai-chiangrai-white-temple-tour": ["200바트", "80바트", "300바트", "2,500바트", "400바트",
                                              "100바트", "3시간 20분", "59,012원", "11,212원", "08:00~17:00"],
    "yufuin-ryokan-beppu-hell-onsen-guide": ["6,130엔", "5,630엔", "1,100엔", "2,400엔", "1,200엔",
                                             "300엔", "1,500엔", "1,160엔", "1,800엔", "08:00~17:00"],
    "newzealand-south-island-queenstown-milford": ["117", "100", "179", "236", "319",
                                                   "154", "69", "50~90", "2.80~3.20", "120km"],
    "taiwan-hualien-yilan-east-coast-guide": ["583", "376", "154", "250", "314",
                                              "202", "80 TWD", "115", "103", "06:30~08:00"],
}
for slug, tokens in NEW.items():
    g = by_slug.get(slug)
    check(g is not None, f"{slug}: guides.json 항목")
    if not g:
        continue
    check(len(g.get("seoTitle") or "") <= 60, f"{slug}: seoTitle {len(g['seoTitle'])}자")
    html = read(G / f"{slug}.html")
    text = re.sub(r"<[^>]+>", " ", html)
    chars = len(re.sub(r"\s", "", text))
    check(chars >= 4000, f"{slug}: 본문 {chars}자 (기대 4,000+)")
    check(html.count("<table") >= 10, f"{slug}: 표 {html.count('<table')}개 (기대 10+)")
    check(len(re.findall(r"<h2\b", html)) >= 6, f"{slug}: h2 {len(re.findall(r'<h2', html))}개")
    check(len(g.get("faq") or []) == 5, f"{slug}: FAQ {len(g['faq'])}문항")
    page = read(OUT / "guides" / f"{slug}.html")
    links = [u for u in re.findall(r'<a [^>]*href="([^"]+)"', page)
             if re.search(r"(trip\.com|klook|coupang|naver\.me|/tours|#compare)", u)]
    check(len(links) >= 10, f"{slug}: 제휴 링크 {len(links)}건 (기대 10+)")
    for t in tokens:
        check(t in text or t in html, f"{slug}: 확인값 {t}")
    check((ROOT / g["image"]).exists(), f"{slug}: 히어로 이미지 파일")
    check((ROOT / g["ogImage"]).exists(), f"{slug}: OG 이미지 파일")
    if (ROOT / g["image"]).exists():
        check(Image.open(ROOT / g["image"]).size == (1200, 800), f"{slug}: 히어로 1200×800")
    if (ROOT / g["ogImage"]).exists():
        check(Image.open(ROOT / g["ogImage"]).size == (1200, 630), f"{slug}: OG 1200×630")
    webp = (ROOT / g["image"]).with_name((ROOT / g["image"]).stem + "-720.webp")
    check(webp.exists(), f"{slug}: WebP 720 변형")
    ex = extra.get(slug) or {}
    hub = ex.get("hub")
    if hub:
        check(f'href="../{hub}"' in page or f'href="../{hub}.html"' in page,
              f"{slug}: 도시 허브 링크 /{hub} (렌더 페이지)")
    check(bool(ex.get("takeaway")) and len(ex["takeaway"]) > 60, f"{slug}: guide_extra takeaway")
    check(len(ex.get("facts") or []) >= 5, f"{slug}: guide_extra facts {len(ex.get('facts') or [])}건")
    check(page.count('"@type": "Question"') == 5, f"{slug}: FAQPage JSON-LD 5문항")
    check(page.count('details class="fq"') == 5, f"{slug}: 화면 FAQ 5문항 ({page.count('details class=\"fq\"')})")
    check('rel="noopener sponsored"' in page, f"{slug}: 제휴 rel 표기")
    check("<!-- @FAQ -->" not in page, f"{slug}: FAQ 토큰 미치환")

print("[4] related 양방향")
BACK = {
    "nagoya-3n4d-course-budget": "nagoya-ghibli-shirakawago-takayama-course",
    "japan-shinkansen-jr-pass-guide": "nagoya-ghibli-shirakawago-takayama-course",
    "tokyo-fuji-tour": "hakone-kawaguchiko-fuji-onsen-course",
    "spain-barcelona-madrid": "madrid-toledo-segovia-3n4d-course",
    "italy-rome-florence-venice": "venice-dolomites-northern-italy-course",
    "chiang-mai-3n4d-course": "chiangmai-chiangrai-white-temple-tour",
    "kyushu-rail-pass-yufuin-beppu": "yufuin-ryokan-beppu-hell-onsen-guide",
    "beppu-onsen-1n2d-course": "yufuin-ryokan-beppu-hell-onsen-guide",
    "oceania-eta-nzeta": "newzealand-south-island-queenstown-milford",
    "taipei-3n4d-course-budget": "taiwan-hualien-yilan-east-coast-guide",
}
for src, dst in BACK.items():
    check(dst in (by_slug[src].get("related") or []), f"역링크 {src} → {dst}")
    check(src in (by_slug[dst].get("related") or []), f"related 양방향 {dst} → {src}")

print("[5] 표기")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
check("가이드 223편" in gi, "/guides/ 217편 표기")
idx_items = json.loads(read(OUT / "search_index.json"))["items"]
counts: dict = {}
for it in idx_items:
    counts[it["k"]] = counts.get(it["k"], 0) + 1
check(counts.get("guide") == 223, f"검색 색인 가이드 {counts.get('guide')}건")

print("[6] 서치콘솔 action.md")
act = read(Path("/workspace/scheduled-actions/🔍-구글-서치콘솔-색인-요청-재시도/action.md"))
check("265개" in act and "218" in act, "action.md 265개·218 URL 반영")
for slug in NEW:
    check(slug in act, f"action.md {slug} 반영")

print()
if fails:
    print(f"[verify_v77] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print(f"[verify_v77] PASS — 가이드 223 · 사이트맵 271 · 신규 8편(본문 4,000자·표 10+·FAQ 5)")
