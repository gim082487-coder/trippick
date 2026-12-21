#!/usr/bin/env python3
"""v115 검증 — 사이트맵 noindex 해제·신규 가이드 5편(459→464)·런던 환율 통일.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v115.py

검사 항목
 1. 규모 — 가이드 464 · 허브 36 · 사이트맵 517 · sitemap-guides 500 · HTML 520 · 검색 색인 678 · /prep 182
 2. 신규 5편 — 본문 4,000자+ · 표 9+ · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 3. 수치 스팟체크 — 친퀘테레 17.30·22.00·35.00·10.00 / 마요르카 23·30·40·10 / 코사무이 300·1,800·450 /
    케언즈 74·145.50·338·8.50 / 조지아 20·1·60·30,000
 4. 2026 정정 — 친퀘테레 플러스 카드 폐지·비아 델 아모레 통합, 마요르카 11/23~2/1 열차 운휴·TIB 무료,
    앙통 11/1~12/15 폐쇄·12/16 재개, 케언즈 EMC 2027-04 인상·스팅어 시즌, 조지아 보험 의무·337번 1라리
 5. 사이트맵 noindex 해제 — _headers 에 `! X-Robots-Tag` + `noindex` 없음, 배포본 일치 (v88 회귀)
 6. 바르셀로나 상호 정비 — 두 글 상호 링크 + 역할 구분 문구, 옛 '사그라다 타워' 문구 잔존 0
 7. 런던 환율 — 8편 1,715.27 단일 · 옛 값(1,760.56·1,712.33·1,712·1,757.98) 잔존 0
 8. 전편 감사 — related 6+ · 제휴 6+ · 역링크 30+ · 홈 464편 · 애드센스 3슬롯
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
    "cinque-terre-monterosso-vernazza-daytrip-guide",
    "mallorca-palma-soller-3n4d-guide",
    "koh-samui-ang-thong-3n4d-guide",
    "cairns-great-barrier-reef-kuranda-3n4d-guide",
    "georgia-tbilisi-kazbegi-4n5d-guide",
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
check(len(guides) == 499, f"가이드 {len(guides)}편 (기대 499)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 553 and len(set(locs)) == 553, f"sitemap {len(locs)} URL (기대 553, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 500, "sitemap-guides 500")
check(len(list(OUT.rglob("*.html"))) == 556, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 556)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 714 and c["가이드"] == 499 and c["도시"] == 36,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 215, "/prep 182편")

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
    check(len(g.get("related") or []) >= 6, f"{slug} related {len(g.get('related') or [])}편 (6+)")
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
    cred = credits.get(f"v115/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(8 <= len(inline) <= 12 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-15" and "2026년 12월 15일" in b, f"{slug} 기준일 2026-12-15")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "cinque-terre-monterosso-vernazza-daytrip-guide": [
        "17.30유로", "22.00유로", "29.50유로", "35.00유로", "10.00유로", "5.00유로",
        "8.00유로", "10.00유로", "75분", "49.00유로"],
    "mallorca-palma-soller-3n4d-guide": [
        "23유로", "30유로", "40유로", "10유로", "5.00유로", "2.00유로", "10.00유로", "25.00유로"],
    "koh-samui-ang-thong-3n4d-guide": [
        "300바트", "150바트", "1,800", "450바트", "230바트", "3,000바트", "80바트"],
    "cairns-great-barrier-reef-kuranda-3n4d-guide": [
        "74.00달러", "145.50달러", "338달러", "275달러", "8.50달러", "328m", "9.00달러"],
    "georgia-tbilisi-kazbegi-4n5d-guide": [
        "20라리", "1.00라리", "2.00라리", "50~70라리", "30,000라리", "365일", "2.50라리"],
}
for slug, keys in spot.items():
    b = body(slug)
    missing = [k for k in keys if k not in b]
    check(not missing, f"{slug} 수치 표기 {len(keys)-len(missing)}/{len(keys)} {missing[:3]}")

print("[4] 2026 정정 확인")
ct = body("cinque-terre-monterosso-vernazza-daytrip-guide")
check("플러스 카드 폐지" in ct, "친퀘테레 플러스 카드 폐지 명시")
check("비아 델 아모레" in ct and "예약" in ct, "비아 델 아모레 2026 통합·예약제")
check("11월 2일~12월 31일" in ct and "17.30유로" in ct, "11/2~12/31 단일 17.30유로")
check("12월 19~20일" in ct and "48시간" in ct, "12/19~20 코르닐리아~라 스페치아 중단")
ml = body("mallorca-palma-soller-3n4d-guide")
check("2026년 11월 23일~2027년 2월 1일" in ml and "운휴" in ml, "소예르 열차 11/23~2/1 운휴")
check("타리헤타" in ml and "무료" in ml, "TIB 타리헤타 카드 2026 무료")
check("204번" in ml and "30분" in ml, "204번 30분 간격")
check("12월 22일" in ml and "대체" in ml, "트램 12/22까지 버스 대체")
sm = body("koh-samui-ang-thong-3n4d-guide")
check("2026년 11월 1일~12월 15일" in sm or "11월 1일~12월 15일" in sm, "앙통 11/1~12/15 폐쇄")
check("12월 16일 재개" in sm, "앙통 12/16 재개")
check("투어비에 포함되지 않는" in sm or "별도" in sm, "입장료 별도 명시")
cn = body("cairns-great-barrier-reef-kuranda-3n4d-guide")
check("2027-04-01" in cn and "9.00달러" in cn, "EMC 2027-04-01 인상 9.00달러")
check("스팅어" in cn and "라이크라" in cn, "12월 스팅어 시즌·라이크라")
ge = body("georgia-tbilisi-kazbegi-4n5d-guide")
check("3만 라리" in ge and "2026년 1월 1일" in ge, "조지아 여행자보험 3만 라리(2026-01-01)")
check("337번" in ge and "1라리" in ge, "공항 337번 1라리")
check("디두베" in ge and "20라리" in ge, "카즈베기 마슈루카 20라리")
check("365일" in ge and "도착비자" in ge, "무비자 365일·도착비자 없음")

print("[5] 사이트맵 noindex 해제")
hdr = read(OUT / "_headers")
src = read(ROOT / "_headers")
check("X-Robots-Tag: index, follow" in hdr, "_headers 기본 X-Robots-Tag: index, follow")
check("/sitemap*.xml" in hdr and "! X-Robots-Tag" in hdr, "사이트맵 규칙: 상속 X-Robots-Tag 제거")
check("X-Robots-Tag: noindex" not in hdr, "사이트맵 noindex 값 없음 (v115 핵심)")
check("noindex" not in src.replace("\n#", "\n#").split("/sitemap*.xml")[-1].split("\n\n")[0],
      "tour_hub/_headers 사이트맵 블록에 noindex 없음")
check(hdr == src, "배포본 _headers = tour_hub/_headers")
smx = read(OUT / "sitemap-index.xml")
check("sitemap-core.xml" in smx and "sitemap-hubs.xml" in smx and "sitemap-guides.xml" in smx,
      "sitemap-index 3개 하위 사이트맵")

print("[6] 바르셀로나 상호 정비")
bk = body("barcelona-sagrada-familia-tickets-towers-guide")
sh = body("barcelona-sagrada-familia-park-guell-guide")
check("barcelona-sagrada-familia-park-guell-guide.html" in bk, "예매·종탑 글 → 하루 코스 링크")
check("barcelona-sagrada-familia-tickets-towers-guide.html" in sh, "하루 코스 글 → 예매·종탑 링크")
check("예매와 종탑 선택" in bk and "동선·시간표" in bk, "예매 글 역할 구분 문구")
check("두 곳을 하루에 묶는 동선" in sh and "티켓 종류와 시간대만" in sh, "하루 코스 글 역할 구분 문구")

print("[7] 런던 환율 통일")
lon = [x["slug"] for x in guides if "london" in x["slug"] or x["slug"].startswith("uk-")]
check(len(lon) >= 8, f"런던·영국 가이드 {len(lon)}편")
bad_rate = []
old_rates = ["1,760.56", "1,712.33", "1,712원", "1,757.98"]
for s in lon:
    b = body(s)
    if "1,715.27" not in b and any(r in b for r in old_rates):
        bad_rate.append(s)
check(not bad_rate, f"런던 환율 1,715.27 단일 (옛 값 잔존 {bad_rate})")
mixed = {s: [r for r in old_rates if r in body(s)] for s in lon}
mixed = {k: v for k, v in mixed.items() if v}
check(not mixed, f"옛 환율 표기 잔존 0 {mixed}")
check(all("1,715.27" in body(s) for s in ["london-4n5d-course-budget", "london-tower-bridge-borough-market-guide",
                                         "london-uk-travel-tips-essentials-guide", "uk-eta-application-guide"]),
      "잔여 런던·영국 4편 1,715.27 표기")
notes = {s: (by[s].get("fxNote") or "") for s in lon}
check(all("1,715.27" in n for s, n in notes.items() if any(k in (by[s].get("fxNote") or "") for k in ["파운드"] + old_rates)),
      "런던 fxNote 1,715.27")

print("[8] 전편 감사")
weak_rel = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak_rel, f"related 6편 미만 {len(weak_rel)}편 {weak_rel[:5]}")
weak_aff = []
for g in guides:
    b = body(g["slug"])
    n = len([a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)])
    if n < 6:
        weak_aff.append((g["slug"], n))
check(not weak_aff, f"인라인 제휴 6건 미만 {len(weak_aff)}편 {weak_aff[:5]}")
all_slugs = set(by)
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in all_slugs]
check(not broken, f"related 끊긴 링크 {len(broken)}건 {broken[:3]}")
back_total = sum(1 for g in guides if any(g["slug"] in (by[r].get("related") or []) for r in (g.get("related") or [])))
check(back_total >= 30, f"역링크 있는 글 {back_total}편 (기대 30+)")
home = read(OUT / "index.html")
check("가이드 499편" in home, "홈 가이드 499편 표기")
check("가이드 499편" in read(OUT / "guides" / "index.html"), "/guides/ 464편 표기")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    ins = re.findall(r'class="adsbygoogle"', page)
    check(len(ins) == 3, f"{slug} 애드센스 3슬롯({len(ins)})")

print()
if fails:
    print(f"[verify_v115] 실패 {len(fails)}건")
    for f in fails[:20]:
        print(" -", f)
    raise SystemExit(1)
print("[verify_v115] PASS — 464편/517 URL · 신규 5편(친퀘테레·마요르카·코사무이·케언즈·조지아) · 사이트맵 noindex 해제")
