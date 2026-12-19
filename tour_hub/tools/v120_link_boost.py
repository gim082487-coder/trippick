#!/usr/bin/env python3
"""v120: data/link_boost.json 확장 — 신규 5편과 v115~v119 미색인 가이드를 색인된 인기 페이지 카드에서 잇는다.

    python3 tools/v120_link_boost.py

- 기존 51개 소스의 목록은 그대로 둔다(v119 회차 검증이 특정 소스-대상 조합을 본다).
- 주제가 맞는 색인 후보 페이지 13개를 새 소스로 추가하고(2개는 대상만 보강), 각 카드에 최대 4개를 넣는다.
- 신규 5편(우유니·샤먼·부탄·보라보라·탄자니아)과 v115~v119 신규(조지아·알마티·도하·튀르키예·멕시코시티 등)를 함께 연결.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

UY = "bolivia-uyuni-salt-flat-5n7d-la-paz-guide"
XM = "xiamen-gulangyu-2n3d-guide"
BT = "bhutan-6n7d-paro-thimphu-punakha-guide"
BB = "bora-bora-tahiti-5n7d-guide"
TZ = "tanzania-serengeti-ngorongoro-6n8d-guide"

NEW_SOURCE = {
    "maldives-resort-transfer-budget": [BB, "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", TZ,
                                         "turkey-pamukkale-ephesus-izmir-guide"],
    "honeymoon-destinations-budget-guide": [BB, "turkey-pamukkale-ephesus-izmir-guide",
                                            "mexico-city-4n5d-teotihuacan-cdmx-guide",
                                            "georgia-tbilisi-kazbegi-4n5d-guide"],
    "peru-lima-cusco-machu-picchu-5n7d-guide": [UY, "cape-town-south-africa-5n7d-table-mountain-guide",
                                                "sri-lanka-5n7d-colombo-kandy-ella-galle-guide",
                                                "mexico-city-4n5d-teotihuacan-cdmx-guide"],
    "china-visa-free-alipay-wechat-pay-guide": [XM, "hangzhou-2n3d-westlake-highspeed-rail-guide",
                                                 "shanghai-2n3d-3n4d-course",
                                                 "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    "weekend-overseas-trip-guide": [XM, "yokohama-1n2d-minatomirai-daytrip-guide",
                                     "taipei-3n4d-course-budget",
                                     "tsushima-1n2d-ferry-hitakatsu-izuhara-guide"],
    "shanghai-2n3d-3n4d-course": [XM, "hangzhou-2n3d-westlake-highspeed-rail-guide", "beijing-3n4d-course",
                                   "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    "nepal-6n8d-kathmandu-pokhara-annapurna-guide": [BT, "india-golden-triangle-delhi-agra-jaipur-5n7d-guide",
                                                     "sri-lanka-5n7d-colombo-kandy-ella-galle-guide",
                                                     "georgia-tbilisi-kazbegi-4n5d-guide"],
    "fuji-yoshida-trail-2027-reservation-guide": [BT, "tromso-aurora-norway-3n4d-guide",
                                                   "almaty-kazakhstan-3n4d-guide",
                                                   "japan-travel-tips-2026-essentials-guide"],
    "kenya-masai-mara-safari-6n8d-guide": [TZ, "cape-town-south-africa-5n7d-table-mountain-guide",
                                            "morocco-marrakech-fes-sahara-6n8d-guide", UY],
    "cape-town-south-africa-5n7d-table-mountain-guide": [TZ, UY,
                                                        "kenya-masai-mara-safari-6n8d-guide",
                                                        "sri-lanka-5n7d-colombo-kandy-ella-galle-guide"],
    "morocco-marrakech-fes-sahara-6n8d-guide": [TZ, "egypt-cairo-luxor-tour-guide",
                                                 "cape-town-south-africa-5n7d-table-mountain-guide",
                                                 "kenya-masai-mara-safari-6n8d-guide"],
    "hawaii-oahu-5n7d-course": [BB, "orlando-5n7d-disney-universal-epic-guide",
                                 "los-angeles-3n4d-course-budget", "guam-4n5d-course"],
    "newzealand-south-island-queenstown-milford": [BB, "sydney-4n5d-course",
                                                    "cairns-great-barrier-reef-kuranda-3n4d-guide",
                                                    "guam-vs-saipan-comparison"],
    "overseas-trip-budget-tiers-guide": [BB, UY, TZ, BT],
    "passport-six-month-validity-country-guide": [BT, TZ, UY, XM],
    "dubai-stopover-3n4d-guide": ["doha-stopover-1n2d-qatar-guide", "almaty-kazakhstan-3n4d-guide",
                                   "turkey-pamukkale-ephesus-izmir-guide",
                                   "georgia-tbilisi-kazbegi-4n5d-guide"],
}


def main() -> int:
    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v120pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v120pre")
    d = json.loads(p.read_text(encoding="utf-8"))
    pages = d["pages"]
    added = 0
    for src, slugs in NEW_SOURCE.items():
        if src in pages:
            cur = [s for s in slugs if s not in pages[src]]
            pages[src] = (cur + list(pages[src]))[:4]
        else:
            pages[src] = list(slugs)[:4]
        added += len(slugs)
    d["note"] = (
        "v120: 신규 5편(볼리비아 우유니·샤먼·부탄·보라보라·탄자니아)과 v115~v119 신규 가이드를, "
        "색인된 인기 페이지의 '이 주제 더 보기' 카드에서 이어 주는 내부 링크 목록. 키는 색인된 페이지의 슬러그, "
        "값은 끌어올릴 글 슬러그(최대 4개 표시). 출처: Search Console 페이지 보고서(2026-12-14) + "
        "2026-12-19 site:trippick.pages.dev ~145건 확인 + deploy_site 링크 그래프 계산(2026-12-19)."
    )
    d["basis"] = (
        "2026-12-19 갱신: 기존 51개 소스는 v119 상태 그대로 유지하고, 주제가 맞는 색인 후보 13개를 새 소스로 추가 "
        f"(총 {len(pages)}개). 신규 5편은 각각 3개 이상 소스에서 카드로 연결되고, v115~v119 미색인 대상도 함께 유지."
    )
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    targets = {}
    for src, ts in pages.items():
        for t in ts:
            targets.setdefault(t, []).append(src)
    print(f"소스 {len(pages)}개 · 대상 {len(targets)}개 · 신규 연결 {added}건")
    for s in (UY, XM, BT, BB, TZ):
        print(f"  · {s} ← {len(targets.get(s, []))}개: {targets.get(s, [])}")
    over = [s for s, ts in pages.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
    if over:
        print("  ! 4개 초과·중복:", over)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
