#!/usr/bin/env python3
"""v88 검증 — 스레드 퍼가기 · 표 직후 결정 CTA · 사이트맵 lastmod · 색인 헤더 · 광고 스위치.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/verify_v88.py

검사 항목
 1. 규모 — 가이드 306 · 사이트맵 354 · HTML 357 · 투어 179 · 필수품 65 (v87 과 동일)
 2. 스레드 퍼가기 — 306편 전부 threads.com/intent/post 링크 · UTM · 500자 이하 · 요약 문구
 3. 표 직후 CTA — 306편 전부 1개 · 두 번째 표 뒤 · 제휴 표기
 4. 사이트맵 lastmod — 가이드는 guides.json updated, 허브는 그 도시 가이드 최신값
 5. _headers — X-Robots-Tag index, follow + 사이트맵 noindex, 배포본 일치
 6. 광고 스위치 — adsense.enabled=false 면 ins.adsbygoogle 없음(내부 추천 배너만), ads.txt 존재
 7. 자산 — tp-v88.js 배포·가이드에서만 로드, site.css 에 v88 규칙
"""
from __future__ import annotations

import html as htmllib
import json
import re
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qs as urllib_parse_qs
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
DATA = ROOT / "data"
SITE = "https://trippick.pages.dev"
TODAY = datetime.now(ZoneInfo("Asia/Seoul")).date().isoformat()

fails: list[str] = []


def check(ok: bool, msg: str):
    if ok:
        print("  ✓", msg)
    else:
        fails.append(msg)
        print("  ✗", msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


guides = json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]
extra = json.loads((DATA / "guide_extra.json").read_text(encoding="utf-8")).get("guides") or {}
gf = {g["slug"]: g for g in guides}
by = {g["slug"]: read(OUT / "guides" / f"{g['slug']}.html") for g in guides}

print("[1] 규모")
check(len(guides) == 524, f"가이드 {len(guides)}편 (기대 524)")
sm = read(OUT / "sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check(len(locs) == 578 and len(set(locs)) == 578, f"sitemap {len(locs)} URL (기대 578, 중복 0)")
htmls = list(OUT.rglob("*.html"))
check(len(htmls) == 581, f"HTML {len(htmls)}개 (기대 357)")

print("[2] 스레드 퍼가기")
no_kit, bad_intent, too_long, no_text, no_utm = [], [], [], [], []
for g in guides:
    h = by[g["slug"]]
    m = re.search(r'<a class="tkit-a" href="([^"]+)"', h)
    if not m:
        no_kit.append(g["slug"])
        continue
    href = htmllib.unescape(m.group(1))
    if not href.startswith("https://www.threads.com/intent/post?text="):
        bad_intent.append(g["slug"])
    q = urllib_parse_qs(href.split("?", 1)[1])
    text = (q.get("text") or [""])[0]
    url = (q.get("url") or [""])[0]
    if not text.strip():
        no_text.append(g["slug"])
    if len(text) + len(url) + 2 > 500:
        too_long.append((g["slug"], len(text) + len(url)))
    if "utm_source=threads" not in url or "utm_medium=social" not in url:
        no_utm.append(g["slug"])
check(not no_kit, f"스레드 퍼가기 없는 가이드 {len(no_kit)}편 {no_kit[:3]}")
check(not bad_intent, f"intent 주소 형식 오류 {len(bad_intent)}편 {bad_intent[:3]}")
check(not no_text, f"미리 채울 문구 비어 있음 {len(no_text)}편 {no_text[:3]}")
check(not too_long, f"500자 초과 {len(too_long)}편 {too_long[:3]}")
check(not no_utm, f"threads UTM 누락 {len(no_utm)}편 {no_utm[:3]}")
with_facts = sum(1 for g in guides if len((extra.get(g["slug"]) or {}).get("facts") or []) >= 2)
check(with_facts >= 265, f"확인값 2개 이상인 가이드 {with_facts}편 (기대 265+)")
copy_btn = sum(1 for g in guides if 'data-tkit-copy data-tkit-text=' in by[g["slug"]])
check(copy_btn == len(guides), f"문구 복사 버튼 {copy_btn}편 (기대 {len(guides)})")
# 문구 첫 줄이 그 글의 요약(takeaway) 첫 문장인지 표본 확인
sample = [g for g in guides if (extra.get(g["slug"]) or {}).get("takeaway")][:12]
bad_first = []
for g in sample:
    h = by[g["slug"]]
    m = re.search(r'data-tkit-text="([^"]*)"', h)
    txt = htmllib.unescape(m.group(1)) if m else ""
    first = txt.split("\n")[0][:18]
    if first and first[:12] not in htmllib.unescape((extra[g["slug"]]["takeaway"])[:60]):
        bad_first.append(g["slug"])
check(not bad_first, f"표본 12편 문구 첫 줄 = 요약 문장 {len(bad_first)}편 불일치")

print("[3] 표 직후 결정 CTA")
none_cta, many_cta, wrong_pos, no_sponsored = [], [], [], []
for g in guides:
    h = by[g["slug"]]
    n = h.count('id="tp-table-cta"')
    if n == 0:
        none_cta.append(g["slug"])
        continue
    if n > 1:
        many_cta.append((g["slug"], n))
    body = h.split('<article class="doc">', 1)[-1]
    tables = [m.end() for m in re.finditer(r"</table>", body)]
    pos = body.find('id="tp-table-cta"')
    pos_h = h.find('id="tp-table-cta"')
    need = tables[1] if len(tables) > 1 else (tables[0] if tables else None)
    if need is None or pos < need:
        wrong_pos.append(g["slug"])
    if 'data-tp-label="표 후 · ' not in h or 'rel="noopener sponsored"' not in h[pos_h:pos_h + 1200]:
        no_sponsored.append(g["slug"])
check(not none_cta, f"표 직후 CTA 없는 가이드 {len(none_cta)}편 {none_cta[:3]}")
check(not many_cta, f"CTA 2개 이상 {len(many_cta)}편 {many_cta[:3]}")
check(not wrong_pos, f"표보다 위에 놓인 CTA {len(wrong_pos)}편 {wrong_pos[:3]}")
check(not no_sponsored, f"CTA 제휴 표기·추적 라벨 누락 {len(no_sponsored)}편 {no_sponsored[:3]}")

print("[4] 사이트맵 lastmod")
pairs = re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", sm)
lm = {}
for u, d in pairs:
    lm[u] = d
bad_guide, bad_fmt = [], []
for g in guides:
    u = f"{SITE}/guides/{g['slug']}"
    if lm.get(u) != g["updated"]:
        bad_guide.append((g["slug"], lm.get(u), g["updated"]))
for d in lm.values():
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) or d > TODAY:
        bad_fmt.append(d)
