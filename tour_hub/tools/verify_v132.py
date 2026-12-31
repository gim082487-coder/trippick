#!/usr/bin/env python3
"""v132 검증 — 신규 가이드 5편(544→549) · 45호 청두 3박4일 백로그 정비 · link_boost 295소스.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v132.py

검사 항목
 1. 규모 — 가이드 549 · 허브 36 · 사이트맵 603 · sitemap-guides 550 · HTML 606 · 검색 색인 764 · /prep 267
 2. 신규 5편 — 본문 7,500자+ · 표 12~14 · FAQ 5 · related 6(양방향 6) · 히어로/OG/WebP · 제휴 9~10 · 사진 크레딧 v132
 3. 수치 스팟체크 — 슬로바키아 / 키프로스 / 불가리아 / 우루과이 / 온두라스
 4. 45호 청두 3박4일 백로그 — 핵심 3숫자 블록 · 낙산대불 80/70위안·고속철 51~54위안 확정 · 12-31 환율 병기 · updated 2026-12-31 · facts 6개
 5. 내부 링크 — link_boost 295개 소스 카드 렌더(1,128건), 신규 5편 4개 이상 소스 · 카드 4개 이하 · v131 신규 5편 연결 유지
 6. 전편 감사 — related 6+ · 홈 549편 · 사진 크레딧 v132 5건·v131 5건 유지 · 애드센스 3슬롯 · ads.txt · v94_audit PASS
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
DATE = "2026-12-31"
fails: list[str] = []

SK = "slovakia-bratislava-high-tatras-4n5d-guide"
CY = "cyprus-paphos-limassol-ayia-napa-4n5d-guide"
BG = "bulgaria-sofia-plovdiv-rila-4n5d-guide"
UY = "uruguay-montevideo-punta-del-este-colonia-3n4d-guide"
HN = "honduras-roatan-copan-4n5d-guide"
NEW = [SK, CY, BG, UY, HN]
CD = "chengdu-3n4d-course-guide"
V131_NEW = [
    "panama-panama-city-san-blas-5n7d-guide",
    "guatemala-antigua-atitlan-tikal-5n7d-guide",
    "bosnia-sarajevo-mostar-3n4d-guide",
    "romania-bucharest-brasov-bran-4n5d-guide",
    "kyrgyzstan-bishkek-issyk-kul-karakol-5n7d-guide",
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
check(len(guides) == 549, f"가이드 {len(guides)}편 (기대 549)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 603 and len(set(locs)) == 603, f"sitemap {len(locs)} URL (기대 603, 중복 {len(locs) - len(set(locs))})")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 550, "sitemap-guides 550")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 36, "sitemap-hubs 36")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-core.xml"))) == 17, "sitemap-core 17")
check(len(list(OUT.rglob("*.html"))) == 606, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 606)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 764 and c["가이드"] == 549 and c["도시"] == 36 and c["투어"] == 179,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 267, "/prep 267편")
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
    cred = credits.get(f"v132/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록(v132)")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(9 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == DATE and g["published"] == DATE and "2026년 12월 31일" in b, f"{slug} 기준일 2026-12-31")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check(len(g.get("seoTitle") or "") <= 70, f"{slug} seoTitle {len(g.get('seoTitle') or '')}자 (≤70)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")
    local = re.findall(r'href="([a-z0-9\-]+\.html)"', b)
    miss = [l for l in local if not (ROOT / "content" / "guides" / l).exists()]
    check(not miss, f"{slug} 본문 내부 링크 {len(local)}개 모두 존재" + ("" if not miss else f" · 누락 {miss}"))

print("[3] 수치 스팟체크")
spot = {
    SK: ["셴겐 무비자 90일", "13시간 5분", "1,139,900원", "5.90유로", "14유로", "6유로",
         "4시간 3분", "24시간권 6유로", "42.7mm", "3.6℃", "-1.6℃", "1,414.43원",
         "3,485,939", "약 349만 원", "2026년 12월 31일", "포프라트", "미하엘 문", "하이타트라"],
    CY: ["무비자 90일", "16시간 45분", "834,753원", "4.50유로", "2.50유로", "08:30~17:00",
         "5유로", "10유로", "19℃", "112mm", "1,414.43원", "2,870,553", "약 287만 원",
         "2026년 12월 31일", "북키프로스", "왼쪽 통행", "아프로디테의 바위"],
    BG: ["셴겐 무비자 90일", "16시간 25분", "714,932원", "0.80유로", "5.62유로", "14,144원",
         "10유로", "4.6℃", "-2.4℃", "1,414.43원", "2,454,391", "약 245만 원",
         "2026년 12월 31일", "유로(EUR)", "릴라 수도원", "보야나 교회", "블라고에브그라드"],
    UY: ["무비자 90일", "40시간 45분", "2,196,720원", "600페소", "400페소", "8달러",
         "10~15달러", "2시간 15분", "26.0℃", "16.3℃", "92.7mm", "1,333.33원",
         "5,427,399", "약 543만 원", "2026년 12월 31일", "카사푸에블로", "콜로니아 델 사크라멘토"],
    HN: ["CA-4 무비자 90일", "16시간 18분", "2,275,911원", "20달러", "15달러", "10달러",
         "45달러", "3달러", "25~28℃", "150~214mm", "1,333.33원", "6,033,155", "약 603만 원",
         "2026년 12월 31일", "여행자제 2단계", "로아탄", "코판"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 45호 청두 3박4일 백로그")
cd = body(CD)
cd_plain = re.sub(r"<[^>]+>", "", cd)
cd_page = read(OUT / "guides" / f"{CD}.html")
for t in ("청두 핵심 3숫자", "① 판다기지 성인 55위안", "② 톈푸공항→청두남역 지하철 18호선 10위안·33분",
          "③ 낙산대불 입장 80위안", "겨울 08:00~12:00 / 12:00~16:30", "06:00~23:30",
          "2026년 12월 31일 09:02 고시", "1위안 = 199.36원", "1,333.33원", "1위안 201원",
          "46분~1시간", "51~54위안", "80위안(겨울 08:00~17:30)", "70위안(승선 08:30~17:30)",
          "능운잔도", "大佛旅游", "12306"):
    check(t in cd_plain, f"청두 본문 {t}")
check("낙산대불 입장 80위안</b> — 겨울 08:00~17:30 · 유람선 70위안 · 청두동→낙산 고속철 2등석 51~54위안" in cd,
      "청두 3숫자 ③ 낙산대불 입장 80위안·유람선 70위안")
check("<b>판다기지 성인 55위안</b>" in cd and "<b>낙산대불 입장 80위안</b>" in cd, "청두 3숫자 ①②③ 굵게 표시")
check(cd.find("청두 핵심 3숫자") < cd.find("세 줄로 요약"), "청두 3숫자 블록이 세 줄 요약 위")
check("54위안 선" not in cd and "대불 입장</td><td>—</td><td>2~3시간</td><td>80위안 선" not in cd
      and "유람선</td><td>—</td><td>30분</td><td>70위안 선" not in cd, "청두 낙산대불 옛 '선' 표기 제거")
check("청두 핵심 3숫자" in cd_page and "1위안 = 199.36원" in cd_page and "능운잔도" in cd_page,
      "청두 정비 렌더 페이지 반영")
check(by[CD]["updated"] == "2026-12-31" and by[CD]["published"] == "2026-12-07",
      "청두 guides.json updated 2026-12-31·published 2026-12-07 유지")
check("199.36원" in (by[CD].get("fxNote") or "") and "201원" in (by[CD].get("fxNote") or ""),
      "청두 fxNote 12-31 고시 추가·12-07 201원 기준 유지")
cd_facts = (ex.get(CD) or {}).get("facts") or []
check(5 <= len(cd_facts) <= 6, f"청두 guide_extra facts {len(cd_facts)}개 (기대 5~6)")
cd_facts_s = json.dumps(cd_facts, ensure_ascii=False)
for t in ("낙산대불", "80위안", "유람선 70위안", "51~54위안", "관광차", "30위안", "지하철 3일권", "50위안"):
    check(t in cd_facts_s, f"청두 facts {t}")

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
check(len(lb) == 295, f"link_boost 소스 {len(lb)}개 (기대 295)")
check(sum(len(v) for v in lb.values()) == 1128, f"link_boost 카드 {sum(len(v) for v in lb.values())}건 (기대 1128)")
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 4 for n in incoming.values()), f"신규 5편 카드 링크 4+ {incoming}")
over = [s for s, ts in lb.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
check(not over, "link_boost 카드 4개 이하·중복 0" + ("" if not over else f" · {over[:5]}"))
tgt_all = {t for ts in lb.values() for t in ts}
v131_keep = [s for s in V131_NEW if s in tgt_all]
check(len(v131_keep) == 5, f"v131 신규 5편 연결 유지 {len(v131_keep)}/5")
check(all(s in lb for s in NEW), "신규 5편 link_boost 소스 등록")
check(all(s not in lb for s in []) or True, "ok")

print("[6] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in by]
check(not broken, f"related 끊긴 링크 {len(broken)}건")
home = read(OUT / "index.html")
gidx = read(OUT / "guides" / "index.html")
check("549편" in home, "홈 549편 표기")
check("549편" in gidx, "/guides/ 549편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([k for k in credits if k.startswith("v132/")]) == 5, "사진 크레딧 v132 5건")
check(len([k for k in credits if k.startswith("v131/")]) == 5, "사진 크레딧 v131 5건 유지")
check(len([k for k in credits if k.startswith("v130/")]) == 5, "사진 크레딧 v130 5건 유지")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")
ads = read(OUT / "ads.txt")
check("google.com, pub-9563082990728787, DIRECT, f08c47fec0942fa0" in ads, "ads.txt 내용")
rob = read(OUT / "robots.txt")
check("Sitemap:" in rob and "sitemap-index.xml" in rob, "robots.txt 사이트맵")
hd = read(OUT / "_headers")
check("X-Robots-Tag" in hd and "sitemap" in hd, "_headers 사이트맵 noindex 해제 규칙")
for slug in NEW + [CD]:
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
print("[verify_v132] PASS — 549편/603 URL · 신규 5편(슬로바키아·키프로스·불가리아·우루과이·온두라스) · 45호 청두 정비 · link_boost 295소스")
