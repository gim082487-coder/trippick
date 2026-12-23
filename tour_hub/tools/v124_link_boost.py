#!/usr/bin/env python3
"""v124 link_boost 확장 — 신규 5편과 관련 글이 '이 주제 더 보기' 카드에서 4개 이상 링크를 받게 한다.

    python3 tools/v124_link_boost.py

- 기존 124개 소스의 카드는 그대로 두고, 4개가 안 찬 스페인 허브(spain-barcelona-madrid, 3→4)에 테네리페만 1개 추가.
- 주제가 맞는 15개를 새 소스로 추가(124→139). 신규 5편은 각각 4개 소스에서 카드로 연결된다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LB = ROOT / "data" / "link_boost.json"

NA = "naples-amalfi-positano-capri-4n5d-guide"
TE = "tenerife-costa-adeje-teide-5n7d-guide"
GU = "guilin-yangshuo-longji-3n4d-guide"
TO = "toronto-niagara-falls-4n5d-guide"
MA = "mauritius-port-louis-le-morne-5n7d-guide"

APPEND = {
    "spain-barcelona-madrid": [TE],
}

NEW_SOURCE = {
    # 이탈리아 → 나폴리·아말피·카프리
    "rome-south-italy-daytrip-guide": [
        NA, "italy-rome-florence-venice", "rome-vatican-colosseum-booking-guide",
        "roma-pass-vs-omnia-card-colosseum-vatican-guide"],
    "italy-travel-tips-zlt-pickpocket-guide": [
        NA, "italy-rome-florence-venice", "italy-florence-uffizi-duomo-ticket-guide",
        "venice-dolomites-northern-italy-course"],
    "italy-florence-uffizi-duomo-ticket-guide": [
        NA, "rome-vatican-colosseum-booking-guide", "italy-travel-tips-zlt-pickpocket-guide",
        "rome-trevi-pantheon-spanish-steps-guide"],
    "europe-switzerland-italy-rail-luggage-guide": [
        NA, "switzerland-jungfrau-zermatt-pass", "italy-rome-florence-venice",
        "venice-dolomites-northern-italy-course"],
    # 스페인 → 테네리페
    "barcelona-gaudi-montserrat-3n4d-guide": [
        TE, "spain-barcelona-madrid", "spain-andalusia-seville-granada",
        "madrid-toledo-segovia-3n4d-course"],
    "spain-andalusia-seville-granada": [
        TE, "spain-barcelona-madrid", "barcelona-gaudi-montserrat-3n4d-guide",
        "spain-travel-tips-siesta-dining-guide"],
    # 중국 → 구이린·양숴·룽지
    "xiamen-gulangyu-2n3d-guide": [
        GU, "hangzhou-2n3d-westlake-highspeed-rail-guide",
        "china-visa-free-alipay-wechat-pay-guide", "beijing-3n4d-course"],
    "hangzhou-2n3d-westlake-highspeed-rail-guide": [
        GU, "xiamen-gulangyu-2n3d-guide", "beijing-3n4d-course", "chengdu-3n4d-course-guide"],
    "beijing-3n4d-course": [
        GU, "xiamen-gulangyu-2n3d-guide", "hangzhou-2n3d-westlake-highspeed-rail-guide",
        "chengdu-3n4d-course-guide"],
    # 캐나다·미국 → 토론토·나이아가라
    "quebec-montreal-old-quebec-4n5d-guide": [
        TO, "new-york-4n5d-course-budget", "canada-eta-application-guide",
        "vancouver-victoria-4n5d-course-guide"],
    "newyork-usa-travel-tips-tipping-guide": [
        TO, "new-york-4n5d-course-budget", "us-esta-application-guide", "canada-eta-application-guide"],
    # 범용 항공·카드 → 신규 4편·모리셔스
    "flight-cheap-booking-baggage": [GU, TO, MA, TE],
    "flight-delay-card-lost-emergency": [
        TO, MA, "travel-insurance-guide", "travel-card-fees-comparison"],
    # 인도양·휴양지 → 모리셔스
    "seychelles-mahe-praslin-ladigue-5n7d-guide": [
        MA, "maldives-resort-transfer-budget", "honeymoon-destinations-budget-guide",
        "cape-town-south-africa-5n7d-table-mountain-guide"],
    "travel-card-packing-guide": [
        MA, "travel-card-fees-comparison", "travel-insurance-guide", "esim-roaming-insurance-guide"],
}

BOOSTED = [NA, TE, GU, TO, MA]


def main() -> int:
    data = json.loads(LB.read_text(encoding="utf-8"))
    pages: dict[str, list[str]] = data["pages"]
    slugs = {x["slug"] for x in json.loads((ROOT / "data" / "guides.json").read_text(encoding="utf-8"))["guides"]}
    hubs = {c["slug"] for c in json.loads((ROOT / "data" / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    slugs |= hubs
    if not (ROOT / "data" / "link_boost.json.bak-v124pre").exists():
        shutil.copy2(LB, ROOT / "data" / "link_boost.json.bak-v124pre")

    for src, add in APPEND.items():
        cur = pages.setdefault(src, [])
        for t in add:
            if t not in cur and len(cur) < 4:
                cur.append(t)
    for src, tgts in NEW_SOURCE.items():
        if src in pages:
            # 이미 소스면 카드가 4개를 넘지 않게 비어 있을 때만 채운다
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
    incoming = {}
    for src, tgts in pages.items():
        for t in tgts:
            incoming.setdefault(t, []).append(src)
    print(f"소스 {len(pages)}개 · 대상 {len(incoming)}개 · 카드 {sum(len(v) for v in pages.values())}건")
    print("신규 5편이 받는 소스 수:")
    for t in BOOSTED:
        print(f"  {len(incoming.get(t, [])):2d}  {t}  {incoming.get(t, [])}")
    new_in = [len(incoming.get(x, [])) for x in BOOSTED]
    if min(new_in) < 4:
        problems.append(f"신규 5편 중 4개 미만: {list(zip(BOOSTED, new_in))}")
    if problems:
        print("문제:", problems)
        return 1

    data["note"] = ("v124: 신규 5편(이탈리아 나폴리·아말피·카프리, 스페인 테네리페, 중국 구이린·양숴·룽지, "
                    "캐나다 토론토·나이아가라, 모리셔스)과 관련 가이드를 색인된 인기 페이지의 "
                    "'이 주제 더 보기' 카드에서 이어 주는 내부 링크 목록. 키는 색인된 페이지의 슬러그, "
                    "값은 끌어올릴 글 슬러그(최대 4개 표시). v123 목록(124개)은 유지하고 v124에서 "
                    "15개를 새 소스로 추가·비어 있던 스페인 허브 1개에 1개 보탬(총 139개).")
    data["basis"] = ("2026-12-23 갱신: 기존 124개 소스는 그대로 두고(spain-barcelona-madrid 3→4 카드 1개 보탬), "
                     "주제가 맞는 15개를 새 소스로 추가(총 {}개). 신규 5편은 각각 4개 이상 소스에서 카드로 연결.".format(len(pages)))
    data["pages"] = pages
    LB.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
