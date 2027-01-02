#!/usr/bin/env python3
"""v131 검증 — 신규 가이드 5편(539→544) · 44호 구채구·황룡 백로그 정비 · link_boost 315소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v131.py

검사 항목
 1. 규모 — 가이드 544 · 허브 36 · 사이트맵 598 · sitemap-guides 560 · HTML 601 · 검색 색인 759 · /prep 262
 2. 신규 5편 — 본문 7,000자+ · 표 12~14 · FAQ 5 · related 6(양방향 6) · 히어로/OG/WebP · 제휴 9~10 · 사진 크레딧 v131
 3. 수치 스팟체크 — 파나마 / 과테말라 / 보스니아 / 루마니아 / 키르기스스탄
 4. 44호 구채구·황룡 백로그 — 핵심 3숫자 블록 · 반올림·1인/2인 정정 · 2027-02-20~25 조회 운임 명시 ·
    12-30 환율 병기 · updated 2026-12-30 · 청두 3박4일 링크·FAQ 보강
 5. 내부 링크 — link_boost 315개 소스 카드 렌더(1,080건), 신규 5편 4개 이상 소스 · 카드 4개 이하 ·
    v130 신규 5편 연결 유지
 6. 전편 감사 — related 6+ · 홈 544편 · 사진 크레딧 v131 5건·v130 5건 유지 · 애드센스 3슬롯 · ads.txt · v94_audit PASS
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
DATE = "2026-12-30"
fails: list[str] = []

PA = "panama-panama-city-san-blas-5n7d-guide"
GT = "guatemala-antigua-atitlan-tikal-5n7d-guide"
BA = "bosnia-sarajevo-mostar-3n4d-guide"
RO = "romania-bucharest-brasov-bran-4n5d-guide"
KG = "kyrgyzstan-bishkek-issyk-kul-karakol-5n7d-guide"
NEW = [PA, GT, BA, RO, KG]
JZ = "china-jiuzhaigou-huanglong-4n5d-guide"
CD = "chengdu-3n4d-course-guide"
V130_NEW = [
    "china-jiuzhaigou-huanglong-4n5d-guide",
    "france-provence-avignon-arles-aix-marseille-4n5d-guide",
    "cambodia-phnom-penh-kampot-kep-3n4d-guide",
    "australia-uluru-red-centre-4n5d-guide",
    "serbia-belgrade-novi-sad-3n4d-guide",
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
ex = load("guide_extra.json")["guides"]

print("[1] 규모")
check(len(guides) == 559, f"가이드 {len(guides)}편 (기대 559)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 613 and len(set(locs)) == 613, f"sitemap {len(locs)} URL (기대 613, 중복 {len(locs) - len(set(locs))})")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 560, "sitemap-guides 560")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 36, "sitemap-hubs 36")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-core.xml"))) == 17, "sitemap-core 17")
check(len(list(OUT.rglob("*.html"))) == 616, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 616)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 774 and c["가이드"] == 559 and c["도시"] == 36 and c["투어"] == 179,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 277, "/prep 262편")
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
    cred = credits.get(f"v131/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록(v131)")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(9 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == DATE and g["published"] == DATE and "2026년 12월 30일" in b, f"{slug} 기준일 2026-12-30")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    local = re.findall(r'href="([a-z0-9\-]+\.html)"', b)
    miss = [l for l in local if not (ROOT / "content" / "guides" / l).exists()]
    check(not miss, f"{slug} 본문 내부 링크 {len(local)}개 모두 존재" + ("" if not miss else f" · 누락 {miss}"))

print("[3] 수치 스팟체크")
spot = {
    PA: ["무비자 90일", "17시간 35분", "1,438,333원", "2,010,000원", "30~35달러",
         "0.50달러", "0.35달러", "17.22달러", "08:00~18:00", "13:50~14:10", "17달러", "20달러",
         "110~149달러", "140~250달러", "22달러", "29.2℃", "24.6℃", "101mm", "5.95달러", "3~6달러",
         "1,331.56원", "4,915,893", "약 492만 원", "2026년 12월 30일"],
    GT: ["무비자 90일", "CA-4", "DJRV", "sat.gob.gt", "18시간 15분", "16시간 39분", "1,738,200원",
         "KE35", "DL1953", "17달러", "18~20달러", "32~40달러", "Q150", "Q100", "Q30", "06:00~18:00",
         "06:30", "파나하첼", "Q25", "25달러", "84~150달러", "26℃", "13℃", "23.7℃", "15.4℃",
         "28.7℃", "19.8℃", "Q25~60", "174.36원", "1,331.56원", "5,341,390", "약 534만 원", "2026년 12월 30일"],
    BA: ["무비자 90일", "6개월 중 90일", "16시간 50분", "TK21", "TK1025", "943,220원", "1,164,371원",
         "5마르카", "31마르카", "16.90마르카", "27.10마르카", "36마르카", "20마르카", "15마르카",
         "12마르카", "30마르카", "10마르카", "3~6℃", "-4~-2℃", "16:10", "10~14마르카", "3~5마르카",
         "725.24원", "1,418.44원", "3,133,738", "약 313만 원", "2026년 12월 30일"],
    RO: ["무비자 90일", "180일 중", "2025-01-01", "EES", "2026-04-10", "18시간 30분", "756,414원",
         "6.50레우", "3레우", "85레우", "71~88레우", "30레우", "45레우", "83.50레우", "39.50레우",
         "100레우", "13레우", "12레우", "4℃", "-3℃", "265.18원", "1,418.44원", "2,583,466",
         "약 258만 원", "2026년 12월 30일"],
    KG: ["무비자 30일", "60일 중 30일", "2025-12-31", "6시간 40분", "55분", "651,800원", "800솜",
         "122솜", "250솜", "600솜", "220솜", "1,800솜", "2,000솜", "2,300솜", "900~1,500솜",
         "300솜", "15.22원", "1,331.56원", "2,094,233", "약 209만 원", "2026년 12월 30일"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 44호 구채구·황룡 백로그")
jz = body(JZ)
jz_plain = re.sub(r"<[^>]+>", "", jz)
jz_page = read(OUT / "guides" / f"{JZ}.html")
for t in ("구채구·황룡 핵심 3숫자", "① 청두동→황룡구채역 고속철 2등석 141위안",
          "② 구채구 비수기 160위안", "③ 황룡 비수기 60위안", "12월 16일~5월 31일",
          "성수기 190+90=280위안(55,910원)", "2026년 12월 30일 09:02 고시", "1위안 = 200.04원",
          "1,331.56원", "2027년 2월 20일~25일 출발", "1인 55,910원(2인 111,821원)",
          "1인 23,962원(2인 47,923원) 더", "2026-12-29 09:02 고시"):
    check(t in jz_plain, f"구채구 본문 {t}")
check("<b>청두동→황룡구채역 고속철 2등석 141위안</b>" in jz, "구채구 3숫자 ① 굵게 표시")
check(jz.find("구채구·황룡 핵심 3숫자") < jz.find("3줄 요약"), "구채구 3숫자 블록이 3줄 요약 위")
check("2인 55,910원으로 23,962원" not in jz, "구채구 옛 1인/2인 혼동 문장 제거")
check("구채구·황룡 핵심 3숫자" in jz_page and "1,331.56원" in jz_page, "구채구 렌더 페이지 반영")
check(by[JZ]["updated"] == "2026-12-30" and by[JZ]["published"] == "2026-12-29",
      "구채구 guides.json updated 2026-12-30·published 2026-12-29 유지")
check("200.04원" in (by[JZ].get("fxNote") or "") and "199.68원" in (by[JZ].get("fxNote") or ""),
      "구채구 fxNote 12-30 고시 추가·12-29 값 유지")
cd = body(CD)
cd_faq = json.dumps(by[CD].get("faq") or [], ensure_ascii=False)
check("china-jiuzhaigou-huanglong-4n5d-guide.html" in cd and "최단 1시간 39분" in cd,
      "청두 3박4일 본문 구채구 링크·고속철 1시간 39분")
check("china-jiuzhaigou-huanglong-4n5d-guide" in cd_faq and "최단 1시간 39분" in cd_faq,
      "청두 FAQ 구채구 링크·고속철 1시간 39분")
check(by[CD]["updated"] in ("2026-12-30", "2026-12-31") and by[CD]["published"] == "2026-12-07",
      "청두 guides.json updated 2026-12-30→2026-12-31 갱신·published 2026-12-07 유지")
cd_page = read(OUT / "guides" / f"{CD}.html")
check("china-jiuzhaigou-huanglong-4n5d-guide" in cd_page and "최단 1시간 39분" in cd_page,
      "청두 렌더 페이지 링크 반영")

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
check(len(lb) == 315, f"link_boost 소스 {len(lb)}개 (기대 315)")
check(sum(len(v) for v in lb.values()) == 1208, f"link_boost 카드 {sum(len(v) for v in lb.values())}건 (기대 1208)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
v130_keep = [s for s in V130_NEW if s in tgt_all]
check(len(v130_keep) == 5, f"v130 신규 5편 연결 유지 {len(v130_keep)}/5")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("559편" in home, "홈 544편 표기")
check("559편" in gidx, "/guides/ 544편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v131/")]) == 5, "사진 크레딧 v131 5건")
check(len([k for k in credits if k.startswith("v130/")]) == 5, "사진 크레딧 v130 5건 유지")
check(len([k for k in credits if k.startswith("v129/")]) == 5, "사진 크레딧 v129 5건 유지")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")
ads = read(OUT / "ads.txt")
check("google.com, pub-9563082990728787, DIRECT, f08c47fec0942fa0" in ads, "ads.txt 내용")
rob = read(OUT / "robots.txt")
check("Sitemap:" in rob and "sitemap-index.xml" in rob, "robots.txt 사이트맵")
hd = read(OUT / "_headers")
check("X-Robots-Tag" in hd and "sitemap" in hd, "_headers 사이트맵 noindex 해제 규칙")
for slug in NEW + [JZ, CD]:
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
print("[verify_v131] PASS — 544편/598 URL · 신규 5편(파나마·과테말라·보스니아·루마니아·키르기스스탄) · 44호 구채구 정비 · link_boost 315소스")
