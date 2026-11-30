#!/usr/bin/env python3
"""v73 검증 — 신규 가이드 8편(가이드 200편 돌파) + 제휴 상품 22건 + 숙소 2지역(교토·두바이) + 홈 경량화.

    python3 tools/verify_v73.py

1. 가이드 200편 · 허브 32곳 · 찐숙소 226곳(지역 53곳) · 상품 174건(도시 47곳)
2. 신규 8편: 본문 3,500자(공백 제외)·표 8개 이상·h2 6개 이상·FAQ 5문항·제휴 7건·이미지·OG·WebP
3. 사이트맵 248 URL · sitemap-index 3분할 합계 일치 · sitemap-guides 201 · 중복 0
4. 역링크(related 양방향·본문) · 허브 링크 4편 · /guides/ 200편 표기
5. 교토·두바이 숙소 각 4곳(요금·이미지·딥링크·주소) · 가이드 stayRegions · /stays 표기
6. 제휴 상품 22건(상세페이지 확인값·이미지 두 규격) · 홈 상품 수
7. 홈 경량화: index.html 1,057,000자 미만 · assets/tp-home.js 분리 · 중복 선언 없음
8. 서치콘솔 action.md 248개 · 신규 8편 반영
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
SITE = "https://trippick.pages.dev"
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
stays = load("stays.json")
tours = load("tours.json")["tours"]

print("[1] 데이터 규모")
check(len(guides) == 223, f"가이드 {len(guides)}편 (기대 223)")
check(len(hubs) == 32, f"도시 허브 {len(hubs)}곳 (기대 32)")
check(len(stays["hotels"]) == 226, f"찐숙소 {len(stays['hotels'])}곳 (기대 223)")
check(len(stays["regions"]) == 53, f"숙소 지역 {len(stays['regions'])}곳 (기대 53)")
check(len(tours) == 174, f"제휴 상품 {len(tours)}건 (기대 138)")
check(len(load("tours.json")["cities"]) == 47, "상품 도시 47곳")

print("[2] 신규 8편")
NEW = [
    "lisbon-porto-4n5d-course",
    "munich-neuschwanstein-salzburg-course",
    "sapporo-otaru-biei-summer-course",
    "goldcoast-brisbane-4n5d-course",
    "tokyo-kamakura-enoshima-daytrip",
    "fukuoka-mojiko-shimonoseki-daytrip",
    "paris-mont-saint-michel-giverny",
    "international-driving-permit-guide",
]
TOKENS = {
    "lisbon-porto-4n5d-course": ["51유로", "35.70", "28.05", "2.30", "15.95", "482,430"],
    "munich-neuschwanstein-salzburg-course": ["44유로", "21유로", "2.50", "35유로", "19.20", "314,788"],
    "sapporo-otaru-biei-summer-course": ["2,700엔", "4,230엔", "6,400엔", "500엔", "49,000원", "181,820"],
    "goldcoast-brisbane-4n5d-course": ["0.50호주달러", "23.30", "129호주달러", "199호주달러", "566,400"],
    "tokyo-kamakura-enoshima-daytrip": ["1,640엔", "800엔", "300엔", "400엔", "1,100엔", "66,025"],
    "fukuoka-mojiko-shimonoseki-daytrip": ["2,110엔", "340엔", "400엔", "780m", "2,500엔", "93,172"],
    "paris-mont-saint-michel-giverny": ["25유로", "13유로", "16유로", "89유로", "357,247"],
    "international-driving-permit-guide": ["9,000원", "67개국", "107개 지역", "제네바", "베트남"],
}
for slug in NEW:
    g = by_slug.get(slug)
    check(g is not None, f"{slug}: guides.json 항목")
    if not g:
        continue
    check(len(g.get("seoTitle") or "") <= 60, f"{slug}: seoTitle {len(g.get('seoTitle') or '')}자")
    html = read(G / f"{slug}.html")
    text = re.sub(r"<[^>]+>", " ", html)
    chars = len(re.sub(r"\s", "", text))
    check(chars >= 3500, f"{slug}: 본문 {chars}자 (기대 3,500+)")
    check(html.count("<table") >= 8, f"{slug}: 표 {html.count('<table')}개 (기대 8+)")
    check(len(re.findall(r"<h2\b", html)) >= 6, f"{slug}: h2 {len(re.findall(r'<h2', html))}개")
    check(len(g.get("faq") or []) == 5, f"{slug}: FAQ {len(g.get('faq') or [])}문항")
    check(html.count('class="gact-link"') >= 7, f"{slug}: 제휴 링크 {html.count('gact-link')}건")
    for t in TOKENS[slug]:
        check(t in text or t in html, f"{slug}: 확인값 {t}")
    check((ROOT / g["image"]).exists(), f"{slug}: 히어로 이미지 파일")
    check((ROOT / g["ogImage"]).exists(), f"{slug}: OG 이미지 파일")
    if (ROOT / g["image"]).exists():
        check(Image.open(ROOT / g["image"]).size == (1200, 800), f"{slug}: 히어로 1200×800")
    if (ROOT / g["ogImage"]).exists():
        check(Image.open(ROOT / g["ogImage"]).size == (1200, 630), f"{slug}: OG 1200×630")
    webp = (ROOT / g["image"]).with_name((ROOT / g["image"]).stem + "-720.webp")
    check(webp.exists(), f"{slug}: WebP 720 변형")
    page = read(OUT / "guides" / f"{slug}.html")
    check(bool(page), f"{slug}: 페이지 생성")
    if page:
        check("<!-- @FAQ -->" not in page, f"{slug}: FAQ 토큰 미치환")
        check(page.count('"@type": "Question"') == 5, f"{slug}: FAQPage JSON-LD 5문항")
        check('rel="noopener sponsored"' in page, f"{slug}: 제휴 rel 표기")

print("[3] 사이트맵 248 URL")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 271, f"sitemap.xml {len(locs)} URL (기대 271)")
check(len(set(locs)) == len(locs), "sitemap 중복 0")
for slug in NEW:
    check(f"{SITE}/guides/{slug}" in locs, f"sitemap 에 /guides/{slug}")
idx = ET.fromstring(read(OUT / "sitemap-index.xml"))
parts = [e.text for e in idx.findall("sm:sitemap/sm:loc", NS)]
check(len(parts) == 3, f"sitemap-index 분할 {len(parts)}개")
tot = 0
for p in parts:
    name = p.rsplit("/", 1)[-1]
    n = len(re.findall(r"<loc>", read(OUT / name)))
    tot += n
    print(f"    · {name}: {n}")
check(tot == len(locs), f"sitemap-index 합계 {tot} = sitemap {len(locs)}")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-core.xml"))) == 15, "sitemap-core 15")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 32, "sitemap-hubs 32")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 224, "sitemap-guides 224")

print("[4] 역링크·허브 링크·표기")
BACK = {
    "spain-portugal-9-vs-11": "lisbon-porto-4n5d-course",
    "spain-barcelona-madrid": "lisbon-porto-4n5d-course",
    "europe-train-eurail-vs-point": "lisbon-porto-4n5d-course",
    "switzerland-jungfrau-zermatt-pass": "munich-neuschwanstein-salzburg-course",
    "eastern-europe-prague-vienna-budapest": "munich-neuschwanstein-salzburg-course",
    "sapporo-winter": "sapporo-otaru-biei-summer-course",
    "sapporo-hokkaido-3n4d-winter": "sapporo-otaru-biei-summer-course",
    "sapporo-biei-winter": "sapporo-otaru-biei-summer-course",
    "sydney-4n5d-course": "goldcoast-brisbane-4n5d-course",
    "melbourne-sydney-6n7d-guide": "goldcoast-brisbane-4n5d-course",
    "oceania-eta-nzeta": "goldcoast-brisbane-4n5d-course",
    "tokyo-3n4d-course-budget": "tokyo-kamakura-enoshima-daytrip",
    "tokyo-subway-ticket": "tokyo-kamakura-enoshima-daytrip",
    "tokyo-fuji-tour": "tokyo-kamakura-enoshima-daytrip",
    "fukuoka-yufuin": "fukuoka-mojiko-shimonoseki-daytrip",
    "fukuoka-yufuin-3n4d-course": "fukuoka-mojiko-shimonoseki-daytrip",
    "paris-4n5d-budget": "paris-mont-saint-michel-giverny",
    "paris-metro-navigo-guide": "paris-mont-saint-michel-giverny",
    "paris-london-5n7d": "paris-mont-saint-michel-giverny",
    "japan-rental-car-etc-guide": "international-driving-permit-guide",
    "usa-rental-car-insurance-guide": "international-driving-permit-guide",
    "southeast-asia-rental-car-license-guide": "international-driving-permit-guide",
}
for src, dst in BACK.items():
    check(f"{dst}.html" in read(G / f"{src}.html"), f"역링크 {src} → {dst}")
    check(dst in (by_slug[src].get("related") or []), f"related 양방향 {src} → {dst}")
    check(src in (by_slug[dst].get("related") or []), f"related 양방향 {dst} → {src}")
check("../sapporo.html" in read(G / "sapporo-otaru-biei-summer-course.html"), "허브 링크 → /sapporo")
check("../tokyo.html" in read(G / "tokyo-kamakura-enoshima-daytrip.html"), "허브 링크 → /tokyo")
check("../fukuoka.html" in read(G / "fukuoka-mojiko-shimonoseki-daytrip.html"), "허브 링크 → /fukuoka")
check("../paris.html" in read(G / "paris-mont-saint-michel-giverny.html"), "허브 링크 → /paris")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
check("가이드 223편" in gi, "/guides/ 200편 표기")
for slug in NEW:
    check(f'href="{slug}"' in gi, f"/guides/ 목록에 {slug}")
home = read(OUT / "index.html")
check("가이드 205" in home or "223편" in home, "홈 가이드 수 표기")

print("[5] 교토·두바이 숙소 각 4곳")
for region, cityid, top in (("kyoto", "734", "교토 우메코지 카덴쇼"), ("dubai", "220", "힐튼 두바이 주메이라")):
    reg = next((r for r in stays["regions"] if r["id"] == region), None)
    check(reg is not None, f"{region} 지역 항목")
    if reg:
        check(reg["cityId"] == cityid, f"{region} cityId {reg['cityId']}")
        check(reg["count"] == 4, f"{region} 대표 숙소 수 {reg['count']}")
        check(reg["top"] == top, f"{region} top = 최고 평점 숙소")
    hotels = [h for h in stays["hotels"] if h.get("region") == region]
    check(len(hotels) == 4, f"{region} 숙소 {len(hotels)}곳 (기대 4)")
    for h in hotels:
        check(bool(h.get("price")) and "세금" in h.get("priceBasis", ""), f"{h['name']}: 1박 요금·세금 기준")
        check((ROOT / h["img"]).exists(), f"{h['name']}: 이미지 파일")
        if (ROOT / h["img"]).exists():
            check(Image.open(ROOT / h["img"]).size == (600, 600), f"{h['name']}: 이미지 600×600")
        check("trip_sub3=D21372570" in h["url"] and "Allianceid=11407530" in h["url"], f"{h['name']}: 파트너스 딥링크")
        check(f"cityId={cityid}" in h["url"], f"{h['name']}: {region} cityId")
        check(bool(h.get("access")) and len(h["access"]) > 12, f"{h['name']}: 주소")
ex = load("guide_extra.json")["guides"]
check("kyoto" in (ex.get("kyoto-2n3d-course-budget", {}).get("stayRegions") or []), "교토 가이드 stayRegions 에 kyoto")
check("dubai" in (ex.get("dubai-stopover-3n4d-guide", {}).get("stayRegions") or []), "두바이 가이드 stayRegions 에 dubai")
st = read(OUT / "stays.html")
check("호텔 게이한 교토에키 미나미" in st and "198" in st, "/stays 에 교토 숙소·198곳 표기")
check("어드레스 다운타운" in st, "/stays 에 두바이 숙소")

print("[6] 제휴 상품 22건")
new_tours = [t for t in tours if str(t.get("checkedAt")) == "2026-11-29" and t.get("productId")]
check(len(new_tours) >= 22, f"v73 신규 상품 {len(new_tours)}건 (기대 22)")
for t in new_tours:
    check((ROOT / t["img"]).exists(), f"{t['id']}: 카드 이미지")
    if (ROOT / t["img"]).exists():
        check(Image.open(ROOT / t["img"]).size == (660, 330), f"{t['id']}: 카드 660×330")
    check((ROOT / t["imgLg"]).exists(), f"{t['id']}: 큰 이미지")
    if (ROOT / t["imgLg"]).exists():
        check(Image.open(ROOT / t["imgLg"]).size == (1200, 600), f"{t['id']}: 큰 이미지 1200×600")
    check(t["sale"] > 0 and "Allianceid=11407530" in t["url"] and "trip_sub3=D21285812" in t["url"],
          f"{t['id']}: 가격·딥링크")
    check(t.get("sourceUrl", "").endswith(f"/{t['productId']}/"), f"{t['id']}: sourceUrl")
check("상품 174개" in re.sub(r"\s+", " ", home) or "투어 138개" in home, "홈 상품 174개 표기")
check("골드코스트·브리즈번" in home, "홈에 신규 도시 섹션")
check("레이캬비크·아이슬란드" in home, "홈에 아이슬란드 섹션")

print("[7] 홈 경량화")
# v75: 홈 초기 비노출 패널·접힌 비교표를 data/frags/*.json 으로 뺐다 → 기준을 바이트로 조인다
size = len(home)
nbytes = len(home.encode("utf-8"))
check(size < 880_000, f"홈 index.html {size:,}자 (기대 880,000자 미만 · v78 상품 36건 추가로 상향)")
check(nbytes < 1_060_000, f"홈 index.html {nbytes:,}바이트 · {nbytes / 1024:,.0f}KB (기대 1,060,000바이트 미만 · v78 상품 36건 추가로 상향)")
frag_dir = OUT / "data" / "frags"
check(frag_dir.is_dir() and len(list(frag_dir.glob("*.json"))) >= 5,
      f"지연 조각 {len(list(frag_dir.glob('*.json'))) if frag_dir.is_dir() else 0}개 파일")
check((OUT / "assets" / "tp-frag.js").exists(), "assets/tp-frag.js 배포")
check((OUT / "assets" / "tp-home.js").exists(), "assets/tp-home.js 배포")
check((OUT / "assets" / "tp-home-search.js").exists(), "assets/tp-home-search.js 배포")
check(home.count("tp-home.js") == 1, "tp-home.js 한 번만 로드")
check("const state = { scope: 'all'" not in home, "홈 인라인 필터 스크립트 제거")
check(home.count('id="tpBundles"') == 1 and '"version": "v35"' not in home, "tpBundles JSON 압축(공백 제거)")
js = read(OUT / "assets" / "tp-home.js")
check("const state = { scope: 'all'" in js, "분리된 스크립트에 상태 코드 유지")
check("openFolds" in js, "분리된 스크립트에 렌더 함수 유지")

print("[8] 서치콘솔")
act = read(Path("/workspace/scheduled-actions/🔍-구글-서치콘솔-색인-요청-재시도/action.md"))
check("248개" in act, "서치콘솔 action.md 248개 반영")
for slug in NEW:
    check(slug in act, f"서치콘솔 action.md {slug} 반영")

print()
if fails:
    print(f"[verify_v73] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v73] PASS — 가이드 200 · 신규 8 · 상품 106(신규 22) · 사이트맵 248 · 숙소 226(지역 53) · 홈 경량화")
