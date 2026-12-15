#!/usr/bin/env python3
"""v115 스크린샷 — 로컬(deploy_site) 또는 라이브(1280×800 / 390×844).
넘침·깨진 이미지·pageerror 0 확인. 결과는 trippick_repo/v115_shots/.

    python3 v115_shots_run.py           # 로컬 deploy_site
    python3 v115_shots_run.py --live    # https://trippick.pages.dev
"""
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("LD_LIBRARY_PATH",
                      "/workspace/.tools/chromelibs/root/usr/lib/x86_64-linux-gnu:"
                      "/workspace/.tools/chromelibs/root/lib/x86_64-linux-gnu")
from playwright.sync_api import sync_playwright  # noqa: E402

LIVE = "--live" in sys.argv
OUT = Path("/workspace/trippick_repo/v115_shots")
BASE = "https://trippick.pages.dev" if LIVE else "file:///workspace/trippick_repo/deploy_site"
PAGES = [
    ("guides/cinque-terre-monterosso-vernazza-daytrip-guide", "cinque"),
    ("guides/mallorca-palma-soller-3n4d-guide", "mallorca"),
    ("guides/koh-samui-ang-thong-3n4d-guide", "samui"),
    ("guides/cairns-great-barrier-reef-kuranda-3n4d-guide", "cairns"),
    ("guides/georgia-tbilisi-kazbegi-4n5d-guide", "georgia"),
    ("guides", "guides_index"),
    ("rome", "rome_hub"),
    ("barcelona", "barcelona_hub"),
    ("bangkok", "bangkok_hub"),
    ("sydney", "sydney_hub"),
    ("guides/barcelona-sagrada-familia-tickets-towers-guide", "sagrada"),
    ("guides/barcelona-sagrada-familia-park-guell-guide", "parkguell"),
    ("guides/london-4n5d-course-budget", "london_4n5d"),
    ("guides/uk-eta-application-guide", "uk_eta"),
    ("", "home"),
]
report = []
fails = []


def main():
    OUT.mkdir(exist_ok=True)
    prefix = "live" if LIVE else "local"
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, h, tag in ((1280, 800, "pc"), (390, 844, "mo")):
            ctx = b.new_context(viewport={"width": w, "height": h},
                                device_scale_factor=1, is_mobile=(w == 390), has_touch=(w == 390))
            for path, name in PAGES:
                page = ctx.new_page()
                errs = []
                page.on("pageerror", lambda e: errs.append(str(e)))
                if path == "guides":
                    url = f"{BASE}/guides/index.html"
                elif path == "":
                    url = f"{BASE}/index.html"
                else:
                    url = f"{BASE}/{path}.html"
                resp = page.goto(url, wait_until="load")
                page.wait_for_timeout(1200)
                m = page.evaluate("""() => {
                    const de = document.documentElement;
                    const imgs = [...document.images];
                    return {sw: de.scrollWidth, cw: de.clientWidth,
                            fq: document.querySelectorAll('details.fq').length,
                            broken: imgs.filter(i => i.complete && i.naturalWidth === 0
                                && !i.getAttribute('src').startsWith('/')).length,
                            ins: document.querySelectorAll('ins.adsbygoogle').length,
                            adslot: document.querySelectorAll('.adslot--live').length,
                            tables: document.querySelectorAll('table').length,
                            h1: (document.querySelector('h1') || {}).textContent || ''};
                }""")
                status = resp.status if resp else 0
                ok = (status == 200 and m["sw"] <= m["cw"] + 1 and not errs
                      and m["broken"] == 0)
                line = (f"{'ok  ' if ok else 'FAIL'} {name} {tag}: {status} · 넘침 {m['sw']}/{m['cw']}"
                        f" · 표 {m['tables']} · FAQ {m['fq']} · 광고 {m['ins']} · 슬롯 {m['adslot']}"
                        f" · 깨진 이미지 {m['broken']} · 오류 {len(errs)}")
                print("  " + line)
                report.append({"page": path, "view": tag, "status": status,
                               "overflow": [m["sw"], m["cw"]], "faq": m["fq"], "tables": m["tables"],
                               "ads": m["ins"], "slots": m["adslot"], "broken": m["broken"],
                               "errors": errs, "h1": m["h1"].strip(), "ok": ok})
                if not ok:
                    fails.append(f"{path}/{tag}")
                page.screenshot(path=str(OUT / f"{prefix}_{tag}_{name}_top.png"))
                page.evaluate("window.scrollTo(0, Math.min(2400, document.body.scrollHeight*0.45))")
                page.wait_for_timeout(500)
                page.screenshot(path=str(OUT / f"{prefix}_{tag}_{name}_mid.png"))
                page.close()
            ctx.close()
        b.close()
    (OUT / f"report_{prefix}.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n{len(report)}뷰 · 실패 {len(fails)} {fails}")


if __name__ == "__main__":
    main()