check(not bad_guide, f"가이드 lastmod = guides.json updated 불일치 {len(bad_guide)}편 {bad_guide[:3]}")
check(not bad_fmt, f"lastmod 형식·미래값 문제 {len(bad_fmt)}건 {bad_fmt[:3]}")
hub_expect = {}
for g in guides:
    hub = (extra.get(g["slug"]) or {}).get("hub")
    if hub and g["updated"] > hub_expect.get(hub, ""):
        hub_expect[hub] = g["updated"]
bad_hub = [(h, lm.get(f"{SITE}/{h}"), d) for h, d in hub_expect.items()
           if lm.get(f"{SITE}/{h}") != d]
check(not bad_hub, f"허브 lastmod = 그 도시 가이드 최신 갱신일 불일치 {len(bad_hub)}건 {bad_hub[:3]}")
check(len(set(lm.values())) >= 10, f"lastmod 종류 {len(set(lm.values()))}가지 (기대 10+, 빌드일 일괄 아님)")

print("[5] _headers")
hdrs = read(OUT / "_headers")
src_hdrs = read(ROOT / "_headers")
check("X-Robots-Tag: index, follow" in hdrs, "_headers 에 X-Robots-Tag: index, follow")
# v115: GSC 가 사이트맵 noindex 로 "읽을 수 없음" 이 되면서 v88 의 `noindex, follow` 를 걷어냈다.
check(re.search(r"/sitemap\*\.xml[^\n]*\n[ \t]+! X-Robots-Tag", hdrs) is not None
      and "X-Robots-Tag: noindex" not in hdrs,
      "사이트맵 XML 은 상속 헤더를 떼고 X-Robots-Tag 없음 (v115 noindex 해제)")
check(hdrs == src_hdrs, "배포본 _headers = tour_hub/_headers")

print("[6] 광고 스위치")
cfg = json.loads((DATA / "analytics.json").read_text(encoding="utf-8"))
ads = cfg.get("adsense") or {}
slots = ads.get("slots") or {}
WANT = {"guide-top": "3576261731", "guide-mid": "6036125309", "guide-bottom": "8118141970"}
# v98: 애드센스 콘솔에서 광고 단위를 만들어 켰다(2026-12-07). 이전 회차의 '꺼짐' 검사를 뒤집는다.
check(ads.get("enabled") is True, "adsense.enabled=true (v98 실송출)")
check(ads.get("client") == "ca-pub-9563082990728787", "게시자 ID ca-pub-9563082990728787")
check({k: str(slots.get(k) or "") for k in WANT} == WANT,
      f"광고 단위 3개 {WANT} (실제 {slots})")
lack = [g["slug"] for g in guides
        if sum(by[g["slug"]].count(f'data-ad-slot="{u}"') for u in WANT.values()) != 3]
check(not lack, f"가이드 3슬롯 렌더 누락 {len(lack)}편 {lack[:3]}")
check(all('ins class="adsbygoogle"' in by[g["slug"]] for g in guides[:20]),
      "가이드 ins.adsbygoogle 렌더")
check(len([g for g in guides if 'class="adslot' in by[g["slug"]]]) == len(guides),
      "모든 가이드에 광고 슬롯 자리")
check(".adslot--live" in read(OUT / "assets" / "site.css"), "site.css 에 광고 높이 예약(.adslot--live)")
check("pub-9563082990728787" in read(OUT / "ads.txt"), "ads.txt 게시자 ID 확인")

print("[7] 자산")
check((OUT / "assets" / "tp-v88.js").exists(), "assets/tp-v88.js 배포")
check(all(f"tp-v88.js?v=1" in by[g["slug"]] for g in guides[:20]), "가이드에서 tp-v88.js 로드")
other = [p for p in htmls if "tp-v88.js" in read(p) and "/guides/" not in str(p)]
check(not other, f"가이드 밖에서 tp-v88.js 로드 {len(other)}건")
css = read(OUT / "assets" / "site.css")
check(".tcta{" in css.replace(" ", "") or ".tcta {" in css, "site.css 에 .tcta 규칙")
check(".tkit-a" in css and ".adslot--live" in css, "site.css 에 .tkit-a·.adslot--live 규칙")

print()
if fails:
    print("실패:")
    for f in fails:
        print("  -", f)
else:
    print(f"[verify_v88] PASS — 가이드 {len(guides)}편 퍼가기·표 직후 CTA·lastmod {len(set(lm.values()))}종·헤더·광고 스위치")
raise SystemExit(1 if fails else 0)
