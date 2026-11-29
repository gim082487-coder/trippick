#!/usr/bin/env python3
"""v71 검증 — 신규 가이드 3편(나트랑·달랏 / 모바일 스이카·파스모·이코카 / 입국 면세 800달러) + 안산·대부도 숙소 4곳.

    python3 tools/verify_v71.py

1. 가이드 182편 · 허브 32곳 · 찐숙소 186곳(지역 43곳, 안산·대부도 4곳)
2. 신규 3편: 본문 3,000자(공백 제외)·표 5개 이상·h2 6개 이상·FAQ 5문항·제휴 6건·이미지·OG·확인값
3. 사이트맵 230 URL · sitemap-index 3분할 합계 일치 · sitemap-guides 183 · 중복 0
4. 역링크 9편 · 허브 링크 2편 · /guides/ 182편 표기
5. 안산·대부도 숙소 4곳(세금 포함 요금·이미지·딥링크) · 대부도 가이드 연결
6. 서치콘솔 action.md 230개 · 신규 3편 반영
"""
from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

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

print("[1] 데이터 규모")
check(len(guides) == 182, f"가이드 {len(guides)}편 (기대 182)")
check(len(hubs) == 32, f"도시 허브 {len(hubs)}곳 (기대 32)")
check(len(stays["hotels"]) == 186, f"찐숙소 {len(stays['hotels'])}곳 (기대 186)")
check(len(stays["regions"]) == 43, f"숙소 지역 {len(stays['regions'])}곳 (기대 43)")
ansan = next((r for r in stays["regions"] if r["id"] == "ansan"), None)
check(ansan is not None, "안산·대부도 지역 항목")
if ansan:
    check(ansan["cityId"] == "90739", f"안산 cityId {ansan['cityId']}")
    check(ansan["count"] == 4, f"안산 대표 숙소 수 {ansan['count']}")
    check(any(x["slug"] == "daebudo-daytrip-1n2d-course" for x in ansan["guides"]),
          "안산 지역 → 대부도 가이드 연결")

print("[2] 신규 3편")
NEW = {
    "nha-trang-dalat-3n4d-course": ["50,000", "175,000", "1,050,000", "400,000", "250,000", "406,727", "0.0518"],
    "japan-mobile-suica-pasmo-icoca-guide": ["28일", "180일", "500엔", "220엔", "20,000엔", "1,342", "1,000엔"],
    "korea-customs-duty-free-limit-guide": ["800달러", "2리터", "200개비", "100ml", "30%", "20만원", "1,342.82"],
}
TOKENS = {
    "nha-trang-dalat-3n4d-course": ["50,000", "175,000", "1,050,000", "400,000", "250,000", "406,727", "0.0518"],
    "japan-mobile-suica-pasmo-icoca-guide": ["28일", "180일", "500엔", "220엔", "20,000엔", "1,000엔", "8.3788"],
    "korea-customs-duty-free-limit-guide": ["800달러", "2리터", "200개비", "100ml", "30%", "20만원", "1,342.82"],
}
from PIL import Image  # noqa: E402

for slug, tokens in TOKENS.items():
    g = by_slug.get(slug)
    check(g is not None, f"{slug}: guides.json 항목")
    if not g:
        continue
    check(len(g.get("seoTitle") or "") <= 60, f"{slug}: seoTitle {len(g.get('seoTitle') or '')}자")
    html = read(G / f"{slug}.html")
    text = re.sub(r"<[^>]+>", " ", html)
    chars = len(re.sub(r"\s", "", text))
    check(chars >= 3000, f"{slug}: 본문 {chars}자 (기대 3,000+)")
    check(html.count("<table") >= 5, f"{slug}: 표 {html.count('<table')}개 (기대 5+)")
    check(len(re.findall(r"<h2\b", html)) >= 6, f"{slug}: h2 {len(re.findall(r'<h2', html))}개")
    check(len(g.get("faq") or []) == 5, f"{slug}: FAQ {len(g.get('faq') or [])}문항")
    check(html.count('class="gact-link"') >= 6, f"{slug}: 제휴 링크 {html.count('gact-link')}건")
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
    page = read(OUT / "guides" / f"{slug}.html")
    check(bool(page), f"{slug}: 페이지 생성")
    if page:
        check("<!-- @FAQ -->" not in page, f"{slug}: FAQ 토큰 미치환")
        check(page.count('"@type": "Question"') == 5, f"{slug}: FAQPage JSON-LD 5문항")
        check('rel="noopener sponsored"' in page, f"{slug}: 제휴 rel 표기")
        check(any(x in page for x in ("../exchange", "../passes", "../checklist", "../sos")),
              f"{slug}: 도구 링크")

