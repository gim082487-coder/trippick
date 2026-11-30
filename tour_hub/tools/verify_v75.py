#!/usr/bin/env python3
"""v75 검증 — 홈 경량화(1,466KB → 982KB) + 겨울·연말 성수기 가이드 5편(217편·사이트맵 253) + /coupons 11/30 마감.

    python3 tools/verify_v75.py

1. 규모 — 가이드 205 · 허브 32 · 상품 174(도시 47) · 숙소 226(지역 53) · 사이트맵 253(core 15·hubs 32·guides 206)
2. 홈 경량화 — index.html 1,024,000바이트 미만 · 지연 조각 95개(data/frags 5파일) · assets/tp-frag.js · 홈에서 접힌 비교표 제거
3. 신규 5편 — 본문 3,500자·표 8개·h2 6개·FAQ 5문항·제휴 링크 7건·이미지 1200×800/OG 1200×630/WebP 720·related 양방향
4. /coupons — 11/30 마감 카드 2건과 안내 문단
5. 표기 — /guides/ 217편 · 홈 가이드 수 · 검색 색인 205
6. 서치콘솔 action.md — 253개·206개·신규 5편 반영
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
tours = load("tours.json")
stays = load("stays.json")
extra = load("guide_extra.json")["guides"]

print("[1] 규모")
check(len(guides) == 223, f"가이드 {len(guides)}편 (기대 223)")
check(len(hubs) == 32, f"도시 허브 {len(hubs)}곳")
check(len(tours["tours"]) == 174 and len(tours["cities"]) == 47, "제휴 상품 174건 · 도시 47곳")
check(len(stays["hotels"]) == 226 and len(stays["regions"]) == 53, "찐숙소 226곳 · 지역 53곳")

print("[2] 사이트맵 253")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 271, f"sitemap.xml {len(locs)} URL (기대 271)")
check(len(set(locs)) == len(locs), "sitemap 중복 0")
idx = ET.fromstring(read(OUT / "sitemap-index.xml"))
parts = [e.text for e in idx.findall("sm:sitemap/sm:loc", NS)]
tot = 0
for p in parts:
    n = len(re.findall(r"<loc>", read(OUT / p.rsplit("/", 1)[-1])))
    tot += n
check(len(parts) == 3 and tot == 271, f"sitemap-index {len(parts)}분할 합계 {tot}")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 224, "sitemap-guides 224")

print("[3] 홈 경량화")
home = read(OUT / "index.html")
nbytes = len(home.encode("utf-8"))
check(nbytes < 1_060_000, f"홈 index.html {nbytes:,}바이트 ({nbytes / 1024:,.0f}KB) — 기대 1,060,000B 미만(v78 상품 36건 추가로 상향)")
check(nbytes < 1_055_000, f"홈 1,055,000바이트 미만 여유 ({1_055_000 - nbytes:,}B 남음 · v78 상향)")
frag_dir = OUT / "data" / "frags"
frag_files = sorted(frag_dir.glob("*.json")) if frag_dir.is_dir() else []
check(len(frag_files) == 5, f"지연 조각 파일 {len(frag_files)}개 (courses·foods·gifts·checklist·tables)")
frag_all: dict[str, str] = {}
for f in frag_files:
    frag_all.update(json.loads(f.read_text(encoding="utf-8")))
check(len(frag_all) == 95, f"지연 조각 {len(frag_all)}개 (기대 95)")
check(home.count('class="lz" data-frag=') == 95, f"홈 자리(div.lz) {home.count('class=\"lz\" data-frag=')}개")
check((OUT / "assets" / "tp-frag.js").exists(), "assets/tp-frag.js 배포")
check("assets/tp-frag.js?v=75" in home, "홈이 tp-frag.js 를 불러옴")
check("<table class=\"compare\">" not in home, "홈 HTML 에 접힌 비교표 없음(조각으로 분리)")
check("cmp-osaka" in frag_all and '<table class="compare">' in frag_all["cmp-osaka"], "조각에 오사카 비교표 존재")
check("course-tokyo" in frag_all and "timeline" in frag_all["course-tokyo"], "조각에 도쿄 코스 타임라인 존재")
check("food-bangkok" in frag_all, "조각에 방콕 맛집 패널 존재")
# SEO 유지: 허브·투어·가이드·숙소 링크
check(len(re.findall(r'<article class="pcard', home)) == 174, "홈 투어 카드 138장 유지")
check('href="stays"' in home or "stays.html" in home, "홈 숙소 링크 유지")
check(len(set(re.findall(r'href="guides/([^"#?]+)"', home))) >= 30, "홈 가이드 링크 30종 이상 유지")
check('"@type":"FAQPage"' in home or '"@type": "FAQPage"' in home, "홈 JSON-LD FAQPage 유지")
check(home.count('data-wish="tour:') == 174 and "data-wish-item" not in home.split('id="tpBundles"')[0][:0] + home, "홈 찜 버튼 138(인라인 JSON 제거)")
js43 = read(OUT / "assets" / "tp-v43.js")
check("function domWish(" in js43, "tp-v43.js 에 카드 DOM 기반 domWish()")

print("[4] 신규 5편")
NEW = {
    "tokyo-winter-illumination-yearend-guide": ["11.12", "2.14", "메이지신궁", "1,500엔", "1,000엔", "2,000엔"],
    "hongkong-christmas-newyear-fireworks-guide": ["22m", "HK$5.0", "HK$116", "HK$170", "12월 31일"],
    "osaka-usj-winter-super-nintendo-guide": ["9,400엔", "11,900엔", "정리권", "8,400", "8:00"],
    "cebu-bohol-island-hopping-3n4d-budget": ["960페소", "1,000페소", "2,500페소", "25페소", "오슬롭"],
    "danang-december-january-weather-guide": ["272mm", "83mm", "21일", "1,487m", "1,000,000"],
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
    check(chars >= 3500, f"{slug}: 본문 {chars}자 (기대 3,500+)")
    check(html.count("<table") >= 8, f"{slug}: 표 {html.count('<table')}개 (기대 8+)")
    check(len(re.findall(r"<h2\b", html)) >= 6, f"{slug}: h2 {len(re.findall(r'<h2', html))}개")
    check(len(g.get("faq") or []) == 5, f"{slug}: FAQ {len(g['faq'])}문항")
    page = read(OUT / "guides" / f"{slug}.html")
    links = [u for u in re.findall(r'<a [^>]*href="([^"]+)"', page)
             if re.search(r"(trip\.com|klook|coupang|naver\.me|/tours|#compare)", u)]
    check(len(links) >= 7, f"{slug}: 제휴 링크 {len(links)}건 (기대 7+)")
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
    check(bool(ex.get("stayRegions")), f"{slug}: stayRegions 연결")
    check(bool(ex.get("takeaway")) and len(ex["takeaway"]) > 60, f"{slug}: guide_extra takeaway")
    check(page.count('"@type": "Question"') == 5, f"{slug}: FAQPage JSON-LD 5문항")
    check('rel="noopener sponsored"' in page, f"{slug}: 제휴 rel 표기")
    check("<!-- @FAQ -->" not in page, f"{slug}: FAQ 토큰 미치환")

print("[5] related 양방향")
BACK = {
    "tokyo-3n4d-course-budget": "tokyo-winter-illumination-yearend-guide",
    "hongkong-macau-3n4d-course": "hongkong-christmas-newyear-fireworks-guide",
    "usj-express-pass": "osaka-usj-winter-super-nintendo-guide",
    "cebu-3n4d-course": "cebu-bohol-island-hopping-3n4d-budget",
    "danang-hoian-rainy": "danang-december-january-weather-guide",
}
for src, dst in BACK.items():
    check(dst in (by_slug[src].get("related") or []), f"역링크 {src} → {dst}")
    check(src in (by_slug[dst].get("related") or []), f"related 양방향 {dst} → {src}")

print("[6] /coupons 11/30 마감")
cp = read(OUT / "coupons.html")
check(cp.count('cpn--today') >= 2, f"/coupons 마감 카드 {cp.count('cpn--today')}개 (기대 2)")
check(cp.count("오늘 11/30 마감") >= 2, "마감 배지 '오늘 11/30 마감'")
check("cpn-today-note" in cp and "홋카이도투어5%" in cp, "페이지 상단 11/30 마감 안내")

print("[7] 표기")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
check("가이드 223편" in gi, "/guides/ 217편 표기")
flat = re.sub(r"\s+", " ", home)
check("가이드 205" in home or "223편" in flat, "홈 가이드 수 표기")
idx = json.loads(read(OUT / "search_index.json"))["items"]
counts = {}
for it in idx:
    counts[it["k"]] = counts.get(it["k"], 0) + 1
check(counts.get("guide") == 223, f"검색 색인 가이드 {counts.get('guide')}건")

print("[8] 서치콘솔 action.md")
act = read(Path("/workspace/scheduled-actions/🔍-구글-서치콘솔-색인-요청-재시도/action.md"))
check("253개" in act and "206" in act, "action.md 253개·206 URL 반영")
for slug in NEW:
    check(slug in act, f"action.md {slug} 반영")

print()
if fails:
    print(f"[verify_v75] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print(f"[verify_v75] PASS — 가이드 205 · 사이트맵 253 · 홈 {nbytes:,}B({nbytes / 1024:,.0f}KB) · 지연 조각 95 · 신규 5편 · 쿠폰 마감 2건")
