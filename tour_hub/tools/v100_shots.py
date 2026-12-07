#!/usr/bin/env python3
"""v100 스크린샷 — 로컬(deploy_site)·라이브를 PC 1280×800 · 모바일 390×844로 찍고
넘침·깨진 이미지·JS 오류·애드센스 슬롯·요약 복사 토스트를 확인한다.

    python3 tools/v100_shots.py            # 로컬
    python3 tools/v100_shots.py live       # 라이브

경로: trippick_repo/v100_shots/
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

_LIBS = [p for p in ("/workspace/.tools/chromelibs/root/usr/lib/x86_64-linux-gnu",
                     "/workspace/.tools/sysroot/usr/lib",
                     "/workspace/.tools/sysroot/usr/lib/x86_64-linux-gnu") if Path(p).is_dir()]
if _LIBS:
    os.environ["LD_LIBRARY_PATH"] = ":".join(_LIBS + ([os.environ["LD_LIBRARY_PATH"]] if os.environ.get("LD_LIBRARY_PATH") else []))

from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = Path("/workspace/trippick_repo")
OUT = ROOT / "v100_shots"
OUT.mkdir(exist_ok=True)
LIVE = "https://trippick.pages.dev"
LOCAL = (ROOT / "deploy_site").as_uri()

PAGES = [
    ("home", "/index.html"),
    ("sitemap", "/sitemap/index.html"),
    ("guides", "/guides/index.html"),
    ("hiroshima", "/guides/hiroshima-miyajima-2n3d-guide.html"),
    ("chengdu", "/guides/chengdu-3n4d-course-guide.html"),
    ("luangprabang", "/guides/luang-prabang-4n5d-guide.html"),
    ("weekend", "/guides/weekend-overseas-trip-guide.html"),
    ("jetlag", "/guides/jet-lag-adjustment-3day-plan-guide.html"),
]
MOBILE_EXTRA = ["sitemap", "hiroshima", "chengdu", "luangprabang", "weekend", "jetlag"]
GUIDES = ["hiroshima", "chengdu", "luangprabang", "weekend", "jetlag"]


def run() -> dict:
    live = len(sys.argv) > 1 and sys.argv[1] == "live"
    base = LIVE if live else LOCAL
    tag = "live" if live else "local"
    rep: dict = {}
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu",
                                   "--js-flags=--max-old-space-size=512"])
        for w, h, vp in ((1280, 800, "pc"), (390, 844, "mo")):
            ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1,
                                permissions=["clipboard-read", "clipboard-write"])
            pages = PAGES if vp == "pc" else [x for x in PAGES if x[0] in (["home", "guides"] + MOBILE_EXTRA)]
            for name, path in pages:
                pg = ctx.new_page()
                errs: list[str] = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                url = base + path
                pg.goto(url, wait_until="load", timeout=60000)
                pg.wait_for_timeout(1200)
                overflow = pg.evaluate(
                    """() => {
                      const de = document.documentElement;
                      const over = Math.max(0, de.scrollWidth - window.innerWidth);
                      return {over, w: de.scrollWidth, vw: window.innerWidth};
                    }"""
                )
                broken = pg.evaluate(
                    """() => Array.from(document.images).filter(i => i.complete && i.naturalWidth === 0).map(i => i.currentSrc || i.src)"""
                )
                ads = pg.evaluate(
                    """() => {
                      const s = document.querySelectorAll('ins.adsbygoogle');
                      return {n: s.length, h: Array.from(s).map(x => Math.round(x.getBoundingClientRect().height))};
                    }"""
                )
                shot_toast = ""
                if vp == "pc" and name in GUIDES:
                    mode = pg.evaluate(
                        """() => {
                          const b = document.querySelector('[data-kkc-copy]');
                          if (!b) return 'no-button';
                          b.scrollIntoView({block:'center'});
                          b.click();
                          return 'clicked';
                        }"""
                    )
                    pg.wait_for_timeout(500)
                    toast = pg.evaluate(
                        """() => {
                          const t = document.getElementById('tpToast');
                          return t ? {on: t.classList.contains('on'), text: t.textContent} : null;
                        }"""
                    )
                    clip = ""
                    try:
                        clip = pg.evaluate("() => navigator.clipboard.readText()")
                    except Exception:
                        clip = ""
                    shot_toast = (toast or {}).get("text", "")
                    rep[f"{vp}/{name}/copy"] = {"mode": mode, "toast": toast,
                                                  "clip_head": (clip or "")[:80]}
                fn = OUT / f"{tag}_{vp}_{name}.png"
                pg.screenshot(path=str(fn), full_page=(name in ("sitemap",)))
                rep[f"{vp}/{name}"] = {"overflow": overflow["over"], "broken": broken,
                                        "ads": ads, "errors": errs, "shot": str(fn.relative_to(ROOT))}
                pg.close()
            ctx.close()
        b.close()
    (OUT / f"{tag}_report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    bad = {k: v for k, v in rep.items() if v.get("overflow", 0) > 1 or v.get("broken") or v.get("errors")}
    print(json.dumps(rep, ensure_ascii=False, indent=1))
    print(f"[v100_shots] 넘침·깨진 이미지·JS 오류 {len(bad)}건")
    return rep


if __name__ == "__main__":
    run()
