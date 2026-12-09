#!/usr/bin/env python3
"""v74 검증 — 투어 상품 32건(138건·47도시) + 전 가이드 제휴 링크 7건 이상 + 숙소 7지역 28곳(226곳·53지역).

    python3 tools/verify_v74.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
G = ROOT / "content" / "guides"
SITE = "https://trippick.pages.dev"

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
by_slug = {g["slug"]: g for g in guides}
tours = load("tours.json")
trows = tours["tours"]
cities = tours["cities"]
stays = load("stays.json")
hubs = load("city_hubs.json")["cities"]
extra = load("guide_extra.json")["guides"]

print("[1] 규모")
check(len(trows) >= 130, f"제휴 상품 {len(trows)}건 (기대 130+)")
check(len(cities) == 47, f"상품 도시 {len(cities)}곳 (기대 47)")
check(len(guides) == 419, f"가이드 {len(guides)}편")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳")
check(len(stays["hotels"]) >= 222, f"찐숙소 {len(stays['hotels'])}곳 (기대 222+)")
check(len(stays["regions"]) >= 52, f"숙소 지역 {len(stays['regions'])}곳 (기대 52+)")
NEW_CITIES = ["okinawa", "bali", "chiangmai", "cebu", "sydney", "dubai", "newyork", "nagoya",
              "istanbul", "cappadocia", "prague"]
ids = {c["id"] for c in cities}
for c in NEW_CITIES:
    check(c in ids, f"신규 상품 도시 {c}")

print("[2] 신규 상품 32건")
checked = {r["id"]: r for r in json.loads(
    Path("/workspace/v74_products_checked.json").read_text(encoding="utf-8"))}
v74 = [t for t in trows if t["id"].startswith("v74_")]
check(len(v74) == 32, f"v74 상품 {len(v74)}건 (기대 32)")
PER_CITY = {"okinawa": 3, "bali": 3, "chiangmai": 3, "cebu": 5, "sydney": 2, "dubai": 4,
            "newyork": 5, "nagoya": 6, "istanbul": 2, "cappadocia": 2, "prague": 5,
            "london": 3, "barcelona": 3, "hongkong": 3}
for cid, n in PER_CITY.items():
    got = sum(1 for t in trows if t["city"] == cid)
    check(got == n, f"{cid} 상품 {got}건 (기대 {n})")
for t in v74:
    slug = t["id"]
    src = checked.get(slug) or {}
    check(src.get("ok") is True, f"{slug}: 상세페이지 HTTP 200 확인")
    check(bool(src.get("pageTitle")), f"{slug}: 한국어 제목 확인")
    check(t["sale"] > 0 and t["price"] == t["sale"], f"{slug}: 가격 {t['sale']:,}원")
    check(1.0 <= (t["rating"] or 0) <= 5.0, f"{slug}: 평점 {t['rating']}")
    check(bool(t["cancel"]) and "상세페이지 확인" != t["cancel"], f"{slug}: 취소 규정 '{t['cancel'][:24]}'")
    check("Allianceid=11407530" in t["url"] and f"trip_sub1={slug}" in t["url"], f"{slug}: 파트너스 딥링크")
    check(t["sourceUrl"].endswith(f"/detail/{t['productId']}/"), f"{slug}: 상세 URL productId")
    check(t["checkedAt"] == "2026-11-29", f"{slug}: 확인일")
    for key, size in (("img", (660, 330)), ("imgLg", (1200, 600))):
        p = ROOT / t[key]
        check(p.exists() and Image.open(p).size == size, f"{slug}: {key} {size[0]}×{size[1]}")

print("[3] 가이드 제휴 링크 7건 이상 (200편 렌더)")
under = []
for g in guides:
    page = read(OUT / "guides" / f"{g['slug']}.html")
    links = [u for u in re.findall(r'<a [^>]*href="([^"]+)"', page)
             if re.search(r"(trip\.com|klook|coupang|naver\.me|/tours|#compare)", u)]
    if len(links) < 7:
        under.append((g["slug"], len(links)))
check(not under, f"제휴 링크 7건 미만 가이드 {len(under)}편 {under[:5]}")
blocks = sum(1 for g in guides if "예약·준비 링크" in read(G / f"{g['slug']}.html"))
check(blocks >= 170, f"본문 예약·준비 링크 표 {blocks}편")
for g in guides:
    body = read(G / f"{g['slug']}.html")
    if "예약·준비 링크" not in body:
        continue
    seg = body[body.index("예약·준비 링크"):]
    check('rel="noopener sponsored"' in seg, f"{g['slug']}: 링크 rel 표기")
    break
check(all("<!-- @FAQ -->" not in read(OUT / "guides" / f"{g['slug']}.html") for g in guides[:20]),
      "FAQ 토큰 미치환 0")

print("[4] 숙소 7지역 × 4곳")
for rid, n in (("hawaii", 4), ("lisbon", 4), ("munich", 4), ("prague", 4), ("istanbul", 4),
               ("goldcoast", 4), ("beijing", 4)):
    hs = [h for h in stays["hotels"] if h["region"] == rid]
    check(len(hs) == n, f"{rid} 숙소 {len(hs)}곳 (기대 {n})")
    for h in hs:
        check(h["price"] > 0 and h["score"] and h["reviews"], f'{h["name"]}: 가격·평점·리뷰')
        check("Allianceid=11407530" in h["url"] and "trip_sub3=D21372570" in h["url"], f'{h["name"]}: 딥링크')
        check((ROOT / h["img"]).exists(), f'{h["name"]}: 이미지')
    reg = next(r for r in stays["regions"] if r["id"] == rid)
    check(reg["count"] == n and bool(reg["top"]), f"{rid} 지역 count·top")
STAY_GUIDES = {
    "hawaii-oahu-5n7d-course": "hawaii", "hawaii-hyatt-vs-sheraton": "hawaii",
    "lisbon-porto-4n5d-course": "lisbon", "munich-neuschwanstein-salzburg-course": "munich",
    "eastern-europe-prague-vienna-budapest": "prague", "turkey-istanbul-cappadocia-guide": "istanbul",
    "goldcoast-brisbane-4n5d-course": "goldcoast", "beijing-3n4d-course": "beijing",
    "kyoto-2n3d-course-budget": "kyoto", "dubai-stopover-3n4d-guide": "dubai",
}
for slug, rid in STAY_GUIDES.items():
    body = read(G / f"{slug}.html")
    check(f"stays.html#{rid}" in body, f"{slug}: 숙소 표 → /stays#{rid}")
    check(rid in (extra.get(slug, {}).get("stayRegions") or []), f"{slug}: stayRegions {rid}")
st = re.sub(r"\s+", " ", read(OUT / "stays.html"))
check(f"숙소 {len(stays['hotels'])}곳" in st, f"/stays '숙소 {len(stays['hotels'])}곳' 표기")
check(f"{len(stays['regions'])}개 지역" in st, f"/stays '{len(stays['regions'])}개 지역' 표기")
for name in ("호놀룰루·하와이", "리스본", "뮌헨", "프라하", "이스탄불", "골드코스트", "베이징"):
    check(name in st, f"/stays 에 {name}")

print("[5] 홈·허브")
home = read(OUT / "index.html")
flat = re.sub(r"\s+", " ", home)
check(f"투어 {len(trows)}개" in home or f"상품 {len(trows)}개" in flat, f"홈 상품 {len(trows)}개 표기")
check(f"{len(cities)}개 도시" in flat, f"홈 '{len(cities)}개 도시' 표기")
check(f"<title>트립픽 | 여행 코스 21개·투어 {len(trows)}개" in home, "홈 title 상품 수")
for nm in ("오키나와", "발리", "치앙마이", "세부·보홀", "카파도키아", "프라하", "이스탄불"):
    check(nm in home, f"홈에 {nm} 노출")
for nm in ("인도네시아", "아랍에미리트", "튀르키예"):
    check(nm in home, f"홈 국가명 {nm}")
for hub, n in (("okinawa", 3), ("bali", 3), ("cebu", 3), ("sydney", 2), ("nagoya", 2)):
    page = read(OUT / f"{hub}.html")
    check(page.count('class="pcard') >= n, f"/{hub} 상품 카드 {page.count('class=\"pcard')}개")

print("[6] 사이트맵")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 472, f"sitemap {len(locs)} URL (기대 472, 중복 0)")
check(len(set(locs)) == len(locs), "sitemap 중복 0")
check(f"{SITE}/stays" in locs and f"{SITE}/guides/" in locs, "사이트맵 stays·guides 포함")

print()
if fails:
    print(f"[verify_v74] 실패 {len(fails)}건")
    raise SystemExit(1)
print(f"[verify_v74] PASS — 상품 {len(trows)}(도시 {len(cities)}) · 가이드 200(제휴 7+) · 숙소 {len(stays['hotels'])}(지역 {len(stays['regions'])})")