print("[3] 사이트맵 230 URL")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 230, f"sitemap.xml {len(locs)} URL (기대 230)")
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
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 32, "sitemap-hubs 32")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 183, "sitemap-guides 183")

print("[4] 역링크·허브 링크·표기")
BACK = {
    "nhatrang-3n4d-food-resort": "nha-trang-dalat-3n4d-course",
    "nhatrang-dalat-tour-vs-free": "nha-trang-dalat-3n4d-course",
    "vietnam-4cities-comparison-guide": "nha-trang-dalat-3n4d-course",
    "japan-ic-card": "japan-mobile-suica-pasmo-icoca-guide",
    "tokyo-subway-ticket": "japan-mobile-suica-pasmo-icoca-guide",
    "kansai-airport-osaka-kyoto-transfer": "japan-mobile-suica-pasmo-icoca-guide",
    "airport-checkin-customs-guide": "korea-customs-duty-free-limit-guide",
    "entry-immigration-guide": "korea-customs-duty-free-limit-guide",
    "travel-insurance-guide": "korea-customs-duty-free-limit-guide",
}
for src, dst in BACK.items():
    check(f"{dst}.html" in read(G / f"{src}.html"), f"역링크 {src} → {dst}")
check('../nhatrang.html' in read(G / "nha-trang-dalat-3n4d-course.html"), "허브 링크 → /nhatrang")
jp = read(G / "japan-mobile-suica-pasmo-icoca-guide.html")
check('../tokyo.html' in jp and '../osaka.html' in jp, "허브 링크 → /tokyo · /osaka")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
check("가이드 182편" in gi, "/guides/ 182편 표기")
for slug in NEW:
    check(f'href="{slug}"' in gi, f"/guides/ 목록에 {slug}")
home = read(OUT / "index.html")
check("가이드 182" in home or "182편" in home, "홈 가이드 수 표기")

print("[5] 안산·대부도 숙소")
hotels = [h for h in stays["hotels"] if h.get("region") == "ansan"]
check(len(hotels) == 4, f"안산·대부도 숙소 {len(hotels)}곳 (기대 4)")
for h in hotels:
    check(bool(h.get("price")) and "세금" in h.get("priceBasis", ""), f"{h['name']}: 세금 포함 1박 요금")
    check((ROOT / h["img"]).exists(), f"{h['name']}: 이미지 파일")
    if (ROOT / h["img"]).exists():
        check(Image.open(ROOT / h["img"]).size == (600, 600), f"{h['name']}: 이미지 600×600")
    check("trip_sub3=D21372570" in h["url"] and "Allianceid=11407530" in h["url"], f"{h['name']}: 파트너스 딥링크")
    check(bool(h.get("access")) and "안산" in h["access"], f"{h['name']}: 주소")
ex = load("guide_extra.json")["guides"]["daebudo-daytrip-1n2d-course"]
check("ansan" in (ex.get("stayRegions") or []), "대부도 가이드 stayRegions 에 ansan")
st = read(OUT / "stays.html")
check("대부도호텔마리나" in st and "186" in st, "/stays 에 대부도 숙소·186곳 표기")

print("[6] 서치콘솔")
act = read(Path("/workspace/scheduled-actions/🔍-구글-서치콘솔-색인-요청-재시도/action.md"))
check("230개" in act, "서치콘솔 action.md 230개 반영")
for slug in NEW:
    check(slug in act, f"서치콘솔 action.md {slug} 반영")

print()
if fails:
    print(f"[verify_v71] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v71] PASS — 가이드 182 · 신규 3 · 사이트맵 230 · 허브 32 · 숙소 186(지역 43)")
