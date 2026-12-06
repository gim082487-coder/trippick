#!/usr/bin/env python3
"""v97 스크린샷 — 라이브를 PC 1280×800 · 모바일 390×844로 찍고 넘침·깨진 이미지·JS 오류를 센다.

    python3 tools/v97_shots.py

경로: trippick_repo/v97_shots/
"""
from __future__ import annotations

import os
from pathlib import Path

_LIBS = [p for p in ("/workspace/.tools/chromelibs/root/usr/lib/x86_64-linux-gnu",
                     "/workspace/.tools/sysroot/usr/lib",
                     "/workspace/.tools/sysroot/usr/lib/x86_64-linux-gnu") if Path(p).is_dir()]
if _LIBS:
    os.environ["LD_LIBRARY_PATH"] = ":".join(_LIBS + ([os.environ["LD_LIBRARY_PATH"]] if os.environ.get("LD_LIBRARY_PATH") else []))

from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = Path("/workspace/trippick_repo")
OUT = ROOT / "v97_shots"
OUT.mkdir(exist_ok=True)
LIVE = "https://trippick.pages.dev"

GUIDES = [
    ("dazaifu", "/guides/fukuoka-dazaifu-yanagawa-nishitetsu-pass-guide"),
    ("marble", "/guides/danang-marble-mountains-hoian-basket-boat-guide"),
    ("versailles", "/guides/paris-versailles-palace-ticket-rer-c-guide"),
    ("vinwonders", "/guides/nhatrang-vinwonders-cable-car-ticket-guide"),
    ("udo", "/guides/jeju-udo-ferry-electric-car-rental-guide"),
    ("oslob", "/guides/cebu-oslob-whaleshark-kawasan-canyoneering-guide"),
    ("guam", "/guides/guam-dolphin-watching-underwater-world-guide"),
    ("tokashiki", "/guides/okinawa-kerama-snorkeling-ferry-tokashiki-guide"),
    ("inthanon", "/guides/chiangmai-doi-inthanon-national-park-tour-guide"),
    ("sentosa", "/guides/singapore-sentosa-skyline-luge-cable-car-guide"),
]
HEAD = [("home", "/"), ("guides", "/guides/")]
MOBILE_EXTRA = ["dazaifu", "oslob", "sentosa"]


def run() -> dict:
    rep: dict = {}
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
        for w, h, vp in ((1280, 800, "pc"), (390, 844, "mo")):
            ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1)
            pages = HEAD + GUIDES if vp == "pc" else HEAD + [g for g in GUIDES if g[0] in MOBILE_EXTRA]
            for name, path in pages:
                pg = ctx.new_page()
                errs: list[str] = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                r = pg.goto(LIVE + path, wait_until="networkidle")
                ov = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                broken = pg.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0).length")
                pg.screenshot(path=str(OUT / f"v97_live_{vp}_{name}.png"))
                if name in ("dazaifu", "paris", "oslob", "sentosa", "guides"):
                    pg.screenshot(path=str(OUT / f"v97_live_{vp}_{name}_full.png"), full_page=True)
                rep[f"{vp}_{name}"] = {"status": r.status if r else None, "overflow": ov,
                                       "broken": broken, "errors": errs}
                print(f"{vp} {name:10s} {r.status if r else '-'} overflow={ov} broken={broken} err={len(errs)}")
                pg.close()
            ctx.close()
        b.close()
    return rep


if __name__ == "__main__":
    report = run()
    (OUT / "report.json").write_text(__import__("json").dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    bad = [k for k, v in report.items() if v["status"] != 200 or v["overflow"] or v["broken"] or v["errors"]]
    print("BAD", bad)
