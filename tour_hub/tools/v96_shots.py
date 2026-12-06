#!/usr/bin/env python3
"""v96 스크린샷 — 로컬(deploy_site)과 라이브를 PC 1280×800 · 모바일 390×844로 찍는다.

    python3 tools/v96_shots.py [local|live|both]

가로 넘침·깨진 이미지·pageerror 를 같이 세고, 경로는 trippick_repo/v96_shots/.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

_LIBS = [p for p in ("/workspace/.tools/chromelibs/root/usr/lib/x86_64-linux-gnu",
                     "/workspace/.tools/sysroot/usr/lib",
                     "/workspace/.tools/sysroot/usr/lib/x86_64-linux-gnu") if Path(p).is_dir()]
if _LIBS:
    os.environ["LD_LIBRARY_PATH"] = ":".join(_LIBS + ([os.environ["LD_LIBRARY_PATH"]] if os.environ.get("LD_LIBRARY_PATH") else []))

from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = Path("/workspace/trippick_repo")
SITE = ROOT / "deploy_site"
OUT = ROOT / "v96_shots"
OUT.mkdir(exist_ok=True)
LIVE = "https://trippick.pages.dev"

PAGES = [
    ("home", "/"),
    ("guides", "/guides/"),
    ("sunrise", "/guides/korea-newyear-sunrise-spots-guide"),
    ("puroland", "/guides/tokyo-sanrio-puroland-ticket-guide"),
    ("ferry", "/guides/busan-fukuoka-ferry-new-camellia-guide"),
    ("fujiq", "/guides/yamanashi-fujiq-highland-ticket-guide"),
]
MODES = sys.argv[1] if len(sys.argv) > 1 else "both"


def run(base: str, tag: str, rep: dict) -> None:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
        for w, h, vp in ((1280, 800, "pc"), (390, 844, "mo")):
            ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1)
            for name, path in PAGES:
                pg = ctx.new_page()
                errs: list[str] = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                url = base + path
                if base.startswith("http://127.") and path.startswith("/guides/") and not path.endswith("/"):
                    url += ".html"  # 로컬 정적 서버는 확장자 없는 주소를 못 찾는다
                r = pg.goto(url, wait_until="networkidle")
                ov = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                broken = pg.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0).length")
                pg.screenshot(path=str(OUT / f"v96_{tag}_{vp}_{name}.png"))
                if name in ("sunrise", "ferry"):
                    pg.screenshot(path=str(OUT / f"v96_{tag}_{vp}_{name}_full.png"), full_page=True)
                rep[f"{tag}_{vp}_{name}"] = {"status": r.status if r else None, "overflow": ov,
                                             "broken": broken, "errors": errs}
                print(f"{tag} {vp} {name:9s} {r.status if r else '-'} overflow={ov} broken={broken} err={len(errs)}")
                pg.close()
            ctx.close()
        b.close()


def main() -> int:
    rep: dict = {}
    if MODES in ("local", "both"):
        srv = subprocess.Popen([sys.executable, "-m", "http.server", "8766", "--directory", str(SITE)],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(2)
        try:
            run("http://127.0.0.1:8766", "local", rep)
        finally:
            srv.terminate()
            srv.wait(timeout=10)
    if MODES in ("live", "both"):
        run(LIVE, "live", rep)
    (OUT / "v96_shots.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    bad = [k for k, v in rep.items() if (v["overflow"] or 0) > 0 or v["broken"] or v["errors"] or v["status"] != 200]
    print("bad:", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
