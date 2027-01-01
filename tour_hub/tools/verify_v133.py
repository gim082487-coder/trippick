#!/usr/bin/env python3
"""v133 검증 — 신규 가이드 5편(549→554) · 46호 시안 3박4일 백로그 정비 · link_boost 305소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v133.py

검사 항목
 1. 규모 — 가이드 554 · 허브 36 · 사이트맵 608 · sitemap-guides 555 · HTML 611 · 검색 색인 769 · /prep 272
 2. 신규 5편 — 본문 7,500자+ · 표 14+ · FAQ 5 · related 6(양방향 6) · 히어로/OG/WebP · 제휴 9 · 사진 크레딧 v133
 3. 수치 스팟체크 — 자메이카 / 북마케도니아 / 벨리즈 / 엘살바도르 / 마다가스카르
 4. 46호 시안 3박4일 백로그 — 핵심 3숫자 블록 · 120위안·54위안·7위안·306번·무비자 2028-12-31 재확인 · 2027-01-01 환율 병기 · facts 6개
 5. 내부 링크 — link_boost 305개 소스 카드 렌더(1,168건), 신규 5편 4개 이상 소스 · 카드 4개 이하 · v116~v132 유입 하한 유지
 6. 전편 감사 — related 6+ · 홈 554편 · 사진 크레딧 v133 5건·v132 5건 유지 · 애드센스 3슬롯 · ads.txt · v94_audit PASS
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
DATE = "2027-01-01"
fails: list[str] = []

JM = "jamaica-montego-bay-ocho-rios-kingston-4n5d-guide"
MK = "north-macedonia-skopje-ohrid-3n4d-guide"
BZ = "belize-belize-city-san-ignacio-caye-caulker-4n5d-guide"
SV = "el-salvador-san-salvador-santa-ana-suchitoto-3n4d-guide"
MG = "madagascar-antananarivo-andasibe-4n5d-guide"
NEW = [JM, MK, BZ, SV, MG]
XIAN = "xian-terracotta-3n4d-guide"
V132_NEW = [
    "slovakia-bratislava-high-tatras-4n5d-guide", "cyprus-paphos-limassol-ayia-napa-4n5d-guide",
    "bulgaria-sofia-plovdiv-rila-4n5d-guide", "uruguay-montevideo-punta-del-este-colonia-3n4d-guide",
    "honduras-roatan-copan-4n5d-guide",
]

# v116~v132 verify가 요구하는 link_boost 유입 하한
REQ = {"yokohama-1n2d-minatomirai-daytrip-guide": 3, "tsushima-1n2d-ferry-hitakatsu-izuhara-guide": 4,
       "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide": 2, "orlando-5n7d-disney-universal-epic-guide": 2,
       "hangzhou-2n3d-westlake-highspeed-rail-guide": 2, "sri-lanka-5n7d-colombo-kandy-ella-galle-guide": 2,
       "nepal-6n8d-kathmandu-pokhara-annapurna-guide": 4, "mexico-city-4n5d-teotihuacan-cdmx-guide": 2,
       "turkey-pamukkale-ephesus-izmir-guide": 2, "cape-town-south-africa-5n7d-table-mountain-guide": 2,
       "bolivia-uyuni-salt-flat-5n7d-la-paz-guide": 3, "xiamen-gulangyu-2n3d-guide": 4,
       "bhutan-6n7d-paro-thimphu-punakha-guide": 4, "bora-bora-tahiti-5n7d-guide": 3,
       "tanzania-serengeti-ngorongoro-6n8d-guide": 3, "oman-muscat-wahiba-nizwa-3n4d-guide": 4,
       "indonesia-java-yogyakarta-borobudur-3n4d-guide": 4, "seattle-3n4d-rainier-course-budget": 3,
       "baltic-riga-vilnius-tallinn-4n5d-guide": 3, "ecuador-galapagos-quito-6n8d-guide": 3,
       "venice-1n2d-vaporetto-city-access-fee-guide": 3, "canada-eta-application-guide": 3,
       "germany-munich-neuschwanstein-romantic-road-guide": 3, "los-angeles-3n4d-course-budget": 3,
       "tromso-aurora-norway-3n4d-guide": 3, "san-francisco-3n4d-course-budget": 3,
       "fuji-yoshida-trail-2027-reservation-guide": 4, "doha-stopover-1n2d-qatar-guide": 3,
       "azerbaijan-baku-3n4d-guide": 4, "armenia-yerevan-3n4d-guide": 4,
       "colombia-bogota-cartagena-5n7d-guide": 4, "seychelles-mahe-praslin-ladigue-5n7d-guide": 4,
       "brazil-rio-iguazu-5n7d-guide": 4, "naples-amalfi-positano-capri-4n5d-guide": 4,
       "tenerife-costa-adeje-teide-5n7d-guide": 4, "guilin-yangshuo-longji-3n4d-guide": 4,
       "toronto-niagara-falls-4n5d-guide": 4, "mauritius-port-louis-le-morne-5n7d-guide": 4,
       "manila-tagaytay-3n4d-guide": 4, "turkey-antalya-fethiye-4n5d-guide": 4,
       "greece-crete-rhodes-5n7d-guide": 4, "portugal-algarve-faro-lagos-4n5d-guide": 4,
       "italy-sicily-palermo-catania-taormina-4n5d-guide": 4, "china-hainan-sanya-4n5d-guide": 4,
       "spain-valencia-3n4d-guide": 4, "usa-miami-key-west-4n5d-guide": 4,
       "fiji-nadi-denarau-yasawa-5n7d-guide": 4, "indonesia-lombok-gili-4n5d-guide": 4,
       "argentina-buenos-aires-iguazu-6n8d-guide": 4, "cuba-havana-varadero-5n7d-guide": 4,
       "china-yunnan-lijiang-dali-4n5d-guide": 4, "laos-vientiane-vang-vieng-3n4d-guide": 4,
       "australia-perth-fremantle-rottnest-4n5d-guide": 4, "chile-santiago-atacama-6n8d-guide": 4,
       "dominican-republic-punta-cana-santo-domingo-5n7d-guide": 4,
       "costa-rica-san-jose-arenal-monteverde-6n8d-guide": 4, "greece-athens-delphi-meteora-6n7d-guide": 4,
       "japan-wakayama-koyasan-kumano-3n4d-guide": 4}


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
check(len(guides) == 554, f"가이드 {len(guides)}편 (기대 554)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 608 and len(set(locs)) == 608, f"sitemap {len(locs)} URL (기대 608, 중복 {len(locs) - len(set(locs))})")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 555, "sitemap-guides 555")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 36, "sitemap-hubs 36")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-core.xml"))) == 17, "sitemap-core 17")
check(len(list(OUT.rglob("*.html"))) == 611, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 611)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 769 and c["가이드"] == 554 and c["도시"] == 36 and c["투어"] == 179,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 272, "/prep 272편")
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
    check(len(text) >= 7500, f"{slug} 본문 {len(text):,}자 (기대 7,500+)")
    check(b.count('class="tb"') >= 14, f"{slug} 표 {b.count('class=\"tb\"')}개 (기대 14+)")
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
    cred = credits.get(f"v133/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록(v133)")
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(len(body_aff) == 9 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == DATE and g["published"] == DATE and "2027년 1월 1일" in b, f"{slug} 기준일 2027-01-01")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    local = re.findall(r'href="([a-z0-9\-]+\.html)"', b)
    miss = [l for l in local if not (ROOT / "content" / "guides" / l).exists()]
    check(not miss, f"{slug} 본문 내부 링크 {len(local)}개 모두 존재" + ("" if not miss else f" · 누락 {miss}"))

print("[3] 수치 스팟체크")
spot = {
    JM: ["무비자 90일", "17시간 30분", "2,817,500원", "25달러", "J$3,100", "J$4,700",
         "1,329.79원", "159.30", "6,995,720", "약 350만 원", "2027년 1월 1일",
         "몬테고베이", "오초리오스", "킹스턴", "Knutsford", "밥 말리 뮤지엄", "2,589,928원"],
    MK: ["무비자 90일", "15시간 55분", "1,312,300원", "199디나르", "850~980디나르", "150디나르",
         "1,200디나르", "1,406.47원", "22.87원", "3,313,950", "약 331만 원", "2027년 1월 1일",
         "스코페", "오흐리드", "카네오", "사무엘 성채", "3시간 20분"],
    BZ: ["무비자 90일", "ESTA", "15시간 55분", "1,996,700원", "BZ$12.75", "BZ$25", "145달러",
         "31달러", "1,329.79원", "664.89원", "6,116,317", "약 612만 원", "2027년 1월 1일",
         "카이커컬커", "산이그나시오", "수난투니치", "ATM"],
    SV: ["CA-4 무비자 90일", "24시간 35분", "2,050,800원", "6달러", "5달러", "10달러",
         "1,329.79원", "5,067,081", "약 507만 원", "2027년 1월 1일", "산살바도르",
         "산타아나", "수치토토", "푸푸사", "타수말", "2025년 5월 13일 폐지"],
    MG: ["€30 / US$35", "19시간 40분", "1,877,884원", "45,000아리아리", "25,000아리아리",
         "1,329.79원", "4,400아리아리", "4,966,819", "약 497만 원", "2027년 1월 1일",
         "안타나나리보", "안다시베", "인드리", "2단계(여행자제)", "75,000아리아리"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 46호 시안 3박4일 백로그")
xi = body(XIAN)
xi_plain = re.sub(r"<[^>]+>", "", xi)
xi_page = read(OUT / "guides" / f"{XIAN}.html")
for t in ("시안 핵심 3숫자", "병마용 성인 120위안", "성벽 성인 54위안", "지하철 14호선 7위안",
          "여권으로 7일 전 예약", "11/16~3/15", "16:30", "자전거 1인 45위안", "매표 창구 없음",
          "30~35분", "막차 22:24", "해외 카드 비접촉 불가", "관광버스 5번(306)", "시안 동역 출발",
          "2028-12-31", "2027년 1월 1일 09:02 고시", "1위안 = 199.88원", "1,329.79원", "1위안 201원",
          "54위안", "120위안", "7위안"):
    check(t in xi_plain, f"시안 본문 {t}")
check("시안 핵심 3숫자" in xi and xi.find("시안 핵심 3숫자") < xi.find("먼저 알아 둘 것"),
      "시안 3숫자 블록이 기존 '먼저 알아 둘 것' 위")
check("<b>병마용 성인 120위안</b>" in xi and "<b>시안 성벽 성인 54위안</b>" in xi
      and "<b>셴양공항→시내 지하철 14호선 7위안</b>" in xi, "시안 3숫자 ①②③ 굵게 표시")
check("시안 핵심 3숫자" in xi_page and "1위안 = 199.88원" in xi_page, "시안 정비 렌더 페이지 반영")
check(by[XIAN]["updated"] == "2027-01-01" and by[XIAN]["published"] == "2026-12-08",
      "시안 guides.json updated 2027-01-01·published 2026-12-08 유지")
check("199.88원" in (by[XIAN].get("fxNote") or "") and "201원" in (by[XIAN].get("fxNote") or ""),
      "시안 fxNote 2027-01-01 고시 추가·12-08 201원 기준 유지")
xi_facts = (ex.get(XIAN) or {}).get("facts") or []
check(len(xi_facts) == 6, f"시안 guide_extra facts {len(xi_facts)}개 (기대 6)")
xi_facts_s = json.dumps(xi_facts, ensure_ascii=False)
for t in ("병마용", "120위안", "성벽", "54위안", "14호선", "7위안", "자전거", "45위안", "지하철", "2위안", "공항버스", "25위안"):
    check(t in xi_facts_s, f"시안 facts {t}")
check("2027-01-01" in (ex.get(XIAN) or {}).get("takeaway", ""), "시안 takeaway 2027-01-01 기준")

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
check(sum(len(v) for v in lb.values()) == 1168,
      f"link_boost 카드 {sum(len(v) for v in lb.values())}건 (기대 1168)")
inc = {t: sum(1 for cs in lb.values() if t in cs) for t in by}
incoming = {s: inc.get(s, 0) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
low = {k: (inc.get(k, 0), v) for k, v in REQ.items() if inc.get(k, 0) < v}
check(not low, f"v116~v132 유입 하한 유지 ({len(REQ)}편)" + ("" if not low else f" · 미달 {low}"))
tgt_all = {t for ts in lb.values() for t in ts}
v132_keep = [s for s in V132_NEW if s in tgt_all]
check(len(v132_keep) == 5, f"v132 신규 5편 연결 유지 {len(v132_keep)}/5")
check(all(s in lb for s in NEW), "신규 5편 link_boost 소스 등록")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("554편" in home, "홈 554편 표기")
check("554편" in gidx, "/guides/ 554편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v133/")]) == 5, "사진 크레딧 v133 5건")
check(len([k for k in credits if k.startswith("v132/")]) == 5, "사진 크레딧 v132 5건 유지")
check(len([k for k in credits if k.startswith("v131/")]) == 5, "사진 크레딧 v131 5건 유지")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")
ads = read(OUT / "ads.txt")
check("google.com, pub-9563082990728787, DIRECT, f08c47fec0942fa0" in ads, "ads.txt 내용")
rob = read(OUT / "robots.txt")
check("Sitemap:" in rob and "sitemap-index.xml" in rob, "robots.txt 사이트맵")
hd = read(OUT / "_headers")
check("X-Robots-Tag" in hd and "sitemap" in hd, "_headers 사이트맵 noindex 해제 규칙")
for slug in NEW + [XIAN]:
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
print("[verify_v133] PASS — 554편/608 URL · 신규 5편(자메이카·북마케도니아·벨리즈·엘살바도르·마다가스카르) · 46호 시안 정비 · link_boost 305소스")
