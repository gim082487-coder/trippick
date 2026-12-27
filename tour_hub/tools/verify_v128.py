#!/usr/bin/env python3
"""v128 검증 — 신규 가이드 5편(524→529) · 사이판 백로그 정비 · link_boost 249소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v128.py

검사 항목
 1. 규모 — 가이드 529 · 허브 36 · 사이트맵 583 · sitemap-guides 530 · HTML 586 · 검색 색인 744 · /prep 247
 2. 신규 5편 — 본문 5,500자+ · 표 12~15 · FAQ 5 · related 6(양방향 6) · 히어로/OG/WebP · 제휴 9~10 · 사진 크레딧 v128
 3. 수치 스팟체크 — 칠레 / 도미니카공화국 / 코스타리카 / 그리스 / 와카야마
 4. 사이판 백로그 — 3박4일(환율 1,335.11·계단 110·환경세 5달러·택시 12km/20분·팁 15~20%) ·
    괌 vs 사이판(거리·계단·환율) · 렌터카(사이판 알라모 7.95달러) · /saipan(3숫자·tips·food/gift 실값·metaDesc) · guide_extra
 5. 내부 링크 — link_boost 249개 소스 카드 렌더, 신규 5편 4개 이상 소스 · 카드 4개 이하 · v127 신규 5편 연결 유지
 6. 전편 감사 — related 6+ · 홈 529편 · 사진 크레딧 v128 5건·v127 5건 유지 · 애드센스 3슬롯 · ads.txt · v94_audit PASS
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
    "chile-santiago-atacama-6n8d-guide",
    "dominican-republic-punta-cana-santo-domingo-5n7d-guide",
    "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
    "greece-athens-delphi-meteora-6n7d-guide",
    "japan-wakayama-koyasan-kumano-3n4d-guide",
]
V127_NEW = [
    "argentina-buenos-aires-iguazu-6n8d-guide",
    "cuba-havana-varadero-5n7d-guide",
    "china-yunnan-lijiang-dali-4n5d-guide",
    "laos-vientiane-vang-vieng-3n4d-guide",
    "australia-perth-fremantle-rottnest-4n5d-guide",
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
check(len(guides) == 529, f"가이드 {len(guides)}편 (기대 529)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 583 and len(set(locs)) == 583, f"sitemap {len(locs)} URL (기대 583, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 530, "sitemap-guides 530")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 36, "sitemap-hubs 36")
check(len(list(OUT.rglob("*.html"))) == 586, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 586)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 744 and c["가이드"] == 529 and c["도시"] == 36 and c["투어"] == 179,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 247, "/prep 247편")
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
    check(12 <= b.count('class="tb"') <= 15, f"{slug} 표 {b.count('class=\"tb\"')}개 (기대 12~15)")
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
    cred = credits.get(f"v128/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록(v128)")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(9 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == "2026-12-27" and g["published"] == "2026-12-27" and "2026년 12월 27일" in b,
          f"{slug} 기준일 2026-12-27")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    local = re.findall(r'href="([a-z0-9\-]+\.html)"', b)
    miss = [l for l in local if not (ROOT / "content" / "guides" / l).exists()]
    check(not miss, f"{slug} 본문 내부 링크 {len(local)}개 모두 존재" + ("" if not miss else f" · 누락 {miss}"))

print("[3] 수치 스팟체크")
spot = {
    NEW[0]: ["무비자 90일", "SAG", "Centropuerto", "2,500페소", "3,297원", "26,000페소", "34,287원", "895페소",
             "9,200페소", "12,000페소", "4,900~6,180페소", "2시간 04~11분", "17,900페소", "23,605원", "37,900페소",
             "10,800페소", "50,000페소", "15,000페소", "40,000페소", "1.3187원", "1,335.11원", "6,623,981",
             "약 662만 원", "29.0℃", "27.5℃", "2026년 12월 27일"],
    NEW[1]: ["무비자 30일", "Tourist Card", "e-Ticket", "40.62달러", "54,232원", "1,469달러", "1,961,282원",
             "40달러", "10.95달러", "14,619원", "11달러", "14,686원", "35달러", "46,729원", "400~500페소",
             "59~70달러", "78,772~93,458원", "65~90달러", "329달러", "439,252원", "878달러", "1,172,230원",
             "21.9974원", "1,335.11원", "6,328,411", "약 633만 원", "28.4℃", "27℃", "2026년 12월 27일"],
    NEW[2]: ["무비자 최대 180일", "Group 1", "29달러", "810콜론", "2,442원", "750콜론/km", "14,250콜론",
             "4,190~4,300콜론", "33달러", "44,058원", "16.95달러", "22,630원", "20달러", "26,702원", "32달러",
             "52달러", "69,426원", "115달러", "29달러", "38,718원", "SINAC", "3.0146원", "1,335.11원",
             "6,218,807", "약 622만 원", "20.5℃", "14.6℃", "2026년 12월 27일"],
    NEW[3]: ["솅겐 무비자 90일", "EES", "9유로", "12,876원", "5.50유로", "7,868원", "50유로", "71,531원",
             "65유로", "30유로", "42,918원", "20유로", "28,612원", "18.10유로", "25,894원", "36.30유로",
             "51,931원", "63.20유로", "90,415원", "30.90유로", "5유로", "7,153원", "1,430.62원", "4,752,550",
             "약 475만 원", "14.4℃", "8.7℃", "2026년 12월 27일"],
    NEW[4]: ["무비자 90일", "1,400엔", "11,557원", "2,600엔", "880엔", "920엔", "410엔", "3,384원", "1,200엔",
             "9,906원", "3,980엔", "32,854원", "4,910엔", "40,531원", "1,000엔", "2,500엔", "36,000엔",
             "297,173원", "17,650엔", "145,697원", "5,300엔", "43,750원", "500엔", "4,127원", "970엔",
             "2,100엔", "630엔", "6.3℃", "825.48원", "1,769,965", "약 177만 원", "2026년 12월 27일"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 사이판 백로그 정비")
s34 = body("saipan-3n4d-course-budget")
for t in ("1달러 = 1,335.11원", "1,273,593원", "1,379,304원", "1,563,903원", "168,224원", "133,511원",
          "80,107원", "93,458원", "373,832원", "약 12km, 20분 안팎", "약 110단", "그로토 환경세 5달러",
          "15~20%", "2026-12-27"):
    check(t in s34, f"3박4일 {t}")
for t in ("1,344.09", "84,677", "169,355", "1,279,300", "116단", "10~15%", "8km, 15분", "25~35달러"):
    check(t not in s34, f"3박4일 옛 값 제거 {t}")
g34 = by["saipan-3n4d-course-budget"]
check(g34["updated"] == "2026-12-27" and "1,335.11원" in g34.get("fxNote", ""), "3박4일 guides.json updated·fxNote")
check("84,112원" in g34["faq"][2][1] and "168,224원" in g34["faq"][2][1], "3박4일 FAQ 마나가하 84,112원")
check("1,273,593원" in g34["faq"][4][1] and "1,563,903원" in g34["faq"][4][1], "3박4일 FAQ 2인 경비")
check("127만~156만" in g34["navTitle"] and "127만" in g34["seoTitle"], "3박4일 제목 127만~156만")

cmp_ = body("guam-vs-saipan-comparison")
for t in ("1달러 = 1,335.11원", "약 12km · 20분 안팎", "택시 $25~30", "계단 약 110단", "환경세 $5", "식당 15~20%"):
    check(t in cmp_, f"괌vs사이판 {t}")
for t in ("11km", "110개", "10~15%", "1,335원"):
    check(t not in cmp_, f"괌vs사이판 옛 값 제거 {t}")
check(by["guam-vs-saipan-comparison"]["updated"] == "2026-12-27", "괌vs사이판 updated 2026-12-27")

rl = body("guam-saipan-rental-car-license-guide")
check("사이판 알라모 CDW 자기부담은" in rl and "500달러" in rl and "하루 7.95달러+세금" in rl,
      "렌터카 사이판 알라모 구분 문장(자기부담 500·면책 7.95달러)")
check("18~21세" in rl and "1달러 = 1,338.69원" in rl, "렌터카 알라모 최소 나이·환율 유지")
check(by["guam-saipan-rental-car-license-guide"]["updated"] == "2026-12-27", "렌터카 updated 2026-12-27")

sb = hub_by.get("saipan") or {}
sbs = json.dumps(sb, ensure_ascii=False)
check(sb.get("updated") == "2026-12-27", "/saipan updated 2026-12-27")
check(any(t.get("k") == "입국 서류" and t.get("v") == "사이판만 가면 무료 G-CNMI ETA(최대 45일·유효 2년). 출발 5일 전까지·전자여권 (하와이·미국 본토 이어갈 때만 ESTA)"
          for t in sb.get("tips") or []), "/saipan 입국 서류 팁 교체")
check(any(t.get("k") == "사이판 3숫자" and t.get("v") == "무료 G-CNMI ETA 45일 · 마나가하섬 1인 63달러(84,112원) · 공항→가라판 택시 25~30달러(33,378~40,053원)"
          for t in sb.get("tips") or []), "/saipan '사이판 3숫자' 팁")
rt = next((t.get("v", "") for t in sb.get("tips") or [] if t.get("k") == "렌터카 안전운전"), "")
check(all(x in rt for x in ("300달러", "500달러", "9 CMC §5952", "스쿨버스 양방향 정지", "21세(토요타)/18세(내셔널)", "추가 운전자 등록")),
      "/saipan 렌터카 안전운전 팁")
ff, gf = sb.get("foodFallback", ""), sb.get("giftFallback", "")
check("다음 업데이트에" not in sbs, "/saipan 임시 문구 제거")
check(all(x in ff for x in ("①", "②", "③", "④", "⑤", "켈라구엔", "Ben Ki", "Kanto Diyes", "Shirley's")), "/saipan foodFallback 5건+")
check(all(x in gf for x in ("①", "②", "③", "④", "⑤", "마리아나스 커피", "13.99달러", "테니안 핫페퍼", "22달러", "MADE IN SAIPAN", "I♥SAIPAN")), "/saipan giftFallback 5건+")
check("2026년 12월 27일" in (sb.get("metaDesc") or "") and "G-CNMI ETA" in (sb.get("metaDesc") or ""), "/saipan metaDesc 확인일·내용")
spage = read(OUT / "saipan.html")
check("사이판 3숫자" in spage and "84,112원" in spage and "켈라구엔" in spage and "13.99달러" in spage,
      "/saipan 렌더 페이지 반영")
check("ESTA 40.62달러(54,230원)" not in spage, "/saipan 옛 ESTA 팁 제거")

e34 = ex["saipan-3n4d-course-budget"]
check(any("84,112원" in " ".join(f) for f in e34["facts"]), "guide_extra 3박4일 84,112원")
check(any("25~30달러" in " ".join(f) for f in e34["facts"]), "guide_extra 3박4일 택시 25~30달러")
check(any("12km" in " ".join(f) for f in ex["guam-vs-saipan-comparison"]["facts"]), "guide_extra 괌vs사이판 12km")
check(any("7.95달러" in " ".join(f) for f in ex["guam-saipan-rental-car-license-guide"]["facts"]), "guide_extra 렌터카 7.95달러")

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
check(len(lb) == 249, f"link_boost 소스 {len(lb)}개 (기대 249)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
v127_keep = [s for s in V127_NEW if s in tgt_all]
check(len(v127_keep) == 5, f"v127 신규 5편 연결 유지 {len(v127_keep)}/5")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("529편" in home, "홈 529편 표기")
check("529편" in gidx, "/guides/ 529편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v128/")]) == 5, "사진 크레딧 v128 5건")
check(len([k for k in credits if k.startswith("v127/")]) == 5, "사진 크레딧 v127 5건 유지")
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
print("[verify_v128] PASS — 529편/583 URL · 신규 5편(칠레·도미니카공화국·코스타리카·그리스·와카야마) · 사이판 백로그 정비 · link_boost 249소스")
