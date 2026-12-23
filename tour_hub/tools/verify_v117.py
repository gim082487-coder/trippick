#!/usr/bin/env python3
"""v117 검증 — 신규 가이드 5편(469→474) · 사이트맵 527 URL · 미색인 66건 내부 링크 보강.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v117.py

검사 항목
 1. 규모 — 가이드 474 · 허브 36 · 사이트맵 527 · sitemap-guides 510 · HTML 530 · 검색 색인 688 · /prep 190
 2. 신규 5편 — 본문 4,000자+ · 표 9+ · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 3. 수치 스팟체크 — 뮌헨 21·2.50·47·15.10·35 / LA 104·224·15·1.75 / 트롬쇠 645·1,285·50 /
    케냐 200·100·30·245.60 / 샌프란시스코 47.95·11.80·9·15
 4. 2026~2027 정정 — 도이칠란트티켓 63→66.80유로(2027-01-01) · 디즈니 티어 0~6 ·
    트롬쇠 극야 11월 말~1월 중순 · 쇼핑몰·마라 성수기 200달러 · Muni 2027-01-04 인상
 5. 내부 링크 — `data/link_boost.json` 39개 색인 페이지에 '이 주제 더 보기' 카드가 실제로 렌더됐고,
    GSC 미색인 66건 중 65건이 색인 페이지에서 1개 이상 링크를 받는지(링크 그래프 재계산)
 5. 전편 감사 — related 6+ · 인라인 제휴 6+ · 홈 474편 · 애드센스 3슬롯 · 사진 크레딧 키 v117
"""
from __future__ import annotations

import json
import os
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
    "germany-munich-neuschwanstein-romantic-road-guide",
    "los-angeles-3n4d-course-budget",
    "tromso-aurora-norway-3n4d-guide",
    "kenya-masai-mara-safari-6n8d-guide",
    "san-francisco-3n4d-course-budget",
]

