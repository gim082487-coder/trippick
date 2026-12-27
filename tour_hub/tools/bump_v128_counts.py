#!/usr/bin/env python3
"""v128: 가이드 5편(524→529) 증가와 link_boost 확장(244→249)에 맞춰 이전 회차 검증 스크립트의 기대 규모를 올린다.

    python3 tools/bump_v128_counts.py

바꾸는 값: 가이드 524→529 · 사이트맵 578→583 · HTML 581→586 · sitemap-guides 525→530 ·
           검색 색인 739→744 · /prep 242→247 · link_boost 소스 244→249 · ItemList 524→529.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"

PAIRS = [(529, 524), (583, 578), (586, 581), (530, 525), (744, 739), (247, 242)]
LB_OLD = 244


def main() -> int:
    lb_n = len(json.loads((DATA / "link_boost.json").read_text(encoding="utf-8"))["pages"])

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
        (re.compile(rf"len\(lb\) == {LB_OLD}\b"), f"len(lb) == {lb_n}"),
        (re.compile(rf"\(기대 {LB_OLD}\)"), f"(기대 {lb_n})"),
        (re.compile(rf"link_boost {LB_OLD}"), f"link_boost {lb_n}"),
        (re.compile(rf"{LB_OLD}개 소스"), f"{lb_n}개 소스"),
        (re.compile(r'\("guides/index\.html", 524\)'), '("guides/index.html", 529)'),
    ]

    touched = total = 0
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v128.py":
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
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳 (link_boost {LB_OLD}→{lb_n})")

    leftover = []
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v128.py":
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"len\((guides|locs)\) == (524|578|581|739)\b|기대 (524|578|581|739|242|525)\b|len\(lb\) == 244\b", line):
                leftover.append(f"{p.name}:{i}: {line.strip()[:110]}")
    print("잔존 규모 기대값:", len(leftover))
    for x in leftover[:20]:
        print("   ", x)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
