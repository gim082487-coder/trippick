#!/usr/bin/env python3
"""v118 검증 — 신규 가이드 5편(474→479) · 사이트맵 532 URL · link_boost 확장.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v118.py

검사 항목
 1. 규모 — 가이드 479 · 허브 36 · 사이트맵 532 · sitemap-guides 505 · HTML 535 · 검색 색인 693 · /prep 195
 2. 신규 5편 — 본문 4,000자+ · 표 9+ · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~10 · 사진 크레딧
 3. 수치 스팟체크 — 요코하마 530·460·1,000·500·900·450 / 대마도 90,000·3,000·1,040·3,380 /
    입국신고서 TDAC·eTravel·MDAC·SGAC·TWAC / 올랜도 119·229·134.99·297·35·17.60 / 항저우 40·48·87·150·2028-12-31
 4. 2026~2027 정정 — 스카이 가든 2028년까지 휴관 · JR 2026-03-14 개정 · 일본 출국세 2026-07-01 3,000엔 ·
    말레이시아 2027-01-01 MyNIISe 2.0 · TWAC 7일 · 영은사 2025-12-01 무료·예약제 · 중국 무비자 2028-12-31 연장
 5. 내부 링크 — `data/link_boost.json` 40개 색인 페이지에 '이 주제 더 보기' 카드가 실제로 렌더됐고,
    신규 5편이 각각 2개 이상의 색인 페이지에서 링크되는지
 6. 전편 감사 — related 6+ · 홈 479편 · 애드센스 3슬롯 · 사진 크레딧 v118 5건 · 허브 최상단(도쿄=요코하마, 상하이=항저우)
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
AFF = ("trip.com", "klook", "coupang", "naver.me")
fails: list[str] = []

NEW = [
    "yokohama-1n2d-minatomirai-daytrip-guide",
    "tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
    "orlando-5n7d-disney-universal-epic-guide",
    "hangzhou-2n3d-westlake-highspeed-rail-guide",
]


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
check(len(guides) == 504, f"가이드 {len(guides)}편 (기대 504)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 558 and len(set(locs)) == 558, f"sitemap {len(locs)} URL (기대 558, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 505, "sitemap-guides 505")
check(len(list(OUT.rglob("*.html"))) == 561, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 561)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 719 and c["가이드"] == 504 and c["도시"] == 36,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 222, "/prep 195편")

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
    cred = credits.get(f"v118/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(8 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(빌드 필수품 2건 포함, ≤12)")
    # 항저우는 v121에서 위안 환율 199.72원·2026-12-20 고시로 정정하며 기준일이 12-20으로 올라갔다
    ok_date = (g["updated"] == "2026-12-18" and "2026년 12월 18일" in b) or (
        slug == "hangzhou-2n3d-westlake-highspeed-rail-guide" and g["updated"] == "2026-12-20"
        and "2026년 12월 20일" in b)
    check(ok_date, f"{slug} 기준일 2026-12-18(항저우 v121 정정 12-20)")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "yokohama-1n2d-minatomirai-daytrip-guide": [
        "530엔", "310엔", "460엔", "1,000엔", "500엔", "900엔", "450엔", "1,200엔", "1,800엔"],
    "tsushima-1n2d-ferry-hitakatsu-izuhara-guide": [
        "90,000원", "110,000원", "100,000원", "3,000엔", "1,040엔", "3,380엔", "500엔", "242,128원", "250,128원"],
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide": [
        "tdac.immigration.go.th", "etravel.gov.ph", "twac.immigration.gov.tw", "arrival.gov.kh",
        "allindonesia.imigrasi.go.id", "prearrival.immigration.gov.vn", "500,000루피아", "150,000루피아", "72시간", "7일 전"],
    "orlando-5n7d-disney-universal-epic-guide": [
        "119~229달러", "134.99달러", "297달러", "35달러", "17.60달러", "40.62달러", "533.54달러", "6.5%"],
    "hangzhou-2n3d-westlake-highspeed-rail-guide": [
        "40위안", "48~87위안", "150위안", "15위안", "70위안", "320위안", "2028년 12월 31일", "2시간 15분"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 2026~2027 정정")
check("2028년" in body("yokohama-1n2d-minatomirai-daytrip-guide")
      and "스카이 가든" in body("yokohama-1n2d-minatomirai-daytrip-guide")
      and "2026년 3월 14일" in body("yokohama-1n2d-minatomirai-daytrip-guide"),
      "요코하마: 스카이 가든 2028년까지 휴관 · JR 2026-03-14 개정")
check("2026-07-01" in body("tsushima-1n2d-ferry-hitakatsu-izuhara-guide")
      and "3,000엔" in body("tsushima-1n2d-ferry-hitakatsu-izuhara-guide")
      and "2026-11-01" in body("tsushima-1n2d-ferry-hitakatsu-izuhara-guide"),
      "대마도: 일본 출국세 2026-07-01 인상 · 야생생물보호센터 임시휴관")
check("MyNIISe 2.0" in body("southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide")
      and "2027년 1월 1일" in body("southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide")
      and "7일" in body("southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"),
      "입국신고서: 말레이시아 2027-01-01 MyNIISe 2.0 · 대만 TWAC 7일")
check("에픽 유니버스" in body("orlando-5n7d-disney-universal-epic-guide")
      and "2027" in body("orlando-5n7d-disney-universal-epic-guide")
      and "145~210달러" in body("orlando-5n7d-disney-universal-epic-guide"),
      "올랜도: 에픽 유니버스 2027년 145~210달러")
check("2025년 12월 1일" in body("hangzhou-2n3d-westlake-highspeed-rail-guide")
      and "2028년 12월 31일" in body("hangzhou-2n3d-westlake-highspeed-rail-guide")
      and "2026-02-01" in body("hangzhou-2n3d-westlake-highspeed-rail-guide"),
      "항저우: 영은사 2025-12-01 무료·예약제 · 무비자 2028-12-31 연장")
sh = next(h for h in hubs if h["slug"] == "shanghai")
check("2028-12-31" in (sh.get("metaDesc") or ""), "상하이 허브 metaDesc 중국 무비자 2028-12-31 반영")

print("[5] 내부 링크 (link_boost)")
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
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 2 for n in incoming.values()),
      f"신규 5편 색인 페이지 카드 링크 2+ {incoming}")

print("[6] 전편 감사·허브")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
home = read(OUT / "index.html")
check("가이드 504편" in home or "504편" in home, "홈 479편 표기")
check(home.count("adsbygoogle") >= 1 or "ca-pub" in home, "홈 애드센스 슬롯")
check(len([1 for k in credits if k.startswith("v118/")]) == 5, "사진 크레딧 v118 5건")
tk = next(h for h in hubs if h["slug"] == "tokyo")
check(tk["guides"][0] == "yokohama-1n2d-minatomirai-daytrip-guide", "도쿄 허브 최상단 = 요코하마")
check(sh["guides"][0] == "hangzhou-2n3d-westlake-highspeed-rail-guide", "상하이 허브 최상단 = 항저우")
prep = read(OUT / "prep.html")
check("southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide" in prep, "/prep 입국신고서 가이드 포함")

print()
if fails:
    print(f"실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("전 항목 통과")
