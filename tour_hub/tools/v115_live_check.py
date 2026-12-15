#!/usr/bin/env python3
"""v115 라이브 확인 — 사이트맵 517 URL 전수 200, 신규 5편 본문, 허브 링크, 사이트맵 헤더, 런던 환율.

    python3 tools/v115_live_check.py

결과는 trippick_repo/v115_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v115_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "cinque-terre-monterosso-vernazza-daytrip-guide",
    "mallorca-palma-soller-3n4d-guide",
    "koh-samui-ang-thong-3n4d-guide",
    "cairns-great-barrier-reef-kuranda-3n4d-guide",
    "georgia-tbilisi-kazbegi-4n5d-guide",
]
HUBS = {"rome": NEW[0], "barcelona": NEW[1], "bangkok": NEW[2], "sydney": NEW[3]}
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


def head(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return {k.lower(): v for k, v in r.headers.items()}


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def main() -> int:
    print("[1] 사이트맵 전수")
    code, xml = get(f"{SITE}/sitemap.xml")
    urls = re.findall(r"<loc>([^<]+)</loc>", xml)
    check(code == 200 and len(urls) == 517 and len(set(urls)) == 517,
          f"sitemap {len(urls)} URL (기대 517, 중복 {len(urls)-len(set(urls))})")
    bad = []
    for u in urls:
        c, _ = get(u, tries=2)
        if c != 200:
            bad.append((u, c))
    check(not bad, f"전수 HTTP 200 (실패 {len(bad)} {bad[:3]})")

    print("[2] 사이트맵 헤더 (v115 noindex 해제)")
    for name in ("sitemap-index.xml", "sitemap.xml", "sitemap-guides.xml", "sitemap-hubs.xml", "sitemap-core.xml"):
        try:
            h = head(f"{SITE}/{name}")
            check("x-robots-tag" not in h, f"/{name} X-Robots-Tag 없음")
        except Exception as e:
            check(False, f"/{name} 헤더 확인 실패 {e}")
    try:
        h = head(f"{SITE}/")
        check(h.get("x-robots-tag") == "index, follow", "홈 X-Robots-Tag: index, follow 유지")
    except Exception as e:
        check(False, f"홈 헤더 확인 실패 {e}")

    print("[3] 신규 5편")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in xml, f"{s} 사이트맵 포함")

    print("[4] 홈·허브·가이드 목록")
    c, home = get(f"{SITE}/")
    check("가이드 464편" in home, "홈 ‘가이드 464편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("464편" in gidx, "/guides/ 464편 표기")
    for hub, slug in HUBS.items():
        c, body = get(f"{SITE}/{hub}")
        check(c == 200 and slug in body, f"/{hub} 허브에 {slug[:26]}… 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["17.30유로", "22.00유로", "35.00유로", "비아 델 아모레", "75분"],
        NEW[1]: ["23유로", "30유로", "40유로", "타리헤타", "204번"],
        NEW[2]: ["300바트", "12월 16일 재개", "450바트", "3,000~5,500바트"],
        NEW[3]: ["74.00달러", "145.50달러", "338달러", "8.50달러", "스팅어"],
        NEW[4]: ["20라리", "365일", "30,000라리", "337번", "50~70라리"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(not miss, f"{s[:32]} 라이브 문구 {len(keys)-len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] 백로그 라이브")
    c, bk = get(f"{SITE}/guides/barcelona-sagrada-familia-tickets-towers-guide")
    check("barcelona-sagrada-familia-park-guell-guide" in bk and "예매와 종탑 선택" in bk,
          "사그라다 예매 글 → 하루 코스 역할 안내")
    c, sh = get(f"{SITE}/guides/barcelona-sagrada-familia-park-guell-guide")
    check("barcelona-sagrada-familia-tickets-towers-guide" in sh, "하루 코스 글 → 예매 글 링크")
    for s in ("london-4n5d-course-budget", "london-tower-bridge-borough-market-guide",
              "london-uk-travel-tips-essentials-guide", "uk-eta-application-guide"):
        c, body = get(f"{SITE}/guides/{s}")
        old = [r for r in ("1,760.56", "1,712.33", "1,712원", "1,757.98") if r in body]
        check("1,715.27" in body and not old, f"{s[:34]} 1,715.27 통일 (옛 값 {old})")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v115_live_check] 실패 {len(fails)}건")
        raise SystemExit(1)
    print("[v115_live_check] PASS — 517 URL 전부 200 · 사이트맵 헤더 noindex 없음 · 신규 5편·허브·런던 환율 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
