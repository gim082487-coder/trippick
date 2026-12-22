#!/usr/bin/env python3
"""v123: 가이드 5편(499→504) 증가와 link_boost 확장(110→124)에 맞춰 이전 회차 검증 스크립트의 기대 규모를 올린다.

    python3 tools/bump_v123_counts.py

바꾸는 값: 가이드 499→504 · 사이트맵 553→558 · HTML 556→561 · sitemap-guides 500→505 ·
           검색 색인 714→719 · /prep 215→222 · link_boost 소스 110→124 · verify_v102 ItemList 499→504.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"

PAIRS = [(504, 499), (558, 553), (561, 556), (505, 500), (719, 714), (222, 215)]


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
            (re.compile(r"\\bsitemap " + str(old) + r" URL"), f"sitemap {new} URL"),
            (re.compile(rf"ItemList {old}\b"), f"ItemList {new}"),
        ]
    edits += [
        (re.compile(r"len\(lb\) == 110\b"), f"len(lb) == {lb_n}"),
        (re.compile(r"\(기대 110\)"), f"(기대 {lb_n})"),
        (re.compile(r"link_boost 110"), f"link_boost {lb_n}"),
        (re.compile(r"110개 소스"), f"{lb_n}개 소스"),
        (re.compile(r'\("guides/index\.html", 499\)'), f'("guides/index.html", {504})'),
    ]

    touched = total = 0
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v123.py":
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
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳")

    # 남은 499/553/556/500/714/215 가 규모 문맥에 있는지 점검
    leftover = []
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v123.py":
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"len\((guides|locs)\) == (499|553|556|714)\b|기대 (499|553|556|714|215|500)\b", line):
                leftover.append(f"{p.name}:{i}: {line.strip()[:110]}")
    print("잔존 규모 기대값:", len(leftover))
    for x in leftover[:20]:
        print("   ", x)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
