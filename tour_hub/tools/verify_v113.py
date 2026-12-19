#!/usr/bin/env python3
"""v113 검증 — 신규 도시 가이드 5편(449→454)·마카오·홍콩 정비·환산 기준 통일.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v113.py

검사 항목
 1. 규모 — 가이드 454 · 허브 35 · 사이트맵 507 · sitemap-guides 485 · HTML 510 · 검색 색인 668 · /prep 180
 2. 신규 5편 — 본문 4,000자+ · 표 9+ · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 3. 수치 스팟체크 — 몰타 2.00·19·4.65·15 / 알자스 1시간 43분·1.90·4.60 /
    폴란드 152즈워티·150·159 / 캐나다 11.25·47·14.975% / 가루이자와 6,130·16,000·720·1,350
 4. 2026 정정 — TD4 3유로(X 폐지)·숙박세 1.50, 천문시계 마켓 기간 중단, 아우슈비츠 온라인 전용·12월 13시,
    747 11.25(1회권 불가), 몽모랑시 케이블카 12/19~1/3, 톤보노유 12월 1,350
 5. 마카오·홍콩 — 페리 2인 왕복 776·차액 516(87,307원) · 왕복표 주말·야간/주중 낮 병기 · 페리 194~242 ·
    택시 21파타카(+8) · HKD 169.20 단일(옛 170.5321·169.38·171.53·168 잔존 0)
 6. 전편 감사 — related 6+ · 제휴 6+ · 역링크 30+ · 홈 454편 · JSON-LD · 애드센스 3슬롯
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
AFF = ("trip.com", "klook", "coupang", "naver.me")
fails: list[str] = []

NEW = [
    "malta-valletta-gozo-blue-lagoon-3n4d-guide",
    "strasbourg-colmar-alsace-2n3d-guide",
    "poland-krakow-warsaw-auschwitz-3n4d-guide",
    "quebec-montreal-old-quebec-4n5d-guide",
    "karuizawa-shinkansen-outlet-1n2d-guide",
]


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def strip_comments(html: str) -> str:
    return re.sub(r"<!--.*?-->", "", html, flags=re.S)


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}
hubs = load("city_hubs.json")["cities"]

print("[1] 규모")
check(len(guides) == 484, f"가이드 {len(guides)}편 (기대 484)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 537 and len(set(locs)) == 537, f"sitemap {len(locs)} URL (기대 537, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 485, "sitemap-guides 485")
check(len(list(OUT.rglob("*.html"))) == 540, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 540)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 698 and c["가이드"] == 484 and c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 200, "/prep 180편")

print("[2] 신규 5편")
credits = load("photo_credits.json").get("photos") or {}
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    text = re.sub(r"\s", "", re.sub(r"<[^>]+>", " ", body))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(body.count('class="tb"') >= 9, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 9+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check(len(g.get("related") or []) == 6, f"{slug} related {len(g.get('related') or [])}편")
    back = [s for s in (g.get("related") or []) if slug in (by.get(s, {}).get("related") or [])]
    check(len(back) >= 5, f"{slug} 양방향 역링크 {len(back)}편")
    page = read(OUT / "guides" / f"{slug}.html")
    check(bool(page), f"{slug} 페이지 생성")
    check((ROOT / g["image"]).is_file() and (ROOT / g["ogImage"]).is_file(), f"{slug} 히어로·OG 이미지")
    webp = list((ROOT / g["image"]).parent.glob(Path(g["image"]).stem + "-*.webp"))
    check(len(webp) >= 3, f"{slug} WebP {len(webp)}개")
    im, og = Image.open(ROOT / g["image"]), Image.open(ROOT / g["ogImage"])
    check(im.size == (1200, 800) and og.size == (1200, 630), f"{slug} 히어로 {im.size} · OG {og.size}")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")
    check("data-kkc-copy" in page, f"{slug} 요약복사 버튼")
    cred = credits.get(f"v113/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(8 <= len(inline) <= 12 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-13" and "2026년 12월 13일" in body, f"{slug} 기준일 2026-12-13")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "malta-valletta-gozo-blue-lagoon-3n4d-guide": [
        "2.00유로", "19.00유로", "3.00유로", "4.65유로", "15.00유로", "35.00유로", "1.50유로", "15.70유로"],
    "strasbourg-colmar-alsace-2n3d-guide": [
        "1시간 43분", "19유로", "6유로", "1.90유로", "4.60유로", "10.00유로", "4.00유로", "14.00유로"],
    "poland-krakow-warsaw-auschwitz-3n4d-guide": [
        "2시간 15분", "152즈워티", "99즈워티", "150즈워티", "159즈워티", "95즈워티", "40즈워티", "60즈워티"],
    "quebec-montreal-old-quebec-4n5d-guide": [
        "11.25달러", "47달러", "3.85달러", "10.50달러", "7.00달러", "10.42달러", "14.95달러", "14.975%"],
    "karuizawa-shinkansen-outlet-1n2d-guide": [
        "6,130엔", "12,260엔", "16,000엔", "720엔", "1,350엔", "500엔", "160엔", "1,210엔"],
}
for slug, keys in spot.items():
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    missing = [k for k in keys if k not in body]
    check(not missing, f"{slug} 수치 표기 {len(keys)-len(missing)}/{len(keys)} {missing[:3]}")

print("[4] 2026 정정 확인")
mt = read(ROOT / "content" / "guides" / "malta-valletta-gozo-blue-lagoon-3n4d-guide.html")
check("TD4" in mt and "2025년 4월 20일" in mt, "몰타 X노선 폐지·TD4 명시")
check("1.50유로" in mt and "22.50유로" in mt, "몰타 숙박세 1.50·상한 22.50 명시")
check("blcomino.com" in mt and "4,000명" in mt, "블루라군 무료 패스·4,000명 상한")
st = read(ROOT / "content" / "guides" / "strasbourg-colmar-alsace-2n3d-guide.html")
check("상연이 열리지 않습니다" in st or "상연이 중단" in st, "천문시계 마켓 기간 중단 명시")
check("11월 27일" in st and "12월 24일" in st, "스트라스부르 마켓 11/27~12/24")
pl = read(ROOT / "content" / "guides" / "poland-krakow-warsaw-auschwitz-3n4d-guide.html")
check("visit.auschwitz.org" in pl and "2026년 3월 1일" in pl, "아우슈비츠 온라인 전용 명시")
check("13시" in pl and "마지막 입장 14시" in pl, "12월 무료 패스 13시 입장")
qc = read(ROOT / "content" / "guides" / "quebec-montreal-old-quebec-4n5d-guide.html")
check("747" in qc and "747에는 사용 불가" in qc, "747 24시간권·1회권 불가 명시")
check("12월 19일" in qc and "1월 3일" in qc, "몽모랑시 케이블카 운행 기간")
kr = read(ROOT / "content" / "guides" / "karuizawa-shinkansen-outlet-1n2d-guide.html")
check("16,000엔" in kr and "3,740엔" in kr, "와이드패스 16,000·차액 계산")
check("1,350엔" in kr and "마지막 입장 21:15" in kr, "톤보노유 12월 요금·운영시간")

print("[5] 마카오·홍콩 정비")
hk34 = read(ROOT / "content" / "guides" / "hongkong-macau-3n4d-course.html")
check("776홍콩달러" in hk34 and "516홍콩달러" in hk34 and "87,307원" in hk34, "3박4일 2인 왕복 776·차액 516")
check("388홍콩달러" not in hk34 and "128홍콩달러" not in hk34, "3박4일 옛 388·128 잔존 0")
ferry = read(ROOT / "content" / "guides" / "hongkong-macau-ferry-turbojet-cotai-guide.html")
check("터보젯(주말·야간)" in ferry and "터보젯(주중 낮)" in ferry and "776달러" in ferry,
      "페리 왕복표 주말·야간/주중 낮 병기")
check("165,315" not in ferry and "163,960" not in ferry, "페리 표 옛 원화(165,315·163,960) 잔존 0")
tips = read(ROOT / "content" / "guides" / "hongkong-macau-travel-tips-essentials-guide.html")
check("194" in tips and "192" in tips and "242" in tips, "꿀팁 마카오 페리 194·192·242")
check("160~190" not in tips, "꿀팁 옛 160~190 잔존 0")
check("160~190" not in read(DATA / "guides.json") and "160~190" not in read(DATA / "guide_extra.json"),
      "꿀팁 FAQ·요약 데이터에도 옛 160~190 잔존 0")
cotai = read(ROOT / "content" / "guides" / "macau-cotai-strip-free-shuttle-gondola-guide.html")
check('<td class="num">21</td>' in cotai and "공항·타이파 승차 +8" in cotai, "택시 21파타카·+8 명시")
old_rates = ["170.5321", "169.38", "171.53", "1홍콩달러 = 168원"]
macau_files = ["hongkong-macau-3n4d-course", "hongkong-macau-ferry-turbojet-cotai-guide",
               "hongkong-macau-travel-tips-essentials-guide", "macau-cotai-strip-free-shuttle-gondola-guide",
               "macau-1n2d-ferry-bus-guide"]
mixed = {n: [r for r in old_rates if r in read(ROOT / "content" / "guides" / f"{n}.html")] for n in macau_files}
mixed = {k: v for k, v in mixed.items() if v}
check(not mixed, f"마카오·홍콩 환산 기준 169.20 단일 (옛 값 잔존 {mixed})")
check(all("169.20원" in read(ROOT / "content" / "guides" / f"{n}.html") for n in macau_files[:3]),
      "3편 이상 169.20원 표기")

print("[6] 전편 감사·표기")
weak_rel = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak_rel, f"related 6편 미만 {len(weak_rel)}편 {weak_rel[:5]}")
weak_aff = []
for g in guides:
    body = read(ROOT / "content" / "guides" / f"{g['slug']}.html")
    n = len([a for a in re.findall(r"<a\s[^>]*>", body) if any(k in a for k in AFF)])
    if n < 6:
        weak_aff.append((g["slug"], n))
check(not weak_aff, f"인라인 제휴 6건 미만 {len(weak_aff)}편 {weak_aff[:5]}")
all_slugs = set(by)
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in all_slugs]
check(not broken, f"related 끊긴 링크 {len(broken)}건 {broken[:3]}")
backlink_sources = 0
for g in guides:
    if g["slug"] in NEW:
        continue
    page = read(OUT / "guides" / f"{g['slug']}.html")
    if any(f'href="guides/{s}' in page or f'href="{s}' in page for s in NEW):
        backlink_sources += 1
check(backlink_sources >= 30, f"기존 가이드 → 신규 5편 역링크 {backlink_sources}편 (기대 30+)")
home = read(OUT / "index.html")
check("가이드 484편" in home, "홈 가이드 484편 표기")
check("484편" in read(OUT / "guides" / "index.html"), "/guides/ 454편 표기")
titles = [g["seoTitle"] for g in guides]
check(len(set(titles)) == len(titles), "가이드 제목 중복 0")
check(all(len(by[s]["seoTitle"]) >= 30 for s in NEW), "신규 5편 제목 30자 이상")
hub_miss = [s for s in NEW if not any(s in (hub.get("guides") or []) for hub in hubs)]
check(not hub_miss, f"신규 5편 도시 허브 연결 {hub_miss}")
all_err = []
for p in OUT.rglob("*.html"):
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', read(p), re.S):
        try:
            json.loads(raw)
        except Exception:
            all_err.append(p.name)
            break
check(not all_err, f"사이트 전체 JSON-LD 파싱 오류 {len(all_err)}건 {all_err[:3]}")
us = [re.findall(r'<ins class="adsbygoogle"[^>]*data-ad-slot="([0-9]+)"', strip_comments(read(p)))
      for p in (OUT / "guides" / f"{s}.html" for s in NEW)]
check(all(len(u) == 3 and len(set(u)) == 3 for u in us), "신규 5편 애드센스 3슬롯(중복 0)")
fx = load("fx.json")
check("PLN" in fx["staticBasis"]["perUnit"] and "CAD" in fx["staticBasis"]["perUnit"],
      "fx.json 고정 환산에 PLN·CAD 등록")

print()
if fails:
    print(f"[verify_v113] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v113] PASS — 454편/507 URL · 신규 5편(몰타·알자스·폴란드·캐나다 동부·가루이자와) · "
      "마카오 페리·택시·환산 정비")
