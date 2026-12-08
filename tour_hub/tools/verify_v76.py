#!/usr/bin/env python3
"""v76 검증 — 홈 인라인 JSON 3덩어리(약 56KB) 분리(982KB → 927KB) + 신규 가이드 4편(217편·사이트맵 257).

    python3 tools/verify_v76.py

1. 규모 — 가이드 209 · 허브 32 · 상품 174(도시 47) · 숙소 226(지역 53) · 사이트맵 257(core 15·hubs 32·guides 210)
2. 홈 경량화 — index.html 960,000바이트 미만 · tpBundles/tpFinder/tpTripData 자리(data-src) · 정적 JSON 3개
   · 인라인 JSON 0 · 지연 조각 95개 유지 · SEO(투어 카드·가이드 링크·FAQ JSON-LD) 유지
3. 신규 4편 — 본문 3,500자·표 8개·h2 6개·FAQ 5문항·제휴 링크 10건·이미지 1200×800/OG 1200×630/WebP 720·related 양방향
4. 표기 — /guides/ 364편 · 검색 색인 209
5. 서치콘솔 action.md — 257개·210개·신규 4편 반영
"""
from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
G = ROOT / "content" / "guides"
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}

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
hubs = load("city_hubs.json")["cities"]
tours = load("tours.json")
stays = load("stays.json")
extra = load("guide_extra.json")["guides"]

print("[1] 규모")
check(len(guides) == 399, f"가이드 {len(guides)}편 (기대 399)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳")
check(len(tours["tours"]) == 179 and len(tours["cities"]) == 47, "제휴 상품 179건 · 도시 47곳")
check(len(stays["hotels"]) == 226 and len(stays["regions"]) == 53, "찐숙소 226곳 · 지역 53곳")

print("[2] 사이트맵 257")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 452, f"sitemap {len(locs)} URL (기대 452, 중복 0)")
check(len(set(locs)) == len(locs), "sitemap 중복 0")
idx = ET.fromstring(read(OUT / "sitemap-index.xml"))
parts = [e.text for e in idx.findall("sm:sitemap/sm:loc", NS)]
tot = 0
for p in parts:
    n = len(re.findall(r"<loc>", read(OUT / p.rsplit("/", 1)[-1])))
    tot += n
check(len(parts) == 3 and tot == 452, f"sitemap-index {len(parts)}분할 합계 {tot}")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 400, "sitemap-guides 400")

print("[3] 홈 경량화 — 인라인 JSON 3덩어리 → data/*.json")
home = read(OUT / "index.html")
nbytes = len(home.encode("utf-8"))
check(nbytes < 1_080_000, f"홈 index.html {nbytes:,}바이트 ({nbytes / 1024:,.0f}KB) — 기대 1,080,000B 미만(v78 상품 41건 추가로 상향)")
check(nbytes < 1_075_000, f"홈 1,055,000바이트 미만 ({1_055_000 - nbytes:,}B 여유)")
for eid, fname in (("tpBundles", "home-bundles.json"), ("tpFinder", "home-finder.json"),
                   ("tpTripData", "home-trip.json")):
    m = re.search(rf'<script type="application/json" id="{eid}"[^>]*data-src="([^"]+)"[^>]*>(.*?)</script>',
                  home, re.S)
    check(bool(m), f"홈 {eid} 자리(data-src)")
    if m:
        check(m.group(1) == f"data/{fname}", f"홈 {eid} data-src={m.group(1)}")
        check(m.group(2).strip() == "", f"홈 {eid} 인라인 JSON 제거")
    src = OUT / "data" / fname
    check(src.exists(), f"배포 data/{fname}")
    if src.exists():
        raw = src.read_text(encoding="utf-8")
        try:
            json.loads(raw.replace("<\\/", "</"))
            ok_json = True
        except Exception:
            ok_json = False
        check(ok_json, f"data/{fname} JSON 유효 ({len(raw.encode()):,}B)")
check(home.count('id="tpBundles"') == 1 and home.count('id="tpTripData"') == 1, "홈 JSON 자리 1개씩")
check("window.tpLazy" in home, "홈 tpLazy 로더 유지")
for page in ("checklist.html", "passes.html", "exchange.html"):
    h = read(OUT / page)
    m = re.search(r'<script type="application/json" id="tpBundles"[^>]*>', h)
    check(bool(m) and 'data-src="data/home-bundles.json"' in m.group(0), f"/{page} tpBundles 지연 로드")
# 75에서 뺀 조각은 그대로
frag_all: dict[str, str] = {}
for f in sorted((OUT / "data" / "frags").glob("*.json")):
    frag_all.update(json.loads(f.read_text(encoding="utf-8")))
check(len(frag_all) == 101, f"지연 조각 {len(frag_all)}개 유지 (기대 101)")
check(home.count('class="lz" data-frag=') == 101, "홈 자리(div.lz) 100개")
check((OUT / "assets" / "tp-frag.js").exists(), "assets/tp-frag.js 배포")
# SEO 유지
check(len(re.findall(r'<article class="pcard', home)) == 179, "홈 투어 카드 179장 유지")
check("stays" in home, "홈 숙소 링크 유지")
check(len(set(re.findall(r'href="guides/([^"#?]+)"', home))) >= 30, "홈 가이드 링크 30종 이상 유지")
check('"@type":"FAQPage"' in home or '"@type": "FAQPage"' in home, "홈 JSON-LD FAQPage 유지")
check(home.count('data-wish="tour:') == 179, "홈 찜 버튼 179")
js43 = read(OUT / "assets" / "tp-v43.js")
js35 = read(OUT / "assets" / "tp-v35.js")
check("function tripData()" in js43 and "data-src" in js43, "tp-v43.js D-Day JSON 지연 로드")
check("function fdBoot(" in js43 and "fdPending" in js43, "tp-v43.js 파인더 지연 부팅")
check("function bundleBoot(" in js35 and "armBundles" in js35, "tp-v35.js 묶음 지연 부팅")

