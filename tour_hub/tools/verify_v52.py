#!/usr/bin/env python3
"""v52 회귀 검증 — 신규 고검색 가이드 3편 + 내부 링크(유럽 EES)·사이트맵 정합.

    python3 tools/verify_v52.py

1. 가이드 200편 · sitemap 141 URL · 모든 lastmod = 가이드별 실제 갱신일
2. v52 신규 3편 — 본문 2,200자 이상, Article·BreadcrumbList·FAQPage·Organization,
   히어로 1200×800·OG 1200×630·WebP 변형(picture), FAQ 4문항, 도구 바, 제휴 카드
3. 신규 가이드 ↔ 기존 가이드 양방향 related, 후쿠오카 허브 guides·metaDesc 반영
4. entry-immigration-guide 에 EES·ETIAS 요약 표 + europe-ees-etias-guide 내부 링크
5. build.py 산출(tour_hub/sitemap.xml)과 build_pages 산출(deploy_site/sitemap.xml) 동일
6. IndexNow 키 파일 배포본
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT.parent / "deploy_site"
SITE = "https://trippick.pages.dev"
# v88: lastmod 는 이제 가이드별 실제 갱신일이다(빌드일 일괄 아님) → 아래 검사로 대체

NEW = ["fukuoka-yufuin-3n4d-course", "japan-rental-car-etc-guide", "hongkong-macau-3n4d-course"]
BACKLINKS = {
    "fukuoka-yufuin": "fukuoka-yufuin-3n4d-course",
    "japan-ryokan-onsen-etiquette-budget": "fukuoka-yufuin-3n4d-course",
    "japan-ic-card": "japan-rental-car-etc-guide",
    "travel-insurance-guide": "japan-rental-car-etc-guide",
    "entry-immigration-guide": "hongkong-macau-3n4d-course",
    "airport-checkin-customs-guide": "hongkong-macau-3n4d-course",
}
fails: list[str] = []


def check(ok, msg):
    if not ok:
        fails.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def ld_types(html: str) -> list[dict]:
    out = []
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            out.append(json.loads(raw))
        except ValueError as e:
            fails.append(f"JSON-LD 파싱 실패: {e}")
    return out


def flat_types(objs: list[dict]) -> Counter:
    c: Counter = Counter()
    stack = list(objs)
    while stack:
        o = stack.pop()
        if isinstance(o, dict):
            t = o.get("@type")
            if isinstance(t, str):
                c[t] += 1
            elif isinstance(t, list):
                c.update(t)
            stack += list(o.values())
        elif isinstance(o, list):
            stack += o
    return c


def body_chars(html: str) -> int:
    """본문 글자수 — 목차(nav.toc)·스크립트·스타일 제외, 공백 제외."""
    h = re.sub(r"<nav class=\"toc\".*?</nav>", " ", html, count=1, flags=re.S)
    h = re.sub(r"<script\b.*?</script>", " ", h, flags=re.S)
    h = re.sub(r"<style\b.*?</style>", " ", h, flags=re.S)
    h = re.sub(r"<[^>]+>", " ", h)
    h = re.sub(r"&[a-z]+;", " ", h)
    return len(re.sub(r"\s", "", h))


def main():
    gspec = load("guides.json")
    guides = gspec["guides"]
    by = {g["slug"]: g for g in guides}
    check(len(guides) == 389, f"가이드 {len(guides)}편 (기대 389)")

    # 1·2 신규 4편
    for slug in NEW:
        g = by.get(slug)
        check(g is not None, f"{slug}: guides.json 에 없음")
        if not g:
            continue
        src = ROOT / "content" / "guides" / f"{slug}.html"
        check(src.exists(), f"{slug}: 본문 파일 없음")
        if src.exists():
            chars = body_chars(read(src))
            check(chars >= 2200, f"{slug}: 본문 {chars}자 (2,200자 미만)")
        page = OUT / "guides" / f"{slug}.html"
        check(page.exists(), f"{slug}: 배포본 없음")
        if not page.exists():
            continue
        html = read(page)
        t = flat_types(ld_types(html))
        for want in ("Article", "BreadcrumbList", "FAQPage", "Organization"):
            check(t.get(want, 0) >= 1, f"{slug}: {want} 스키마 없음")
        check(len(g.get("faq") or []) >= 4, f"{slug}: FAQ 문항 {len(g.get('faq') or [])}개 (기대 4+)")
        for img, size in ((g["image"], (1200, 800)), (g["ogImage"], (1200, 630))):
            p = ROOT / img
            check(p.exists(), f"{slug}: 이미지 없음 {img}")
            if p.exists():
                with Image.open(p) as im:
                    check(im.size == size, f"{slug}: {img} 크기 {im.size} (기대 {size})")
        for tool in ("EXCHANGE", "PASS", "SOS"):
            check(tool in html, f"{slug}: 도구 바 {tool} 없음")
        check("gact-k" in html, f"{slug}: 제휴 카드 없음")
        check(html.count('class="tb"') >= 1, f"{slug}: 표 없음")
        check("image/webp" in html and "<picture>" in html, f"{slug}: WebP picture 없음")
        for w in (480, 720, 960):
            vp = ROOT / g["image"].replace(".jpg", f"-{w}.webp")
            check(vp.exists(), f"{slug}: WebP 변형 없음 {vp.name}")
        # related 역방향
        for target in (g.get("related") or []):
            tgt = by.get(target)
            check(tgt is not None, f"{slug}: related {target} 없음")
            if tgt is not None:
                check(slug in (tgt.get("related") or []),
                      f"{slug} → {target} 단방향(역링크 없음)")

    for old, new in BACKLINKS.items():
        check(new in (by[old].get("related") or []), f"{old}: {new} 역링크 없음")

    hubs = {h["slug"]: h for h in load("city_hubs.json")["cities"]}
    check("fukuoka-yufuin-3n4d-course" in hubs["fukuoka"]["guides"], "후쿠오카 허브에 신규 가이드 없음")
    check(f"관련 가이드 {len(hubs['fukuoka']['guides'])}편" in hubs["fukuoka"]["metaDesc"],
          "후쿠오카 허브 metaDesc 가이드 수 미갱신")

    # 4 entry-immigration-guide — EES·ETIAS 요약 표 + 내부 링크
    entry = read(OUT / "guides" / "entry-immigration-guide.html")
    check("EES" in entry and "ETIAS" in entry, "entry-immigration-guide: EES·ETIAS 언급 없음")
    check("europe-ees-etias-guide" in entry, "entry-immigration-guide: 유럽 가이드 내부 링크 없음")
    check("지문 4개" in entry and "2026-04-10" in entry, "entry-immigration-guide: EES 요약 값 없음")

    # 3 사이트맵
    sm_out = read(OUT / "sitemap.xml")
    locs = re.findall(r"<loc>([^<]+)</loc>", sm_out)
    lastmods = set(re.findall(r"<lastmod>([^<]+)</lastmod>", sm_out))
    check(len(locs) == 442, f"sitemap {len(locs)} URL (기대 442, 중복 0)")
    _today = __import__("datetime").datetime.now(__import__("zoneinfo").ZoneInfo("Asia/Seoul")).date().isoformat()
    _bad = [d for d in lastmods if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) or d > _today]
    _gdates = {g["updated"] for g in json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]}
    check(locs and not _bad and lastmods <= _gdates | {_today},
          f"lastmod {len(lastmods)}종(가이드 갱신일 기준·미래/형식 오류 {len(_bad)})")
    for slug in NEW:
        check(f"{SITE}/guides/{slug}" in locs, f"sitemap 에 /guides/{slug} 없음")
    src_sm = read(ROOT / "sitemap.xml")

    # v65: build.py 와 build_pages 의 허브 정렬 순서가 달라 URL 집합으로 비교한다

    _sm_a = sorted(re.findall(r"<loc>([^<]+)</loc>", src_sm))

    _sm_b = sorted(re.findall(r"<loc>([^<]+)</loc>", sm_out))

    check(_sm_a == _sm_b, "build.py 산출과 build_pages 산출 sitemap 불일치")

    # 4 IndexNow
    key = str(load("indexnow.json").get("key") or "")
    kp = OUT / f"{key}.txt"
    check(kp.exists() and read(kp).strip() == key, "IndexNow 키 파일 배포본 없음/불일치")

    print(f"가이드 {len(guides)}편 · sitemap {len(locs)} URL · lastmod {sorted(lastmods)} · 신규 {len(NEW)}편")
    if fails:
        print("\n실패:")
        for f in fails:
            print("  -", f)
        sys.exit(1)
    print("[verify_v52] PASS")


if __name__ == "__main__":
    main()
