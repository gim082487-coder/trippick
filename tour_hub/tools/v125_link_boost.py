#!/usr/bin/env python3
"""v125 link_boost 확장 — 신규 5편과 관련 글이 '이 주제 더 보기' 카드에서 4개 이상 링크를 받게 한다.

    python3 tools/v125_link_boost.py

- 기존 139개 소스는 그대로 두고, 4개가 안 찬 스페인·포르투갈 비교(spain-portugal-9-vs-11, 3→4)에 알가르브 1개 추가.
- 주제가 맞는 20개를 새 소스로 추가(139→159). 신규 5편은 각각 5~9개 소스에서 카드로 연결.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LB = ROOT / "data" / "link_boost.json"

MN = "manila-tagaytay-3n4d-guide"
AN = "turkey-antalya-fethiye-4n5d-guide"
CR = "greece-crete-rhodes-5n7d-guide"
AL = "portugal-algarve-faro-lagos-4n5d-guide"
SI = "italy-sicily-palermo-catania-taormina-4n5d-guide"

APPEND = {
    "spain-portugal-9-vs-11": [AL],
}

NEW_SOURCE = {
    # 동남아 → 마닐라·따가이따이
    "cebu-3n4d-course": [MN, "boracay-3n4d-course-budget", "bohol-3n4d-course", "palawan-el-nido-coron-course"],
    "boracay-3n4d-course-budget": [MN, "cebu-3n4d-course", "palawan-el-nido-coron-course", "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    "palawan-el-nido-coron-course": [MN, "boracay-3n4d-course-budget", "cebu-3n4d-course", "southeast-asia-gift-list"],
    "bohol-3n4d-course": [MN, "cebu-3n4d-course", "boracay-3n4d-course-budget", "palawan-el-nido-coron-course"],
    "sea-grab-taxi-scam-guide": [MN, "cebu-3n4d-course", "thailand-cities-comparison-guide", "vietnam-4cities-comparison-guide"],
    "thailand-cities-comparison-guide": [MN, "sea-grab-taxi-scam-guide", "cebu-3n4d-course", "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide": [MN, "cebu-3n4d-course", "thailand-cities-comparison-guide", "vietnam-4cities-comparison-guide"],
    "southeast-asia-gift-list": [MN, "boracay-3n4d-course-budget", "thailand-cities-comparison-guide", "sea-grab-taxi-scam-guide"],
    # 튀르키예·그리스 → 안탈리아·페티예, 크레타·로도스
    "turkey-antalya-fethiye-4n5d-guide": ["turkey-istanbul-cappadocia-guide", "turkey-pamukkale-ephesus-izmir-guide", CR, "europe-ees-etias-guide"],
    "greece-crete-rhodes-5n7d-guide": [AN, "athens-santorini-5n7d-guide", "albania-tirana-berat-saranda-ksamil-4n5d-guide", "malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    "albania-tirana-berat-saranda-ksamil-4n5d-guide": [CR, AN, "athens-santorini-5n7d-guide", "malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    "tunisia-tunis-carthage-sahara-4n5d-guide": [CR, AN, "malta-valletta-gozo-blue-lagoon-3n4d-guide", "morocco-marrakech-fes-sahara-6n8d-guide"],
    # 포르투갈 → 알가르브
    "madeira-funchal-pico-arieiro-4n5d-guide": [AL, CR, "lisbon-porto-4n5d-course", "spain-andalusia-seville-granada"],
    "portugal-algarve-faro-lagos-4n5d-guide": ["lisbon-porto-4n5d-course", "madeira-funchal-pico-arieiro-4n5d-guide", "spain-andalusia-seville-granada", "spain-portugal-9-vs-11"],
    # 이탈리아 → 시칠리아
    "naples-amalfi-positano-capri-4n5d-guide": [SI, "italy-rome-florence-venice", "rome-south-italy-daytrip-guide", "malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    "venice-dolomites-northern-italy-course": [SI, "italy-rome-florence-venice", "naples-amalfi-positano-capri-4n5d-guide", "italy-florence-uffizi-duomo-ticket-guide"],
    "rome-trevi-pantheon-spanish-steps-guide": [SI, "italy-rome-florence-venice", "rome-vatican-colosseum-booking-guide", "naples-amalfi-positano-capri-4n5d-guide"],
    # 범용(유럽·렌터카·eSIM) → 신규 4편
    "europe-night-train-ryanair-guide": [CR, AN, AL, SI],
    "overseas-rental-car-deposit-insurance-guide": [AN, AL, CR, "guam-saipan-rental-car-license-guide"],
    "overseas-roaming-esim-install-troubleshooting": [MN, CR, AL, SI],
}

BOOSTED = [MN, AN, CR, AL, SI]


def main() -> int:
    data = json.loads(LB.read_text(encoding="utf-8"))
    pages: dict[str, list[str]] = data["pages"]
    slugs = {x["slug"] for x in json.loads((ROOT / "data" / "guides.json").read_text(encoding="utf-8"))["guides"]}
    hubs = {c["slug"] for c in json.loads((ROOT / "data" / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    slugs |= hubs
    if not (ROOT / "data" / "link_boost.json.bak-v125pre").exists():
        shutil.copy2(LB, ROOT / "data" / "link_boost.json.bak-v125pre")

    for src, add in APPEND.items():
        cur = pages.setdefault(src, [])
        for t in add:
            if t not in cur and len(cur) < 4:
                cur.append(t)
    for src, tgts in NEW_SOURCE.items():
        if src in pages:
            cur = pages[src]
            for t in tgts:
                if len(cur) < 4 and t not in cur:
                    cur.append(t)
            print(f"  기존 소스 유지: {src} ({len(cur)})")
            continue
        pages[src] = list(tgts)

    problems = []
    for src, tgts in pages.items():
        if src not in slugs:
            problems.append(f"소스 없음: {src}")
        if len(tgts) > 4:
            problems.append(f"카드 5개 이상: {src} {len(tgts)}")
        if len(set(tgts)) != len(tgts):
            problems.append(f"중복: {src}")
        for t in tgts:
            if t not in slugs:
                problems.append(f"대상 없음: {src} → {t}")
    incoming: dict[str, list[str]] = {}
    for src, tgts in pages.items():
        for t in tgts:
            incoming.setdefault(t, []).append(src)
    print(f"소스 {len(pages)}개 · 대상 {len(incoming)}개 · 카드 {sum(len(v) for v in pages.values())}건")
    for s in BOOSTED:
        print(f"  · {s} ← {len(incoming.get(s, []))}개 소스")
        if len(incoming.get(s, [])) < 4:
            problems.append(f"신규 편 소스 4개 미만: {s} {len(incoming.get(s, []))}")
    print("문제:", problems if problems else "0건")
    if problems:
        return 1
    data["note"] = ("v125: 신규 5편(필리핀 마닐라·따가이따이, 튀르키예 안탈리아·페티예, 그리스 크레타·로도스, "
                    "포르투갈 알가르브, 이탈리아 시칠리아)과 관련 가이드를 '이 주제 더 보기' 카드에서 이어 주는 내부 링크 목록. "
                    "키는 색인된 페이지의 슬러그, 값은 끌어올릴 글 슬러그(최대 4개 표시). v124 목록(139개)은 유지하고 v125에서 "
                    "20개를 새 소스로 추가, 비어 있던 spain-portugal-9-vs-11에 알가르브 1개 보탬(총 159개). 2026-12-24 갱신.")
    data["basis"] = "2026-12-24 · guides 514편 · link_boost 159소스"
    LB.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
