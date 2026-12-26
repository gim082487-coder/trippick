#!/usr/bin/env python3
"""v127: link_boost.json 확장 — 신규 5편으로 유입 소스 연결(카드당 4개 이하·중복 0).

    python3 tools/v127_link_boost.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

AR = "argentina-buenos-aires-iguazu-6n8d-guide"
CU = "cuba-havana-varadero-5n7d-guide"
YN = "china-yunnan-lijiang-dali-4n5d-guide"
LA = "laos-vientiane-vang-vieng-3n4d-guide"
PE = "australia-perth-fremantle-rottnest-4n5d-guide"

NEW_SRC = {
    # 신규 5편 자체가 소스
    AR: ["brazil-rio-iguazu-5n7d-guide", "peru-lima-cusco-machu-picchu-5n7d-guide",
         "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "colombia-bogota-cartagena-5n7d-guide"],
    CU: ["mexico-city-4n5d-teotihuacan-cdmx-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide",
         "colombia-bogota-cartagena-5n7d-guide", "us-esta-application-guide"],
    YN: ["chengdu-3n4d-course-guide", "xian-terracotta-3n4d-guide",
         "guilin-yangshuo-longji-3n4d-guide", "china-hainan-sanya-4n5d-guide"],
    LA: ["luang-prabang-4n5d-guide", "chiang-mai-3n4d-course",
         "hanoi-halong-3n4d-course", "siem-reap-angkor-wat-3n4d-guide"],
    PE: ["sydney-4n5d-course", "melbourne-sydney-6n7d-guide",
         "goldcoast-brisbane-4n5d-course", "cairns-great-barrier-reef-kuranda-3n4d-guide"],
    # 아르헨티나·쿠바 — 장거리·남미 준비 글
    "us-b1b2-visa-interview-guide": [CU, AR],
    "us-esta-application-guide": [CU, AR],
    "solo-vs-couple-travel-budget": [AR, CU, PE],
    "hotel-booking-timing-refund-tips": [AR],
    "jet-lag-adjustment-3day-plan-guide": [AR, CU, PE],
    "overseas-accident-liability-police-report-guide": [AR, CU],
    "overseas-sick-hospital-insurance-claim": [AR, CU, PE],
    "travel-hacks-hotel-flight-restaurant": [AR],
    "tourist-tax-accommodation-fee-guide": [AR, CU],
    "parents-overseas-trip-destinations-budget-guide": [AR, PE],
    "winter-travel-destinations": [AR, PE],
    "seollal-2027-overseas-trip-guide": [AR, CU, PE],
    "working-holiday-visa-countries-application-guide": [AR, PE],
    "airline-seat-selection-tips-guide": [CU, AR, PE],
    "dutyfree-pickup-counter-guide": [CU],
    "travel-medication-rules-guide": [CU],
    "airline-ticket-cancellation-refund-fee-guide": [CU, PE],
    "roaming-plan-vs-esim-family-guide": [CU, PE],
    # 윈난 — 중국·홍콩·마카오 글
    "guilin-yangshuo-longji-3n4d-guide": [YN],
    "zhangjiajie-special-terms": [YN],
    "macau-1n2d-ferry-bus-guide": [YN],
    "hongkong-octopus-ael-guide": [YN],
    "hongkong-christmas-newyear-fireworks-guide": [YN],
    "hongkong-macau-ferry-turbojet-cotai-guide": [YN],
    "hongkong-airport-express-ael-vs-bus-guide": [YN],
    "hongkong-disneyland-ticket-premier-access-guide": [YN],
    # 라오스 — 동남아 글
    "luang-prabang-4n5d-guide": [LA],
    "chiang-mai-3n4d-course": [LA],
    "bangkok-3n4d-course": [LA],
    "hanoi-halong-3n4d-course": [LA],
    "ho-chi-minh-3n4d-course-guide": [LA],
    "krabi-3n4d-guide": [LA],
    "phuket-3n4d-budget": [LA],
    "siem-reap-angkor-wat-3n4d-guide": [LA],
    "southeast-asia-rental-car-license-guide": [LA],
    "chiangmai-bangkok-cool-season-guide": [LA],
    "thai-songkran-chiangmai-bangkok-guide": [LA],
    "koh-samui-ang-thong-3n4d-guide": [LA],
    "bangkok-3n4d-budget": [LA],
    # 퍼스 — 호주·장거리 준비 글
    "cairns-great-barrier-reef-kuranda-3n4d-guide": [PE],
    "international-driving-permit-guide": [PE],
    "lcc-baggage-fee-saving-tips-guide": [PE],
    "hotel-loyalty-points-free-night-guide": [PE],
}

# 카드가 그려지려면 대상이 2개 이상이어야 한다(boost_guides: len(items) < 2 → 빈 문자열)
SECOND = {
    "hotel-booking-timing-refund-tips": PE,
    "travel-hacks-hotel-flight-restaurant": PE,
    "dutyfree-pickup-counter-guide": PE,
    "travel-medication-rules-guide": LA,
    "guilin-yangshuo-longji-3n4d-guide": "china-hainan-sanya-4n5d-guide",
    "zhangjiajie-special-terms": "chengdu-3n4d-course-guide",
    "macau-1n2d-ferry-bus-guide": "hongkong-macau-3n4d-course",
    "hongkong-octopus-ael-guide": "hongkong-macau-3n4d-course",
    "hongkong-christmas-newyear-fireworks-guide": "hongkong-macau-3n4d-course",
    "hongkong-macau-ferry-turbojet-cotai-guide": "hongkong-macau-3n4d-course",
    "hongkong-airport-express-ael-vs-bus-guide": "hongkong-macau-3n4d-course",
    "hongkong-disneyland-ticket-premier-access-guide": "hongkong-macau-3n4d-course",
    "luang-prabang-4n5d-guide": "chiang-mai-3n4d-course",
    "chiang-mai-3n4d-course": "chiangmai-bangkok-cool-season-guide",
    "bangkok-3n4d-course": "bangkok-3n4d-budget",
    "hanoi-halong-3n4d-course": "ho-chi-minh-3n4d-course-guide",
    "ho-chi-minh-3n4d-course-guide": "hanoi-halong-3n4d-course",
    "krabi-3n4d-guide": "phuket-3n4d-budget",
    "phuket-3n4d-budget": "krabi-3n4d-guide",
    "siem-reap-angkor-wat-3n4d-guide": "bangkok-3n4d-course",
    "southeast-asia-rental-car-license-guide": "chiang-mai-3n4d-course",
    "chiangmai-bangkok-cool-season-guide": "chiang-mai-3n4d-course",
    "thai-songkran-chiangmai-bangkok-guide": "bangkok-3n4d-course",
    "koh-samui-ang-thong-3n4d-guide": "krabi-3n4d-guide",
    "bangkok-3n4d-budget": "bangkok-3n4d-course",
    "cairns-great-barrier-reef-kuranda-3n4d-guide": "sydney-4n5d-course",
    "international-driving-permit-guide": "sydney-australia-travel-tips-essentials-guide",
    "lcc-baggage-fee-saving-tips-guide": "sydney-4n5d-course",
    "hotel-loyalty-points-free-night-guide": "sydney-4n5d-course",
}
for _s, _ts in list(NEW_SRC.items()):
    if len(_ts) == 1 and _s in SECOND and SECOND[_s] not in _ts:
        NEW_SRC[_s] = _ts + [SECOND[_s]]


def main() -> int:
    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v127pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v127pre")
    d = json.loads(p.read_text(encoding="utf-8"))
    pages = d["pages"]
    guides = {g["slug"] for g in json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]}
    hubs = {h["slug"] for h in json.loads((DATA / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    known = guides | hubs

    added, skipped = 0, []
    for src, targets in NEW_SRC.items():
        if src not in known:
            skipped.append(src)
            continue
        if src in pages:
            # 이미 소스면 빈 자리만 채운다 (4개 이하 유지)
            for t in targets:
                if t not in pages[src] and len(pages[src]) < 4:
                    pages[src].append(t)
            continue
        pages[src] = list(dict.fromkeys(targets))[:4]
        added += 1
    bad_t = [t for ts in pages.values() for t in ts if t not in known]
    over = [s for s, ts in pages.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
    if skipped:
        print("! 없는 소스:", skipped)
    if bad_t:
        raise SystemExit(f"! 없는 타깃: {sorted(set(bad_t))[:10]}")
    if over:
        raise SystemExit(f"! 카드 초과·중복: {over[:10]}")
    d["note"] = d.get("note", "")[:0] + (d.get("note") or "")
    d["basis"] = (d.get("basis") or "") + " · 2026-12-26 v127 신규 5편(아르헨티나·쿠바·윈난·라오스·퍼스) 소스 추가"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    inc = {s: sum(1 for ts in pages.values() if s in ts) for s in (AR, CU, YN, LA, PE)}
    print(f"link_boost 소스 {len(pages)}개 (+{added}) · 신규 유입 {inc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
