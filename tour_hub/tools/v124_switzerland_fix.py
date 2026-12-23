#!/usr/bin/env python3
"""v124 스위스 백로그 정비.

    python3 tools/v124_switzerland_fix.py

1) /switzerland 허브에 오연결된 오스트리아 할슈타트 가이드(hallstatt-salzkammergut-daytrip-guide)를
   v123 /amsterdam 수정 패턴 그대로 해제한다(city_hubs.json · guides.json toolHub · guide_extra.hub).
2) 스위스 가이드의 옛 하프 페어 120프랑 잔존분을 공식 150프랑(2026-01-01~)으로 정정한다.
3) 융프라우요흐 공식 요금(2026-12-13~ 겨울 운임, 인터라켄 오스트 왕복 정가 225.60프랑 · 하프 페어 112.80프랑
   · Swiss Travel Pass 151.20프랑, 그린델발트 터미널 하프 페어 최저 100.80프랑)에 맞는 표기만 통일하고,
   비수기/성수기 표를 날짜별로 병기한다. swiss-travel-pass-vs-half-fare-guide 의 기존 표(11/1~12/12 비수기
   224.40·112.20 기준)는 12/12까지 유효한 값이라 유지하고 12/13~ 새 겨울 운임 문장만 덧붙인다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
DATE = "2026-12-23"

WRONG = "hallstatt-salzkammergut-daytrip-guide"
SWISS_GUIDES = [
    "switzerland-travel-tips-saving-guide",
    "swiss-interlaken-grindelwald-first-guide",
    "switzerland-jungfrau-zermatt-pass",
    "swiss-travel-pass-vs-half-fare-guide",
]


def backup(path: Path, suffix: str) -> None:
    bp = path.with_name(path.name + suffix)
    if not bp.exists():
        shutil.copy2(path, bp)


def main() -> int:
    # 1) city_hubs.json
    hp = DATA / "city_hubs.json"
    backup(hp, ".bak-v124swiss")
    h = json.loads(hp.read_text(encoding="utf-8"))
    hub = next(c for c in h["cities"] if c["slug"] == "switzerland")
    before = list(hub.get("guides") or [])
    kept = [s for s in before if s != WRONG]
    if not kept:
        kept = list(SWISS_GUIDES)
    hub["guides"] = kept
    hub["updated"] = DATE
    md = hub.get("metaDesc", "")
    md = md.replace("융프라우 왕복 281프랑(하프페어 140.60프랑)", "융프라우 왕복 225.60프랑(하프페어 112.80프랑)")
    md = md.replace("관련 가이드 5편", "관련 가이드 4편")
    hub["metaDesc"] = md
    intro = hub.get("intro", "")
    intro = intro.replace("산악열차 왕복 280프랑짜리", "산악열차 왕복 220프랑짜리")
    intro = intro.replace("융프라우요흐 왕복은 정가 281프랑이지만 하프 페어로 140.60프랑",
                          "융프라우요흐 왕복은 2026-12-13부터 적용된 겨울 운임 기준 정가 225.60프랑이지만 하프 페어로 112.80프랑")
    hub["intro"] = intro
    for t in hub.get("tips") or []:
        if t.get("k") == "융프라우":
            t["v"] = "왕복 225.60프랑 · 하프페어 112.80프랑"
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"/switzerland guides {len(before)}편 → {len(kept)}편: {before} → {kept}")

    # 2) guides.json
    gp = DATA / "guides.json"
    backup(gp, ".bak-v124swiss")
    g = json.loads(gp.read_text(encoding="utf-8"))
    for x in g["guides"]:
        if x["slug"] == WRONG:
            print(f"  guides.json toolHub {WRONG}: {x.get('toolHub')} → None")
            x["toolHub"] = None
        if x["slug"] == "switzerland-jungfrau-zermatt-pass":
            x["faq"] = [
                [q, a.replace("약 250.60프랑이면 되기 때문입니다", "약 262.80프랑이면 되기 때문입니다(150 + 112.80)")
                    .replace("티켓 최저가는 100.60프랑부터이고(겨울철·출발지에 따라 다름)",
                             "인터라켄 오스트 출발 정가는 225.60프랑(2026-12-13~ 겨울 운임), 하프 페어 112.80프랑, 트래블 패스 151.20프랑이고 그린델발트 터미널 출발 하프 페어 기준 최저는 100.80프랑부터입니다")]
                for q, a in x["faq"]
            ]
            x["desc"] = x["desc"].replace("2026-11 확인했습니다", "2026-12 확인했습니다")
        if x["slug"] == "switzerland-travel-tips-saving-guide":
            x["desc"] = x["desc"].replace("융프라우 왕복 189.60/140.60프랑", "융프라우 왕복 225.60/112.80프랑(2026-12-13~ 겨울)")
            x["faq"] = [
                [q, a.replace("인터라켄 동역 기준 왕복 189.60프랑(트래블패스) 또는 140.60프랑(하프페어)입니다. 2026년 기준이며",
                              "인터라켄 오스트 기준 2026-12-13~ 겨울 운임은 정가 225.60프랑, 하프 페어 112.80프랑, 트래블 패스 151.20프랑입니다. 5~10월 성수기는 정가 261.20프랑에 좌석 예약 10프랑이 별도이며 하프 페어 140.60프랑·트래블 패스 189.60프랑입니다. 산악열차 할인율이 상품마다 달라")]
                for q, a in x["faq"]
            ]
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 3) guide_extra.json
    ep = DATA / "guide_extra.json"
    backup(ep, ".bak-v124swiss")
    e = json.loads(ep.read_text(encoding="utf-8"))
    rec = e["guides"].get(WRONG)
    if rec is not None:
        print(f"  guide_extra hub {WRONG}: {rec.get('hub')} → None")
        rec["hub"] = None
    tips = e["guides"].get("switzerland-travel-tips-saving-guide")
    if tips:
        tips["takeaway"] = tips.get("takeaway", "").replace(
            "융프라우는 하프페어 140.60프랑이 더 쌉니다.",
            "융프라우는 2026-12-13~ 겨울 운임 기준 하프페어 112.80프랑이 더 쌉니다.")
        tips["facts"] = [[k, ("112.80" if k == "융프라우" else v)] for k, v in tips.get("facts", [])]
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 4) HTML
    p = GUIDES / "swiss-interlaken-grindelwald-first-guide.html"
    backup(p, ".bak-v124swiss")
    t = p.read_text(encoding="utf-8")
    n120 = t.count("120프랑")
    t = t.replace("120프랑", "150프랑")
    p.write_text(t, encoding="utf-8")
    print(f"  swiss-interlaken 120프랑→150프랑 {n120}건")

    p = GUIDES / "switzerland-jungfrau-zermatt-pass.html"
    backup(p, ".bak-v124swiss")
    t = p.read_text(encoding="utf-8")
    t = t.replace(
        "융프라우요흐 티켓 최저가는 <b>100.60프랑</b>부터입니다(2026-11-07 확인, 겨울철 가격·출발지와 할인 카드에 따라 달라짐).",
        "융프라우요흐 왕복은 2026년 12월 13일부터 적용된 겨울 운임 기준 인터라켄 오스트 출발 정가 <b>225.60프랑</b>, 하프 페어 카드 <b>112.80프랑</b>, 트래블 패스 <b>151.20프랑</b>입니다. 그린델발트 터미널 출발 하프 페어 기준 최저는 <b>100.80프랑</b>부터입니다(성수기 5~10월은 정가 261.20프랑에 좌석 예약 10프랑 별도, 하프 페어 140.60·트래블 패스 189.60프랑).")
    t = t.replace(
        '<tr><td><b>하프 페어 카드</b></td><td><b>150프랑</b></td><td><b>100.60프랑부터(50%)</b></td><td><b>약 250.60프랑</b></td></tr>',
        '<tr><td><b>하프 페어 카드</b></td><td><b>150프랑</b></td><td><b>112.80프랑(50%, 인터라켄 오스트)</b></td><td><b>약 262.80프랑</b></td></tr>')
    t = t.replace('<tr><td>하프 페어 + 융프라우(최저)</td><td>250.60</td><td>—</td></tr>',
                  '<tr><td>하프 페어 + 융프라우(겨울)</td><td>262.80</td><td>—</td></tr>')
    t = t.replace("2026-11 확인", "2026-12 확인")
    p.write_text(t, encoding="utf-8")

    p = GUIDES / "switzerland-travel-tips-saving-guide.html"
    backup(p, ".bak-v124swiss")
    t = p.read_text(encoding="utf-8")
    t = t.replace('<td class="num">140.60프랑</td>', '<td class="num">112.80프랑</td>')
    t = t.replace("융프라우는 트래블패스 189.60프랑, 하프페어 140.60프랑으로 <b>하프페어가 더 쌉니다</b>.",
                  "융프라우는 2026-12-13~ 겨울 운임 기준 트래블패스 151.20프랑, 하프페어 112.80프랑으로 <b>하프페어가 더 쌉니다</b>(5~10월 성수기는 정가 261.20프랑에 좌석 예약 10프랑 별도, 트래블패스 189.60프랑·하프페어 140.60프랑).")
    t = t.replace('<tr><td>융프라우 왕복</td><td class="num">281프랑</td><td class="num">140.60</td></tr>',
                  '<tr><td>융프라우 왕복(겨울)</td><td class="num">225.60프랑</td><td class="num">112.80</td></tr>')
    t = t.replace('<tr><td>융프라우</td><td class="num">281프랑</td><td class="num">140.60</td></tr>',
                  '<tr><td>융프라우</td><td class="num">225.60프랑</td><td class="num">112.80</td></tr>')
    p.write_text(t, encoding="utf-8")

    p = GUIDES / "swiss-travel-pass-vs-half-fare-guide.html"
    backup(p, ".bak-v124swiss")
    t = p.read_text(encoding="utf-8")
    old = "같은 날짜·같은 구간을 세 가지로 계산하면 이렇게 갈립니다.</p>"
    new = ("같은 날짜·같은 구간을 세 가지로 계산하면 이렇게 갈립니다. "
           "(2026년 12월 13일부터 새 요금표가 적용되어 인터라켄 오스트 왕복 정가는 225.60프랑, 하프 페어 112.80프랑, "
           "트래블 패스 151.20프랑으로 아래 비수기 표와 1프랑 안팎 차이입니다.)</p>")
    if old in t and "2026년 12월 13일부터 새 요금표" not in t:
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8")

    # 검증
    still = [s for s in kept if s == WRONG]
    print("잔존 오연결:", still)
    return 1 if still else 0


if __name__ == "__main__":
    raise SystemExit(main())
