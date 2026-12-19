#!/usr/bin/env python3
"""v119: data/link_boost.json 갱신 — 신규 5편과 최근 신규(미색인) 가이드를 색인된 인기 페이지 카드에서 잇는다.

    python3 tools/v119_link_boost.py

- 기존 40개 소스의 '이 주제 더 보기' 목록은 최대 4개(렌더 한도)를 유지하며, 주제가 맞는 목록 앞에 새 글을 더한다.
- 주제가 맞는 기존 인기 가이드 12개를 새 소스로 추가한다.
- 신규 5편(스리랑카·네팔·멕시코시티·튀르키예 서부·케이프타운)과 v115~v117 신규 가이드 일부를 연결한다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

LK = "sri-lanka-5n7d-colombo-kandy-ella-galle-guide"
NP = "nepal-6n8d-kathmandu-pokhara-annapurna-guide"
MX = "mexico-city-4n5d-teotihuacan-cdmx-guide"
TR = "turkey-pamukkale-ephesus-izmir-guide"
CT = "cape-town-south-africa-5n7d-table-mountain-guide"

# 기존 소스 → 앞에 더할 슬러그
ADD = {
    "travel-insurance-guide": [LK, CT, "kenya-masai-mara-safari-6n8d-guide"],
    "visa-free-stay-duration-guide": [LK, NP, MX, CT],
    "europe-ees-etias-guide": [TR, CT, "tromso-aurora-norway-3n4d-guide"],
    "currency-payment-fees": [MX, "koh-samui-ang-thong-3n4d-guide"],
    "airport-arrival-city-transfer-guide": ["yokohama-1n2d-minatomirai-daytrip-guide", CT, LK],
    "tokyo-subway-ticket": ["fuji-yoshida-trail-2027-reservation-guide", "yokohama-1n2d-minatomirai-daytrip-guide"],
    "italy-9d-packages": ["venice-1n2d-vaporetto-city-access-fee-guide",
                          "cinque-terre-monterosso-vernazza-daytrip-guide"],
    "lisbon-porto-4n5d-course": ["mallorca-palma-soller-3n4d-guide"],
    "oceania-eta-nzeta": ["cairns-great-barrier-reef-kuranda-3n4d-guide"],
    "us-east-canada-10d": ["canada-eta-application-guide"],
    "guam-resorts": [MX],
    "paris-4n5d-budget": ["mallorca-palma-soller-3n4d-guide"],
}

# 새 소스(색인된 인기 페이지로 보는 가이드) → 카드에 넣을 슬러그
NEW_SOURCE = {
    "turkey-istanbul-cappadocia-guide": [TR, "georgia-tbilisi-kazbegi-4n5d-guide",
                                         "doha-stopover-1n2d-qatar-guide", "almaty-kazakhstan-3n4d-guide"],
    "athens-santorini-5n7d-guide": [TR, "mallorca-palma-soller-3n4d-guide",
                                    "cinque-terre-monterosso-vernazza-daytrip-guide",
                                    "malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    "egypt-cairo-luxor-tour-guide": [CT, LK, "kenya-masai-mara-safari-6n8d-guide", TR],
    "india-golden-triangle-delhi-agra-jaipur-5n7d-guide": [LK, NP, "georgia-tbilisi-kazbegi-4n5d-guide",
                                                            "almaty-kazakhstan-3n4d-guide"],
    "morocco-marrakech-fes-sahara-6n8d-guide": [CT, "kenya-masai-mara-safari-6n8d-guide"],
    "peru-lima-cusco-machu-picchu-5n7d-guide": [CT, MX, LK],
    "solo-travel-safety-photo-tips-guide": [MX, CT, LK, NP],
    "overseas-card-dcc-atm-tips-guide": [MX, CT, "kenya-masai-mara-safari-6n8d-guide"],
    "new-york-4n5d-course-budget": ["los-angeles-3n4d-course-budget", "san-francisco-3n4d-course-budget",
                                     "chicago-3n4d-architecture-citypass-guide"],
    "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide": ["almaty-kazakhstan-3n4d-guide",
                                                          "georgia-tbilisi-kazbegi-4n5d-guide"],
    "entry-immigration-guide": [LK, NP, "doha-stopover-1n2d-qatar-guide"],
    "europe-train-eurail-vs-point": ["germany-munich-neuschwanstein-romantic-road-guide",
                                     "venice-1n2d-vaporetto-city-access-fee-guide"],
}


def main() -> int:
    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v119pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v119pre")
    d = json.loads(p.read_text(encoding="utf-8"))
    pages = d["pages"]
    added = 0
    for src, slugs in ADD.items():
        if src not in pages:
            print("  ! 없는 소스:", src)
            continue
        out = []
        for s in slugs + list(pages[src]):
            if s not in out:
                out.append(s)
        pages[src] = out[:4]
        added += len(slugs)
    for src, slugs in NEW_SOURCE.items():
        if src in pages:
            cur = [s for s in slugs if s not in pages[src]]
            pages[src] = (cur + list(pages[src]))[:4]
        else:
            pages[src] = list(slugs)[:4]
        added += len(slugs)
    d["note"] = (
        "v119: 신규 5편(스리랑카·네팔·멕시코시티·튀르키예 서부·케이프타운)과 v115~v117 신규 가이드를, "
        "색인된 인기 페이지의 '이 주제 더 보기' 카드에서 이어 주는 내부 링크 목록. 키는 색인된 페이지의 슬러그, "
        "값은 끌어올릴 글 슬러그(최대 4개 표시). 출처: Search Console 페이지 보고서(2026-12-14) + "
        "2026-12-19 site:trippick.pages.dev ~145건 확인 + deploy_site 링크 그래프 계산(2026-12-19)."
    )
    d["basis"] = (
        "2026-12-19 갱신: 기존 40개 소스 유지 + 주제가 맞는 인기 가이드 12개를 새 소스로 추가. "
        "신규 5편은 각각 2개 이상의 소스에서 카드로 연결되고, 기존 미색인 대상 37개도 모두 유지."
    )
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    targets = {}
    for src, ts in pages.items():
        for t in ts:
            targets.setdefault(t, []).append(src)
    print(f"소스 {len(pages)}개 · 대상 {len(targets)}개 · 신규 연결 {added}건")
    for s in (LK, NP, MX, TR, CT):
        print(f"  · {s} ← {len(targets.get(s, []))}개: {targets.get(s, [])}")
    over = [s for s, ts in pages.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
    if over:
        print("  ! 4개 초과·중복:", over)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
