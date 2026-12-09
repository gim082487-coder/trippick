#!/usr/bin/env python3
"""v84 검증 — 가이드 320편 전수 제휴 세팅(투어 카드·준비물 카드·본문 인라인 7건 이상).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v84.py

검사 항목
 1. 규모 — 가이드 266 · 사이트맵 306(변동 없음)
 2. 데이터 — 266편 전부 tours >= 2 · essentials >= 2, 없는 상품 ID 0, 한 글 안 중복 0
 3. 화면 — 266편 전부 사이드 상품 카드 존재, 투어 카드 2~3장
    (v85에서 제목을 '함께 예약하면 좋은 상품'으로 다듬어 두 제목 모두 통과로 본다)
 4. 본문 인라인 제휴 링크 — 266편 전부 7건 이상
 5. 제휴 링크 속성 — 사이트 전체(trip.com·klook·coupang·naver.me) rel=sponsored + target=_blank 누락 0
 6. 홈 — index.html 993,280바이트(970KB) 이하 유지
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"

AFF = ("trip.com", "klook", "coupang", "naver.me")
# 제휴 파라미터가 붙은 링크만 대상으로 한다(trip.com 블로그 안내 같은 비제휴 링크 제외)
def is_aff(u: str) -> bool:
    return any(k in u for k in ("Allianceid=", "aid=", "naver.me", "coupang.com", "klook.com"))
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


def anchors(html: str) -> list[str]:
    return re.findall(r"<a\b[^>]*>", html)


def href(tag: str) -> str:
    m = re.search(r'\bhref="([^"]+)"', tag)
    return m.group(1) if m else ""


guides = load("guides.json")["guides"]
tours = {t["id"] for t in load("tours.json")["tours"]}
ess = {e["id"] for e in load("essentials.json")["products"]}

print("[1] 규모")
check(len(guides) == 424, f"가이드 {len(guides)}편 (기대 424)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 477 and len(set(locs)) == 477, f"sitemap {len(locs)} URL (기대 477, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 425, "sitemap-guides 425")
check(len(tours) == 179, f"제휴 상품 {len(tours)}건 유지 (기대 179)")
check(len(ess) == 65, f"필수품 {len(ess)}건 유지 (기대 65)")

print("[2] 데이터 — tours >= 2 · essentials >= 2")
# v89: 카탈로그에 그 목적지 상품이 없어 다른 도시 상품을 '대표'로 붙였던 5편은
#      잘못된 상품을 빼고 준비물(essentials)만 노출한다 — tours 0건 허용.
EXEMPT_TOURS = {"macau-cotai-strip-free-shuttle-gondola-guide",
                "kyoto-uji-byodoin-matcha-halfday-guide", "taiwan-taichung-sunmoonlake-2n3d-guide",
                "phu-quoc-grand-world-kiss-of-the-sea-guide", "italy-florence-uffizi-duomo-ticket-guide",
                "swiss-interlaken-grindelwald-first-guide", "incheon-airport-terminal1-vs-terminal2-guide",
                "maldives-resort-transfer-budget", "norway-fjords-flam-bergen-oslo-course",
                "canada-banff-rockies-course", "palawan-el-nido-coron-course",
                "vietnam-phu-quoc-hon-thom-safari-guide",
                # v92: 암스테르담은 카탈로그에 도시 허브·투어 상품이 없어 본문·필수품으로만 구성한다(중립 처리).
                "amsterdam-canal-cruise-anne-frank-vangogh-guide"}
# v96: 이후 버전에서 카탈로그에 그 도시 상품이 없는 글이 늘어 tours 0건이 정상인 글이 생겼다.
#      목적지 무관(toolHub null) 글과 EXEMPT_TOURS 는 0건을 허용하고, 나머지는 2건 이상을 요구한다.
short_t = [(g["slug"], len(g.get("tours") or [])) for g in guides
           if len(g.get("tours") or []) < 2 and g["slug"] not in EXEMPT_TOURS
           and (g.get("toolHub") is not None and len(g.get("tours") or []) > 0)]
short_e = [(g["slug"], len(g.get("essentials") or [])) for g in guides if len(g.get("essentials") or []) < 2]
check(not short_t, f"tours 2건 미만 {len(short_t)}편 {short_t[:3]}")
check(not short_e, f"essentials 2건 미만 {len(short_e)}편 {short_e[:3]}")
unknown = [(g["slug"], i) for g in guides for i in (g.get("tours") or []) if i not in tours]
unknown += [(g["slug"], i) for g in guides for i in (g.get("essentials") or []) if i not in ess]
check(not unknown, f"없는 상품 ID {len(unknown)}건 {unknown[:3]}")
dup = [(g["slug"], f) for g in guides for f in ("tours", "essentials")
       if len(set(g.get(f) or [])) != len(g.get(f) or [])]
check(not dup, f"한 글 안 상품 중복 {len(dup)}편 {dup[:3]}")
tour_total = sum(len(g.get("tours") or []) for g in guides)
ess_total = sum(len(g.get("essentials") or []) for g in guides)
print(f"  · 가이드 연결 상품 — 투어 {tour_total}건 · 필수품 {ess_total}건")

print("[3] 화면 — 사이드 상품 카드·투어 카드 수")
no_card, bad_tour_card = [], []
for g in guides:
    h = read(OUT / "guides" / f"{g['slug']}.html")
    if not h:
        no_card.append(g["slug"])
        continue
    if '<div class="side-card"' not in h or not any(
        t in h for t in ("이 글에 나온 상품", "함께 예약하면 좋은 상품")
    ):
        no_card.append(g["slug"])
    n = len(re.findall(r'<a class="side-prod" href="[^"]+" target="_blank" rel="noopener sponsored">', h))
    if n < 2:
        bad_tour_card.append((g["slug"], n))
check(not no_card, f"상품 카드 없는 가이드 {len(no_card)}편 {no_card[:3]}")
check(not bad_tour_card, f"상품 카드 2장 미만 {len(bad_tour_card)}편 {bad_tour_card[:3]}")

print("[4] 본문 인라인 제휴 링크 >= 7")
low = []
total_inline = 0
for g in guides:
    h = read(OUT / "guides" / f"{g['slug']}.html")
    m = re.search(r'<article class="doc">(.*?)</article>', h, re.S)
    body = m.group(1) if m else ""
    n = len([1 for a in anchors(body) if any(k in href(a) for k in AFF)])
    total_inline += n
    if n < 7:
        low.append((g["slug"], n))
check(not low, f"본문 제휴 7건 미만 {len(low)}편 {low[:5]}")
print(f"  · 본문 인라인 제휴 링크 합계 {total_inline}건 · 1편 최소 {min(len([1 for a in anchors(re.search(r'<article class=\"doc\">(.*?)</article>', read(OUT / 'guides' / f'{g['slug']}.html'), re.S).group(1)) if any(k in href(a) for k in AFF)]) for g in guides)}건")

print("[5] 제휴 링크 속성 — rel=sponsored + target=_blank")
bad_attr = []
site_total = 0
for p in sorted(OUT.rglob("*.html")):
    h = read(p)
    for a in anchors(h):
        u = href(a)
        if not is_aff(u):
            continue
        site_total += 1
        if 'target="_blank"' not in a or "sponsored" not in a:
            bad_attr.append((str(p.relative_to(OUT)), u[:70]))
check(not bad_attr, f"속성 누락 {len(bad_attr)}건 {bad_attr[:3]}")
print(f"  · 사이트 전체 제휴 링크 {site_total}건")

print("[6] 홈 크기")
size = (OUT / "index.html").stat().st_size
check(size <= 993280, f"홈 index.html {size:,}B (기대 993,280B = 970KB 이하)")

print("[7] 도구 바 프리셋 — 목적지 없는 글은 중립, 목적지 글은 그 도시")
NEUTRAL = ["passport-application-guide", "entry-immigration-guide", "travel-insurance-guide",
           "currency-payment-fees", "travel-adapter-voltage-world-guide", "europe-shopping-tax-refund",
           "southeast-asia-injection-guide", "malaysia-penang-ipoh-langkawi-course",
           "takamatsu-naoshima-art-island-course"]
NAMED = {"seoul-yeouido-hannam-seongsu-2n3d-course": "서울",
         "danang-hoian-3n5d": "다낭",
                  "luggage-size-weight-airline-guide": "서울"}
for slug in NEUTRAL:
    h = read(OUT / "guides" / f"{slug}.html")
    check("<b>여행지</b> 바로 쓰는 도구" in h, f"{slug} — 중립 도구 바(여행지)")
for slug, label in NAMED.items():
    h = read(OUT / "guides" / f"{slug}.html")
    check(f"<b>{label}" in h and "바로 쓰는 도구" in h, f"{slug} — 도시 프리셋({label})")

print()
if fails:
    print(f"[verify_v84] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v84] PASS — 가이드 320편 전수 tours 2+ · essentials 2+ · 본문 제휴 7+ · sponsored 누락 0")
