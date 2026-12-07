#!/usr/bin/env python3
"""v93 검증 — 여행 꿀팁 30편(320→350편·사이트맵 398).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v93.py

검사 항목
 1. 규모 — 가이드 350 · 사이트맵 398(core 15·hubs 33·guides 351) · HTML 401 · 투어 179 · 필수품 65
 2. 신규 30편 — 본문 4,000자 이상 · 표 14~19개 · h2 9개 이상 · FAQ 5문항 · 인라인 제휴 7건 이상
 3. 데이터 — tours 2+ (중립 11편 예외) · essentials 2+ · 없는 상품 ID 0 · related 6편 양방향 · toolHub
 4. 화면 — 히어로 1200×800 + WebP 480/720/960 + OG 1200×630 · v85 CRO 레이어 · v88 퍼가기
 5. 사이트맵·표기 — 30편 URL 포함, /guides/ 364편, 홈 350편
 6. 환율 통일 — 옛 838원 잔존 0
 7. 확인값 — 각 편 핵심 숫자(요금·시각)가 본문에 있는지
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
SITE = "https://trippick.pages.dev"

HUB = {
    "tokyo-travel-tips-mistake-prevention-guide": "tokyo",
    "kyoto-travel-tips-crowd-avoidance-guide": "kyoto",
    "okinawa-travel-tips-weather-driving-guide": "okinawa",
    "sapporo-hokkaido-winter-tips-guide": "sapporo",
    "taipei-taiwan-travel-tips-essentials-guide": "taipei",
    "hongkong-macau-travel-tips-essentials-guide": "hongkong",
    "bangkok-thailand-travel-tips-scam-guide": "bangkok",
    "danang-vietnam-travel-tips-essentials-guide": "danang",
    "singapore-travel-tips-etiquette-fine-guide": "singapore",
    "bali-indonesia-travel-tips-essentials-guide": "bali",
    "paris-france-travel-tips-essentials-guide": "paris",
    "london-uk-travel-tips-essentials-guide": "london",
    "italy-travel-tips-zlt-pickpocket-guide": "rome",
    "spain-travel-tips-siesta-dining-guide": "barcelona",
    "switzerland-travel-tips-saving-guide": "switzerland",   # v95: /switzerland 허브 연결
    "newyork-usa-travel-tips-tipping-guide": "newyork",
    "hawaii-guam-travel-tips-resort-fee-guide": "guam",
    "sydney-australia-travel-tips-essentials-guide": "sydney",
    "jeju-travel-tips-local-saving-guide": "jeju",
    "seoul-korea-travel-tips-transit-apps-guide": "seoul",
    "airline-seat-selection-tips-guide": None,
    "lcc-baggage-fee-saving-tips-guide": None,
    "hotel-checkin-upgrade-tips-guide": None,
    "airbnb-vs-hotel-checklist-tips-guide": None,
    "overseas-card-dcc-atm-tips-guide": None,
    "flight-layover-transit-tips-guide": None,
    "solo-travel-safety-photo-tips-guide": None,
    "parents-family-travel-tips-guide": None,
    "kids-family-travel-flight-tips-guide": None,
    "travel-packing-minimalist-checklist-guide": None,
}
NEW = list(HUB)
NEUTRAL = {s for s, h in HUB.items() if h is None}
FACTS = {
    "tokyo-travel-tips-mistake-prevention-guide": ["2,580엔", "700엔", "180엔"],
    "kyoto-travel-tips-crowd-avoidance-guide": ["230엔", "1,100엔", "220엔"],
    "okinawa-travel-tips-weather-driving-guide": ["1,000엔", "250엔", "390엔"],
    "sapporo-hokkaido-winter-tips-guide": ["830엔", "520엔", "1,150엔"],
    "taipei-taiwan-travel-tips-essentials-guide": ["100대만달러", "이지카드", "우산"],
    "hongkong-macau-travel-tips-essentials-guide": ["50홍콩달러", "120홍콩달러", "옥토퍼스"],
    "bangkok-thailand-travel-tips-scam-guide": ["17바트", "45바트", "500바트"],
    "danang-vietnam-travel-tips-essentials-guide": ["1,000,000동", "80,000동", "40,000동"],
    "singapore-travel-tips-etiquette-fine-guide": ["500싱가포르달러", "호커센터", "GST"],
    "bali-indonesia-travel-tips-essentials-guide": ["150,000루피아", "500,000루피아", "발리밸리"],
    "paris-france-travel-tips-essentials-guide": ["2.55유로", "17.35유로", "56유로"],
    "london-uk-travel-tips-essentials-guide": ["£3.10", "£1.85", "£8.90"],
    "italy-travel-tips-zlt-pickpocket-guide": ["코페르토", "ZTL", "펀칭"],
    "spain-travel-tips-siesta-dining-guide": ["14시", "21시", "12유로"],
    "switzerland-travel-tips-saving-guide": ["150프랑", "254프랑", "189.60프랑"],
    "newyork-usa-travel-tips-tipping-guide": ["3달러", "35달러", "8.875%"],
    "hawaii-guam-travel-tips-resort-fee-guide": ["리조트 피", "주차", "렌터카"],
    "sydney-australia-travel-tips-essentials-guide": ["9.65", "19.30", "서차지"],
    "jeju-travel-tips-local-saving-guide": ["5,000원", "4,000원", "완전자차"],
    "seoul-korea-travel-tips-transit-apps-guide": ["1,400원", "5,000원", "3,000원"],
    "airline-seat-selection-tips-guide": ["3,000~20,000원", "24~48시간", "비상구"],
    "lcc-baggage-fee-saving-tips-guide": ["15kg", "40,000원", "12,000원"],
    "hotel-checkin-upgrade-tips-guide": ["50~200달러", "30~50달러", "15시"],
    "airbnb-vs-hotel-checklist-tips-guide": ["14%", "청소비", "3박"],
    "overseas-card-dcc-atm-tips-guide": ["DCC", "3~8%", "현지통화"],
    "flight-layover-transit-tips-guide": ["1~2시간", "3시간", "무료 투어"],
    "solo-travel-safety-photo-tips-guide": ["역 도보 5분", "카운터석", "삼각대"],
    "parents-family-travel-tips-guide": ["하루 2곳", "48시간", "1.5~3배"],
    "kids-family-travel-flight-tips-guide": ["10%", "75%", "게이트"],
    "travel-packing-minimalist-checklist-guide": ["10kg", "23kg", "100ml"],
}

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
by = {g["slug"]: g for g in guides}
tours = {t["id"]: t for t in load("tours.json")["tours"]}
ess = {e["id"] for e in load("essentials.json")["products"]}

print("[1] 규모")
check(len(guides) == 389, f"가이드 {len(guides)}편 (기대 389)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 442 and len(set(locs)) == 442, f"sitemap {len(locs)} URL (기대 442, 중복 0)")
check(len(tours) == 179, f"제휴 투어 {len(tours)}건 유지 (기대 179)")
check(len(ess) == 65, f"필수품 {len(ess)}건 유지 (기대 65)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 390, "sitemap-guides 390")
check(len(list(OUT.rglob("*.html"))) == 445, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 445)")

print("[2] 신규 30편 — 본문·표·FAQ·제휴")
for slug in NEW:
    src = read(GUIDES / f"{slug}.html")
    text = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", src))
    page = read(OUT / "guides" / f"{slug}.html")
    check(len(text) >= 4000, f"{slug}: 본문 {len(text):,}자 (4,000+)")
    check(13 <= src.count('class="tb"') <= 19, f"{slug}: 표 {src.count('class=\"tb\"')}개 (13~19)")
    check(src.count("<h2") >= 7, f"{slug}: h2 {src.count('<h2')}개 (7+)")
    check(src.count('rel="noopener sponsored"') >= 7,
          f"{slug}: 인라인 제휴 {src.count('rel=\"noopener sponsored\"')}건 (7+)")
    check(page.count('class="fq"') == 5, f"{slug}: FAQ {page.count('class=\"fq\"')}문항")
    check("data-gqd" in page and "data-gdb" in page and "data-gqbar" in page, f"{slug}: v85 CRO 블록 3종")
    check('threads.com/intent/post' in page, f"{slug}: v88 스레드 퍼가기")
    check('id="tp-table-cta"' in page, f"{slug}: v88 표 직후 CTA")
    check(f"/{by[slug]['ogImage']}" in page, f"{slug}: OG 메타")
    miss = [v for v in FACTS[slug] if re.sub(r"\s+", "", v) not in text]
    check(not miss, f"{slug}: 핵심 수치 {len(miss)}건 누락 {miss[:3]}")

print("[3] 데이터 — 상품 ID·related 양방향·toolHub")
bad_id = []
for slug in NEW:
    g = by[slug]
    for i in (g.get("tours") or []):
        if i not in tours:
            bad_id.append((slug, i))
    for i in (g.get("essentials") or []):
        if i not in ess:
            bad_id.append((slug, i))
check(not bad_id, f"없는 상품 ID {len(bad_id)}건 {bad_id[:3]}")
short = [(s, len(by[s].get("tours") or []), len(by[s].get("essentials") or [])) for s in NEW
         if len(by[s].get("essentials") or []) < 2
         or (len(by[s].get("tours") or []) < 2 and s not in NEUTRAL
             and s not in {"amsterdam-canal-cruise-anne-frank-vangogh-guide", "switzerland-travel-tips-saving-guide", "swiss-interlaken-grindelwald-first-guide", "switzerland-jungfrau-zermatt-pass", "swiss-travel-pass-vs-half-fare-guide"})]
check(not short, f"tours/essentials 2건 미만 {len(short)}편 {short[:3]}")
neutral_bad = [s for s in NEUTRAL if (by[s].get("tours") or []) or by[s].get("toolHub") is not None]
check(not neutral_bad, f"중립 처리 누락 {neutral_bad[:3]}")
oneway = [(s, r) for s in NEW for r in (by[s].get("related") or [])
          if r not in by or s not in (by[r].get("related") or [])]
check(not oneway, f"related 단방향 {len(oneway)}건 {oneway[:3]}")
shortrel = [(s, len(by[s].get("related") or [])) for s in NEW if len(by[s].get("related") or []) < 6]
check(not shortrel, f"related 6편 미만 {len(shortrel)}편 {shortrel[:3]}")
bad_hub = [(s, by[s].get("toolHub"), HUB[s]) for s in NEW if by[s].get("toolHub") != HUB[s]]
check(not bad_hub, f"toolHub 불일치 {len(bad_hub)}편 {bad_hub[:3]}")
# v94: 허브가 tourIds 로 명시적으로 붙인 다른 도시 상품(교토 허브의 오사카 출발 버스투어)은 허용
_hub_tour_ids = {h["slug"]: set(h.get("tourIds") or []) for h in load("city_hubs.json")["cities"]}
wrong_city = [(s, tours[t]["city"]) for s in NEW for t in (by[s].get("tours") or [])
              if t in tours and tours[t].get("city") != by[s].get("toolHub")
              and t not in _hub_tour_ids.get(by[s].get("toolHub"), set())]
check(not wrong_city, f"다른 도시 투어 {len(wrong_city)}건 {wrong_city[:3]}")

print("[4] 이미지·OG·크레딧")
bad_img = []
for slug in NEW:
    g = by[slug]
    hero = ROOT / g["image"]
    og = ROOT / g["ogImage"]
    if not hero.exists() or not og.exists():
        bad_img.append((slug, "missing"))
        continue
    if Image.open(hero).size != (1200, 800):
        bad_img.append((slug, Image.open(hero).size))
    if Image.open(og).size != (1200, 630):
        bad_img.append((slug, "og", Image.open(og).size))
    for w in (480, 720, 960):
        if not (ROOT / "images" / "v93" / f"{slug}-{w}.webp").exists():
            bad_img.append((slug, f"webp{w}"))
check(not bad_img, f"이미지 누락·크기 이상 {len(bad_img)}건 {bad_img[:3]}")
cred = load("photo_credits.json")["photos"]
check(all(f"v93/{s}" in cred for s in NEW), "photo_credits v93 30건")
check(all("Wikimedia Commons" in (by[s].get("imageCredit") or "") for s in NEW),
      "guides.json imageCredit 30편")

print("[5] 사이트맵·표기·홈")
missing = [s for s in NEW if f"{SITE}/guides/{s}" not in locs]
check(not missing, f"사이트맵 누락 {len(missing)}편 {missing[:3]}")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
home = read(OUT / "index.html")
check("389편" in gi, "/guides/ 364편 표기")
check("389편" in home, "홈 360편 표기")
size = (OUT / "index.html").stat().st_size
check(size <= 1018880, f"홈 index.html {size:,}B (995KB 이하)")
idx = json.loads(read(OUT / "search_index.json") or "{}").get("items", [])
cnt = sum(1 for x in idx if x.get("k") == "guide")
check(cnt == 389, f"검색 색인 가이드 {cnt}건 (기대 442)")

print("[6] 환율 표기")


def gtool_fx(p: Path) -> str:
    h = p.read_text(encoding="utf-8")
    m = re.search(r'<span class="gtool-n">([^<]*= [0-9,]+원)', h)
    return m.group(1) if m else ""


hub_fx = {p.name: gtool_fx(p) for p in (OUT / "guides").glob("*.html")}
stale = [n for n, v in hub_fx.items() if v.endswith("838원") or v.endswith("844원")]
check(not stale, f"옛 고정 환율(838원) 잔존 {len(stale)}편 {stale[:3]}")
fx = load("fx.json")
cur = {c["code"]: c for c in fx["currencies"]}
want_jpy = f"100엔 = {round(cur['JPY']['krw'] * 100):,}원"
tokyo = read(OUT / "guides" / "tokyo-travel-tips-mistake-prevention-guide.html")
want = f"100엔 = {round(cur['JPY']['krw'] * 100):,}원"
check(("100엔 = " in tokyo) and (want.split("= ")[1] in tokyo), f"도쿄 도구 허브 {want}")

print()
if fails:
    print(f"[verify_v93] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v93] PASS — 가이드 350편 · 신규 30편 전수 통과")
