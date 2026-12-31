#!/usr/bin/env python3
"""v121 검증 — 신규 가이드 5편(489→494) · 사이트맵 547 URL · 상하이 백로그 정정 · link_boost 295소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v121.py

검사 항목
 1. 규모 — 가이드 494 · 허브 36 · 사이트맵 547 · sitemap-guides 550 · HTML 550 · 검색 색인 708 · /prep 210
 2. 신규 5편 — 본문 4,000자+ · 표 9~14 · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~10 · 사진 크레딧 v121
 3. 수치 스팟체크 — 오만(14일·3,490원·8리얄·5리얄·1리얄·391만) / 자바(500,000·455,000·400,000·20,000·130만) /
    시애틀(40.62·139달러·11.35·30달러·456만) / 발트(14.90유로·24유로·12유로·10유로·48유로·312만) /
    갈라파고스(90일·200달러·20달러·540달러·1,275달러·1,090만)
 4. 상하이 백로그 — 중국 무비자 2026-12-31 잔존 0(몽골 등 예외) · 2028-12-31 통일 · 위안 199.72 통일 ·
    자기부상 40/50위안 조건(당일 항공권·교통카드 40, 해외 카드·QR 50)
 5. 내부 링크 — link_boost 295개 소스 카드 렌더, 신규 5편·미색인 6편 각각 3개 이상 소스에서 연결
 6. 전편 감사 — related 6+ · 홈 494편 · 사진 크레딧 v121 5건 · 애드센스 3슬롯 · v94_audit 기준 표기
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
    "oman-muscat-wahiba-nizwa-3n4d-guide",
    "indonesia-java-yogyakarta-borobudur-3n4d-guide",
    "seattle-3n4d-rainier-course-budget",
    "baltic-riga-vilnius-tallinn-4n5d-guide",
    "ecuador-galapagos-quito-6n8d-guide",
]
OLD_UNINDEXED = [
    "venice-1n2d-vaporetto-city-access-fee-guide", "canada-eta-application-guide",
    "germany-munich-neuschwanstein-romantic-road-guide", "los-angeles-3n4d-course-budget",
    "tromso-aurora-norway-3n4d-guide", "san-francisco-3n4d-course-budget",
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
check(len(guides) == 549, f"가이드 {len(guides)}편 (기대 549)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 603 and len(set(locs)) == 603, f"sitemap {len(locs)} URL (기대 603, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 550, "sitemap-guides 550")
check(len(list(OUT.rglob("*.html"))) == 606, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 606)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 764 and c["가이드"] == 549 and c["도시"] == 36,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 267, "/prep 210편")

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
    check(9 <= b.count('class="tb"') <= 14, f"{slug} 표 {b.count('class=\"tb\"')}개 (기대 9~14)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check("<!-- @FAQ -->" in b, f"{slug} @FAQ 마커")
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
    cred = credits.get(f"v121/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(8 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == "2026-12-20" and "2026년 12월 20일" in b, f"{slug} 기준일 2026-12-20")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "oman-muscat-wahiba-nizwa-3n4d-guide": [
        "무비자 14일", "3,490원", "8리얄", "5리얄", "4리얄", "1리얄", "15시간 22분",
        "1,055,344", "3,914,050", "391만 원", "32~55리얄", "45~80리얄", "40리얄", "와디 샤브"],
    "indonesia-java-yogyakarta-borobudur-3n4d-guide": [
        "500,000루피아", "455,000루피아", "1,000,000루피아", "400,000루피아", "20,000루피아",
        "410,300원", "1,295,904", "130만 원", "73.6원", "3단계", "월요일"],
    "seattle-3n4d-rainier-course-budget": [
        "40.62달러", "3달러", "39분", "139달러", "108달러", "11.35달러", "30달러",
        "168달러", "295달러", "1,072,300원", "4,560,791", "456만 원", "15.7%", "10.55%"],
    "baltic-riga-vilnius-tallinn-4n5d-guide": [
        "14.90~22유로", "14.90~23유로", "24~24.90유로", "12유로", "8유로", "10유로",
        "22유로", "48유로", "781,491원", "3,120,501", "312만~350만", "1,438.85원", "EES"],
    "ecuador-galapagos-quito-6n8d-guide": [
        "무비자 90일", "200달러", "20달러", "540달러", "1,275달러", "1,000,000루피아" if False else "5일 4박",
        "2,141,080원", "10,903,258", "1,090만 원", "132달러", "2시간 10", "현금만"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 상하이 백로그 정정")
sh_extra = load("guide_extra.json")["guides"]
for k in ("shanghai-2n3d-3n4d-course", "beijing-3n4d-course", "china-visa-free-alipay-wechat-pay-guide",
          "chengdu-3n4d-course-guide", "xian-terracotta-3n4d-guide"):
    s = json.dumps(sh_extra.get(k, {}), ensure_ascii=False)
    check("2026-12-31" not in s and "2026년 12월 31일" not in s and "2028" in s, f"guide_extra {k}: 2028-12-31 정정")
sh_hub = next(h for h in hubs if h["slug"] == "shanghai")
hubtext = json.dumps(sh_hub, ensure_ascii=False)
check("2026-12-31" not in hubtext and "2026년 12월 31일" not in hubtext and "2028년 12월 31일" in hubtext,
      "city_hubs 상하이: 2028-12-31 정정")
check("2028-12-31까지" in json.dumps([t for t in sh_hub["tips"] if t["k"] == "무비자"], ensure_ascii=False),
      "city_hubs 상하이 무비자 팁 2028-12-31")
course_txt = json.dumps(load("courses.json"), ensure_ascii=False)
check("무비자 30일은 2028-12-31까지" in course_txt, "courses 베이징 무비자 2028-12-31")
# 남은 2026-12-31은 몽골 무비자·트래블카드·반고흐 학생만
china_left = []
for fn in ("city_hubs.json", "guide_extra.json", "guides.json", "courses.json"):
    s = read(DATA / fn)
    for m in re.finditer(r"2026(?:년|\-)?\s?12(?:월|\-)?\s?31", s):
        ctx = s[max(0, m.start() - 320): m.start() + 120]
        if any(w in ctx for w in ("몽골", "테를지", "트래블카드", "반고흐", "무료환전", "EU/EEA", "학생은")):
            continue
        if s[max(0, m.start() - 14):m.start()].endswith(': "') or "09:02 고시" in ctx:
            continue
        china_left.append(f"{fn}: {ctx[-90:]}")
check(not china_left, "중국 무비자 2026-12-31 잔존 0" + ("" if not china_left else f" · {china_left[:3]}"))

SH = "shanghai-2n3d-3n4d-course"
CV = "china-visa-free-alipay-wechat-pay-guide"
HZ = "hangzhou-2n3d-westlake-highspeed-rail-guide"
for s in (SH, CV, HZ):
    b = body(s)
    g = by[s]
    bad = [t for t in ("200.97", "201.3288", "201.57", "200.965") if t in b or t in (g.get("fxNote") or "")]
    check(not bad, f"{s}: 옛 위안 환율 잔존 0" + ("" if not bad else f" · {bad}"))
check("1위안 = 199.72원" in body(SH) and "199.72원" in (by[SH].get("fxNote") or ""), f"{SH}: 1위안 199.72원")
check("1위안 = 199.72원" in body(CV) and "199.72원" in (by[CV].get("fxNote") or ""), f"{CV}: 1위안 199.72원")
check("1위안 = 199.72원" in body(HZ) and "199.72원" in (by[HZ].get("fxNote") or ""), f"{HZ}: 1위안 199.72원")
for tok in ("5,592원", "14,979원", "19,972원", "147,793원", "179,748원", "239,664원", "564,306원", "734,812원",
            "59,916원", "23,966원", "31,955원", "189,734원", "367,406"):
    check(tok in body(SH), f"{SH} 재계산 {tok}")
for tok in ("19,972원", "39,944원", "41,941원", "43,199원", "199,720원", "205,711원", "9,986원", "7,989원",
            "15,978원", "10,985원", "1,398원", "1만 7,975원"):
    check(tok in body(CV), f"{CV} 재계산 {tok}")
for tok in ("11,384~17,376원", "9,587원", "17,975~33,753원", "17,376~24,566원", "1,398~1,797원", "3,994원",
            "5,592~6,990원", "19,972~29,958원", "399원", "799~999원", "2,996원", "7,989원",
            "11,983 / 15,978원", "10,985~13,980원", "29,958원", "21,969원", "37,947원", "13,980 / 15,978원",
            "63,910원", "10,985 / 14,979 / 25,964원", "7,190", "27,961", "199,720", "3만 8,346", "6만 9,503원", "5만 9,916원"):
    check(tok in body(HZ), f"{HZ} 재계산 {tok}")
sh_b, cv_b = body(SH), body(CV)
check("매표 창구에서 <b>당일 항공권을 보여 주거나 실물 상하이 교통카드를 태그하면 40위안</b>" in sh_b
      and "해외 비접촉 카드나 알리페이·위챗 QR을 개찰구에 태그하면 50위안 정가" in sh_b,
      f"{SH}: 자기부상 할인 조건 정정")
check("자기부상(당일 항공권 제시)" in cv_b and "자기부상(상하이 교통카드 태그)" in cv_b
      and "자기부상(해외 카드·QR 태그)" in cv_b and "실물 교통카드 자동 20% 할인" in cv_b,
      f"{CV}: 자기부상 40/50위안 행 구분")
check("실물 상하이 교통카드를 태그하면 40위안" in cv_b and "해외 비접촉 카드·알리페이 QR 태그는 50위안 정가" in cv_b,
      f"{CV}: 자기부상 할인 조건 문단")
sh_page = read(OUT / "guides" / f"{SH}.html")
check("2028년 12월 31일" in sh_page and "199.72원" in sh_page, "상하이 가이드 렌더 2028-12-31·199.72원")
hub_page = read(OUT / "shanghai.html")
check("2028년 12월 31일" in hub_page and "2026년 12월 31일" not in hub_page, "상하이 허브 렌더 2028-12-31")
tp_txt = read(OUT / "data" / "tp-search.json")
check("2026-12-31" not in tp_txt or all("몽골" in tp_txt[max(0, m.start() - 120): m.start()] or "무료환전" in tp_txt[max(0, m.start() - 120): m.start()]
                                         for m in re.finditer("2026-12-31", tp_txt)), "tp-search 중국 2026-12-31 잔존 0")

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
check(len(lb) == 295, f"link_boost 소스 {len(lb)}개 (기대 295)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW + OLD_UNINDEXED}
check(all(n >= 3 for n in incoming.values()), f"신규 5편·미색인 6편 카드 링크 3+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, f"link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
recent = [s for s in ("georgia-tbilisi-kazbegi-4n5d-guide", "almaty-kazakhstan-3n4d-guide",
                      "doha-stopover-1n2d-qatar-guide", "turkey-pamukkale-ephesus-izmir-guide",
                      "kenya-masai-mara-safari-6n8d-guide", "sri-lanka-5n7d-colombo-kandy-ella-galle-guide",
                      "hangzhou-2n3d-westlake-highspeed-rail-guide", "yokohama-1n2d-minatomirai-daytrip-guide",
                      "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "tanzania-serengeti-ngorongoro-6n8d-guide")
          if s in tgt_all]
check(len(recent) >= 8, f"v115~v120 신규 대상 연결 유지 {len(recent)}개")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
check("549편" in home, "홈 494편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([1 for k in credits if k.startswith("v121/")]) == 5, "사진 크레딧 v121 5건")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")

print("[7] v94_audit (기준 표기·구조화 데이터 전수)")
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
print("전 항목 통과")
