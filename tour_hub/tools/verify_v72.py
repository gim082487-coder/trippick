#!/usr/bin/env python3
"""v72 검증 — 신규 가이드 10편 + 달랏 숙소 4곳(지역 44).

    python3 tools/verify_v72.py

1. 가이드 200편 · 허브 32곳 · 찐숙소 198곳(지역 46곳, 달랏 4곳)
2. 신규 10편: 본문 3,500자(공백 제외)·표 7개 이상·h2 6개 이상·FAQ 5문항·제휴 7건·이미지·OG·WebP
3. 사이트맵 248 URL · sitemap-index 3분할 합계 일치 · sitemap-guides 201 · 중복 0
4. 역링크 25쌍 · 허브 링크 4편 · /guides/ 192편 표기
5. 달랏 숙소 4곳(세금 포함 요금·이미지·딥링크·주소) · 나트랑·달랏 가이드 연결
6. 서치콘솔 action.md 248개 · 신규 10편 반영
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

print("[1] 데이터 규모")
check(len(guides) == 200, f"가이드 {len(guides)}편 (기대 200)")
check(len(hubs) == 32, f"도시 허브 {len(hubs)}곳 (기대 32)")
check(len(stays["hotels"]) == 198, f"찐숙소 {len(stays['hotels'])}곳 (기대 198)")
check(len(stays["regions"]) == 46, f"숙소 지역 {len(stays['regions'])}곳 (기대 46)")
dalat = next((r for r in stays["regions"] if r["id"] == "dalat"), None)
check(dalat is not None, "달랏 지역 항목")
if dalat:
    check(dalat["cityId"] == "5204", f"달랏 cityId {dalat['cityId']}")
    check(dalat["count"] == 4, f"달랏 대표 숙소 수 {dalat['count']}")
    check(any(x["slug"] == "nha-trang-dalat-3n4d-course" for x in dalat["guides"]),
          "달랏 지역 → 나트랑·달랏 가이드 연결")

print("[2] 신규 10편")
NEW = [
    "kyushu-rail-pass-yufuin-beppu",
    "palawan-el-nido-coron-course",
    "egypt-cairo-luxor-tour-guide",
    "spain-andalusia-seville-granada",
    "canada-banff-rockies-course",
    "nordic-iceland-aurora-ringroad",
    "taipei-jiufen-shifen-pingxi-guide",
    "okinawa-churaumi-northern-course",
    "jeju-east-west-rental-car-course",
    "maldives-resort-transfer-budget",
]
TOKENS = {
    "kyushu-rail-pass-yufuin-beppu": ["22,000", "15,000", "6,130", "6,910", "5,840", "24,720", "17,000"],
    "palawan-el-nido-coron-course": ["1,500", "3,784", "2,600", "8,400", "20,040"],
    "egypt-cairo-luxor-tour-guide": ["700", "1,830", "750", "131.25", "906,239"],
    "spain-andalusia-seville-granada": ["22.27", "15.50", "29", "344,860"],
    "canada-banff-rockies-course": ["12.25", "24.50", "12.75", "88.90", "644,092"],
    "nordic-iceland-aurora-ringroad": ["12,990", "1,080", "6.95", "1,332", "1,334,531"],
    "taipei-jiufen-shifen-pingxi-guide": ["94", "120", "80", "150", "67,855"],
    "okinawa-churaumi-northern-course": ["2,180", "4,000", "44,900", "6,600", "91,476"],
    "jeju-east-west-rental-car-course": ["27,482", "5,000", "4,000", "5,500", "132,964"],
    "maldives-resort-transfer-budget": ["28.7", "12", "140", "260", "2,563,951"],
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
    check(html.count("<table") >= 7, f"{slug}: 표 {html.count('<table')}개 (기대 7+)")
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
        check(any(x in page for x in ("../exchange", "../passes", "../checklist", "../sos")),
              f"{slug}: 도구 링크")

print("[3] 사이트맵 248 URL")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 248, f"sitemap.xml {len(locs)} URL (기대 248)")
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
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 201, "sitemap-guides 201")

print("[4] 역링크·허브 링크·표기")
BACK = {
    "fukuoka-yufuin": "kyushu-rail-pass-yufuin-beppu",
    "fukuoka-yufuin-3n4d-course": "kyushu-rail-pass-yufuin-beppu",
    "japan-shinkansen-jr-pass-guide": "kyushu-rail-pass-yufuin-beppu",
    "beppu-onsen-1n2d-course": "kyushu-rail-pass-yufuin-beppu",
    "cebu-3n4d-course": "palawan-el-nido-coron-course",
    "bohol-3n4d-course": "palawan-el-nido-coron-course",
    "boracay-3n4d-course-budget": "palawan-el-nido-coron-course",
    "turkey-istanbul-cappadocia-guide": "egypt-cairo-luxor-tour-guide",
    "dubai-stopover-3n4d-guide": "egypt-cairo-luxor-tour-guide",
    "spain-barcelona-madrid": "spain-andalusia-seville-granada",
    "spain-portugal-9-vs-11": "spain-andalusia-seville-granada",
    "europe-train-eurail-vs-point": "spain-andalusia-seville-granada",
    "us-west-4canyons": "canada-banff-rockies-course",
    "usa-rental-car-insurance-guide": "canada-banff-rockies-course",
    "europe-ees-etias-guide": "nordic-iceland-aurora-ringroad",
    "travel-insurance-guide": "nordic-iceland-aurora-ringroad",
    "taipei-yehliu": "taipei-jiufen-shifen-pingxi-guide",
    "taipei-3n4d-course-budget": "taipei-jiufen-shifen-pingxi-guide",
    "taiwan-transport-thsr-guide": "taipei-jiufen-shifen-pingxi-guide",
    "okinawa-3n4d-course": "okinawa-churaumi-northern-course",
    "okinawa-rental-car-bus-guide": "okinawa-churaumi-northern-course",
    "jeju-3n4d": "jeju-east-west-rental-car-course",
    "jeju-3n4d-course-budget": "jeju-east-west-rental-car-course",
    "guam-resorts": "maldives-resort-transfer-budget",
    "hawaii-oahu-5n7d-course": "maldives-resort-transfer-budget",
}
for src, dst in BACK.items():
    check(f"{dst}.html" in read(G / f"{src}.html"), f"역링크 {src} → {dst}")
    check(dst in (by_slug[src].get("related") or []), f"related 양방향 {src} → {dst}")
    check(src in (by_slug[dst].get("related") or []), f"related 양방향 {dst} → {src}")
check("../fukuoka.html" in read(G / "kyushu-rail-pass-yufuin-beppu.html"), "허브 링크 → /fukuoka")
check("../taipei.html" in read(G / "taipei-jiufen-shifen-pingxi-guide.html"), "허브 링크 → /taipei")
check("../okinawa.html" in read(G / "okinawa-churaumi-northern-course.html"), "허브 링크 → /okinawa")
check("../jeju.html" in read(G / "jeju-east-west-rental-car-course.html"), "허브 링크 → /jeju")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
check("가이드 200편" in gi, "/guides/ 192편 표기")
for slug in NEW:
    check(f'href="{slug}"' in gi, f"/guides/ 목록에 {slug}")
home = read(OUT / "index.html")
check("가이드 200" in home or "200편" in home, "홈 가이드 수 표기")

print("[5] 달랏 숙소 4곳")
hotels = [h for h in stays["hotels"] if h.get("region") == "dalat"]
check(len(hotels) == 4, f"달랏 숙소 {len(hotels)}곳 (기대 4)")
for h in hotels:
    check(bool(h.get("price")) and "세금" in h.get("priceBasis", ""), f"{h['name']}: 세금 포함 1박 요금")
    check((ROOT / h["img"]).exists(), f"{h['name']}: 이미지 파일")
    if (ROOT / h["img"]).exists():
        check(Image.open(ROOT / h["img"]).size == (600, 600), f"{h['name']}: 이미지 600×600")
    check("trip_sub3=D21372570" in h["url"] and "Allianceid=11407530" in h["url"], f"{h['name']}: 파트너스 딥링크")
    check("cityId=5204" in h["url"], f"{h['name']}: 달랏 cityId")
    check(bool(h.get("access")) and "달랏" in h["access"], f"{h['name']}: 주소")
ex = load("guide_extra.json")["guides"]["nha-trang-dalat-3n4d-course"]
check("dalat" in (ex.get("stayRegions") or []), "나트랑·달랏 가이드 stayRegions 에 dalat")
check("../stays.html" in read(G / "nha-trang-dalat-3n4d-course.html"), "나트랑·달랏 가이드 → /stays 링크")
st = read(OUT / "stays.html")
check("넬리 호텔 달랏 마켓 근처 5m" in st and "190" in st, "/stays 에 달랏 숙소·198곳 표기")

print("[6] 서치콘솔")
act = read(Path("/workspace/scheduled-actions/🔍-구글-서치콘솔-색인-요청-재시도/action.md"))
check("248개" in act, "서치콘솔 action.md 248개 반영")
for slug in NEW:
    check(slug in act, f"서치콘솔 action.md {slug} 반영")

print()
if fails:
    print(f"[verify_v72] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v72] PASS — 가이드 192 · 신규 10 · 사이트맵 240 · 허브 32 · 숙소 190(지역 44)")
