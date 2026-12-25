#!/usr/bin/env python3
"""v126: 가이드 5편(514→519) 증가와 link_boost 확장(159→197)에 맞춰 이전 회차 검증 스크립트의 기대 규모를 올린다.

    python3 tools/bump_v126_counts.py

바꾸는 값: 가이드 514→519 · 사이트맵 568→573 · HTML 571→576 · sitemap-guides 515→520 ·
           검색 색인 729→734 · /prep 232→237 · link_boost 소스 159→197 · ItemList 514→519.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"

PAIRS = [(519, 514), (573, 568), (576, 571), (520, 515), (734, 729), (237, 232)]


def main() -> int:
    lb_n = len(json.loads((DATA / "link_boost.json").read_text(encoding="utf-8"))["pages"])
    lb_old = 159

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
        (re.compile(r'\("guides/index\.html", 514\)'), '("guides/index.html", 519)'),
    ]

    touched = total = 0
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v126.py":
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
        if p.name == "verify_v126.py":
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"len\((guides|locs)\) == (514|568|571|729)\b|기대 (514|568|571|729|232|515)\b|len\(lb\) == 159\b", line):
                leftover.append(f"{p.name}:{i}: {line.strip()[:110]}")
    print("잔존 규모 기대값:", len(leftover))
    for x in leftover[:20]:
        print("   ", x)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
