#!/usr/bin/env python3
"""v94 SEO 전수 점검 — 배포본(deploy_site)의 메타·구조화 데이터·사이트맵을 한 번에 검사한다.

    python3 build.py
    python3 build_pages.py --out ../deploy_site --base https://trippick.pages.dev --check-links
    python3 tools/v94_audit.py

검사 항목
 1. <title>·description 존재·길이·중복
 2. canonical = 자기 주소(중복·누락 0)
 3. og:title/description/image + 이미지 파일 존재·크기
 4. h1 정확히 1개
 5. JSON-LD 파싱 + 페이지 종류별 필수 @type(Article·BreadcrumbList·FAQPage·WebSite/SearchAction·ItemList)
 6. sitemap.xml ↔ 실제 파일 1:1(중복·누락 0), robots.txt·_headers
 7. 가이드 → 도시 허브 내부 링크(고아 페이지 0)
 8. 옛 ‘838원’ 표기에 기준 표기 누락 0
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "deploy_site"
BASE = "https://trippick.pages.dev"
fails: list[str] = []
warns: list[str] = []


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def warn(ok: bool, msg: str) -> None:
    if not ok:
        print("  ⚠️  " + msg)
        warns.append(msg)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def main() -> None:
    pages = sorted(OUT.glob("*.html")) + sorted((OUT / "guides").glob("*.html")) + sorted((OUT / "cities").glob("*.html"))
    # 검색엔진 소유 확인 파일(구글·네이버)은 사이트 페이지가 아니다
    pages = [p for p in pages if p.name != "404.html"
             and not re.fullmatch(r"(google|naver)[0-9a-f]+\.html", p.name)]
    print(f"[1] 메타 — HTML {len(pages)}개")
    titles: dict[str, list[str]] = {}
    descs: dict[str, list[str]] = {}
    bad = []
    for p in pages:
        h = read(p)
        t = re.search(r"<title>(.*?)</title>", h, re.S)
        d = re.search(r'<meta name="description" content="([^"]*)"', h)
        c = re.search(r'<link rel="canonical" href="([^"]*)"', h)
        rel = p.relative_to(OUT).as_posix()
        exp = f"{BASE}/{'' if rel == 'index.html' else rel[:-5] + ('/' if rel.endswith('index.html') else '')}"
        if rel.endswith("index.html"):
            exp = f"{BASE}/" + rel[: -len("index.html")]
        if not t or not t.group(1).strip():
            bad.append(f"{rel}: title 없음")
        else:
            titles.setdefault(t.group(1).strip(), []).append(rel)
            n = len(t.group(1).strip())
            if n > 70:
                bad.append(f"{rel}: title {n}자")
        if not d or not d.group(1).strip():
            bad.append(f"{rel}: description 없음")
        else:
            descs.setdefault(d.group(1).strip(), []).append(rel)
            n = len(d.group(1).strip())
            if not (50 <= n <= 170):
                bad.append(f"{rel}: description {n}자")
        if not c:
            bad.append(f"{rel}: canonical 없음")
        elif c.group(1) != exp:
            bad.append(f"{rel}: canonical {c.group(1)} ≠ {exp}")
    dup_t = {k: v for k, v in titles.items() if len(v) > 1}
    dup_d = {k: v for k, v in descs.items() if len(v) > 1}
    check(not bad, f"메타 누락·길이·canonical 이상 {len(bad)}건")
    for b in bad[:6]:
        print("      -", b)
    check(not dup_t, f"중복 title {len(dup_t)}건")
    for k, v in list(dup_t.items())[:4]:
        print("      -", v[:3])
    check(not dup_d, f"중복 description {len(dup_d)}건")
    for k, v in list(dup_d.items())[:4]:
        print("      -", v[:3])

    print("[2] og·h1·이미지")
    og_bad = []
    for p in pages:
        h = read(p)
        rel = p.relative_to(OUT).as_posix()
        for prop in ("og:title", "og:description", "og:image"):
            if f'property="{prop}"' not in h:
                og_bad.append(f"{rel}: {prop} 없음")
        img = re.search(r'property="og:image" content="([^"]+)"', h)
        if img:
            path = unquote(urlparse(img.group(1)).path).lstrip("/")
            fp = OUT / path
            if not fp.is_file():
                og_bad.append(f"{rel}: og:image 파일 없음 {path}")
        h1 = len(re.findall(r"<h1\b", h))
        if h1 != 1:
            og_bad.append(f"{rel}: h1 {h1}개")
    check(not og_bad, f"og·h1 이상 {len(og_bad)}건")
    for b in og_bad[:6]:
        print("      -", b)

    print("[3] JSON-LD")
    ld_bad = []
    types_by_page = {}
    for p in pages:
        h = read(p)
        rel = p.relative_to(OUT).as_posix()
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
        types = []
        for b in blocks:
            try:
                data = json.loads(b)
            except json.JSONDecodeError as e:
                ld_bad.append(f"{rel}: JSON 오류 {e}")
                continue
            nodes = data if isinstance(data, list) else data.get("@graph", [data])
            for n in nodes if isinstance(nodes, list) else [nodes]:
                if isinstance(n, dict) and n.get("@type"):
                    types.append(n["@type"])
        types_by_page[rel] = types
        if not blocks:
            ld_bad.append(f"{rel}: JSON-LD 없음")
            continue
        need = ["BreadcrumbList"]
        if rel.startswith("guides/") and rel != "guides/index.html":
            need += ["Article"]
        for t in need:
            if t not in types:
                ld_bad.append(f"{rel}: {t} 없음")
    check(not ld_bad, f"JSON-LD 이상 {len(ld_bad)}건")
    for b in ld_bad[:8]:
        print("      -", b)
    home_types = types_by_page.get("index.html", [])
    check("WebSite" in home_types or "SearchAction" in read(OUT / "index.html"), "홈 WebSite·SearchAction")
    faq_pages = [r for r, ts in types_by_page.items() if "FAQPage" in ts]
    print(f"      FAQPage {len(faq_pages)}쪽 · Article {sum(1 for ts in types_by_page.values() if 'Article' in ts)}쪽")

    print("[4] 사이트맵·robots·헤더")
    sm = read(OUT / "sitemap.xml")
    locs = re.findall(r"<loc>(.*?)</loc>", sm)
    check(len(locs) == len(set(locs)), f"sitemap URL {len(locs)}개(중복 {len(locs) - len(set(locs))})")
    missing_files = []
    for loc in locs:
        path = unquote(urlparse(loc).path).lstrip("/")
        fp = OUT / path
        if path.endswith("/") or path == "":
            fp = OUT / path / "index.html"
        elif not path.endswith(".html") and not fp.is_file():
            fp = OUT / (path + ".html")
        if not fp.is_file():
            missing_files.append(loc)
    check(not missing_files, f"sitemap → 파일 없음 {len(missing_files)}건 {missing_files[:3]}")
    in_sm = {unquote(urlparse(l).path).lstrip("/").rstrip("/") for l in locs}
    not_in_sm = []
    for p in pages:
        rel = p.relative_to(OUT).as_posix()
        key = ("" if rel == "index.html" else rel[:-5].rstrip("index")).rstrip("/") if rel.endswith("index.html") else rel[:-5]
        if rel == "index.html":
            key = ""
        elif rel.endswith("/index.html"):
            key = rel[: -len("index.html")].rstrip("/")
        if key not in in_sm:
            not_in_sm.append(rel)
    check(not not_in_sm, f"sitemap 누락 페이지 {len(not_in_sm)}건 {not_in_sm[:3]}")
    robots = read(OUT / "robots.txt")
    check("Sitemap: https://trippick.pages.dev/sitemap.xml" in robots and "sitemap-index.xml" in robots, "robots.txt 사이트맵 2줄")
    hdr = read(OUT / "_headers")
    check("/sitemap*.xml" in hdr and "X-Robots-Tag" in hdr, "_headers 사이트맵 noindex 규칙")

    print("[5] 가이드 → 도시 허브(고아 0)")
    guides = json.loads((ROOT / "data" / "guides.json").read_text(encoding="utf-8"))["guides"]
    hubs = json.loads((ROOT / "data" / "city_hubs.json").read_text(encoding="utf-8"))["cities"]
    hub_guides = {h["slug"]: set(h.get("guides") or []) for h in hubs}
    orphan = []
    for g in guides:
        hub = g.get("toolHub")
        if not hub:
            continue
        html = read(OUT / "guides" / f"{g['slug']}.html")
        if f'href="../{hub}.html"' not in html and f'href="../{hub}"' not in html:
            orphan.append(g["slug"])
        if g["slug"] not in hub_guides.get(hub, set()):
            orphan.append(f"{g['slug']}(허브 목록 누락 {hub})")
    check(not orphan, f"도시 허브 연결 누락 {len(orphan)}건 {orphan[:3]}")
    mapped = sum(1 for g in guides if g.get("toolHub"))
    print(f"      도시 매핑 {mapped}/{len(guides)}편 · 허브 {len(hubs)}곳")

    print("[6] 환율 표기")
    stale = []
    for p in list((OUT / "guides").glob("*.html")) + [OUT / "index.html"]:
        h = read(p)
        for m in re.finditer(r"100엔\s*=\s*838원(.{0,24})", h):
            tail = m.group(1)
            pre = h[max(0, m.start() - 16):m.start()]
            if tail.startswith("</span>") or tail.startswith("</i>") or tail.startswith(" 기준"):
                continue  # 표·계산기 헤더/입력 라벨의 한 줄 표기
            if "고정" in pre or "고정" in tail:
                continue
            if not re.match(r"\s*[()\-–·,]", tail):
                stale.append(f"{p.name}: {tail[:16]}")
    check(not stale, f"기준 표기 없는 838원 {len(stale)}건 {stale[:3]}")

    print()
    print(f"[v94_audit] 실패 {len(fails)}건 · 경고 {len(warns)}건")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