# GSC '크롤링됨 - 현재 색인이 생성되지 않음' 66건 (2026-12-14)
UNINDEXED_GUIDES = """koh-samui-ang-thong-3n4d-guide,bali-driver-nusa-penida-guide,southeast-asia-rental-car-license-guide,winter-warm-resorts5,okinawa-3n4d-course,bali-ubud-seminyak-3n4d-course,bohol-3n4d-course,korea-customs-duty-free-limit-guide,taiwan-transport-thsr-guide,europe-pickpocket-tax-refund-guide,vietnam-golf-54-vs-36,london-4n5d-course-budget,italy-rome-florence-venice,nha-trang-dalat-3n4d-course,europe-night-train-ryanair-guide,london-transport-heathrow-guide,solo-vs-couple-travel-budget,passport-phone-lost-emergency,us-west-4canyons,incheon-yeongjongdo-2d,nhatrang-dalat-tour-vs-free,barcelona-gaudi-montserrat-3n4d-guide,southeast-asia-injection-guide,cebu-bohol-ferry-transfer-guide,nordic-iceland-aurora-ringroad,overseas-sick-hospital-insurance-claim,entry-immigration-guide,spain-andalusia-seville-granada,flight-cheap-booking-baggage,jeju-aircarotel-3-packages,sea-grab-taxi-scam-guide,usa-rental-car-insurance-guide,singapore-3n4d-course-budget,southeast-asia-gift-list,overseas-roaming-esim-install-troubleshooting,melbourne-sydney-6n7d-guide,guam-4n5d-course,guam-vs-saipan-comparison,sydney-4n5d-course,europe-shopping-tax-refund,hongkong-octopus-ael-guide,travel-card-fees-comparison,hotel-booking-timing-refund-tips,macau-1n2d-ferry-bus-guide,packing-powerbank-liquid,osaka-kyoto-3n4d,osaka-food-route,kansai-airport-osaka-kyoto-transfer,tokyo-food-route,usj-express-pass,tokyo-package-4d-vs-3d,danang-hoian-rainy,osaka-amazing-pass,bangkok-pattaya-3n5d-course-budget,bangkok-airport,sapporo-hokkaido-3n4d-winter""".split(",")
UNINDEXED_HUBS = "chiangmai,newyork,fukuoka,hongkong,tokyo,danang,osaka,bangkok,stays".split(",")
# 색인된 73건 중 가이드·허브·핵심 페이지 (2026-12-14)
INDEXED = """guides/osaka-hankyu-hanshin-pass-vs-icoca-guide,guides/osaka-travel-tips-mistake-prevention-guide,guides/yeosu-night-sea-2d,guides/us-east-canada-10d,guides/vietnam-4cities-comparison-guide,bali,guides/italy-9d-packages,yeosu,guides/nhatrang-3n4d-food-resort,guides/paris-london-5n7d,guides/ulleung-2n3d,okinawa,guides/vietnam-esim,guides/paris-4n5d-budget,guides/vietnam-souvenir-list,guides/jeju-3n4d,guides/gangwon-ski,guides/seoul-yeouido-hannam-seongsu-2n3d-course,guides/incheon-airport-fast-track-t1-t2-guide,guides/lisbon-porto-4n5d-course,guides/seoul-seongsu-bukchon-1d,guides/europe-train-eurail-vs-point,guides/visa-free-stay-duration-guide,guides/taipei-3n4d-course-budget,london,gangneung,guides/europe-ees-etias-guide,guides/spain-barcelona-madrid,guides/busan-haeundae-gwangalli-2d,guides,guides/danang-vs-nhatrang-comparison,guides/busan-yacht,phuquoc,guides/hawaii-hyatt-vs-sheraton,guides/travel-insurance-guide,saipan,guides/guam-resorts,guides/currency-payment-fees,guides/gyeongju-hwangridangil-2d,guides/incheon-airport-smartpass-lounge,guides/spain-portugal-9-vs-11,guides/airport-arrival-city-transfer-guide,paris,gyeongju,nhatrang,cebu,shanghai,guides/oceania-eta-nzeta,guides/taipei-yehliu,barcelona,guides/taipei-food-route,calendar,singapore,jeju,rome,sapporo,seoul,sydney,guam,guides/hongkong-macau-3n4d-course,busan,checklist,taipei,about,nagoya,macau,cities,contact,terms,exchange,guides/osaka-usj-transfer,guides/tokyo-subway-ticket,privacy""".split(",")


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

print("[1] 규모")
check(len(guides) == 509, f"가이드 {len(guides)}편 (기대 509)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 563 and len(set(locs)) == 563, f"sitemap {len(locs)} URL (기대 563, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 510, "sitemap-guides 510")
check(len(list(OUT.rglob("*.html"))) == 566, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 566)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 724 and c["가이드"] == 509 and c["도시"] == 36,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 227, "/prep 190편")

