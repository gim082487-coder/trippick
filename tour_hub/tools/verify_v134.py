#!/usr/bin/env python3
"""v134 검증 — 신규 가이드 5편(554→559) · 47호 하얼빈 빙등제 백로그 정비 · link_boost 315소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v134.py

검사 항목
 1. 규모 — 가이드 559 · 허브 36 · 사이트맵 613 · sitemap-guides 560 · HTML 616 · 검색 색인 774 · /prep 277
 2. 신규 5편 — 본문 7,500자+ · 표 14+ · FAQ 5 · related 6(양방향 6) · 히어로/OG/WebP · 제휴 9 · 사진 크레딧 v134
 3. 수치 스팟체크 — 룩셈부르크 / 몰도바 / 브루나이 / 보츠와나 / 니카라과
 4. 47호 하얼빈 빙등제 — 핵심 3숫자 블록 · 328위안·−18.4℃·2시간 25분 재확인 · 2027-01-02 시즌 중 기준 · 2027-01-02 환율 병기 · facts 6개
 5. 내부 링크 — link_boost 315개 소스 카드 렌더(1,208건), 신규 5편 4개 이상 소스 · 카드 4개 이하 · v116~v133 유입 하한 유지
 6. 전편 감사 — related 6+ · 홈 559편 · 사진 크레딧 v134 5건·v133 5건 유지 · 애드센스 3슬롯 · ads.txt · v94_audit PASS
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
DATE = "2027-01-02"
fails: list[str] = []

LU = "luxembourg-city-vianden-mullerthal-3n4d-guide"
MD = "moldova-chisinau-orheiul-vechi-cricova-3n4d-guide"
BN = "brunei-bandar-seri-begawan-ulu-temburong-3n4d-guide"
BW = "botswana-maun-okavango-chobe-kasane-4n5d-guide"
NI = "nicaragua-granada-leon-ometepe-4n5d-guide"
NEW = [LU, MD, BN, BW, NI]
HB = "harbin-ice-festival-3n4d-guide"
V133_NEW = [
    "jamaica-montego-bay-ocho-rios-kingston-4n5d-guide", "north-macedonia-skopje-ohrid-3n4d-guide",
    "belize-belize-city-san-ignacio-caye-caulker-4n5d-guide",
    "el-salvador-san-salvador-santa-ana-suchitoto-3n4d-guide", "madagascar-antananarivo-andasibe-4n5d-guide",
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
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 277, "/prep 277편")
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
    cred = credits.get(f"v134/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록(v134)")
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(len(body_aff) == 9 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == DATE and g["published"] == DATE and "2027년 1월 2일" in b, f"{slug} 기준일 2027-01-02")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    local = re.findall(r'href="([a-z0-9\-]+\.html)"', b)
    miss = [l for l in local if not (ROOT / "content" / "guides" / l).exists()]
    check(not miss, f"{slug} 본문 내부 링크 {len(local)}개 모두 존재" + ("" if not miss else f" · 누락 {miss}"))

print("[3] 수치 스팟체크")
spot = {
    LU: ["셴겐 무비자 90일", "16시간 56분", "17시간 05분", "956,330원", "1,043,300원",
         "11유로", "13유로", "10유로", "1,406.47원", "1,912,660", "3,438,990", "약 344만 원",
         "2027년 1월 2일", "비안덴 성", "복 카제마트", "코르니슈", "트램 1호선", "2025년 3월 2일",
         "EES", "10:45", "무료", "69mm"],
    MD: ["무비자 90일", "셴겐 아님", "17시간 05분", "1,139,100원", "920,200원", "798,028원",
         "400레우", "350레우", "6레우", "70.9원", "1,406.47원", "2,278,200", "3,167,745",
         "약 317만 원", "2027년 1월 2일", "오르헤이울 베키", "크리코바", "밀레슈티 미치", "버스 30번", "12~14℃"],
    BN: ["무비자 30일", "E-Arrival Card", "5시간 20분", "745,800원", "517,893원", "B$5",
         "B$80~120", "B$1", "B$3.50", "1,020.41원", "1,491,600", "2,405,479", "약 241만 원",
         "2027년 1월 2일", "오마르 알리 사이푸딘", "캄퐁 아예르", "울루 템부롱", "DART", "337.3mm"],
    BW: ["무비자 90일", "19시간 25분", "2,577,800원", "1,131,700원", "P270", "P190",
         "BWP 475~498", "1,329.79원", "93.48원", "5,155,600", "6,451,838", "약 645만 원",
         "2027년 1월 2일", "오카방고", "초베", "카사네", "마운", "모코로", "45분", "말라리아"],
    NI: ["CA-4 무비자 90일", "관광세 US$10", "38시간 50분", "2,177,769원", "4,263,700원",
         "US$4", "C$70~100", "US$10", "US$3~5", "1,329.79원", "36.79", "4,355,538", "5,398,283",
         "약 540만 원", "2027년 1월 2일", "그라나다", "레온", "오메테페", "마사야", "2단계(여행자제)"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 47호 하얼빈 빙등제 백로그")
hb = body(HB)
hb_plain = re.sub(r"<[^>]+>", "", hb)
hb_page = read(OUT / "guides" / f"{HB}.html")
for t in ("하얼빈 핵심 3숫자", "빙설대세계 성인 328위안", "하얼빈 1월 평균 −18.4℃", "평균 최저 −24℃",
          "인천–하얼빈 직항 평균 2시간 25분", "하루 3~6편", "2027년 1월 2일 09:02 고시",
          "1위안 = 199.88원", "1,329.79원", "1위안 197.51원", "2028년 12월 31일까지",
          "2027년 1월 2일 현재 시즌이 운영 중", "공식 채널 확인"):
    check(t in hb_plain, f"하얼빈 본문 {t}")
check("하얼빈 핵심 3숫자" in hb and hb.find("하얼빈 핵심 3숫자") < hb.find("3줄 요약"),
      "하얼빈 3숫자 블록이 기존 '3줄 요약' 위")
check("<b>빙설대세계 성인 328위안</b>" in hb and "<b>하얼빈 1월 평균 −18.4℃</b>" in hb
      and "<b>인천–하얼빈 직항 평균 2시간 25분</b>" in hb, "하얼빈 3숫자 ①②③ 굵게 표시")
stale = [t for t in ("개장일은 아직 공식 발표가 없습니다", "개장일 미발표", "12월 24일 이후만 판다",
                     "12월 24일 이후 날짜만 열려 있습니다", "12월 24일 이후 입장분만 팔고 있습니다")
         if t in hb or t in json.dumps(by[HB], ensure_ascii=False)]
check(not stale, "하얼빈 낡은 시점 문구 잔존 0" + ("" if not stale else f" · {stale}"))
check("하얼빈 핵심 3숫자" in hb_page and "1위안 = 199.88원" in hb_page, "하얼빈 정비 렌더 페이지 반영")
check(by[HB]["updated"] == DATE and by[HB]["published"] == "2026-12-08",
      "하얼빈 guides.json updated 2027-01-02·published 2026-12-08 유지")
check("199.88원" in (by[HB].get("fxNote") or "") and "197.51원" in (by[HB].get("fxNote") or ""),
      "하얼빈 fxNote 2027-01-02 고시 추가·12-08 197.51원 기준 유지")
hb_facts = (ex.get(HB) or {}).get("facts") or []
check(len(hb_facts) == 6, f"하얼빈 guide_extra facts {len(hb_facts)}개 (기대 6)")
hb_facts_s = json.dumps(hb_facts, ensure_ascii=False)
for t in ("328위안", "−18.4℃", "2시간 25분", "30일", "2028-12-31", "240위안", "20위안"):
    check(t in hb_facts_s, f"하얼빈 facts {t}")
check("2027-01-02" in (ex.get(HB) or {}).get("takeaway", ""), "하얼빈 takeaway 2027-01-02 기준")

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
check(sum(len(v) for v in lb.values()) == 1208,
      f"link_boost 카드 {sum(len(v) for v in lb.values())}건 (기대 1208)")
inc = {t: sum(1 for cs in lb.values() if t in cs) for t in by}
incoming = {s: inc.get(s, 0) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
low = {k: (inc.get(k, 0), v) for k, v in REQ.items() if inc.get(k, 0) < v}
check(not low, f"v116~v132 유입 하한 유지 ({len(REQ)}편)" + ("" if not low else f" · 미달 {low}"))
v133_in = {s: inc.get(s, 0) for s in V133_NEW}
check(all(n >= 4 for n in v133_in.values()), f"v133 신규 5편 유입 유지 {v133_in}")
check(all(s in lb for s in NEW), "신규 5편 link_boost 소스 등록")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("559편" in home, "홈 559편 표기")
check("559편" in gidx, "/guides/ 559편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v134/")]) == 5, "사진 크레딧 v134 5건")
check(len([k for k in credits if k.startswith("v133/")]) == 5, "사진 크레딧 v133 5건 유지")
check(len([k for k in credits if k.startswith("v132/")]) == 5, "사진 크레딧 v132 5건 유지")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")
ads = read(OUT / "ads.txt")
check("google.com, pub-9563082990728787, DIRECT, f08c47fec0942fa0" in ads, "ads.txt 내용")
rob = read(OUT / "robots.txt")
check("Sitemap:" in rob and "sitemap-index.xml" in rob, "robots.txt 사이트맵")
hd = read(OUT / "_headers")
check("X-Robots-Tag" in hd and "sitemap" in hd, "_headers 사이트맵 noindex 해제 규칙")
for slug in NEW + [HB]:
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
print("[verify_v134] PASS — 559편/613 URL · 신규 5편(룩셈부르크·몰도바·브루나이·보츠와나·니카라과) · 47호 하얼빈 정비 · link_boost 315소스")
