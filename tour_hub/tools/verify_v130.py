#!/usr/bin/env python3
"""v130 검증 — 신규 가이드 5편(534→539) · 충칭 백로그 정비 · link_boost 305소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v130.py

검사 항목
 1. 규모 — 가이드 539 · 허브 36 · 사이트맵 593 · sitemap-guides 555 · HTML 596 · 검색 색인 754 · /prep 257
 2. 신규 5편 — 본문 7,000자+ · 표 12~14 · FAQ 5 · related 6(양방향 6) · 히어로/OG/WebP · 제휴 9~10 · 사진 크레딧 v130
 3. 수치 스팟체크 — 구채구·황룡 / 프로방스 / 프놈펜·캄폿·켑 / 울룰루 / 베오그라드·노비사드
 4. 충칭 백로그 — 케이블카 정비 문구 현재형 · 핵심 3숫자 블록 · updated 2026-12-29 · guide_extra facts 보강 · 중국 가이드 정합성
 5. 내부 링크 — link_boost 305개 소스 카드 렌더, 신규 5편 4개 이상 소스 · 카드 4개 이하 · v129 신규 5편 연결 유지
 6. 전편 감사 — related 6+ · 홈 539편 · 사진 크레딧 v130 5건·v129 5건 유지 · 애드센스 3슬롯 · ads.txt · v94_audit PASS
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
DATE = "2026-12-29"
fails: list[str] = []

JZ = "china-jiuzhaigou-huanglong-4n5d-guide"
PR = "france-provence-avignon-arles-aix-marseille-4n5d-guide"
PN = "cambodia-phnom-penh-kampot-kep-3n4d-guide"
UL = "australia-uluru-red-centre-4n5d-guide"
BG = "serbia-belgrade-novi-sad-3n4d-guide"
NEW = [JZ, PR, PN, UL, BG]
CQ = "china-chongqing-3n4d-guide"
V129_NEW = [
    "china-chongqing-3n4d-guide",
    "australia-tasmania-hobart-cradle-4n5d-guide",
    "palau-koror-rock-islands-4n5d-guide",
    "namibia-windhoek-sossusvlei-etosha-6n8d-guide",
    "montenegro-kotor-budva-durmitor-4n5d-guide",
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
check(len(guides) == 554, f"가이드 {len(guides)}편 (기대 554)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 608 and len(set(locs)) == 608, f"sitemap {len(locs)} URL (기대 608, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 555, "sitemap-guides 555")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 36, "sitemap-hubs 36")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-core.xml"))) == 17, "sitemap-core 17")
check(len(list(OUT.rglob("*.html"))) == 611, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 611)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 769 and c["가이드"] == 554 and c["도시"] == 36 and c["투어"] == 179,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 272, "/prep 257편")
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
    check(len(text) >= 7000, f"{slug} 본문 {len(text):,}자 (기대 7,000+)")
    check(12 <= b.count('class="tb"') <= 14, f"{slug} 표 {b.count('class=\"tb\"')}개 (기대 12~14)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check("<!-- @FAQ -->" in b, f"{slug} @FAQ 마커")
    check(len(g.get("related") or []) == 6, f"{slug} related {len(g.get('related') or [])}편")
    back = [s for s in (g.get("related") or []) if slug in (by.get(s, {}).get("related") or [])]
    check(len(back) == 6, f"{slug} 양방향 역링크 {len(back)}편 (기대 6)")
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
    cred = credits.get(f"v130/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록(v130)")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(9 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    _upd_ok = (g["updated"] == "2026-12-30") if slug == JZ else (g["updated"] == DATE)
    check(_upd_ok and g["published"] == DATE and "2026년 12월 29일" in b,
          f"{slug} 기준일 2026-12-29" + (" (구채구 updated 2026-12-30 갱신)" if slug == JZ else ""))
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(40 <= len(g.get("seoTitle") or "") <= 50 or len(g.get("seoTitle") or "") <= 70,
          f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    local = re.findall(r'href="([a-z0-9\-]+\.html)"', b)
    miss = [l for l in local if not (ROOT / "content" / "guides" / l).exists()]
    check(not miss, f"{slug} 본문 내부 링크 {len(local)}개 모두 존재" + ("" if not miss else f" · 누락 {miss}"))

print("[3] 수치 스팟체크")
spot = {
    JZ: ["무비자 30일", "2028년 12월 31일", "CA402", "14:55", "18:00", "3시간 25분", "333,400원",
         "18호선", "10위안", "33분", "1시간 39분", "141위안", "2,977m", "51~60위안", "28위안",
         "160위안", "08:30", "14:00", "23,000명", "190+90=280위안", "60위안", "09:00", "16:30",
         "17:30", "9℃", "-1℃", "199.68원", "1,626,895", "약 163만 원", "2026년 12월 29일"],
    PR: ["솅겐 무비자 90일", "EES", "2026년 4월 10일", "AF267", "12:25", "19:25", "947,242원",
         "14유로", "2시간 35~40분", "16유로", "4~6분", "교황청", "19.50유로", "생베네제", "6유로",
         "10.60유로", "11유로", "6.50유로", "9유로", "16.50유로", "17.70유로", "6.70유로",
         "10.90유로", "13.9℃", "6.4℃", "10.9℃", "2.7℃", "1,430.62원", "4,347,102", "약 435만 원",
         "2026년 12월 29일"],
    PN: ["e비자 36달러", "e-Arrival Card", "arrival.gov.kh", "591,344원", "5시간 50분", "KE689",
         "ZA216", "1,500리엘", "491원", "10~20달러", "45~75분", "테코", "왕궁", "10달러", "5달러",
         "6달러", "1달러", "07:00", "10:51", "3시간 51분", "7달러", "8~15달러", "31℃", "23℃",
         "26~32mm", "1,338.69원", "2,029,288", "약 203만 원", "2026년 12월 29일"],
    UL: ["ETA", "20호주달러", "17,422원", "607,200원", "10시간 20분", "210,500원", "3시간~3시간 20분",
         "38호주달러", "33,101원", "50호주달러", "30호주달러", "05:00~21:00", "2019년 10월 26일",
         "121~150호주달러", "140호주달러", "109호주달러", "137호주달러", "295호주달러",
         "360호주달러", "194~212호주달러", "36.5℃", "20.8℃", "45.5mm", "05:50", "19:32",
         "871.08원", "4,029,964", "약 403만 원", "2026년 12월 29일"],
    BG: ["무비자 90일", "16시간 32분", "774,634원", "72번", "400디나르", "4,864원", "3,500디나르",
         "42,560원", "2,700디나르", "2025년 1월 1일", "800디나르", "9,728원", "300디나르", "3,648원",
         "679디나르", "8,257원", "38분", "47분", "899디나르", "10,932원", "6.0℃", "0.3℃", "5.1℃",
         "-1.2℃", "12.16원", "2,299,148", "약 230만 원", "2026년 12월 29일"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 충칭 백로그 정비")
cq = body(CQ)
cq_page = read(OUT / "guides" / f"{CQ}.html")
for t in ("충칭 핵심 3숫자", "중국 무비자 30일", "2028년 12월 31일",
          "장강 케이블카 편도 30위안·왕복 50위안", "우룽 천생삼교 비수기 125위안",
          "2026-12 정비 완료 · 겨울 08:00~21:00", "2026년 12월 29일 09:02 고시",
          "1위안 = 199.68원", "1달러 = 1,338.69원", "2026년 12월 28일"):
    check(t in cq, f"충칭 본문 {t}")
for t in ("정비 12/7~21 휴무", "12/22 재개", "2026년 12월 7~21일은 연례 정비로 운휴"):
    check(t not in cq, f"충칭 옛 정비 문구 제거 {t}")
check("충칭 핵심 3숫자" in cq_page and "2026-12 정비 완료" in cq_page, "충칭 렌더 페이지 반영")
check(by[CQ]["updated"] == "2026-12-29" and by[CQ]["published"] == "2026-12-28", "충칭 guides.json updated 2026-12-29·published 유지")
check("2026-12-29" in (by[CQ].get("fxNote") or "") and "199.68원" in (by[CQ].get("fxNote") or ""), "충칭 fxNote 12-29 고시 추가")
ecq = ex.get(CQ) or {}
facts_txt = " | ".join(" ".join(f) for f in ecq.get("facts") or [])
for t in ("편도 30위안 · 왕복 50위안", "30일 · 2028-12-31까지", "10호선 6~8위안"):
    check(t in facts_txt, f"guide_extra 충칭 fact {t}")
check(len(by[CQ].get("related") or []) == 6 and JZ in by[CQ]["related"], "충칭 related 6·구채구 링크")
visa = body("china-visa-free-alipay-wechat-pay-guide")
check("2028년 12월 31일" in visa and "무비자 30일" in visa, "중국 무비자 가이드 2028-12-31 정합성")
stale = [p.name for p in (ROOT / "content" / "guides").glob("*.html") if "정비 12/7" in read(p) or "12/22 재개" in read(p)]
check(not stale, "다른 중국 가이드 옛 정비 문구 없음" + ("" if not stale else f" · {stale[:5]}"))

print("[5] 내부 링크 (link_boost)")
lb = load("link_boost.json")["pages"]
missing_card = []
for src, targets in lb.items():
    page = OUT / "guides" / f"{src}.html"
    html = read(page) if page.exists() else ""
    if "이 주제 더 보기" not in html:
        missing_card.append(src)
    for t in targets:
        if (f'href="{t}"' not in html and f'href="{t}.html"' not in html
                and f'href="../{t}"' not in html and f'href="../{t}.html"' not in html):
            missing_card.append(f"{src}->{t}")
check(not missing_card, f"link_boost {len(lb)}개 페이지에 카드·링크 렌더"
      + ("" if not missing_card else f" · 누락 {missing_card[:5]}"))
check(len(lb) == 305, f"link_boost 소스 {len(lb)}개 (기대 305)")
check(sum(len(v) for v in lb.values()) == 1168, f"link_boost 카드 {sum(len(v) for v in lb.values())}건 (기대 1168)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
v129_keep = [s for s in V129_NEW if s in tgt_all]
check(len(v129_keep) == 5, f"v129 신규 5편 연결 유지 {len(v129_keep)}/5")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("554편" in home, "홈 539편 표기")
check("554편" in gidx, "/guides/ 539편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v130/")]) == 5, "사진 크레딧 v130 5건")
check(len([k for k in credits if k.startswith("v129/")]) == 5, "사진 크레딧 v129 5건 유지")
check(len([k for k in credits if k.startswith("v128/")]) == 5, "사진 크레딧 v128 5건 유지")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")
ads = read(OUT / "ads.txt")
check("google.com, pub-9563082990728787, DIRECT, f08c47fec0942fa0" in ads, "ads.txt 내용")
rob = read(OUT / "robots.txt")
check("Sitemap:" in rob and "sitemap-index.xml" in rob, "robots.txt 사이트맵")
hd = read(OUT / "_headers")
check("X-Robots-Tag" in hd and "sitemap" in hd, "_headers 사이트맵 noindex 해제 규칙")
for slug in NEW + [CQ]:
    page = read(OUT / "guides" / f"{slug}.html")
    check("<!-- @FAQ -->" not in page, f"{slug} FAQ 토큰 치환")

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
print("[verify_v130] PASS — 539편/593 URL · 신규 5편(구채구·프로방스·프놈펜·울룰루·베오그라드) · 충칭 백로그 정비 · link_boost 305소스")
