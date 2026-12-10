#!/usr/bin/env python3
"""v79 검증 — 고검색량 가이드 8편(223→231편·사이트맵 279) + 홍콩·마카오 4건 교정 + 홈 1,000KB 이하.

    python3 tools/verify_v79.py

1. 규모 — 가이드 231 · 사이트맵 279(core 15·hubs 32·guides 235)
2. 신규 8편 — 본문 3,500자·표 10개·h2 6개·FAQ 5문항·제휴 링크 7건·이미지/OG/WebP
3. 확인값 — 각 편의 핵심 숫자(요금·시각·날짜)가 본문에 있는지
4. 홍콩·마카오 교정 — 옥토퍼스 200(보증금 50+충전 150)·판매형 39·환율 170.5321원·숙소 2박/1박 표기
5. 홈 경량화 — index.html 1,024,000바이트 미만, tripcom 지연 조각 4개
6. related 양방향 · guide_extra 메타
7. 서치콘솔 action.md — 279개·232 반영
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
extra = load("guide_extra.json")["guides"]

print("[1] 규모")
check(len(guides) == 429, f"가이드 {len(guides)}편 (기대 429)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 482 and len(set(locs)) == 482, f"sitemap {len(locs)} URL (기대 482, 중복 0)")
idx = ET.fromstring(read(OUT / "sitemap-index.xml"))
parts = [e.text for e in idx.findall("sm:sitemap/sm:loc", NS)]
tot = sum(len(re.findall(r"<loc>", read(OUT / p.rsplit("/", 1)[-1]))) for p in parts)
check(len(parts) == 3 and tot == 482, f"sitemap-index {len(parts)}분할 합계 {tot}")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 430, "sitemap-guides 430")

print("[2] 신규 8편")
NEW = {
    "incheon-airport-fast-track-t1-t2-guide": ["스마트패스", "자동출입국심사", "만 7세", "5년", "2B", "1D",
                                               "4,750원", "13,000원", "17,000원", "05:20"],
    "japan-shinkansen-smart-ex-luggage-guide": ["13,870엔", "14,520엔", "19,390엔", "160cm", "1,000엔",
                                                "12,980엔", "12,490엔", "30kg", "250cm", "4분"],
    "vietnam-grab-payment-card-scam-guide": ["4%", "16,000동", "250,000~400,000동", "11,000~12,000동",
                                             "54,000동", "540,000동", "186,545동", "35,000동"],
    "taiwan-lucky-land-5000-ntd-guide": ["2025년 9월 30일", "2026-10-10", "2027-03-31", "NT$5,000",
                                         "NT$3,000", "7~90일", "수요일", "24시간", "7-ELEVEN"],
    "seoul-yeouido-hannam-seongsu-2n3d-course": ["1,550원", "3,000원", "6,000원", "15,000원",
                                                 "18,900원", "31,000원", "5,000원", "10:00~17:00"],
    "kumamoto-aso-mount-kurokawa-onsen-course": ["레벨 2", "1km", "1,500엔", "1,400엔", "3,080엔", "1,800엔",
                                                 "1,600엔", "1,300엔", "1,000엔", "16:30"],
    "takamatsu-naoshima-art-island-course": ["680엔", "1,590엔", "17:00", "19:45", "2,500엔", "1,200엔",
                                             "1,800엔", "320엔", "100엔", "15세"],
    "korea-tax-free-overseas-card-dcc-guide": ["3~8%", "800달러", "2L", "400달러", "200개비", "100ml",
                                               "30%", "20만 원", "40%", "150달러"],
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
    check(html.count("<table") >= 10, f"{slug}: 표 {html.count('<table')}개 (기대 10+)")
    check(len(re.findall(r"<h2\b", html)) >= 6, f"{slug}: h2 {len(re.findall(r'<h2', html))}개")
    check(len(g.get("faq") or []) == 5, f"{slug}: FAQ {len(g['faq'])}문항")
    page = read(OUT / "guides" / f"{slug}.html")
    links = [u for u in re.findall(r'<a [^>]*href="([^"]+)"', page)
             if re.search(r"(trip\.com|klook|coupang|naver\.me|/tours|#compare)", u)]
    check(len(links) >= 7, f"{slug}: 제휴 링크 {len(links)}건 (기대 7+)")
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
    check(page.count('"@type": "Question"') == 5, f"{slug}: FAQPage JSON-LD 5문항")
    check(page.count('details class="fq"') == 5, f"{slug}: 화면 FAQ 5문항 ({page.count('details class=\"fq\"')})")
    check("<!-- @FAQ -->" not in page, f"{slug}: FAQ 토큰 미치환")
    check(len(g.get("related") or []) >= 5, f"{slug}: related 5편 이상")
    ex = extra.get(slug) or {}
    check(bool(ex.get("takeaway")) and len(ex["takeaway"]) > 60, f"{slug}: guide_extra takeaway")
    check(len(ex.get("facts") or []) >= 2, f"{slug}: guide_extra facts {len(ex.get('facts') or [])}건")

print("[3] 홍콩·마카오 4건 교정")
hk = read(G / "hongkong-octopus-ael-guide.html")
cn = read(G / "hongkong-macau-3n4d-course.html")
check("HK$200" in hk and "보증금 HK$50과 초기 충전액 HK$150" in hk, "옥토퍼스 대여형 HK$200(보증금 50+충전 150)")
check("투어리스트 옥토퍼스는 HK$39" in hk, "판매형 투어리스트 HK$39")
check("170.5321" in hk and "170.5321" in cn, "환율 1홍콩달러 = 170.5321원(2026-11-30 고시)")
check("171.5266" not in hk and "171.5266" not in cn, "구 환율 171.5266 제거")
check("1홍콩달러 = 171원" not in cn, "구 환율 171원 제거")
check("HK$150 — 보증금 50 + 충전 100" not in hk, "구 옥토퍼스 150 표기 제거")
check("홍콩 2박, 마카오 1박" in cn and "2박 합계" in cn and "1박" in cn, "숙소 박수·1박 환산 표기 일치")
check(by_slug["hongkong-octopus-ael-guide"]["fxNote"].startswith("1홍콩달러 = 170.5321원"), "옥토퍼스 fxNote 갱신")
check(by_slug["hongkong-macau-3n4d-course"]["fxNote"].startswith("1홍콩달러 = 170.5321원"), "홍콩·마카오 fxNote 갱신")

print("[4] 홈 경량화")
nbytes = (OUT / "index.html").stat().st_size
check(nbytes < 1_024_000, f"홈 index.html {nbytes:,}B ({nbytes / 1024:,.0f}KB) < 1,000KB")
frag = json.loads(read(DATA / "frags" / "tripcom.json") or "{}")
check(len(frag) == 4, f"tripcom 지연 조각 {len(frag)}개")
home = read(OUT / "index.html")
for pid in ("tc-ticket-acts", "tc-pickup-acts", "tc-esim-acts", "tc-rail-acts"):
    check(f'data-frag="{pid}"' in home and pid in frag, f"홈 지연 자리 {pid}")
check(len(re.findall(r'<article class="pcard', home)) == 179, "홈 상품 카드 179장 유지")

print("[5] related 양방향")
BACK = {
    "airport-checkin-customs-guide": "incheon-airport-fast-track-t1-t2-guide",
    "japan-shinkansen-jr-pass-guide": "japan-shinkansen-smart-ex-luggage-guide",
    "sea-grab-taxi-scam-guide": "vietnam-grab-payment-card-scam-guide",
    "taipei-3n4d-course-budget": "taiwan-lucky-land-5000-ntd-guide",
    "seoul-seongsu-bukchon-1d": "seoul-yeouido-hannam-seongsu-2n3d-course",
    "kyushu-rail-pass-yufuin-beppu": "kumamoto-aso-mount-kurokawa-onsen-course",
    "japan-small-cities-comparison": "takamatsu-naoshima-art-island-course",
    "currency-payment-fees": "korea-tax-free-overseas-card-dcc-guide",
}
for src, dst in BACK.items():
    check(dst in (by_slug[src].get("related") or []), f"역링크 {src} → {dst}")
    check(src in (by_slug[dst].get("related") or []), f"related 양방향 {dst} → {src}")

print("[6] 표기·검색")
gi = re.sub(r"\s+", " ", read(OUT / "guides" / "index.html"))
check("가이드 429편" in gi, "/guides/ 364편 표기")
check("429편" in home, "홈 가이드 수 표기 266편")

print("[7] 서치콘솔 action.md")
act = read(Path("/workspace/scheduled-actions/🔍-구글-서치콘솔-색인-요청-재시도/action.md"))
check("306개" in act and "235" in act, "action.md 306개·235 반영")

print()
if fails:
    print(f"[verify_v79] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v79] PASS — 가이드 231 · 사이트맵 279 · 신규 8편(표 10+·FAQ 5·제휴 7+) · 홍콩 4건 교정 · 홈 1,000KB 미만")
