#!/usr/bin/env python3
"""v114 검증 — 신규 가이드 5편(454→459)·런던 4건 정비·홈 기준일 최신화.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v114.py

검사 항목
 1. 규모 — 가이드 459 · 허브 35 · 사이트맵 512 · sitemap-guides 460 · HTML 515 · 검색 색인 673 · /prep 180
 2. 신규 5편 — 본문 4,000자+ · 표 9+ · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~12 · 사진 크레딧
 3. 수치 스팟체크 — 도쿄 6,600·7,300·1,280·1,480 / 시즈오카 1,200·6,500·1,250 /
    할슈타트 12.80·4.00·49.00 / 아오모리 1,570·2,500·1,500 / 사그라다 26·36·40
 4. 2026 정정 — 도쿄 현장 매표소 존재·환불 불가·1,500엔, 시즈오카 주유패스 6,500(옛 4,570 없음)·로프웨이 12/1~21 휴업,
    할슈타트 49유로(옛 40 없음)·다흐슈타인 12/19 이전 운휴, 아오모리 미즈우미호 운휴·스카유 1,500,
    사그라다 온라인 전용
 5. 런던 정비 — 3편 1,715.27 단일(옛 1,760.56·1,730.10·1,727.12 잔존 0) · 존 요금 TfL 2026(3.90·4.80·5.90,
    옛 4.30·6.70 잔존 0) · 피카딜리 £5.90 vs 존1–6 구분 문장 · 해리포터 현장·당일 판매 없음
 6. 홈 기준일 — 히어로 eyebrow '2026년 12월 기준', 옛 '2026.11.21 기준' 잔존 0
 7. 전편 감사 — related 6+ · 제휴 6+ · 역링크 30+ · 홈 459편 · JSON-LD · 애드센스 3슬롯
"""
from __future__ import annotations

import json
import re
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
    "tokyo-harry-potter-studio-booking-guide",
    "shizuoka-fuji-view-2n3d-guide",
    "hallstatt-salzkammergut-daytrip-guide",
    "aomori-oirase-gorge-sukayu-onsen-guide",
    "barcelona-sagrada-familia-tickets-towers-guide",
]


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def strip_comments(html: str) -> str:
    return re.sub(r"<!--.*?-->", "", html, flags=re.S)


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}
hubs = load("city_hubs.json")["cities"]

print("[1] 규모")
check(len(guides) == 459, f"가이드 {len(guides)}편 (기대 459)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 512 and len(set(locs)) == 512, f"sitemap {len(locs)} URL (기대 512, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 460, "sitemap-guides 460")
check(len(list(OUT.rglob("*.html"))) == 515, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 515)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 673 and c["가이드"] == 459 and c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 180, "/prep 180편")

