#!/usr/bin/env python3
"""v78 검증 — 투어 상품 36건 추가(138→174) + 유입형 가이드 6편(217→223편·사이트맵 271).

    python3 tools/verify_v78.py

1. 규모 — 가이드 223 · 허브 32 · 상품 179(도시 47) · 사이트맵 271(core 15·hubs 32·guides 224)
2. 신규 가이드 6편 — 본문 4,000자·표 10개·h2 6개·FAQ 5문항·제휴 링크 10건·이미지 1200×800/OG 1200×630/WebP 720
   · 화면 FAQ 5문항(details.fq)·FAQPage JSON-LD 5문항·@FAQ 미치환 0
3. 확인값 — 각 편의 핵심 숫자(요금·시각·날짜)가 본문에 있는지
4. 신규 상품 36건 — 필수 필드·productId 중복 0·가격>0·이미지 파일·확인일
5. related 양방향 · guide_extra takeaway·facts
6. 표기 — /guides/ 223편 · 검색 색인 223 · 홈 상품 174
7. 서치콘솔 action.md — 271개·224개·신규 6편 반영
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
extra = load("guide_extra.json")["guides"]

print("[1] 규모")
check(len(guides) == 223, f"가이드 {len(guides)}편 (기대 223)")
check(len(hubs) == 32, f"도시 허브 {len(hubs)}곳")
check(len(tours["tours"]) == 179 and len(tours["cities"]) == 47,
      f"제휴 상품 {len(tours['tours'])}건 · 도시 {len(tours['cities'])}곳 (기대 179·47)")

print("[2] 사이트맵 271")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 271, f"sitemap.xml {len(locs)} URL (기대 271)")
check(len(set(locs)) == len(locs), "sitemap 중복 0")
idx = ET.fromstring(read(OUT / "sitemap-index.xml"))
parts = [e.text for e in idx.findall("sm:sitemap/sm:loc", NS)]
tot = sum(len(re.findall(r"<loc>", read(OUT / p.rsplit("/", 1)[-1]))) for p in parts)
check(len(parts) == 3 and tot == 271, f"sitemap-index {len(parts)}분할 합계 {tot}")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 224, "sitemap-guides 224")

print("[3] 신규 6편")
NEW = {
    "europe-christmas-market-winter-course": ["11/27", "12/24", "12/26", "12/29", "1/6",
                                              "4유로", "5.50", "1유로", "4.20", "6유로"],
    "sapporo-snow-festival-2027-guide": ["2월 4일", "2월 11일", "1,230엔", "210엔", "230엔",
                                        "10:00~16:00", "22:00", "23:00", "1.1km", "2/12"],
    "tokyo-newyear-yearend-hours-guide": ["11,900엔", "9,900엔", "8,900엔", "17:00", "18:30",
                                          "2,580엔", "2,567엔", "36분", "18:30", "9:00~21:00"],
    "osaka-namba-umeda-shopping-taxfree": ["5,000엔", "90일", "2.3%", "10:00~20:00", "5%",
                                           "50만 엔", "10%", "8%", "14.00유로" if False else "100만 엔", "2026년 11월 1일"],
    "paris-disneyland-ticket-transfer-guide": ["52~150유로", "2.55유로", "14.00유로", "110~230유로",
                                               "5~23유로", "9:30~22:00", "01:00", "64.50", "91.30", "40분"],
    "vietnam-phu-quoc-hon-thom-safari-guide": ["850,000동", "1,050,000동", "950,000동",
                                              "1,500,000동", "2,040,000동", "09:00~19:30",
                                              "09:00~16:00", "19:40~21:30", "09:00~11:30", "50,000동"],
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

print("[4] 신규 상품 41건")
new = [x for x in tours["tours"] if x["id"].startswith("v78_")]
check(len(new) == 41, f"v78 상품 {len(new)}건 (기대 41)")
pids = [x.get("productId") for x in new]
check(len(set(pids)) == len(pids), "신규 productId 중복 0")
allpids = [x.get("productId") for x in tours["tours"] if x.get("productId")]
check(len(set(allpids)) == len(allpids), "전체 productId 중복 0")
city_counts: dict[str, int] = {}
for x in new:
    city_counts[x["city"]] = city_counts.get(x["city"], 0) + 1
print("    도시 분포:", ", ".join(f"{k} {v}" for k, v in sorted(city_counts.items())))
for x in new:
    ok = bool(x["title"]) and x["price"] > 0 and x["sale"] > 0 and x.get("checkedAt") == "2026-11-30"
    check(ok, f"{x['id']}: 제목·가격·확인일")
    check((ROOT / x["img"]).exists() and (ROOT / x["imgLg"]).exists(), f"{x['id']}: 이미지 파일 2종")
    check(bool(x.get("cancel")) and bool(x.get("guide")), f"{x['id']}: 취소·언어 표기")
    check(bool(x.get("sourceUrl")) and x["productId"] in x["sourceUrl"], f"{x['id']}: 출처 URL")
check(len({x["city"] for x in new}) == 13, f"신규 상품 도시 {len({x['city'] for x in new})}곳 (기대 13)")
check(sum(1 for x in tours["tours"] if x["city"] == "nagoya") == 6, "나고야 상품 6건")

print("[5] related 양방향")
BACK = {
    "eastern-europe-prague-vienna-budapest": "europe-christmas-market-winter-course",
    "europe-train-eurail-vs-point": "europe-christmas-market-winter-course",
    "sapporo-winter": "sapporo-snow-festival-2027-guide",
    "sapporo-hokkaido-3n4d-winter": "sapporo-snow-festival-2027-guide",
    "tokyo-winter-illumination-yearend-guide": "tokyo-newyear-yearend-hours-guide",
    "tokyo-disney-parks": "tokyo-newyear-yearend-hours-guide",
    "japan-donki-tax-free-guide": "osaka-namba-umeda-shopping-taxfree",
    "osaka-food-route": "osaka-namba-umeda-shopping-taxfree",
    "paris-metro-navigo-guide": "paris-disneyland-ticket-transfer-guide",
    "paris-4n5d-budget": "paris-disneyland-ticket-transfer-guide",
    "phu-quoc-3n4d-4n5d-course": "vietnam-phu-quoc-hon-thom-safari-guide",
    "vietnam-4cities-comparison-guide": "vietnam-phu-quoc-hon-thom-safari-guide",
}
for src, dst in BACK.items():
    check(dst in (by_slug[src].get("related") or []), f"역링크 {src} → {dst}")
    check(src in (by_slug[dst].get("related") or []), f"related 양방향 {dst} → {src}")
for slug in NEW:
    check(len(by_slug[slug].get("related") or []) >= 5, f"{slug}: related 5편 이상")

print("[6] 표기")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
check("가이드 223편" in gi, "/guides/ 223편 표기")
idx_items = json.loads(read(OUT / "search_index.json"))["items"]
counts: dict = {}
for it in idx_items:
    counts[it["k"]] = counts.get(it["k"], 0) + 1
check(counts.get("guide") == 223, f"검색 색인 가이드 {counts.get('guide')}건")
home = read(OUT / "index.html")
check(len(re.findall(r'<article class="pcard', home)) == 179, f"홈 상품 카드 {len(re.findall(r'<article class=\"pcard', home))}장 (기대 179)")
check(all(x["id"] in home for x in new), "신규 상품 41건 홈 카드 노출")

print("[7] 서치콘솔 action.md")
act = read(Path("/workspace/scheduled-actions/🔍-구글-서치콘솔-색인-요청-재시도/action.md"))
check("271개" in act and "224" in act, "action.md 271개·224 URL 반영")
for slug in NEW:
    check(slug in act, f"action.md {slug} 반영")

print()
if fails:
    print(f"[verify_v78] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v78] PASS — 가이드 223 · 사이트맵 271 · 상품 179(신규 41) · 신규 6편(본문 4,000자·표 10+·FAQ 5)")
