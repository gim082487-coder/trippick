#!/usr/bin/env python3
"""v112 스크린샷 — 로컬(deploy_site) 또는 라이브(1280×800 / 390×844).
넘침·깨진 이미지·pageerror 0 확인. 결과는 trippick_repo/v112_shots/.

    python3 v112_shots_run.py           # 로컬 deploy_site
    python3 v112_shots_run.py --live    # https://trippick.pages.dev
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
OUT = Path("/workspace/trippick_repo/v112_shots")
BASE = "https://trippick.pages.dev" if LIVE else "file:///workspace/trippick_repo/deploy_site"
PAGES = [
    ("guides/nice-monaco-eze-cotedazur-3n4d-guide", "nice"),
    ("guides/newzealand-north-island-auckland-rotorua-guide", "nz"),
    ("guides/chicago-3n4d-architecture-citypass-guide", "chicago"),
    ("guides/ireland-dublin-cliffs-of-moher-3n4d-guide", "ireland"),
    ("guides/helsinki-tallinn-ferry-2n3d-guide", "helsinki"),
    ("guides/paris-metro-navigo-guide", "paris_metro"),
    ("guides/paris-france-travel-tips-essentials-guide", "paris_tips"),
    ("guides", "guides_index"),
    ("paris", "paris_hub"),
    ("sydney", "sydney_hub"),
    ("newyork", "newyork_hub"),
    ("london", "london_hub"),
    ("amsterdam", "amsterdam_hub"),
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
                elif path.startswith("guides/"):
                    url = f"{BASE}/{path}.html"
                else:
                    url = f"{BASE}/{path}.html"
                resp = page.goto(url, wait_until="load")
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

            # 홈: 여행 찾기 직행 동선 (정적 + 필터 재렌더)
            page = ctx.new_page()
            errs = []
            page.on("pageerror", lambda e: errs.append(str(e)))
            resp = page.goto(f"{BASE}/index.html", wait_until="load")
            page.wait_for_timeout(1200)
            page.evaluate("document.getElementById('find').scrollIntoView()")
            page.wait_for_timeout(600)
            before = page.evaluate("document.querySelectorAll('#fdList .fd-jump').length")
            page.screenshot(path=str(OUT / f"{prefix}_{tag}_home_find.png"))
            # 필터 클릭 → JS 재렌더 후에도 직행 3버튼 유지
            page.click("[data-fd-season='winter']")
            page.wait_for_timeout(700)
            after = page.evaluate("document.querySelectorAll('#fdList .fd-jump').length")
            links = page.evaluate("""() => [...document.querySelectorAll('#fdList .fd-jump')].map(
                d => [...d.querySelectorAll('a')].map(a => a.getAttribute('href')))""")
            m = page.evaluate("""() => {
                const de = document.documentElement;
                return {sw: de.scrollWidth, cw: de.clientWidth,
                        broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).length};
            }""")
            ok = (resp.status == 200 and before >= 3 and after >= 3 and not errs
                  and m["sw"] <= m["cw"] + 1 and m["broken"] == 0
                  and all(len(x) == 3 for x in links))
            print(f"  {'ok  ' if ok else 'FAIL'} home_find {tag}: {resp.status} · 넘침 {m['sw']}/{m['cw']}"
                  f" · 직행 정적 {before} · 재렌더 {after} · 깨진 이미지 {m['broken']} · 오류 {len(errs)}")
            report.append({"page": "index#find", "view": tag, "status": resp.status,
                           "overflow": [m["sw"], m["cw"]], "jump_static": before, "jump_js": after,
                           "jump_links": links, "broken": m["broken"], "errors": errs, "ok": ok})
            if not ok:
                fails.append(f"index#find/{tag}")
            page.screenshot(path=str(OUT / f"{prefix}_{tag}_home_find_js.png"))
            page.close()
            ctx.close()
        b.close()
    (OUT / f"report_{prefix}.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n{len(report)}뷰 · 실패 {len(fails)} {fails}")


if __name__ == "__main__":
    main()
