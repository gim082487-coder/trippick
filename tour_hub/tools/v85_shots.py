#!/usr/bin/env python3
"""v85 렌더 검증 — 구매 전환(CRO) 레이어가 실제 화면에서 어떻게 보이는지.

    python3 tools/v85_shots.py            # 로컬(deploy_site)
    python3 tools/v85_shots.py --live     # 라이브(https://trippick.pages.dev)

확인: HTTP 200 · 가로 넘침 0 · 깨진 이미지 0 · pageerror 0
     · 퀵딜 카드 수 · 하단 바 표시(스크롤 후) · 제휴 링크 수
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
OUT = Path("/workspace/trippick_repo/v85_shots")
OUT.mkdir(exist_ok=True)
live = "--live" in sys.argv
prefix = "live_" if live else ""

Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=LOCAL)


class Q(socketserver.TCPServer):
    allow_reuse_address = True


srv = Q(("127.0.0.1", 8193 if not live else 8194), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = LIVE if live else "http://127.0.0.1:8193"

PAGES = [
    ("g_osaka3n4d", "/guides/osaka-kyoto-3n4d"),          # 5% 할인 투어 + FAQ
    ("g_adapter", "/guides/travel-adapter-voltage-world-guide"),  # 쿠팡 54% · 목적지 없음
    ("g_takamatsu", "/guides/takamatsu-naoshima-art-island-course"),
    ("g_passport", "/guides/passport-application-guide"),
    ("g_seoul", "/guides/seoul-yeouido-hannam-seongsu-2n3d-course"),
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
            pg.wait_for_timeout(900)
            top = pg.evaluate(
                """() => (() => {
                    const g = document.querySelector('.gqd');
                    const qd = document.querySelectorAll('.gqd a.qd').length;
                    const box = document.querySelector('.gdb');
                    return {
                        scrollW: document.documentElement.scrollWidth,
                        clientW: document.documentElement.clientWidth,
                        broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).length,
                        qd: qd,
                        gqdTop: g ? Math.round(g.getBoundingClientRect().top + window.scrollY) : null,
                        gdb: !!box,
                        sponsored: document.querySelectorAll('a[rel*="sponsored"]').length,
                        barHidden: (document.getElementById('gqbar') || {}).hidden,
                        h1: (document.querySelector('h1') || {}).innerText || ''
                    };
                })()"""
            )
            shot_top = OUT / f"{prefix}{tag}_{name}_top.png"
            pg.screenshot(path=str(shot_top))
            # 스크롤 후 = 모바일 하단 바가 뜨는 상태
            pg.evaluate("window.scrollTo(0, 900)")
            pg.wait_for_timeout(600)
            after = pg.evaluate(
                """() => (() => {
                    const bar = document.getElementById('gqbar');
                    const r = bar ? bar.getBoundingClientRect() : null;
                    const cs = getComputedStyle(document.body);
                    return {
                        scrollW: document.documentElement.scrollWidth,
                        clientW: document.documentElement.clientWidth,
                        barHidden: bar ? bar.hidden : null,
                        barH: r ? Math.round(r.height) : null,
                        barDisplay: bar ? getComputedStyle(bar).display : null,
                        bodyPadB: cs.paddingBottom
                    };
                })()"""
            )
            shot_scroll = OUT / f"{prefix}{tag}_{name}_scroll.png"
            pg.screenshot(path=str(shot_scroll))
            report[f"{tag}_{name}"] = {
                "url": path,
                "http": resp.status if resp else None,
                "overflow_top": top["scrollW"] - top["clientW"],
                "overflow_scroll": after["scrollW"] - after["clientW"],
                "broken": top["broken"],
                "qd": top["qd"],
                "gqd_top_px": top["gqdTop"],
                "gdb": top["gdb"],
                "barHidden_top": top["barHidden"],
                "barHidden_scroll": after["barHidden"],
                "barH": after["barH"],
                "barDisplay": after["barDisplay"],
                "bodyPadB": after["bodyPadB"],
                "sponsored": top["sponsored"],
                "pageerrors": errs,
                "shots": [str(shot_top), str(shot_scroll)],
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
    if v.get("overflow_top", 0) > 0 or v.get("overflow_scroll", 0) > 0:
        bad.append(f"{k} 가로 넘침 top {v['overflow_top']} / scroll {v['overflow_scroll']}")
    if v.get("broken", 0) > 0:
        bad.append(f"{k} 깨진 이미지 {v['broken']}")
    if v.get("pageerrors"):
        bad.append(f"{k} pageerror {v['pageerrors']}")
    if (v.get("qd") or 0) < 2:
        bad.append(f"{k} 퀵딜 카드 {v.get('qd')} (기대 2+)")
    if not v.get("gdb"):
        bad.append(f"{k} 하단 딜박스 없음")
    if k.startswith("mo_"):
        if v.get("barDisplay") in (None, "none"):
            bad.append(f"{k} 모바일 하단 바 display {v.get('barDisplay')}")
        elif v.get("barHidden_scroll"):
            bad.append(f"{k} 스크롤 후에도 하단 바 숨김")
        elif v.get("barH") and v["barH"] > 72:
            bad.append(f"{k} 하단 바 높이 {v['barH']}px (기대 72 이하)")
    else:
        if v.get("barDisplay") not in (None, "none"):
            bad.append(f"{k} 데스크톱에 하단 바 표시됨({v.get('barDisplay')})")
print()
print("실패 없음" if not bad else "실패:\n  - " + "\n  - ".join(bad))
sys.exit(1 if bad else 0)
