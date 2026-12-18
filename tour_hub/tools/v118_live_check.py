#!/usr/bin/env python3
"""v118 라이브 확인 — 사이트맵 532 URL 전수 200, 신규 5편 본문, 허브 링크, link_boost 카드.

    python3 tools/v118_live_check.py

결과는 trippick_repo/v118_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v118_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "yokohama-1n2d-minatomirai-daytrip-guide",
    "tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
    "orlando-5n7d-disney-universal-epic-guide",
    "hangzhou-2n3d-westlake-highspeed-rail-guide",
]
HUBS = {
    "tokyo": "yokohama-1n2d-minatomirai-daytrip-guide",
    "shanghai": "hangzhou-2n3d-westlake-highspeed-rail-guide",
}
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
    check(code == 200 and len(urls) == 532 and len(set(urls)) == 532,
          f"sitemap {len(urls)} URL (기대 532, 중복 {len(urls)-len(set(urls))})")
    bad = []
    for u in urls:
        c, _ = get(u, tries=2)
        if c != 200:
            bad.append((u, c))
    check(not bad, f"전수 HTTP 200 (실패 {len(bad)} {bad[:3]})")

    print("[2] 사이트맵 헤더·홈")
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
    check("가이드 479편" in home, "홈 ‘가이드 479편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("479편" in gidx, "/guides/ 479편 표기")
    for hub, slug in HUBS.items():
        c, body = get(f"{SITE}/{hub}")
        check(c == 200 and slug in body, f"/{hub} 허브에 {slug[:30]}… 링크")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide" in prep,
          "/prep 에 입국신고서 가이드 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["530엔", "460엔", "1,000엔", "500엔", "900엔", "2028년", "2026년 3월 14일"],
        NEW[1]: ["90,000원", "3,000엔", "1,040엔", "3,380엔", "2026-07-01", "242,128원"],
        NEW[2]: ["tdac.immigration.go.th", "etravel.gov.ph", "twac.immigration.gov.tw",
                 "arrival.gov.kh", "allindonesia.imigrasi.go.id", "prearrival.immigration.gov.vn",
                 "MyNIISe 2.0", "7일 전"],
        NEW[3]: ["119~229달러", "134.99달러", "297달러", "35달러", "17.60달러", "40.62달러", "6.5%"],
        NEW[4]: ["40위안", "48~87위안", "150위안", "15위안", "320위안", "2028년 12월 31일", "2시간 15분"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(not miss, f"{s[:34]} 라이브 문구 {len(keys)-len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "tokyo-subway-ticket": ["이 주제 더 보기", NEW[0]],
        "airport-arrival-city-transfer-guide": ["이 주제 더 보기", NEW[0]],
        "busan-haeundae-gwangalli-2d": ["이 주제 더 보기", NEW[1]],
        "visa-free-stay-duration-guide": ["이 주제 더 보기", NEW[1], NEW[2]],
        "taipei-3n4d-course-budget": ["이 주제 더 보기", NEW[2]],
        "hongkong-macau-3n4d-course": ["이 주제 더 보기", NEW[2]],
        "travel-insurance-guide": ["이 주제 더 보기", NEW[3]],
        "guam-resorts": ["이 주제 더 보기", NEW[3]],
        "currency-payment-fees": ["이 주제 더 보기", NEW[4]],
        "europe-ees-etias-guide": ["이 주제 더 보기", NEW[2], NEW[4]],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src} → 신규 링크 {len(keys)-len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v118_live_check] 실패 {len(fails)}건")
        raise SystemExit(1)
    print("[v118_live_check] PASS — 532 URL 전부 200 · 사이트맵 헤더 정상 · 신규 5편·허브·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
