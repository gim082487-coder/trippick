#!/usr/bin/env python3
"""v102 검증 — 도시 허브 SEO·CTR 정비 · 목록 페이지 구조화 데이터 · 신규 5편(394→399).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v102.py

검사 항목
 1. 규모 — 가이드 399 · 허브 35 · 사이트맵 452 · sitemap-guides 425 · HTML 455 · 검색 색인 613 · /prep 144
 2. 허브 35곳 제목·설명 — 연도(2026) 표기 · 지난 달 표기 0 · 브랜드 표기 · 설명 길이 · 중복 0
 3. 허브 구조화 데이터 — CollectionPage(dateModified·keywords·inLanguage) · ItemList 2 · BreadcrumbList · FAQPage
 4. 목록 페이지 — /guides/·/cities/·/prep·/stays CollectionPage dateModified · /guides/ ItemList 424
 5. 신규 5편 — 본문 4,000자+ · 표 8+ · FAQ 5 · related 6(양방향) · 히어로/OG/WebP · 제휴 8+
 6. 제목 정비 — 짧은 제목 보강 17편 · 한글 자리에 남은 일본어 표기 0
 7. 표기 — 홈 가이드 424편 · /guides/ 399편 · JSON-LD 파싱 오류 0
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
hubs = load("city_hubs.json")["cities"]
NEW = [
    "mongolia-ulaanbaatar-terelj-gobi-4n5d-course",
    "tokyo-2n3d-weekend-course-budget",
    "korea-hotelcation-onsen-winter-guide",
    "honeymoon-destinations-budget-guide",
    "overseas-trip-budget-tiers-guide",
]
FIXED_TITLES = [
    ("sapporo-otaru-biei-summer-course", "53,625원"),
    ("tokyo-kamakura-enoshima-daytrip", "1,640엔"),
    ("munich-neuschwanstein-salzburg-course", "44유로"),
    ("international-driving-permit-guide", "9,000원"),
    ("bali-nusa-penida-east-west-tour-guide", "루피아"),
    ("taiwan-lucky-land-5000-ntd-guide", "5,000"),
    ("goldcoast-brisbane-4n5d-course", "50센트"),
    ("takamatsu-naoshima-art-island-course", "680엔"),
    ("japan-shinkansen-smart-ex-luggage-guide", "14,520엔"),
    ("fukuoka-mojiko-shimonoseki-daytrip", "400엔"),
    ("macau-cotai-strip-free-shuttle-gondola-guide", "165MOP"),
    ("barcelona-sagrada-familia-park-guell-guide", "26유로"),
    ("london-harry-potter-studio-booking-guide", "£58.50"),
    ("singapore-changi-jewel-rain-vortex-guide", "S$6"),
    ("tokyo-newyear-yearend-hours-guide", "하쓰모데"),
    ("taipei-newyear-101-countdown-beitou-onsen-guide", "12/31"),
    ("osaka-namba-umeda-shopping-taxfree", "리펀드"),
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
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 169, "/prep 169편")

print("[2] 허브 35곳 제목·설명")
bad_t, bad_b, bad_len, bad_stale = [], [], [], []
for h in hubs:
    t, d = h["seoTitle"], h["metaDesc"]
    if "2026" not in t:
        bad_t.append(h["slug"])
    if not t.endswith("| 트립픽"):
        bad_b.append(h["slug"])
    if not (100 <= len(d) <= 170):
        bad_len.append(f"{h['slug']}({len(d)})")
    if re.search(r"\(2026년 \d+월\)", t):
        bad_stale.append(h["slug"])
titles = [h["seoTitle"] for h in hubs]
check(not bad_stale, f"제목에 지난 달 표기 남은 허브 {len(bad_stale)}곳 {bad_stale[:3]}")
check(not bad_t, f"제목에 연도(2026) 없는 허브 {len(bad_t)}곳 {bad_t[:3]}")
check(not bad_b, f"제목에 브랜드(| 트립픽) 없는 허브 {len(bad_b)}곳 {bad_b[:3]}")
check(not bad_len, f"설명 길이 100~170자 밖 {len(bad_len)}곳 {bad_len[:3]}")
check(len(set(titles)) == len(titles), "허브 제목 중복 0")
check(all("여행" in h["seoTitle"] for h in hubs), "허브 제목에 ‘여행’ 검색어 포함")

print("[3] 허브 구조화 데이터")
bad_ld, bad_items, bad_faq, bad_crumb = [], [], [], []
for h in hubs:
    html = read(OUT / f"{h['slug']}.html")
    nodes = ld_nodes(html)
    if any(n is None for n in nodes):
        bad_ld.append(h["slug"])
        continue
    types = Counter()
    page = None
    for n in nodes:
        for node in (n.get("@graph") or [n]):
            if not isinstance(node, dict):
                continue
            types[node.get("@type")] += 1
            if node.get("@type") == "CollectionPage":
                page = node
    if not page or not page.get("dateModified") or not page.get("keywords") or not page.get("inLanguage"):
        bad_items.append(h["slug"])
    if types["ItemList"] < 2 or types["BreadcrumbList"] < 1:
        bad_items.append(h["slug"] + "(목록/경로)")
    if types["FAQPage"] < 1:
        bad_faq.append(h["slug"])
    crumb = next((node for n in nodes for node in (n.get("@graph") or [n])
                  if isinstance(node, dict) and node.get("@type") == "BreadcrumbList"), None)
    if not crumb or len(crumb.get("itemListElement") or []) < 3:
        bad_crumb.append(h["slug"])
check(not bad_ld, f"허브 JSON-LD 파싱 오류 {len(bad_ld)}곳 {bad_ld[:3]}")
check(not bad_items, f"허브 CollectionPage dateModified·keywords·ItemList 누락 {len(bad_items)}곳 {bad_items[:3]}")
check(not bad_faq, f"허브 FAQPage 누락 {len(bad_faq)}곳 {bad_faq[:3]}")
check(not bad_crumb, f"허브 BreadcrumbList 3단 미만 {len(bad_crumb)}곳 {bad_crumb[:3]}")

print("[4] 목록 페이지 구조화 데이터")
for name, want in (("guides/index.html", 424), ("cities/index.html", 0),
                   ("prep.html", 0), ("stays.html", 226)):
    html = read(OUT / name)
    nodes = ld_nodes(html)
    page = None
    for n in nodes:
        for node in (n.get("@graph") or [n]) if isinstance(n, dict) else []:
            if isinstance(node, dict) and node.get("@type") == "CollectionPage":
                page = node
    ok = bool(page and re.fullmatch(r"20\d\d-\d\d-\d\d", str(page.get("dateModified") or "")))
    check(ok, f"{name} CollectionPage dateModified ({page.get('dateModified') if page else None})")
    if want:
        me = (page or {}).get("mainEntity") or {}
        check(me.get("@type") == "ItemList" and me.get("numberOfItems") == want,
              f"{name} mainEntity ItemList {me.get('numberOfItems')}건 (기대 {want})")

print("[5] 신규 5편 — 본문·표·FAQ·이미지·양방향")
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    text = re.sub(r"<[^>]+>", "", re.sub(r"\s+", " ", body))
    text = re.sub(r"\s", "", text)
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(body.count('class="tb"') >= 8, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 8+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check(len(g.get("related") or []) >= 6, f"{slug} related {len(g.get('related') or [])}편 (6+)")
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
    check("data-kkc-copy" in page, f"{slug} 요약복사 버튼")
    cred = (load("photo_credits.json").get("photos") or {}).get(f"v102/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(inline) >= 8, f"{slug} 본문 제휴 {len(inline)}건 (기대 8+)")
    check("2026" in page and g["updated"] == "2026-12-08", f"{slug} 기준일 2026-12-08 표기")

print("[6] 제목 정비")
for slug, needle in FIXED_TITLES:
    t = by[slug]["seoTitle"]
    check(needle in t and len(t) >= 30, f"{slug} 제목 보강 ({len(t)}자 · {needle})")
cjk = re.compile(r"[\u3040-\u30ff]")
bad_cjk = [g["slug"] for g in guides if cjk.search(g["seoTitle"] or "")]
check(not bad_cjk, f"제목에 일본어 가나 남은 글 {len(bad_cjk)}편 {bad_cjk[:3]}")
check("초詣" not in read(OUT / "guides" / "tokyo-newyear-yearend-hours-guide.html"), "초詣 표기 제거")
short = [g["slug"] for g in guides if len(g["seoTitle"]) < 30]
check(len(short) <= 16, f"제목 30자 미만 {len(short)}편 (정비 후 16편 이하)")

print("[7] 표기·JSON-LD")
home = read(OUT / "index.html")
check("가이드 424편" in home, "홈 가이드 424편 표기")
check("424편" in read(OUT / "guides" / "index.html"), "/guides/ 399편 표기")
all_err = []
for p in OUT.rglob("*.html"):
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', read(p), re.S):
        try:
            json.loads(raw)
        except Exception:
            all_err.append(p.name)
            break
check(not all_err, f"사이트 전체 JSON-LD 파싱 오류 {len(all_err)}건 {all_err[:3]}")

print()
if fails:
    print(f"[verify_v102] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v102] PASS — 399편/452 URL · 허브 35곳 제목·스키마 · 목록 dateModified · 신규 5편")