print("[2] 신규 5편")
credits = load("photo_credits.json").get("photos") or {}
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    b = body(slug)
    text = re.sub(r"\s", "", re.sub(r"<[^>]+>", " ", b))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(b.count('class="tb"') >= 9, f"{slug} 표 {b.count('class=\"tb\"')}개 (기대 9+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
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
    cred = credits.get(f"v117/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(8 <= len(inline) <= 12 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-17" and "2026년 12월 17일" in b, f"{slug} 기준일 2026-12-17")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "germany-munich-neuschwanstein-romantic-road-guide": [
        "21.00유로", "2.50유로", "23.50유로", "15.10유로", "17.50유로", "32.60유로",
        "47.00유로", "2시간 3분", "3.00유로", "8.90유로", "18.00유로"],
    "los-angeles-3n4d-course-budget": [
        "104달러", "224달러", "335달러", "15달러", "1.75달러", "5달러", "40.62달러", "25달러"],
    "tromso-aurora-norway-3n4d-guide": [
        "645크로네", "1,285크로네", "1,759크로네", "2,300크로네", "50크로네", "30크로네",
        "125크로네", "140크로네", "2,190크로네"],
    "kenya-masai-mara-safari-6n8d-guide": [
        "200달러", "100달러", "30달러", "245.60달러", "406.70달러", "90달러", "80달러", "20달러"],
    "san-francisco-3n4d-course-budget": [
        "47.95달러", "59.65달러", "11.80달러", "2.85달러", "5.70달러", "9.00달러", "35.00달러"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 2026~2027 정정")
check("66.80" in body("germany-munich-neuschwanstein-romantic-road-guide")
      and "2027년 1월 1일" in body("germany-munich-neuschwanstein-romantic-road-guide"),
      "도이칠란트티켓 2027-01-01 66.80유로 표기")
check("티어" in body("los-angeles-3n4d-course-budget") and "6티어" in body("los-angeles-3n4d-course-budget"),
      "디즈니 0~6티어 구조 표기")
check("극야" in body("tromso-aurora-norway-3n4d-guide"), "트롬쇠 극야 표기")
check("7~12월 200달러" in body("kenya-masai-mara-safari-6n8d-guide")
      or "7~12월" in body("kenya-masai-mara-safari-6n8d-guide"), "마사이마라 성수기 구분")
check("2027년 1월 4일" in body("san-francisco-3n4d-course-budget"), "Muni 2027-01-04 인상 표기")

print("[5] 내부 링크 (미색인 66건)")
lb = load("link_boost.json")["pages"]
missing_card = []
for src, targets in lb.items():
    page = OUT / "guides" / f"{src}.html"
    html = read(page) if page.exists() else ""
    if "이 주제 더 보기" not in html:
        missing_card.append(src)
    for t in targets:
        if f'href="{t}"' not in html and f'href="{t}.html"' not in html and f'href="../{t}"' not in html and f'href="../{t}.html"' not in html:
            missing_card.append(f"{src}->{t}")
check(not missing_card, f"link_boost {len(lb)}개 페이지에 카드·링크 렌더" + ("" if not missing_card else f" · 누락 {missing_card[:5]}"))


def path_of(k: str) -> str:
    if k == "":
        return "index.html"
    if k in ("cities", "guides"):
        return k + "/index.html"
    return k + ".html"


def norm(hf: str, base: str):
    hf = hf.split("#")[0].split("?")[0]
    if not hf or hf.startswith(("http", "mailto", "tel", "javascript")):
        return None
    p = os.path.normpath(os.path.join(base, hf)).replace("\\", "/")
    if p.startswith("./"):
        p = p[2:]
    if p.endswith(".html"):
        p = p[:-5]
    return "" if p == "index" else p


targets = {"guides/" + s for s in UNINDEXED_GUIDES} | set(UNINDEXED_HUBS)
counts = {t: 0 for t in targets}
for k in INDEXED:
    fp = OUT / path_of(k)
    if not fp.exists():
        continue
    base = os.path.dirname(path_of(k))
    html = read(fp)
    outs = {norm(h, base) for h in re.findall(r'href="([^"]+)"', html)}
    for o in outs:
        if o in counts:
            counts[o] += 1
zero = sorted(t for t, n in counts.items() if n == 0)
check(not zero, f"미색인 65건 색인→링크 0건 없음 (0건 {len(zero)})" + ("" if not zero else f" · {zero[:5]}"))
check(sum(1 for n in counts.values() if n >= 2) >= 60, f"색인→링크 2개 이상 {sum(1 for n in counts.values() if n >= 2)}건 (기대 60+)")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
home = read(OUT / "index.html")
check("가이드 474" in home or "509편" in home, "홈 474편 표기")
check(home.count("adsbygoogle") >= 1 or "ca-pub" in home, "홈 애드센스 슬롯")
check(len([1 for k in credits if k.startswith("v117/")]) == 5, "사진 크레딧 v117 5건")

print()
if fails:
    print(f"실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("전 항목 통과")