print("[2] 신규 5편")
credits = load("photo_credits.json").get("photos") or {}
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    text = re.sub(r"\s", "", re.sub(r"<[^>]+>", " ", body))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(body.count('class="tb"') >= 9, f"{slug} 표 {body.count('class=\"tb\"')}개 (기대 9+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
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
    cred = credits.get(f"v114/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    inline = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    spon = [a for a in inline if 'rel="noopener sponsored"' in a]
    check(8 <= len(inline) <= 12 and len(spon) == len(inline), f"{slug} 본문 제휴 {len(inline)}건(전부 sponsored)")
    check(g["updated"] == "2026-12-14" and "2026년 12월 14일" in body, f"{slug} 기준일 2026-12-14")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "tokyo-harry-potter-studio-booking-guide": [
        "6,600엔", "7,300엔", "5,500엔", "4,000엔", "1,280엔", "1,480엔", "1,500엔", "1,880엔"],
    "shizuoka-fuji-view-2n3d-guide": [
        "1,200엔", "6,500엔", "3,250엔", "1,250엔", "1,950엔", "2,300엔", "500엔", "100엔"],
    "hallstatt-salzkammergut-daytrip-guide": [
        "12.80유로", "16.70유로", "4.00유로", "8.00유로", "49.00유로", "29.00유로", "47.60유로", "50.70유로"],
    "aomori-oirase-gorge-sukayu-onsen-guide": [
        "1,570엔", "1,290엔", "2,500엔", "1,500엔", "860엔", "620엔", "3,300", "6,000엔"],
    "barcelona-sagrada-familia-tickets-towers-guide": [
        "26.00유로", "36.00유로", "40.00유로", "30.00유로", "1시간 30분", "19개", "6세 미만"],
}
for slug, keys in spot.items():
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    missing = [k for k in keys if k not in body]
    check(not missing, f"{slug} 수치 표기 {len(keys)-len(missing)}/{len(keys)} {missing[:3]}")

print("[4] 2026 정정 확인")
tk = read(ROOT / "content" / "guides" / "tokyo-harry-potter-studio-booking-guide.html")
check("현장 매표소도 있지만" in tk, "도쿄 현장 매표소 존재 명시(브리프 100% 온라인 정정)")
check("환불되지 않습니다" in tk and "1,500엔" in tk, "도쿄 환불 불가·변경 1,500엔")
check("6,600~7,300엔" in tk and "2026년 7월 1일" in tk, "도쿄 2026-07-01 개정 가격 명시")
sz = read(ROOT / "content" / "guides" / "shizuoka-fuji-view-2n3d-guide.html")
check("6,500엔" in sz and "4,570" not in sz, "시즈오카 주유패스 6,500(옛 4,570 잔존 0)")
check("12월 1일~21일" in sz and "운휴" in sz, "니혼다이라 로프웨이 12/1~21 운휴")
check("500엔" in sz and "2026년 4월 1일" in sz, "후지산 세계유산센터 500엔(2026-04 개정)")
hs = read(ROOT / "content" / "guides" / "hallstatt-salzkammergut-daytrip-guide.html")
check("49.00유로" in hs and "40.00유로" not in hs, "할슈타트 콤보 49유로(옛 40유로 잔존 0)")
check("12월 19일" in hs and "운휴" in hs, "다흐슈타인 케이블카 12/19 이전 운휴")
check("14:50" in hs and "2027-01-07~01-29" in hs, "소금광산 겨울 마지막 투어 14:50·1/7~29 휴관")
check("현금만" in hs, "페리 현금 결제 명시")
ao = read(ROOT / "content" / "guides" / "aomori-oirase-gorge-sukayu-onsen-guide.html")
check("미즈우미호는 11월 12일부터" in ao or "미즈우미호" in ao and "운휴" in ao, "겨울 미즈우미호 운휴 명시")
check("1,500엔" in ao and "12월 1일" in ao, "스카유 2026-12-01 인상 1,500엔")
check("2,500엔" in ao and "2026년 8월 1일" in ao, "핫코다 로프웨이 2026-08-01 개정 2,500엔")
check("주 5회" in ao and "화·목·금·토·일" in ao, "인천–아오모리 주 5회(브리프 3회 정정)")
bc = read(ROOT / "content" / "guides" / "barcelona-sagrada-familia-tickets-towers-guide.html")
check("온라인에서만" in bc, "사그라다 티켓 온라인 전용 명시")
check("나티비다드" in bc and "파시온" in bc, "종탑 나티비다드·파시온 비교")
check("계단이 몇 단인지는 공식 자료에 없습니다" in bc, "계단 수 미공개 사실 표기")

print("[5] 런던 정비 4건")
london3 = ["london-transport-heathrow-guide", "london-oyster-vs-contactless-card-guide",
           "london-harry-potter-studio-booking-guide"]
old_rates = ["1,760.56", "1,730.10", "1,727.12"]
mixed = {n: [r for r in old_rates if r in read(ROOT / "content" / "guides" / f"{n}.html")] for n in london3}
mixed = {k: v for k, v in mixed.items() if v}
check(not mixed, f"런던 3편 환율 1,715.27 단일 (옛 값 잔존 {mixed})")
check(all("1,715.27" in read(ROOT / "content" / "guides" / f"{n}.html") for n in london3),
      "런던 3편 1,715.27원 표기")
check(all("1,715.27" in (by[n].get("fxNote") or "") for n in london3), "런던 3편 fxNote 1,715.27")
check(not any(r in (by[n].get("fxNote") or "") for n in london3 for r in old_rates), "런던 3편 fxNote 옛 환율 0")
oy = read(ROOT / "content" / "guides" / "london-oyster-vs-contactless-card-guide.html")
check("3.90파운드" in oy and "4.80파운드" in oy and "5.90파운드" in oy, "오이스터 글 존 요금 TfL 2026(3.90·4.80·5.90)")
check("4.30파운드" not in oy and "6.70파운드" not in oy, "오이스터 글 옛 요금(4.30·6.70) 잔존 0")
check("10,120" in oy and "5,317" in oy, "오이스터 글 원화 재계산(10,120·5,317)")
tr = read(ROOT / "content" / "guides" / "london-transport-heathrow-guide.html")
check("£5.90이 두 번 나오는 이유" in tr, "피카딜리 £5.90 vs 존1–6 구분 문장")
check("히드로가 6존에 있기 때문" in tr, "숫자가 같은 이유(히드로 6존) 설명")
hp = read(ROOT / "content" / "guides" / "london-harry-potter-studio-booking-guide.html")
check("현장·당일 판매는 없습니다" in hp, "해리포터 런던 현장·당일 판매 없음 명시")
check("당일 취소표를 확인" not in hp, "해리포터 런던 '당일 취소표' 문구 제거")

print("[6] 홈 기준일")
tpl = read(ROOT / "template.html")
home = read(OUT / "index.html")
check("2026년 12월 기준 · 실제 판매 중인 투어·티켓 상품" in tpl, "템플릿 히어로 eyebrow 2026년 12월 기준")
check("2026.11.21 기준" not in tpl, "템플릿 옛 '2026.11.21 기준' 잔존 0")
check("2026년 12월 기준 · 실제 판매 중인 투어·티켓 상품" in home, "홈 히어로 2026년 12월 기준")
check("2026.11.21 기준" not in home, "홈 옛 '2026.11.21 기준' 잔존 0")

print("[7] 전편 감사·표기")
weak_rel = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak_rel, f"related 6편 미만 {len(weak_rel)}편 {weak_rel[:5]}")
weak_aff = []
for g in guides:
    body = read(ROOT / "content" / "guides" / f"{g['slug']}.html")
    n = len([a for a in re.findall(r"<a\s[^>]*>", body) if any(k in a for k in AFF)])
    if n < 6:
        weak_aff.append((g["slug"], n))