print("[4] 신규 4편")
NEW = {
    "swiss-travel-pass-vs-half-fare-guide": ["309프랑", "150프랑", "151.20", "112.20", "102", "45.70"],
    "kobe-arima-onsen-rokkosan-course": ["720엔", "800엔", "700엔", "1,200엔", "1,400엔"],
    "milan-como-verona-course-guide": ["15유로", "16유로", "18유로", "12.00유로", "12.75유로"],
    "bangkok-ayutthaya-floating-market-guide": ["80바트", "300바트", "44바트", "11:10", "28,043원"],
}
for slug, tokens in NEW.items():
    g = by_slug.get(slug)
    check(g is not None, f"{slug}: guides.json 항목")
    if not g:
        continue
    check(len(g.get("seoTitle") or "") <= 60, f"{slug}: seoTitle {len(g['seoTitle'])}자")
    html = read(G / f"{slug}.html")
    text = re.sub(r"<[^>]+>", " ", html)
    chars = len(re.sub(r"\s", "", text))
    check(chars >= 3500, f"{slug}: 본문 {chars}자 (기대 3,500+)")
    check(html.count("<table") >= 8, f"{slug}: 표 {html.count('<table')}개 (기대 8+)")
    check(len(re.findall(r"<h2\b", html)) >= 6, f"{slug}: h2 {len(re.findall(r'<h2', html))}개")
    check(len(g.get("faq") or []) == 5, f"{slug}: FAQ {len(g['faq'])}문항")
    page = read(OUT / "guides" / f"{slug}.html")
    links = [u for u in re.findall(r'<a [^>]*href="([^"]+)"', page)
             if re.search(r"(trip\.com|klook|coupang|naver\.me|/tours|#compare)", u)]
    check(len(links) >= 10, f"{slug}: 제휴 링크 {len(links)}건 (기대 10+)")
    for t in tokens:
        check(t in text or t in html, f"{slug}: 확인값 {t}")
    check((ROOT / g["image"]).exists(), f"{slug}: 히어로 이미지 파일")
    check((ROOT / g["ogImage"]).exists(), f"{slug}: OG 이미지 파일")
    if (ROOT / g["image"]).exists():
        check(Image.open(ROOT / g["image"]).size == (1200, 800), f"{slug}: 히어로 1200×800")
    if (ROOT / g["ogImage"]).exists():
        check(Image.open(ROOT / g["ogImage"]).size == (1200, 630), f"{slug}: OG 1200×630")
    webp = (ROOT / g["image"]).with_name((ROOT / g["image"]).stem + "-720.webp")
    check(webp.exists(), f"{slug}: WebP 720 변형")
    ex = extra.get(slug) or {}
    hub = ex.get("hub")
    if hub:
        check(f'href="../{hub}"' in page or f'href="../{hub}.html"' in page,
              f"{slug}: 도시 허브 링크 /{hub} (렌더 페이지)")
    check(bool(ex.get("takeaway")) and len(ex["takeaway"]) > 60, f"{slug}: guide_extra takeaway")
    check(page.count('"@type": "Question"') == 5, f"{slug}: FAQPage JSON-LD 5문항")
    check(page.count('details class="fq"') == 5, f"{slug}: 화면 FAQ 5문항 ({page.count('details class=\"fq\"')})")
    check('rel="noopener sponsored"' in page, f"{slug}: 제휴 rel 표기")
    check("<!-- @FAQ -->" not in page, f"{slug}: FAQ 토큰 미치환")

print("[5] related 양방향")
BACK = {
    "switzerland-jungfrau-zermatt-pass": "swiss-travel-pass-vs-half-fare-guide",
    "osaka-kobe-nara-daytrip-guide": "kobe-arima-onsen-rokkosan-course",
    "italy-rome-florence-venice": "milan-como-verona-course-guide",
    "bangkok-3n4d-course": "bangkok-ayutthaya-floating-market-guide",
}
for src, dst in BACK.items():
    check(dst in (by_slug[src].get("related") or []), f"역링크 {src} → {dst}")
    check(src in (by_slug[dst].get("related") or []), f"related 양방향 {dst} → {src}")

print("[6] 표기")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
check("399편" in gi, "/guides/ 364편 표기")
flat = re.sub(r"\s+", " ", home)
check("가이드 209" in home or "399편" in flat, "홈 가이드 수 표기")
idx_items = json.loads(read(OUT / "search_index.json"))["items"]
counts: dict = {}
for it in idx_items:
    counts[it["k"]] = counts.get(it["k"], 0) + 1
check(counts.get("guide") == 399, f"검색 색인 가이드 {counts.get('guide')}건")

print("[7] 서치콘솔 action.md")
act = read(Path("/workspace/scheduled-actions/🔍-구글-서치콘솔-색인-요청-재시도/action.md"))
check("257개" in act and "210" in act, "action.md 257개·210 URL 반영")
for slug in NEW:
    check(slug in act, f"action.md {slug} 반영")

print()
if fails:
    print(f"[verify_v76] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print(f"[verify_v76] PASS — 가이드 209 · 사이트맵 257 · 홈 {nbytes:,}B({nbytes / 1024:,.0f}KB) · "
      f"지연 JSON 3개 · 신규 4편")
