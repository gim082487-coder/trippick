#!/usr/bin/env python3
"""v98: 가이드 5편 증가에 맞춰 이전 회차 검증 스크립트의 기대 규모를 새 값으로 올린다.

    python3 tools/bump_v98_counts.py 379 431 434 380 593 127
"""
from __future__ import annotations

import re
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"


def main() -> int:
    args = [int(x) for x in sys.argv[1:7]] if len(sys.argv) > 6 else [379, 431, 434, 380, 593, 127]
    n_guides, n_sitemap, n_html, n_sm_guides, n_index, n_prep = args

    # 1) 허브 metaDesc 의 "관련 가이드 N편" 을 실제 목록 길이로 (v98은 허브 신설 없음)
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

    # 2) 검증 스크립트 기대값
    pairs = [(374, n_guides), (426, n_sitemap), (429, n_html),
             (375, n_sm_guides), (588, n_index)]
    edits: list[tuple[re.Pattern, str]] = []
    for old, new in pairs:
        if old == new:
            continue
        edits += [
            (re.compile(rf"== {old}\b"), f"== {new}"),
            (re.compile(rf"기대 {old}\b"), f"기대 {new}"),
            (re.compile(rf'"{old}편"'), f'"{new}편"'),
            (re.compile(rf"가이드 {old}편"), f"가이드 {new}편"),
            (re.compile(rf"sitemap-guides {old}\b"), f"sitemap-guides {new}"),
        ]

    touched = total = 0
    for p in sorted(TOOLS.glob("verify_v*.py")):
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
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳 → 기대 {n_guides}편/{n_sitemap} URL/"
          f"{n_html} HTML/{n_sm_guides} 가이드사이트맵/{n_index} 색인")

    # 3) /prep 122 → 127 (v95·v96·v97 안에서만)
    prep_edits = [
        (re.compile(r"TRIPPICK PREP · 122편"), f"TRIPPICK PREP · {n_prep}편"),
        (re.compile(r"/prep 122편"), f"/prep {n_prep}편"),
        (re.compile(r"== 122\b"), f"== {n_prep}"),
        (re.compile(r"기대 122\b"), f"기대 {n_prep}"),
        (re.compile(r"7묶음 122편"), f"7묶음 {n_prep}편"),
    ]
    for name in ("verify_v95.py", "verify_v96.py", "verify_v97.py"):
        p = TOOLS / name
        src = p.read_text(encoding="utf-8")
        out = src
        for pat, rep in prep_edits:
            out = pat.sub(rep, out)
        if out != src:
            p.write_text(out, encoding="utf-8")
            print(f"  · {name} /prep {n_prep}편 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
