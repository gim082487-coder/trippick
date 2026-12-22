#!/usr/bin/env python3
"""v123 link_boost 확장 — 신규 5편과 미색인 보강 글이 '이 주제 더 보기' 카드에서 4~5개 이상 링크를 받게 한다.

    python3 tools/v123_link_boost.py

- 기존 110개 소스의 카드(최대 4개)는 원칙적으로 유지하고, 4개가 안 찬 소스(우즈베키스탄 3→4, 타이베이예류 3→4)에만 1개씩 추가.
- 주제가 맞는 15개를 새 소스로 추가 (신규 5편 + 미색인 보강: 인도네시아자바·쓰시마·부탄·오만·후지요시다·네팔·지부티? → 실제 7편).
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LB = ROOT / "data" / "link_boost.json"

AZ = "azerbaijan-baku-3n4d-guide"
AM = "armenia-yerevan-3n4d-guide"
CO = "colombia-bogota-cartagena-5n7d-guide"
SC = "seychelles-mahe-praslin-ladigue-5n7d-guide"
BR = "brazil-rio-iguazu-5n7d-guide"

APPEND = {
    "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide": [AZ],
    "taipei-yehliu": ["xiamen-gulangyu-2n3d-guide"],
}

NEW_SOURCE = {
    "turkey-pamukkale-ephesus-izmir-guide": [
        AZ, AM, "georgia-tbilisi-kazbegi-4n5d-guide", "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide"],
    "flight-layover-transit-tips-guide": [AZ, AM, CO, BR],
    "travel-adapter-voltage-world-guide": [SC, CO, BR, AZ],
    "overseas-card-payment-exchange-rate-guide": [CO, BR, SC, AM],
    "credit-card-travel-insurance-benefit-guide": [AZ, AM, CO, SC],
    "first-overseas-trip-preparation-guide": [AZ, AM, CO, BR],
    "ecuador-galapagos-quito-6n8d-guide": [
        CO, BR, "peru-lima-cusco-machu-picchu-5n7d-guide", "mexico-city-4n5d-teotihuacan-cdmx-guide"],
    "bora-bora-tahiti-5n7d-guide": [
        SC, "maldives-resort-transfer-budget", "honeymoon-destinations-budget-guide",
        "tanzania-serengeti-ngorongoro-6n8d-guide"],
    "tanzania-serengeti-ngorongoro-6n8d-guide": [
        SC, "kenya-masai-mara-safari-6n8d-guide",
        "cape-town-south-africa-5n7d-table-mountain-guide", "egypt-cairo-luxor-tour-guide"],
    "sri-lanka-5n7d-colombo-kandy-ella-galle-guide": [
        SC, "indonesia-java-yogyakarta-borobudur-3n4d-guide",
        "bhutan-6n7d-paro-thimphu-punakha-guide", "xiamen-gulangyu-2n3d-guide"],
    "saudi-jeddah-alula-hegra-4n5d-guide": [
        "oman-muscat-wahiba-nizwa-3n4d-guide", "jordan-amman-petra-wadi-rum-5n7d-guide",
        "dubai-stopover-3n4d-guide", "abu-dhabi-1n2d-daytrip-louvre-guide"],
    "shizuoka-fuji-view-2n3d-guide": [
        "fuji-yoshida-trail-2027-reservation-guide", "tokyo-2n3d-weekend-course-budget",
        "yokohama-1n2d-minatomirai-daytrip-guide", "karuizawa-shinkansen-outlet-1n2d-guide"],
    "busan-fukuoka-ferry-new-camellia-guide": [
        "tsushima-1n2d-ferry-hitakatsu-izuhara-guide", "busan-haeundae-gwangalli-2d",
        "fukuoka-2n3d-budget-course-guide", "fukuoka-travel-tips-local-guide"],
    "fukuoka-travel-tips-local-guide": [
        "tsushima-1n2d-ferry-hitakatsu-izuhara-guide", "fukuoka-2n3d-budget-course-guide",
        "fukuoka-hakata-tenjin-shopping-taxfree-guide", "fukuoka-dazaifu-yanagawa-nishitetsu-pass-guide"],
}

BOOSTED = [AZ, AM, CO, SC, BR,
           "indonesia-java-yogyakarta-borobudur-3n4d-guide",
           "tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
           "bhutan-6n7d-paro-thimphu-punakha-guide",
           "oman-muscat-wahiba-nizwa-3n4d-guide",
           "fuji-yoshida-trail-2027-reservation-guide",
           "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
           "xiamen-gulangyu-2n3d-guide"]


def main() -> int:
    data = json.loads(LB.read_text(encoding="utf-8"))
    pages: dict[str, list[str]] = data["pages"]
    slugs = {x["slug"] for x in json.loads((ROOT / "data" / "guides.json").read_text(encoding="utf-8"))["guides"]}
    hubs = {c["slug"] for c in json.loads((ROOT / "data" / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    slugs |= hubs
    if not (ROOT / "data" / "link_boost.json.bak-v123pre").exists():
        shutil.copy2(LB, ROOT / "data" / "link_boost.json.bak-v123pre")

    for src, add in APPEND.items():
        cur = pages.setdefault(src, [])
        for t in add:
            if t not in cur:
                cur.append(t)
    for src, tgts in NEW_SOURCE.items():
        if src in pages and pages[src] != tgts:
            # 이미 소스면 카드가 4개를 넘지 않게 비어 있을 때만 채운다
            cur = pages[src]
            for t in tgts:
                if len(cur) < 4 and t not in cur:
                    cur.append(t)
            print(f"  기존 소스 유지: {src} ({len(cur)})")
            continue
        pages[src] = list(tgts)

    # 유효성 검사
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
    incoming = {}
    for src, tgts in pages.items():
        for t in tgts:
            incoming.setdefault(t, []).append(src)
    print(f"소스 {len(pages)}개 · 대상 {len(incoming)}개 · 카드 {sum(len(v) for v in pages.values())}건")
    print("보강 대상별 받는 소스 수:")
    for t in BOOSTED:
        print(f"  {len(incoming.get(t, [])):2d}  {t}")
    new_in = [len(incoming.get(x, [])) for x in (AZ, AM, CO, SC, BR)]
    if min(new_in) < 4:
        problems.append(f"신규 5편 중 4개 미만: {list(zip([AZ, AM, CO, SC, BR], new_in))}")
    if problems:
        print("문제:", problems)
        return 1

    data["note"] = ("v123: 신규 5편(아제르바이잔 바쿠·아르메니아 예레반·콜롬비아 보고타·카르타헤나·"
                    "세이셸 마헤·프라슬랭·라디그·브라질 리우·이과수)과 미색인 보강 가이드를 "
                    "색인된 인기 페이지의 '이 주제 더 보기' 카드에서 이어 주는 내부 링크 목록. "
                    "키는 색인된 페이지의 슬러그, 값은 끌어올릴 글 슬러그(최대 4개 표시). "
                    "v122 목록(110개)은 유지하고 v123에서 신규·보강용 15개를 새 소스로 추가·2개에 1개씩 보탬.")
    data["basis"] = ("2026-12-22 갱신: 기존 110개 소스는 그대로 두고(비어 있던 우즈베키스탄·타이베이 예류에 1개씩 추가), "
                     "주제가 맞는 15개를 새 소스로 추가 (총 {}개). 신규 5편은 각각 5~7개 소스, "
                     "미색인 보강 7편은 4~5개 이상 소스에서 카드로 연결.".format(len(pages)))
    data["pages"] = pages
    LB.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
