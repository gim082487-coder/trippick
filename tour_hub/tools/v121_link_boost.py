#!/usr/bin/env python3
"""v121: data/link_boost.json 확장 — 신규 5편과 v116~v120 미색인 가이드를 색인된 페이지 카드에서 잇는다.

    python3 tools/v121_link_boost.py

- 기존 65개 소스의 목록은 그대로 두고(카드 4개가 안 찬 5개에만 1개씩 추가 — v119·v120 검증의 소스-대상 조합 유지),
- 주제가 맞는 페이지 21개를 새 소스로 추가한다(최대 4개씩).
- 목표: 2026-12-20 아침 GSC 스캔에서 미색인으로 확인된 v116~v120 가이드 중 카드 유입이 적은 6편
  (venice·canada-eta·munich·los-angeles·tromso·san-francisco)을 모두 3개 이상 소스로,
  신규 5편(오만·자바·시애틀·발트 3국·갈라파고스)도 각각 3개 이상 소스로 연결.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

OM = "oman-muscat-wahiba-nizwa-3n4d-guide"
JV = "indonesia-java-yogyakarta-borobudur-3n4d-guide"
SE = "seattle-3n4d-rainier-course-budget"
BA = "baltic-riga-vilnius-tallinn-4n5d-guide"
EC = "ecuador-galapagos-quito-6n8d-guide"

VEN = "venice-1n2d-vaporetto-city-access-fee-guide"
ETA = "canada-eta-application-guide"
MUN = "germany-munich-neuschwanstein-romantic-road-guide"
LAX = "los-angeles-3n4d-course-budget"
TRO = "tromso-aurora-norway-3n4d-guide"
SFO = "san-francisco-3n4d-course-budget"

# 기존 소스(4개가 안 찬 것만)에 1개씩 덧붙임
APPEND = {
    "new-york-4n5d-course-budget": [ETA],
    "paris-london-5n7d": [MUN],
    "overseas-card-dcc-atm-tips-guide": [EC],
    "entry-immigration-guide": [OM],
    "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide": [OM],
}

NEW_SOURCE = {
    # 오만·중앙아시아·중동
    "doha-stopover-1n2d-qatar-guide": [OM, "almaty-kazakhstan-3n4d-guide",
                                        "turkey-pamukkale-ephesus-izmir-guide",
                                        "georgia-tbilisi-kazbegi-4n5d-guide"],
    "almaty-kazakhstan-3n4d-guide": [OM, "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide",
                                      "georgia-tbilisi-kazbegi-4n5d-guide",
                                      "turkey-pamukkale-ephesus-izmir-guide"],
    # 자바·발리·싱가포르
    "singapore-3n4d-course-budget": [JV, "bali-ubud-seminyak-3n4d-course",
                                      "bali-indonesia-travel-tips-essentials-guide",
                                      "bali-driver-nusa-penida-guide"],
    "bali-ubud-seminyak-3n4d-course": [JV, "bali-indonesia-travel-tips-essentials-guide",
                                        "bali-nusa-penida-east-west-tour-guide",
                                        "bali-driver-nusa-penida-guide"],
    "bali-indonesia-travel-tips-essentials-guide": [JV, "bali-ubud-seminyak-3n4d-course",
                                                     "singapore-3n4d-course-budget",
                                                     "bali-nusa-penida-east-west-tour-guide"],
    # 시애틀·미국 서부
    "la-las-vegas-grand-canyon-course": [SE, LAX, SFO, "us-west-4canyons"],
    "usa-sanfrancisco-yosemite-monterey-course": [SE, SFO, LAX, ETA],
    "usa-rental-car-insurance-guide": [SE, ETA, LAX, SFO],
    "canada-banff-rockies-course": [ETA, SE, LAX, SFO],
    # 이탈리아·알프스
    "switzerland-jungfrau-zermatt-pass": [MUN, VEN, "italy-florence-uffizi-duomo-ticket-guide",
                                          "italy-rome-florence-venice"],
    "rome-vatican-colosseum-booking-guide": [VEN, "italy-florence-uffizi-duomo-ticket-guide",
                                              MUN, "switzerland-jungfrau-zermatt-pass"],
    "italy-rome-florence-venice": [VEN, "italy-florence-uffizi-duomo-ticket-guide",
                                    "rome-vatican-colosseum-booking-guide",
                                    "switzerland-jungfrau-zermatt-pass"],
    # 발트 3국·북유럽·중부 유럽
    "helsinki-tallinn-ferry-2n3d-guide": [BA, "nordic-copenhagen-stockholm-6n8d-guide",
                                           TRO, "rovaniemi-aurora-santa-3n4d-guide"],
    "nordic-copenhagen-stockholm-6n8d-guide": [BA, "nordic-iceland-aurora-ringroad",
                                                "rovaniemi-aurora-santa-3n4d-guide", TRO],
    "rovaniemi-aurora-santa-3n4d-guide": [TRO, "nordic-iceland-aurora-ringroad",
                                           BA, "nordic-copenhagen-stockholm-6n8d-guide"],
    "prague-3n4d-course-budget-guide": [BA, "poland-krakow-warsaw-auschwitz-3n4d-guide",
                                         "vienna-3n4d-course-budget-guide", MUN],
    "vienna-3n4d-course-budget-guide": [BA, "prague-3n4d-course-budget-guide",
                                         "budapest-3n4d-course-nightview-guide",
                                         "poland-krakow-warsaw-auschwitz-3n4d-guide"],
    "eastern-europe-prague-vienna-budapest": ["prague-3n4d-course-budget-guide",
                                               "vienna-3n4d-course-budget-guide",
                                               "poland-krakow-warsaw-auschwitz-3n4d-guide", MUN],
    # 라틴아메리카
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": [EC, "mexico-city-4n5d-teotihuacan-cdmx-guide",
                                                      "peru-lima-cusco-machu-picchu-5n7d-guide",
                                                      "bolivia-uyuni-salt-flat-5n7d-la-paz-guide"],
    "mexico-city-4n5d-teotihuacan-cdmx-guide": [EC, "bolivia-uyuni-salt-flat-5n7d-la-paz-guide",
                                                 "peru-lima-cusco-machu-picchu-5n7d-guide",
                                                 "cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide": [EC, "peru-lima-cusco-machu-picchu-5n7d-guide",
                                                   "mexico-city-4n5d-teotihuacan-cdmx-guide",
                                                   "cancun-all-inclusive-isla-mujeres-5n7d-guide"],
}


def main() -> int:
    gp = DATA / "guides.json"
    have = {x["slug"] for x in json.loads(gp.read_text(encoding="utf-8"))["guides"]}

    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v121pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v121pre")
    d = json.loads(p.read_text(encoding="utf-8"))
    pages = d["pages"]

    bad = [s for s in list(NEW_SOURCE) + list(APPEND) if s not in have]
    bad += [t for ts in list(NEW_SOURCE.values()) + list(APPEND.values()) for t in ts if t not in have]
    if bad:
        print("없는 슬러그:", sorted(set(bad)))
        return 1

    for src, ts in APPEND.items():
        cur = list(pages.get(src, []))
        for t in ts:
            if t in cur:
                cur.remove(t)
            cur.append(t)
        if len(cur) > 4:
            print(f"  ! {src} 4개 초과: {cur}")
            return 1
        pages[src] = cur

    for src, ts in NEW_SOURCE.items():
        if src in pages:
            cur = [s for s in ts if s not in pages[src]] + list(pages[src])
            pages[src] = cur[:4]
        else:
            pages[src] = list(ts)[:4]

    d["note"] = (
        "v121: 신규 5편(오만·자바·시애틀·발트 3국·갈라파고스)과 v116~v120 미색인 가이드를, "
        "색인된 인기 페이지의 '이 주제 더 보기' 카드에서 이어 주는 내부 링크 목록. 키는 색인된 페이지의 슬러그, "
        "값은 끌어올릴 글 슬러그(최대 4개 표시). 출처: Search Console 페이지 보고서 + 2026-12-20 site:trippick.pages.dev 확인 + "
        "deploy_site 링크 그래프 계산(2026-12-20)."
    )
    d["basis"] = (
        "2026-12-20 갱신: 기존 65개 소스는 v120 상태 그대로 두고(4개가 안 찬 5개에만 1개씩 추가), 주제가 맞는 21개를 새 소스로 추가 "
        f"(총 {len(pages)}개). 신규 5편과 미색인 6편(venice·canada-eta·munich·los-angeles·tromso·san-francisco)이 각각 3개 이상 소스에서 카드로 연결."
    )
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    targets: dict[str, list[str]] = {}
    for src, ts in pages.items():
        for t in ts:
            targets.setdefault(t, []).append(src)
    print(f"소스 {len(pages)}개 · 대상 {len(targets)}개 · 카드 링크 {sum(len(v) for v in pages.values())}건")
    for s in (OM, JV, SE, BA, EC, VEN, ETA, MUN, LAX, TRO, SFO):
        n = len(targets.get(s, []))
        print(f"  {'OK ' if n >= 3 else 'LOW'} {s} ← {n}개: {targets.get(s, [])}")
    over = [s for s, ts in pages.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
    if over:
        print("  ! 4개 초과·중복:", over)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
