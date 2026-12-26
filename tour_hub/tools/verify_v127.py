#!/usr/bin/env python3
"""v127 검증 — 신규 가이드 5편(519→524) · 나고야 백로그 정비 · link_boost 244소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v127.py

검사 항목
 1. 규모 — 가이드 524 · 허브 36 · 사이트맵 578 · sitemap-guides 525 · HTML 581 · 검색 색인 739 · /prep 242
 2. 신규 5편 — 본문 5,500자+ · 표 11~14 · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 9~10 · 사진 크레딧 v127
 3. 수치 스팟체크 — 아르헨티나 / 쿠바 / 윈난 / 라오스 / 퍼스
 4. 나고야 백로그 — 3박4일(1,500엔·2,900엔·2시간 15~30분·825.58원·57만 4,233원) ·
    레고랜드(지브리파크 3,300~7,800엔·나고야성 1,000엔·나바나 12/26~2/28) · /nagoya(3숫자·food/gift 실값·스탠더드 vs 프리미엄·TNA5223128 ~12/31) · guide_extra facts
 5. 내부 링크 — link_boost 244개 소스 카드 렌더, 신규 5편 4개 이상 소스 · 카드 4개 이하 · v126 신규 5편 연결 유지
 6. 전편 감사 — related 6+ · 홈 524편 · 사진 크레딧 v127 5건·v126 5건 유지 · 애드센스 3슬롯 · ads.txt · v94_audit PASS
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
    "argentina-buenos-aires-iguazu-6n8d-guide",
    "cuba-havana-varadero-5n7d-guide",
    "china-yunnan-lijiang-dali-4n5d-guide",
    "laos-vientiane-vang-vieng-3n4d-guide",
    "australia-perth-fremantle-rottnest-4n5d-guide",
]
V126_NEW = [
    "china-hainan-sanya-4n5d-guide",
    "spain-valencia-3n4d-guide",
    "usa-miami-key-west-4n5d-guide",
    "fiji-nadi-denarau-yasawa-5n7d-guide",
    "indonesia-lombok-gili-4n5d-guide",
]
NAGOYA = [
    "nagoya-3n4d-course-budget",
    "nagoya-legoland-nabana-no-sato-guide",
    "nagoya-ghibli-shirakawago-takayama-course",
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
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 242, "/prep 242편")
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
    cred = credits.get(f"v127/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록(v127)")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(9 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == "2026-12-26" and g["published"] == "2026-12-26" and "2026년 12월 26일" in b,
          f"{slug} 기준일 2026-12-26")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    local = re.findall(r'href="([a-z0-9\-]+\.html)"', b)
    miss = [l for l in local if not (ROOT / "content" / "guides" / l).exists()]
    check(not miss, f"{slug} 본문 내부 링크 {len(local)}개 모두 존재" + ("" if not miss else f" · 누락 {miss}"))

print("[3] 수치 스팟체크")
spot = {
    NEW[0]: ["무비자 90일", "16,500페소", "13,518원", "1,966페소", "1,611원", "60,000페소", "49,158원",
             "37,000페소", "30,314원", "100,000페소", "81,930원", "0.8193원", "6,439,221", "약 644만 원",
             "29.0℃", "31.3℃", "Gran Aventura", "Teatro Colón", "2026년 12월 26일"],
    NEW[1]: ["e-Visa", "90일", "22유로", "31,474원", "934 CUP", "25~35달러", "33,378~46,729원", "15유로",
             "21,459원", "1,335.11원", "6,833,671", "약 683만 원", "27.0℃", "20.4℃", "D'Viajeros",
             "2026년 12월 26일"],
    NEW[2]: ["무비자 30일", "2028년 12월 31일", "07:25→11:40", "105~155.5위안", "56~80위안", "100위안",
             "19,956원", "120위안", "23,947원", "75위안", "14,967원", "4,506m", "199.56원", "2,211,785",
             "약 221만 원", "14.9℃", "2026년 12월 26일"],
    NEW[3]: ["무비자 30일", "LDIF", "10:35→14:00", "15.97~17.82달러", "21,322~23,792원", "90,000~120,000킵",
             "90~135달러", "120,160~180,240원", "20,000킵", "59.84원", "993,560", "약 99만 원", "27.4℃",
             "18.2℃", "2026년 12월 26일"],
    NEW[4]: ["ETA", "subclass 601", "20호주달러", "17,406원", "3.50호주달러", "3,046원", "87.50호주달러",
             "76,153원", "35호주달러", "29.6℃", "16.6℃", "870.32원", "3,232,195", "약 323만 원",
             "2026년 12월 26일"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 나고야 백로그 정비")
n34 = body("nagoya-3n4d-course-budget")
check("메이테츠 직행버스 1,500엔(2026-12-01 개정)" in n34, "3박4일 메이테츠 직행버스 1,500엔(2026-12-01 개정)")
check("2,900엔(2026-12-01 개정)" in n34, "3박4일 농히버스 2,900엔(2026-12-01 개정)")
check("2,800엔" not in n34 and "844.26" not in n34, "3박4일 옛 값(2,800엔·844.26원) 제거")
check("2시간 15~30분" in n34 and n34.count("2시간 30분") == 1, "3박4일 히다 2시간 15~30분(체류 문구 1곳만 2시간 30분)")
check("825.58원" in n34 and "100엔 825.58원" in n34, "3박4일 환율 825.58원")
check("57만 4,233원" in n34 and "57만 원" in n34 and "58만 205원" not in n34, "3박4일 2인 경비 57만 4,233원")
check("농히버스 2,800엔" not in json.dumps(by["nagoya-3n4d-course-budget"], ensure_ascii=False), "3박4일 FAQ 농히버스 2,800엔 제거")

lg = body("nagoya-legoland-nabana-no-sato-guide")
check("3,300~4,500엔" not in lg, "레고랜드 지브리파크 4,500엔 오기 제거")
check("스탠더드 3,300/3,800엔 · 프리미엄 7,300/7,800엔" in lg, "레고랜드 지브리파크 스탠더드·프리미엄 병기")
check("나고야성 1,000엔(2026년 10월 1일 인상)" in lg and "나고야성 500엔" not in lg
      and '<td>나고야성</td><td class="num">500엔' not in lg, "레고랜드 나고야성 1,000엔 통일")
check("12월 26일~2월 28일은 다시 편의점 3,000엔·현장 3,200엔 구간" in lg, "나바나 12/26~2/28 구간 안내")
check("2026년 12월 26일에 다시 확인했습니다" in lg, "레고랜드 재확인일 2026-12-26")

nb = hub_by.get("nagoya") or {}
nbs = json.dumps(nb, ensure_ascii=False)
check(nb.get("updated") == "2026-12-26", "/nagoya updated 2026-12-26")
check("다음 업데이트에" not in nbs, "/nagoya 임시 문구 제거")
check(nb.get("foodFallback", "").count("①") >= 1 and nb.get("foodFallback", "").count("②") >= 1
      and nb.get("foodFallback", "").count("③") >= 1 and "히쓰마부시" in nb.get("foodFallback", "")
      and "미소카쓰" in nb.get("foodFallback", "") and "기시멘" in nb.get("foodFallback", ""),
      "/nagoya foodFallback 5건+")
check("유카리" in nb.get("giftFallback", "") and "샤치모나카" in nb.get("giftFallback", "")
      and "아카후쿠" in nb.get("giftFallback", "") and nb.get("giftFallback", "").count("①") >= 1,
      "/nagoya giftFallback 5건+")
check(any(t.get("k") == "나고야 3숫자" and "뮤스카이 1,430엔 · 지브리파크 3,300엔 · 시라카와고 3,600엔" in t.get("v", "")
          for t in nb.get("tips") or []), "/nagoya '나고야 3숫자' 팁")
check(any(t.get("k") == "지브리파크 스탠더드 vs 프리미엄" and "7,300/7,800엔" in t.get("v", "") and "3,300/3,800엔" in t.get("v", "")
          for t in nb.get("tips") or []), "/nagoya 스탠더드 vs 프리미엄 한 줄 요약")
check(any("TNA5223128" in t.get("v", "") and "~12/31" in t.get("v", "") for t in nb.get("tips") or []),
      "/nagoya TNA5223128 ~12/31 만료일 명시")
check("12월 26일" in (nb.get("metaDesc") or ""), "/nagoya metaDesc 확인일 갱신")
npage = read(OUT / "nagoya.html")
check("나고야 3숫자" in npage and "히쓰마부시" in npage and "유카리" in npage, "/nagoya 렌더 페이지 반영")

e34 = ex["nagoya-3n4d-course-budget"]
check(any(f[0] == "지브리파크" and "3,800" in f[1] and "7,300/7,800" in f[1] for f in e34["facts"]),
      "guide_extra 3박4일 지브리파크 주말 3,800·프리미엄 병기")
check(any(f[0] == "시라카와고 버스" and "2,900엔" in f[1] and "다카야마→시라카와고" in f[1] and "2026-12-01" in f[1]
          for f in e34["facts"]), "guide_extra 3박4일 시라카와고 버스 구간·개정일")
egh = ex["nagoya-ghibli-shirakawago-takayama-course"]
check(any(f[0] == "시라카와고 버스" and "2026-12-01" in f[1] and "다카야마→시라카와고" in f[1] for f in egh["facts"]),
      "guide_extra 지브리 시라카와고 버스 구간·개정일")
for s in ("nagoya-3n4d-course-budget", "nagoya-legoland-nabana-no-sato-guide"):
    check(by[s].get("updated") == "2026-12-26", f"{s} updated 2026-12-26")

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
check(len(lb) == 244, f"link_boost 소스 {len(lb)}개 (기대 244)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
v126_keep = [s for s in V126_NEW if s in tgt_all]
check(len(v126_keep) == 5, f"v126 신규 5편 연결 유지 {len(v126_keep)}/5")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("524편" in home, "홈 524편 표기")
check("524편" in gidx, "/guides/ 524편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v127/")]) == 5, "사진 크레딧 v127 5건")
check(len([k for k in credits if k.startswith("v126/")]) == 5, "사진 크레딧 v126 5건 유지")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")
ads = read(OUT / "ads.txt")
check("google.com, pub-9563082990728787, DIRECT, f08c47fec0942fa0" in ads, "ads.txt 내용")
rob = read(OUT / "robots.txt")
check("Sitemap:" in rob and "sitemap-index.xml" in rob, "robots.txt 사이트맵")
hd = read(OUT / "_headers")
check("X-Robots-Tag" in hd and "sitemap" in hd, "_headers 사이트맵 noindex 해제 규칙")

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
print("[verify_v127] PASS — 524편/578 URL · 신규 5편(아르헨티나·쿠바·윈난·라오스·퍼스) · 나고야 백로그 정비 · link_boost 244소스")
