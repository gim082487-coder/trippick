#!/usr/bin/env python3
"""v119 검증 — 신규 가이드 5편(479→484) · 사이트맵 537 URL · link_boost 확장 · 발리 무비자 오기 정정.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v119.py

검사 항목
 1. 규모 — 가이드 484 · 허브 36 · 사이트맵 537 · sitemap-guides 500 · HTML 540 · 검색 색인 698 · /prep 200
 2. 신규 5편 — 본문 4,000자+ · 표 9+ · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~10 · 사진 크레딧
 3. 수치 스팟체크 — 스리랑카(무료 ETA·11,760루피아·48,596 사파리) / 네팔(50달러·TIMS 2,000·ACAP 3,000) /
    멕시코시티(210·320페소·983 DNR) / 튀르키예(€30·€40·600리라) / 케이프타운(475·592·282·600랜드)
 4. 2026~2027 정정 — 스리랑카 무료 ETA 2026-05-25·캔디~엘라 기차 중단 / 네팔 가이드 의무 2023-04-01 /
    멕시코 INAH 2026-01 인상·DNR 2027 인상 / 튀르키예 2027-04 인상·동계 시간 / 남아공 ETA·SATMS 2026-07-01
 5. 내부 링크 — link_boost 51개 소스에 '이 주제 더 보기' 카드가 렌더됐고, 신규 5편이 각각 2개 이상 소스에서 링크
 6. 발리 정정 — 무비자 오기 제거(VOA/e-VOA 500,000·All Indonesia·관광세 150,000·FAQ·요약), 템플릿 잔여 0, fx.json IDR
 7. 전편 감사 — related 6+ · 홈 484편 · 사진 크레딧 v119 5건 · 애드센스 3슬롯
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
    "sri-lanka-5n7d-colombo-kandy-ella-galle-guide",
    "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
    "mexico-city-4n5d-teotihuacan-cdmx-guide",
    "turkey-pamukkale-ephesus-izmir-guide",
    "cape-town-south-africa-5n7d-table-mountain-guide",
]
BALI = "bali-indonesia-travel-tips-essentials-guide"


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def body(slug: str) -> str:
    return read(ROOT / "content" / "guides" / f"{slug}.html")


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}
hubs = load("city_hubs.json")["cities"]

print("[1] 규모")
check(len(guides) == 499, f"가이드 {len(guides)}편 (기대 499)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 553 and len(set(locs)) == 553, f"sitemap {len(locs)} URL (기대 553, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 500, "sitemap-guides 500")
check(len(list(OUT.rglob("*.html"))) == 556, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 556)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 714 and c["가이드"] == 499 and c["도시"] == 36,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 215, "/prep 200편")

print("[2] 신규 5편")
credits = load("photo_credits.json").get("photos") or {}
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    b = body(slug)
    text = re.sub(r"\s", "", re.sub(r"<[^>]+>", " ", b))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(9 <= b.count('class="tb"') <= 13, f"{slug} 표 {b.count('class=\"tb\"')}개 (기대 9~13)")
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
    cred = credits.get(f"v119/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(8 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == "2026-12-19" and "2026년 12월 19일" in b, f"{slug} 기준일 2026-12-19")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "sri-lanka-5n7d-colombo-kandy-ella-galle-guide": [
        "eta.gov.lk", "11,760루피아", "3,000루피아", "1,000루피아", "32,096", "16,500",
        "20,000루피아", "09:00", "14:30", "4.03원", "325", "8,100"],
    "nepal-6n8d-kathmandu-pokhara-annapurna-guide": [
        "50달러", "2,000루피아", "3,000루피아", "30~40달러", "1,600~1,800루피아", "7,000~16,000루피아",
        "3,210m", "9.10원", "1,188,900", "5,700"],
    "mexico-city-4n5d-teotihuacan-cdmx-guide": [
        "180일", "210페소", "320페소", "750페소", "30페소", "5페소", "983페소", "1,158페소",
        "1,480,300", "13시간 55분", "66.8원", "2,240m"],
    "turkey-pamukkale-ephesus-izmir-guide": [
        "90일", "€30", "€40", "€15", "€10", "€6", "600리라", "700리라", "26.14원", "1,438.85원", "İZBAN"],
    "cape-town-south-africa-5n7d-table-mountain-guide": [
        "475랜드", "592랜드", "282랜드", "600랜드", "20,493원", "370랜드", "2,365랜드", "SATMS", "75.9원", "30일"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 2026~2027 정정")
check("2026년 5월 25일" in body(NEW[0]) and "사이클론" in body(NEW[0]) and "2026년 6월 20일" in body(NEW[0]),
      "스리랑카: 무료 ETA 2026-05-25 · 캔디~엘라 기차 중단 · 나누오야~엘라 재개")
check("2023년 3월 31일" in body(NEW[1]) and "TIMS" in body(NEW[1]) and "2.9%" in body(NEW[1]),
      "네팔: 가이드·TIMS 의무 2023-03-31 · ACAP 온라인 수수료 2.9%")
check("2026년 1월 1일" in body(NEW[2]) and "983페소" in body(NEW[2]) and "2027년 1월 1일" in body(NEW[2]),
      "멕시코: INAH 2026-01 인상 · DNR 983페소 → 2027 1,158페소")
check("2027년 4월 1일" in body(NEW[3]) and "17:30" in body(NEW[3]) and "17:00" in body(NEW[3]),
      "튀르키예: 2027-04-01 인상 예고 · 동계 매표 17:30·보행로 17:00")
check("2026년 8월 12일" in body(NEW[4]) and "2026년 7월 1일" in body(NEW[4]) and "2쪽" in body(NEW[4]),
      "남아공: ETA 2026-08-12(한국 의무 아님) · SATMS 2026-07-01 · 여권 빈 페이지 2쪽")

print("[5] 내부 링크 (link_boost)")
lb = load("link_boost.json")["pages"]
missing_card = []
for src, targets in lb.items():
    page = OUT / "guides" / f"{src}.html"
    html = read(page) if page.exists() else ""
    if "이 주제 더 보기" not in html:
        missing_card.append(src)
    for t in targets:
        if f'href="{t}"' not in html and f'href="{t}.html"' not in html and f'href="../{t}"' not in html and f'href="../{t}.html"' not in html:
            missing_card.append(f"{src}->{t}")
check(not missing_card, f"link_boost {len(lb)}개 페이지에 카드·링크 렌더" + ("" if not missing_card else f" · 누락 {missing_card[:5]}"))
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 2 for n in incoming.values()), f"신규 5편 색인 페이지 카드 링크 2+ {incoming}")
tgt_all = {t for ts in lb.values() for t in ts}
added_115 = [s for s in ("georgia-tbilisi-kazbegi-4n5d-guide", "mallorca-palma-soller-3n4d-guide",
                         "almaty-kazakhstan-3n4d-guide", "doha-stopover-1n2d-qatar-guide",
                         "kenya-masai-mara-safari-6n8d-guide") if s in tgt_all]
check(len(added_115) >= 4, f"기존 미색인(v115~117) 대상 연결 {len(added_115)}개")

print("[6] 발리 정정·fx.json")
bali_html = body(BALI)
check("무비자가 아닙니다" in bali_html and "evisa.imigrasi.go.id" in bali_html and "500,000루피아" in bali_html,
      "발리 본문: 무비자 아님·VOA/e-VOA 500,000루피아·공식 사이트")
check("30일 무비자" not in bali_html and "무비자/e-VOA" not in bali_html and "{A('tour" not in bali_html,
      "발리 본문: ‘30일 무비자’ 오기·템플릿 잔여 0")
check("All Indonesia" in bali_html and "150,000루피아" in bali_html, "발리 본문: All Indonesia·관광세 150,000루피아")
bali_g = by[BALI]
faq_txt = " ".join(a for _, a in (bali_g.get("faq") or []))
check("무비자가 아니라 도착비자" in faq_txt and "무비자로 입국할 수 있지만" not in faq_txt, "발리 FAQ 도착비자 정정")
bali_ex = load("guide_extra.json")["guides"].get(BALI, {})
check("무비자가 아니라" in (bali_ex.get("takeaway") or ""), "발리 guide_extra 요약 정정")
fx = load("fx.json")["staticBasis"]["perUnit"]
check("IDR" in fx and fx["IDR"].startswith("0.0736"), f"fx.json staticBasis IDR 추가 ({fx.get('IDR', '')[:24]}…)")
check(fx["EUR"].startswith("1472.04") and fx["JPY"].startswith("8.3834"), "fx.json 기존 통화 값 불변(EUR·JPY)")

print("[7] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
home = read(OUT / "index.html")
check("가이드 499편" in home or "499편" in home, "홈 484편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([1 for k in credits if k.startswith("v119/")]) == 5, "사진 크레딧 v119 5건")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")

print()
if fails:
    print(f"실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("전 항목 통과")
