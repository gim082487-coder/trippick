#!/usr/bin/env python3
"""v103 스크린샷 — 로컬(deploy_site)·라이브를 PC 1280×800 · 모바일 390×844로 찍고
넘침·깨진 이미지·JS 오류·애드센스 슬롯(DOM 3개·예약 높이)을 센다.

    python3 tools/v104_shots.py            # 로컬
    python3 tools/v104_shots.py live       # 라이브

경로: trippick_repo/v104_shots/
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
OUT = ROOT / "v104_shots"
OUT.mkdir(exist_ok=True)
LIVE = "https://trippick.pages.dev"
LOCAL = (ROOT / "deploy_site").as_uri()

PAGES = [
    ("home", "/index.html"),
    ("guides", "/guides/index.html"),
    ("exchange", "/exchange.html"),
    ("baggage", "/baggage.html"),
    ("checklist", "/checklist.html"),
    ("coupons", "/coupons.html"),
    ("stays", "/stays.html"),
    ("vancouver", "/guides/vancouver-victoria-4n5d-course-guide.html"),
    ("meal", "/guides/airline-special-meal-request-guide.html"),
    ("johor", "/guides/singapore-johor-bahru-1n2d-guide.html"),
    ("seollal", "/guides/seollal-2027-overseas-trip-guide.html"),
    ("overnight", "/guides/incheon-airport-overnight-sleep-shower-guide.html"),
    ("harbin", "/guides/harbin-ice-festival-3n4d-guide.html"),
    ("shanghai", "/guides/shanghai-2n3d-3n4d-course.html"),
    ("busan", "/busan.html"),
    ("prep", "/prep.html"),
]
MOBILE_EXTRA = ["vancouver", "meal", "johor", "seollal", "overnight", "exchange", "checklist", "stays"]


def run() -> dict:
    live = len(sys.argv) > 1 and sys.argv[1] == "live"
    base = LIVE if live else LOCAL
    tag = "live" if live else "local"
    rep: dict = {}
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu",
                                   "--js-flags=--max-old-space-size=512"])
        for w, h, vp in ((1280, 800, "pc"), (390, 844, "mo")):
            ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1)
            pages = PAGES if vp == "pc" else [x for x in PAGES if x[0] in (["home", "guides", "prep"] + MOBILE_EXTRA)]
            for name, path in pages:
                pg = ctx.new_page()
                errs: list[str] = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                url = base + path
                r = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                try:
                    pg.wait_for_load_state("networkidle", timeout=15000)
                except Exception:
                    pass
                pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                pg.wait_for_timeout(1200)
                pg.evaluate("window.scrollTo(0, 0)")
                pg.wait_for_timeout(400)
                # 미충전 광고 자리 접기(4초)까지 반영된 최종 화면을 찍는다
                pg.wait_for_timeout(3200)
                ov = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                href = pg.evaluate("location.href")
                n_img = pg.evaluate("document.images.length")
                broken_list = pg.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&!i.closest('.cont-bar,.cont-in,.cont-row')).map(i=>i.currentSrc||i.src)")
                broken = len(broken_list)
                info = pg.evaluate("""() => {
                  const ins=[...document.querySelectorAll('ins.adsbygoogle[data-ad-slot]')];
                  const slots=ins.map(i=>i.getAttribute('data-ad-slot'));
                  const boxes=ins.map(i=>{const r=i.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height)];});
                  const hosts=ins.map(i=>{const a=i.closest('.adslot'); const r=a?a.getBoundingClientRect():null; return r?Math.round(r.height):0;});
                  return {slots, boxes, hosts};
                }""")
                pg.screenshot(path=str(OUT / f"v104_{tag}_{vp}_{name}.png"))
                if name in ("vancouver", "overnight"):
                    try:
                        pg.screenshot(path=str(OUT / f"v104_{tag}_{vp}_{name}_full.png"), full_page=True, timeout=60000)
                    except Exception as e:
                        print(f"  ! full-page 실패 {vp}_{name}: {e}")
                rep[f"{vp}_{name}"] = {"status": r.status if r else None, "overflow": ov,
                                       "broken": broken, "broken_src": broken_list[:4], "href": href, "n_img": n_img, "errors": errs, **info}
                pg.close()
            ctx.close()
        b.close()
    (OUT / f"v104_{tag}_report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for k, v in rep.items():
        print(f"{k:16s} status={v['status']} overflow={v['overflow']} broken={v['broken']} "
              f"errors={len(v['errors'])} slots={v['slots']} hostH={v['hosts']}")
    return rep


if __name__ == "__main__":
    run()
