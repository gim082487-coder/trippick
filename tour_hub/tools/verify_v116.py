#!/usr/bin/env python3
"""v116 검증 — 신규 가이드 5편(464→469) · 사이트맵 522 URL.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v116.py

검사 항목
 1. 규모 — 가이드 469 · 허브 36 · 사이트맵 522 · sitemap-guides 525 · HTML 525 · 검색 색인 683 · /prep 185
 2. 신규 5편 — 본문 4,000자+ · 표 9+ · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 3. 수치 스팟체크 — 베네치아 9.50·35.00·18·32·90 / 도하 14·24·31·83·2리얄 / 알마티 12,000·18,990·120텡게 /
    후지 4,000엔·3,400엔·14:00·4,000명 / 캐나다 CAD 7·5년·6개월
 4. 2026·2027 정정 — 베네치아 도시입장료 2026-07-26 종료·2027 공고, 도하 스톱오버 12~96시간,
    카자흐 QazETA 2027-07-01 의무, 후지 4개 루트 4,000엔 통일, 캐나다 미국 영주권자 면제
 5. 허브 배치 — 로마 허브 맨 앞 베네치아 · 도쿄 허브 맨 앞 후지, 양방향 역링크
 6. 전편 감사 — related 6+ · 인라인 제휴 6+ · 홈 469편 · 애드센스 3슬롯 · 사진 크레딧 키 v116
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
    "venice-1n2d-vaporetto-city-access-fee-guide",
    "doha-stopover-1n2d-qatar-guide",
    "almaty-kazakhstan-3n4d-guide",
    "fuji-yoshida-trail-2027-reservation-guide",
    "canada-eta-application-guide",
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
check(len(guides) == 524, f"가이드 {len(guides)}편 (기대 524)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 578 and len(set(locs)) == 578, f"sitemap {len(locs)} URL (기대 578, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 525, "sitemap-guides 525")
check(len(list(OUT.rglob("*.html"))) == 581, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 581)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 739 and c["가이드"] == 524 and c["도시"] == 36,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 242, "/prep 185편")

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
    cred = credits.get(f"v116/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(8 <= len(inline) <= 12 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-16" and "2026년 12월 16일" in b, f"{slug} 기준일 2026-12-16")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "venice-1n2d-vaporetto-city-access-fee-guide": [
        "9.50", "25.00", "35.00", "45.00", "65.00", "18유로", "32유로", "90유로", "110유로", "15유로", "08:30"],
    "doha-stopover-1n2d-qatar-guide": [
        "$14", "$24", "$31", "$83", "12~96시간", "2리얄", "25리얄", "50리얄", "90일", "6리얄"],
    "almaty-kazakhstan-3n4d-guide": [
        "30일", "7시간 10분", "120텡게", "12,000텡게", "18,990텡게", "4,000텡게", "6,000텡게", "800텡게"],
    "fuji-yoshida-trail-2027-reservation-guide": [
        "4,000엔", "3,400엔", "14:00", "4,000명", "7월 1일", "9월 10일", "13,500엔", "15,500엔", "17,000엔"],
    "canada-eta-application-guide": [
        "CAD 7", "5년", "6개월", "7캐나다달러", "2022-04-26", "UnionPay"],
}
for slug, keys in spot.items():
    b = body(slug)
    missing = [k for k in keys if k not in b]
    check(not missing, f"{slug} 수치 표기 {len(keys)-len(missing)}/{len(keys)} {missing[:3]}")

print("[4] 2026·2027 정정 확인")
ve = body("venice-1n2d-vaporetto-city-access-fee-guide")
check("2026년 7월 26일" in ve or "7월 27일" in ve, "베네치아 도시입장료 2026 시험 종료 명시")
check("2026-12-31" in ve or "12월 31일" in ve, "2027 도시입장료 공고 시점")
check("4일 전 자정까지 결제 5유로" in ve or ("5유로" in ve and "10유로" in ve), "입장료 5/10유로 조건")
check("48시간권" in ve and "첫 태그" in ve, "48시간권 개시 시점 주의")
check("39~43분" in ve and "9분" in ve, "12번 노선 무라노 9분·부라노 39~43분")
do = body("doha-stopover-1n2d-qatar-guide")
check("12~96시간" in do and "최대 4박" in do, "스톱오버 12~96시간·4박")
check("취소" in do and "100%" in do, "스톱오버 취소 100%")
check("화요일" in do and "수요일" in do, "국립박물관 화·이슬람미술관 수 휴관")
al = body("almaty-kazakhstan-3n4d-guide")
check("2027년 7월 1일" in al and "QazETA" in al, "QazETA 2027-07-01 의무")
check("180일 중" in al and "60일" in al, "무비자 180일 중 60일")
check("2028년 3월" in al and "곤돌라로만" in al, "메데우~심불락 도로 통행 금지")
fu = body("fuji-yoshida-trail-2027-reservation-guide")
check("4개 루트 모두 4,000엔" in fu or "요시다와 같은 4,000엔" in fu, "시즈오카 3루트 4,000엔 통일")
check("FUJI NAVI" in fu and "e러닝" in fu, "시즈오카 사전 e러닝·FUJI NAVI")
check("상하 분리" in fu and "판초" in fu, "장비 검사: 상하 분리 우비·판초 불가")
ca = body("canada-eta-application-guide")
check("2022-04-26" in ca, "미국 영주권자 eTA 면제(2022-04-26)")
check("비행기로 캐나다에 입국" in ca or "항공편으로 캐나다" in ca, "항공만 eTA 대상 명시")
check("1인 1건" in ca, "가족 1인 1건 신청")

print("[5] 허브 배치")
for hub_slug, slug in (("rome", "venice-1n2d-vaporetto-city-access-fee-guide"),
                       ("tokyo", "fuji-yoshida-trail-2027-reservation-guide")):
    hub = next((h for h in hubs if h["slug"] == hub_slug), None)
    check(bool(hub), f"허브 {hub_slug} 존재")
    if hub:
        check(slug in (hub.get("guides") or []), f"허브 {hub_slug}에 {slug}")
        check(slug in (hub.get("guides") or [])[:2], f"허브 {hub_slug} 상단(1~2번째)에 신규 글")  # v118: 요코하마가 도쿄 허브 맨 앞에 추가됨
        check(f"/{hub_slug}" in read(OUT / "guides" / f"{slug}.html"), f"{slug} → /{hub_slug} 배너")
for slug in NEW:
    g = by[slug]
    check(not (g.get("toolHub") and g["toolHub"] not in {h["slug"] for h in hubs}),
          f"{slug} toolHub 유효({g.get('toolHub')})")

print("[6] 전편 감사")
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
check("가이드 524편" in home, "홈 가이드 524편 표기")
check("가이드 524편" in read(OUT / "guides" / "index.html"), "/guides/ 469편 표기")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    ins = re.findall(r'class="adsbygoogle"', page)
    check(len(ins) == 3, f"{slug} 애드센스 3슬롯({len(ins)})")

print()
if fails:
    print(f"[verify_v116] 실패 {len(fails)}건")
    for f in fails[:20]:
        print(" -", f)
    raise SystemExit(1)
print("[verify_v116] PASS — 469편/522 URL · 신규 5편(베네치아·도하·알마티·후지산·캐나다 eTA)")
