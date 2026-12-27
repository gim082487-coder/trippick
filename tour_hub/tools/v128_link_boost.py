#!/usr/bin/env python3
"""v128: link_boost.json 확장 — 신규 5편 소스 추가 + 각 편 유입 소스 4개 이상 연결(카드당 4개 이하·중복 0).

    python3 tools/v128_link_boost.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

CL = "chile-santiago-atacama-6n8d-guide"
DO = "dominican-republic-punta-cana-santo-domingo-5n7d-guide"
CR = "costa-rica-san-jose-arenal-monteverde-6n8d-guide"
GR = "greece-athens-delphi-meteora-6n7d-guide"
JP = "japan-wakayama-koyasan-kumano-3n4d-guide"

NEW_SRC = {
    # 신규 5편 자체가 소스
    CL: ["argentina-buenos-aires-iguazu-6n8d-guide", "peru-lima-cusco-machu-picchu-5n7d-guide",
         "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "travel-insurance-guide"],
    DO: ["cuba-havana-varadero-5n7d-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide",
         "usa-miami-key-west-4n5d-guide", "us-esta-application-guide"],
    CR: ["mexico-city-4n5d-teotihuacan-cdmx-guide", "colombia-bogota-cartagena-5n7d-guide",
         "ecuador-galapagos-quito-6n8d-guide", "travel-insurance-guide"],
    GR: ["athens-santorini-5n7d-guide", "greece-crete-rhodes-5n7d-guide",
         "italy-rome-florence-venice", "travel-insurance-guide"],
    JP: ["osaka-kyoto-3n4d", "kyoto-2n3d-course-budget",
         "japan-ic-card", "japan-shinkansen-jr-pass-guide"],
    # 기존 소스 빈 자리 채우기 — 칠레 4, 도미니카 5, 코스타리카 6, 그리스 7, 와카야마 10
    "us-b1b2-visa-interview-guide": [CL, DO],
    "solo-vs-couple-travel-budget": [CR],
    "hotel-booking-timing-refund-tips": [GR, JP],
    "jet-lag-adjustment-3day-plan-guide": [CL],
    "overseas-accident-liability-police-report-guide": [DO, CR],
    "overseas-sick-hospital-insurance-claim": [GR],
    "travel-hacks-hotel-flight-restaurant": [CL, JP],
    "tourist-tax-accommodation-fee-guide": [GR, JP],
    "parents-overseas-trip-destinations-budget-guide": [GR, CR],
    "winter-travel-destinations": [DO, CR],
    "seollal-2027-overseas-trip-guide": [DO],
    "airline-seat-selection-tips-guide": [DO],
    "dutyfree-pickup-counter-guide": [GR, JP],
    "travel-medication-rules-guide": [CR, JP],
    "airline-ticket-cancellation-refund-fee-guide": [CL, GR],
    "roaming-plan-vs-esim-family-guide": [CR, JP],
    "incheon-airport-fast-track-t1-t2-guide": [JP],
    "incheon-airport-smartpass-lounge": [GR],
    "osaka-hankyu-hanshin-pass-vs-icoca-guide": [JP],
    "osaka-travel-tips-mistake-prevention-guide": [JP],
    "osaka-usj-transfer": [JP],
}


def main() -> int:
    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v128pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v128pre")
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
    d["basis"] = (d.get("basis") or "") + " · 2026-12-27 v128 신규 5편(칠레·도미니카공화국·코스타리카·그리스·와카야마) 소스 추가"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    inc = {s: sum(1 for ts in pages.values() if s in ts) for s in (CL, DO, CR, GR, JP)}
    print(f"link_boost 소스 {len(pages)}개 (+{added}) · 신규 유입 {inc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
