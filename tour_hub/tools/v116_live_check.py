#!/usr/bin/env python3
"""v116 라이브 확인 — 사이트맵 522 URL 전수 200, 신규 5편 본문, 허브 링크, 사이트맵 헤더, 런던 환율.

    python3 tools/v116_live_check.py

결과는 trippick_repo/v116_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v116_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "venice-1n2d-vaporetto-city-access-fee-guide",
    "doha-stopover-1n2d-qatar-guide",
    "almaty-kazakhstan-3n4d-guide",
    "fuji-yoshida-trail-2027-reservation-guide",
    "canada-eta-application-guide",
]
HUBS = {"rome": NEW[0], "tokyo": NEW[3]}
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
    check(code == 200 and len(urls) == 522 and len(set(urls)) == 522,
          f"sitemap {len(urls)} URL (기대 522, 중복 {len(urls)-len(set(urls))})")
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
    check("가이드 469편" in home, "홈 ‘가이드 469편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("469편" in gidx, "/guides/ 469편 표기")
    for hub, slug in HUBS.items():
        c, body = get(f"{SITE}/{hub}")
        check(c == 200 and slug in body, f"/{hub} 허브에 {slug[:26]}… 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["9.50", "35.00", "18유로", "90유로", "2026년 7월 26일"],
        NEW[1]: ["$14", "$83", "12~96시간", "2리얄", "수크 와키프"],
        NEW[2]: ["12,000텡게", "18,990텡게", "120텡게", "QazETA", "2028년 3월"],
        NEW[3]: ["4,000엔", "3,400엔", "14:00", "4,000명", "FUJI NAVI"],
        NEW[4]: ["CAD 7", "7캐나다달러", "2022-04-26", "UnionPay", "1인 1건"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(not miss, f"{s[:32]} 라이브 문구 {len(keys)-len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] 허브 상호 링크 라이브")
    for hub, slug in HUBS.items():
        c, body = get(f"{SITE}/{hub}")
        check(c == 200 and slug in body, f"/{hub} 허브에 {slug[:30]}… 링크")
    c, ve = get(f"{SITE}/guides/venice-1n2d-vaporetto-city-access-fee-guide")
    check("venice-dolomites-northern-italy-course" in ve and "italy-rome-florence-venice" in ve,
          "베네치아 글 → 기존 베네치아·이탈리아 일정 링크")
    c, fu = get(f"{SITE}/guides/hakone-kawaguchiko-fuji-onsen-course")
    check("fuji-yoshida-trail-2027-reservation-guide" in fu, "하코네 글 → 후지산 등산 역링크")
    c, ca = get(f"{SITE}/guides/us-esta-application-guide")
    check("canada-eta-application-guide" in ca, "ESTA 글 → 캐나다 eTA 역링크")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v116_live_check] 실패 {len(fails)}건")
        raise SystemExit(1)
    print("[v116_live_check] PASS — 522 URL 전부 200 · 사이트맵 헤더 noindex 없음 · 신규 5편·허브 링크 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
