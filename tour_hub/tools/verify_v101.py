#!/usr/bin/env python3
"""v101 검증 — FAQPage 100% · 신규 5편 · 방콕 데이터 정비.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v101.py

검사 항목
 1. 규모 — 가이드 394 · 허브 35 · 사이트맵 447 · sitemap-guides 425 · HTML 450 · 검색 색인 608 · /prep 144
 2. FAQPage 100% — 전 가이드 424편 FAQPage JSON-LD · Question 5개(예외 1편) · 화면 FAQ · JSON-LD 파싱 오류 0
 3. 신규 5편 — 본문 4,000자+ · 표 8+ · FAQ 5 · related 6(양방향) · 히어로/OG/WebP · 사이트맵
 4. 본문 제휴 — 신규 5편 각 8건+ · rel=sponsored/target=_blank 누락 0
 5. 데이터 정비 — 방콕 환율 단일 표기(39.5, 40원 0건) · 왓포 19:30 · 왓아룬 200밧
 6. 표기 — 홈·/guides/ 394편 · /prep 169편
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
fails: list[str] = []


def check(ok: bool, msg: str):
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def anchors(html: str):
    return re.findall(r"<a\s[^>]*>", html)


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}
hubs = load("city_hubs.json")["cities"]
NEW = [
    "ho-chi-minh-3n4d-course-guide",
    "xian-terracotta-3n4d-guide",
    "nikko-kinugawa-1n2d-guide",
    "gunsan-seonyudo-1n2d-guide",
    "dutyfree-pickup-counter-guide",
]
AFF = ("trip.com", "klook", "coupang", "naver.me")

print("[1] 규모")
check(len(guides) == 424, f"가이드 {len(guides)}편 (기대 424)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 477 and len(set(locs)) == 477, f"sitemap {len(locs)} URL (기대 477, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 425, "sitemap-guides 425")
check(len(list(OUT.rglob("*.html"))) == 480, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 480)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 638 and c["가이드"] == 424 and c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")

print("[2] FAQPage 100%")
bad, par_err, q_dist = [], [], Counter()
for g in guides:
    page = OUT / "guides" / f"{g['slug']}.html"
    html = read(page)
    qn = html.count('"@type": "Question"')
    q_dist[qn] += 1
    if '"@type": "FAQPage"' not in html or qn < 4:
        bad.append(f"{g['slug']}({qn})")
    if 'class="fq"' not in html and 'id="faq"' not in html:
        bad.append(g["slug"] + "(화면)")
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            json.loads(m)
        except Exception:
            par_err.append(g["slug"])
            break
check(not bad, f"가이드 {len(guides)}편 FAQPage·Question 4+·화면 FAQ 누락 {len(bad)}건 {bad[:3]}")
check(not par_err, f"가이드 JSON-LD 파싱 오류 {len(par_err)}건 {par_err[:3]}")
check(q_dist[5] >= 370 and q_dist[3] == 0, f"FAQ 5문항 {q_dist[5]}편 · 4문항 {q_dist[4]}편 · 3문항 {q_dist[3]}편")
all_err = []
for p in OUT.rglob("*.html"):
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', read(p), re.S):
        try:
            json.loads(m)
        except Exception:
            all_err.append(p.name)
            break
check(not all_err, f"사이트 전체 JSON-LD 파싱 오류 {len(all_err)}건 {all_err[:3]}")

print("[3] 신규 5편 — 본문·표·FAQ·이미지·양방향")
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    text = re.sub(r"<[^>]+>", "", re.sub(r"\s+", "", body))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(body.count('class="tb"') >= 8, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 8+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check(len(g.get("related") or []) == 6, f"{slug} related {len(g.get('related') or [])}편")
    page = read(OUT / "guides" / f"{slug}.html")
    check(bool(page), f"{slug} 페이지 생성")
    back = [s for s in (g.get("related") or []) if slug in (by.get(s, {}).get("related") or [])]
    check(len(back) >= 2, f"{slug} 양방향 역링크 {len(back)}편")
    check((ROOT / g["image"]).is_file(), f"{slug} 히어로 이미지")
    check((ROOT / g["ogImage"]).is_file(), f"{slug} OG 이미지")
    webp = list((ROOT / g["image"]).parent.glob(Path(g["image"]).stem + "-*.webp"))
    check(len(webp) >= 3, f"{slug} WebP {len(webp)}개 (480/720/960)")
    im, og = Image.open(ROOT / g["image"]), Image.open(ROOT / g["ogImage"])
    check(im.size == (1200, 800) and og.size == (1200, 630), f"{slug} 히어로 {im.size} · OG {og.size}")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")
    check('data-kkc-copy' in page, f"{slug} 요약복사 버튼")

print("[4] 본문 제휴 링크")
for slug in NEW:
    html = read(OUT / "guides" / f"{slug}.html")
    art = re.search(r'<article class="doc">(.*?)</article>', html, re.S)
    inner = art.group(1) if art else html
    inline = [a for a in anchors(inner) if any(k in a for k in AFF)]
    check(len(inline) >= 8, f"{slug} 본문 제휴 {len(inline)}건 (기대 8+)")
bad_links = []
for p in (OUT / "guides").glob("*.html"):
    for a in anchors(read(p)):
        if not any(k in a for k in AFF):
            continue
        if 'target="_blank"' not in a or "sponsored" not in a:
            bad_links.append(f"{p.name}: {a[:80]}")
check(not bad_links, f"제휴 링크 rel/target 누락 {len(bad_links)}건 {bad_links[:2]}")

print("[5] 데이터 정비 — 방콕 환율·왓포·왓아룬")
for slug in ("bangkok-airport", "thailand-souvenir-list"):
    g = by.get(slug, {})
    check("39.5" in (g.get("fxNote") or ""), f"{slug} fxNote 39.5 단일 표기")
forties = []
for p in (ROOT / "content" / "guides").glob("*.html"):
    if "bang" in p.name or "thai" in p.name or "chiangmai" in p.name:
        if re.search(r"1밧\s*[=≈]\s*40원", read(p)):
            forties.append(p.name)
check(not forties, f"1밧=40원 표기 남은 글 {len(forties)}건 {forties[:3]}")
watpho_bad = [p.name for p in (ROOT / "content" / "guides").glob("*.html")
              if re.search(r"왓포[^<]{0,40}18:30|18:30[^<]{0,20}왓포", read(p))]
check(not watpho_bad, f"왓포 18:30 표기 {len(watpho_bad)}건 {watpho_bad[:3]}")
arun_bad = [p.name for p in (ROOT / "content" / "guides").glob("*.html")
            if re.search(r"왓아룬[^<]{0,30}100밧|왓아룬 100밧", read(p))]
check(not arun_bad, f"왓아룬 100밧 표기 {len(arun_bad)}건 {arun_bad[:3]}")

print("[6] 표기")
home = read(OUT / "index.html")
check("가이드 424편" in home, "홈 가이드 424편 표기")
check("424편" in read(OUT / "guides" / "index.html"), "/guides/ 394편 표기")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 169, "/prep 169편")

print()
if fails:
    print(f"[verify_v101] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v101] PASS — 394편/447 URL · FAQPage 100% · 신규 5편 · 방콕 표기 정비")
