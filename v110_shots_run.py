#!/usr/bin/env python3
"""v109 — 라이브 스크린샷(1280×800 / 390×844): 신규 5편 + 허브·도구.
넘침·깨진 이미지·pageerror 0 확인. 결과는 trippick_repo/v110_shots/.
"""
import os
import json
from pathlib import Path

os.environ.setdefault("LD_LIBRARY_PATH",
                      "/workspace/.tools/chromelibs/root/usr/lib/x86_64-linux-gnu:"
                      "/workspace/.tools/chromelibs/root/lib/x86_64-linux-gnu")
from playwright.sync_api import sync_playwright  # noqa: E402

OUT = Path("/workspace/trippick_repo/v110_shots")
PAGES = [
    ("guides/taiwan-easycard-vs-ipass-comparison-guide", "taiwan"),
    ("guides/bangkok-bts-mrt-rabbit-card-fare-touch-guide", "bangkok"),
    ("guides/kyoto-subway-bus-1day-pass-fare-ic-guide", "kyoto"),
    ("guides/fukuoka-subway-1day-pass-touch-fare-guide", "fukuoka"),
    ("guides/osaka-metro-enjoy-eco-card-1day-pass-guide", "osaka_eco"),
    ("guides", "guides_index"),
    ("taipei", "taipei_hub"),
    ("osaka", "osaka_hub"),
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
            for path, name in PAGES:
                page = ctx.new_page()
                errs = []
                page.on("pageerror", lambda e: errs.append(str(e)))
                resp = page.goto(f"https://trippick.pages.dev/{path}", wait_until="load")
                page.wait_for_timeout(1200)
                m = page.evaluate("""() => {
                    const de = document.documentElement;
                    const imgs = [...document.images];
                    return {sw: de.scrollWidth, cw: de.clientWidth,
                            fq: document.querySelectorAll('details.fq').length,
                            broken: imgs.filter(i => i.complete && i.naturalWidth === 0).length,
                            ins: document.querySelectorAll('ins.adsbygoogle').length,
                            adslot: document.querySelectorAll('.adslot--live').length,
                            tables: document.querySelectorAll('table').length,
                            h1: (document.querySelector('h1') || {}).textContent || ''};
                }""")
                status = resp.status if resp else 0
                ok = (status == 200 and m["sw"] <= m["cw"] + 1 and not errs
                      and m["broken"] == 0)
                line = (f"{'ok  ' if ok else 'FAIL'} {name} {tag}: {status} · 넘침 {m['sw']}/{m['cw']}"
                        f" · 표 {m['tables']} · 광고 {m['ins']} · 슬롯 {m['adslot']} · 깨진 이미지 {m['broken']} · 오류 {len(errs)}")
                print("  " + line)
                report.append({"page": path, "view": tag, "status": status,
                               "overflow": [m["sw"], m["cw"]], "faq": m["fq"], "tables": m["tables"],
                               "ads": m["ins"], "slots": m["adslot"], "broken": m["broken"],
                               "errors": errs, "h1": m["h1"].strip(), "ok": ok})
                if not ok:
                    fails.append(f"{path}/{tag}")
                page.screenshot(path=str(OUT / f"v110_{tag}_{name}_top.png"))
                page.evaluate("window.scrollTo(0, Math.min(2400, document.body.scrollHeight*0.45))")
                page.wait_for_timeout(500)
                page.screenshot(path=str(OUT / f"v110_{tag}_{name}_mid.png"))
                page.close()
            ctx.close()
        b.close()
    (OUT / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n{len(report)}뷰 · 실패 {len(fails)} {fails}")


if __name__ == "__main__":
    main()
