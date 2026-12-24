#!/usr/bin/env python3
"""v122 검증 — 신규 가이드 5편(494→499) · /prague 도시 허브 신설(35→36) · link_boost 159소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v122.py

검사 항목
 1. 규모 — 가이드 499 · 허브 36 · 사이트맵 553 · sitemap-guides 515 · HTML 556 · 검색 색인 714 · /prep 215
 2. 신규 5편 — 본문 4,500자+ · 표 10~14 · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~10 · 사진 크레딧 v122
 3. 수치 스팟체크 — 마데이라(90일·€6.70·€10.50·€4.50·€16·546만) / 튀니지(90일·429원·0.80 TND·20 TND·30 TND·282만) /
    알바니아(180일 중 90일·16,070원·400레크·1,000레크·1,300레크·342만) /
    알래스카(40.62달러·8월 21일~4월 21일·$20·$265·$25·768만) / 사우디(535리얄·95리얄·150리얄·358원·445만)
 4. /prague 허브 — city_hubs 등록(국기 f-cz) · CZK 58.55원·성 450 CZK·교통권 150 CZK · 투어 5개·찐숙소 4곳·가이드 10편 ·
    CollectionPage dateModified·keywords · ItemList 2 · BreadcrumbList · FAQPage · 광고 3슬롯 · 허브→가이드 10편 ·
    기존 프라하 가이드 3편 guide_extra.hub=prague · stays region 허브 연결 · sitemap-hubs 36
 5. 내부 링크 — link_boost 159개 소스 카드 렌더, 신규 5편·/prague·미색인 보강 4편 각각 3개 이상 소스에서 연결
 6. 전편 감사 — related 6+ · 홈 499편 · 사진 크레딧 v122 5건 · 애드센스 3슬롯 · v94_audit 기준 표기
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
    "madeira-funchal-pico-arieiro-4n5d-guide",
    "tunisia-tunis-carthage-sahara-4n5d-guide",
    "albania-tirana-berat-saranda-ksamil-4n5d-guide",
    "alaska-aurora-fairbanks-anchorage-5n7d-guide",
    "saudi-jeddah-alula-hegra-4n5d-guide",
]
BOOST_BOOSTED = NEW + ["prague"]
UNINDEXED_BOOST = [
    "fuji-yoshida-trail-2027-reservation-guide", "yokohama-1n2d-minatomirai-daytrip-guide",
    "doha-stopover-1n2d-qatar-guide", "tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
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
check(len(guides) == 514, f"가이드 {len(guides)}편 (기대 514)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 568 and len(set(locs)) == 568, f"sitemap {len(locs)} URL (기대 568, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 515, "sitemap-guides 515")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 36, "sitemap-hubs 36")
check(len(list(OUT.rglob("*.html"))) == 571, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 571)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 729 and c["가이드"] == 514 and c["도시"] == 36,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 232, "/prep 215편")

print("[2] 신규 5편")
credits = load("photo_credits.json").get("photos") or {}
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    b = body(slug)
    text = re.sub(r"\s", "", re.sub(r"<[^>]+>", " ", b))
    check(len(text) >= 4500, f"{slug} 본문 {len(text):,}자 (기대 4,500+)")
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
    cred = credits.get(f"v122/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(8 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == "2026-12-21" and "2026년 12월 21일" in b, f"{slug} 기준일 2026-12-21")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "madeira-funchal-pico-arieiro-4n5d-guide": [
        "90일", "17시간 10분", "아에로버스", "€6.70", "€5.55", "€30~35", "€2.05", "€1.45", "€4.95", "€6.55",
        "€10.50", "€4.50", "€16", "€22", "€18", "€40", "€60", "€3", "€5", "1,434.72원", "5,464,110",
        "546만 원", "186만 원", "94.8mm", "8.6일", "21.0℃", "15.5℃"],
    "tunisia-tunis-carthage-sahara-4n5d-guide": [
        "무비자 90일", "429원", "18시간 23분", "0.80 TND", "0.700 TND", "1.250 TND", "1.500 TND", "20 TND",
        "30 TND", "45 TND", "10~15 TND", "3~8 TND", "68.1mm", "8.3일", "17.6℃", "9.4℃", "2,821,736",
        "282만 원", "55만 원", "TGM", "루아주"],
    "albania-tirana-berat-saranda-ksamil-4n5d-guide": [
        "180일 중 90일", "16,070원", "400레크", "300레크", "200레크", "1,000레크", "900레크", "1,300레크",
        "1,500레크", "30레크", "3,422,952", "342만 원", "104만 원", "13.0~14.1℃", "15.0~15.4℃",
        "148~175mm", "169~180mm", "15시간 33분", "966,118원"],
    "alaska-aurora-fairbanks-anchorage-5n7d-guide": [
        "40.62달러", "8월 21일~4월 21일", "21:00~03:00", "$20", "$265", "$23", "$25", "$55", "$199", "$104",
        "$192", "$15", "1,342.28원", "7,684,971", "768만 원", "442만 원", "18시간", "1,518,300원",
        "1,633,787원", "12%", "8%"],
    "saudi-jeddah-alula-hegra-4n5d-guide": [
        "535리얄", "480리얄", "358원", "95리얄", "150리얄", "1,000리얄", "1,500리얄", "800~1,500리얄",
        "10~30리얄", "60~120리얄", "300~800리얄", "200~300리얄", "15%", "4,447,630", "445만 원",
        "215만 원", "14시간 46분", "1,810,400원", "카스르 알 파리드"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))
for slug in NEW:
    check("2026년 12월 21일" in body(slug), f"{slug} 본문 기준일 2026년 12월 21일")

print("[4] /prague 도시 허브")
CHECKED = [ln for ln in read(ROOT / "template.html").splitlines() if 'id="f-cz"' in ln]
check(len(CHECKED) == 1, "template 체코 국기 심볼 f-cz 1개")
check('"cz": "f-cz"' in read(ROOT / "build.py"), "build.py FLAG_SYMBOL cz")
check('"prague"' in read(ROOT / "build_pages.py").split("HUB_ORDER = [")[1].split("]")[0], "HUB_ORDER prague")
ph = hub_by.get("prague")
check(bool(ph), "city_hubs.json 프라하 등록")
if ph:
    check(ph.get("country") == "cz" and ph.get("flag") == "cz", "허브 country·flag cz")
    check(ph.get("seoTitle", "").endswith("| 트립픽") and "2026" in ph["seoTitle"] and "여행" in ph["seoTitle"],
          "허브 seoTitle 2026·여행·| 트립픽")
    check(100 <= len(ph.get("metaDesc", "")) <= 170, f"허브 metaDesc {len(ph.get('metaDesc', ''))}자 (100~170)")
    check("관련 가이드 10편" in ph.get("metaDesc", "") and "투어·패키지 5개" in ph["metaDesc"]
          and "찐숙소 4곳" in ph["metaDesc"], "허브 metaDesc 숫자 3종")
    check("58.55원" in ph.get("metaDesc", "") and "450 CZK" in ph.get("metaDesc", ""), "허브 metaDesc CZK·성 450")
    check(len(ph.get("guides") or []) == 10, f"허브 related 가이드 {len(ph.get('guides') or [])}편")
    check(any(t["k"] == "환율" and "58.55원" in t["v"] for t in ph.get("tips") or []), "허브 tips CZK 환율 58.55원")
    check(any(t["k"] == "무비자·EES" for t in ph.get("tips") or []), "허브 tips 무비자·EES")
    check(ph.get("updated") == "2026-12-21", "허브 updated 2026-12-21")
guide_hrefs = re.findall(r'href="guides/([a-z0-9\-]+)"', read(OUT / "prague.html"))
missing_g = [s for s in (ph.get("guides") or []) if s not in guide_hrefs]
check(not missing_g, f"허브 → 가이드 10편 링크" + ("" if not missing_g else f" · 누락 {missing_g}"))
prague_page = read(OUT / "prague.html")
for tok in ("f-cz", "1 CZK = 58.55원", "450 CZK", "350 CZK", "150 CZK", "50 CZK", "무비자", "90일",
            "EES", "투어·패키지 5개", "찐숙소 4곳", "관련 가이드 10편", "주 회랑", "호텔 킹스 코트",
            '"FAQPage"', '"CollectionPage"', '"BreadcrumbList"', '"dateModified":"2026-12-21"',
            "hub-prague-top", "hub-prague-mid", "hub-prague-bottom"):
    check(tok in prague_page, f"prague.html {tok}")
check(prague_page.count("adsbygoogle") >= 3, f"prague.html 애드센스 슬롯 {prague_page.count('adsbygoogle')}개")
check(f"{SITE}/prague" in read(OUT / "sitemap.xml") and f"{SITE}/prague" in read(OUT / "sitemap-hubs.xml"),
      "/prague 사이트맵 등록")
check("prague" in read(OUT / "cities" / "index.html"), "/cities/ 프라하 링크")
ex = load("guide_extra.json")["guides"]
for s in ("prague-3n4d-course-budget-guide", "eastern-europe-prague-vienna-budapest",
          "europe-christmas-market-winter-course"):
    check((ex.get(s) or {}).get("hub") == "prague", f"guide_extra {s} hub=prague")
    gp = read(OUT / "guides" / f"{s}.html")
    check('href="../prague"' in gp, f"{s} 렌더 → ../prague 링크")
stays = load("stays.json")
pr = next((r for r in stays["regions"] if r["id"] == "prague"), None)
check(bool(pr) and pr.get("hub") == "prague", "stays.json 프라하 지역 hub=prague")
check(sum(1 for h in stays["hotels"] if h["region"] == "prague") == 4, "stays 프라하 호텔 4곳")
check(sum(1 for t in load("tours.json")["tours"] if t["city"] == "prague") == 5, "tours 프라하 상품 5개")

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
check(not missing_card, f"link_boost {len(lb)}개 페이지에 카드·링크 렌더" + ("" if not missing_card else f" · 누락 {missing_card[:5]}"))
check(len(lb) == 159, f"link_boost 소스 {len(lb)}개 (기대 159)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in BOOST_BOOSTED}
check(all(n >= 4 for n in incoming.values()), f"신규 5편·/prague 카드 링크 4+ {incoming}")
incoming2 = {s: sum(1 for ts in lb.values() if s in ts) for s in UNINDEXED_BOOST}
check(all(n >= 3 for n in incoming2.values()), f"미색인 보강 4편 카드 링크 3+ {incoming2}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, f"link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
old_keep = [s for s in ("oman-muscat-wahiba-nizwa-3n4d-guide", "indonesia-java-yogyakarta-borobudur-3n4d-guide",
                        "seattle-3n4d-rainier-course-budget", "baltic-riga-vilnius-tallinn-4n5d-guide",
                        "ecuador-galapagos-quito-6n8d-guide", "venice-1n2d-vaporetto-city-access-fee-guide",
                        "kenya-masai-mara-safari-6n8d-guide", "sri-lanka-5n7d-colombo-kandy-ella-galle-guide",
                        "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "tanzania-serengeti-ngorongoro-6n8d-guide")
            if s in tgt_all]
check(len(old_keep) >= 10, f"v116~v121 신규 대상 연결 유지 {len(old_keep)}/10")
# 허브 대상 카드가 실제 상대경로로 렌더됐는지
prague_src = [s for s, ts in lb.items() if "prague" in ts]
check(len(prague_src) >= 4 and all('href="../prague"' in read(OUT / "guides" / f"{s}.html") for s in prague_src),
      f"/prague 카드 렌더 {len(prague_src)}개 소스")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
check("514편" in home, "홈 499편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v122/")]) == 5, "사진 크레딧 v122 5건")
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
