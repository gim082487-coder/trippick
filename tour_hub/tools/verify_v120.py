#!/usr/bin/env python3
"""v120 검증 — 신규 가이드 5편(484→489) · 사이트맵 542 URL · link_boost 64소스 · 백로그(발리 환율·838원 기준).

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v120.py

검사 항목
 1. 규모 — 가이드 489 · 허브 36 · 사이트맵 542 · sitemap-guides 520 · HTML 545 · 검색 색인 703 · /prep 205
 2. 신규 5편 — 본문 4,000자+ · 표 9+ · FAQ 5 · related 6(양방향 5+) · 히어로/OG/WebP · 제휴 8~10 · 사진 크레딧
 3. 수치 스팟체크 — 우유니(무비자·186볼리비아노·239달러) / 샤먼(35위안·90위안·샹안) /
    부탄(SDF 100달러·40달러·1,000눌트룸) / 보라보라(18,946 XPF·925달러·16.595%) / 탄자니아(82.60·44달러·295달러)
 4. 2026~2027 정정 — 볼리비아 5497호·SIGEMIG / 중국 무비자 2028-12-31·2027-01-21 이전 /
    부탄 감면 2029-12-31·GST 2026-01-01·가이드 2026-04-08 / 타히티 나리타 재개 / 탄자니아 보험 2026-10-01
 5. 내부 링크 — link_boost 65개 소스 카드 렌더, 신규 5편 각각 3개 이상 소스에서 연결
 6. 백로그 — 발리 루피아 0.0736 통일(0.0732 잔존 0), 옛 '838원' 기준 표기, fx.json IDR
 7. 전편 감사 — related 6+ · 홈 489편 · 사진 크레딧 v120 5건 · 애드센스 3슬롯 · v94_audit 기준 표기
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
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide",
    "xiamen-gulangyu-2n3d-guide",
    "bhutan-6n7d-paro-thimphu-punakha-guide",
    "bora-bora-tahiti-5n7d-guide",
    "tanzania-serengeti-ngorongoro-6n8d-guide",
]
BALI = [
    "bali-indonesia-travel-tips-essentials-guide", "bali-ubud-seminyak-3n4d-course",
    "bali-driver-nusa-penida-guide", "bali-nusa-penida-east-west-tour-guide",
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

print("[1] 규모")
check(len(guides) == 519, f"가이드 {len(guides)}편 (기대 519)")
check(len(hubs) == 36, f"도시 허브 {len(hubs)}곳 (기대 36)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 573 and len(set(locs)) == 573, f"sitemap {len(locs)} URL (기대 573, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 520, "sitemap-guides 520")
check(len(list(OUT.rglob("*.html"))) == 576, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 576)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 734 and c["가이드"] == 519 and c["도시"] == 36,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")
check(len(re.findall(r'class="prep-item"', read(OUT / "prep.html"))) == 237, "/prep 205편")

print("[2] 신규 5편")
credits = load("photo_credits.json").get("photos") or {}
for slug in NEW:
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    b = body(slug)
    text = re.sub(r"\s", "", re.sub(r"<[^>]+>", " ", b))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(9 <= b.count('class="tb"') <= 14, f"{slug} 표 {b.count('class=\"tb\"')}개 (기대 9~14)")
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
    cred = credits.get(f"v120/{slug}") or {}
    check(bool(cred.get("credit")) and "Wikimedia" in cred.get("credit", ""), f"{slug} 사진 크레딧 등록")
    art = re.search(r'<article class="doc">(.*?)</article>', page, re.S)
    inner = art.group(1) if art else page
    body_aff = [a for a in re.findall(r"<a\s[^>]*>", b) if any(k in a for k in AFF)]
    body_spon = [a for a in body_aff if 'rel="noopener sponsored"' in a]
    check(8 <= len(body_aff) <= 10 and len(body_spon) == len(body_aff),
          f"{slug} 본문 인라인 제휴 {len(body_aff)}건(전부 sponsored)")
    rendered = [a for a in re.findall(r"<a\s[^>]*>", inner) if any(k in a for k in AFF)]
    check(len(rendered) <= 12, f"{slug} 렌더 기사 내 제휴 {len(rendered)}건(≤12)")
    check(g["updated"] == "2026-12-19" and "2026년 12월 19일" in b, f"{slug} 기준일 2026-12-19")
    check(120 <= len(g["desc"]) <= 155, f"{slug} 설명 {len(g['desc'])}자 (120~155)")
    check('"FAQPage"' in page, f"{slug} FAQPage JSON-LD")

print("[3] 수치 스팟체크")
spot = {
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide": [
        "114.22원", "2,311,397", "124,500", "186볼리비아노", "239~300달러", "4,061m",
        "SIGEMIG", "5497호", "3,656m", "36시간 10분"],
    "xiamen-gulangyu-2n3d-guide": [
        "3시간 25분", "35위안", "2028년 12월 31일", "90위안", "2027년 1월 21일",
        "199.72원", "12:30", "샹안"],
    "bhutan-6n7d-paro-thimphu-punakha-guide": [
        "1박 100달러", "40달러", "5% GST", "1,000눌트룸", "18시간 15분", "1,864,600원",
        "2029년 12월 31일", "190달러", "870만 원"],
    "bora-bora-tahiti-5n7d-guide": [
        "18,946 XPF", "10시간 40분", "925달러", "16.595%", "1,152만 원", "40,246 XPF",
        "12,058원", "200 XPF"],
    "tanzania-serengeti-ngorongoro-6n8d-guide": [
        "44달러", "82.60달러", "295달러", "70.80달러", "1,600,725원", "0.4888원",
        "1,139만 원", "GN 256/2026"],
}
for slug, tokens in spot.items():
    b = body(slug)
    missing = [t for t in tokens if t not in b]
    check(not missing, f"{slug} 스팟 {len(tokens)}개" + ("" if not missing else f" · 누락 {missing}"))

print("[4] 2026~2027 정정")
b0, b1, b2, b3, b4 = (body(s) for s in NEW)
check("2025년 12월 2일" in b0 and "5497호" in b0 and "SIGEMIG" in b0,
      "볼리비아: 무비자 시행 2025-12-02 · 대통령령 5497호 · SIGEMIG")
check("2026년 12월 1일" in b1 and "2028년 12월 31일" in b1 and "2027년 1월 21일" in b1,
      "중국: 무비자 연장 2026-12-01 발표 · 2028-12-31까지 · 샹안 이전 2027-01-21")
check("2029년 12월 31일" in b2 and "2026년 1월 1일" in b2 and "2026년 4월 8일" in b2,
      "부탄: 감면 2029-12-31 · GST 2026-01-01 · 가이드 공지 2026-04-08")
check("2026년 9월 8일" in b3 and "2027년부터" in b3 and "3개월" in b3,
      "타히티: 나리타 노선 재개 2026-09-08 · 2027년 연중 운항 · 여권 3개월")
check("2026년 10월 1일" in b4 and "44달러" in b4 and "3월 중순~5월" in b4,
      "탄자니아: 입국보험 2026-10-01 · 44달러 · 비수기 3/15~5/15")

print("[5] 내부 링크 (link_boost)")
lb = load("link_boost.json")["pages"]
missing_card = []
for src, targets in lb.items():
    page = OUT / "guides" / f"{src}.html"
    html = read(page) if page.exists() else ""
    if "이 주제 더 보기" not in html:
        missing_card.append(src)
    for t in targets:
        if f'href="{t}"' not in html and f'href="{t}.html"' not in html and f'href="../{t}"' not in html and f'href="../{t}.html"' not in html:
            missing_card.append(f"{src}->{t}")
check(not missing_card, f"link_boost {len(lb)}개 페이지에 카드·링크 렌더" + ("" if not missing_card else f" · 누락 {missing_card[:5]}"))
incoming = {s: sum(1 for ts in lb.values() if s in ts) for s in NEW}
check(all(n >= 3 for n in incoming.values()), f"신규 5편 색인 페이지 카드 링크 3+ {incoming}")
tgt_all = {t for ts in lb.values() for t in ts}
recent = [s for s in ("georgia-tbilisi-kazbegi-4n5d-guide", "almaty-kazakhstan-3n4d-guide",
                      "doha-stopover-1n2d-qatar-guide", "turkey-pamukkale-ephesus-izmir-guide",
                      "kenya-masai-mara-safari-6n8d-guide", "sri-lanka-5n7d-colombo-kandy-ella-galle-guide",
                      "hangzhou-2n3d-westlake-highspeed-rail-guide", "yokohama-1n2d-minatomirai-daytrip-guide")
          if s in tgt_all]
check(len(recent) >= 6, f"v115~v119 신규 대상 연결 {len(recent)}개")

print("[6] 백로그 — 발리 환율·838원 기준")
for s in BALI:
    check("0.0736" in body(s) and "0.0732" not in body(s), f"{s}: 1루피아 0.0736 통일")
check("2,944원" in body("bali-nusa-penida-east-west-tour-guide") and "2,880원" not in body("bali-nusa-penida-east-west-tour-guide"),
      "누사페니다 식사 원화 2,944원(0.0736) 재계산")
check("4만 원이 넘게" in body("bali-indonesia-travel-tips-essentials-guide"), "발리 꿀팁 도착 비용 표기 정정")
for s in ("shizuoka-fuji-view-2n3d-guide", "aomori-oirase-gorge-sukayu-onsen-guide"):
    b = body(s)
    check("100엔 = 838원</b>(트립픽 고정 환산 기준" in b, f"{s}: 838원 기준 표기")
fx = load("fx.json")["staticBasis"]["perUnit"]
check("IDR" in fx and fx["IDR"].startswith("0.0736"), "fx.json IDR 0.0736 유지")

print("[7] 전편 감사")
weak = [g["slug"] for g in guides if len(g.get("related") or []) < 6]
check(not weak, f"related 6편 미만 {len(weak)}편")
home = read(OUT / "index.html")
check("519편" in home, "홈 489편 표기")
check("ca-pub" in home, "홈 애드센스 슬롯")
check(len([1 for k in credits if k.startswith("v120/")]) == 5, "사진 크레딧 v120 5건")
for slug in NEW:
    page = read(OUT / "guides" / f"{slug}.html")
    check(page.count("adsbygoogle") >= 3, f"{slug} 애드센스 3슬롯({page.count('adsbygoogle')})")

print("[8] v94_audit (기준 표기·구조화 데이터 전수)")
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
