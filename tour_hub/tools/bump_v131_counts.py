#!/usr/bin/env python3
"""v131: 가이드 5편(539→544) 증가와 link_boost 확장(271→283)에 맞춰 이전 회차 검증 스크립트의 기대 규모를 올린다.

    python3 tools/bump_v131_counts.py

바꾸는 값: 가이드 539→544 · 사이트맵 593→598 · HTML 596→601 · sitemap-guides 540→545 ·
           검색 색인 754→759 · /prep 257→262 · link_boost 소스 271→283 · link_boost 카드 1028→1080.
추가: verify_v130 구채구(v131 44호 정비) updated 기대값을 2026-12-29 또는 2026-12-30 으로 허용.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"

PAIRS = [(544, 539), (598, 593), (601, 596), (545, 540), (759, 754), (262, 257), (1080, 1028)]
LB_OLD = 271


def patch_verify_v130() -> int:
    """v131에서 구채구 가이드 updated가 2026-12-30으로 갱신됐으므로 v130 검증의 기준일 체크를 완화한다."""
    p = TOOLS / "verify_v130.py"
    src = p.read_text(encoding="utf-8")
    old = ('    check(g["updated"] == DATE and g["published"] == DATE and "2026년 12월 29일" in b, f"{slug} 기준일 2026-12-29")')
    new = ('    _upd_ok = (g["updated"] == "2026-12-30") if slug == JZ else (g["updated"] == DATE)\n'
           '    check(_upd_ok and g["published"] == DATE and "2026년 12월 29일" in b,\n'
           '          f"{slug} 기준일 2026-12-29" + (" (구채구 updated 2026-12-30 갱신)" if slug == JZ else ""))')
    if old in src:
        p.write_text(src.replace(old, new), encoding="utf-8")
        return 1
    return 0


def main() -> int:
    lb = json.loads((DATA / "link_boost.json").read_text(encoding="utf-8"))["pages"]
    lb_n = len(lb)
    card_n = sum(len(v) for v in lb.values())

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
        (re.compile(rf"len\(lb\) == {LB_OLD}\b"), f"len(lb) == {lb_n}"),
        (re.compile(rf"\(기대 {LB_OLD}\)"), f"(기대 {lb_n})"),
        (re.compile(rf"link_boost {LB_OLD}"), f"link_boost {lb_n}"),
        (re.compile(rf"{LB_OLD}개 소스"), f"{lb_n}개 소스"),
        (re.compile(rf"{LB_OLD}소스"), f"{lb_n}소스"),
    ]

    touched = total = 0
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v131.py":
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
    v130_fix = patch_verify_v130()
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳 (link_boost {LB_OLD}→{lb_n} · 카드 1028→{card_n}) · verify_v130 기준일 완화 {v130_fix}")

    leftover = []
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v131.py":
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"== (539|593|596|540|754|257)\b|기대 (539|593|596|540|754|257)\b|len\(lb\) == 271\b|가이드 539편|sitemap-guides 540\b|== 1028\b|기대 1028\b", line):
                leftover.append(f"{p.name}:{i}: {line.strip()[:120]}")
    print("잔존 규모 기대값:", len(leftover))
    for x in leftover[:20]:
        print("   ", x)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
