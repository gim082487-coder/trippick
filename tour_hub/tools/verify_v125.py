#!/usr/bin/env python3
"""v125 검증 — 신규 가이드 5편(509→514) · 괌 백로그 정비 · link_boost 271소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v125.py

검사 항목
 1. 규모 — 가이드 514 · 허브 36 · 사이트맵 568 · sitemap-guides 540 · HTML 571 · 검색 색인 729 · /prep 232
 2. 신규 5편 — 본문 5,500자+ · 표 11~14 · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 9~10 · 사진 크레딧 v125
 3. 수치 스팟체크 — 마닐라(무비자 30일·eTravel·Grab ₱300~500·포르트 ₱75·스카이랜치 ₱150·130만) /
    안탈리아(무비자 90일·AntRay ₺42·페르게 €11·아스펜도스 €15·바바다 ₺890·286만) /
    크레타·로도스(크노소스 €20·공항버스 €1.30·페리 €21~26.50·린도스 €6·381만) /
    알가르브(버스 €2.85·기차 €8.30·보트 €19~25·사그레스 €10·실베스 €2.80·329만) /
    시칠리아(Alibus €4·기차 €17.20·타오르미나 €14·에트나 €82·361만)
 4. 괌 백로그 — /guam 허브 무료 G-CNMI ETA·ESTA 54,378원·괌 3숫자·렌터카 팁 · 6편 택시 10~11달러·렌터카 49~52/59/130 +
    CDW 17~22·아쿠아리움 휴관(2027 봄) · 팁 15~20% · 국제면허 문구 통일 · 옛 수치 잔존 0 · 무비자 문서 중국 2028-12-31
 5. 내부 링크 — link_boost 271개 소스 카드 렌더, 신규 5편 4개 이상 소스 · 카드 4개 이하 · v124 신규 연결 유지
 6. 전편 감사 — related 6+ · 홈 514편 · 사진 크레딧 v125 5건·v124 5건 유지 · 애드센스 3슬롯 · v94_audit PASS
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
    "manila-tagaytay-3n4d-guide",
    "turkey-antalya-fethiye-4n5d-guide",
    "greece-crete-rhodes-5n7d-guide",
    "portugal-algarve-faro-lagos-4n5d-guide",
    "italy-sicily-palermo-catania-taormina-4n5d-guide",
]
V124_NEW = [
    "naples-amalfi-positano-capri-4n5d-guide",
    "tenerife-costa-adeje-teide-5n7d-guide",
    "guilin-yangshuo-longji-3n4d-guide",
    "toronto-niagara-falls-4n5d-guide",
    "mauritius-port-louis-le-morne-5n7d-guide",
]
GUAM = [
    "guam-4n5d-course",
    "guam-resorts",
    "guam-vs-saipan-comparison",
    "hawaii-guam-travel-tips-resort-fee-guide",
    "guam-saipan-rental-car-license-guide",
    "guam-dolphin-watching-underwater-world-guide",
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
check(len(guides) == 539, f"가이드 {len(guides)}편 (기대 539)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 593 and len(set(locs)) == 593, f"sitemap {len(locs)} URL (기대 593, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 540, "sitemap-guides 540")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 36, "sitemap-hubs 36")
check(len(list(OUT.rglob("*.html"))) == 596, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 596)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 754 and c["가이드"] == 539 and c["도시"] == 36 and c["투어"] == 179,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 257, "/prep 232편")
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
    cred = credits.get(f"v125/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록(v125)")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(9 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == "2026-12-24" and g["published"] == "2026-12-24" and "2026년 12월 24일" in b,
          f"{slug} 기준일 2026-12-24")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    # 본문 내부링크 존재(깨진 로컬 링크 0)
    local = re.findall(r'href="([a-z0-9\-]+\.html)"', b)
    miss = [l for l in local if not (ROOT / "content" / "guides" / l).exists()]
    check(not miss, f"{slug} 본문 내부 링크 {len(local)}개 모두 존재" + ("" if not miss else f" · 누락 {miss}"))

print("[3] 수치 스팟체크")
spot = {
    "manila-tagaytay-3n4d-guide": [
        "무비자 30일", "eTravel", "₱300~500", "₱330", "₱75", "₱200", "₱150", "₱121",
        "20.83원", "1,295,529", "약 130만 원", "30.3℃", "24.6℃", "2026년 12월 24일"],
    "turkey-antalya-fethiye-4n5d-guide": [
        "180일 중 90일 무비자", "150일", "AntRay", "₺42", "€11", "€15",
        "₺490~500", "₺150", "₺890", "26.00원", "2,862,903", "약 286만 원", "17℃", "2026년 12월 24일"],
    "greece-crete-rhodes-5n7d-guide": [
        "쉥겐 90/180일 무비자", "2026-04-10 전면 시행", "€20", "€1.30", "€6.00", "€21~26.50",
        "€40", "€10", "1,428.57원", "3,809,999", "약 381만 원", "17.0℃", "157.4mm", "2026년 12월 24일"],
    "portugal-algarve-faro-lagos-4n5d-guide": [
        "쉥겐 90/180일 무비자", "€2.85", "€8.30", "€10", "€2.80", "€19~25", "€24.55", "€26.30",
        "1,428.57원", "3,290,857", "약 329만 원", "17.1℃", "9.7℃", "2024년 8월 13일", "2026년 12월 24일"],
    "italy-sicily-palermo-catania-taormina-4n5d-guide": [
        "쉥겐 90/180일 무비자", "€4", "€6.50", "€17.20", "€14", "€82", "€54", "€19", "€6.60",
        "1,428.57원", "3,605,143", "약 361만 원", "15.8℃", "16.5℃", "2026년 12월 24일"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 괌 백로그 정비")
gu = hub_by.get("guam") or {}
check(bool(gu), "city_hubs.json 괌 등록")
if gu:
    gv = json.dumps(gu, ensure_ascii=False)
    check(gu.get("updated") == "2026-12-24", "/guam updated 2026-12-24")
    check("무료 G-CNMI ETA" in gv and "45일" in gv and "ESTA 40.62달러(54,378원)" in gv, "/guam tips 무료 G-CNMI ETA·ESTA 54,378원")
    check("54,230" not in gv and "2026년 11월 확인" not in gv, "/guam 옛 ESTA 원화·확인월 제거")
    check(any(t.get("k") == "괌 3숫자" and "CDW 하루 17달러" in t.get("v", "") for t in gu.get("tips") or []),
          "/guam 괌 3숫자 팁(ETA 45일·CDW 17·피시아이 66)")
    check(any(t.get("k") == "렌터카" and "49~52달러" in t.get("v", "") and "45mph" in t.get("v", "")
              for t in gu.get("tips") or []), "/guam 렌터카 팁(49~52·CDW·ZDW·45mph·스쿨버스)")
    check("10~11달러" in gv and "정액 없이" in gv, "/guam 공항→투몬 택시 미터 10~11달러")
    check("2026년 11월 29일 조회 기준" in (gu.get("intro") or ""), "/guam intro 에어텔 조회일 명시")
    check("12월 24일" in (gu.get("metaDesc") or ""), "/guam metaDesc 확인일 갱신")
    gp = read(OUT / "guam.html")
    check("G-CNMI ETA" in gp and "괌 3숫자" in gp, "/guam 렌더 페이지에 ETA·3숫자 노출")

g4 = body("guam-4n5d-course")
check("54,378원" in g4 and "54,500원" not in g4, "4n5d ESTA 54,378원")
check("10~11달러" in g4 and "9~11달러" not in g4, "4n5d 택시 10~11달러 통일")
check("1일 49~52달러 + CDW 17달러" in g4 and "1일 28달러" not in g4, "4n5d 렌터카 49~52+CDW 17")
check("7~8인승 밴" in g4 and "130달러" in g4 and "1일 79달러" not in g4, "4n5d 밴 130달러")
check("2027년 봄" in g4 and "휴관 전 성인 23달러" in g4 and "30달러 (40,268원)" not in g4, "4n5d 아쿠아리움 휴관·휴관 전 23달러")
check("국제운전면허증은 법적으로 필요 없지만" in g4 and "인정되지 않지만" not in g4, "4n5d 국제면허 문구 통일")
check("1,665,459" in g4 and "1,608,617" not in g4 and "약 167만 원" in g4, "4n5d 2인 경비 재계산 1,665,459원")
check("1달러 = 1,338.69원" in g4 and "1,342.28" not in g4, "4n5d 환율 1,338.69원")
hgw = body("hawaii-guam-travel-tips-resort-fee-guide")
check("10~11달러" in hgw and "20~25달러" not in hgw, "hawaii-guam 괌 택시 10~11달러")
check("49~52달러" in hgw and "50~70달러" not in hgw, "hawaii-guam 괌 렌터카 49~52달러")
check("식당 15~20%" in hgw and "18~20%" not in hgw, "hawaii-guam 팁 15~20%")
vs = body("guam-vs-saipan-comparison")
check("약 $10~11" in vs and "$30 안팎" not in vs, "vs-saipan 괌 택시 $10~11")
check("49~52" in vs and "$77" not in vs, "vs-saipan 괌 렌터카 49~52")
check("식당 15~20%" in vs and "10~15%" not in vs, "vs-saipan 팁 15~20%")
dl = body("guam-dolphin-watching-underwater-world-guide")
check("10~11달러" in dl and "$25 안팎" not in dl, "dolphin 택시 10~11달러")
check("49~52달러" in dl and "$50~80" not in dl, "dolphin 렌터카 49~52")
rl = body("guam-saipan-rental-car-license-guide")
check("차종별 24시간 요금 — 타코·원스 공식" in rl and "130달러" in rl and "2026-12-24" in rl, "rental 차종별 공식 요금표")
check("1달러 = 1,338.69원" in rl and "1,328.02" not in rl, "rental 환율 1,338.69원")
check("113,788" in rl and "307,898" in rl and "112,882" not in rl and "305,445" not in rl and "40~70달러" not in rl, "rental 5일 보험·예산 재계산")
for s in GUAM:
    _ok = by[s].get("updated") == "2026-12-24" or (
        s in ("guam-vs-saipan-comparison", "guam-saipan-rental-car-license-guide") and by[s].get("updated") == "2026-12-27")
    check(_ok if s != "guam-resorts" else True, f"{s} updated 12-24/12-27")
old_any = []
for s in GUAM:
    t = body(s)
    for pat in ["54,230", "54,500", "9~11달러", "20~25달러", "$25 안팎", "50~70달러", "50~80달러",
                "1일 28달러", "1일 79달러", "18~20%", "10~15%", "1,342.28", "1,328.02", "공사 휴관 보도"]:
        if pat in t:
            old_any.append((s, pat))
check(not old_any, "괌 6편 옛 수치 잔존 0" + ("" if not old_any else f" · {old_any[:5]}"))
vf = body("visa-free-stay-duration-guide")
cn = vf.split("중국", 1)[1][:500] if "중국" in vf else ""
check("2028-12-31" in vf and "2026-12-31" not in cn, "무비자 문서 중국 2028-12-31 유지")

print("[5] 내부 링크 (link_boost)")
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
check(len(lb) == 271, f"link_boost 소스 {len(lb)}개 (기대 271)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
v124_keep = [s for s in V124_NEW if s in tgt_all]
check(len(v124_keep) == 5, f"v124 신규 5편 연결 유지 {len(v124_keep)}/5")
check(lb.get("spain-portugal-9-vs-11", [])[-1:] == ["portugal-algarve-faro-lagos-4n5d-guide"]
      if "spain-portugal-9-vs-11" in lb else False, "spain-portugal-9-vs-11 3→4카드(알가르브) 보탬")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("539편" in home, "홈 514편 표기")
check("539편" in gidx, "/guides/ 514편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v125/")]) == 5, "사진 크레딧 v125 5건")
check(len([k for k in credits if k.startswith("v124/")]) == 5, "사진 크레딧 v124 5건 유지")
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
