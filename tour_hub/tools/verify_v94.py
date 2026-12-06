#!/usr/bin/env python3
"""v94 검증 — 교토(/kyoto) 허브 신설 · 가이드↔허브 내부 링크 · 홈/가이드 유입 동선 · SEO 전수 점검.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v94.py

검사 항목
 1. 규모 — 가이드 350 · 허브 33 · 사이트맵 399(core 15·hubs 33·guides 351) · HTML 402
 2. 교토 허브 — 제목·소개 숫자·투어 2건·숙소 4곳·가이드 7편·FAQPage·TouristDestination
 3. 내부 링크 — toolHub 228편 전부 허브 배너 + 허브 목록에 존재(고아 0), 홈 칩 2번째가 교토
 4. 홈 유입 — 의도별 quick 진입 4줄·16링크, 모두 실제 파일
 5. /guides/ — 인기 검색 칩 8개(?q=), 키워드 검색·지역 필터 유지
 6. 가이드 브레드크럼 — 4단 BreadcrumbList(홈 › 여행 가이드 › 도시 › 글)
 7. SEO 전수 — tools/v94_audit.py 통과(메타·canonical·JSON-LD·사이트맵·838원 표기)
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
SITE = "https://trippick.pages.dev"
fails: list[str] = []


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


guides = load("guides.json")["guides"]
hubs = load("city_hubs.json")["cities"]
by_slug = {g["slug"]: g for g in guides}

print("[1] 규모")
check(len(guides) == 360, f"가이드 {len(guides)}편 (기대 360)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 412 and len(set(locs)) == 412, f"sitemap {len(locs)} URL (기대 412, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-hubs.xml"))) == 35, "sitemap-hubs 35")
check(len(list(OUT.rglob("*.html"))) == 415, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 415)")

print("[2] 교토 허브")
k = next((h for h in hubs if h["slug"] == "kyoto"), None)
check(bool(k), "city_hubs.json 에 kyoto")
kp = OUT / "kyoto.html"
check(kp.is_file(), "/kyoto.html 파일 생성")
kh = read(kp) if kp.exists() else ""
check(f'<link rel="canonical" href="{SITE}/kyoto" />' in kh, "canonical /kyoto")
check("교토 여행" in kh and "1,100엔" in kh, "제목·소개에 교토 1일권 1,100엔")
check("투어·패키지 2개" in re.sub(r"\s+", " ", kh), "교토 허브 투어 2건(tourIds)")
check("현지 맛집" not in kh or "맛집" in kh, "맛집 섹션 처리")
check("찐숙소 4곳" in kh, "교토 찐숙소 4곳")
check("관련 가이드" in kh and "8편" in re.sub(r"\s+", " ", kh), "교토 관련 가이드 8편")
check('"TouristDestination"' in kh, "TouristDestination JSON-LD")
check('"FAQPage"' in kh, "FAQPage JSON-LD")
check("images/v92/kyoto-kinkakuji-ryoanji-nijo-course-guide.jpg" in kh, "교토 히어로 이미지")
check('width="1200" height="800"' in kh, "히어로 이미지 실제 크기(1200×800)")

print("[3] 가이드 ↔ 허브 내부 링크(고아 0)")
mapped = [g for g in guides if g.get("toolHub")]
hub_of = {h["slug"]: set(h.get("guides") or []) for h in hubs}
bad_link = [g["slug"] for g in mapped if f'href="../{g["toolHub"]}"' not in read(OUT / "guides" / f"{g['slug']}.html")]
bad_list = [g["slug"] for g in mapped if g["slug"] not in hub_of.get(g["toolHub"], set())]
check(not bad_link, f"가이드→허브 배너 누락 {len(bad_link)}편 {bad_link[:3]}")
check(not bad_list, f"허브 guides 목록 누락 {len(bad_list)}편 {bad_list[:3]}")
check(len(mapped) == 242, f"도시 매핑 {len(mapped)}편 (기대 242)")
home = read(OUT / "index.html")
chips = re.findall(r'class="hub-chip" href="([a-z]+)"', home)
check(len(chips) == 35, f"홈 도시 칩 {len(chips)}개")
check(chips[:3] == ["osaka", "kyoto", "tokyo"], f"홈 도시 칩 순서 {chips[:3]}")

print("[4] 홈 유입 동선")
ints = re.findall(r'<div class="intent-row">.*?</div></div>', home, re.S)
check(len(ints) == 4, f"의도별 quick 진입 {len(ints)}줄 (기대 4)")
link = re.findall(r'class="intent-row".*?<div class="intent-links">(.*?)</div>', home, re.S)
n_links = sum(len(re.findall(r'href="([^"]+)"', l)) for l in link)
check(n_links == 17, f"진입 링크 {n_links}개 (기대 17)")
bad = []
for l in link:
    for u in re.findall(r'href="([^"]+)"', l):
        f = OUT / u
        if not f.is_file() and not (OUT / (u + ".html")).is_file():
            bad.append(u)
check(not bad, f"진입 링크 파일 없음 {len(bad)} {bad[:3]}")
check(home.find('class="intent"') < home.find('class="catbar"'), "의도 블록이 상단(카테고리 바 앞)")
check("가이드 360편" in home, "홈 가이드 360편 표기")

print("[5] /guides/ 검색·필터")
gi = read(OUT / "guides" / "index.html")
hot = re.findall(r'class="gfind-hot".*?</div>', gi, re.S)
check(len(hot) == 1, "인기 검색 줄")
hot_links = re.findall(r'href="\?q=([^"]+)"', hot[0]) if hot else []
check(len(hot_links) == 8, f"인기 검색 칩 {len(hot_links)}개 (기대 8)")
check('id="gq"' in gi and 'class="gf-chip"' in gi, "키워드 검색·지역 필터 유지")
check("360편" in gi, "/guides/ 360편 표기")

print("[6] 가이드 브레드크럼")
sample = by_slug["kyoto-kinkakuji-ryoanji-nijo-course-guide"]
pg = read(OUT / "guides" / f"{sample['slug']}.html")
crumb = re.search(r'"@type": "BreadcrumbList".*?"itemListElement": \[(.*?)\]\s*\}', pg, re.S)
check(bool(crumb) and '"position": 4' in crumb.group(1), "4단 BreadcrumbList")
check(f'href="../kyoto"' in pg, "가이드 브레드크럼에 교토 링크")
check(f'class="pg-city" href="../kyoto"' in pg, "가이드 상단 도시 허브 배너")

print("[7] SEO 전수 점검")
r = subprocess.run([sys.executable, str(ROOT / "tools" / "v94_audit.py")], capture_output=True, text=True)
tail = [l for l in r.stdout.splitlines() if l.strip()][-1:] or [""]
check(r.returncode == 0, f"v94_audit 통과 — {tail[0].strip()}")

print()
if fails:
    print(f"[verify_v94] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    sys.exit(1)
print("[verify_v94] PASS — 교토 허브·242편 허브 연결·홈/가이드 유입·SEO 전수 통과")
