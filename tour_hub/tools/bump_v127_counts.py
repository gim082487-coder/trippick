#!/usr/bin/env python3
"""v127: 가이드 5편(519→524) 증가와 link_boost 확장(197→244)에 맞춰 이전 회차 검증 스크립트의 기대 규모를 올린다.

    python3 tools/bump_v127_counts.py

바꾸는 값: 가이드 519→524 · 사이트맵 573→578 · HTML 576→581 · sitemap-guides 520→525 ·
           검색 색인 734→739 · /prep 237→242 · link_boost 소스 197→244 · ItemList 519→524.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"

PAIRS = [(524, 519), (578, 573), (581, 576), (525, 520), (739, 734), (242, 237)]


def main() -> int:
    lb_n = len(json.loads((DATA / "link_boost.json").read_text(encoding="utf-8"))["pages"])
    lb_old = 197

    edits: list[tuple[re.Pattern, str]] = []
    for new, old in PAIRS:
        edits += [
            (re.compile(rf"== {old}\b"), f"== {new}"),
            (re.compile(rf"기대 {old}\b"), f"기대 {new}"),
            (re.compile(rf'"{old}편"'), f'"{new}편"'),
            (re.compile(rf"가이드 {old}편"), f"가이드 {new}편"),
            (re.compile(rf"sitemap-guides {old}\b"), f"sitemap-guides {new}"),
            (re.compile(r"\\\\bsitemap " + str(old) + r" URL"), f"sitemap {new} URL"),
            (re.compile(rf"ItemList {old}\b"), f"ItemList {new}"),
        ]
    edits += [
        (re.compile(rf"len\(lb\) == {lb_old}\b"), f"len(lb) == {lb_n}"),
        (re.compile(rf"\(기대 {lb_old}\)"), f"(기대 {lb_n})"),
        (re.compile(rf"link_boost {lb_old}"), f"link_boost {lb_n}"),
        (re.compile(rf"{lb_old}개 소스"), f"{lb_n}개 소스"),
        (re.compile(r'\("guides/index\.html", 519\)'), '("guides/index.html", 524)'),
    ]

    touched = total = 0
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v127.py":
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
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳 (link_boost {lb_old}→{lb_n})")

    leftover = []
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v127.py":
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"len\((guides|locs)\) == (519|573|576|739)\b|기대 (519|573|576|739|237|520)\b|len\(lb\) == 197\b", line):
                leftover.append(f"{p.name}:{i}: {line.strip()[:110]}")
    print("잔존 규모 기대값:", len(leftover))
    for x in leftover[:20]:
        print("   ", x)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
