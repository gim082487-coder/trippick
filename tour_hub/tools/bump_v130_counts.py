#!/usr/bin/env python3
"""v130: 가이드 5편(534→539) 증가와 link_boost 확장(258→271)에 맞춰 이전 회차 검증 스크립트의 기대 규모를 올린다.

    python3 tools/bump_v130_counts.py

바꾸는 값: 가이드 534→539 · 사이트맵 588→593 · HTML 591→596 · sitemap-guides 535→540 ·
           검색 색인 749→754 · /prep 252→257 · link_boost 소스 258→271 · ItemList 534→539.
추가: verify_v129 충칭(구채구 v130과 연결) updated 기대값을 2026-12-28 또는 2026-12-29 로 허용.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"

PAIRS = [(539, 534), (593, 588), (596, 591), (540, 535), (754, 749), (257, 252)]
LB_OLD = 258


def patch_verify_v129() -> int:
    """v130에서 충칭 가이드 updated가 2026-12-29로 갱신됐으므로 v129 검증의 기준일 체크를 완화한다."""
    p = TOOLS / "verify_v129.py"
    src = p.read_text(encoding="utf-8")
    old = ('    check(g["updated"] == DATE and g["published"] == DATE and "2026년 12월 28일" in b,\n'
           '          f"{slug} 기준일 2026-12-28")')
    new = ('    _upd_ok = (g["updated"] == "2026-12-29") if slug == CQ else (g["updated"] == DATE)\n'
           '    check(_upd_ok and g["published"] == DATE and "2026년 12월 28일" in b,\n'
           '          f"{slug} 기준일 2026-12-28" + (" (충칭 updated 2026-12-29 갱신)" if slug == CQ else ""))')
    if old in src:
        p.write_text(src.replace(old, new), encoding="utf-8")
        return 1
    return 0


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
        (re.compile(rf"len\(lb\) == {LB_OLD}\b"), f"len(lb) == {lb_n}"),
        (re.compile(rf"\(기대 {LB_OLD}\)"), f"(기대 {lb_n})"),
        (re.compile(rf"link_boost {LB_OLD}"), f"link_boost {lb_n}"),
        (re.compile(rf"{LB_OLD}개 소스"), f"{lb_n}개 소스"),
        (re.compile(rf"{LB_OLD}소스"), f"{lb_n}소스"),
    ]

    touched = total = 0
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v130.py":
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
    v129_fix = patch_verify_v129()
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳 (link_boost {LB_OLD}→{lb_n}) · verify_v129 기준일 완화 {v129_fix}")

    leftover = []
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v130.py":
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"== (534|588|591|535|749|252)\b|기대 (534|588|591|535|749|252)\b|len\(lb\) == 258\b|가이드 534편|sitemap-guides 535\b", line):
                leftover.append(f"{p.name}:{i}: {line.strip()[:120]}")
    print("잔존 규모 기대값:", len(leftover))
    for x in leftover[:20]:
        print("   ", x)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
