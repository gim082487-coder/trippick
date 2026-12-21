#!/usr/bin/env python3
"""v122: 가이드 5편(494→499)·도시 허브 1곳(35→36) 증가에 맞춰 이전 회차 검증 스크립트의 기대 규모를 올린다.

    python3 tools/bump_v122_counts.py

바꾸는 값: 가이드 494→499 · 사이트맵 547→553 · HTML 550→556 · sitemap-guides 495→500 ·
           검색 색인 708→714 (/prep 210→215) · 도시 허브 35→36 · link_boost 소스 86→110 ·
           verify_v102 ItemList 464→499 · link_boost 카드 href 에 허브 상대경로(../{slug}.html) 허용
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"

PAIRS = [(499, 494), (553, 547), (556, 550), (500, 495), (714, 708), (215, 210)]


def main() -> int:
    hp = DATA / "city_hubs.json"
    h = json.loads(hp.read_text(encoding="utf-8"))
    changed = []
    for hub in h["cities"]:
        n = len([x for x in (hub.get("guides") or []) if x])
        for key in ("metaDesc", "seoTitle"):
            s = hub.get(key) or ""
            s2 = re.sub(r"관련 가이드 \d+편", f"관련 가이드 {n}편", s)
            if s2 != s:
                hub[key] = s2
                changed.append(f"{hub['slug']}/{key}")
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"허브 문구 갱신 {len(changed)}곳")

    lb_n = len(json.loads((DATA / "link_boost.json").read_text(encoding="utf-8"))["pages"])

    edits: list[tuple[re.Pattern, str]] = []
    for new, old in PAIRS:
        edits += [
            (re.compile(rf"== {old}\b"), f"== {new}"),
            (re.compile(rf"기대 {old}\b"), f"기대 {new}"),
            (re.compile(rf'"{old}편"'), f'"{new}편"'),
            (re.compile(rf"가이드 {old}편"), f"가이드 {new}편"),
            (re.compile(rf"sitemap-guides {old}\b"), f"sitemap-guides {new}"),
            (re.compile(r"\\bsitemap " + str(old) + r" URL"), f"sitemap {new} URL"),
            (re.compile(rf"ItemList {old}\b"), f"ItemList {new}"),
        ]
    # 도시 허브 35 → 36
    edits += [
        (re.compile(r"len\(hubs\) == 35\b"), "len(hubs) == 36"),
        (re.compile(r'len\(load\("city_hubs\.json"\)\["cities"\]\) == 35\b'), 'len(load("city_hubs.json")["cities"]) == 36'),
        (re.compile(r'c\["도시"\] == 35\b'), 'c["도시"] == 36'),
        (re.compile(r"\(기대 35\)"), "(기대 36)"),
        (re.compile(r"도시 허브 35곳"), "도시 허브 36곳"),
        (re.compile(r"허브 35곳"), "허브 36곳"),
        (re.compile(r"허브 35(?=[ ·\n])"), "허브 36"),
    ]
    # link_boost 소스 86 → 110
    edits += [
        (re.compile(r"len\(lb\) == 86\b"), f"len(lb) == {lb_n}"),
        (re.compile(r"\(기대 86\)"), f"(기대 {lb_n})"),
        (re.compile(r"link_boost 86"), f"link_boost {lb_n}"),
        (re.compile(r"86개 소스"), f"{lb_n}개 소스"),
    ]
    # verify_v102: 오래된 ItemList 기대값
    edits += [
        (re.compile(r'\("guides/index\.html", 464\)'), '("guides/index.html", 499)'),
    ]
    # v117~v121 link_boost 카드 href 검사 — 허브 상대경로 허용
    edits += [
        (re.compile(r"""if f'href="\{t\}"' not in html and f'href="\{t\}\.html"' not in html:"""),
         """if f'href="{t}"' not in html and f'href="{t}.html"' not in html and f'href="../{t}.html"' not in html:"""),
    ]

    touched = total = 0
    leftover = []
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v122.py":
            continue
        src = p.read_text(encoding="utf-8")
        out = src
        n = 0
        for pat, rep in edits:
            out, k = pat.subn(rep, out)
            n += k
        if out != src:
            p.write_text(out, encoding="utf-8")
            touched += 1
            total += n
        for line in out.splitlines():
            if re.search(r"(허브|hub|도시).*\b35\b|\b35\b.*(허브|hub|도시)", line):
                leftover.append(f"{p.name}: {line.strip()[:110]}")
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳 · 허브 35 잔존 {len(leftover)}줄")
    for x in leftover[:15]:
        print("   ", x)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
