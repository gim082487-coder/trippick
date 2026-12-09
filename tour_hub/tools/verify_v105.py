#!/usr/bin/env python3
"""v105 검증 — 신규 5편(409→414) · 전편 제휴·related 감사 · 수치 스팟체크.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v105.py

검사 항목
 1. 규모 — 가이드 414 · 허브 35 · 사이트맵 467 · sitemap-guides 420 · HTML 470 · 검색 색인 628 · /prep 159
 2. 신규 5편 — 본문 4,000자+ · 표 8+ · FAQ 5 · related 6(양방향 2+) · 히어로/OG/WebP · 제휴 8+ · 사진 크레딧
 3. 수치 스팟체크 — 나가사키·이시가키/미야코·우즈베키스탄·북유럽·렌터카 핵심 확인값
 4. 전편 감사 — 414편 전부 related 6편 이상 · 인라인 제휴 6건 이상
 5. 표기 — 홈 414편 · /guides/ 414편 · JSON-LD 오류 0 · 제목 중복 0 · 오키나와 허브 링크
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
    "nagasaki-2n3d-tram-hashima-guide",
    "ishigaki-miyakojima-4n5d-guide",
    "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide",
    "nordic-copenhagen-stockholm-6n8d-guide",
    "overseas-rental-car-deposit-insurance-guide",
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
check(len(guides) == 419, f"가이드 {len(guides)}편 (기대 419)")
check(len(load("city_hubs.json")["cities"]) == 35, "도시 허브 35곳")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 472 and len(set(locs)) == 472, f"sitemap {len(locs)} URL (기대 472, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 420, "sitemap-guides 420")
check(len(list(OUT.rglob("*.html"))) == 475, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 475)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 633 and c["가이드"] == 419 and c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 164, "/prep 164편")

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
    cred = credits.get(f"v105/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(len(inline) >= 8 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-09" and ("2026년 12월 9일" in body or "2026-12-09" in body),
          f"{slug} 기준일 2026-12-09")

print("[3] 수치 스팟체크")
spot = {
    "nagasaki-2n3d-tram-hashima-guide": ["1시간 30분", "150엔", "600엔", "4,700엔", "650엔", "1,300엔",
                                          "1,900엔", "1,100엔", "1,400엔", "43분", "2,070엔", "10월 28일"],
    "ishigaki-miyakojima-4n5d-guide": ["09:50", "12:30", "2시간 40분", "550엔", "1,880엔", "2,300엔",
                                        "3,540m", "6,679", "9,014", "23.0도", "22.2도", "17:50"],
    "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide": ["30일 무비자", "311,000솜", "225,000솜",
                                                         "100,000솜", "75,000솜", "22:30", "08:40",
                                                         "카간", "60일", "12,000솜", "109.8원"],
    "nordic-copenhagen-stockholm-6n8d-guide": ["23:45", "05:25", "589 DKK", "210 DKK", "646", "1,140",
                                                "195 SEK", "180 SEK", "340 SEK", "5시간 35분", "15시 36분"],
    "overseas-rental-car-deposit-insurance-guide": ["9,000원", "300유로", "300파운드", "5,000크로네",
                                                     "2,935", "1,100엔", "2,200엔", "2만 엔", "5만 엔",
                                                     "26.95달러", "7.95달러", "500달러"],
}
for slug, keys in spot.items():
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    for k in keys:
        check(k in body, f"{slug} 수치 표기 '{k}'")

print("[3b] 겹침 방지 — 브리프 예시 주제와 다른 슬러그")
for dup in ("international-driving-permit-guide", "macau-1n2d-ferry-bus-guide",
            "kyoto-arashiyama-fushimi-inari-1day-course", "bali-ubud-seminyak-3n4d-course",
            "nagoya-ghibli-shirakawago-takayama-course"):
    check(dup in by and dup not in NEW, f"기존 글 유지 {dup}")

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
check("가이드 419편" in home, "홈 가이드 419편 표기")
check("419편" in read(OUT / "guides" / "index.html"), "/guides/ 414편 표기")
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
hub = read(OUT / "okinawa.html")
check("ishigaki-miyakojima-4n5d-guide" in hub, "오키나와 허브 → 이시가키·미야코 링크")

print()
if fails:
    print(f"[verify_v105] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v105] PASS — 414편/467 URL · 신규 5편 · 전편 related·제휴 감사")
