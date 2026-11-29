#!/usr/bin/env python3
"""v75 렌더 검증 — 홈(경량화 후) · 신규 가이드 5편 · /coupons · /guides/ · /stays, 1280·390.

    python3 tools/v75_shots.py            # 로컬(deploy_site)
    python3 tools/v75_shots.py --live     # 라이브(https://trippick.pages.dev)

확인: HTTP 200 · 가로 넘침 0 · 깨진 이미지 0 · pageerror 0 · 표·FAQ·제휴 링크 수
홈은 추가로: 지연 조각이 도착했는지(div.lz 0개) · 코스 탭 클릭 후 타임라인 렌더 · 비교표 펼치기 결과.
"""
from __future__ import annotations

import functools
import http.server
import json
import os
import socketserver
import sys
import threading
from pathlib import Path

_LIBS = [p for p in ("/workspace/.tools/chromelibs/root/usr/lib/x86_64-linux-gnu",
                     "/workspace/.tools/sysroot/usr/lib/x86_64-linux-gnu") if Path(p).is_dir()]
if _LIBS:
    _prev = os.environ.get("LD_LIBRARY_PATH")
    os.environ["LD_LIBRARY_PATH"] = ":".join(_LIBS + ([_prev] if _prev else []))

from playwright.sync_api import sync_playwright  # noqa: E402

LOCAL = "/workspace/trippick_repo/deploy_site"
LIVE = "https://trippick.pages.dev"
OUT = Path("/workspace/trippick_repo/v75_shots")
OUT.mkdir(exist_ok=True)
live = "--live" in sys.argv
prefix = "live_" if live else ""

Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=LOCAL)


class Q(socketserver.TCPServer):
    allow_reuse_address = True


srv = Q(("127.0.0.1", 8155 if not live else 8156), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = LIVE if live else "http://127.0.0.1:8155"

PAGES = [
    ("g_tokyo_illum", "/guides/tokyo-winter-illumination-yearend-guide"),
    ("g_hk_nye", "/guides/hongkong-christmas-newyear-fireworks-guide"),
    ("g_usj", "/guides/osaka-usj-winter-super-nintendo-guide"),
    ("g_cebu", "/guides/cebu-bohol-island-hopping-3n4d-budget"),
    ("g_danang", "/guides/danang-december-january-weather-guide"),
    ("coupons", "/coupons"),
    ("guides_index", "/guides/"),
    ("stays", "/stays"),
    ("home", "/"),
]


def _local(pa: str) -> str:
    path, _, frag = pa.partition("#")
    if path.endswith("/"):
        path = path.rstrip("/") + "/index.html"
    elif path != "/" and not path.endswith(".html"):
        path += ".html"
    return path + ("#" + frag if frag else "")


PAGES = [(n, pa if live else _local(pa)) for n, pa in PAGES]

report: dict = {}
with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
    for w, tag in ((1280, "pc"), (390, "mo")):
        ctx = b.new_context(viewport={"width": w, "height": 900 if w > 500 else 844}, device_scale_factor=1)
        for name, path in PAGES:
            pg = ctx.new_page()
            errs: list[str] = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            resp = pg.goto(f"{BASE}{path}", wait_until="load", timeout=90000)
            pg.wait_for_timeout(2600 if name == "home" else 900)
            info = pg.evaluate(
                """() => ({
                    scrollW: document.documentElement.scrollWidth,
                    clientW: document.documentElement.clientWidth,
                    broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).length,
                    imgs: document.images.length,
                    tables: document.querySelectorAll('table').length,
                    faq: document.querySelectorAll('details.fq').length,
                    sponsored: document.querySelectorAll('a[rel*="sponsored"]').length,
                    lazyLeft: document.querySelectorAll('[data-frag]').length,
                    h1: (document.querySelector('h1')||{}).innerText || ''
                })"""
            )
            shot = OUT / f"{prefix}{tag}_{name}.png"
            pg.screenshot(path=str(shot))
            entry = {
                "url": path,
                "http": resp.status if resp else None,
                "overflow": info["scrollW"] - info["clientW"],
                "broken": info["broken"],
                "imgs": info["imgs"],
                "tables": info["tables"],
                "faq": info["faq"],
                "sponsored": info["sponsored"],
                "h1": info["h1"],
                "pageerrors": errs,
                "shot": str(shot),
            }
            if name == "home":
                entry["lazy_left_after_load"] = info["lazyLeft"]
                if not live or True:
                    # 코스 탭 클릭 → 타임라인 렌더 확인
                    pg.click(".pick[data-course='tokyo']")
                    pg.wait_for_timeout(600)
                    entry["course_days"] = pg.eval_on_selector_all("#course-tokyo .day", "e=>e.length")
                    # 비교표 펼치기
                    pg.locator("section#osaka details.cmp summary").click()
                    pg.wait_for_timeout(700)
                    entry["cmp_rows"] = pg.eval_on_selector_all("section#osaka table.compare tbody tr", "e=>e.length")
                    pg.locator("section#osaka details.cmp").scroll_into_view_if_needed()
                    pg.wait_for_timeout(300)
                    pg.screenshot(path=str(OUT / f"{prefix}{tag}_home_cmp.png"))
                    # 맛집 탭
                    pg.click("[data-food-tab='bangkok']")
                    pg.wait_for_timeout(700)
                    entry["food_cards"] = pg.eval_on_selector_all("#fpanel-bangkok .food", "e=>e.length")
                    entry["pageerrors"] = errs
            report[f"{tag}_{name}"] = entry
            pg.close()
        ctx.close()

    if live:
        ctx = b.new_context(viewport={"width": 1280, "height": 800})
        pg = ctx.new_page()
        for sm in ("/sitemap.xml", "/sitemap-index.xml", "/sitemap-core.xml",
                   "/sitemap-hubs.xml", "/sitemap-guides.xml", "/robots.txt"):
            r = pg.goto(f"{LIVE}{sm}", wait_until="load", timeout=60000)
            body = r.text() if r else ""
            report[f"sitemap{sm}"] = {"http": r.status if r else None,
                                      "ct": r.headers.get("content-type") if r else None,
                                      "locs": body.count("<loc>")}
        # 홈 지연 조각 파일도 라이브에서 200 인지
        for f in ("tables.json", "courses.json", "foods.json", "gifts.json", "checklist.json"):
            r = pg.goto(f"{LIVE}/data/frags/{f}", wait_until="load", timeout=60000)
            report[f"frag_{f}"] = {"http": r.status if r else None,
                                   "ct": r.headers.get("content-type") if r else None}
        ctx.close()
    b.close()

print(json.dumps(report, ensure_ascii=False, indent=1))
(OUT / f"{prefix}report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

bad = []
for k, v in report.items():
    if "http" in v and v.get("http") not in (200,):
        bad.append(f"{k} http {v.get('http')}")
    if v.get("overflow", 0) > 0:
        bad.append(f"{k} 가로 넘침 {v['overflow']}px")
    if v.get("broken", 0) > 0:
        bad.append(f"{k} 깨진 이미지 {v['broken']}")
    if v.get("pageerrors"):
        bad.append(f"{k} pageerror {v['pageerrors']}")
    if k.endswith("_home") and v.get("course_days", 0) < 3:
        bad.append(f"{k} 코스 타임라인 미렌더")
    if k.endswith("_home") and v.get("cmp_rows", 0) < 3:
        bad.append(f"{k} 비교표 미렌더")
print()
print("실패 없음" if not bad else "실패:\n  - " + "\n  - ".join(bad))
sys.exit(1 if bad else 0)
