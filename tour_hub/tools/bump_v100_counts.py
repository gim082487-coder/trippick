#!/usr/bin/env python3
"""v100: 가이드 5편 증가에 맞춰 이전 회차 검증 스크립트의 기대 규모를 새 값으로 올린다.

    python3 tools/bump_v100_counts.py 389 442 445 390 603 135
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"


def main() -> int:
    args = [int(x) for x in sys.argv[1:7]] if len(sys.argv) > 6 else [389, 442, 445, 390, 603, 135]
    n_guides, n_sitemap, n_html, n_sm_guides, n_index, n_prep = args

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

    pairs = [(384, n_guides), (436, n_sitemap), (439, n_html),
             (385, n_sm_guides), (598, n_index)]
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
        if p.name == "verify_v100.py":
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
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳 → 기대 {n_guides}편/{n_sitemap} URL/"
          f"{n_html} HTML/{n_sm_guides} 가이드사이트맵/{n_index} 색인")

    prep_edits = [
        (re.compile(r"TRIPPICK PREP · 131편"), f"TRIPPICK PREP · {n_prep}편"),
        (re.compile(r"/prep 131편"), f"/prep {n_prep}편"),
        (re.compile(r"== 131\b"), f"== {n_prep}"),
        (re.compile(r"기대 131\b"), f"기대 {n_prep}"),
        (re.compile(r"7묶음 131편"), f"7묶음 {n_prep}편"),
    ]
    for name in ("verify_v95.py", "verify_v96.py", "verify_v97.py", "verify_v98.py", "verify_v99.py"):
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
