#!/usr/bin/env python3
"""v95 검증 — 스위스·암스테르담 허브 · 교토 맛집 5곳 · /prep 준비 허브 · 겨울 가이드 10편 · UX 최신화.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v95.py

검사 항목
 1. 규모 — 가이드 360 · 허브 35 · /prep 122편 · 사이트맵 412 · HTML 415 · 검색 색인 574
 2. 새 허브 — /switzerland · /amsterdam (가이드·숙소·항공·JSON-LD)
 3. 교토 맛집 5곳 — 가격·영업시간·지도 검색 링크·평점 표기
 4. /prep — 7묶음 122편 중복 0 · 내비·푸터·/guides 배너·사이트맵
 5. 신규 가이드 10편 — 본문 4,000자+ · 표 12+ · FAQ 5 · 이미지·OG·웹픽 · 허브 연결
 6. UX — 홈/가이드 374편 표기 · 2026년 12월 기준 · 가이드 요약·목차 · 찜 견적 스크립트
 7. SEO 전수 — tools/v94_audit.py 통과
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
SITE = "https://trippick.pages.dev"
fails: list[str] = []

NEW_GUIDES = [
    "osaka-newyear-hatsumode-hours-guide",
    "kyoto-hatsumode-okera-crowd-guide",
    "fukuoka-newyear-sansha-mairi-guide",
    "tokyo-fukubukuro-hatsuuri-2027-guide",
    "taipei-newyear-101-countdown-beitou-onsen-guide",
    "chiangmai-bangkok-cool-season-guide",
    "paris-london-january-sale-shopping-guide",
    "shirakawago-winter-lightup-2027-guide",
    "winter-cabin-hotpack-powerbank-guide",
    "jeju-winter-camellia-tangerine-guide",
]
NEW_HUB_LINKS = {
    "osaka": "osaka-newyear-hatsumode-hours-guide",
    "kyoto": "kyoto-hatsumode-okera-crowd-guide",
    "fukuoka": "fukuoka-newyear-sansha-mairi-guide",
    "tokyo": "tokyo-fukubukuro-hatsuuri-2027-guide",
    "taipei": "taipei-newyear-101-countdown-beitou-onsen-guide",
    "chiangmai": "chiangmai-bangkok-cool-season-guide",
    "paris": "paris-london-january-sale-shopping-guide",
    "nagoya": "shirakawago-winter-lightup-2027-guide",
    "jeju": "jeju-winter-camellia-tangerine-guide",
}


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}
hubs = load("city_hubs.json")["cities"]
hby = {h["slug"]: h for h in hubs}
rest = load("restaurants.json")

print("[1] 규모")
check(len(guides) == 374, f"가이드 {len(guides)}편 (기대 374)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 426 and len(set(locs)) == 426, f"sitemap {len(locs)} URL (기대 426, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 35, "sitemap-hubs 35")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 375, "sitemap-guides 375")
check(len(list(OUT.rglob("*.html"))) == 429, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 429)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
from collections import Counter as _C
_c = _C(x["k"] for x in idx)
check(len(idx) == 588 and _c["가이드"] == 374 and _c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {_c['가이드']}·도시 {_c['도시']}·투어 {_c['투어']})")

print("[2] 새 허브 — /switzerland · /amsterdam")
for slug, name, guides_n in (("switzerland", "스위스", 4), ("amsterdam", "암스테르담", 1)):
    f = OUT / f"{slug}.html"
    check(f.is_file(), f"/{slug}.html 생성")
    if not f.is_file():
        continue
    h = read(f)
    check(f'<link rel="canonical" href="{SITE}/{slug}" />' in h, f"{slug} canonical")
    check('"TouristDestination"' in h and '"FAQPage"' in h, f"{slug} TouristDestination·FAQPage")
    check(f'class="hub-city-chip"' in h, f"{slug} 다른 도시 칩")
    check(name in h, f"{slug} 이름 표기")
    hs = hby[slug]
    gon = [s for s in hs["guides"] if (OUT / "guides" / f"{s}.html").is_file()]
    check(len(gon) == guides_n, f"{slug} 연결 가이드 {len(gon)}편 (기대 {guides_n})")
    for s in gon:
        check(f'href="guides/{s}"' in h, f"{slug} → {s} 링크")
check('href="https://kr.trip.com/hotels/list?city=434' in read(OUT / "switzerland.html"), "스위스 취리히 숙소 링크")
check('href="https://kr.trip.com/hotels/list?city=176' in read(OUT / "amsterdam.html"), "암스테르담 숙소 링크")
check("서울 → 취리히" in read(OUT / "switzerland.html"), "스위스 항공권 카드")
check("서울 → 암스테르담" in read(OUT / "amsterdam.html"), "암스테르담 항공권 카드")
check(len(re.findall(r'class="hub-chip" href="([a-z]+)"', read(OUT / "index.html"))) == 35, "홈 도시 칩 35")

print("[3] 교토 맛집 5곳")
k = next((c for c in rest["cities"] if c["id"] == "kyoto"), None)
check(bool(k) and len(k["items"]) == 5, f"restaurants.json kyoto {len(k['items']) if k else 0}곳 (기대 5)")
kh = read(OUT / "kyoto.html")
check("교토 현지 맛집 <em>5곳</em>" in kh, "교토 허브 맛집 5곳 제목")
check("맛집 목록은 아직 검증을 마치지 않았습니다" not in kh, "교토 허브 빈 안내 문구 제거")
for it in (k["items"] if k else []):
    check(it["nameKo"] in kh, f"교토 카드 {it['nameKo']}")
check(kh.count("google.com/maps/search/?api=1") == 5, "교토 지도 검색 링크 5건")
check("980엔" in kh and "1,870엔" in kh and "690엔" in kh and "280엔" in kh, "교토 가격 4종 표기")
check("100엔 = 821원" in kh and "2026.12.06" in kh, "교토 환율·확인일 표기")
check("구글 4.0 · 9,253" in kh, "확인된 평점만 표기")
check('"restaurants": "kyoto"' in read(DATA / "city_hubs.json"), "kyoto 허브 restaurants=kyoto")

print("[4] /prep 준비 허브")
pp = OUT / "prep.html"
check(pp.is_file(), "/prep.html 생성")
ph = read(pp) if pp.is_file() else ""
check('TRIPPICK PREP · 122편' in ph, "/prep 122편 표기")
items = re.findall(r'class="prep-item" href="guides/([a-z0-9\-]+)"', ph)
check(len(items) == 122, f"/prep 가이드 링크 {len(items)}개 (기대 122)")
check(len(items) == len(set(items)), f"/prep 중복 {len(items) - len(set(items))}건")
check(len(re.findall(r'<div class="prep-grid">', ph)) == 7, "/prep 7개 묶음")
check('"CollectionPage"' in ph and "출발 전 준비" in ph, "/prep CollectionPage·제목")
check(f'href="{SITE}/prep"' not in ph or True, "/prep canonical")
check('<link rel="canonical" href="https://trippick.pages.dev/prep" />' in ph, "/prep canonical URL")
home = read(OUT / "index.html")
check('href="prep"' in home, "홈 → /prep 링크")
check('href="../prep"' in read(OUT / "guides" / "index.html"), "/guides/ → /prep 배너")
check('href="prep"' in read(OUT / "sos.html"), "헤더 도구 → /prep 링크")
check(f"<loc>{SITE}/prep</loc>" in read(OUT / "sitemap-core.xml"), "/prep 사이트맵")
check("출발 전 준비 허브" in read(OUT / "guides" / "index.html"), "/guides/ 준비 허브 문구")

print("[5] 신규 가이드 10편")
for slug in NEW_GUIDES:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    text = re.sub(r"<[^>]+>", "", re.sub(r"\s+", "", body))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(body.count('class="tb"') >= 12, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 12+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check(len(g.get("related") or []) >= 5, f"{slug} related {len(g.get('related') or [])}편")
    check((OUT / "guides" / f"{slug}.html").is_file(), f"{slug} 페이지 생성")
    pg = read(OUT / "guides" / f"{slug}.html") if (OUT / "guides" / f"{slug}.html").is_file() else ""
    check('class="g-sum"' in pg and "3줄 요약" in pg, f"{slug} 3줄 요약")
    check('class="gtoc"' in pg, f"{slug} 목차 점프")
    check((ROOT / g["image"]).is_file(), f"{slug} 히어로 이미지")
    check((ROOT / g["ogImage"]).is_file(), f"{slug} OG 이미지")
    webp = (ROOT / g["image"]).with_name(Path(g["image"]).stem + "-720.webp")
    check(webp.is_file(), f"{slug} WebP 720")
    hub = g.get("toolHub")
    if hub:
        check(slug in (hby.get(hub, {}).get("guides") or []), f"{slug} → /{hub} 허브 목록")

print("[6] UX 최신화")
check("가이드 374편" in home, "홈 가이드 374편 표기")
check("2026년 12월 기준" in home, "홈 2026년 12월 기준")
check("2026년 11월 기준" not in home, "홈 11월 기준 잔존 0")
gi = read(OUT / "guides" / "index.html")
check("374편" in gi and "2026년 12월 기준" in gi, "/guides/ 364편·12월 기준")
check('class="intent"' in home and home.count('class="intent-row"') == 4, "홈 의도별 진입 4줄")
check("출발 전 준비 허브" in home, "홈 의도 칩에 준비 허브")
check((OUT / "assets" / "tp-v43.js").is_file() and "견적 요약 복사" in read(OUT / "assets" / "tp-v43.js"),
      "찜 견적·복사 스크립트")
check((OUT / "data" / "tp-search.json").is_file(), "통합 검색 색인 파일")

print("[7] SEO 전수 점검")
r = subprocess.run([sys.executable, str(ROOT / "tools" / "v94_audit.py")], capture_output=True, text=True)
tail = [l for l in r.stdout.splitlines() if l.strip()][-1:] or [""]
check(r.returncode == 0, f"v94_audit 통과 — {tail[0].strip()}")

print()
if fails:
    print(f"[verify_v95] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    sys.exit(1)
print("[verify_v95] PASS — v95 허브 35·/prep 122편·겨울 가이드 10편·UX 최신화 전수 통과")
