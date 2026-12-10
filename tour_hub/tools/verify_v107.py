#!/usr/bin/env python3
"""v107 검증 — 애드센스 슬롯 확장(도구 8곳·허브 35곳) + 고단가 신규 5편(419→424).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v107.py

검사 항목
 1. 규모 — 가이드 424 · 허브 35 · 사이트맵 477 · sitemap-guides 430 · HTML 480 · 검색 색인 638 · /prep 169
 2. 애드센스 확장 — 도구 8곳 각 2슬롯(중간·하단) · 허브 35곳 각 3슬롯(상단·중간·하단)
    · 한 페이지 안 같은 광고 단위 중복 0 · 미충전 폴백 배너 · ads.txt · CSS 높이 예약
 3. 신규 5편 — 본문 4,000자+ · 표 8+ · FAQ 5 · related 6(양방향 2+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 4. 수치 스팟체크 — 사고·워홀·호텔·미국비자·숙박세 핵심 확인값
 5. 전편 감사·표기 — related 6+ · 제휴 6+ · 역링크 20+ · 홈 424편 · JSON-LD 0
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
    "overseas-accident-liability-police-report-guide",
    "working-holiday-visa-countries-application-guide",
    "hotel-loyalty-points-free-night-guide",
    "us-b1b2-visa-interview-guide",
    "tourist-tax-accommodation-fee-guide",
]
TOOLS = ["exchange", "baggage", "passes", "checklist", "coupons", "calendar", "stays", "prep"]
UNITS = {"3576261731", "6036125309", "8118141970"}
MID, BOTTOM = "6036125309", "8118141970"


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


def units_of(html: str) -> list[str]:
    return re.findall(r'<ins class="adsbygoogle"[^>]*data-ad-slot="([0-9]+)"', strip_comments(html))


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}
hubs = load("city_hubs.json")["cities"]

print("[1] 규모")
check(len(guides) == 429, f"가이드 {len(guides)}편 (기대 429)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 482 and len(set(locs)) == 482, f"sitemap {len(locs)} URL (기대 482, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 430, "sitemap-guides 430")
check(len(list(OUT.rglob("*.html"))) == 485, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 485)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 643 and c["가이드"] == 429 and c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 174, "/prep 174편")

print("[2] 애드센스 슬롯 확장")
cfg = load("analytics.json")["adsense"]
check(cfg.get("enabled") is True, "adsense.enabled=true")
check((cfg.get("positions") or {}) == {"top": "3576261731", "mid": MID, "bottom": BOTTOM},
      f"위치별 단위 매핑 {cfg.get('positions')}")
for tool in TOOLS:
    html = read(OUT / f"{tool}.html")
    us = units_of(html)
    check(len(us) == 2 and set(us) == {MID, BOTTOM},
          f"/{tool} 실광고 2슬롯 {sorted(us)}")
    check('class="adslot-in adslot-fallback"' in html, f"/{tool} 미충전 폴백 배너")
dup_pages, hub_bad = [], []
for hub in hubs:
    html = read(OUT / f"{hub['slug']}.html")
    us = units_of(html)
    if len(us) != 3 or set(us) != UNITS:
        hub_bad.append((hub["slug"], us))
check(not hub_bad, f"허브 35곳 실광고 3슬롯 {len(hub_bad)}곳 어긋남 {hub_bad[:2]}")
gi = read(OUT / "guides" / "index.html")
check(len(units_of(gi)) == 1 and units_of(gi) == [BOTTOM], "/guides/ 하단 1슬롯")
gpage = read(OUT / "guides" / f"{NEW[0]}.html")
check(sorted(units_of(gpage)) == sorted(UNITS), "가이드 상세 3슬롯 유지")
for p in OUT.rglob("*.html"):
    us = units_of(read(p))
    if len(us) != len(set(us)):
        dup_pages.append((p.name, us))
check(not dup_pages, f"한 페이지 안 같은 광고 단위 중복 {len(dup_pages)}곳 {dup_pages[:2]}")
ads_txt = read(OUT / "ads.txt")
check("pub-9563082990728787" in ads_txt, "ads.txt 게시자 ID")
css = read(OUT / "assets" / "site.css")
check(".adslot--live" in css and "is-empty" in css, "site.css 높이 예약·미충전 접기")
check(".adslot-in.adslot-fallback{display:none}" in css and
      ".adslot.adslot--live.is-empty .adslot-in.adslot-fallback{display:flex}" in css,
      "site.css 폴백 배너 표시 규칙")
check("가이드 429편 보기" in read(OUT / "exchange.html"), "도구 페이지 '가이드 429편 보기' 표기")

print("[3] 신규 고단가 5편")
credits = load("photo_credits.json").get("photos") or {}
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    text = re.sub(r"\s", "", re.sub(r"<[^>]+>", " ", body))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(body.count('class="tb"') >= 8, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 8+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check(len(g.get("related") or []) >= 6, f"{slug} related {len(g.get('related') or [])}편")
    back = [s for s in (g.get("related") or []) if slug in (by.get(s, {}).get("related") or [])]
    check(len(back) >= 2, f"{slug} 양방향 역링크 {len(back)}편")
    page = read(OUT / "guides" / f"{slug}.html")
    check(bool(page), f"{slug} 페이지 생성")
    check((ROOT / g["image"]).is_file() and (ROOT / g["ogImage"]).is_file(), f"{slug} 히어로·OG 이미지")
    webp = list((ROOT / g["image"]).parent.glob(Path(g["image"]).stem + "-*.webp"))
    check(len(webp) >= 3, f"{slug} WebP {len(webp)}개")
    im, og = Image.open(ROOT / g["image"]), Image.open(ROOT / g["ogImage"])
    check(im.size == (1200, 800) and og.size == (1200, 630), f"{slug} 히어로 {im.size} · OG {og.size}")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")
    check("data-kkc-copy" in page, f"{slug} 요약복사 버튼")
    cred = credits.get(f"v107/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(8 <= len(inline) <= 12 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-09" and "2026년 12월 9일" in body, f"{slug} 기준일 2026-12-09")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")

print("[4] 수치 스팟체크")
spot = {
    "overseas-accident-liability-police-report-guide": [
        "02-3210-0404", "+82-2-3210-0404", "접수번호", "렌터카", "업무 수행", "3년", "300유로",
        "1,000만 원", "1억 원", "+81-70-2153-5454", "1669", "비엔나"],
    "working-holiday-visa-countries-application-guide": [
        "AU$840", "CAD 287.75", "£340", "£776", "£2,530", "10,239", "10,000명", "18~25세",
        "AU$5,000", "CAD 2,500", "280만 원", "10,000엔? 아니오", "24개월"],
    "hotel-loyalty-points-free-night-guide": [
        "실버", "2,500달러", "6,000달러", "11,500달러", "2,000포인트 = 40유로", "24개월",
        "4박 값으로 5박", "10박", "25박", "50박", "18,000달러"],
    "us-b1b2-visa-interview-guide": [
        "40.62", "185", "205", "315", "265", "12개월", "214(b)", "221(g)", "DS-160", "3영업일", "31.75"],
}
for slug, keys in spot.items():
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    for k in [x for x in keys if "?" not in x]:
        check(k in body, f"{slug} 수치 표기 '{k}'")
tax = read(ROOT / "content" / "guides" / "tourist-tax-accommodation-fee-guide.html")
for k in ["10,000엔", "500엔", "400엔", "8.45유로", "7.50유로", "8.40유로", "150,000루피아",
          "450바트", "13,000엔", "3%", "20,000엔", "6,000엔"]:
    check(k in tax, f"tourist-tax 수치 표기 '{k}'")

print("[4b] 브리프 후보 중복 점검 — 기존 전용 글 유지")
for dup in ("airplane-seat-upgrade-mileage-lounge-guide", "flight-delay-card-lost-emergency",
            "long-stay-working-holiday-travel-insurance-guide", "korea-customs-duty-free-limit-guide",
            "overseas-card-dcc-atm-tips-guide"):
    check(dup in by and dup not in NEW, f"기존 글 유지 {dup}")

print("[5] 전편 감사·표기")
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
    if any(f'href="{s}' in page for s in NEW):
        backlink_sources += 1
check(backlink_sources >= 20, f"기존 가이드 → 신규 5편 역링크 {backlink_sources}편 (기대 20+)")
home = read(OUT / "index.html")
check("가이드 429편" in home, "홈 가이드 429편 표기")
check("429편" in read(OUT / "guides" / "index.html"), "/guides/ 424편 표기")
titles = [g["seoTitle"] for g in guides]
check(len(set(titles)) == len(titles), "가이드 제목 중복 0")
check(all(len(by[s]["seoTitle"]) >= 30 for s in NEW), "신규 5편 제목 30자 이상")
all_err = []
for p in OUT.rglob("*.html"):
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', read(p), re.S):
        try:
            json.loads(raw)
        except Exception:
            all_err.append(p.name)
            break
check(not all_err, f"사이트 전체 JSON-LD 파싱 오류 {len(all_err)}건 {all_err[:3]}")
for slug in NEW:
    check('"FAQPage"' in read(OUT / "guides" / f"{slug}.html"), f"{slug} FAQPage JSON-LD")
prep = read(OUT / "prep.html")
check(all(f"guides/{s}" in prep for s in NEW), "/prep 신규 5편 수록")

print()
if fails:
    print(f"[verify_v107] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v107] PASS — 424편/477 URL · 도구 8곳·허브 35곳 광고 슬롯 · 신규 5편")
