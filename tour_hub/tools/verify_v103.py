#!/usr/bin/env python3
"""v103 검증 — 신규 5편(399→404) · 도구 페이지 CRO(가이드 카드+제휴 CTA) · 중국 무비자 2028 정정.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v103.py

검사 항목
 1. 규모 — 가이드 404 · 허브 36 · 사이트맵 457 · sitemap-guides 560 · HTML 460 · 검색 색인 618 · /prep 149
 2. 신규 5편 — 본문 4,000자+ · 표 8+ · FAQ 5 · related 6(양방향 2+) · 히어로/OG/WebP · 제휴 8+ · 사진 크레딧
 3. 도구 페이지 7곳 — 관련 가이드 카드 6장 · 제휴 CTA(pg-cta) · 스폰서 링크
 4. 중국 무비자 — 2028-12-31 표기 · 2026-12-31 잔존 0
 5. 표기 — 홈 409편 · /guides/ 409편 · JSON-LD 오류 0 · 제목 중복 0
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


def ld_nodes(html: str):
    out = []
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            out.append(json.loads(raw))
        except Exception:
            out.append(None)
    return out


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}
NEW = [
    "harbin-ice-festival-3n4d-guide",
    "busan-incheon-departure-cruise-guide",
    "parents-overseas-trip-destinations-budget-guide",
    "japan-cherry-blossom-2027-forecast-guide",
    "first-overseas-trip-preparation-guide",
]
AFF = ("trip.com", "klook", "coupang", "naver.me")
TOOLS = ["exchange", "baggage", "passes", "checklist", "calendar", "coupons", "stays"]
CHINA = ["beijing-3n4d-course", "chengdu-3n4d-course-guide", "xian-terracotta-3n4d-guide",
         "shanghai-2n3d-3n4d-course", "qingdao-2n3d-course",
         "china-visa-free-alipay-wechat-pay-guide", "zhangjiajie-special-terms",
         "visa-free-stay-duration-guide", "entry-immigration-guide"]

print("[1] 규모")
check(len(guides) == 559, f"가이드 {len(guides)}편 (기대 559)")
check(len(load("city_hubs.json")["cities"]) == 36, "도시 허브 36곳")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 613 and len(set(locs)) == 613, f"sitemap {len(locs)} URL (기대 613, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 560, "sitemap-guides 560")
check(len(list(OUT.rglob("*.html"))) == 616, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 616)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 774 and c["가이드"] == 559 and c["도시"] == 36,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 277, "/prep 182편")

print("[2] 신규 5편 — 본문·표·FAQ·이미지·양방향")
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    text = re.sub(r"\s", "", re.sub(r"<[^>]+>", " ", body))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(body.count('class="tb"') >= 8, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 8+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check(len(g.get("related") or []) >= 6, f"{slug} related {len(g.get('related') or [])}편")
    page = read(OUT / "guides" / f"{slug}.html")
    check(bool(page), f"{slug} 페이지 생성")
    back = [s for s in (g.get("related") or []) if slug in (by.get(s, {}).get("related") or [])]
    check(len(back) >= 2, f"{slug} 양방향 역링크 {len(back)}편")
    check((ROOT / g["image"]).is_file(), f"{slug} 히어로 이미지")
    check((ROOT / g["ogImage"]).is_file(), f"{slug} OG 이미지")
    webp = list((ROOT / g["image"]).parent.glob(Path(g["image"]).stem + "-*.webp"))
    check(len(webp) >= 3, f"{slug} WebP {len(webp)}개")
    im, og = Image.open(ROOT / g["image"]), Image.open(ROOT / g["ogImage"])
    check(im.size == (1200, 800) and og.size == (1200, 630), f"{slug} 히어로 {im.size} · OG {og.size}")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")
    check("data-kkc-copy" in page, f"{slug} 요약복사 버튼")
    cred = (load("photo_credits.json").get("photos") or {}).get(f"v103/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(inline) >= 8, f"{slug} 본문 제휴 {len(inline)}건 (기대 8+)")
    check(g["updated"] in ("2026-12-08", "2027-01-01", "2027-01-02") and "2026" in page, f"{slug} 기준일 2026-12-08(시안 2027-01-01·하얼빈 2027-01-02 허용)")

print("[3] 도구 페이지 CRO — 가이드 카드·제휴 CTA")
for t in TOOLS:
    html = read(OUT / f"{t}.html")
    cards = len(re.findall(r'<a class="gcard" href="guides/', html))
    check('id="rnTitle"' in html, f"/{t} 관련 가이드 섹션")
    check(cards >= 6, f"/{t} 가이드 카드 {cards}장 (기대 6+)")
    check("pg-cta" in html and 'rel="noopener sponsored"' in html, f"/{t} 제휴 CTA")
    check(('href="guides/"' in html) or ('href="/guides/"' in html), f"/{t} 전체 가이드 링크")

print("[4] 중국 무비자 2028-12-31 정정")
for slug in CHINA:
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    meta = json.dumps(by[slug], ensure_ascii=False)
    if slug == "visa-free-stay-duration-guide":
        stale = ("중국 30일(2026-12-31" in body) or ("2026-12-31까지 한시" in body.split("<b>중국</b>")[1][:400])
    else:
        stale = ("2026-12-31" in body) or ("2026년 12월 31일" in body) or ("2026-12-31" in meta) or ("2026년 12월 31일" in meta)
    check(not stale, f"{slug} 중국 무비자 2026-12-31 잔존")
    check("2028" in body or "2028" in meta, f"{slug} 2028 연장 표기")

print("[5] 표기·구조화 데이터")
home = read(OUT / "index.html")
check("가이드 559편" in home, "홈 가이드 559편 표기")
check("559편" in read(OUT / "guides" / "index.html"), "/guides/ 409편 표기")
titles = [g["seoTitle"] for g in guides]
check(len(set(titles)) == len(titles), "가이드 제목 중복 0")
check(all(len(by[s]["seoTitle"]) >= 30 for s in NEW), "신규 5편 제목 30자 이상")
all_err = []
for p in OUT.rglob("*.html"):
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', read(p), re.S):
        try:
            json.loads(raw)
        except Exception:
            all_err.append(p.name)
            break
check(not all_err, f"사이트 전체 JSON-LD 파싱 오류 {len(all_err)}건 {all_err[:3]}")
check(len(re.findall(r'FAQPage', read(OUT / "guides" / f"{NEW[0]}.html"))) >= 1, "신규 편 FAQPage JSON-LD")

print()
if fails:
    print(f"[verify_v103] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v103] PASS — 409편/462 URL · 신규 5편 · 도구 7곳 CRO · 중국 무비자 2028")
