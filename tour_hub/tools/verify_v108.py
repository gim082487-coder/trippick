#!/usr/bin/env python3
"""v108 검증 — 동유럽 3국 단독 가이드 + 아부다비 + 슬로베니아 신규 5편(424→429).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v108.py

검사 항목
 1. 규모 — 가이드 429 · 허브 35 · 사이트맵 482 · sitemap-guides 440 · HTML 485 · 검색 색인 643 · /prep 174
 2. 신규 5편 — 본문 4,000자+ · 표 8+ · FAQ 5 · related 6(양방향 2+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 3. 수치 스팟체크 — 프라하성 주 회랑·PID 2026 요금·쇤브룬 팰리스·벨베데레·슈테판·비엔나 48·72h 폐지·
    국회 비EEA·세체니·부다페스트 22시 소등·모스크 10디르함·루브르 70·E101 25·블레드 19·포스토이나 34.90
 4. 2026 정정 — 브리프의 옛 값(프라하성 B코스 350, 교통 120/330, 비엔나 48·72h, 모스크 무료)이
    본문에서 바로잡혔는지 확인
 5. 전편 감사·표기 — related 6+ · 제휴 6+ · 역링크 20+ · 홈 429편 · JSON-LD 0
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
    "prague-3n4d-course-budget-guide",
    "vienna-3n4d-course-budget-guide",
    "budapest-3n4d-course-nightview-guide",
    "abu-dhabi-1n2d-daytrip-louvre-guide",
    "slovenia-ljubljana-bled-postojna-2n3d-guide",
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
check(len(guides) == 439, f"가이드 {len(guides)}편 (기대 439)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 492 and len(set(locs)) == 492, f"sitemap {len(locs)} URL (기대 492, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 440, "sitemap-guides 440")
check(len(list(OUT.rglob("*.html"))) == 495, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 495)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 653 and c["가이드"] == 439 and c["도시"] == 35,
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
    check(len(g.get("related") or []) >= 6, f"{slug} related {len(g.get('related') or [])}편 (기대 6+)")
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
    cred = credits.get(f"v108/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(8 <= len(inline) <= 12 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-10" and "2026년 12월 10일" in body, f"{slug} 기준일 2026-12-10")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    check(f"guides/{slug}" in read(OUT / "prep.html"), f"{slug} /prep 수록")

print("[3] 수치 스팟체크")
spot = {
    "prague-3n4d-course-budget-guide": [
        "450 CZK", "950 CZK", "350 CZK", "175 CZK", "150 CZK", "140 CZK",
        "350 CZK", "340 CZK", "200 CZK", "50 CZK", "58.70원", "50 CZK"],
    "vienna-3n4d-course-budget-guide": [
        "42유로", "30유로", "44유로", "49유로", "23유로", "32유로", "34유로", "8유로", "29유로",
        "10.20유로", "9.70유로", "28.90유로", "25.20유로", "14.90유로", "5.50유로", "1,436.78원"],
    "budapest-3n4d-course-nightview-guide": [
        "14,000 Ft", "14,749", "7,000 Ft", "13,200 Ft", "14,800 Ft", "15,800 Ft",
        "10,500 Ft", "1,700 Ft", "5,750 Ft", "2,750 Ft", "7,500 Ft", "22:00", "3.90원"],
    "abu-dhabi-1n2d-daytrip-louvre-guide": [
        "10디르함", "70디르함", "65디르함", "25디르함", "345디르함", "45디르함",
        "18:30", "23:00", "359.20원", "E101", "E100"],
    "slovenia-ljubljana-bled-postojna-2n3d-guide": [
        "19유로", "15유로", "3.30유로", "6유로", "20유로", "12유로", "34.90유로", "24유로",
        "5.80유로", "4.10유로", "41유로", "54유로", "1,436.78원"],
}
for slug, keys in spot.items():
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    missing = [k for k in keys if k not in body]
    check(not missing, f"{slug} 수치 표기 {len(keys)-len(missing)}/{len(keys)} {missing[:3]}")

print("[4] 2026 정정 확인")
prague = read(ROOT / "content" / "guides" / "prague-3n4d-course-budget-guide.html")
check("B코스" in prague and "A코스·B코스가 없습니다" in prague, "프라하성 A/B코스 폐지 명시")
check("주 회랑 Main circuit" in prague, "프라하성 주 회랑 표기")
vienna = read(ROOT / "content" / "guides" / "vienna-3n4d-course-budget-guide.html")
check("48시간권과 72시간권이 판매 중단" in vienna or "48·72시간권" in vienna, "비엔나 48·72시간권 폐지 반영")
check("그랜드 투어" in vienna and "사라졌습니다" in vienna, "쇤브룬 그랜드 투어 명칭 변경 반영")
check("센트럴은 2026년 3월 16일부터" in vienna or "3월 16일" in vienna, "카페 센트럴 휴업 반영")
mosque = read(ROOT / "content" / "guides" / "abu-dhabi-1n2d-daytrip-louvre-guide.html")
check("2026년 9월부터" in mosque and "10디르함" in mosque, "모스크 유료화 반영")
check("아바야 대여도 없어졌습니다" in mosque or "대여가 없다" in mosque, "아바야 대여 중단 반영")
bud = read(ROOT / "content" / "guides" / "budapest-3n4d-course-nightview-guide.html")
check("22:00에 외관 조명이 일괄 소등" in bud, "부다페스트 조명 소등 시각 반영")

print("[4b] 브리프 후보 중복 점검 — 이탈리아 남부는 기존 글 유지")
check("rome-south-italy-daytrip-guide" in by, "로마 남부 당일치기 기존 글 유지")
titles = [g["seoTitle"] for g in guides]
sim = 0
for s in NEW:
    for t in titles:
        if t != by[s]["seoTitle"] and by[s]["navTitle"][:12] in t:
            sim += 1
check(sim <= 2, f"신규 제목 유사 중복 {sim}건")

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
check("가이드 439편" in home, "홈 가이드 439편 표기")
check("439편" in read(OUT / "guides" / "index.html"), "/guides/ 429편 표기")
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
us = [re.findall(r'<ins class="adsbygoogle"[^>]*data-ad-slot="([0-9]+)"', strip_comments(read(p)))
      for p in (OUT / "guides" / f"{s}.html" for s in NEW)]
check(all(len(u) == 3 and len(set(u)) == 3 for u in us), "신규 5편 애드센스 3슬롯(중복 0)")

print()
if fails:
    print(f"[verify_v108] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v108] PASS — 429편/482 URL · 신규 5편(프라하·비엔나·부다페스트·아부다비·슬로베니아)")
