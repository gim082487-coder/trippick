#!/usr/bin/env python3
"""v121 라이브 확인 — 사이트맵 547 URL 전수 200, 신규 5편, link_boost 카드, 상하이 백로그 반영.

    python3 tools/v121_live_check.py

결과는 trippick_repo/v121_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v121_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "oman-muscat-wahiba-nizwa-3n4d-guide",
    "indonesia-java-yogyakarta-borobudur-3n4d-guide",
    "seattle-3n4d-rainier-course-budget",
    "baltic-riga-vilnius-tallinn-4n5d-guide",
    "ecuador-galapagos-quito-6n8d-guide",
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


def head(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return {k.lower(): v for k, v in r.headers.items()}


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def main() -> int:
    print("[1] 사이트맵 반영 대기·전수")
    urls: list[str] = []
    for i in range(20):
        code, xml = get(f"{SITE}/sitemap.xml")
        urls = re.findall(r"<loc>([^<]+)</loc>", xml)
        if len(urls) == 547:
            break
        print(f"  … sitemap {len(urls)} URL (기대 547) — 30초 대기 ({i + 1}/20)")
        time.sleep(30)
    check(len(urls) == 547 and len(set(urls)) == 547,
          f"sitemap {len(urls)} URL (기대 547, 중복 {len(urls) - len(set(urls))})")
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
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("494편" in home, "홈 ‘가이드 494편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("494편" in gidx, "/guides/ 494편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and NEW[0] in prep and NEW[4] in prep, "/prep 에 신규 가이드 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["무비자 14일", "3,490원", "8리얄", "와히바", "3,914,050", "1리얄"],
        NEW[1]: ["500,000루피아", "455,000루피아", "400,000루피아", "20,000루피아", "1,295,904"],
        NEW[2]: ["40.62달러", "139달러", "11.35달러", "30달러", "4,560,791"],
        NEW[3]: ["14.90~22유로", "12유로", "48유로", "3,120,501", "EES"],
        NEW[4]: ["무비자 90일", "200달러", "20달러", "1,275달러", "10,903,258"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(not miss, f"{s[:34]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "doha-stopover-1n2d-qatar-guide": ["이 주제 더 보기", NEW[0]],
        "singapore-3n4d-course-budget": ["이 주제 더 보기", NEW[1]],
        "la-las-vegas-grand-canyon-course": ["이 주제 더 보기", NEW[2]],
        "helsinki-tallinn-ferry-2n3d-guide": ["이 주제 더 보기", NEW[3]],
        "cancun-all-inclusive-isla-mujeres-5n7d-guide": ["이 주제 더 보기", NEW[4]],
        "new-york-4n5d-course-budget": ["이 주제 더 보기", "canada-eta-application-guide"],
        "paris-london-5n7d": ["이 주제 더 보기", "germany-munich-neuschwanstein-romantic-road-guide"],
        "prague-3n4d-course-budget-guide": ["이 주제 더 보기", NEW[3]],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src} → 신규 링크 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[7] 상하이 백로그 라이브")
    c, hub = get(f"{SITE}/shanghai")
    check(c == 200 and "2028년 12월 31일" in hub and "2026년 12월 31일" not in hub,
          "/shanghai 허브 2028-12-31 · 옛 날짜 0")
    c, sh = get(f"{SITE}/guides/shanghai-2n3d-3n4d-course")
    check(c == 200 and "199.72원" in sh and "734,812" in sh and "200.97" not in sh,
          "상하이 가이드 199.72원·734,812원")
    check(c == 200 and "실물 상하이 교통카드를 태그하면 40위안" in sh and "50위안 정가" in sh,
          "상하이 가이드 자기부상 할인 조건")
    c, cv = get(f"{SITE}/guides/china-visa-free-alipay-wechat-pay-guide")
    check(c == 200 and "199.72원" in cv and "19,972원" in cv and "201.3288" not in cv,
          "중국 무비자 가이드 199.72원·19,972원")
    check(c == 200 and "자기부상(상하이 교통카드 태그)" in cv and "자기부상(해외 카드·QR 태그)" in cv,
          "중국 무비자 가이드 자기부상 40/50위안 행")
    c, hz = get(f"{SITE}/guides/hangzhou-2n3d-westlake-highspeed-rail-guide")
    check(c == 200 and "199.72원" in hz and "11,384~17,376원" in hz and "201.57" not in hz,
          "항저우 가이드 199.72원 재계산")
    c, bj = get(f"{SITE}/guides/beijing-3n4d-course")
    check(c == 200 and "2028-12-31" in bj or "2028년 12월 31일" in bj, "베이징 가이드 2028-12-31 표기")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v121_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v121_live_check] PASS — 547 URL 전부 200 · 사이트맵 헤더 정상 · 신규 5편·link_boost·상하이 백로그 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
