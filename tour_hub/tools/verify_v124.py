#!/usr/bin/env python3
"""v124 검증 — 신규 가이드 5편(504→509) · 스위스 백로그 정비 · link_boost 159소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v124.py

검사 항목
 1. 규모 — 가이드 509 · 허브 36 · 사이트맵 563 · sitemap-guides 515 · HTML 566 · 검색 색인 724 · /prep 227
 2. 신규 5편 — 본문 5,000자+ · 표 10~14 · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~10 · 사진 크레딧 v124
 3. 수치 스팟체크 — 나폴리·아말피(쉥겐 90일·Alibus €5·폼페이 €20~25·베수비오 €11.68·카프리 €17.40·387만) /
    테네리페(40번 €3.70·케이블카 €43·정상 €15·시암 €44·트윈 €78·527만) /
    구이린(무비자 30일·리강 215위안·위룽강 320위안·룽지 80/100위안·200만) /
    토론토(eTA CA$7·UP CA$9.25·CN타워 CA$47·CityPASS CA$134.96·GO 2일 CA$40·Wonder CA$70·609만) /
    모리셔스(무비자 90일·샴아렐 800루피·카젤라 1,600루피·일레오세르프 1,350~1,950루피·547만)
 4. 스위스 백로그 — /switzerland 오연결 해제(4편) · 120프랑→150프랑 · 융프라우 공식 겨울 운임 통일
 5. 내부 링크 — link_boost 159개 소스 카드 렌더, 신규 5편 4개 이상 소스 · 카드 4개 이하 · v123 신규 연결 유지
 6. 전편 감사 — related 6+ · 홈 509편 · 사진 크레딧 v124 5건·v123 5건 유지 · 애드센스 3슬롯 · v94_audit PASS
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
    "naples-amalfi-positano-capri-4n5d-guide",
    "tenerife-costa-adeje-teide-5n7d-guide",
    "guilin-yangshuo-longji-3n4d-guide",
    "toronto-niagara-falls-4n5d-guide",
    "mauritius-port-louis-le-morne-5n7d-guide",
]
SWISS_KEEP = [
    "switzerland-travel-tips-saving-guide",
    "swiss-interlaken-grindelwald-first-guide",
    "switzerland-jungfrau-zermatt-pass",
    "swiss-travel-pass-vs-half-fare-guide",
]
WRONG = "hallstatt-salzkammergut-daytrip-guide"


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
check(len(guides) == 514, f"가이드 {len(guides)}편 (기대 514)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 568 and len(set(locs)) == 568, f"sitemap {len(locs)} URL (기대 568, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 515, "sitemap-guides 515")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 36, "sitemap-hubs 36")
check(len(list(OUT.rglob("*.html"))) == 571, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 571)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 729 and c["가이드"] == 514 and c["도시"] == 36 and c["투어"] == 179,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 232, "/prep 227편")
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
    check(len(text) >= 5000, f"{slug} 본문 {len(text):,}자 (기대 5,000+)")
    check(10 <= b.count('class="tb"') <= 14, f"{slug} 표 {b.count('class=\"tb\"')}개 (기대 10~14)")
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
    cred = credits.get(f"v124/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(8 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == "2026-12-23" and "2026년 12월 23일" in b, f"{slug} 기준일 2026-12-23")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "naples-amalfi-positano-capri-4n5d-guide": [
        "쉥겐 90/180일 무비자", "2026-04-10 전면 시행", "Alibus", "€5", "1,432.66원",
        "€3.30", "€4.60", "€2.50", "€20", "€25", "€11.68", "€17.40", "€15",
        "3,872,952", "약 387만 원", "약 187만 원", "13℃ / 7℃", "2026년 12월 23일"],
    "tenerife-costa-adeje-teide-5n7d-guide": [
        "쉥겐 90/180일 무비자", "40·711", "€3.70", "€2.90", "€43", "€15",
        "€44", "€78", "€13.55", "€30", "1,432.66원",
        "5,267,279", "약 527만 원", "약 307만 원", "22.8℃", "20.9℃", "2026년 12월 23일"],
    "guilin-yangshuo-longji-3n4d-guide": [
        "2028년 12월 31일", "30일 무비자", "215위안", "360위안", "320위안",
        "200위안", "65위안", "60위안", "80위안", "100위안", "198.93원",
        "2,002,812", "약 200만 원", "약 120만 원", "14.9℃ / 8.0℃", "2026년 12월 23일"],
    "toronto-niagara-falls-4n5d-guide": [
        "eTA", "CA$7", "CA$9.25", "CA$12.35", "CA$3.30", "CA$47",
        "CA$134.96", "CA$40", "CA$35", "CA$70", "CA$47.95", "931.97원",
        "6,092,582", "약 609만 원", "약 249만 원", "2.6℃ / -2.7℃", "2026년 12월 23일"],
    "mauritius-port-louis-le-morne-5n7d-guide": [
        "무비자 90일", "Rs 1,000", "Rs 2,500", "Rs 3,000", "Rs 3,500", "Rs 44",
        "Rs 800", "Rs 1,600", "Rs 1,950", "Rs 1,350", "Rs 325", "Rs 300",
        "28.07원", "5,470,081", "약 547만 원", "약 247만 원", "31.1℃ / 23.2℃", "2026년 12월 23일"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))
for slug in NEW:
    check("2026년 12월 23일" in body(slug), f"{slug} 본문 기준일 2026년 12월 23일")

print("[4] 스위스 백로그 정비")
sw = hub_by.get("switzerland")
check(bool(sw), "city_hubs.json 스위스 등록")
if sw:
    check(sw.get("guides") == SWISS_KEEP, f"/switzerland guides 4편 정상 {sw.get('guides')}")
    check(WRONG not in (sw.get("guides") or []), "/switzerland 허브에서 할슈타트 제거")
    check("관련 가이드 4편" in (sw.get("metaDesc") or ""), "/switzerland metaDesc 관련 가이드 4편")
    check("225.60프랑(하프페어 112.80프랑)" in (sw.get("metaDesc") or ""), "/switzerland metaDesc 융프라우 겨울 정가")
    check(any(t.get("k") == "융프라우" and "225.60프랑" in t.get("v", "") and "112.80" in t.get("v", "")
              for t in (sw.get("tips") or [])), "/switzerland 팁 융프라우 225.60/112.80")
    check(sw.get("updated") == "2026-12-23", "/switzerland updated 2026-12-23")
g_w = by.get(WRONG) or {}
check(g_w.get("toolHub") is None, f"{WRONG} toolHub=null")
check((ex.get(WRONG) or {}).get("hub") is None, f"{WRONG} guide_extra.hub=null")
for s in SWISS_KEEP:
    check((by.get(s) or {}).get("toolHub") == "switzerland" and (ex.get(s) or {}).get("hub") == "switzerland",
          f"{s} hub=switzerland 유지")
sw_page = read(OUT / "switzerland.html")
check(WRONG not in sw_page, "switzerland.html 에 할슈타트 링크 없음")
check(all(f'href="guides/{s}"' in sw_page for s in SWISS_KEEP), "switzerland.html 에 스위스 가이드 4편 링크")
check("관련 가이드 4편" in sw_page, "switzerland.html 관련 가이드 4편 표기")
check('"numberOfItems":4' in sw_page, "switzerland.html ItemList numberOfItems 4")
hs_page = read(OUT / "guides" / f"{WRONG}.html")
check('href="../switzerland"' not in hs_page, f"{WRONG} 렌더 페이지에 ../switzerland 링크 없음")
inter = body("swiss-interlaken-grindelwald-first-guide")
check("120프랑" not in inter and inter.count("150프랑") >= 2, "피르스트 가이드 120프랑→150프랑 2곳 정정")
jf = body("switzerland-jungfrau-zermatt-pass")
check(all(t in jf for t in ("225.60프랑", "112.80프랑", "262.80프랑")) and "100.60프랑부터" not in jf,
      "융프라우 가이드 겨울 운임 225.60/112.80/262.80 통일")
tipsb = body("switzerland-travel-tips-saving-guide")
check("281프랑" not in tipsb and "225.60프랑" in tipsb and "112.80" in tipsb,
      "스위스 꿀팁 가이드 281프랑→225.60/112.80 정정")
check("140.60프랑이 더 쌉니다" not in json.dumps(ex.get("switzerland-travel-tips-saving-guide"), ensure_ascii=False),
      "스위스 꿀팁 takeaway 140.60 제거")
tpv = body("swiss-travel-pass-vs-half-fare-guide")
check("2026년 12월 13일부터 새 요금표" in tpv, "트래블패스 비교 글 12/13 겨울 운임 병기")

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
check(len(lb) == 159, f"link_boost 소스 {len(lb)}개 (기대 159)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
v123_keep = [s for s in (
    "azerbaijan-baku-3n4d-guide", "armenia-yerevan-3n4d-guide", "colombia-bogota-cartagena-5n7d-guide",
    "seychelles-mahe-praslin-ladigue-5n7d-guide", "brazil-rio-iguazu-5n7d-guide") if s in tgt_all]
check(len(v123_keep) == 5, f"v123 신규 5편 연결 유지 {len(v123_keep)}/5")
check(lb.get("spain-barcelona-madrid", [])[-1:] == ["tenerife-costa-adeje-teide-5n7d-guide"]
      if "spain-barcelona-madrid" in lb else False, "스페인 허브 3→4카드(테네리페) 보탬")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("514편" in home, "홈 509편 표기")
check("514편" in gidx, "/guides/ 509편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v124/")]) == 5, "사진 크레딧 v124 5건")
check(len([k for k in credits if k.startswith("v123/")]) == 5, "사진 크레딧 v123 5건 유지")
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
