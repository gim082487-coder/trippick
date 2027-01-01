#!/usr/bin/env python3
"""v133 link_boost 확장 — 295 → 305소스 (+10) · 카드 1,128 → 1,168건.

  · 신규 5편을 소스로 추가(각 4개 대상)
  · 기존 비소스 가이드 5편을 새 소스로 추가(각 4개 대상)
  · 기존 소스 20곳의 카드 하나를 신규 편으로 교체(신규 편 유입 각 4+)
  · 이전 회차 verify가 기대하는 유입 하한(REQ)은 건드리지 않는다

    python3 tools/v133_link_boost.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

JM = "jamaica-montego-bay-ocho-rios-kingston-4n5d-guide"
MK = "north-macedonia-skopje-ohrid-3n4d-guide"
BZ = "belize-belize-city-san-ignacio-caye-caulker-4n5d-guide"
SV = "el-salvador-san-salvador-santa-ana-suchitoto-3n4d-guide"
MG = "madagascar-antananarivo-andasibe-4n5d-guide"

# 신규 5편 — 자체 소스(4개 카드)
NEW_SRC = {
    JM: ["dominican-republic-punta-cana-santo-domingo-5n7d-guide", "cuba-havana-varadero-5n7d-guide",
         "usa-miami-key-west-4n5d-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    MK: ["albania-tirana-berat-saranda-ksamil-4n5d-guide", "serbia-belgrade-novi-sad-3n4d-guide",
         "bosnia-sarajevo-mostar-3n4d-guide", "montenegro-kotor-budva-durmitor-4n5d-guide"],
    BZ: ["guatemala-antigua-atitlan-tikal-5n7d-guide", "honduras-roatan-copan-4n5d-guide",
         "mexico-city-4n5d-teotihuacan-cdmx-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    SV: ["guatemala-antigua-atitlan-tikal-5n7d-guide", "honduras-roatan-copan-4n5d-guide",
         "costa-rica-san-jose-arenal-monteverde-6n8d-guide", "panama-panama-city-san-blas-5n7d-guide"],
    MG: ["seychelles-mahe-praslin-ladigue-5n7d-guide", "mauritius-port-louis-le-morne-5n7d-guide",
         "kenya-masai-mara-safari-6n8d-guide", "tanzania-serengeti-ngorongoro-6n8d-guide"],
}

# 기존 비소스 가이드 5편 — 새 소스
NEW_EXIST = {
    "airport-checkin-customs-guide": [JM, BZ, SV, MG],
    "passport-application-guide": [JM, BZ, SV, MG],
    "luggage-size-weight-airline-guide": [JM, BZ, SV, MG],
    "germany-munich-neuschwanstein-romantic-road-guide": [MK, "albania-tirana-berat-saranda-ksamil-4n5d-guide",
                                                             "serbia-belgrade-novi-sad-3n4d-guide", "bosnia-sarajevo-mostar-3n4d-guide"],
    "norway-fjords-flam-bergen-oslo-course": [MK, "cyprus-paphos-limassol-ayia-napa-4n5d-guide",
                                               "malta-valletta-gozo-blue-lagoon-3n4d-guide", "greece-crete-rhodes-5n7d-guide"],
}

# 기존 소스 카드 교체: source -> (빼는 대상, 넣는 신규)
SWAP = {
    # 자메이카
    "new-york-4n5d-course-budget": ("los-angeles-3n4d-course-budget", JM),
    "usa-sanfrancisco-yosemite-monterey-course": ("seattle-3n4d-rainier-course-budget", JM),
    "usa-rental-car-insurance-guide": ("seattle-3n4d-rainier-course-budget", JM),
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": ("mexico-city-4n5d-teotihuacan-cdmx-guide", JM),
    # 북마케도니아
    "turkey-istanbul-cappadocia-guide": ("turkey-pamukkale-ephesus-izmir-guide", MK),
    "prague-3n4d-course-budget-guide": ("baltic-riga-vilnius-tallinn-4n5d-guide", MK),
    "vienna-3n4d-course-budget-guide": ("baltic-riga-vilnius-tallinn-4n5d-guide", MK),
    "eastern-europe-prague-vienna-budapest": ("prague-3n4d-course-budget-guide", MK),
    # 벨리즈
    "peru-lima-cusco-machu-picchu-5n7d-guide": ("bolivia-uyuni-salt-flat-5n7d-la-paz-guide", BZ),
    "mexico-city-4n5d-teotihuacan-cdmx-guide": ("guatemala-antigua-atitlan-tikal-5n7d-guide", BZ),
    "colombia-bogota-cartagena-5n7d-guide": ("usa-miami-key-west-4n5d-guide", BZ),
    "usa-miami-key-west-4n5d-guide": ("new-york-4n5d-course-budget", BZ),
    # 엘살바도르
    "cuba-havana-varadero-5n7d-guide": ("mexico-city-4n5d-teotihuacan-cdmx-guide", SV),
    "costa-rica-san-jose-arenal-monteverde-6n8d-guide": ("mexico-city-4n5d-teotihuacan-cdmx-guide", SV),
    "panama-panama-city-san-blas-5n7d-guide": ("guatemala-antigua-atitlan-tikal-5n7d-guide", SV),
    "guatemala-antigua-atitlan-tikal-5n7d-guide": ("panama-panama-city-san-blas-5n7d-guide", SV),
    # 마다가스카르
    "egypt-cairo-luxor-tour-guide": ("cape-town-south-africa-5n7d-table-mountain-guide", MG),
    "morocco-marrakech-fes-sahara-6n8d-guide": ("tanzania-serengeti-ngorongoro-6n8d-guide", MG),
    "maldives-resort-transfer-budget": ("bora-bora-tahiti-5n7d-guide", MG),
    "kenya-masai-mara-safari-6n8d-guide": ("tanzania-serengeti-ngorongoro-6n8d-guide", MG),
}

# 이전 회차 verify가 요구하는 유입 하한 (v116~v132)
REQ = {"yokohama-1n2d-minatomirai-daytrip-guide": 3, "tsushima-1n2d-ferry-hitakatsu-izuhara-guide": 4,
       "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide": 2, "orlando-5n7d-disney-universal-epic-guide": 2,
       "hangzhou-2n3d-westlake-highspeed-rail-guide": 2, "sri-lanka-5n7d-colombo-kandy-ella-galle-guide": 2,
       "nepal-6n8d-kathmandu-pokhara-annapurna-guide": 4, "mexico-city-4n5d-teotihuacan-cdmx-guide": 2,
       "turkey-pamukkale-ephesus-izmir-guide": 2, "cape-town-south-africa-5n7d-table-mountain-guide": 2,
       "bolivia-uyuni-salt-flat-5n7d-la-paz-guide": 3, "xiamen-gulangyu-2n3d-guide": 4,
       "bhutan-6n7d-paro-thimphu-punakha-guide": 4, "bora-bora-tahiti-5n7d-guide": 3,
       "tanzania-serengeti-ngorongoro-6n8d-guide": 3, "oman-muscat-wahiba-nizwa-3n4d-guide": 4,
       "indonesia-java-yogyakarta-borobudur-3n4d-guide": 4, "seattle-3n4d-rainier-course-budget": 3,
       "baltic-riga-vilnius-tallinn-4n5d-guide": 3, "ecuador-galapagos-quito-6n8d-guide": 3,
       "venice-1n2d-vaporetto-city-access-fee-guide": 3, "canada-eta-application-guide": 3,
       "germany-munich-neuschwanstein-romantic-road-guide": 3, "los-angeles-3n4d-course-budget": 3,
       "tromso-aurora-norway-3n4d-guide": 3, "san-francisco-3n4d-course-budget": 3,
       "fuji-yoshida-trail-2027-reservation-guide": 4, "doha-stopover-1n2d-qatar-guide": 3,
       "azerbaijan-baku-3n4d-guide": 4, "armenia-yerevan-3n4d-guide": 4,
       "colombia-bogota-cartagena-5n7d-guide": 4, "seychelles-mahe-praslin-ladigue-5n7d-guide": 4,
       "brazil-rio-iguazu-5n7d-guide": 4, "naples-amalfi-positano-capri-4n5d-guide": 4,
       "tenerife-costa-adeje-teide-5n7d-guide": 4, "guilin-yangshuo-longji-3n4d-guide": 4,
       "toronto-niagara-falls-4n5d-guide": 4, "mauritius-port-louis-le-morne-5n7d-guide": 4,
       "manila-tagaytay-3n4d-guide": 4, "turkey-antalya-fethiye-4n5d-guide": 4,
       "greece-crete-rhodes-5n7d-guide": 4, "portugal-algarve-faro-lagos-4n5d-guide": 4,
       "italy-sicily-palermo-catania-taormina-4n5d-guide": 4, "china-hainan-sanya-4n5d-guide": 4,
       "spain-valencia-3n4d-guide": 4, "usa-miami-key-west-4n5d-guide": 4,
       "fiji-nadi-denarau-yasawa-5n7d-guide": 4, "indonesia-lombok-gili-4n5d-guide": 4,
       "argentina-buenos-aires-iguazu-6n8d-guide": 4, "cuba-havana-varadero-5n7d-guide": 4,
       "china-yunnan-lijiang-dali-4n5d-guide": 4, "laos-vientiane-vang-vieng-3n4d-guide": 4,
       "australia-perth-fremantle-rottnest-4n5d-guide": 4, "chile-santiago-atacama-6n8d-guide": 4,
       "dominican-republic-punta-cana-santo-domingo-5n7d-guide": 4,
       "costa-rica-san-jose-arenal-monteverde-6n8d-guide": 4, "greece-athens-delphi-meteora-6n7d-guide": 4,
       "japan-wakayama-koyasan-kumano-3n4d-guide": 4}

BASIS = (" · 2027-01-01 v133 신규 5편(자메이카·북마케도니아·벨리즈·엘살바도르·마다가스카르) 소스 추가 "
         "+ 기존 5편 소스 추가 + 카드 20곳 교체")


def main() -> int:
    gp = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v133pre").exists():
        shutil.copy2(gp, DATA / "link_boost.json.bak-v133pre")
    d = json.loads(gp.read_text(encoding="utf-8"))
    lb = d["pages"]
    guides = {x["slug"] for x in json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]}
    before = (len(lb), sum(len(v) for v in lb.values()))

    for s, tg in NEW_SRC.items():
        if s in lb and lb[s] != tg:
            raise SystemExit(f"이미 소스: {s}")
        lb[s] = list(tg)
    for s, tg in NEW_EXIST.items():
        if s in lb:
            raise SystemExit(f"이미 소스: {s}")
        lb[s] = list(tg)
    for src, (old, new) in SWAP.items():
        if src not in lb:
            raise SystemExit(f"소스 없음: {src}")
        cards = lb[src]
        if old not in cards:
            raise SystemExit(f"뺄 카드 없음: {src} / {old}")
        if new in cards:
            raise SystemExit(f"이미 있음: {src} / {new}")
        cards[cards.index(old)] = new

    # 검증 (이번에 새로 넣거나 바꾼 소스·대상만 엄격히 — 기존 데이터의 옛 대상 표기는 그대로 둠)
    touched = set(NEW_SRC) | set(NEW_EXIST) | set(SWAP)
    for s, cards in lb.items():
        if s not in guides:
            raise SystemExit(f"소스가 가이드 아님: {s}")
        if len(cards) > 4 or len(set(cards)) != len(cards):
            raise SystemExit(f"카드 수·중복 문제: {s} {cards}")
        if s in touched:
            for t in cards:
                if t not in guides:
                    raise SystemExit(f"대상 없음: {s} -> {t}")
    inc = {t: sum(1 for cs in lb.values() if t in cs) for t in guides}
    low = {k: (inc.get(k, 0), v) for k, v in REQ.items() if inc.get(k, 0) < v}
    if low:
        raise SystemExit(f"유입 하한 미달: {low}")
    for s in NEW_SRC:
        if inc[s] < 4:
            raise SystemExit(f"신규 유입 부족: {s} {inc[s]}")

    d["basis"] = (d.get("basis") or "") + BASIS
    gp.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    after = (len(lb), sum(len(v) for v in lb.values()))
    print(f"link_boost {before[0]}->{after[0]}소스 · 카드 {before[1]}->{after[1]}건")
    for s in NEW_SRC:
        print(f"  {s} 유입 {inc[s]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
