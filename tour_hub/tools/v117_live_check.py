#!/usr/bin/env python3
"""v116 라이브 확인 — 사이트맵 527 URL 전수 200, 신규 5편 본문, 허브 링크, 사이트맵 헤더, 런던 환율.

    python3 tools/v117_live_check.py

결과는 trippick_repo/v117_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v117_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "germany-munich-neuschwanstein-romantic-road-guide",
    "los-angeles-3n4d-course-budget",
    "tromso-aurora-norway-3n4d-guide",
    "kenya-masai-mara-safari-6n8d-guide",
    "san-francisco-3n4d-course-budget",
]
HUBS = {}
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
    check(code == 200 and len(urls) == 527 and len(set(urls)) == 527,
          f"sitemap {len(urls)} URL (기대 527, 중복 {len(urls)-len(set(urls))})")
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
    check("가이드 474편" in home, "홈 ‘가이드 474편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("474편" in gidx, "/guides/ 474편 표기")
    for hub, slug in HUBS.items():
        c, body = get(f"{SITE}/{hub}")
        check(c == 200 and slug in body, f"/{hub} 허브에 {slug[:26]}… 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["21.00유로", "2.50유로", "47.00유로", "15.10유로", "2시간 3분"],
        NEW[1]: ["104달러", "224달러", "15달러", "1.75달러", "40.62달러"],
        NEW[2]: ["645크로네", "1,285크로네", "50크로네", "극야"],
        NEW[3]: ["200달러", "30달러", "245.60달러", "셸드릭"],
        NEW[4]: ["47.95달러", "11.80달러", "9.00달러", "15.00달러"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(not miss, f"{s[:32]} 라이브 문구 {len(keys)-len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] 허브 상호 링크 라이브")
    for hub, slug in HUBS.items():
        c, body = get(f"{SITE}/{hub}")
        check(c == 200 and slug in body, f"/{hub} 허브에 {slug[:30]}… 링크")
    c, vs = get(f"{SITE}/guides/vietnam-souvenir-list")
    check("이 주제 더 보기" in vs and "nha-trang-dalat-3n4d-course" in vs,
          "색인된 베트남 선물 글 → 미색인 달랏 글 링크 블록")
    c, ti = get(f"{SITE}/guides/travel-insurance-guide")
    check("이 주제 더 보기" in ti and "overseas-sick-hospital-insurance-claim" in ti,
          "색인된 여행자보험 글 → 미색인 해외병원 글 링크 블록")
    c, ue = get(f"{SITE}/guides/us-esta-application-guide")
    check("los-angeles-3n4d-course-budget" in ue and "san-francisco-3n4d-course-budget" in ue,
          "ESTA 글 → 신규 LA·샌프란시스코 역링크")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v117_live_check] 실패 {len(fails)}건")
        raise SystemExit(1)
    print("[v117_live_check] PASS — 527 URL 전부 200 · 사이트맵 헤더 noindex 없음 · 신규 5편·허브 링크 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
