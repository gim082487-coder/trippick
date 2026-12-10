#!/usr/bin/env python3
"""v108: 가이드 5편 증가(424→429)에 맞춰 이전 회차 검증 스크립트의 기대 규모와
허브 설명의 ‘관련 가이드 N편’을 새 값으로 올린다.

    python3 tools/bump_v108_counts.py

바꾸는 값: 가이드 424→429 · 사이트맵 477→482 · HTML 480→485 ·
           sitemap-guides 425→430 · 검색 색인 638→643 · /prep 169→174
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"

PAIRS = [(429, 424), (482, 477), (485, 480), (430, 425), (643, 638), (174, 169)]
# (새 값, 옛 값) — 옛 값을 찾아 새 값으로 바꾼다.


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

    edits: list[tuple[re.Pattern, str]] = []
    for new, old in PAIRS:
        edits += [
            (re.compile(rf"== {old}\b"), f"== {new}"),
            (re.compile(rf"기대 {old}\b"), f"기대 {new}"),
            (re.compile(rf'"{old}편"'), f'"{new}편"'),
            (re.compile(rf"가 이드 {old}편"), f"가이드 {new}편"),
            (re.compile(rf"가이드 {old}편"), f"가이드 {new}편"),
            (re.compile(rf"sitemap-guides {old}\b"), f"sitemap-guides {new}"),
            (re.compile(r"\\bsitemap " + str(old) + r" URL"), f"sitemap {new} URL"),
            (re.compile(rf"ItemList {old}\b"), f"ItemList {new}"),
            (re.compile(rf"/prep {old}편"), f"/prep {new}편"),
            (re.compile(rf"PREP {old}\b"), f"PREP {new}"),
            (re.compile(rf"PREP · {old}편"), f"PREP · {new}편"),
        ]

    touched = total = 0
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v108.py":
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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
