#!/usr/bin/env python3
"""v132: 가이드 5편(544→549) 증가와 link_boost 확장(283→295)에 맞춰 이전 회차 검증 스크립트의 기대 규모를 올린다.

    python3 tools/bump_v132_counts.py

바꾸는 값: 가이드 544→549 · 사이트맵 598→603 · HTML 601→606 · sitemap-guides 545→550 ·
           검색 색인 759→764 · /prep 262→267 · link_boost 소스 283→295 · link_boost 카드 1080→1128.
추가: verify_v131 청두(CD) updated 기대값을 2026-12-30 또는 2026-12-31 으로 허용.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"

PAIRS = [(549, 544), (603, 598), (606, 601), (550, 545), (764, 759), (267, 262), (1128, 1080)]
LB_OLD = 283


def patch_verify_v121() -> int:
    """v121의 '중국 무비자 2026-12-31 잔존 0' 검사는 JSON 날짜 필드(updated/published 2026-12-31)와
    v132의 2026-12-31 09:02 환율 고시 표기를 무비자 만료일 잔존으로 오인한다 → 그 두 경우만 예외 처리."""
    p = TOOLS / "verify_v121.py"
    src = p.read_text(encoding="utf-8")
    old = ('        if any(w in ctx for w in ("몽골", "테를지", "트래블카드", "반고흐", "무료환전", "EU/EEA", "학생은")):\n'
           '            continue\n')
    new = ('        if any(w in ctx for w in ("몽골", "테를지", "트래블카드", "반고흐", "무료환전", "EU/EEA", "학생은")):\n'
           '            continue\n'
           '        if s[max(0, m.start() - 14):m.start()].endswith(\'": \') or "09:02 고시" in ctx:\n'
           '            continue\n')
    if old in src:
        p.write_text(src.replace(old, new, 1), encoding="utf-8")
        return 1
    return 0


def patch_verify_v131() -> int:
    """v132에서 청두 3박4일 updated가 2026-12-31로 갱신됐으므로 v131 검증의 기준일 체크를 완화한다."""
    p = TOOLS / "verify_v131.py"
    src = p.read_text(encoding="utf-8")
    old = ('check(by[CD]["updated"] == "2026-12-30" and by[CD]["published"] == "2026-12-07",\n'
           '      "청두 guides.json updated 2026-12-30·published 2026-12-07 유지")')
    new = ('check(by[CD]["updated"] in ("2026-12-30", "2026-12-31") and by[CD]["published"] == "2026-12-07",\n'
           '      "청두 guides.json updated 2026-12-30→2026-12-31 갱신·published 2026-12-07 유지")')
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
            (re.compile(r"\\\\bsitemap " + str(old) + r" URL"), f"sitemap {new} URL"),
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
        if p.name == "verify_v132.py":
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
    v121_fix = patch_verify_v121()
    v131_fix = patch_verify_v131()
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳 (link_boost {LB_OLD}→{lb_n} · 카드 1080→{card_n}) · verify_v131 기준일 완화 {v131_fix} · verify_v121 날짜 예외 {v121_fix}")

    leftover = []
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v132.py":
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"== (544|598|601|545|759|262)\b|기대 (544|598|601|545|759|262)\b|len\(lb\) == 283\b|가이드 544편|sitemap-guides 545\b|== 1080\b|기대 1080\b", line):
                leftover.append(f"{p.name}:{i}: {line.strip()[:120]}")
    print("잔존 규모 기대값:", len(leftover))
    for x in leftover[:20]:
        print("   ", x)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
