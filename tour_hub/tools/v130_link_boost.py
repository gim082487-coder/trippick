#!/usr/bin/env python3
"""v130: link_boost.json 확장 — 신규 5편 소스 추가 + 각 편 유입 소스 4개 이상(카드당 4개 이하·중복 0).

    python3 tools/v130_link_boost.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

JZ = "china-jiuzhaigou-huanglong-4n5d-guide"
PR = "france-provence-avignon-arles-aix-marseille-4n5d-guide"
PN = "cambodia-phnom-penh-kampot-kep-3n4d-guide"
UL = "australia-uluru-red-centre-4n5d-guide"
BG = "serbia-belgrade-novi-sad-3n4d-guide"
NEW = (JZ, PR, PN, UL, BG)

NEW_SRC = {
    # 신규 5편 자체가 소스
    JZ: ["chengdu-3n4d-course-guide", "china-chongqing-3n4d-guide",
         "china-yunnan-lijiang-dali-4n5d-guide", "china-visa-free-alipay-wechat-pay-guide"],
    PR: ["paris-4n5d-budget", "nice-monaco-eze-cotedazur-3n4d-guide",
         "paris-mont-saint-michel-giverny", "europe-ees-etias-guide"],
    PN: ["siem-reap-angkor-wat-3n4d-guide", "ho-chi-minh-3n4d-course-guide",
         "bangkok-3n4d-course", "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    UL: ["sydney-4n5d-course", "melbourne-sydney-6n7d-guide",
         "australia-tasmania-hobart-cradle-4n5d-guide", "australia-perth-fremantle-rottnest-4n5d-guide"],
    BG: ["budapest-3n4d-course-nightview-guide", "montenegro-kotor-budva-durmitor-4n5d-guide",
         "dubrovnik-split-plitvice-croatia-course", "slovenia-ljubljana-bled-postojna-2n3d-guide"],
}

# 기존 소스의 빈 자리 — 구채구 4, 프로방스 1, 프놈펜 4, 베오그라드 3
APPEND_SRC = {
    "guilin-yangshuo-longji-3n4d-guide": [JZ],
    "zhangjiajie-special-terms": [JZ],
    "macau-1n2d-ferry-bus-guide": [JZ],
    "hongkong-octopus-ael-guide": [JZ],
    "nice-monaco-eze-cotedazur-3n4d-guide": [PR],
    "siem-reap-angkor-wat-3n4d-guide": [PN],
    "ho-chi-minh-3n4d-course-guide": [PN],
    "hanoi-halong-3n4d-course": [PN],
    "bangkok-3n4d-course": [PN],
    "edinburgh-scotland-highlands-3n4d-guide": [BG],
    "ireland-dublin-cliffs-of-moher-3n4d-guide": [BG],
    "tromso-aurora-norway-3n4d-guide": [BG],
}

# 아직 link_boost 소스가 아니던 기존 가이드를 새 소스로 추가
NEW_EXISTING_SRC = {
    # 프로방스 유입 3
    "paris-metro-navigo-guide": [PR, "paris-4n5d-budget",
                                 "paris-museum-pass-vs-individual-tickets-guide",
                                 "paris-versailles-palace-ticket-rer-c-guide"],
    "paris-mont-saint-michel-giverny": [PR, "paris-4n5d-budget",
                                        "nice-monaco-eze-cotedazur-3n4d-guide", "paris-metro-navigo-guide"],
    "paris-louvre-orsay-museum-reservation-guide": [PR, "paris-4n5d-budget",
                                                     "paris-eiffel-tower-summit-reservation-guide",
                                                     "paris-museum-pass-vs-individual-tickets-guide"],
    # 울룰루 유입 4
    "us-west-4canyons": [UL, "la-las-vegas-grand-canyon-course",
                         "usa-rental-car-insurance-guide", "new-york-4n5d-course-budget"],
    "hawaii-island-hopping-guide": [UL, "hawaii-oahu-5n7d-course",
                                    "hawaii-guam-travel-tips-resort-fee-guide", "guam-4n5d-course"],
    "long-stay-working-holiday-travel-insurance-guide": [UL, "working-holiday-visa-countries-application-guide",
                                                         "travel-insurance-guide",
                                                         "australia-tasmania-hobart-cradle-4n5d-guide"],
    "tenerife-costa-adeje-teide-5n7d-guide": [UL, "mallorca-palma-soller-3n4d-guide",
                                              "portugal-algarve-faro-lagos-4n5d-guide",
                                              "madeira-funchal-pico-arieiro-4n5d-guide"],
    # 베오그라드 유입 1
    "berlin-3n4d-guide": [BG, "prague-3n4d-course-budget-guide",
                          "vienna-3n4d-course-budget-guide", "budapest-3n4d-course-nightview-guide"],
}


def main() -> int:
    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v130pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v130pre")
    d = json.loads(p.read_text(encoding="utf-8"))
    pages = d["pages"]
    guides = {g["slug"] for g in json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]}
    hubs = {h["slug"] for h in json.loads((DATA / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    known = guides | hubs

    added = appended = 0
    for src, targets in NEW_SRC.items():
        if src not in known:
            raise SystemExit("없는 소스: " + src)
        if src in pages:
            raise SystemExit("이미 소스: " + src)
        pages[src] = list(dict.fromkeys(targets))[:4]
        added += 1
    for src, targets in APPEND_SRC.items():
        if src not in pages:
            raise SystemExit("추가 대상 소스가 없음: " + src)
        for t in targets:
            if t in pages[src]:
                continue
            if len(pages[src]) >= 4:
                raise SystemExit("빈 자리 없음: " + src)
            pages[src].append(t)
            appended += 1
    for src, targets in NEW_EXISTING_SRC.items():
        if src not in known:
            raise SystemExit("없는 소스: " + src)
        if src in pages:
            raise SystemExit("이미 소스: " + src)
        pages[src] = list(dict.fromkeys(targets))[:4]
        added += 1

    bad_t = [t for ts in pages.values() for t in ts if t not in known]
    over = [s for s, ts in pages.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
    if bad_t:
        raise SystemExit(f"! 없는 타깃: {sorted(set(bad_t))[:10]}")
    if over:
        raise SystemExit(f"! 카드 초과·중복: {over[:10]}")
    d["basis"] = (d.get("basis") or "") + " · 2026-12-29 v130 신규 5편(구채구·프로방스·프놈펜·울룰루·베오그라드) 소스 추가"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    inc = {s: sum(1 for ts in pages.values() if s in ts) for s in NEW}
    print(f"link_boost 소스 {len(pages)}개 (+{added} 신규, {appended} 추가 연결) · 카드 {sum(len(v) for v in pages.values())}건")
    print("신규 유입:", inc)
    for s in NEW:
        if inc[s] < 4:
            raise SystemExit("유입 4개 미만: " + s)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
