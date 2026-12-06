#!/usr/bin/env python3
"""v97: 가이드 대수 증가에 맞춰 (1) 허브 metaDesc 가이드 수를 실제 데이터와 맞추고
(2) 이전 회차 검증 스크립트의 기대 규모(가이드·사이트맵·HTML·검색 색인)를 새 값으로 올린다.

    python3 tools/bump_v97_counts.py 374 426 429 375 588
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
    args = [int(x) for x in sys.argv[1:6]] if len(sys.argv) > 5 else [374, 426, 429, 375, 588]
    n_guides, n_sitemap, n_html, n_sm_guides, n_index = args
    guides = json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]
    n_mapped = len([g for g in guides if g.get("toolHub")])

    # 1) 허브 metaDesc 의 "관련 가이드 N편" 을 실제 목록 길이로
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
    print(f"허브 문구 갱신 {len(changed)}곳: {', '.join(changed[:8])}{' …' if len(changed) > 8 else ''}")

    # 2) 검증 스크립트 기대값 — 과거 회차 값들을 현재 값으로
    pairs = [(364, n_guides), (369, n_guides), (416, n_sitemap), (421, n_sitemap),
             (419, n_html), (424, n_html), (415, n_html), (363, n_html),
             (365, n_sm_guides), (370, n_sm_guides),
             (578, n_index), (583, n_index), (246, n_mapped)]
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
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳 → 기대 {n_guides}편/{n_sitemap} URL/{n_html} HTML/"
          f"{n_sm_guides} 가이드사이트맵/{n_index} 색인/{n_mapped} 매핑")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
