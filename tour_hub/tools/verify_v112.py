#!/usr/bin/env python3
"""v112 검증 — 신규 도시 가이드 5편(444→449)·파리 정비·홈 모바일 직행 동선.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v112.py

검사 항목
 1. 규모 — 가이드 449 · 허브 35 · 사이트맵 502 · sitemap-guides 450 · HTML 505 · 검색 색인 663 · /prep 179
 2. 신규 5편 — 본문 4,000자+ · 표 9+ · FAQ 5 · related 6(양방향 2+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 3. 수치 스팟체크 — 니스 1.70·6.10·10 / NZ 117·130·85·105 / 시카고 144·32·39 /
    아일랜드 21.50·24·75·15 / 헬싱키 3.30·4.50·43·22
 4. 2026 정정 — SkyBus 폐지·AirportLink 6.50, 절벽 온라인 8 vs 게이트 15, 탈린 카드 43,
    카지노 관람 20, 시티패스 144·C3 109
 5. 파리 정비 — RER B 14(11.80 잔존 0) · 지하철 2.55(에펠 2.50 잔존 0) · €59.70 · 환율 기준 1,472.04 단일
 6. 홈 모바일 동선 — fd-jump(일정표·가이드 모음·숙소 목록) 정적 HTML·JS·CSS·JSON
 7. 전편 감사 — related 6+ · 제휴 6+ · 역링크 20+ · 홈 449편 · JSON-LD · 애드센스 3슬롯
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
    "nice-monaco-eze-cotedazur-3n4d-guide",
    "newzealand-north-island-auckland-rotorua-guide",
    "chicago-3n4d-architecture-citypass-guide",
    "ireland-dublin-cliffs-of-moher-3n4d-guide",
    "helsinki-tallinn-ferry-2n3d-guide",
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
check(len(guides) == 449, f"가이드 {len(guides)}편 (기대 449)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 502 and len(set(locs)) == 502, f"sitemap {len(locs)} URL (기대 502, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 450, "sitemap-guides 450")
check(len(list(OUT.rglob("*.html"))) == 505, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 505)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 663 and c["가이드"] == 449 and c["도시"] == 35,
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
    check(body.count('class="tb"') >= 9, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 9+)")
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
    cred = credits.get(f"v112/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(8 <= len(inline) <= 12 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-12" and "2026년 12월 12일" in body, f"{slug} 기준일 2026-12-12")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "nice-monaco-eze-cotedazur-3n4d-guide": [
        "1.70유로", "10.00유로", "6.10유로", "4.30유로", "20.50유로", "22.50유로", "20.00유로", "15.00유로"],
    "newzealand-north-island-auckland-rotorua-guide": [
        "117", "130", "85", "105", "49", "6.50", "22.00", "47"],
    "chicago-3n4d-architecture-citypass-guide": [
        "144.00", "109.00", "32.00", "39.00", "30.00", "15.00", "5.00"],
    "ireland-dublin-cliffs-of-moher-3n4d-guide": [
        "21.50유로", "24.00유로", "75.00유로", "15.00유로", "8유로", "18.00유로", "9.00유로"],
    "helsinki-tallinn-ferry-2n3d-guide": [
        "3.30유로", "4.50유로", "10.60유로", "43유로", "22.00유로", "8.00유로", "46유로"],
}
for slug, keys in spot.items():
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    missing = [k for k in keys if k not in body]
    check(not missing, f"{slug} 수치 표기 {len(keys)-len(missing)}/{len(keys)} {missing[:3]}")

print("[4] 2026 정정 확인")
nz = read(ROOT / "content" / "guides" / "newzealand-north-island-auckland-rotorua-guide.html")
check("SkyBus" in nz and "6.50" in nz, "뉴질랜드 SkyBus 폐지·AirportLink 6.50 명시")
check("레이디 녹스" in nz and "10:15" in nz, "와이오타푸 간헐천 10:15 명시")
check("2028년 3월 31일" in nz, "홉비튼 요금 유효기간 명시")
ie = read(ROOT / "content" / "guides" / "ireland-dublin-cliffs-of-moher-3n4d-guide.html")
check("게이트" in ie and "8유로" in ie, "모허 절벽 온라인 8 vs 게이트 15 명시")
check("시간 지정" in ie, "켈스의 서 시간 지정 명시")
fi = read(ROOT / "content" / "guides" / "helsinki-tallinn-ferry-2n3d-guide.html")
check("43유로" in fi and "탈린 카드" in fi, "탈린 카드 43유로 명시")
check("7시간 15분" in fi, "에케뢰 탈린 체류 7시간 15분 명시")
ch = read(ROOT / "content" / "guides" / "chicago-3n4d-architecture-citypass-guide.html")
check("C3" in ch and "109.00" in ch, "시카고 C3 109달러 명시")
check("60분" in ch and "4월 15일" in ch, "건축 크루즈 겨울 60분 명시")
ni = read(ROOT / "content" / "guides" / "nice-monaco-eze-cotedazur-3n4d-guide.html")
check("겨울 휴관" in ni and "11:55" in ni, "모나코 왕궁 겨울 휴관·위병 교대 명시")

print("[5] 파리 정비")
paris_files = {p.name: read(p) for p in (ROOT / "content" / "guides").glob("paris-*.html")}
left_rer = [n for n, s in paris_files.items() if "11.80유로" in s]
check(not left_rer, f"파리 가이드 RER B 11.80 잔존 {len(left_rer)}편 {left_rer[:3]}")
tips = paris_files.get("paris-france-travel-tips-essentials-guide.html", "")
check("14유로" in tips and "14.00유로" in tips, "꿀팁 가이드 RER B 14유로 반영")
eiffel = paris_files.get("paris-eiffel-tower-summit-reservation-guide.html", "")
check("2.50유로" not in eiffel and "2.55유로" in eiffel, "에펠 가이드 지하철 2.55 반영")
check("정상 엘리베이터 교체 공사" in eiffel, "에펠 정상 엘리베이터 공사 안내")
metro = paris_files.get("paris-metro-navigo-guide.html", "")
check("€59.70" in metro and "€57.70" not in metro, "3박4일 조합 €59.70(카드 포함)")
check("€4 유로 비쌉니다" in metro or "4유로 비쌉니다" in metro, "파리 비지트 차액 4유로 재계산")
rates = {"1유로 = 1,429원", "1유로 = 1,445.09원", "1유로 = 1,428.57원", "1유로 = 1,459.85원",
         "1유로 = 1,464.13원", "1유로 = 1,474.93원"}
mixed = {n: sorted(r for r in rates if r in s) for n, s in paris_files.items() if any(r in s for r in rates)}
check(not mixed, f"파리 환율 기준 혼재 {mixed}")
check(all("1,472.04원" in s for n, s in paris_files.items()
          if n in ("paris-france-travel-tips-essentials-guide.html", "paris-metro-navigo-guide.html",
                   "paris-museum-pass-vs-individual-tickets-guide.html",
                   "paris-louvre-orsay-museum-reservation-guide.html",
                   "paris-disneyland-ticket-transfer-guide.html",
                   "paris-mont-saint-michel-giverny.html")),
      "파리 6편 환율 기준 1,472.04 통일")

print("[6] 홈 모바일 직행 동선")
home = read(OUT / "index.html")
check("fd-jump" in home and "가이드 모음" in home and "숙소 목록" in home, "홈 정적 HTML에 직행 3버튼")
check(home.count('class="fd-jump"') >= 3, f"홈 기본 결과 {home.count('class=\"fd-jump\"')}개 카드에 동선")
js = read(ROOT / "content" / "v43.js")
check("fd-jump" in js and "c.deep" in js, "필터 재렌더 JS에 직행 동선")
css = read(ROOT / "assets" / "site.css")
check(".fd-jump" in css and ".fd-jump a:first-child" in css, "직행 동선 CSS")
fd = json.loads(read(OUT / "data" / "home-finder.json"))
deep_rows = [x for x in fd["cities"] if x.get("deep")]
check(len(deep_rows) == len(fd["cities"]) and all(set(x["deep"]) == {"h", "g", "s", "c"} for x in deep_rows),
      f"home-finder.json 딥링크 {len(deep_rows)}/{len(fd['cities'])}곳")
check(all(x["deep"]["c"].startswith("/guides/") or "#guides" in x["deep"]["c"] for x in deep_rows),
      "일정표 링크 형식")
check(all("#guides" in x["deep"]["g"] and "#stay" in x["deep"]["s"] for x in deep_rows), "가이드·숙소 앵커")

print("[7] 전편 감사·표기")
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
check("가이드 449편" in home, "홈 가이드 449편 표기")
check("449편" in read(OUT / "guides" / "index.html"), "/guides/ 449편 표기")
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
    print(f"[verify_v112] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v112] PASS — 449편/502 URL · 신규 5편(니스·뉴질랜드 북섬·시카고·아일랜드·헬싱키) · "
      "파리 환율·요금 정비 · 홈 모바일 직행 동선")
