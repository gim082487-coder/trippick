#!/usr/bin/env python3
"""v94 라이브 스크린샷 — PC 1440×900 · 모바일 375×844 (`/`, `/kyoto`, `/guides/`).

    python3 tools/v94_shots.py

가로 넘침·깨진 이미지·pageerror 도 같이 센다.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

_LIBS = [p for p in ("/workspace/.tools/chromelibs/root/usr/lib/x86_64-linux-gnu",
                     "/workspace/.tools/sysroot/usr/lib",
                     "/workspace/.tools/sysroot/usr/lib/x86_64-linux-gnu") if Path(p).is_dir()]
if _LIBS:
    os.environ["LD_LIBRARY_PATH"] = ":".join(_LIBS + ([os.environ["LD_LIBRARY_PATH"]] if os.environ.get("LD_LIBRARY_PATH") else []))

from playwright.sync_api import sync_playwright  # noqa: E402

BASE = "https://trippick.pages.dev"
OUT = Path("/workspace/trippick_repo/v94_shots")
OUT.mkdir(exist_ok=True)

PAGES = [("home", "/"), ("kyoto", "/kyoto"), ("guides", "/guides/")]

rep: dict = {}
with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
    for w, h, tag in ((1440, 900, "pc"), (375, 844, "mo")):
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1)
        for name, path in PAGES:
            pg = ctx.new_page()
            errs: list[str] = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            r = pg.goto(BASE + path, wait_until="networkidle")
            ov = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            broken = pg.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0).length")
            pg.screenshot(path=str(OUT / f"v94_{tag}_{name}.png"))
            if name == "kyoto":
                pg.screenshot(path=str(OUT / f"v94_{tag}_{name}_full.png"), full_page=True)
            if name == "home":
                fold = pg.evaluate("""() => {
                  const q = s => { const el = document.querySelector(s); if (!el) return null;
                    const r = el.getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom)]; };
                  return {fold: innerHeight, cta: q('.hero-cta'), search: q('#searchForm'),
                          intent: q('.intent'), hub: q('.hub-strip')};
                }""")
                rep[f"{tag}_fold"] = fold
            rep[f"{tag}_{name}"] = {"status": r.status, "overflow": ov, "broken": broken, "errors": errs}
            print(f"{tag} {name:7s} {r.status} overflow={ov} broken={broken} err={len(errs)} → v94_{tag}_{name}.png")
            pg.close()
        ctx.close()
    b.close()

(OUT / "v94_shots.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(rep.get("mo_fold", {}), ensure_ascii=False))
