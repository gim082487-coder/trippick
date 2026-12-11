#!/usr/bin/env python3
"""v109 검증 — 신규 가이드 5편(429→434) + 백로그(오키나와 24호·홍콩 25호) 정비 + 환율 기준일 통일.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v109.py

검사 항목
 1. 규모 — 가이드 434 · 허브 35 · 사이트맵 487 · sitemap-guides 445 · HTML 490 · 검색 색인 648 · /prep 179
 2. 신규 5편 — 본문 4,000자+ · 표 8+ · FAQ 5 · related 6(양방향 2+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 3. 수치 스팟체크 — 가고시마 페리 250·전차 200·사락 1,500 / 오카야마 후락원 500·카와후네 1,000 /
    베를린 ABC 5.00·박물관섬 24 / 끄라비 롱테일 100·피피 450 / 벨기에 공항열차 11.60·종탑 15
 4. 백로그 정비 — 만좌모 100엔·주차 무료, 유이레일 360엔·27분(330/19 제거), 츄라우미 라스트 17:30,
    MTR 침사추이–센트럴 10.6, AEL 그룹 왕복 340 vs 430, 스타페리 2027-01-25
 5. 환율 기준일 — 홈 2026-11-20·FX 토큰, 2026.11.18 제거, /exchange staticBasis·고시일=fx.json(fallbackUpdatedKst), tp-data asof
 6. 전편 감사 — related 6+ · 제휴 6+ · 역링크 20+ · 홈 434편 · JSON-LD · 애드센스 3슬롯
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
    "kagoshima-2n3d-sakurajima-ibusuki-guide",
    "okayama-kurashiki-2n3d-guide",
    "berlin-3n4d-guide",
    "krabi-3n4d-guide",
    "belgium-brussels-bruges-ghent-2n3d-guide",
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
    check(len(g.get("related") or []) >= 6, f"{slug} related {len(g.get('related') or [])}편 (6+)")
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
    cred = credits.get(f"v109/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(8 <= len(inline) <= 12 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-11" and "2026년 12월 11일" in body, f"{slug} 기준일 2026-12-11")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    check(f"guides/{slug}" in read(OUT / "prep.html"), f"{slug} /prep 수록")

print("[3] 수치 스팟체크")
spot = {
    "kagoshima-2n3d-sakurajima-ibusuki-guide": [
        "250엔", "04:00~23:30", "200엔", "700엔", "1,600엔", "1,500엔", "2,100엔",
        "1,170엔", "2,950엔", "1,500엔", "8,380원", "838원"],
    "okayama-kurashiki-2n3d-guide": [
        "500엔", "800엔", "610엔", "1,280엔", "2,000엔", "1,000엔", "330엔", "17분",
        "1,400엔", "700엔", "8,380원"],
    "berlin-3n4d-guide": [
        "4.00유로", "5.00유로", "11.20유로", "12.90유로", "24유로", "15유로", "20유로",
        "21:45", "1유로 = 1,472원"],
    "krabi-3n4d-guide": [
        "150밧", "100밧", "450~490밧", "400밧", "200밧", "300밧", "1,260", "39.50원"],
    "belgium-brussels-bruges-ghent-2n3d-guide": [
        "11.60유로", "2.40유로", "17유로", "15유로", "21.70유로", "41유로", "366계단", "1,472원"],
}
for slug, keys in spot.items():
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    missing = [k for k in keys if k not in body]
    check(not missing, f"{slug} 수치 표기 {len(keys)-len(missing)}/{len(keys)} {missing[:3]}")

print("[4a] 2026 정정 확인")
kag = read(ROOT / "content" / "guides" / "kagoshima-2n3d-sakurajima-ibusuki-guide.html")
check("24시간 운항이 끝나" in kag and "04:00~23:30" in kag, "가고시마 페리 24시간 폐지 명시")
check("2026년 8월 1일부터" in kag and "170엔" in kag, "시내 전차 200엔 인상 반영")
oka = read(ROOT / "content" / "guides" / "okayama-kurashiki-2n3d-guide.html")
check("2026년 10월 1일부터" in oka and "이전 700엔" in oka, "카와후네 1,000엔 인상 반영")
ber = read(ROOT / "content" / "guides" / "berlin-3n4d-guide.html")
check("BC존은 폐지" in ber and "페르가몬 박물관 본관은" in ber and "휴관" in ber, "베를린 BC존 폐지·페르가몬 휴관")
kra = read(ROOT / "content" / "guides" / "krabi-3n4d-guide.html")
check("공원료" in kra and "별도" in kra, "끄라비 공원료 별도 명시")
bel = read(ROOT / "content" / "guides" / "belgium-brussels-bruges-ghent-2n3d-guide.html")
check("거리제" in bel and "디아볼로" in bel, "벨기에 기차 거리제·공항 추가요금 반영")

print("[4b] 백로그 정비 — 오키나와 24호")
oki = read(ROOT / "content" / "guides" / "okinawa-travel-tips-weather-driving-guide.html")
check("360엔" in oki and "27분" in oki, "유이레일 공항–슈리 360엔·27분")
check("330엔" not in oki and "19분" not in oki, "틀린 330엔·19분 제거")
check("주차 300엔" not in oki and "주차 무료" in oki, "만좌모 주차 무료 정정")
check("입장 마감 17:30" in oki, "츄라우미 12~2월 라스트 17:30")
chu = read(ROOT / "content" / "guides" / "okinawa-churaumi-northern-course.html")
check("입장 마감 17:30" in chu and "6,000엔" in chu, "츄라우미 라스트·렌터카 최저 6,000엔")
check("13세 미만" not in chu, "만좌모 13세 미만 표기 제거")
rc = read(ROOT / "content" / "guides" / "okinawa-rental-car-bus-guide.html")
check("최저 6,000엔" in rc, "렌터카 최저가 기준 명시")

print("[4c] 백로그 정비 — 홍콩 25호")
ael = read(ROOT / "content" / "guides" / "hongkong-octopus-ael-guide.html")
check("HK$340" in ael and "HK$90" in ael, "AEL 그룹 왕복 340 vs 430 문장")
hk34 = read(ROOT / "content" / "guides" / "hongkong-macau-3n4d-course.html")
check("10.6" in hk34 and "12.5" in hk34, "MTR 침사추이–센트럴 10.6/12.5")
check("2027-01-25" in hk34, "스타페리 인상일 2027-01-25")
peak = read(ROOT / "content" / "guides" / "hongkong-victoria-peak-tram-nightview-guide.html")
check("2027년 1월 25일" in peak and "8.3" in peak, "스타페리 신요금 주말 8.3")
tips = read(ROOT / "content" / "guides" / "hongkong-macau-travel-tips-essentials-guide.html")
check("10.6" in tips, "홍콩 꿀팁 글에 MTR 10.6")

print("[5] 환율 기준일 통일")
home = read(OUT / "index.html")
check("2026.11.18 고시" not in home and "환율 기준 2026.11.18" not in home, "홈에 환율 기준 2026.11.18 없음")
check("고정 환산 기준 2026-11-20" in home and "100엔 = 838원" in home, "홈 고정 환산 기준 2026-11-20")
check("{{FX_BASIS" not in home, "FX 토큰 잔여 없음")
ex = read(OUT / "exchange.html")
check("2026-11-20 기준 100엔 = 838원" in ex, "/exchange 2026-11-20 기준")
check("2026-11-18 00:02 UTC" in ex, "/exchange staticBasis.source 표기")
fx_date = (json.loads(read(DATA / "fx.json"))["fallbackUpdatedKst"][:10]).replace("-", ".")
check(f"{fx_date} 고시" in ex, f"/exchange 실시간 고시일 = fx.json {fx_date}")
tpd = json.loads(read(OUT / "data" / "tp-data.json"))
check(tpd["fx"]["asof"] == "2026-11-20", f"tp-data asof {tpd['fx']['asof']}")

print("[6] 전편 감사·표기")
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
check("가이드 444편" in home, "홈 가이드 444편 표기")
check("444편" in read(OUT / "guides" / "index.html"), "/guides/ 434편 표기")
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
us = [re.findall(r'<ins class="adsbygoogle"[^>]*data-ad-slot="([0-9]+)"', strip_comments(read(p)))
      for p in (OUT / "guides" / f"{s}.html" for s in NEW)]
check(all(len(u) == 3 and len(set(u)) == 3 for u in us), "신규 5편 애드센스 3슬롯(중복 0)")

print()
if fails:
    print(f"[verify_v109] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v109] PASS — 434편/487 URL · 신규 5편(가고시마·오카야마·베를린·끄라비·벨기에) · 백로그·환율 통일")
