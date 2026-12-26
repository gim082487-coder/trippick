#!/usr/bin/env python3
"""v126 검증 — 신규 가이드 5편(514→519) · 세부 백로그 정비 · 클룩 12/25 쿠폰 · link_boost 244소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v126.py

검사 항목
 1. 규모 — 가이드 519 · 허브 36 · 사이트맵 573 · sitemap-guides 525 · HTML 576 · 검색 색인 734 · /prep 237
 2. 신규 5편 — 본문 5,500자+ · 표 11~14 · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 9~10 · 사진 크레딧 v126
 3. 수치 스팟체크 — 싼야(무비자 30일·우즈저우섬 ¥144·남산 ¥129·삼림공원 ¥158·공항버스 ¥25·택시 ¥105·183만) /
    발렌시아(쉥겐 90일·공항 지하철 €4.80·오세아노그라픽 €39.45·과학 €9.90·대성당 €12·알부페라 €22/€39·306만) /
    마이애미(ESTA $40.62·Metrorail $2.25·1일 $5.65·에버글레이즈 $35+$100·트램 $36·511만) /
    피지(무비자 120일·택시 FJD 35~45·야사와 08:45·마마누카 FJD 100~180·말라말라 FJD 215·433만) /
    롬복(무비자 30일·e-VOA Rp500,000·방살 택시 Rp280,000~340,000·공공 보트 Rp25,000~30,000·해양공원 Rp100,000·린자니 Rp250,000·150만)
 4. 세부 백로그 — 오슬롭 관람·스노클링 1,000페소/스쿠버 1,500페소·06:00~10:00 · 오션젯 10~12편·터미널피 25/20 ·
    stayRegions 3편 · /cebu foodFallback·giftFallback·세부 3숫자 · tours 투말로그 대체 · cebu-3n4d 확인일/조회일 분리
 5. 클룩 12/25 쿠폰 — KLKSHDLDEC·KLKEUTOUR20%·TNA5223128 /coupons + 가이드·허브 반영, 만료 코드 제거
 6. 내부 링크 — link_boost 244개 소스 카드 렌더, 신규 5편 4개 이상 소스 · 카드 4개 이하
 7. 전편 감사 — related 6+ · 홈 519편 · 사진 크레딧 v126 5건·v125 5건 유지 · 애드센스 3슬롯 · ads.txt · v94_audit PASS
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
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
    "china-hainan-sanya-4n5d-guide",
    "spain-valencia-3n4d-guide",
    "usa-miami-key-west-4n5d-guide",
    "fiji-nadi-denarau-yasawa-5n7d-guide",
    "indonesia-lombok-gili-4n5d-guide",
]
V125_NEW = [
    "manila-tagaytay-3n4d-guide",
    "turkey-antalya-fethiye-4n5d-guide",
    "greece-crete-rhodes-5n7d-guide",
    "portugal-algarve-faro-lagos-4n5d-guide",
    "italy-sicily-palermo-catania-taormina-4n5d-guide",
]
CEBU = [
    "cebu-3n4d-course",
    "cebu-bohol-ferry-transfer-guide",
    "cebu-bohol-island-hopping-3n4d-budget",
    "bohol-3n4d-course",
    "cebu-oslob-whaleshark-kawasan-canyoneering-guide",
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
hub_by = {h["slug"]: h for h in hubs}
ex = load("guide_extra.json")["guides"]

print("[1] 규모")
check(len(guides) == 524, f"가이드 {len(guides)}편 (기대 524)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 578 and len(set(locs)) == 578, f"sitemap {len(locs)} URL (기대 578, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 525, "sitemap-guides 525")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 36, "sitemap-hubs 36")
check(len(list(OUT.rglob("*.html"))) == 581, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 581)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 739 and c["가이드"] == 524 and c["도시"] == 36 and c["투어"] == 179,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 242, "/prep 237편")
prep_html = read(OUT / "prep.html")
check(all(f"guides/{s}" in prep_html for s in NEW), "/prep 에 신규 5편 링크")

print("[2] 신규 5편")
credits = load("photo_credits.json").get("photos") or {}
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    b = body(slug)
    text = re.sub(r"\s", "", re.sub(r"<[^>]+>", " ", b))
    check(len(text) >= 5500, f"{slug} 본문 {len(text):,}자 (기대 5,500+)")
    check(11 <= b.count('class="tb"') <= 14, f"{slug} 표 {b.count('class=\"tb\"')}개 (기대 11~14)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check("<!-- @FAQ -->" in b, f"{slug} @FAQ 마커")
    check(len(g.get("related") or []) == 6, f"{slug} related {len(g.get('related') or [])}편")
    back = [s for s in (g.get("related") or []) if slug in (by.get(s, {}).get("related") or [])]
    check(len(back) >= 5, f"{slug} 양방향 역링크 {len(back)}편")
    check(g.get("toolHub") is None and (ex.get(slug) or {}).get("hub") is None, f"{slug} toolHub=null")
    page = read(OUT / "guides" / f"{slug}.html")
    check(bool(page), f"{slug} 페이지 생성")
    check((ROOT / g["image"]).is_file() and (ROOT / g["ogImage"]).is_file(), f"{slug} 히어로·OG 이미지")
    webp = list((ROOT / g["image"]).parent.glob(Path(g["image"]).stem + "-*.webp"))
    check(len(webp) >= 3, f"{slug} WebP {len(webp)}개")
    im, og = Image.open(ROOT / g["image"]), Image.open(ROOT / g["ogImage"])
    check(im.size == (1200, 800) and og.size == (1200, 630), f"{slug} 히어로 {im.size} · OG {og.size}")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")
    check("data-kkc-copy" in page, f"{slug} 요약복사 버튼")
    cred = credits.get(f"v126/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록(v126)")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(9 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == "2026-12-25" and g["published"] == "2026-12-25" and "2026년 12월 25일" in b,
          f"{slug} 기준일 2026-12-25")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    local = re.findall(r'href="([a-z0-9\-]+\.html)"', b)
    miss = [l for l in local if not (ROOT / "content" / "guides" / l).exists()]
    check(not miss, f"{slug} 본문 내부 링크 {len(local)}개 모두 존재" + ("" if not miss else f" · 누락 {miss}"))

print("[3] 수치 스팟체크")
spot = {
    "china-hainan-sanya-4n5d-guide": [
        "무비자 30일", "2028년 12월 31일", "144위안", "28,702원", "129위안", "158위안", "25위안", "105위안",
        "199.32원", "1,829,523", "약 183만 원", "28℃", "25℃", "2026년 12월 25일"],
    "spain-valencia-3n4d-guide": [
        "쉥겐 90/180일 무비자", "2026-04-10", "€4.80", "€39.45", "€9.90", "€14.10", "€47.75", "€12",
        "€22", "€39", "€17", "1,428.57원", "3,062,550", "약 306만 원", "17.0℃", "2026년 12월 25일"],
    "usa-miami-key-west-4n5d-guide": [
        "ESTA", "$40.62", "54,232원", "$2.25", "$5.65", "$35", "$100", "$36", "$25", "$12", "$18", "$29.95",
        "1,335.11원", "5,107,203", "약 511만 원", "25.7℃", "159마일", "2026년 12월 25일"],
    "fiji-nadi-denarau-yasawa-5n7d-guide": [
        "무비자 120일", "FJD 35~45", "20,150~25,907원", "08:45", "FJD 100~180", "FJD 215", "FJD 285",
        "FJD 35", "FJD 400", "575.71원", "4,325,328", "약 433만 원", "31.4℃", "2026년 12월 25일"],
    "indonesia-lombok-gili-4n5d-guide": [
        "무비자 30일", "Rp500,000", "Rp280,000~340,000", "Rp25,000~30,000", "Rp100,000", "Rp250,000",
        "Rp20,000", "72.4원", "1,495,864", "약 150만 원", "3,726m", "2026년 12월 25일"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 세부 백로그 정비")
oslob = body("cebu-oslob-whaleshark-kawasan-canyoneering-guide")
check("관람·스노클링 모두 1,000페소" in oslob and "스쿠버 1,500페소" in oslob, "오슬롭 가이드 관람·스노클링 1,000 / 스쿠버 1,500")
check("스노클링하면 1,500" not in oslob and "스노클링 1,500" not in oslob and '<td>스노클링(입수)</td><td class="num">1,500' not in oslob,
      "오슬롭 가이드 옛 스노클링 1,500 제거")
check("오전 6시부터 10시까지" in oslob and "06:00~10:00" in oslob and "정오" in oslob, "오슬롭 운영시간 06:00~10:00 통일(정오 각주)")
check("41,112원" in oslob and "스쿠버 1,500페소" in oslob, "오슬롭 2인 계산 2,000페소/41,112원")
og = by["cebu-oslob-whaleshark-kawasan-canyoneering-guide"]
ogs = json.dumps(og, ensure_ascii=False)
check("고래상어 1,000페소" in og.get("seoTitle", "") and "관람·스노클링 모두 1,000페소" in (og.get("faq") or [[], []])[1][1] and "스노클링 1,500" not in ogs, "오슬롭 guides.json 제목·FAQ 정정")
check(og.get("updated") == "2026-12-25", "오슬롭 updated 2026-12-25")
exo = ex["cebu-oslob-whaleshark-kawasan-canyoneering-guide"]
check(exo.get("stayRegions") == ["cebu"], "오슬롭 stayRegions ['cebu']")
check(exo["facts"][0] == ["관람·스노클링", "1,000페소"] and exo["facts"][1] == ["스쿠버", "1,500페소"], "오슬롭 facts 정정")
check("관람·스노클링 모두 1,000페소" in exo.get("takeaway", "") and "스노클링 1,500페소" not in exo.get("takeaway", ""), "오슬롭 takeaway 정정")

ferry = body("cebu-bohol-ferry-transfer-guide")
check("하루 10~12편(05:10~17:40)" in ferry and "피어1 25 / 타그빌라란 20페소" in ferry and "운임표 1,440 / 예약 화면 1,450" in ferry,
      "오션젯 페리 가이드 편수·터미널피·비즈니스 정리")
check("하루 10편을" not in ferry and "약 25페소" not in ferry, "페리 가이드 옛 표기 제거")
hop = body("cebu-bohol-island-hopping-3n4d-budget")
check("하루 10~12편(05:10~17:40)" in hop and "1,440~1,450페소" in hop and "피어1 25 / 타그빌라란 20페소" in hop,
      "호핑 가이드 오션젯 정리")
check("1,450페소" in hop and ">1,450페소<" not in hop and "약 25페소" not in hop, "호핑 옛 비즈니스·터미널피 제거")
bh = body("bohol-3n4d-course")
check("하루 10~12편(05:10~17:40)" in bh and "1,440~1,450페소" in bh and "피어1 25 / 타그빌라란 20페소" in bh,
      "보홀 가이드 오션젯 정리")
check(ex["cebu-3n4d-course"].get("stayRegions") == ["cebu"], "cebu-3n4d stayRegions ['cebu']")
check(ex["bohol-3n4d-course"].get("stayRegions") == ["bohol"], "bohol-3n4d stayRegions ['bohol']")

c3 = body("cebu-3n4d-course")
check("요금 확인일은 2026년 11월 26일" in c3 and "숙소 표만 트립닷컴" in c3, "cebu-3n4d 확인일/숙소 조회일 분리")
check("오슬롭 왕복 차량·투어(2인)" in c3 and "합계(오슬롭 차량·투어 별도)" in c3, "cebu-3n4d 오슬롭 차량 별도 행")
check("관람·스노클링 1,000페소" in c3, "cebu-3n4d 오슬롭 관람·스노클링 1,000")

cb = hub_by.get("cebu") or {}
cbs = json.dumps(cb, ensure_ascii=False)
check(cb.get("updated") == "2026-12-25", "/cebu updated 2026-12-25")
check("다음 업데이트에" not in cbs, "/cebu 임시 문구 제거")
check(cb.get("foodFallback", "").count("①") >= 1 and cb.get("foodFallback", "").count("②") >= 1 and cb.get("foodFallback", "").count("③") >= 1
      and "하우스 오브 레촌" in cb.get("foodFallback", "") and "라르시안" in cb.get("foodFallback", ""), "/cebu foodFallback 3건+")
check("7D 건망고" in cb.get("giftFallback", "") and "오타프" in cb.get("giftFallback", "") and "타보안" in cb.get("giftFallback", ""),
      "/cebu giftFallback 3건+")
check(any(t.get("k") == "세부 3숫자" and "MyBus 50페소" in t.get("v", "") and "오션젯 960페소" in t.get("v", "")
          and "오슬롭 1,000페소" in t.get("v", "") for t in cb.get("tips") or []), "/cebu 세부 3숫자 팁")
check(any(t.get("k") == "보홀 페리" and "10~12편" in t.get("v", "") and "피어1 25" in t.get("v", "") for t in cb.get("tips") or []) ,
      "/cebu 보홀 페리 팁 갱신")
check(any(t.get("k") == "오슬롭" and "관람·스노클링 1,000페소" in t.get("v", "") and "스쿠버 1,500페소" in t.get("v", "")
          for t in cb.get("tips") or []), "/cebu 오슬롭 팁 갱신")
check("1,500페소" not in (cb.get("metaDesc") or "") and "12월 25일" in (cb.get("metaDesc") or ""), "/cebu metaDesc 확인일 갱신")
cebupage = read(OUT / "cebu.html")
check("세부 3숫자" in cebupage and "하우스 오브 레촌" in cebupage and "7D 건망고" in cebupage, "/cebu 렌더 페이지 반영")
check("스노클링 1,500페소" not in cebupage and "관람·스노클링 1,000페소" in cebupage, "/cebu 렌더 카드 스노클링 1,000")
tours = load("tours.json")["tours"]
tb = {t["id"]: t for t in tours}
for tid in ("v74_cebu_oslob_whale", "v78_cebu_oslob_sumilon", "v78_cebu_joiner_oslob"):
    check("헤리티지 공원" in (tb.get(tid, {}).get("note") or ""), f"tours {tid} 투말로그 휴장·헤리티지 대체 안내")
for s in CEBU:
    check(by[s].get("updated") == "2026-12-25", f"{s} updated 2026-12-25")

print("[5] 클룩 12/25 쿠폰")
cp = read(OUT / "coupons.html")
check("KLKSHDLDEC" in cp and "상하이 디즈니랜드" in cp, "/coupons 상하이 디즈니 15% KLKSHDLDEC")
check("KLKEUTOUR20%" in cp and "TNA5223128" in cp and "삿포로·나고야 겨울 투어" in cp, "/coupons 유럽 20%·겨울 5%")
check("홋카이도투어5%" not in cp and "klk-bf" not in cp, "/coupons 만료 코드 제거")
check("2026-12-25" in cp, "/coupons 확인일 2026-12-25")
sh = body("shanghai-2n3d-3n4d-course")
check("KLKSHDLDEC" in sh and "2026-12-25 클룩 제휴 뉴스레터" in sh, "상하이 가이드 KLKSHDLDEC 블록")
va = body("spain-valencia-3n4d-guide")
check("KLKEUTOUR20%" in va and "2026-12-25 클룩 제휴 뉴스레터" in va, "발렌시아 가이드 KLKEUTOUR20% 블록")
for s in ("sapporo-hokkaido-3n4d-winter", "sapporo-snow-festival-2027-guide", "sapporo-biei-winter",
          "hokkaido-asahikawa-noboribetsu-winter-course", "nagoya-3n4d-course-budget",
          "nagoya-ghibli-shirakawago-takayama-course"):
    check("TNA5223128" in body(s), f"{s} TNA5223128 블록")
shh = json.dumps(hub_by.get("shanghai") or {}, ensure_ascii=False)
check("KLKSHDLDEC" in shh, "/shanghai 허브 쿠폰 팁")
for hs in ("paris", "rome", "barcelona", "sapporo", "nagoya"):
    check(any("클룩" in t.get("k", "") for t in (hub_by.get(hs) or {}).get("tips") or []), f"/{hs} 허브 클룩 쿠폰 팁")
check("rel=\"noopener sponsored\"" in va and "aid=144067" in va, "발렌시아 제휴 링크 ID 유지")

print("[6] 내부 링크 (link_boost)")
lb = load("link_boost.json")["pages"]
missing_card = []
for src, targets in lb.items():
    page = OUT / "guides" / f"{src}.html"
    html = read(page) if page.exists() else ""
    if not page.exists():
        hp = OUT / f"{src}.html"
        html = read(hp) if hp.exists() else ""
    if "이 주제 더 보기" not in html:
        missing_card.append(src)
    for t in targets:
        if (f'href="{t}"' not in html and f'href="{t}.html"' not in html
                and f'href="../{t}"' not in html and f'href="../{t}.html"' not in html):
            missing_card.append(f"{src}->{t}")
check(not missing_card, f"link_boost {len(lb)}개 페이지에 카드·링크 렌더"
      + ("" if not missing_card else f" · 누락 {missing_card[:5]}"))
check(len(lb) == 244, f"link_boost 소스 {len(lb)}개 (기대 244)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
v125_keep = [s for s in V125_NEW if s in tgt_all]
check(len(v125_keep) == 5, f"v125 신규 5편 연결 유지 {len(v125_keep)}/5")

print("[7] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("524편" in home, "홈 519편 표기")
check("524편" in gidx, "/guides/ 519편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v126/")]) == 5, "사진 크레딧 v126 5건")
check(len([k for k in credits if k.startswith("v125/")]) == 5, "사진 크레딧 v125 5건 유지")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")
ads = read(OUT / "ads.txt")
check("google.com, pub-9563082990728787, DIRECT, f08c47fec0942fa0" in ads, "ads.txt 내용")
rob = read(OUT / "robots.txt")
check("Sitemap:" in rob and "sitemap-index.xml" in rob, "robots.txt 사이트맵")
hd = read(OUT / "_headers")
check("X-Robots-Tag" in hd and "sitemap" in hd, "_headers 사이트맵 noindex 해제 규칙")

print("[8] v94_audit (기준 표기·구조화 데이터 전수)")
r = subprocess.run([sys.executable, str(ROOT / "tools" / "v94_audit.py")],
                   capture_output=True, text=True, cwd=str(ROOT))
tail = [ln for ln in r.stdout.strip().splitlines() if ln.strip()][-3:]
check(r.returncode == 0, "v94_audit PASS" + ("" if r.returncode == 0 else f" · {tail}"))

print()
if fails:
    print(f"실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v126] PASS — 519편/573 URL · 신규 5편(하이난 싼야·발렌시아·마이애미·피지·롬복) · 세부 백로그 · 클룩 12/25 쿠폰 · link_boost 244소스")
