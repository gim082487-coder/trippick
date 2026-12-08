#!/usr/bin/env python3
"""v104 감사 2차 — related 6편 미만 19편을 6편 이상으로 올린다(같은 카테고리 이웃 + 역링크).

    python3 tools/apply_v104_audit2.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

ADD = {
    "tongyeong-geoje-2d": ["sokcho-yangyang-2d", "daebudo-daytrip-1n2d-course"],
    "airline-ticket-cancellation-refund-fee-guide": ["flight-layover-transit-tips-guide"],
    "athens-santorini-5n7d-guide": ["dubrovnik-split-plitvice-croatia-course"],
    "chiangmai-doi-inthanon-national-park-tour-guide": ["chiang-mai-3n4d-course"],
    "credit-card-travel-insurance-benefit-guide": ["overseas-card-payment-exchange-rate-guide"],
    "eu-west-4countries-10d": ["switzerland-jungfrau-zermatt-pass"],
    "guam-dolphin-watching-underwater-world-guide": ["saipan-3n4d-course-budget"],
    "jeonju-hanok-food-2d": ["daebudo-daytrip-1n2d-course"],
    "lisbon-porto-4n5d-course": ["madrid-toledo-segovia-3n4d-course"],
    "long-stay-working-holiday-travel-insurance-guide": ["overseas-sick-hospital-insurance-claim"],
    "nhatrang-vinwonders-cable-car-ticket-guide": ["nha-trang-dalat-3n4d-course"],
    "overseas-card-payment-exchange-rate-guide": ["credit-card-travel-insurance-benefit-guide"],
    "passport-six-month-validity-country-guide": ["us-esta-application-guide"],
    "roaming-plan-vs-esim-family-guide": ["travel-card-packing-guide"],
    "rovaniemi-aurora-santa-3n4d-guide": ["europe-christmas-market-winter-course"],
    "shirakawago-winter-lightup-2027-guide": ["sapporo-snow-festival-2027-guide"],
    "siem-reap-angkor-wat-3n4d-guide": ["luang-prabang-4n5d-guide"],
    "usj-express-pass": ["tokyo-disneysea-fantasy-springs-dpa-guide"],
    "visit-japan-web-guide": ["japan-travel-apps-qr-checklist-guide"],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v104audit2").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v104audit2")
    g = json.loads(gp.read_text(encoding="utf-8"))
    by = {x["slug"]: x for x in g["guides"]}
    for slug, adds in ADD.items():
        if slug not in by:
            print("  ! 없는 가이드:", slug)
            continue
        rel = by[slug].setdefault("related", [])
        for a in adds:
            if a not in by:
                print("  ! 없는 이웃:", a)
                continue
            if a not in rel:
                rel.append(a)
            if slug not in by[a]["related"]:
                by[a].setdefault("related", []).insert(0, slug)
    for x in g["guides"]:
        x["related"] = list(dict.fromkeys(x.get("related") or []))
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    low = sorted((len(x["related"]), x["slug"]) for x in g["guides"] if len(x["related"]) < 6)
    print("related 6편 미만:", low if low else "없음")
    print("related 최소 5편:", sorted((len(x["related"]), x["slug"]) for x in g["guides"])[:5])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
