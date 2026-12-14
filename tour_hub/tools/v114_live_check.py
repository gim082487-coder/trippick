#!/usr/bin/env python3
"""v114 라이브 확인 — 사이트맵 512 URL 전수 200, 신규 5편 본문, 허브 링크, 런던 정비, 홈 기준일.

    python3 tools/v114_live_check.py

결과는 trippick_repo/v114_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v114_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "tokyo-harry-potter-studio-booking-guide",
    "shizuoka-fuji-view-2n3d-guide",
    "hallstatt-salzkammergut-daytrip-guide",
    "aomori-oirase-gorge-sukayu-onsen-guide",
    "barcelona-sagrada-familia-tickets-towers-guide",
]
HUBS = {"tokyo": NEW[0], "switzerland": NEW[2], "sapporo": NEW[3], "barcelona": NEW[4]}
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
    check(code == 200 and len(urls) == 512 and len(set(urls)) == 512,
          f"sitemap {len(urls)} URL (기대 512, 중복 {len(urls)-len(set(urls))})")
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
    check("가이드 459편" in home, "홈 ‘가이드 459편’ 표기")
    check("2026년 12월 기준 · 실제 판매 중인 투어·티켓 상품" in home, "홈 히어로 2026년 12월 기준")
    check("2026.11.21 기준" not in home, "홈 옛 2026.11.21 기준 없음")
    c, gidx = get(f"{SITE}/guides/")
    check("459편" in gidx, "/guides/ 459편 표기")
    for hub, slug in HUBS.items():
        c, body = get(f"{SITE}/{hub}")
        check(c == 200 and slug in body, f"/{hub} 허브에 {slug[:26]}… 링크")

    print("[4] 런던 정비 라이브")
    c, tr = get(f"{SITE}/guides/london-transport-heathrow-guide")
    check("£5.90이 두 번 나오는 이유" in tr and "1,715.27" in tr, "히드로 £5.90 구분 설명·환율 1,715.27")
    check("1,760.56" not in tr, "히드로 옛 환율 없음")
    c, oy = get(f"{SITE}/guides/london-oyster-vs-contactless-card-guide")
    check("3.90파운드" in oy and "5.90파운드" in oy and "4.30파운드" not in oy, "오이스터 존 요금 TfL 2026 반영")
    check("1,730.10" not in oy, "오이스터 옛 환율 없음")
    c, hp = get(f"{SITE}/guides/london-harry-potter-studio-booking-guide")
    check("현장·당일 판매는 없습니다" in hp and "1,727.12" not in hp, "해리포터 현장 판매 없음·환율 통일")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["6,600~7,300엔", "1,280엔", "1,480엔", "현장 매표소도 있지만"],
        NEW[1]: ["1,200엔", "6,500엔", "12월 1일~21일", "4,570" ],
        NEW[2]: ["49.00유로", "12월 19일", "14:50", "4.00유로"],
        NEW[3]: ["미즈우미호", "1,500엔", "2,500엔", "주 5회"],
        NEW[4]: ["36.00유로", "나티비다드", "온라인에서만", "19개"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        if s == NEW[1]:
            # 4,570 은 남아 있으면 안 되는 옛 가격이라 반대로 검사한다
            ok = all(k in body for k in keys[:3]) and "4,570" not in body
            check(ok, f"{s[:30]} 라이브 문구 3/3 · 옛 4,570 없음")
            continue
        miss = [k for k in keys if k not in body]
        check(not miss, f"{s[:30]} 라이브 문구 {len(keys)-len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v114_live_check] 실패 {len(fails)}건")
        raise SystemExit(1)
    print("[v114_live_check] PASS — 512 URL 전부 200 · 신규 5편·허브·런던 정비·홈 기준일 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
