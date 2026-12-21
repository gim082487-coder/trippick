#!/usr/bin/env python3
"""v122: data/link_boost.json 확장 — 신규 5편·/prague 허브·GSC 미색인 가이드를 색인된 페이지 카드에서 잇는다.

    python3 tools/v122_link_boost.py

- 기존 86개 소스의 카드 목록은 그대로 둔다(카드가 4개 안 찬 4개 소스에만 1개씩 덧붙임 — v117~v121 검증의 조합 유지).
- 주제가 맞는 페이지 23개를 새 소스로 추가한다(최대 4개씩).
- 대상:
  · 신규 5편(마데이라·튀니지·알바니아·알래스카·사우디) 각 5개 이상 소스
  · /prague 도시 허브(카드 대상으로 허브 허용 — build_pages.boost_guides) 8개 소스
  · 2026-12-21 GSC 스캔에서 미색인으로 확인된 가이드 중 카드가 적은 편(후지요시다 등) 보강
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

MD = "madeira-funchal-pico-arieiro-4n5d-guide"
TN = "tunisia-tunis-carthage-sahara-4n5d-guide"
AL = "albania-tirana-berat-saranda-ksamil-4n5d-guide"
AK = "alaska-aurora-fairbanks-anchorage-5n7d-guide"
SA = "saudi-jeddah-alula-hegra-4n5d-guide"
PR = "prague"  # 도시 허브(/prague.html)

FUJI = "fuji-yoshida-trail-2027-reservation-guide"
YOKO = "yokohama-1n2d-minatomirai-daytrip-guide"
DOHA = "doha-stopover-1n2d-qatar-guide"
TSU = "tsushima-1n2d-ferry-hitakatsu-izuhara-guide"
OMAN = "oman-muscat-wahiba-nizwa-3n4d-guide"

# 기존 소스 중 카드가 4개 안 찬 것에 1개씩 덧붙임
APPEND = {
    "lisbon-porto-4n5d-course": [MD],
    "spain-barcelona-madrid": [MD],
    "spain-portugal-9-vs-11": [MD],
    "busan-haeundae-gwangalli-2d": [TSU],
}

NEW_SOURCE = {
    # 마데이라·포르투갈·유럽 입국·쇼핑
    "europe-pickpocket-tax-refund-guide": [MD, PR, AL, "europe-shopping-tax-refund"],
    "europe-shopping-tax-refund": [MD, PR, AL, "europe-pickpocket-tax-refund-guide"],
    "europe-christmas-market-winter-course": [PR, MD, "vienna-3n4d-course-budget-guide",
                                              "budapest-3n4d-course-nightview-guide"],
    "mallorca-palma-soller-3n4d-guide": [MD, "lisbon-porto-4n5d-course",
                                         "spain-andalusia-seville-granada", "europe-shopping-tax-refund"],
    "travel-card-fees-comparison": [PR, TN, MD, SA],
    # 프라하 허브·중부 유럽
    "poland-krakow-warsaw-auschwitz-3n4d-guide": [PR, "vienna-3n4d-course-budget-guide",
                                                  "budapest-3n4d-course-nightview-guide",
                                                  "baltic-riga-vilnius-tallinn-4n5d-guide"],
    "budapest-3n4d-course-nightview-guide": [PR, AL, "dubrovnik-split-plitvice-croatia-course",
                                             "vienna-3n4d-course-budget-guide"],
    # 알바니아·발칸·지중해
    "dubrovnik-split-plitvice-croatia-course": [AL, PR, "slovenia-ljubljana-bled-postojna-2n3d-guide",
                                                "budapest-3n4d-course-nightview-guide"],
    "slovenia-ljubljana-bled-postojna-2n3d-guide": [AL, PR, "dubrovnik-split-plitvice-croatia-course",
                                                    "vienna-3n4d-course-budget-guide"],
    "georgia-tbilisi-kazbegi-4n5d-guide": [AL, TN, "turkey-pamukkale-ephesus-izmir-guide",
                                           "almaty-kazakhstan-3n4d-guide"],
    "malta-valletta-gozo-blue-lagoon-3n4d-guide": [TN, AL, "athens-santorini-5n7d-guide",
                                                   "dubrovnik-split-plitvice-croatia-course"],
    # 튀니지·사우디·중동
    "jordan-amman-petra-wadi-rum-5n7d-guide": [SA, TN, "abu-dhabi-1n2d-daytrip-louvre-guide",
                                               "turkey-pamukkale-ephesus-izmir-guide"],
    "abu-dhabi-1n2d-daytrip-louvre-guide": [SA, TN, DOHA, "dubai-stopover-3n4d-guide"],
    "doha-stopover-1n2d-qatar-guide": [SA, "abu-dhabi-1n2d-daytrip-louvre-guide",
                                       OMAN, "turkey-pamukkale-ephesus-izmir-guide"],
    "oman-muscat-wahiba-nizwa-3n4d-guide": [SA, DOHA, "jordan-amman-petra-wadi-rum-5n7d-guide",
                                            "turkey-pamukkale-ephesus-izmir-guide"],
    "travel-packing-minimalist-checklist-guide": [SA, AK, TN, PR],
    "esim-roaming-insurance-guide": [SA, TN, AL, MD],
    # 알래스카·북미
    "us-esta-application-guide": [AK, "canada-eta-application-guide",
                                  "seattle-3n4d-rainier-course-budget", "los-angeles-3n4d-course-budget"],
    "vancouver-victoria-4n5d-course-guide": [AK, "canada-eta-application-guide",
                                             "seattle-3n4d-rainier-course-budget", "canada-banff-rockies-course"],
    "chicago-3n4d-architecture-citypass-guide": [AK, "canada-eta-application-guide",
                                                 "new-york-4n5d-course-budget", "los-angeles-3n4d-course-budget"],
    "canada-eta-application-guide": [AK, "seattle-3n4d-rainier-course-budget",
                                     "canada-banff-rockies-course", "vancouver-victoria-4n5d-course-guide"],
    "seattle-3n4d-rainier-course-budget": [AK, "canada-eta-application-guide",
                                           "vancouver-victoria-4n5d-course-guide", "hawaii-oahu-5n7d-course"],
    # 일본(후지요시다·요코하마 보강)
    "tokyo-fuji-tour": [FUJI, YOKO, "shizuoka-fuji-view-2n3d-guide", "tokyo-3n4d-course-budget"],
    "hakone-kawaguchiko-fuji-onsen-course": [FUJI, YOKO, "tokyo-3n4d-course-budget", "tokyo-fuji-tour"],
    "tokyo-3n4d-course-budget": [FUJI, YOKO, "tokyo-fuji-tour", "tokyo-subway-ticket"],
}


def main() -> int:
    guides = {x["slug"] for x in json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]}
    hub_slugs = {c["slug"] for c in json.loads((DATA / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    valid_targets = guides | hub_slugs

    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v122pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v122pre")
    d = json.loads(p.read_text(encoding="utf-8"))
    pages = d["pages"]

    bad = [s for s in list(NEW_SOURCE) + list(APPEND) if s not in guides]
    bad += [t for ts in list(NEW_SOURCE.values()) + list(APPEND.values()) for t in ts if t not in valid_targets]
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
            print(f"  ! 이미 소스: {src} → 건너뜀")
            continue
        pages[src] = list(ts)[:4]

    d["note"] = (
        "v122: 신규 5편(마데이라·튀니지·알바니아·알래스카·사우디)과 /prague 도시 허브, "
        "GSC 미색인 가이드를 색인된 인기 페이지의 '이 주제 더 보기' 카드에서 이어 주는 내부 링크 목록. "
        "키는 색인된 페이지의 슬러그, 값은 끌어올릴 글 슬러그 또는 도시 허브 슬러그(최대 4개 표시). "
        "출처: Search Console 페이지 보고서(2026-12-21 아침 스캔) + site:trippick.pages.dev 확인 + deploy_site 링크 그래프 계산(2026-12-21)."
    )
    d["basis"] = (
        "2026-12-21 갱신: 기존 86개 소스의 목록은 그대로 두고(4개가 안 찬 4개에만 1개씩 추가), "
        f"주제가 맞는 {len(NEW_SOURCE)}개를 새 소스로 추가 (총 {len(pages)}개). "
        "신규 5편과 /prague 허브, 미색인 보강(후지요시다·요코하마·도하·쓰시마)이 각각 4개 이상 소스에서 카드로 연결."
    )
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    targets: dict[str, list[str]] = {}
    for src, ts in pages.items():
        for t in ts:
            targets.setdefault(t, []).append(src)
    print(f"소스 {len(pages)}개 · 대상 {len(targets)}개 · 카드 링크 {sum(len(v) for v in pages.values())}건")
    for s in (MD, TN, AL, AK, SA, PR, FUJI, YOKO, DOHA, TSU):
        n = len(targets.get(s, []))
        print(f"  {'OK ' if n >= 4 else 'LOW'} {s} ← {n}개: {targets.get(s, [])}")
    over = [s for s, ts in pages.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
    if over:
        print("  ! 4개 초과·중복:", over)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
