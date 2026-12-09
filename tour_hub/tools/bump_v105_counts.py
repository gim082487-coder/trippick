#!/usr/bin/env python3
"""v105: 가이드 5편 증가(404→409)에 맞춰 이전 회차 검증 스크립트의 기대 규모와
허브 설명의 ‘관련 가이드 N편’을 새 값으로 올린다.

    python3 tools/bump_v105_counts.py

바꾸는 값: 가이드 409→414 · 사이트맵 462→467 · HTML 465→470 ·
           sitemap-guides 410→415 · 검색 색인 623→628 · /prep 154→159
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOOLS = ROOT / "tools"

PAIRS = [(409, 414), (462, 467), (465, 470), (410, 415), (623, 628), (154, 159)]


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
    for old, new in PAIRS:
        edits += [
            (re.compile(rf"== {old}\b"), f"== {new}"),
            (re.compile(rf"기대 {old}\b"), f"기대 {new}"),
            (re.compile(rf'"{old}편"'), f'"{new}편"'),
            (re.compile(rf"가이드 {old}편"), f"가이드 {new}편"),
            (re.compile(rf"sitemap-guides {old}\b"), f"sitemap-guides {new}"),
            (re.compile(r"\\bsitemap " + str(old) + r" URL"), f"sitemap {new} URL"),
            (re.compile(rf"ItemList {old}\b"), f"ItemList {new}"),
            (re.compile(rf"/prep {old}편"), f"/prep {new}편"),
        ]

    touched = total = 0
    for p in sorted(TOOLS.glob("verify_v*.py")):
        if p.name == "verify_v105.py":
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
