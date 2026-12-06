#!/usr/bin/env python3
"""v85 검증 — 가이드 320편 구매 전환(CRO) 레이어.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v85.py

검사 항목
 1. 규모 — 가이드 266 · 사이트맵 306 · 투어 179 · 필수품 65(변동 없음)
 2. 266편 전부 상단 퀵딜(data-gqd·a.qd 2장 이상) + 하단 딜박스(data-gdb) + 모바일 바(data-gqbar)
 3. 퀵딜 카드 — 가격 표기·행동 버튼 문구·target=_blank rel=sponsored / noopener
 4. 정가·할인가가 다른 상품은 취소선(pr-was) + 할인율(pr-off) 표기
 5. 사이드 카드 — '함께 예약하면 좋은 상품' 제목 + 행마다 '최저가/예약' CTA(sp-cta)
 6. 본문 인라인 제휴 링크 강조 CSS(.doc … a[rel~="sponsored"]) — 밑줄·화살표
 7. 하단 CTA 밴드(pg-cta)에 제휴 직링크 + 쿠폰 버튼
 8. 제휴 링크 속성 — 사이트 전체 rel=sponsored + target=_blank 누락 0
 9. 가이드에만 적용 — 도시 허브·홈에는 gqd/gqbar 없음, gqbar id 중복 1
10. 내부 메모(caution·pitch) 누출 0 · 홈 index.html 970KB 이하
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"

AFF = ("trip.com", "klook", "coupang", "naver.me")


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
tours = {t["id"]: t for t in load("tours.json")["tours"]}
ess = {e["id"]: e for e in load("essentials.json")["products"]}

print("[1] 규모")
check(len(guides) == 374, f"가이드 {len(guides)}편 (기대 374)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 426 and len(set(locs)) == 426, f"sitemap {len(locs)} URL (기대 426, 중복 0)")
check(len(tours) == 179, f"제휴 투어 {len(tours)}건 유지 (기대 179)")
check(len(ess) == 65, f"필수품 {len(ess)}건 유지 (기대 65)")

CTA_WORDS = ("할인가 확인하고 예약", "특가·잔여석 보기", "쿠팡 최저가 보기", "최저가 확인하기")

print("[2] 266편 전부 — 상단 퀵딜 · 하단 딜박스 · 모바일 바")
no_qd, no_box, no_bar, bad_count = [], [], [], []
for g in guides:
    h = read(OUT / "guides" / f"{g['slug']}.html")
    if "data-gqd" not in h:
        no_qd.append(g["slug"])
    if "data-gdb" not in h:
        no_box.append(g["slug"])
    if "data-gqbar" not in h:
        no_bar.append(g["slug"])
    n = len(re.findall(r'<a class="qd" href="[^"]+"[^>]*target="_blank" rel="noopener sponsored">', h))
    if n < 2:
        bad_count.append((g["slug"], n))
check(not no_qd, f"퀵딜 스트립 없는 가이드 {len(no_qd)}편 {no_qd[:3]}")
check(not no_box, f"하단 딜박스 없는 가이드 {len(no_box)}편 {no_box[:3]}")
check(not no_bar, f"모바일 퀵바 없는 가이드 {len(no_bar)}편 {no_bar[:3]}")
check(not bad_count, f"퀵딜 카드 2장 미만 {len(bad_count)}편 {bad_count[:3]}")

print("[3] 퀵딜 카드 — 가격·행동 문구·제휴 속성")
bad_price, bad_word, bad_attr = [], [], []
for g in guides:
    h = read(OUT / "guides" / f"{g['slug']}.html")
    m = re.search(r'<section class="gqd".*?</section>', h, re.S)
    if not m:
        continue
    sec = m.group(0)
    cards = re.findall(r'<a class="qd".*?</a>', sec, re.S)
    for c in cards:
        if 'class="pr-now"' not in c:
            bad_price.append(g["slug"])
        if not any(w in c for w in CTA_WORDS):
            bad_word.append(g["slug"])
        if 'target="_blank"' not in c.split(">", 1)[0] or "sponsored" not in c.split(">", 1)[0]:
            bad_attr.append(g["slug"])
check(not bad_price, f"퀵딜 카드 가격 표기 누락 {len(bad_price)}편 {bad_price[:3]}")
check(not bad_word, f"퀵딜 카드 행동 문구 누락 {len(bad_word)}편 {bad_word[:3]}")
check(not bad_attr, f"퀵딜 카드 sponsored/_blank 누락 {len(bad_attr)}편 {bad_attr[:3]}")

print("[4] 정가≠할인가 상품 — 취소선 + 할인율")
missing_off = []
n_disc = 0
for g in guides:
    # 화면에 실제로 노출되는 상품(사이드 카드 3건)만 대상으로 본다
    shown = [tours[p] for p in (g.get("tours") or [])[:3] if p in tours]
    need = [t for t in shown if (t.get("price") or 0) > (t.get("sale") or 0)]
    if not need:
        continue
    n_disc += 1
    h = read(OUT / "guides" / f"{g['slug']}.html")
    if 'class="pr-was"' not in h or 'class="pr-off"' not in h:
        missing_off.append(g["slug"])
check(not missing_off, f"할인 상품 글 {n_disc}편 중 취소선·할인율 누락 {len(missing_off)}편 {missing_off[:3]}")

print("[5] 사이드 카드 — 제목·CTA")
bad_head, bad_cta = [], []
for g in guides:
    h = read(OUT / "guides" / f"{g['slug']}.html")
    if "함께 예약하면 좋은 상품" not in h:
        bad_head.append(g["slug"])
    m = re.search(r'<div class="side-card" data-side-deals>(.*?)</div>', h, re.S)
    seg = m.group(1) if m else ""
    n_prod = len(re.findall(r'<a class="side-prod"', seg))
    n_cta = len(re.findall(r'<span class="sp-cta">', seg))
    if n_prod < 2 or n_cta < n_prod:
        bad_cta.append((g["slug"], n_prod, n_cta))
check(not bad_head, f"'함께 예약하면 좋은 상품' 제목 누락 {len(bad_head)}편 {bad_head[:3]}")
check(not bad_cta, f"사이드 상품 CTA 누락 {len(bad_cta)}편 {bad_cta[:3]}")

print("[6] 인라인 제휴 링크 강조 CSS")
css = read(OUT / "assets" / "site.css")
check('a[rel~="sponsored"]' in css and 'content:"↗"' in css.replace(" ", ""),
      "본문 인라인 제휴 링크 하이라이트·화살표 규칙 존재")
check(".doc :is(p, li, td, th, dd) a[rel~=\"sponsored\"]" in css, "본문 문단·표 셀 한정 규칙 존재")

print("[7] 하단 CTA 밴드 — 제휴 직링크·쿠폰 버튼")
bad_band = []
DESTLESS = {"macau-cotai-strip-free-shuttle-gondola-guide",
            "phu-quoc-grand-world-kiss-of-the-sea-guide", "incheon-airport-terminal1-vs-terminal2-guide",
            "passport-application-guide", "entry-immigration-guide", "travel-insurance-guide",
            "currency-payment-fees", "travel-adapter-voltage-world-guide",
            "europe-shopping-tax-refund", "southeast-asia-injection-guide"}
for g in guides:
    h = read(OUT / "guides" / f"{g['slug']}.html")
    m = re.search(r'<div class="pg-cta">.*?<div class="btns">(.*?)</div>', h, re.S)
    seg = m.group(1) if m else ""
    has_cpn = 'class="cpn"' in seg
    has_aff = any(is_aff(href(a)) for a in anchors(seg))
    destless = (("toolHub" in g and g["toolHub"] is None) or g["slug"] in DESTLESS)
    need_aff = (not destless) and bool(g.get("tours"))
    if not has_cpn or (need_aff and not has_aff):
        bad_band.append(g["slug"])
check(not bad_band, f"Cta 밴드에 쿠폰/제휴 버튼 누락 {len(bad_band)}편 {bad_band[:3]}")

print("[8] 제휴 링크 속성 — 사이트 전체 rel=sponsored + target=_blank")
bad = []
site_total = 0
for p in sorted(OUT.rglob("*.html")):
    h = read(p)
    for a in anchors(h):
        u = href(a)
        if not is_aff(u):
            continue
        site_total += 1
        if 'target="_blank"' not in a or "sponsored" not in a:
            bad.append((str(p.relative_to(OUT)), u[:70]))
check(not bad, f"속성 누락 {len(bad)}건 {bad[:3]}")
print(f"  · 사이트 전체 제휴 링크 {site_total}건")

print("[9] 가이드에만 적용 · gqbar 유일")
leak = []
for name in ("index.html", "stays.html", "coupons.html", "cities/index.html", "osaka.html"):
    h = read(OUT / name)
    if not h:
        continue
    if "data-gqd" in h or "data-gqbar" in h or "data-gdb" in h:
        leak.append(name)
check(not leak, f"가이드 외 페이지에 CRO 블록 {len(leak)}건 {leak[:3]}")
dupe = [g["slug"] for g in guides if read(OUT / "guides" / f"{g['slug']}.html").count('id="gqbar"') != 1]
check(not dupe, f"gqbar id 개수 이상 {len(dupe)}편 {dupe[:3]}")
bar_js = sum(1 for g in guides if 'assets/tp-v85.js' in read(OUT / "guides" / f"{g['slug']}.html"))
check(bar_js == 374, f"tp-v85.js 로드 {bar_js}편 (기대 374)")

print("[10] 내부 메모 누출 0 · 홈 크기")
INTERNAL = ("쇼핑 커넥트 최고 요율", "노출 위치 조정", "리스크를 감안", "검색 카드 표기")
leaked = []
for g in guides:
    h = read(OUT / "guides" / f"{g['slug']}.html")
    for pat in INTERNAL:
        if pat in h:
            leaked.append((g["slug"], pat))
check(not leaked, f"내부 메모 문구 누출 {len(leaked)}건 {leaked[:2]}")
size = (OUT / "index.html").stat().st_size
check(size <= 993280, f"홈 index.html {size:,}B (기대 993,280B = 970KB 이하)")

print()
if fails:
    print(f"[verify_v85] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v85] PASS — 가이드 320편 상단 퀵딜·하단 딜박스·모바일 바·사이드 CTA·하단 밴드 전수 적용")
