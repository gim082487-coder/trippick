#!/usr/bin/env python3
"""v97: 가이드 대수 증가에 맞춰 (1) 허브 metaDesc 가이드 수를 실제 데이터와 맞추고
(2) 이전 회차 검증 스크립트의 기대 규모(가이드·사이트맵·HTML·검색 색인)를 새 값으로 올린다.

    python3 tools/bump_v97_counts.py 369 421 424 370 583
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
    n_guides, n_sitemap, n_html, n_sm_guides, n_index = (int(x) for x in sys.argv[1:6]) if len(sys.argv) > 5 else (369, 421, 424, 370, 583)
    _g = json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]
    n_mapped = len([g for g in _g if g.get("toolHub")])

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

    # 2) 검증 스크립트 기대값
    edits: list[tuple[re.Pattern, str]] = [
        (re.compile(r"len\(guides\) == \d+"), f"len(guides) == {n_guides}"),
        (re.compile(r"bms == \d+"), f"bms == {n_guides}"),
        (re.compile(r'f"가이드 \{len\(guides\)\}편 \(기대 \d+\)"'), f'f"가이드 {{len(guides)}}편 (기대 {n_guides})"'),
        (re.compile(r'f"\S* \{bms\}편 \(기대 \d+\)"'), f'f"★ 참고 글 저장 버튼이 있는 가이드 {{bms}}편 (기대 {n_guides})"'),
        (re.compile(r"len\(locs\) == \d+"), f"len(locs) == {n_sitemap}"),
        (re.compile(r'sm\.count\("<loc>"\) == \d+'), f'sm.count("<loc>") == {n_sitemap}'),
        (re.compile(r'f"sitemap[^"]*\{len\(locs\)\}[^"]*\(기대 \d+[^)]*\)"'), f'f"sitemap {{len(locs)}} URL (기대 {n_sitemap}, 중복 0)"'),
        (re.compile(r"sitemap-guides \d+"), f"sitemap-guides {n_sm_guides}"),
        (re.compile(r"== 365,\s*\"sitemap-guides"), f'== {n_sm_guides}, "sitemap-guides'),
        (re.compile(r'"364편" in'), f'"{n_guides}편" in'),
        (re.compile(r'== 578'), f"== {n_index}"),
        (re.compile(r'c\["가이드"\] == \d+'), f'c["가이드"] == {n_guides}'),
        (re.compile(r'tot == \d+'), f"tot == {n_sitemap}"),
        (re.compile(r'== 419'), f"== {n_html}"),
        (re.compile(r'len\(set\(locs\)\) == \d+'), f"len(set(locs)) == {n_sitemap}"),
        (re.compile(r'counts\.get\("guide"\) == \d+'), f'counts.get("guide") == {n_guides}'),
        (re.compile(r'bar_js == \d+'), f"bar_js == {n_guides}"),
        (re.compile(r'"가이드 \d+편" in home'), f'"가이드 {n_guides}편" in home'),
        (re.compile(r'"가이드 \d+편" in gi'), f'"가이드 {n_guides}편" in gi'),
        (re.compile(r'cnt == \d+'), f"cnt == {n_guides}"),
        (re.compile(r'len\(mapped\) == \d+'), f"len(mapped) == {n_mapped}"),
        (re.compile(r"\(기대 419\)"), f"(기대 {n_html})"),
        (re.compile(r"\(기대 415\)"), f"(기대 {n_html})"),
        (re.compile(r"\(기대 363\)"), f"(기대 {n_html})"),
    ]
    touched = 0
    total = 0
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
    print(f"검증 스크립트 {touched}개 · 치환 {total}곳 → 기대 {n_guides}편/{n_sitemap} URL/{n_html} HTML/{n_sm_guides} 가이드사이트맵/{n_index} 색인")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
