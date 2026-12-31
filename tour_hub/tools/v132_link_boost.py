#!/usr/bin/env python3
"""v132: link_boost.json 확장(283 → 295소스) — 신규 5편 소스 추가 + 기존 비소스 7편 소스 추가 + 각 신규 편 유입 4개 이상.

    python3 tools/v132_link_boost.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

SK = "slovakia-bratislava-high-tatras-4n5d-guide"
CY = "cyprus-paphos-limassol-ayia-napa-4n5d-guide"
BG = "bulgaria-sofia-plovdiv-rila-4n5d-guide"
UY = "uruguay-montevideo-punta-del-este-colonia-3n4d-guide"
HN = "honduras-roatan-copan-4n5d-guide"
NEW = (SK, CY, BG, UY, HN)

NEW_SRC = {
    SK: ["prague-3n4d-course-budget-guide", "vienna-3n4d-course-budget-guide",
         "budapest-3n4d-course-nightview-guide", "poland-krakow-warsaw-auschwitz-3n4d-guide"],
    CY: ["greece-crete-rhodes-5n7d-guide", "athens-santorini-5n7d-guide",
         "turkey-antalya-fethiye-4n5d-guide", "malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    BG: ["romania-bucharest-brasov-bran-4n5d-guide", "serbia-belgrade-novi-sad-3n4d-guide",
         "bosnia-sarajevo-mostar-3n4d-guide", "montenegro-kotor-budva-durmitor-4n5d-guide"],
    UY: ["argentina-buenos-aires-iguazu-6n8d-guide", "brazil-rio-iguazu-5n7d-guide",
         "chile-santiago-atacama-6n8d-guide", "peru-lima-cusco-machu-picchu-5n7d-guide"],
    HN: ["guatemala-antigua-atitlan-tikal-5n7d-guide", "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
         "panama-panama-city-san-blas-5n7d-guide", "mexico-city-4n5d-teotihuacan-cdmx-guide"],
}

# 아직 link_boost 소스가 아니던 기존 가이드를 새 소스로 추가 (+7)
NEW_EXISTING_SRC = {
    "munich-neuschwanstein-salzburg-course": [
        SK, "vienna-3n4d-course-budget-guide", "prague-3n4d-course-budget-guide",
        "germany-munich-neuschwanstein-romantic-road-guide"],
    "milan-como-verona-course-guide": [
        CY, "italy-rome-florence-venice", "naples-amalfi-positano-capri-4n5d-guide",
        "malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    "hallstatt-salzkammergut-daytrip-guide": [
        SK, "vienna-3n4d-course-budget-guide", "budapest-3n4d-course-nightview-guide",
        "munich-neuschwanstein-salzburg-course"],
    "strasbourg-colmar-alsace-2n3d-guide": [
        SK, "prague-3n4d-course-budget-guide", "vienna-3n4d-course-budget-guide",
        "budapest-3n4d-course-nightview-guide"],
    "eu-west-4countries-10d": [
        SK, CY, BG, "romania-bucharest-brasov-bran-4n5d-guide"],
    "madrid-toledo-segovia-3n4d-course": [
        CY, "greece-crete-rhodes-5n7d-guide", "turkey-antalya-fethiye-4n5d-guide",
        "malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    "nordic-iceland-aurora-ringroad": [
        SK, "nordic-copenhagen-stockholm-6n8d-guide", "norway-fjords-flam-bergen-oslo-course",
        "tromso-aurora-norway-3n4d-guide"],
}

# 기존 소스의 카드 1장을 신규 편으로 교체 (v127~v131 신규 편 유입은 건드리지 않음)
SWAP = {
    # 슬로바키아 유입
    "prague-3n4d-course-budget-guide": ("germany-munich-neuschwanstein-romantic-road-guide", SK),
    "vienna-3n4d-course-budget-guide": ("poland-krakow-warsaw-auschwitz-3n4d-guide", SK),
    "budapest-3n4d-course-nightview-guide": ("albania-tirana-berat-saranda-ksamil-4n5d-guide", SK),
    "poland-krakow-warsaw-auschwitz-3n4d-guide": ("baltic-riga-vilnius-tallinn-4n5d-guide", SK),
    # 키프로스 유입
    "greece-crete-rhodes-5n7d-guide": ("albania-tirana-berat-saranda-ksamil-4n5d-guide", CY),
    "turkey-antalya-fethiye-4n5d-guide": ("europe-ees-etias-guide", CY),
    "malta-valletta-gozo-blue-lagoon-3n4d-guide": ("athens-santorini-5n7d-guide", CY),
    "greece-athens-delphi-meteora-6n7d-guide": ("travel-insurance-guide", CY),
    # 불가리아 유입
    "romania-bucharest-brasov-bran-4n5d-guide": ("poland-krakow-warsaw-auschwitz-3n4d-guide", BG),
    "serbia-belgrade-novi-sad-3n4d-guide": ("slovenia-ljubljana-bled-postojna-2n3d-guide", BG),
    "bosnia-sarajevo-mostar-3n4d-guide": ("budapest-3n4d-course-nightview-guide", BG),
    "turkey-istanbul-cappadocia-guide": ("doha-stopover-1n2d-qatar-guide", BG),
    # 우루과이 유입
    "argentina-buenos-aires-iguazu-6n8d-guide": ("bolivia-uyuni-salt-flat-5n7d-la-paz-guide", UY),
    "brazil-rio-iguazu-5n7d-guide": ("new-york-4n5d-course-budget", UY),
    "chile-santiago-atacama-6n8d-guide": ("travel-insurance-guide", UY),
    "peru-lima-cusco-machu-picchu-5n7d-guide": ("cape-town-south-africa-5n7d-table-mountain-guide", UY),
    "colombia-bogota-cartagena-5n7d-guide": ("new-york-4n5d-course-budget", UY),
    # 온두라스 유입
    "guatemala-antigua-atitlan-tikal-5n7d-guide": ("peru-lima-cusco-machu-picchu-5n7d-guide", HN),
    "costa-rica-san-jose-arenal-monteverde-6n8d-guide": ("ecuador-galapagos-quito-6n8d-guide", HN),
    "panama-panama-city-san-blas-5n7d-guide": ("colombia-bogota-cartagena-5n7d-guide", HN),
    "cuba-havana-varadero-5n7d-guide": ("us-esta-application-guide", HN),
    "mexico-city-4n5d-teotihuacan-cdmx-guide": ("bolivia-uyuni-salt-flat-5n7d-la-paz-guide", HN),
}


def main() -> int:
    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v132pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v132pre")
    d = json.loads(p.read_text(encoding="utf-8"))
    pages = d["pages"]
    guides = {g["slug"] for g in json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]}
    hubs = {h["slug"] for h in json.loads((DATA / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    known = guides | hubs

    added = swapped = 0
    for src, targets in NEW_SRC.items():
        if src not in known:
            raise SystemExit("없는 소스: " + src)
        if src in pages:
            raise SystemExit("이미 소스: " + src)
        pages[src] = list(dict.fromkeys(targets))[:4]
        added += 1
    for src, targets in NEW_EXISTING_SRC.items():
        if src not in known:
            raise SystemExit("없는 소스: " + src)
        if src in pages:
            raise SystemExit("이미 소스: " + src)
        pages[src] = list(dict.fromkeys(targets))[:4]
        added += 1
    for src, (old, new) in SWAP.items():
        if src not in pages:
            raise SystemExit("교체 대상 소스가 없음: " + src)
        if old not in pages[src]:
            raise SystemExit(f"교체할 기존 타깃이 없음: {src} -> {old}")
        if new in pages[src]:
            continue
        pages[src][pages[src].index(old)] = new
        swapped += 1

    bad_t = [t for ts in pages.values() for t in ts if t not in known]
    over = [s for s, ts in pages.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
    if bad_t:
        raise SystemExit(f"! 없는 타깃: {sorted(set(bad_t))[:10]}")
    if over:
        raise SystemExit(f"! 카드 초과·중복: {over[:10]}")
    d["basis"] = (d.get("basis") or "") + " · 2026-12-31 v132 신규 5편(슬로바키아·키프로스·불가리아·우루과이·온두라스) 소스 추가 + 기존 7편 소스 추가"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    inc = {s: sum(1 for ts in pages.values() if s in ts) for s in NEW}
    print(f"link_boost 소스 {len(pages)}개 (+{added} 신규, {swapped} 교체) · 카드 {sum(len(v) for v in pages.values())}건")
    print("신규 유입:", inc)
    for s in NEW:
        if inc[s] < 4:
            raise SystemExit("유입 4개 미만: " + s)
    keep = ["chile-santiago-atacama-6n8d-guide", "dominican-republic-punta-cana-santo-domingo-5n7d-guide",
            "costa-rica-san-jose-arenal-monteverde-6n8d-guide", "greece-athens-delphi-meteora-6n7d-guide",
            "japan-wakayama-koyasan-kumano-3n4d-guide", "china-chongqing-3n4d-guide",
            "australia-tasmania-hobart-cradle-4n5d-guide", "palau-koror-rock-islands-4n5d-guide",
            "namibia-windhoek-sossusvlei-etosha-6n8d-guide", "montenegro-kotor-budva-durmitor-4n5d-guide",
            "china-jiuzhaigou-huanglong-4n5d-guide", "france-provence-avignon-arles-aix-marseille-4n5d-guide",
            "cambodia-phnom-penh-kampot-kep-3n4d-guide", "australia-uluru-red-centre-4n5d-guide",
            "serbia-belgrade-novi-sad-3n4d-guide", "panama-panama-city-san-blas-5n7d-guide",
            "guatemala-antigua-atitlan-tikal-5n7d-guide", "bosnia-sarajevo-mostar-3n4d-guide",
            "romania-bucharest-brasov-bran-4n5d-guide", "kyrgyzstan-bishkek-issyk-kul-karakol-5n7d-guide",
            "argentina-buenos-aires-iguazu-6n8d-guide", "cuba-havana-varadero-5n7d-guide",
            "china-yunnan-lijiang-dali-4n5d-guide", "laos-vientiane-vang-vieng-3n4d-guide",
            "australia-perth-fremantle-rottnest-4n5d-guide"]
    tgt_all = {t for ts in pages.values() for t in ts}
    miss = [s for s in keep if s not in tgt_all]
    print("v127~v131 신규 25편 타깃 유지:", len(keep) - len(miss), "/", len(keep), ("누락 " + str(miss)) if miss else "")
    if miss:
        raise SystemExit("v127~v131 신규 타깃 누락")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
