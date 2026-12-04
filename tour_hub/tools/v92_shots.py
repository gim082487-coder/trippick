#!/usr/bin/env python3
"""v92 렌더 검증(라이브) — 신규 가이드 히어로·표·CTA·퍼가기·가로 넘침. — 가이드 스레드 퍼가기 · 표 직후 CTA · 광고 슬롯 자리.

    python3 tools/v92_shots.py            # 로컬(deploy_site)
    python3 tools/v92_shots.py --live     # 라이브(https://trippick.pages.dev)

확인: HTTP 200 · 가로 넘침 0 · 깨진 이미지 0 · pageerror 0 ·
      스레드 퍼가기 버튼(intent) · 문구 복사 동작 · 표 직후 CTA 1개 · 애드센스 예약 높이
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
OUT = Path("/workspace/trippick_repo/v92_shots")
OUT.mkdir(exist_ok=True)
live = "--live" in sys.argv
prefix = "live_" if live else ""

Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=LOCAL)


class Q(socketserver.TCPServer):
    allow_reuse_address = True


srv = Q(("127.0.0.1", 8225 if not live else 8226), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = LIVE if live else "http://127.0.0.1:8225"

PAGES = [
    ("g_kyoto", "/guides/kyoto-kinkakuji-ryoanji-nijo-course-guide"),
    ("g_seoul", "/guides/seoul-gyeongbokgung-bukchon-hanbok-guide"),
    ("g_peak", "/guides/hongkong-victoria-peak-tram-nightview-guide"),
    ("g_rome", "/guides/rome-trevi-pantheon-spanish-steps-guide"),
    ("g_london", "/guides/london-tower-bridge-borough-market-guide"),
    ("g_amsterdam", "/guides/amsterdam-canal-cruise-anne-frank-vangogh-guide"),
    ("g_taipei", "/guides/taipei-101-observatory-xiangshan-nightview-guide"),
    ("g_chatuchak", "/guides/bangkok-chatuchak-weekend-market-shopping-guide"),
    ("home", "/"),
    ("guides_index", "/guides/"),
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
                            device_scale_factor=1, permissions=["clipboard-read", "clipboard-write"])
        for name, path in PAGES:
            pg = ctx.new_page()
            errs: list[str] = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            resp = pg.goto(f"{BASE}{path}", wait_until="load", timeout=90000)
            pg.wait_for_timeout(700)
            top = pg.evaluate(
                """() => (() => {
                    const kitGo = document.querySelector('[data-tkit-go]');
                    const copy = document.querySelector('[data-tkit-copy]');
                    const tcta = document.getElementById('tp-table-cta');
                    const doc = document.querySelector('.doc');
                    const tables = doc ? [...doc.querySelectorAll('.tb')] : [];
                    const idx = tcta ? [...doc.querySelectorAll(':scope > *')].indexOf(tcta) : -1;
                    let afterTable = false;
                    if (tcta && tables.length) {
                      const t2 = tables[1] || tables[0];
                      afterTable = !!(t2.compareDocumentPosition(tcta) & Node.DOCUMENT_POSITION_FOLLOWING);
                    }
                    return {
                        scrollW: document.documentElement.scrollWidth,
                        clientW: document.documentElement.clientWidth,
                        broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).length,
                        kitGo: kitGo ? kitGo.href.slice(0, 60) : '',
                        kitCopy: !!copy,
                        kitText: copy ? copy.getAttribute('data-tkit-text').length : 0,
                        tcta: !!tcta,
                        tctaText: tcta ? tcta.innerText.replace(/\\s+/g, ' ').slice(0, 140) : '',
                        tctaAfterTable: afterTable,
                        liveAd: document.querySelectorAll('.adslot--live').length,
                        adsIns: document.querySelectorAll('ins.adsbygoogle').length,
                        h1: (document.querySelector('h1') || {}).innerText || ''
                    };
                })()"""
            )
            shot_top = OUT / f"{prefix}{tag}_{name}_top.png"
            pg.screenshot(path=str(shot_top))
            shots = [str(shot_top)]

            copied = ""
            if top["kitCopy"]:
                if tag == "mo":
                    pg.evaluate("document.querySelector('[data-tkit-copy]').scrollIntoView({block:'center'})")
                btn = pg.query_selector("[data-tkit-copy]")
                btn.click()
                pg.wait_for_timeout(350)
                copied = (btn.inner_text() or "").strip()
                shots.append(str(OUT / f"{prefix}{tag}_{name}_copy.png"))
                pg.screenshot(path=shots[-1])

            if top["tcta"]:
                pg.evaluate("document.getElementById('tp-table-cta').scrollIntoView({block:'center'})")
                pg.wait_for_timeout(400)
                shots.append(str(OUT / f"{prefix}{tag}_{name}_tcta.png"))
                pg.screenshot(path=shots[-1])

            report[f"{tag}_{name}"] = {
                "url": path,
                "http": resp.status if resp else None,
                "overflow_top": top["scrollW"] - top["clientW"],
                "broken": top["broken"],
                "kitGo": top["kitGo"],
                "kitCopy": top["kitCopy"],
                "kitTextLen": top["kitText"],
                "copyLabel": copied,
                "tcta": top["tcta"],
                "tctaAfterTable": top["tctaAfterTable"],
                "tctaText": top["tctaText"],
                "liveAd": top["liveAd"],
                "adsIns": top["adsIns"],
                "pageerrors": errs,
                "shots": shots,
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
    if v.get("overflow_top", 0) > 0:
        bad.append(f"{k} 가로 넘침 {v['overflow_top']}")
    if v.get("broken", 0) > 0:
        bad.append(f"{k} 깨진 이미지 {v['broken']}")
    if v.get("pageerrors"):
        bad.append(f"{k} pageerror {v['pageerrors']}")
    if k.startswith("g_"):
        if not v.get("kitGo", "").startswith("https://www.threads.com/intent/post?text="):
            bad.append(f"{k} 스레드 intent 링크 없음 ({v.get('kitGo')})")
        if not v.get("kitCopy"):
            bad.append(f"{k} 문구 복사 버튼 없음")
        if (v.get("kitTextLen") or 0) > 500:
            bad.append(f"{k} 스레드 문구 {v['kitTextLen']}자 (500자 초과)")
        if "복사됨" not in (v.get("copyLabel") or ""):
            bad.append(f"{k} 복사 버튼 라벨 {v.get('copyLabel')!r}")
        if not v.get("tcta"):
            bad.append(f"{k} 표 직후 CTA 없음")
        elif not v.get("tctaAfterTable"):
            bad.append(f"{k} 표 직후 CTA 위치가 표 뒤가 아님")
        if v.get("adsIns"):
            bad.append(f"{k} 애드센스 꺼짐인데 ins.adsbygoogle {v['adsIns']}개")
print()
print("실패 없음" if not bad else "실패:\n  - " + "\n  - ".join(bad))
sys.exit(1 if bad else 0)
