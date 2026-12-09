#!/usr/bin/env python3
"""v105 — 라이브 신규 가이드 5편 스크린샷(1280×800 / 390×844) + 넘침·깨진 이미지·오류 확인."""
import os
import json
from pathlib import Path

os.environ.setdefault("LD_LIBRARY_PATH",
                      "/workspace/.tools/chromelibs/root/usr/lib/x86_64-linux-gnu:"
                      "/workspace/.tools/chromelibs/root/lib/x86_64-linux-gnu")
from playwright.sync_api import sync_playwright  # noqa: E402

OUT = Path("/workspace/trippick_repo/v106_shots")
SLUGS = [
    "cancun-all-inclusive-isla-mujeres-5n7d-guide",
    "morocco-marrakech-fes-sahara-6n8d-guide",
    "peru-lima-cusco-machu-picchu-5n7d-guide",
    "india-golden-triangle-delhi-agra-jaipur-5n7d-guide",
    "jordan-amman-petra-wadi-rum-5n7d-guide",
]
report = []
fails = []


def main():
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, h, tag in ((1280, 800, "pc"), (390, 844, "mo")):
            ctx = b.new_context(viewport={"width": w, "height": h},
                                device_scale_factor=1, is_mobile=(w == 390), has_touch=(w == 390))
            for slug in SLUGS:
                page = ctx.new_page()
                errs = []
                page.on("pageerror", lambda e: errs.append(str(e)))
                resp = page.goto(f"https://trippick.pages.dev/guides/{slug}", wait_until="load")
                page.wait_for_timeout(900)
                m = page.evaluate("""() => {
                    const de = document.documentElement;
                    const imgs = [...document.images];
                    return {sw: de.scrollWidth, cw: de.clientWidth,
                            fq: document.querySelectorAll('details.fq').length,
                            broken: imgs.filter(i => i.complete && i.naturalWidth === 0).length,
                            ins: document.querySelectorAll('ins.adsbygoogle').length,
                            h1: (document.querySelector('h1') || {}).textContent || ''};
                }""")
                status = resp.status if resp else 0
                ok = status == 200 and m["sw"] <= m["cw"] + 1 and not errs and m["fq"] == 5 and m["broken"] == 0
                line = (f"{'ok  ' if ok else 'FAIL'} {slug} {tag}: {status} · 넘침 {m['sw']}/{m['cw']}"
                        f" · FAQ {m['fq']} · 깨진 이미지 {m['broken']} · 광고 {m['ins']} · 오류 {len(errs)}")
                print("  " + line)
                report.append({"slug": slug, "view": tag, "status": status, "overflow": [m["sw"], m["cw"]],
                               "faq": m["fq"], "broken": m["broken"], "ins": m["ins"], "errors": errs,
                               "h1": m["h1"].strip(), "ok": ok})
                if not ok:
                    fails.append(f"{slug}/{tag}")
                page.screenshot(path=str(OUT / f"v106_{tag}_{slug}_top.png"))
                page.evaluate("window.scrollTo(0, Math.min(2200, document.body.scrollHeight*0.45))")
                page.wait_for_timeout(500)
                page.screenshot(path=str(OUT / f"v106_{tag}_{slug}_mid.png"))
                page.close()
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 800})
        page = ctx.new_page()
        page.goto("https://trippick.pages.dev/guides/", wait_until="load")
        page.wait_for_timeout(700)
        page.screenshot(path=str(OUT / "v106_pc_guides_index.png"))
        txt = page.evaluate("() => document.body.innerText.includes('419편')")
        print(f"  guides index 419편 표기: {txt}")
        report.append({"page": "guides_index", "shows_419": txt})
        page.close()
        ctx.close()
        b.close()
    (OUT / "live_check.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print("FAILS:", fails if fails else "0")


if __name__ == "__main__":
    main()
