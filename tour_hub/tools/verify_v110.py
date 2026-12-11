#!/usr/bin/env python3
"""v110 검증 — 신규 교통패스·카드 가이드 5편(434→439).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v110.py

검사 항목
 1. 규모 — 가이드 439 · 허브 35 · 사이트맵 492 · sitemap-guides 440 · HTML 495 · 검색 색인 653 · /prep 179
 2. 신규 5편 — 본문 4,000자+ · 표 8+ · FAQ 5 · related 6(양방향 2+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 3. 수치 스팟체크 — 이지카드 100·환불 20·공항 160 / BTS 17~47·래빗 120·블루 17~44 /
    교토 1,100·800·230·700 폐지 / 후쿠오카 640·260·12,570 / 오사카 820·620·190·3,500
 4. 2026 정정 — 타이베이 상시 할인 5·10·15%(20% 폐지)·공항 160(150→160), BTS 확장 65·MRT 블루 44,
    교토 버스 1일권 2023-09-30 종료, 유메시마 제외
 5. 전편 감사 — related 6+ · 제휴 6+ · 역링크 20+ · 홈 439편 · JSON-LD · 애드센스 3슬롯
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
    "taiwan-easycard-vs-ipass-comparison-guide",
    "bangkok-bts-mrt-rabbit-card-fare-touch-guide",
    "kyoto-subway-bus-1day-pass-fare-ic-guide",
    "fukuoka-subway-1day-pass-touch-fare-guide",
    "osaka-metro-enjoy-eco-card-1day-pass-guide",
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
    cred = credits.get(f"v110/{slug}") or {}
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
    "taiwan-easycard-vs-ipass-comparison-guide": [
        "NT$100", "NT$20", "NT$160", "NT$1,445", "NT$320", "NT$600",
        "5·10·15%", "NT$50,000", "40.4875원"],
    "bangkok-bts-mrt-rabbit-card-fare-touch-guide": [
        "17~47밧", "65밧", "120밧", "150밧", "17~44밧", "14~42밧",
        "15~45밧", "73밧", "300분", "2027년 1월 1일"],
    "kyoto-subway-bus-1day-pass-fare-ic-guide": [
        "1,100엔", "550엔", "800엔", "230엔", "220엔", "360엔", "700엔", "9,222원"],
    "fukuoka-subway-1day-pass-touch-fare-guide": [
        "640엔", "320엔", "210엔", "380엔", "260엔", "12,570엔", "36개 역", "5,365원"],
    "osaka-metro-enjoy-eco-card-1day-pass-guide": [
        "820엔", "620엔", "310엔", "190엔", "390엔", "3,500엔", "5,000엔", "유메시마", "6,874원"],
}
for slug, keys in spot.items():
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    missing = [k for k in keys if k not in body]
    check(not missing, f"{slug} 수치 표기 {len(keys)-len(missing)}/{len(keys)} {missing[:3]}")

print("[4] 2026 정정 확인")
tw = read(ROOT / "content" / "guides" / "taiwan-easycard-vs-ipass-comparison-guide.html")
check("2026년 1월 3일" in tw and "옛 20~30% 구간은 폐지" in tw, "타이베이 상시 할인 5·10·15% 개편 명시")
check("NT$150에서 NT$160" in tw and "2025년 1월 2일" in tw, "공항 MRT 150→160 인상 반영")
check("일반 이지카드·아이패스로 탑승할 수 없습니다" in tw, "THSR 자유석 일반 카드 불가 명시")
bk = read(ROOT / "content" / "guides" / "bangkok-bts-mrt-rabbit-card-fare-touch-guide.html")
check("2025년 11월 1일" in bk and "62밧은 이 조정 전" in bk, "BTS 확장 65밧·옛 62밧 정정")
check("17~44밧" in bk and "2026년 7월 3일" in bk, "MRT 블루 17~44밧 조정 반영")
check("환승 할인은 없습니다" in bk, "BTS↔MRT 환승 할인 없음 명시")
ky = read(ROOT / "content" / "guides" / "kyoto-subway-bus-1day-pass-fare-ic-guide.html")
check("2023년 9월 30일 판매를 끝냈고" in ky and "2024년 3월 31일까지" in ky, "교토 버스 1일권 폐지 연혁")
fk = read(ROOT / "content" / "guides" / "fukuoka-subway-1day-pass-touch-fare-guide.html")
check("하루 640엔 상한" in fk and "12,570엔" in fk, "후쿠오카 터치 1일·1개월 상한")
check("JR 지쿠히선" in fk, "JR 지쿠히선 예외 명시")
os_ = read(ROOT / "content" / "guides" / "osaka-metro-enjoy-eco-card-1day-pass-guide.html")
check("유메시마역(2025 엑스포 부지)은 제외" in os_, "엔조이 에코 유메시마 제외 명시")
check("달력 기준" in os_, "주말·공휴일 판정 달력 기준 명시")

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
check("439편" in read(OUT / "guides" / "index.html"), "/guides/ 439편 표기")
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
    print(f"[verify_v110] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v110] PASS — 439편/492 URL · 신규 5편(대만 카드·방콕 BTS/MRT·교토 1일권·후쿠오카 터치·오사카 엔조이)")
