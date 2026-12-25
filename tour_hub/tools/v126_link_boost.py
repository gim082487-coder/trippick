#!/usr/bin/env python3
"""v126 link_boost 확장 — 신규 5편(싼야·발렌시아·마이애미·피지·롬복)이 '이 주제 더 보기' 카드에서
4개 이상 소스를 받도록 새 소스 38개를 추가한다(159 → 197).

    python3 tools/v126_link_boost.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LB = ROOT / "data" / "link_boost.json"

SA = "china-hainan-sanya-4n5d-guide"
VA = "spain-valencia-3n4d-guide"
MI = "usa-miami-key-west-4n5d-guide"
FJ = "fiji-nadi-denarau-yasawa-5n7d-guide"
LO = "indonesia-lombok-gili-4n5d-guide"

NEW_SOURCE = {
    # 중국 → 싼야
    "qingdao-2n3d-course": [SA, "beijing-3n4d-course", "shanghai-2n3d-3n4d-course", "china-visa-free-alipay-wechat-pay-guide"],
    "chengdu-3n4d-course-guide": [SA, "guilin-yangshuo-longji-3n4d-guide", "xian-terracotta-3n4d-guide", "china-visa-free-alipay-wechat-pay-guide"],
    "xian-terracotta-3n4d-guide": [SA, "chengdu-3n4d-course-guide", "beijing-3n4d-course", "china-visa-free-alipay-wechat-pay-guide"],
    "harbin-ice-festival-3n4d-guide": [SA, "beijing-3n4d-course", "china-visa-free-alipay-wechat-pay-guide", "guilin-yangshuo-longji-3n4d-guide"],
    "hongkong-macau-travel-tips-essentials-guide": [SA, "hongkong-macau-3n4d-course", "china-visa-free-alipay-wechat-pay-guide", "macau-cotai-strip-free-shuttle-gondola-guide"],
    "macau-cotai-strip-free-shuttle-gondola-guide": [SA, "hongkong-macau-3n4d-course", "hongkong-macau-travel-tips-essentials-guide", "hongkong-macau-ferry-turbojet-cotai-guide"],
    "hongkong-victoria-peak-tram-nightview-guide": [SA, "hongkong-macau-3n4d-course", "hongkong-macau-travel-tips-essentials-guide", "hongkong-octopus-ael-guide"],
    # 스페인·유럽 → 발렌시아
    "spain-travel-tips-siesta-dining-guide": [VA, "spain-barcelona-madrid", "spain-andalusia-seville-granada", "madrid-toledo-segovia-3n4d-course"],
    "swiss-travel-pass-vs-half-fare-guide": [VA, "swiss-interlaken-grindelwald-first-guide", "europe-ees-etias-guide", "switzerland-travel-tips-saving-guide"],
    "switzerland-travel-tips-saving-guide": [VA, "swiss-interlaken-grindelwald-first-guide", "europe-ees-etias-guide", "swiss-travel-pass-vs-half-fare-guide"],
    "italy-sicily-palermo-catania-taormina-4n5d-guide": [VA, "italy-rome-florence-venice", "naples-amalfi-positano-capri-4n5d-guide", "europe-ees-etias-guide"],
    "paris-france-travel-tips-essentials-guide": [VA, "paris-4n5d-budget", "europe-ees-etias-guide", "barcelona-gaudi-montserrat-3n4d-guide"],
    # 미주 → 마이애미
    "orlando-5n7d-disney-universal-epic-guide": [MI, "cancun-all-inclusive-isla-mujeres-5n7d-guide", "new-york-4n5d-course-budget", "los-angeles-3n4d-course-budget"],
    "los-angeles-3n4d-course-budget": [MI, "san-francisco-3n4d-course-budget", "new-york-4n5d-course-budget", "orlando-5n7d-disney-universal-epic-guide"],
    "san-francisco-3n4d-course-budget": [MI, "los-angeles-3n4d-course-budget", "new-york-4n5d-course-budget", "usa-rental-car-insurance-guide"],
    "newyork-summit-edge-top-of-the-rock-guide": [MI, "new-york-4n5d-course-budget", "newyork-usa-travel-tips-tipping-guide", "us-esta-application-guide"],
    "hawaii-guam-travel-tips-resort-fee-guide": [MI, "hawaii-oahu-5n7d-course", "us-esta-application-guide", "new-york-4n5d-course-budget"],
    "alaska-aurora-fairbanks-anchorage-5n7d-guide": [MI, "new-york-4n5d-course-budget", "usa-rental-car-insurance-guide", "canada-banff-rockies-course"],
    "colombia-bogota-cartagena-5n7d-guide": [MI, "brazil-rio-iguazu-5n7d-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide", "new-york-4n5d-course-budget"],
    "brazil-rio-iguazu-5n7d-guide": [MI, "colombia-bogota-cartagena-5n7d-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide", "new-york-4n5d-course-budget"],
    "toronto-niagara-falls-4n5d-guide": [MI, "new-york-4n5d-course-budget", "canada-banff-rockies-course", "us-esta-application-guide"],
    # 대양주 → 피지
    "sydney-4n5d-course": [FJ, "melbourne-sydney-6n7d-guide", "goldcoast-brisbane-4n5d-course", "sydney-australia-travel-tips-essentials-guide"],
    "melbourne-sydney-6n7d-guide": [FJ, "sydney-4n5d-course", "goldcoast-brisbane-4n5d-course", "newzealand-south-island-queenstown-milford"],
    "goldcoast-brisbane-4n5d-course": [FJ, "sydney-4n5d-course", "melbourne-sydney-6n7d-guide", "newzealand-north-island-auckland-rotorua-guide"],
    "sydney-australia-travel-tips-essentials-guide": [FJ, "sydney-4n5d-course", "melbourne-sydney-6n7d-guide", "newzealand-north-island-auckland-rotorua-guide"],
    "newzealand-north-island-auckland-rotorua-guide": [FJ, "newzealand-south-island-queenstown-milford", "sydney-4n5d-course", "goldcoast-brisbane-4n5d-course"],
    # 인도네시아·동남아 → 롬복·길리
    "bali-driver-nusa-penida-guide": [LO, "bali-ubud-seminyak-3n4d-course", "bali-nusa-penida-east-west-tour-guide", "indonesia-java-yogyakarta-borobudur-3n4d-guide"],
    "bali-nusa-penida-east-west-tour-guide": [LO, "bali-ubud-seminyak-3n4d-course", "bali-driver-nusa-penida-guide", "bali-indonesia-travel-tips-essentials-guide"],
    "indonesia-java-yogyakarta-borobudur-3n4d-guide": [LO, "bali-ubud-seminyak-3n4d-course", "bali-indonesia-travel-tips-essentials-guide", "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    "malaysia-kuala-lumpur-2n3d-guide": [LO, "singapore-3n4d-course-budget", "malaysia-penang-ipoh-langkawi-course", "singapore-travel-tips-etiquette-fine-guide"],
    "malaysia-penang-ipoh-langkawi-course": [LO, "malaysia-kuala-lumpur-2n3d-guide", "singapore-3n4d-course-budget", "singapore-travel-tips-etiquette-fine-guide"],
    "singapore-travel-tips-etiquette-fine-guide": [LO, "singapore-3n4d-course-budget", "malaysia-kuala-lumpur-2n3d-guide", "indonesia-java-yogyakarta-borobudur-3n4d-guide"],
    "singapore-sentosa-universal-studios-guide": [LO, "singapore-3n4d-course-budget", "singapore-travel-tips-etiquette-fine-guide", "malaysia-kuala-lumpur-2n3d-guide"],
    # 신규 5편 자체도 소스가 되어 관련 글을 끌어올린다
    SA: ["china-visa-free-alipay-wechat-pay-guide", "shanghai-2n3d-3n4d-course", "guilin-yangshuo-longji-3n4d-guide", "beijing-3n4d-course"],
    VA: ["spain-barcelona-madrid", "madrid-toledo-segovia-3n4d-course", "europe-ees-etias-guide", "mallorca-palma-soller-3n4d-guide"],
    MI: ["new-york-4n5d-course-budget", "us-esta-application-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide", "usa-rental-car-insurance-guide"],
    FJ: ["sydney-4n5d-course", "bora-bora-tahiti-5n7d-guide", "maldives-resort-transfer-budget", "newzealand-south-island-queenstown-milford"],
    LO: ["bali-ubud-seminyak-3n4d-course", "bali-driver-nusa-penida-guide", "bali-indonesia-travel-tips-essentials-guide", "indonesia-java-yogyakarta-borobudur-3n4d-guide"],
}

BOOSTED = [SA, VA, MI, FJ, LO]


def main() -> int:
    data = json.loads(LB.read_text(encoding="utf-8"))
    pages: dict[str, list[str]] = data["pages"]
    guides = json.loads((ROOT / "data" / "guides.json").read_text(encoding="utf-8"))["guides"]
    slugs = {x["slug"] for x in guides}
    slugs |= {c["slug"] for c in json.loads((ROOT / "data" / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    if not (ROOT / "data" / "link_boost.json.bak-v126pre").exists():
        shutil.copy2(LB, ROOT / "data" / "link_boost.json.bak-v126pre")

    added = 0
    kept = 0
    for src, tgts in NEW_SOURCE.items():
        if src in pages:
            cur = pages[src]
            for t in tgts:
                if len(cur) < 4 and t not in cur:
                    cur.append(t)
            kept += 1
            print(f"  기존 소스 유지: {src} ({len(cur)})")
            continue
        pages[src] = list(tgts)
        added += 1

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
    print(f"새 소스 {added}개 · 유지 {kept}개 · 총 소스 {len(pages)}개 · 카드 {sum(len(v) for v in pages.values())}건")
    for s in BOOSTED:
        print(f"  · {s} ← {len(incoming.get(s, []))}개 소스")
        if len(incoming.get(s, [])) < 4:
            problems.append(f"신규 편 소스 4개 미만: {s} {len(incoming.get(s, []))}")
    print("문제:", problems if problems else "0건")
    if problems:
        return 1
    data["note"] = ("v126: 신규 5편(중국 하이난 싼야, 스페인 발렌시아, 미국 마이애미·키웨스트, 피지 나디·데나라우·야사와, "
                    "인도네시아 롬복·길리)과 관련 가이드를 '이 주제 더 보기' 카드에서 이어 주는 내부 링크 목록. "
                    f"키는 색인된 페이지의 슬러그, 값은 끌어올릴 글 슬러그(최대 4개 표시). v125 목록(159개)은 유지하고 v126에서 "
                    f"{added}개를 새 소스로 추가(총 {len(pages)}개). 2026-12-25 갱신.")
    data["basis"] = f"2026-12-25 · guides {len(guides)}편 · link_boost {len(pages)}소스"
    LB.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