check(not weak_aff, f"인라인 제휴 6건 미만 {len(weak_aff)}편 {weak_aff[:5]}")
all_slugs = set(by)
broken = [(g["slug"], r) for g in guides for r in (g.get("related") or []) if r not in all_slugs]
check(not broken, f"related 끊긴 링크 {len(broken)}건 {broken[:3]}")
backlink_sources = 0
for g in guides:
    if g["slug"] in NEW:
        continue
    page = read(OUT / "guides" / f"{g['slug']}.html")
    if any(f"guides/{s}" in page or f'href="{s}' in page for s in NEW):
        backlink_sources += 1
check(backlink_sources >= 30, f"기존 가이드 → 신규 5편 역링크 {backlink_sources}편 (기대 30+)")
check("가이드 459편" in home, "홈 가이드 459편 표기")
check("459편" in read(OUT / "guides" / "index.html"), "/guides/ 459편 표기")
titles = [g["seoTitle"] for g in guides]
check(len(set(titles)) == len(titles), "가이드 제목 중복 0")
check(all(len(by[s]["seoTitle"]) >= 30 for s in NEW), "신규 5편 제목 30자 이상")
hub_miss = [s for s in NEW if not any(s in (hub.get("guides") or []) for hub in hubs)]
check(not hub_miss, f"신규 5편 도시 허브 연결 {hub_miss}")
all_err = []
for p in OUT.rglob("*.html"):
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', read(p), re.S):
        try:
            json.loads(raw)
        except Exception:
            all_err.append(p.name)
            break
check(not all_err, f"사이트 전체 JSON-LD 파싱 오류 {len(all_err)}건 {all_err[:3]}")
us = [re.findall(r'<ins class="adsbygoogle"[^>]*data-ad-slot="([0-9]+)"', strip_comments(read(p)))
      for p in (OUT / "guides" / f"{s}.html" for s in NEW)]
check(all(len(u) == 3 and len(set(u)) == 3 for u in us), "신규 5편 애드센스 3슬롯(중복 0)")

print()
if fails:
    print(f"[verify_v114] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("[verify_v114] PASS — 459편/512 URL · 신규 5편(도쿄 해리포터·시즈오카·할슈타트·아오모리·사그라다) · "
      "런던 4건 정비 · 홈 기준일 12월")
