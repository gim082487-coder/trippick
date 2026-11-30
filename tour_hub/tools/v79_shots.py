#!/usr/bin/env python3
"""v79 렌더 검증 — 신규 가이드 8편 · 홍콩 2편 · /guides/ · /stays#seoul · 홈(tripcom 지연 조각), 1280·390.

    python3 tools/v79_shots.py            # 로컬(deploy_site)
    python3 tools/v79_shots.py --live     # 라이브(https://trippick.pages.dev)

확인: HTTP 200 · 가로 넘침 0 · 깨진 이미지 0 · pageerror 0 · 표·FAQ·제휴 링크 수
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
OUT = Path("/workspace/trippick_repo/v79_shots")
OUT.mkdir(exist_ok=True)
live = "--live" in sys.argv
prefix = "live_" if live else ""

Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=LOCAL)


class Q(socketserver.TCPServer):
    allow_reuse_address = True


srv = Q(("127.0.0.1", 8180 if not live else 8181), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = LIVE if live else "http://127.0.0.1:8180"

PAGES = [
    ("g_incheon", "/guides/incheon-airport-fast-track-t1-t2-guide"),
    ("g_shinkansen", "/guides/japan-shinkansen-smart-ex-luggage-guide"),
    ("g_grab", "/guides/vietnam-grab-payment-card-scam-guide"),
    ("g_taiwan", "/guides/taiwan-lucky-land-5000-ntd-guide"),
    ("g_seoul", "/guides/seoul-yeouido-hannam-seongsu-2n3d-course"),
    ("g_kumamoto", "/guides/kumamoto-aso-mount-kurokawa-onsen-course"),
    ("g_naoshima", "/guides/takamatsu-naoshima-art-island-course"),
    ("g_dcc", "/guides/korea-tax-free-overseas-card-dcc-guide"),
    ("g_hk_octopus", "/guides/hongkong-octopus-ael-guide"),
    ("g_hk_macau", "/guides/hongkong-macau-3n4d-course"),
    ("guides_index", "/guides/"),
    ("stays_seoul", "/stays#seoul"),
    ("home", "/"),
    ("home_tripcom", "/#tripcom"),
]


def _local(pa: str) -> str:
    path, _, frag = pa.partition("#")
    if path.endswith("/"):
        path = path.rstrip("/") + "/index.html"
    elif path != "/" and not path.endswith(".html"):
        path += ".html"
    return path + ("#" + frag if frag else "")


PAGES = [(n, pa if live else _local(pa)) for n, pa in PAGES]

NEW_NAMES = {"g_incheon", "g_shinkansen", "g_grab", "g_taiwan",
              "g_seoul", "g_kumamoto", "g_naoshima", "g_dcc"}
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
            pg.wait_for_timeout(3600 if name == "home" else 1200)
            info = pg.evaluate(
                """() => ({
                    scrollW: document.documentElement.scrollWidth,
                    clientW: document.documentElement.clientWidth,
                    broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).length,
                    imgs: document.images.length,
                    tables: document.querySelectorAll('table').length,
                    faq: document.querySelectorAll('details.fq').length,
                    sponsored: document.querySelectorAll('a[rel*="sponsored"]').length,
                    cards: document.querySelectorAll('article.pcard').length,
                    tcAct: document.querySelectorAll('a.tc-act').length,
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
                "cards": info["cards"],
                "h1": info["h1"][:60],
                "pageerrors": errs,
                "shot": str(shot),
            }
            if name == "home":
                entry["cards"] = info["cards"]
            entry["tcAct"] = info["tcAct"]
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
        ctx.close()
    b.close()

print(json.dumps(report, ensure_ascii=False, indent=1))
(OUT / f"{prefix}report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

bad = []
for k, v in report.items():
    if k.endswith("home_tripcom") and v.get("tcAct", 0) < 80:
        bad.append(f"{k} 지연 조각 tc-act {v['tcAct']}장 (기대 80+ — tripcom.json 로드 실패 의심)")
    if "http" in v and v.get("http") != 200:
        bad.append(f"{k} http {v.get('http')}")
    if v.get("overflow", 0) > 0:
        bad.append(f"{k} 가로 넘침 {v['overflow']}px")
    if v.get("broken", 0) > 0:
        bad.append(f"{k} 깨진 이미지 {v['broken']}")
    if v.get("pageerrors"):
        bad.append(f"{k} pageerror {v['pageerrors']}")
    if any(k.endswith("_" + n) for n in NEW_NAMES):
        if v.get("faq", 0) != 5:
            bad.append(f"{k} FAQ {v.get('faq')} (기대 5)")
        if v.get("tables", 0) < 10:
            bad.append(f"{k} 표 {v.get('tables')} (기대 10+)")
print()
print("실패 없음" if not bad else "실패:\n  - " + "\n  - ".join(bad))
sys.exit(1 if bad else 0)
