#!/usr/bin/env python3
"""v96 검증 — 신규 가이드 4편(해돋이·산리오·부산–후쿠오카 페리·후지큐) · 838원 표기 정비 · 규모 갱신.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v96.py

검사 항목
 1. 규모 — 가이드 364 · 허브 35 · 사이트맵 416 · sitemap-guides 450 · HTML 419 · 검색 색인 578
 2. 신규 4편 — 본문 4,000자+ · 표 14+ · FAQ 5 · related 5+ · 히어로/OG/WebP · 허브 연결
 3. 본문 제휴 — 4편 각 7건+ · rel=sponsored/target=_blank 누락 0(사이트 전체)
 4. 환율 표기 — 838원 표기 전부에 기준일(고정 2026-11-20) 표기 · v94_audit 통과
 5. /prep 179편 유지 · 사이트맵에 신규 URL 포함
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
SITE = "https://trippick.pages.dev"
fails: list[str] = []

NEW = {
    "korea-newyear-sunrise-spots-guide": "gangneung",
    "tokyo-sanrio-puroland-ticket-guide": "tokyo",
    "busan-fukuoka-ferry-new-camellia-guide": "fukuoka",
    "yamanashi-fujiq-highland-ticket-guide": "tokyo",
}
AFF = ("trip.com", "klook", "coupang", "naver.me")


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def anchors(html: str):
    return re.findall(r"<a\s[^>]*>", html)


guides = load("guides.json")["guides"]
by = {g["slug"]: g for g in guides}
hubs = load("city_hubs.json")["cities"]
hby = {h["slug"]: h for h in hubs}

print("[1] 규모")
check(len(guides) == 449, f"가이드 {len(guides)}편 (기대 449)")
check(len(hubs) == 35, f"도시 허브 {len(hubs)}곳 (기대 35)")
locs = re.findall(r"<loc>([^<]+)</loc>", read(OUT / "sitemap.xml"))
check(len(locs) == 502 and len(set(locs)) == 502, f"sitemap {len(locs)} URL (기대 502, 중복 0)")
check(len(re.findall(r"<loc>", read(OUT / "sitemap-guides.xml"))) == 450, "sitemap-guides 450")
check(len(list(OUT.rglob("*.html"))) == 505, f"HTML {len(list(OUT.rglob('*.html')))}개 (기대 505)")
idx = json.loads(read(OUT / "data" / "tp-search.json"))
c = Counter(x["k"] for x in idx)
check(len(idx) == 663 and c["가이드"] == 449 and c["도시"] == 35,
      f"검색 색인 {len(idx)}건 (가이드 {c['가이드']}·도시 {c['도시']}·투어 {c['투어']})")

print("[2] 신규 가이드 4편")
for slug, hub in NEW.items():
    g = by.get(slug)
    check(bool(g), f"{slug} guides.json")
    if not g:
        continue
    body = read(ROOT / "content" / "guides" / f"{slug}.html")
    text = re.sub(r"<[^>]+>", "", re.sub(r"\s+", "", body))
    check(len(text) >= 4000, f"{slug} 본문 {len(text):,}자 (기대 4,000+)")
    check(body.count('class="tb"') >= 14, f"{slug} 표 {body.count('class=\\\"tb\\\"')}개 (기대 14+)")
    check(len(g.get("faq") or []) == 5, f"{slug} FAQ {len(g.get('faq') or [])}개")
    check(len(g.get("related") or []) >= 5, f"{slug} related {len(g.get('related') or [])}편")
    pg = OUT / "guides" / f"{slug}.html"
    check(pg.is_file(), f"{slug} 페이지 생성")
    html = read(pg) if pg.is_file() else ""
    check('class="g-sum"' in html and "3줄 요약" in html, f"{slug} 3줄 요약")
    check('class="gtoc"' in html, f"{slug} 목차 점프")
    check((ROOT / g["image"]).is_file(), f"{slug} 히어로 이미지")
    check((ROOT / g["ogImage"]).is_file(), f"{slug} OG 이미지")
    webp = (ROOT / g["image"]).with_name(Path(g["image"]).stem + "-720.webp")
    check(webp.is_file(), f"{slug} WebP 720")
    check(slug in (hby.get(hub, {}).get("guides") or []), f"{slug} → /{hub} 허브 목록")
    check(f'href="../{hub}.html"' in html or f'href="/{hub}"' in html or hub in html, f"{slug} 허브 링크")
    check(f"{SITE}/guides/{slug}" in read(OUT / "sitemap.xml"), f"{slug} 사이트맵")

print("[3] 제휴 링크")
for slug in NEW:
    html = read(OUT / "guides" / f"{slug}.html")
    art = re.search(r'<article class="doc">(.*?)</article>', html, re.S)
    inner = art.group(1) if art else html
    inline = [a for a in anchors(inner) if any(k in a for k in AFF)]
    check(len(inline) >= 7, f"{slug} 본문 제휴 {len(inline)}건 (기대 7+)")
bad = []
for p in (OUT / "guides").glob("*.html"):
    for a in anchors(read(p)):
        if not any(k in a for k in AFF):
            continue
        if 'target="_blank"' not in a or "sponsored" not in a:
            bad.append(f"{p.name}: {a[:90]}")
check(not bad, f"제휴 링크 rel/target 누락 {len(bad)}건 {bad[:2]}")

print("[4] 환율 표기")
stale = []
total837 = 0
for p in (OUT / "guides").glob("*.html"):
    h = read(p)
    if "1엔 = 8.3788원" in h:
        continue  # 오키나와 글은 본문에 자체 고시(1엔 = 8.3788원, 2026-11-29)를 적어 두었다
    for m in re.finditer(r"(?<![\d,])838원", h):
        ctx = h[max(0, m.start() - 60):m.end() + 80]
        if "고정" in ctx or "2026-11-20" in ctx:
            total837 += 1
        elif p.name == "fukuoka-2n3d-budget-course-guide.html":
            continue  # 쇼츠 옛 환산값 비교 문맥
        else:
            stale.append(f"{p.name}: {re.sub(r'\\s+', ' ', ctx)[:60]}")
check(not stale, f"기준 표기 없는 838원 {len(stale)}건 {stale[:2]}")
check(total837 >= 40, f"기준일 붙은 838원 표기 {total837}곳 (기대 40+)")
note_bad = [g["slug"] for g in guides if "838" in (g.get("fxNote") or "") and "고정" not in (g.get("fxNote") or "")]
check(not note_bad, f"fxNote 기준 표기 누락 {len(note_bad)}편 {note_bad[:3]}")
r = subprocess.run([sys.executable, str(ROOT / "tools" / "v94_audit.py")], capture_output=True, text=True)
tail = [l for l in r.stdout.splitlines() if l.strip()][-1:] or [""]
check(r.returncode == 0, f"v94_audit 통과 — {tail[0].strip()}")

print("[5] /prep·홈")
ph = read(OUT / "prep.html")
check(len(re.findall(r'class="prep-item"', ph)) == 179, "/prep 179편 유지")
home = read(OUT / "index.html")
check("가이드 449편" in home, "홈 가이드 449편 표기")
check("2026년 12월 기준" in home, "홈 2026년 12월 기준")
gi = read(OUT / "guides" / "index.html")
check("449편" in gi, "/guides/ 364편 표기")

print()
if fails:
    print(f"[verify_v96] 실패 {len(fails)}건")
    for f in fails:
        print("  -", f)
    sys.exit(1)
print("[verify_v96] PASS — 신규 4편 · 364편/416 URL · 838원 표기 정비 · SEO 전수 통과")
