#!/usr/bin/env python3
"""v84 렌더 검증 — 전수 제휴 세팅이 실제 화면에 뜨는지(라이브 4장 중심).

    python3 tools/v84_shots.py            # 로컬(deploy_site)
    python3 tools/v84_shots.py --live     # 라이브(https://trippick.pages.dev)

확인: HTTP 200 · 가로 넘침 0 · 깨진 이미지 0 · pageerror 0 · 사이드 상품 카드·본문 제휴 링크 수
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
OUT = Path("/workspace/trippick_repo/v84_shots")
OUT.mkdir(exist_ok=True)
live = "--live" in sys.argv
prefix = "live_" if live else ""

Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=LOCAL)


class Q(socketserver.TCPServer):
    allow_reuse_address = True


srv = Q(("127.0.0.1", 8190 if not live else 8191), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = LIVE if live else "http://127.0.0.1:8190"

PAGES = [
    ("g_takamatsu", "/guides/takamatsu-naoshima-art-island-course"),   # tours 0 → 2
    ("g_passport", "/guides/passport-application-guide"),              # tours 0 · ess 0 → 채움
    ("g_seoul2n3d", "/guides/seoul-yeouido-hannam-seongsu-2n3d-course"),  # 인라인 5 → 8
    ("g_taiwanlucky", "/guides/taiwan-lucky-land-5000-ntd-guide"),     # 인라인 6 → 9
    ("guides_index", "/guides/"),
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
        ctx = b.new_context(viewport={"width": w, "height": 900 if w > 500 else 844},
                            device_scale_factor=1)
        for name, path in PAGES:
            pg = ctx.new_page()
            errs: list[str] = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            resp = pg.goto(f"{BASE}{path}", wait_until="load", timeout=90000)
            pg.wait_for_timeout(1200)
            info = pg.evaluate(
                """() => (() => {
                    const art = document.querySelector('article.doc');
                    const aff = (art ? art.innerHTML : document.documentElement.innerHTML)
                        .match(/href="[^"]*(trip\\.com|klook|coupang|naver\\.me)[^"]*"/g) || [];
                    return {
                        scrollW: document.documentElement.scrollWidth,
                        clientW: document.documentElement.clientWidth,
                        broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).length,
                        sideProd: document.querySelectorAll('a.side-prod').length,
                        inline: aff.length,
                        sponsored: document.querySelectorAll('a[rel*="sponsored"]').length,
                        h1: (document.querySelector('h1')||{}).innerText || ''
                    };
                })()"""
            )
            shot = OUT / f"{prefix}{tag}_{name}.png"
            pg.screenshot(path=str(shot))
            report[f"{tag}_{name}"] = {
                "url": path,
                "http": resp.status if resp else None,
                "overflow": info["scrollW"] - info["clientW"],
                "broken": info["broken"],
                "sideProd": info["sideProd"],
                "inline": info["inline"],
                "sponsored": info["sponsored"],
                "h1": info["h1"][:60],
                "pageerrors": errs,
                "shot": str(shot),
            }
            pg.close()
        ctx.close()
    b.close()

print(json.dumps(report, ensure_ascii=False, indent=1))
(OUT / f"{prefix}report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1),
                                         encoding="utf-8")

bad = []
for k, v in report.items():
    if v.get("http") != 200:
        bad.append(f"{k} http {v.get('http')}")
    if v.get("overflow", 0) > 0:
        bad.append(f"{k} 가로 넘침 {v['overflow']}px")
    if v.get("broken", 0) > 0:
        bad.append(f"{k} 깨진 이미지 {v['broken']}")
    if v.get("pageerrors"):
        bad.append(f"{k} pageerror {v['pageerrors']}")
    if k.endswith("guides_index"):
        continue
    if v.get("sideProd", 0) < 2:
        bad.append(f"{k} 사이드 상품 카드 {v.get('sideProd')} (기대 2+)")
    if v.get("inline", 0) < 7:
        bad.append(f"{k} 본문 제휴 {v.get('inline')} (기대 7+)")
print()
print("실패 없음" if not bad else "실패:\n  - " + "\n  - ".join(bad))
sys.exit(1 if bad else 0)
