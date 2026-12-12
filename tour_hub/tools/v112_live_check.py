#!/usr/bin/env python3
"""v112 라이브 확인 — 사이트맵 502 URL 전수 200, 신규 5편 본문, 파리 정비, 홈 직행 동선.

    python3 tools/v112_live_check.py

결과는 trippick_repo/v112_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v112_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "nice-monaco-eze-cotedazur-3n4d-guide",
    "newzealand-north-island-auckland-rotorua-guide",
    "chicago-3n4d-architecture-citypass-guide",
    "ireland-dublin-cliffs-of-moher-3n4d-guide",
    "helsinki-tallinn-ferry-2n3d-guide",
]
fails: list[str] = []


def get(url: str, tries: int = 3) -> tuple[int, str]:
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read().decode("utf-8", "ignore")
        except urllib.error.HTTPError as e:
            return e.code, e.read(500).decode("utf-8", "ignore")
        except Exception:
            if i == tries - 1:
                return 0, ""
            time.sleep(2)
    return 0, ""


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def main() -> int:
    print("[1] 사이트맵 전수")
    code, xml = get(f"{SITE}/sitemap.xml")
    urls = re.findall(r"<loc>([^<]+)</loc>", xml)
    check(code == 200 and len(urls) == 502 and len(set(urls)) == 502,
          f"sitemap {len(urls)} URL (기대 502, 중복 {len(urls)-len(set(urls))})")
    bad = []
    sizes = {}
    for u in urls:
        c, body = get(u, tries=2)
        if c != 200:
            bad.append((u, c))
        elif u.endswith(tuple(f"/guides/{s}" for s in NEW)):
            sizes[u] = len(body.encode())
    check(not bad, f"전수 HTTP 200 (실패 {len(bad)} {bad[:3]})")

    print("[2] 신규 5편")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in xml, f"{s} 사이트맵 포함")

    print("[3] 홈·허브·파리")
    c, home = get(f"{SITE}/")
    check("가이드 449편" in home, "홈 ‘가이드 449편’")
    check('class="fd-jump"' in home and "가이드 모음" in home, "홈 여행 찾기 직행 3버튼")
    check("일정표" in home and "숙소 목록" in home, "홈 직행 라벨")
    c, gidx = get(f"{SITE}/guides/")
    check("449편" in gidx, "/guides/ 449편")
    hub_map = {"paris": NEW[0], "sydney": NEW[1], "newyork": NEW[2], "london": NEW[3], "amsterdam": NEW[4]}
    for hub, slug in hub_map.items():
        c, body = get(f"{SITE}/{hub}")
        check(c == 200 and slug in body, f"/{hub} 신규 가이드 링크({slug})")
    c, tips = get(f"{SITE}/guides/paris-france-travel-tips-essentials-guide")
    check(c == 200 and "14유로" in tips and "11.80유로" not in tips, "파리 꿀팁 RER B 14유로")
    c, metro = get(f"{SITE}/guides/paris-metro-navigo-guide")
    check(c == 200 and "€59.70" in metro and "1,472.04원" in metro, "파리 교통권 €59.70·환율 통일")
    c, eiffel = get(f"{SITE}/guides/paris-eiffel-tower-summit-reservation-guide")
    check(c == 200 and "2.50유로" not in eiffel and "2.55유로" in eiffel, "에펠 지하철 2.55유로")

    print("[4] 본문 수치")
    spot = {
        NEW[0]: ["1.70유로", "6.10유로", "20.50유로", "겨울 휴관"],
        NEW[1]: ["117", "130", "85", "SkyBus", "6.50"],
        NEW[2]: ["144.00", "39.00", "32.00", "C3"],
        NEW[3]: ["21.50유로", "24.00유로", "75.00유로", "8유로"],
        NEW[4]: ["3.30유로", "4.50유로", "43유로", "7시간 15분"],
    }
    for s, keys in spot.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(not miss, f"{s} 라이브 수치 {len(keys)-len(miss)}/{len(keys)} {miss}")

    (OUT / "live_check.json").write_text(
        json.dumps({"urls": len(urls), "fails": fails, "new_sizes": sizes}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print()
    if fails:
        print(f"[live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        return 1
    print("[live_check] PASS — 502 URL 전부 200 · 신규 5편·파리·홈 직행 동선 확인")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
