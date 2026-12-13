#!/usr/bin/env python3
"""v113 라이브 확인 — 사이트맵 507 URL 전수 200, 신규 5편 본문, 허브 링크, 마카오 정비.

    python3 tools/v113_live_check.py

결과는 trippick_repo/v113_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v113_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "malta-valletta-gozo-blue-lagoon-3n4d-guide",
    "strasbourg-colmar-alsace-2n3d-guide",
    "poland-krakow-warsaw-auschwitz-3n4d-guide",
    "quebec-montreal-old-quebec-4n5d-guide",
    "karuizawa-shinkansen-outlet-1n2d-guide",
]
HUBS = ["rome", "paris", "amsterdam", "newyork", "tokyo"]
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
    check(code == 200 and len(urls) == 507 and len(set(urls)) == 507,
          f"sitemap {len(urls)} URL (기대 507, 중복 {len(urls)-len(set(urls))})")
    bad = []
    for u in urls:
        c, _ = get(u, tries=2)
        if c != 200:
            bad.append((u, c))
    check(not bad, f"전수 HTTP 200 (실패 {len(bad)} {bad[:3]})")

    print("[2] 신규 5편")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in xml, f"{s} 사이트맵 포함")

    print("[3] 홈·허브·가이드 목록")
    c, home = get(f"{SITE}/")
    check("가이드 454편" in home, "홈 ‘가이드 454편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("454편" in gidx, "/guides/ 454편 표기")
    hub_map = {"rome": NEW[0], "paris": NEW[1], "amsterdam": NEW[2], "newyork": NEW[3], "tokyo": NEW[4]}
    for hub, slug in hub_map.items():
        c, body = get(f"{SITE}/{hub}")
        check(c == 200 and slug in body, f"/{hub} 허브에 {slug[:26]}… 링크")

    print("[4] 마카오·홍콩 정비 라이브")
    c, hk = get(f"{SITE}/guides/hongkong-macau-3n4d-course")
    check("776홍콩달러" in hk and "516홍콩달러" in hk and "87,307원" in hk, "3박4일 776·516·87,307 반영")
    check("388홍콩달러" not in hk, "3박4일 옛 388 없음")
    c, ferry = get(f"{SITE}/guides/hongkong-macau-ferry-turbojet-cotai-guide")
    check("터보젯(주중 낮)" in ferry and "776달러" in ferry, "페리 표 주중 낮 병기")
    c, tips = get(f"{SITE}/guides/hongkong-macau-travel-tips-essentials-guide")
    check("194" in tips and "242" in tips and "160~190" not in tips, "꿀팁 페리 194·242 반영")
    c, cotai = get(f"{SITE}/guides/macau-cotai-strip-free-shuttle-gondola-guide")
    check("21" in cotai and "공항·타이파 승차 +8" in cotai, "코타이 택시 21·+8 반영")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["TD4", "4.65유로", "blcomino.com", "1.50유로"],
        NEW[1]: ["1시간 43분", "1.90유로", "상연이 열리지 않습니다"],
        NEW[2]: ["2시간 15분", "150즈워티", "visit.auschwitz.org"],
        NEW[3]: ["11.25달러", "14.975%", "12월 19일"],
        NEW[4]: ["6,130엔", "16,000엔", "1,350엔"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(not miss, f"{s[:30]} 라이브 문구 {len(keys)-len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v113_live_check] 실패 {len(fails)}건")
        raise SystemExit(1)
    print("[v113_live_check] PASS — 507 URL 전부 200 · 신규 5편·허브·마카오 정비 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
