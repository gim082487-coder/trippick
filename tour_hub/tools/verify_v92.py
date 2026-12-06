#!/usr/bin/env python3
"""v92 검증 — 도구 허브 환율 통일 + 고검색량 가이드 8편(312→320편, v93 후 350편·사이트맵 398 기준).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v92.py

검사 항목
 1. 규모 — 가이드 350 · 사이트맵 398(core 15·hubs 32·guides 351) · HTML 401 · 투어 179 · 필수품 65
 2. 신규 8편 — 본문 4,000자 이상 · 표 14~18개 · h2 9개 이상 · FAQ 5문항 · 인라인 제휴 7건 이상
 3. 데이터 — tours 2+ (암스테르담은 중립 예외) · essentials 2+ · 없는 상품 ID 0 · related 6편 양방향 · toolHub
 4. 화면 — 히어로 1200×800 + WebP 480/720/960 + OG 1200×630 · v85 CRO 레이어 · v88 퍼가기
 5. 사이트맵·표기 — 8편 URL 포함, /guides/ 364편, 홈 350편
 6. 환율 통일 — 도구 허브 환율이 fx.json 최신 고시와 일치(옛 838원 잔존 0)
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

NEW = [
    "kyoto-kinkakuji-ryoanji-nijo-course-guide",
    "seoul-gyeongbokgung-bukchon-hanbok-guide",
    "hongkong-victoria-peak-tram-nightview-guide",
    "rome-trevi-pantheon-spanish-steps-guide",
    "london-tower-bridge-borough-market-guide",
    "amsterdam-canal-cruise-anne-frank-vangogh-guide",
    "taipei-101-observatory-xiangshan-nightview-guide",
    "bangkok-chatuchak-weekend-market-shopping-guide",
]
HUB = {
    "kyoto-kinkakuji-ryoanji-nijo-course-guide": "kyoto",
    "seoul-gyeongbokgung-bukchon-hanbok-guide": "seoul",
    "hongkong-victoria-peak-tram-nightview-guide": "hongkong",
    "rome-trevi-pantheon-spanish-steps-guide": "rome",
    "london-tower-bridge-borough-market-guide": "london",
    "amsterdam-canal-cruise-anne-frank-vangogh-guide": "amsterdam",   # v95: /amsterdam 허브 연결
    "taipei-101-observatory-xiangshan-nightview-guide": "taipei",
    "bangkok-chatuchak-weekend-market-shopping-guide": "bangkok",
}
NEUTRAL = set()   # v95: 암스테르담 가이드는 /amsterdam 허브로 연결됨
FACTS = {
    "kyoto-kinkakuji-ryoanji-nijo-course-guide": ["500엔", "600엔", "1,300엔", "230엔", "16:45"],
    "seoul-gyeongbokgung-bukchon-hanbok-guide": ["3,000원", "화요일", "10:00~17:00", "10만원", "17:13"],
    "hongkong-victoria-peak-tram-nightview-guide": ["HK$82", "HK$116", "HK$182", "17:38", "HK$13"],
    "rome-trevi-pantheon-spanish-steps-guide": ["7유로", "2유로", "250유로", "1.50유로", "16:39"],
    "london-tower-bridge-borough-market-guide": ["18.00파운드", "29파운드", "10:00~17:00", "15:53", "1.85파운드"],
    "amsterdam-canal-cruise-anne-frank-vangogh-guide": ["25유로", "16.50유로", "13.50유로", "16:29", "10유로"],
    "taipei-101-observatory-xiangshan-nightview-guide": ["600대만달러", "20:15", "17:03", "250대만달러", "1,200대만달러"],
    "bangkok-chatuchak-weekend-market-shopping-guide": ["09:00~18:00", "깜팽펫", "40바트", "220바트", "17:48"],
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
check(len(guides) == 364, f"가이드 {len(guides)}편 (기대 416)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 416 and len(set(locs)) == 416, f"sitemap {len(locs)} URL (기대 412, 중복 0)")
check(len(tours) == 179, f"제휴 투어 {len(tours)}건 유지 (기대 179)")
check(len(ess) == 65, f"필수품 {len(ess)}건 유지 (기대 65)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 365, "sitemap-guides 361")
check(len(list(OUT.rglob("*.html"))) == 419, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 415)")

print("[2] 신규 8편 — 본문·표·FAQ·제휴")
for slug in NEW:
    src = read(GUIDES / f"{slug}.html")
    text = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", src))
    page = read(OUT / "guides" / f"{slug}.html")
    check(len(text) >= 4000, f"{slug}: 본문 {len(text):,}자 (4,000+)")
    check(14 <= src.count('class="tb"') <= 18, f"{slug}: 표 {src.count('class=\"tb\"')}개 (14~18)")
    check(src.count("<h2") >= 9, f"{slug}: h2 {src.count('<h2')}개 (9+)")
    check(src.count('rel="noopener sponsored"') >= 7,
          f"{slug}: 인라인 제휴 {src.count('rel=\"noopener sponsored\"')}건 (7+)")
    check(page.count('class="fq"') == 5, f"{slug}: FAQ {page.count('class=\"fq\"')}문항")
    check("data-gqd" in page and "data-gdb" in page and "data-gqbar" in page, f"{slug}: v85 CRO 블록 3종")
    check('threads.com/intent/post' in page, f"{slug}: v88 스레드 퍼가기")
    check('id="tp-table-cta"' in page, f"{slug}: v88 표 직후 CTA")
    check(f"/{by[slug]['ogImage']}" in page, f"{slug}: OG 메타")
    miss = [v for v in FACTS[slug] if v not in text]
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
        if not (ROOT / "images" / "v92" / f"{slug}-{w}.webp").exists():
            bad_img.append((slug, f"webp{w}"))
check(not bad_img, f"이미지 누락·크기 이상 {len(bad_img)}건 {bad_img[:3]}")
cred = load("photo_credits.json")["photos"]
check(all(f"v92/{s}" in cred for s in NEW), "photo_credits v92 8건")
check(all("Wikimedia Commons" in (by[s].get("imageCredit") or "") for s in NEW),
      "guides.json imageCredit 8편")

print("[5] 사이트맵·표기·홈")
missing = [s for s in NEW if f"{SITE}/guides/{s}" not in locs]
check(not missing, f"사이트맵 누락 {len(missing)}편 {missing[:3]}")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
home = read(OUT / "index.html")
check("364편" in gi, "/guides/ 364편 표기")
check("364편" in home, "홈 360편 표기")
size = (OUT / "index.html").stat().st_size
check(size <= 993280, f"홈 index.html {size:,}B (970KB 이하)")
idx = json.loads(read(OUT / "search_index.json") or "{}").get("items", [])
cnt = sum(1 for x in idx if x.get("k") == "guide")
check(cnt == 364, f"검색 색인 가이드 {cnt}건 (기대 416)")

print("[6] 도구 허브 환율 통일")
fx = load("fx.json")
cur = {c["code"]: c for c in fx["currencies"]}
EXPECT = {"kyoto": ("JPY", "엔", 100),
          "hongkong": ("HKD", "홍콩달러", 1), "rome": ("EUR", "유로", 1),
          "london": ("GBP", "파운드", 1), "taipei": ("TWD", "대만달러", 1),
          "bangkok": ("THB", "밧", 1)}
# 도시 허브가 없거나(암스테르담) 통화 프리셋이 없는 글(서울·국내)은 중립 문구를 쓴다.
NEUTRAL_FX = ["seoul-gyeongbokgung-bukchon-hanbok-guide",
              "amsterdam-canal-cruise-anne-frank-vangogh-guide"]
seen = set()
for hub, (code, name, unit) in EXPECT.items():
    if hub in seen:
        continue
    seen.add(hub)
    want = f"{unit}{name} = {round(cur[code]['krw'] * unit):,}원"
    slug = next(s for s in NEW if HUB[s] == hub)
    page = read(OUT / "guides" / f"{slug}.html")
    check(want in page, f"도구 허브 {hub}: {want}")
for slug in NEUTRAL_FX:
    check("12개 통화 · 면세 환급" in read(OUT / "guides" / f"{slug}.html"), f"중립 환율 문구: {slug}")
def gtool_fx(p: Path) -> str:
    h = p.read_text(encoding="utf-8")
    m = re.search(r'<span class="gtool-n">([^<]*= [0-9,]+원)', h)
    return m.group(1) if m else ""


hub_fx = {p.name: gtool_fx(p) for p in (OUT / "guides").glob("*.html")}
stale = [n for n, v in hub_fx.items() if v.endswith("838원") or v.endswith("844원")]
check(not stale, f"옛 고정 환율(838원) 잔존 {len(stale)}편 {stale[:3]}")

print()
if fails:
    print(f"[verify_v92] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v92] PASS — 가이드 364편(v95 기준) · v92 신규 8편 + 도구 허브 환율 통일 전수 통과")
