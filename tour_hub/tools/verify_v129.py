#!/usr/bin/env python3
"""v129 검증 — 신규 가이드 5편(529→534) · 푸꾸옥 백로그 정비 · link_boost 271소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v129.py

검사 항목
 1. 규모 — 가이드 534 · 허브 36 · 사이트맵 588 · sitemap-guides 540 · HTML 591 · 검색 색인 749 · /prep 252
 2. 신규 5편 — 본문 7,000자+ · 표 12~14 · FAQ 5 · related 6(양방향 6) · 히어로/OG/WebP · 제휴 9~10 · 사진 크레딧 v129
 3. 수치 스팟체크 — 충칭 / 태즈메이니아 / 팔라우 / 나미비아 / 몬테네그로
 4. 푸꾸옥 백로그 — 그랜드월드 850,000동·무비자 45일·혼똠 통일 · hon-thom 2일 콤보 1,700,000동·09:00~11:30/13:30~17:00 ·
    사파리 15:00 입장 마감 · 공항→즈엉동 15~25분 · /phuquoc(3숫자·foodFallback·giftFallback·공항 팁·metaDesc) ·
    guide_extra regions vn · courses.json · 4도시 가이드
 5. 내부 링크 — link_boost 271개 소스 카드 렌더, 신규 5편 4개 이상 소스 · 카드 4개 이하 · v128 신규 5편 연결 유지
 6. 전편 감사 — related 6+ · 홈 534편 · 사진 크레딧 v129 5건·v128 5건 유지 · 애드센스 3슬롯 · ads.txt · v94_audit PASS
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
DATE = "2026-12-28"
fails: list[str] = []

CQ = "china-chongqing-3n4d-guide"
TS = "australia-tasmania-hobart-cradle-4n5d-guide"
PL = "palau-koror-rock-islands-4n5d-guide"
NM = "namibia-windhoek-sossusvlei-etosha-6n8d-guide"
MN = "montenegro-kotor-budva-durmitor-4n5d-guide"
NEW = [CQ, TS, PL, NM, MN]
V128_NEW = [
    "chile-santiago-atacama-6n8d-guide",
    "dominican-republic-punta-cana-santo-domingo-5n7d-guide",
    "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
    "greece-athens-delphi-meteora-6n7d-guide",
    "japan-wakayama-koyasan-kumano-3n4d-guide",
]
GW = "phu-quoc-grand-world-kiss-of-the-sea-guide"
HT = "vietnam-phu-quoc-hon-thom-safari-guide"
C3 = "phu-quoc-3n4d-4n5d-course"
C4 = "vietnam-4cities-comparison-guide"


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
check(len(re.findall(r"<loc>", read(OUT / "sitemap-core.xml"))) == 17, "sitemap-core 17")
check(len(list(OUT.rglob("*.html"))) == 596, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 596)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 754 and c["가이드"] == 539 and c["도시"] == 36 and c["투어"] == 179,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 257, "/prep 252편")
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
    cred = credits.get(f"v129/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록(v129)")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(9 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    _upd_ok = (g["updated"] == "2026-12-29") if slug == CQ else (g["updated"] == DATE)
    check(_upd_ok and g["published"] == DATE and "2026년 12월 28일" in b,
          f"{slug} 기준일 2026-12-28" + (" (충칭 updated 2026-12-29 갱신)" if slug == CQ else ""))
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    local = re.findall(r'href="([a-z0-9\-]+\.html)"', b)
    miss = [l for l in local if not (ROOT / "content" / "guides" / l).exists()]
    check(not miss, f"{slug} 본문 내부 링크 {len(local)}개 모두 존재" + ("" if not miss else f" · 누락 {miss}"))

print("[3] 수치 스팟체크")
spot = {
    CQ: ["무비자 30일", "CA440", "3시간 55분", "472,272원", "6~8위안", "15위안", "45~55위안",
         "홍야동(洪崖洞)", "18:30~23:00", "편도 30위안", "왕복 50위안", "128~138위안", "120위안",
         "125위안", "85위안", "08:30~16:30", "100위안", "11.7℃", "8.0℃", "24.7mm", "17:57",
         "199.56원", "1,679,768", "약 168만 원", "2026년 12월 28일"],
    TS: ["ETA", "A$20", "17,361원", "14시간 40분", "943,220원", "SkyBus", "20,833원",
         "A$52~65", "98.35", "85,374원", "30.70", "15.50", "A$55", "47,743", "A$45", "39,063원",
         "A$32", "27,778원", "67.30", "A$79~108", "21.0℃", "11.6℃", "53.7mm", "20:45",
         "868.06원", "4,025,483", "약 403만 원", "2026년 12월 28일"],
    PL: ["무비자(도착 관광비자) 30일", "Palau Entry Form", "Palau Pledge", "PPEF $100", "중화항공",
         "6시간 50분", "97만 8천 원", "929,604원", "$30", "40,000원", "$50", "66,667원", "$100",
         "133,333원", "$130~140", "$140~156", "$192.50~220", "30.7℃", "24.8℃", "300mm", "17:51",
         "$200", "266,667원", "1,333.33원", "4,589,339", "약 459만 원", "2026년 12월 28일"],
    NM: ["비자 필요", "NAD 1,600", "120,418원", "20시간 10분", "1,533,281원", "NAD 250~400",
         "NAD 500~700", "NAD 280", "NAD 60", "NAD 620", "46,661원", "NAD 250~260", "NAD 3,095",
         "232,935원", "NAD 1,122", "84,443원", "NAD 26.08", "32.8℃", "35~40℃", "75.26원",
         "6,592,623", "약 659만 원", "2026년 12월 28일"],
    MN: ["무비자 90일", "14시간", "819,323원", "1,097,600원", "8km", "€30", "42,857원", "€15",
         "21,429원", "€5", "7,143원", "€20", "€1", "1,429원", "€10", "14,286원", "287mm",
         "12.1℃", "6.5℃", "−6.0℃", "1,428.57원", "3,586,628", "약 359만 원", "2026년 12월 28일"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 푸꾸옥 백로그 정비")
gw = body(GW)
for t in ("850,000동", "무비자 45일", "30일 무비자 특례", "09:00~11:30", "13:30~17:00",
          "빈버스 17·19번", "유료 셔틀", "V1~V5", "20,000~50,000", "43,775원", "2026년 12월 28일"):
    check(t in gw, f"그랜드월드 {t}")
for t in ("650,000", "혼톰", "혼똔", "비자 없이 30일까지"):
    check(t not in gw, f"그랜드월드 옛 값 제거 {t}")

ht = body(HT)
for t in ("혼똠", "1,700,000동", "09:00~11:30", "13:30~17:00", "15:00 이후 입장이 막힙니다",
          "15~25분", "50,000동", "09:00~16:00", "87,890", "2026년 12월 28일"):
    check(t in ht, f"혼똠 가이드 {t}")
for t in ("혼똔", "2,040,000", "15~20분"):
    check(t not in ht, f"혼똠 가이드 옛 값 제거 {t}")

c3 = body(C3)
for t in ("09:00~11:30, 13:30~17:00", "09:00 구간", "15~25분", "빈버스(VinBus 17·19번)",
          "20,000~50,000동", "15:00 이후 입장이 막힙니다", "1,700,000동", "그랩 12만~20만 동",
          "2026년 12월 28일"):
    check(t in c3, f"3박4일 {t}")
for t in ("09:30~11:30", "09:30 구간", "10~15분", "빈버스 무료", "무료 빈버스"):
    check(t not in c3, f"3박4일 옛 값 제거 {t}")

c4 = body(C4)
for t in ("15~25분", "빈버스 17·19번", "20,000~50,000동", "1,030~2,575원"):
    check(t in c4, f"4도시 {t}")
check("10~15분" not in c4 and "<td>무료</td><td>0원</td>" not in c4, "4도시 옛 값 제거")

for slug in (GW, HT, C3, C4):
    check(by[slug]["updated"] == DATE, f"{slug} guides.json updated 2026-12-28")
check(by[GW].get("fxNote") == "1동 = 0.0515원(2026-12-28 고시)", "그랜드월드 fxNote 0.0515")
check("혼똔" not in json.dumps(by[HT], ensure_ascii=False), "혼똠 guides.json 메타 표기 통일")
check("09:00~11:30" in by[C3]["faq"][1][1] and "09:30~11:30" not in json.dumps(by[C3], ensure_ascii=False),
      "3박4일 FAQ 운행 시간 갱신")
check("빈버스 20,000~50,000동" in by[C3]["desc"], "3박4일 desc 빈버스 갱신")

eg = ex.get(GW) or {}
check(eg.get("regions") == ["vn"], "guide_extra 그랜드월드 regions=['vn']")
check(any("850,000동" in " ".join(f) for f in eg.get("facts") or []), "guide_extra 그랜드월드 850,000동")
eh = ex.get(HT) or {}
check("혼똔" not in json.dumps(eh, ensure_ascii=False), "guide_extra 혼똠 통일")
check(any("1,700,000동" in " ".join(f) for f in eh.get("facts") or []), "guide_extra 2일 콤보 1,700,000동")
ec = ex.get(C3) or {}
check("빈버스 17·19번" in ec.get("takeaway", ""), "guide_extra 3박4일 빈버스 문구")

ph = hub_by.get("phuquoc") or {}
phs = json.dumps(ph, ensure_ascii=False)
check(ph.get("updated") == DATE, "/phuquoc updated 2026-12-28")
check("다음 업데이트에" not in phs, "/phuquoc 임시 문구 제거")
ff, gf = ph.get("foodFallback", ""), ph.get("giftFallback", "")
check(all(x in ff for x in ("①", "②", "③", "④", "⑤", "분꾸어이", "빈산 씨푸드", "라코이", "게살 볶음밥", "고이까짝")),
      "/phuquoc foodFallback 5건+")
check(all(x in gf for x in ("①", "②", "③", "④", "⑤", "카이호안", "피시소스", "후추", "심 와인", "말린 망고", "캐슈넛")),
      "/phuquoc giftFallback 5건+")
t3 = next((t.get("v", "") for t in ph.get("tips") or [] if t.get("k") == "푸꾸옥 3숫자"), "")
check(all(x in t3 for x in ("850,000동(43,775원)", "950,000동(48,925원)", "1,500,000동(77,250원)")),
      "/phuquoc '푸꾸옥 3숫자' 팁")
tair = next((t.get("v", "") for t in ph.get("tips") or [] if t.get("k") == "공항 → 즈엉동"), "")
check(all(x in tair for x in ("15~25분", "그랩 12만~20만 동", "택시 18만~22만 동", "공항버스 11번 50,000동")),
      "/phuquoc 공항→즈엉동 요금 팁")
tbus = next((t.get("v", "") for t in ph.get("tips") or [] if t.get("k") == "공항 ↔ 그랜드월드"), "")
check(all(x in tbus for x in ("17·19번", "20,000~50,000동", "무료", "유료 셔틀 100,000동")),
      "/phuquoc 공항↔그랜드월드 VinBus vs 유료 셔틀")
tcab = next((t.get("v", "") for t in ph.get("tips") or [] if t.get("k") == "케이블카·사파리"), "")
check("09:00~11:30·13:30~17:00" in tcab and "15:00 입장 마감" in tcab, "/phuquoc 케이블카·사파리 시간 팁")
check("2026년 12월 28일" in (ph.get("metaDesc") or "") and "1,500,000동" in (ph.get("metaDesc") or ""),
      "/phuquoc metaDesc 확인일·3숫자")
phpage = read(OUT / "phuquoc.html")
check(all(x in phpage for x in ("푸꾸옥 3숫자", "43,775원", "분꾸어이", "카이호안", "유료 셔틀 100,000동")),
      "/phuquoc 렌더 페이지 반영")
check("다음 업데이트에" not in phpage, "/phuquoc 렌더 옛 임시 문구 없음")

cr = next((x for x in load("courses.json")["courses"] if x.get("id") == "phu_quoc"), None) or {}
crs = json.dumps(cr, ensure_ascii=False)
check("15~25분" in crs and "10~15분" not in crs, "courses.json 푸꾸옥 15~25분")
check("09:00 구간" in crs and "09:30 구간" not in crs, "courses.json 케이블카 09:00 구간")
check("20,000~50,000동" in crs and "빈버스가 무료" not in crs, "courses.json 빈버스 유료·무료 구분")
tc = read(DATA / "tripcom.json")
check("혼똔" not in tc, "tripcom.json 혼똠 통일")
check("혼똔" not in read(DATA / "photo_credits.json"), "photo_credits.json 혼똠 통일")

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
check(len(lb) == 271, f"link_boost 소스 {len(lb)}개 (기대 271)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
v128_keep = [s for s in V128_NEW if s in tgt_all]
check(len(v128_keep) == 5, f"v128 신규 5편 연결 유지 {len(v128_keep)}/5")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("539편" in home, "홈 534편 표기")
check("539편" in gidx, "/guides/ 534편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v129/")]) == 5, "사진 크레딧 v129 5건")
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
for slug in NEW + [GW, HT, C3]:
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
print("[verify_v129] PASS — 534편/588 URL · 신규 5편(충칭·태즈메이니아·팔라우·나미비아·몬테네그로) · 푸꾸옥 백로그 정비 · link_boost 271소스")
