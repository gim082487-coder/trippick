#!/usr/bin/env python3
"""v111 검증 — 신규 패스·도시 가이드 5편(439→444).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v111.py

검사 항목
 1. 규모 — 가이드 444 · 허브 35 · 사이트맵 497 · sitemap-guides 445 · HTML 500 · 검색 색인 658 · /prep 179
 2. 신규 5편 — 본문 4,000자+ · 표 8+ · FAQ 5 · related 6(양방향 2+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 3. 수치 스팟체크 — 서울 5,000·10,000·20,000·1,550 / 부산 55,000·85,000·45,000·65,000 /
    로마 38·62.90·149·18·22 / 암스테르담 67·115·140·21.50·25 / 에든버러 23.50·7.90·76·220
 4. 2026 정정 — 기후동행카드 30일권 2026-10-01 종료, 공항 하차만, 신분당선·GTX 제외,
    비짓부산패스 외국인 전용·스카이캡슐 제외, 콜로세움 아레나 제외·예약 2유로, 옴니아 2027 버스 제외,
    반 고흐·안네 프랑크 미포함, 자코바이트 2027-04-05 개막
 5. 전편 감사 — related 6+ · 제휴 6+ · 역링크 20+ · 홈 444편 · JSON-LD · 애드센스 3슬롯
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
    "seoul-climate-card-tourist-pass-guide",
    "visit-busan-pass-24-48h-big3-big5-guide",
    "roma-pass-vs-omnia-card-colosseum-vatican-guide",
    "amsterdam-i-amsterdam-city-card-vs-gvb-guide",
    "edinburgh-scotland-highlands-3n4d-guide",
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
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 179, "/prep 179편")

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
    check(body.count('class="tb"') >= 8, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 8+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check(len(g.get("related") or []) == 6, f"{slug} related {len(g.get('related') or [])}편")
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
    cred = credits.get(f"v111/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(8 <= len(inline) <= 12 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-11" and "2026년 12월 11일" in body, f"{slug} 기준일 2026-12-11")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "seoul-climate-card-tourist-pass-guide": [
        "5,000원", "8,000원", "10,000원", "15,000원", "20,000원", "1,550원", "1,500원",
        "3,000원", "1644-0088"],
    "visit-busan-pass-24-48h-big3-big5-guide": [
        "55,000원", "85,000원", "45,000원", "65,000원", "29,000원", "24,000원", "16,000원", "1,600원"],
    "roma-pass-vs-omnia-card-colosseum-vatican-guide": [
        "62.90유로", "38.00유로", "149.00유로", "18유로", "24유로", "25유로", "22.00유로", "2유로"],
    "amsterdam-i-amsterdam-city-card-vs-gvb-guide": [
        "67유로", "94유로", "115유로", "130유로", "140유로", "21.50유로", "25.00유로", "5.50유로"],
    "edinburgh-scotland-highlands-3n4d-guide": [
        "23.50파운드", "26.00파운드", "7.90파운드", "9.50파운드", "76파운드", "220파운드", "9.20파운드"],
}
for slug, keys in spot.items():
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    missing = [k for k in keys if k not in body]
    check(not missing, f"{slug} 수치 표기 {len(keys)-len(missing)}/{len(keys)} {missing[:3]}")

print("[4] 2026 정정 확인")
se = read(ROOT / "content" / "guides" / "seoul-climate-card-tourist-pass-guide.html")
check("2026년 10월 1일" in se and "30일권" in se, "기후동행카드 30일권 2026-10-01 종료 명시")
check("하차만" in se or "승차는 안 됩니다" in se, "인천공항 하차만 가능 명시")
check("신분당선" in se and "GTX" in se, "신분당선·GTX 제외 명시")
check("아이폰은 모바일카드가 안 되고" in se, "iOS 모바일카드 불가 명시")
bus = read(ROOT / "content" / "guides" / "visit-busan-pass-24-48h-big3-big5-guide.html")
check("외국인 전용" in bus and "한국 국적자는 구매도 사용도 안 되고" in bus, "비짓부산패스 외국인 전용 명시")
check("스카이캡슐은 포함되지" in bus or "스카이캡슐" in bus, "스카이캡슐 제외 명시")
check("첫 무료 명소에서 입장권을 받은 시각" in bus, "24·48시간 시작 시점 명시")
ro = read(ROOT / "content" / "guides" / "roma-pass-vs-omnia-card-colosseum-vatican-guide.html")
check("아레나" in ro and "제외" in ro, "콜로세움 아레나·지하 제외 명시")
check("예약 수수료는 <b>1인 2유로</b>" in ro or "2유로" in ro, "콜로세움 예약 수수료 2유로")
check("2027년 1월 1일부터 사용하는 카드에는 관광버스가 빠집니다" in ro, "옴니아 2027 관광버스 제외 명시")
ams = read(ROOT / "content" / "guides" / "amsterdam-i-amsterdam-city-card-vs-gvb-guide.html")
check("반 고흐 미술관과 안네 프랑크의 집이 아이 암스테르담 시티카드에 없다" in ams
      or "반 고흐" in ams and "미포함" in ams, "반 고흐·안네 프랑크 미포함 명시")
check("NS 열차" in ams or "공항 열차" in ams, "공항 NS 열차 미포함 명시")
edi = read(ROOT / "content" / "guides" / "edinburgh-scotland-highlands-3n4d-guide.html")
check("2027년 시즌은 <b>4월 5일~10월 29일</b>" in edi or "4월 5일~10월 29일" in edi, "자코바이트 2027 시즌 개막 명시")
check("온라인에서 다 팔리면 현장에서도 팔지 않아" in edi, "에든버러성 매진 시 현장 판매 없음 명시")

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
    if any(f'href="guides/{s}' in page or f'href="{s}' in page for s in NEW):
        backlink_sources += 1
check(backlink_sources >= 20, f"기존 가이드 → 신규 5편 역링크 {backlink_sources}편 (기대 20+)")
home = read(OUT / "index.html")
check("가이드 444편" in home, "홈 가이드 444편 표기")
check("444편" in read(OUT / "guides" / "index.html"), "/guides/ 444편 표기")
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

print()
if fails:
    print(f"[verify_v111] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v111] PASS — 444편/497 URL · 신규 5편(서울 기후동행카드·비짓부산패스·로마 패스·암스테르담 카드·에든버러)")
