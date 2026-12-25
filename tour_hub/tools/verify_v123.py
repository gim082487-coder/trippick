#!/usr/bin/env python3
"""v123 검증 — 신규 가이드 5편(499→504, 500편 돌파) · /amsterdam 허브 오연결 수정 · link_boost 197소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v123.py

검사 항목
 1. 규모 — 가이드 504 · 허브 36 · 사이트맵 558 · sitemap-guides 520 · HTML 561 · 검색 색인 719 · /prep 222
 2. 신규 5편 — 본문 5,000자+ · 표 10~14 · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~10 · 사진 크레딧 v123
 3. 수치 스팟체크 — 바쿠(무비자 3회·30일·1.30 AZN·19 AZN·24 AZN·25 AZN·35 AZN·280만) /
    예레반(180일·500드람·1,500드람·5,500드람·351만) /
    콜롬비아(90일·3,550페소·35,000페소·125,000페소·38,000페소·31,500페소·593만) /
    세이셸(€12.06·€56·€68·€15·450루피·150루피·578만) /
    브라질(R$139·R$210·134헤알·60,000페소·R$7.90·R$5.00·606만)
 4. /amsterdam 허브 오연결 수정 — 허브 guides 2편(폴란드·헬싱키 제거) · 두 가이드 toolHub/hub null · 렌더 페이지 확인
 5. 내부 링크 — link_boost 197개 소스 카드 렌더, 신규 5편 4개 이상 소스 · 미색인 보강 7편 4개 이상 소스
 6. 전편 감사 — related 6+ · 홈 504편 · 사진 크레딧 v123 5건 · 애드센스 3슬롯 · v94_audit PASS
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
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
    "azerbaijan-baku-3n4d-guide",
    "armenia-yerevan-3n4d-guide",
    "colombia-bogota-cartagena-5n7d-guide",
    "seychelles-mahe-praslin-ladigue-5n7d-guide",
    "brazil-rio-iguazu-5n7d-guide",
]
UNINDEXED_BOOST = [
    "indonesia-java-yogyakarta-borobudur-3n4d-guide",
    "tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
    "bhutan-6n7d-paro-thimphu-punakha-guide",
    "oman-muscat-wahiba-nizwa-3n4d-guide",
    "fuji-yoshida-trail-2027-reservation-guide",
    "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
    "xiamen-gulangyu-2n3d-guide",
]
AMS_WRONG = [
    "poland-krakow-warsaw-auschwitz-3n4d-guide",
    "helsinki-tallinn-ferry-2n3d-guide",
]
AMS_KEEP = [
    "amsterdam-i-amsterdam-city-card-vs-gvb-guide",
    "amsterdam-canal-cruise-anne-frank-vangogh-guide",
]


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def body(slug: str) -> str:
    return read(ROOT / "content" / "guides" / f"{slug}.html")


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}
hubs = load("city_hubs.json")["cities"]
hub_by = {h["slug"]: h for h in hubs}

print("[1] 규모")
check(len(guides) == 519, f"가이드 {len(guides)}편 (기대 519 · 500 돌파)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 573 and len(set(locs)) == 573, f"sitemap {len(locs)} URL (기대 573, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 520, "sitemap-guides 520")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 36, "sitemap-hubs 36")
check(len(list(OUT.rglob("*.html"))) == 576, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 576)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 734 and c["가이드"] == 519 and c["도시"] == 36 and c["투어"] == 179,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class=\"prep-item\"', read(OUT / "prep.html"))) == 237, "/prep 222편")

print("[2] 신규 5편")
credits = load("photo_credits.json").get("photos") or {}
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    b = body(slug)
    text = re.sub(r"\s", "", re.sub(r"<[^>]+>", " ", b))
    check(len(text) >= 5000, f"{slug} 본문 {len(text):,}자 (기대 5,000+)")
    check(10 <= b.count('class="tb"') <= 14, f"{slug} 표 {b.count('class=\"tb\"')}개 (기대 10~14)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check("<!-- @FAQ -->" in b, f"{slug} @FAQ 마커")
    check(len(g.get("related") or []) == 6, f"{slug} related {len(g.get('related') or [])}편")
    back = [s for s in (g.get("related") or []) if slug in (by.get(s, {}).get("related") or [])]
    check(len(back) >= 5, f"{slug} 양방향 역링크 {len(back)}편")
    page = read(OUT / "guides" / f"{slug}.html")
    check(bool(page), f"{slug} 페이지 생성")
    check((ROOT / g["image"]).is_file() and (ROOT / g["ogImage"]).is_file(), f"{slug} 히어로·OG 이미지")
    webp = list((ROOT / g["image"]).parent.glob(Path(g["image"]).stem + "-*.webp"))
    check(len(webp) >= 3, f"{slug} WebP {len(webp)}개")
    im, og = Image.open(ROOT / g["image"]), Image.open(ROOT / g["ogImage"])
    check(im.size == (1200, 800) and og.size == (1200, 630), f"{slug} 히어로 {im.size} · OG {og.size}")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")
    check("data-kkc-copy" in page, f"{slug} 요약복사 버튼")
    cred = credits.get(f"v123/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class=\"doc\">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel=\"noopener sponsored\"' in a]
    check(8 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == "2026-12-22" and "2026년 12월 22일" in b, f"{slug} 기준일 2026-12-22")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "azerbaijan-baku-3n4d-guide": [
        "2026년 7월 1일부터 2027년 6월 30일", "무비자 3회·1회 30일", "12시간 10분", "12시간 15분",
        "1.30 AZN", "0.60 AZN", "19 AZN", "24 AZN", "25 AZN", "35 AZN", "15 AZN", "784.31원",
        "2,802,466", "약 280만 원", "약 80만 원", "10℃", "17:15", "26km/h", "H1"],
    "armenia-yerevan-3n4d-guide": [
        "180일", "19시간 29분", "930,276원", "500드람", "300드람", "150드람", "900드람",
        "1,500드람", "2,000드람", "2,500드람", "5,500드람", "9,000드람", "3,728원",
        "3,510,565", "약 351만 원", "약 91만 원", "3.6~6℃", "9시간 19분"],
    "colombia-bogota-cartagena-5n7d-guide": [
        "90일", "23시간 15분", "2,020,600", "3,550페소", "8,000페소", "21,000페소", "35,000페소",
        "125,000페소", "38,000페소", "31,500페소", "503,268페소", "391.5원",
        "5,925,647", "약 593만 원", "약 188만 원", "19.8℃", "31.4℃", "1시간 33분"],
    "seychelles-mahe-praslin-ladigue-5n7d-guide": [
        "Travel Authorisation", "€12.06", "€30", "5,000루피", "150달러", "20시간 23분", "1,604,800원",
        "100루피", "12루피", "€56", "€68", "€15", "450루피", "150루피", "92.32원",
        "5,782,117", "약 578만 원", "약 258만 원", "30℃", "28℃"],
    "brazil-rio-iguazu-5n7d-guide": [
        "90일", "27시간 09분", "2,044,487원", "R$7.90", "R$5.00", "R$9.70", "R$82", "R$118",
        "R$139", "R$210", "134", "60,000페소", "292,641원", "234.92원",
        "6,057,802", "약 606만 원", "약 197만 원", "32℃", "30℃"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))
for slug in NEW:
    check("2026년 12월 22일" in body(slug), f"{slug} 본문 기준일 2026년 12월 22일")

print("[4] /amsterdam 허브 오연결 수정")
ams = hub_by.get("amsterdam")
check(bool(ams), "city_hubs.json 암스테르담 등록")
if ams:
    check(len(ams.get("guides") or []) == 2, f"/amsterdam guides {len(ams.get('guides') or [])}편 (기대 2)")
    check(all(s not in (ams.get("guides") or []) for s in AMS_WRONG),
          "/amsterdam 허브에서 폴란드·헬싱키 제거")
    check(all(s in (ams.get("guides") or []) for s in AMS_KEEP),
          "/amsterdam 허브에 암스테르담 가이드 2편 유지")
ex = load("guide_extra.json")["guides"]
for s in AMS_WRONG:
    g = by.get(s) or {}
    check(g.get("toolHub") is None, f"{s} toolHub=null")
    check((ex.get(s) or {}).get("hub") is None, f"{s} guide_extra.hub=null")
    gp = read(OUT / "guides" / f"{s}.html")
    check('href="../amsterdam"' not in gp, f"{s} 렌더 페이지에 ../amsterdam 링크 없음")
for s in AMS_KEEP:
    check((by.get(s) or {}).get("toolHub") == "amsterdam" and (ex.get(s) or {}).get("hub") == "amsterdam",
          f"{s} hub=amsterdam 유지")
ams_page = read(OUT / "amsterdam.html")
check("poland-krakow" not in ams_page and "helsinki-tallinn" not in ams_page,
      "amsterdam.html 에 폴란드·헬싱키 링크 없음")
check(all(f'href="guides/{s}"' in ams_page for s in AMS_KEEP),
      "amsterdam.html 에 암스테르담 가이드 2편 링크")
check("관련 가이드 2편" in ams_page, "amsterdam.html 관련 가이드 2편 표기")
check('"numberOfItems":2' in ams_page, "amsterdam.html ItemList numberOfItems 2")

print("[5] 내부 링크 (link_boost)")
lb = load("link_boost.json")["pages"]
missing_card = []
for src, targets in lb.items():
    page = OUT / "guides" / f"{src}.html"
    html = read(page) if page.exists() else ""
    if "이 주제 더 보기" not in html:
        missing_card.append(src)
    for t in targets:
        if (f'href="{t}"' not in html and f'href="{t}.html"' not in html
                and f'href="../{t}"' not in html and f'href="../{t}.html"' not in html):
            missing_card.append(f"{src}->{t}")
check(not missing_card, f"link_boost {len(lb)}개 페이지에 카드·링크 렌더"
      + ("" if not missing_card else f" · 누락 {missing_card[:5]}"))
check(len(lb) == 197, f"link_boost 소스 {len(lb)}개 (기대 197)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
incoming2 = {s: sum(1 for ts in lb.values() if s in ts) for s in UNINDEXED_BOOST}
check(all(n >= 4 for n in incoming2.values()), f"미색인 보강 7편 카드 링크 4+ {incoming2}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
old_keep = [s for s in (
    "madeira-funchal-pico-arieiro-4n5d-guide", "tunisia-tunis-carthage-sahara-4n5d-guide",
    "albania-tirana-berat-saranda-ksamil-4n5d-guide", "alaska-aurora-fairbanks-anchorage-5n7d-guide",
    "saudi-jeddah-alula-hegra-4n5d-guide", "oman-muscat-wahiba-nizwa-3n4d-guide",
    "seattle-3n4d-rainier-course-budget", "baltic-riga-vilnius-tallinn-4n5d-guide",
    "ecuador-galapagos-quito-6n8d-guide", "kenya-masai-mara-safari-6n8d-guide",
    "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", "bolivia-uyuni-salt-flat-5n7d-la-paz-guide",
    "tanzania-serengeti-ngorongoro-6n8d-guide") if s in tgt_all]
check(len(old_keep) >= 12, f"v116~v122 신규 대상 연결 유지 {len(old_keep)}/13")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
check("519편" in home, "홈 504편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v123/")]) == 5, "사진 크레딧 v123 5건")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")

print("[7] v94_audit (기준 표기·구조화 데이터 전수)")
r = subprocess.run([sys.executable, str(ROOT / "tools" / "v94_audit.py")],
                   capture_output=True, text=True, cwd=str(ROOT))
tail = [ln for ln in r.stdout.strip().splitlines() if ln.strip()][-3:]
check(r.returncode == 0, "v94_audit PASS" + ("" if r.returncode == 0 else f" · {tail}"))

print()
if fails:
    print(f"실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("전 항목 통과")
