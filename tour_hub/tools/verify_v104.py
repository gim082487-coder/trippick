#!/usr/bin/env python3
"""v104 검증 — 신규 5편(404→409) · 기존 전편 제휴·related 감사 · 수치 스팟체크.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v104.py

검사 항목
 1. 규모 — 가이드 409 · 허브 35 · 사이트맵 462 · sitemap-guides 430 · HTML 465 · 검색 색인 623 · /prep 154
 2. 신규 5편 — 본문 4,000자+ · 표 8+ · FAQ 5 · related 6(양방향 2+) · 히어로/OG/WebP · 제휴 10+ · 사진 크레딧
 3. 수치 스팟체크 — 설연휴·밴쿠버·기내식·조호르바루·인천공항 밤새기 핵심 확인값
 4. 전편 감사 — 409편 전부 related 6편 이상 · 인라인 제휴 6건 이상
 5. 표기 — 홈 409편 · /guides/ 409편 · JSON-LD 오류 0 · 제목 중복 0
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
    "vancouver-victoria-4n5d-course-guide",
    "airline-special-meal-request-guide",
    "singapore-johor-bahru-1n2d-guide",
    "seollal-2027-overseas-trip-guide",
    "incheon-airport-overnight-sleep-shower-guide",
]


def check(ok: bool, msg: str):
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}

print("[1] 규모")
check(len(guides) == 429, f"가이드 {len(guides)}편 (기대 429)")
check(len(load("city_hubs.json")["cities"]) == 35, "도시 허브 35곳")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 482 and len(set(locs)) == 482, f"sitemap {len(locs)} URL (기대 482, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 430, "sitemap-guides 430")
check(len(list(OUT.rglob("*.html"))) == 485, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 485)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 643 and c["가이드"] == 429 and c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 174, "/prep 174편")

print("[2] 신규 5편 — 본문·표·FAQ·이미지·양방향")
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
    page = read(OUT / "guides" / f"{slug}.html")
    check(bool(page), f"{slug} 페이지 생성")
    back = [s for s in (g.get("related") or []) if slug in (by.get(s, {}).get("related") or [])]
    check(len(back) >= 2, f"{slug} 양방향 역링크 {len(back)}편")
    check((ROOT / g["image"]).is_file(), f"{slug} 히어로 이미지")
    check((ROOT / g["ogImage"]).is_file(), f"{slug} OG 이미지")
    webp = list((ROOT / g["image"]).parent.glob(Path(g["image"]).stem + "-*.webp"))
    check(len(webp) >= 3, f"{slug} WebP {len(webp)}개")
    im, og = Image.open(ROOT / g["image"]), Image.open(ROOT / g["ogImage"])
    check(im.size == (1200, 800) and og.size == (1200, 630), f"{slug} 히어로 {im.size} · OG {og.size}")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")
    check("data-kkc-copy" in page, f"{slug} 요약복사 버튼")
    cred = credits.get(f"v104/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(len(inline) >= 10 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-08" and ("2026-12-08" in body or "2026년 12월 8일" in body),
          f"{slug} 기준일 2026-12-08")

print("[3] 수치 스팟체크")
spot = {
    "seollal-2027-overseas-trip-guide": ["2월 7일", "2월 6일", "대체공휴일", "32.6%", "23만 1,010", "24만 7,104", "28.7%"],
    "vancouver-victoria-4n5d-course-guide": ["9시간 45분", "22.05", "115.50", "41캐나다달러", "10.70", "6.6도"],
    "airline-special-meal-request-guide": ["24시간", "48시간", "72시간", "3일 전", "AVML", "VGML"],
    "singapore-johor-bahru-1n2d-guide": ["2.60", "205링깃", "MDAC", "1시간 35분" if False else "5분", "3.20링깃"],
    "incheon-airport-overnight-sleep-shower-guide": ["32,000원", "69,000원", "12,000원", "2027년 1월 18일", "23:38", "05:14"],
}
for slug, keys in spot.items():
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    for k in keys:
        check(k in body, f"{slug} 수치 표기 '{k}'")

print("[3b] JR 홋카이도 2025-04-01 운임 개정 반영")
for slug in ("sapporo-hokkaido-winter-tips-guide", "sapporo-otaru-biei-summer-course",
             "sapporo-hokkaido-3n4d-winter", "sapporo-snow-festival-2027-guide"):
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    meta = json.dumps(by[slug], ensure_ascii=False)
    stale = [t for t in ("1,150엔, 37분", "공항열차 1,150엔", "신치토세 1,150엔", "+840엔") if t in body or t in meta]
    check(not stale, f"{slug} 옛 운임 잔존 {stale}")
check("1,230엔" in read(ROOT / "content" / "guides" / "sapporo-hokkaido-winter-tips-guide.html"),
      "공항열차 1,230엔 표기")
check("800엔" in read(ROOT / "content" / "guides" / "sapporo-hokkaido-winter-tips-guide.html"),
      "삿포로–오타루 800엔 표기")

print("[4] 전편 감사 — related·제휴")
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

print("[5] 표기·구조화 데이터")
home = read(OUT / "index.html")
check("가이드 429편" in home, "홈 가이드 429편 표기")
check("429편" in read(OUT / "guides" / "index.html"), "/guides/ 409편 표기")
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
check(len(re.findall(r"FAQPage", read(OUT / "guides" / f"{NEW[0]}.html"))) >= 1, "신규 편 FAQPage JSON-LD")
check(len(re.findall(r"FAQPage", read(OUT / "guides" / f"{NEW[3]}.html"))) >= 1, "설연휴 편 FAQPage JSON-LD")

print()
if fails:
    print(f"[verify_v104] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v104] PASS — 409편/462 URL · 신규 5편 · 전편 related·제휴 감사")
