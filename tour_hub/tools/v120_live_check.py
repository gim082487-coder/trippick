#!/usr/bin/env python3
"""v120 라이브 확인 — 사이트맵 542 URL 전수 200, 신규 5편 본문, link_boost 카드, 백로그 반영.

    python3 tools/v120_live_check.py

결과는 trippick_repo/v120_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v120_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide",
    "xiamen-gulangyu-2n3d-guide",
    "bhutan-6n7d-paro-thimphu-punakha-guide",
    "bora-bora-tahiti-5n7d-guide",
    "tanzania-serengeti-ngorongoro-6n8d-guide",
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
        if len(urls) == 542:
            break
        print(f"  … sitemap {len(urls)} URL (기대 542) — 30초 대기 ({i + 1}/20)")
        time.sleep(30)
    check(len(urls) == 542 and len(set(urls)) == 542,
          f"sitemap {len(urls)} URL (기대 542, 중복 {len(urls) - len(set(urls))})")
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
    check("489편" in home, "홈 ‘가이드 489편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("489편" in gidx, "/guides/ 489편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and NEW[0] in prep and NEW[4] in prep, "/prep 에 신규 가이드 링크")

    print("[5] 신규 5편 수치·정정 라이브")
    checks = {
        NEW[0]: ["114.22원", "186볼리비아노", "SIGEMIG", "4,061m", "2,311,397"],
        NEW[1]: ["3시간 25분", "35위안", "2028년 12월 31일", "샹안", "199.72원"],
        NEW[2]: ["1박 100달러", "1,000눌트룸", "2029년 12월 31일", "5% GST", "1,864,600원"],
        NEW[3]: ["18,946 XPF", "925달러", "16.595%", "10시간 40분", "12,058원"],
        NEW[4]: ["82.60달러", "295달러", "44달러", "GN 256/2026", "0.4888원"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(not miss, f"{s[:34]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "overseas-trip-budget-tiers-guide": ["이 주제 더 보기", NEW[0], NEW[2], NEW[3]],
        "passport-six-month-validity-country-guide": ["이 주제 더 보기", NEW[2], NEW[4]],
        "maldives-resort-transfer-budget": ["이 주제 더 보기", NEW[3], NEW[4]],
        "kenya-masai-mara-safari-6n8d-guide": ["이 주제 더 보기", NEW[4], NEW[0]],
        "china-visa-free-alipay-wechat-pay-guide": ["이 주제 더 보기", NEW[1]],
        "nepal-6n8d-kathmandu-pokhara-annapurna-guide": ["이 주제 더 보기", NEW[2]],
        "cape-town-south-africa-5n7d-table-mountain-guide": ["이 주제 더 보기", NEW[4], NEW[0]],
        "hawaii-oahu-5n7d-course": ["이 주제 더 보기", NEW[3]],
        "morocco-marrakech-fes-sahara-6n8d-guide": ["이 주제 더 보기", NEW[4]],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src} → 신규 링크 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[7] 백로그 라이브")
    c, bali = get(f"{SITE}/guides/bali-nusa-penida-east-west-tour-guide")
    check(c == 200 and "0.0736" in bali and "2,944원" in bali, "발리 누사페니다 0.0736·2,944원 라이브")
    c, balid = get(f"{SITE}/guides/bali-driver-nusa-penida-guide")
    check(c == 200 and "0.0736" in balid and "4만 480" in balid, "발리 기사 0.0736·4만 480원 라이브")
    c, shz = get(f"{SITE}/guides/shizuoka-fuji-view-2n3d-guide")
    check(c == 200 and "트립픽 고정 환산 기준" in shz, "시즈오카 838원 기준 표기 라이브")
    c, aom = get(f"{SITE}/guides/aomori-oirase-gorge-sukayu-onsen-guide")
    check(c == 200 and "트립픽 고정 환산 기준" in aom, "아오모리 838원 기준 표기 라이브")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v120_live_check] 실패 {len(fails)}건")
        raise SystemExit(1)
    print("[v120_live_check] PASS — 542 URL 전부 200 · 사이트맵 헤더 정상 · 신규 5편·link_boost·백로그 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
