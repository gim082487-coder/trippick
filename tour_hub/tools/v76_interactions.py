#!/usr/bin/env python3
"""v76 상호작용 검증 — 홈 인라인 JSON 3덩어리(묶음·파인더·D-Day)를 정적 파일로 뺀 뒤
묶음 CTA·파인더 칩·D-Day 위젯·통화 묶음이 예전과 똑같이 도는지 확인한다.

    python3 tools/v76_interactions.py            # 로컬(deploy_site)
    python3 tools/v76_interactions.py --live     # 라이브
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
live = "--live" in sys.argv
BASE = LIVE if live else "http://127.0.0.1:8157"

if not live:
    Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=LOCAL)

    class Q(socketserver.TCPServer):
        allow_reuse_address = True

    srv = Q(("127.0.0.1", 8157), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()

def _local(pa: str) -> str:
    path, _, frag = pa.partition("#")
    if path.endswith("/"):
        path = path.rstrip("/") + "/index.html"
    elif path != "/" and not path.endswith(".html"):
        path += ".html"
    return path + ("#" + frag if frag else "")

report: dict = {}
fails: list[str] = []

def check(ok: bool, msg: str):
    if ok:
        print("  ✓", msg)
    else:
        fails.append(msg)
        print("  ✗", msg)

with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
    ctx = b.new_context(viewport={"width": 1280, "height": 900})
    pg = ctx.new_page()
    errs: list[str] = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    reqs: list[str] = []
    pg.on("request", lambda r: reqs.append(r.url))
    pg.goto(f"{BASE}/" + ("" if live else "index.html"), wait_until="load", timeout=90000)
    pg.wait_for_timeout(3200)

    # 1) 세 정적 파일이 실제로 요청됐는지
    for f in ("home-bundles.json", "home-finder.json", "home-trip.json"):
        check(any(f in u for u in reqs), f"홈이 {f} 를 받음")

    # 2) 파인더 — 칩을 눌러 추천 3곳이 다시 그려지는지
    before = pg.eval_on_selector_all("#fdList .fd-item", "e=>e.map(x=>x.innerText.slice(0,40))")
    pg.click("[data-fd-budget='b50']")
    pg.wait_for_timeout(500)
    after = pg.eval_on_selector_all("#fdList .fd-item", "e=>e.map(x=>x.innerText.slice(0,40))")
    report["finder_before"] = before
    report["finder_after"] = after
    check(len(after) == 3, f"파인더 50만원 칩 클릭 후 추천 {len(after)}곳")
    check(before != after, "파인더 추천이 칩에 따라 바뀜")
    pressed = pg.eval_on_selector("[data-fd-budget='b50']", "e=>e.getAttribute('aria-pressed')")
    check(pressed == "true", f"파인더 칩 aria-pressed={pressed}")

    # 3) D-Day 위젯 — 도시를 넣으면 JSON 데이터로 단계·할 일이 그려지는지
    pg.evaluate("""() => {
      localStorage.setItem('trippick.trip.v1', JSON.stringify({s:'osaka', n:'오사카·교토', date:'2027-01-20', at:Date.now()}));
    }""")
    pg.reload(wait_until="load")
    pg.wait_for_timeout(3200)
    stages = pg.eval_on_selector_all(".tp-trip-stages .tp-stage", "e=>e.map(x=>x.innerText)")
    items = pg.eval_on_selector_all(".tp-trip-list li", "e=>e.length")
    report["trip_stages"] = stages
    report["trip_items"] = items
    check(len(stages) == 5, f"D-Day 단계 {len(stages)}개")
    check(items >= 1, f"D-Day 할 일 {items}건")

    # 4) 계산기 → 묶음 CTA
    pg.click(".pc-chip[data-region='jp']")
    pg.wait_for_timeout(300)
    pg.click(".pc-chip[data-style='value']")
    pg.wait_for_timeout(900)
    cards = pg.eval_on_selector_all("[data-tp-bundle='planner'] .tp-b-card", "e=>e.length")
    city = pg.eval_on_selector("[data-tp-bundle='planner']", "e=>e.getAttribute('data-tp-city')")
    report["bundle_cards"] = cards
    report["bundle_city"] = city
    check(cards >= 2, f"계산기 조합 후 묶음 카드 {cards}장")
    check(bool(city), f"묶음 도시 표시 {city}")

    # 5) D-Day 필(아래 고정) — 위젯이 없는 페이지(가이드)에서 tripStrip 이 데이터 도착 뒤에도 그려지는지
    pg2 = ctx.new_page()
    errs_strip: list[str] = []
    pg2.on("pageerror", lambda e: errs_strip.append(str(e)))
    pg2.goto(f"{BASE}/" + ("guides/danang-december-january-weather-guide" if live else "guides/danang-december-january-weather-guide.html"),
             wait_until="load", timeout=90000)
    pg2.wait_for_timeout(2500)
    strip = pg2.eval_on_selector_all(".tp-strip", "e=>e.length")
    strip_txt = pg2.eval_on_selector_all(".tp-strip .tp-strip-a", "e=>e.map(x=>x.innerText)")
    report["strip"] = strip
    report["strip_text"] = strip_txt
    check(strip == 1, f"D-Day 필 {strip}개")
    check(not errs_strip, f"가이드 pageerror {len(errs_strip)}건")
    pg2.close()

    report["pageerrors"] = errs
    check(not errs, f"홈 pageerror {len(errs)}건")
    if errs:
        report["pageerror_list"] = errs
    pg.close()

    # 6) /checklist — D-Day 위젯 + 묶음 칩
    pg = ctx.new_page()
    errs2: list[str] = []
    pg.on("pageerror", lambda e: errs2.append(str(e)))
    pg.goto(f"{BASE}/" + ("" if live else "checklist.html"), wait_until="load", timeout=90000)
    pg.wait_for_timeout(3200)
    chips = pg.eval_on_selector_all("[data-tp-bundle='checklist'] .tp-b-chip", "e=>e.length")
    bcards = pg.eval_on_selector_all("[data-tp-bundle='checklist'] .tp-b-card", "e=>e.length")
    stages2 = pg.eval_on_selector_all(".tp-trip-stages .tp-stage", "e=>e.length")
    report["checklist_chips"] = chips
    report["checklist_bundle_cards"] = bcards
    report["checklist_stages"] = stages2
    check(chips == 10, f"/checklist 묶음 도시 칩 {chips}개")
    check(bcards >= 2, f"/checklist 묶음 카드 {bcards}장")
    check(stages2 == 5, f"/checklist D-Day 단계 {stages2}개")
    check(not errs2, f"/checklist pageerror {len(errs2)}건")
    if errs2:
        report["checklist_errors"] = errs2
    pg.close()

    # 7) /exchange — 통화 선택 시 묶음
    pg = ctx.new_page()
    errs3: list[str] = []
    pg.on("pageerror", lambda e: errs3.append(str(e)))
    pg.goto(f"{BASE}/" + ("" if live else "exchange.html"), wait_until="load", timeout=90000)
    pg.wait_for_timeout(3000)
    ex_cards = pg.eval_on_selector_all("[data-tp-bundle='exchange'] .tp-b-card", "e=>e.length")
    report["exchange_cards"] = ex_cards
    check(ex_cards >= 2, f"/exchange 묶음 카드 {ex_cards}장")
    check(not errs3, f"/exchange pageerror {len(errs3)}건")
    pg.close()
    b.close()

print(json.dumps(report, ensure_ascii=False, indent=1)[:2500])
print()
print("실패 없음" if not fails else "실패:\n  - " + "\n  - ".join(fails))
sys.exit(1 if fails else 0)
