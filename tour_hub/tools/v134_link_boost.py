#!/usr/bin/env python3
"""v134 link_boost 확장 — 305 → 315소스 (+10) · 카드 1,168 → 1,208건.

  · 신규 5편을 소스로 추가(각 4개 대상)
  · 기존 비소스 가이드 5편을 새 소스로 추가(각 4개 대상)
  · 기존 소스 5곳의 카드 하나를 신규 편으로 교체(신규 편 유입 각 4+)
  · 이전 회차 verify가 기대하는 유입 하한(REQ)·v133 신규 5편 유입은 건드리지 않는다

    python3 tools/v134_link_boost.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

LU = "luxembourg-city-vianden-mullerthal-3n4d-guide"
MD = "moldova-chisinau-orheiul-vechi-cricova-3n4d-guide"
BN = "brunei-bandar-seri-begawan-ulu-temburong-3n4d-guide"
BW = "botswana-maun-okavango-chobe-kasane-4n5d-guide"
NI = "nicaragua-granada-leon-ometepe-4n5d-guide"

# 신규 5편 — 자체 소스(4개 카드)
NEW_SRC = {
    LU: [MD, "belgium-brussels-bruges-ghent-2n3d-guide", "strasbourg-colmar-alsace-2n3d-guide",
         "hallstatt-salzkammergut-daytrip-guide"],
    MD: [LU, "budapest-3n4d-course-nightview-guide", "prague-3n4d-course-budget-guide",
         "vienna-3n4d-course-budget-guide"],
    BN: [BW, "malaysia-kuala-lumpur-2n3d-guide", "singapore-3n4d-course-budget",
         "bali-ubud-seminyak-3n4d-course"],
    BW: [NI, "morocco-marrakech-fes-sahara-6n8d-guide", "egypt-cairo-luxor-tour-guide",
         "dubai-stopover-3n4d-guide"],
    NI: [LU, "cancun-all-inclusive-isla-mujeres-5n7d-guide",
         "peru-lima-cusco-machu-picchu-5n7d-guide", "us-esta-application-guide"],
}

# 기존 비소스 가이드 5편 — 새 소스
NEW_EXIST = {
    "amsterdam-canal-cruise-anne-frank-vangogh-guide": [LU, MD, "belgium-brussels-bruges-ghent-2n3d-guide",
                                                         "strasbourg-colmar-alsace-2n3d-guide"],
    "kota-kinabalu-3n4d-course": [BN, NI, "malaysia-kuala-lumpur-2n3d-guide", "bali-ubud-seminyak-3n4d-course"],
    "singapore-johor-bahru-1n2d-guide": [BN, BW, "malaysia-kuala-lumpur-2n3d-guide",
                                         "singapore-3n4d-course-budget"],
    "parents-family-travel-tips-guide": [LU, MD, BW, NI],
    "airport-lounge-card-guide": [LU, MD, BN, NI],
}

# 기존 소스 카드 교체: source -> (빼는 대상, 넣는 신규)
SWAP = {
    "xiamen-gulangyu-2n3d-guide": ("china-visa-free-alipay-wechat-pay-guide", BN),
    "china-hainan-sanya-4n5d-guide": ("china-visa-free-alipay-wechat-pay-guide", BN),
    "alaska-aurora-fairbanks-anchorage-5n7d-guide": ("usa-rental-car-insurance-guide", BW),
    "us-west-4canyons": ("usa-rental-car-insurance-guide", BW),
    "budapest-3n4d-course-nightview-guide": ("dubrovnik-split-plitvice-croatia-course", MD),
}

# 이전 회차 verify(verify_v133)가 요구하는 유입 하한 (v116~v132)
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

# verify_v133이 요구하는 v133 신규 5편 유입 하한
V133_NEW = ["jamaica-montego-bay-ocho-rios-kingston-4n5d-guide", "north-macedonia-skopje-ohrid-3n4d-guide",
            "belize-belize-city-san-ignacio-caye-caulker-4n5d-guide",
            "el-salvador-san-salvador-santa-ana-suchitoto-3n4d-guide",
            "madagascar-antananarivo-andasibe-4n5d-guide"]

BASIS = (" · 2027-01-02 v134 신규 5편(룩셈부르크·몰도바·브루나이·보츠와나·니카라과) 소스 추가 "
         "+ 기존 5편 소스 추가 + 카드 5곳 교체")


def main() -> int:
    gp = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v134pre").exists():
        shutil.copy2(gp, DATA / "link_boost.json.bak-v134pre")
    d = json.loads(gp.read_text(encoding="utf-8"))
    lb = d["pages"]
    guides = {x["slug"] for x in json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]}
    before = (len(lb), sum(len(v) for v in lb.values()))

    for s, tg in NEW_SRC.items():
        if s in lb:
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

    for s, cards in lb.items():
        if s not in guides:
            raise SystemExit(f"소스가 가이드 아님: {s}")
        if len(cards) > 4 or len(set(cards)) != len(cards):
            raise SystemExit(f"카드 수·중복 문제: {s} {cards}")
    # 이번에 새로 넣은 소스·새로 바꾼 대상만 엄격히 검사(기존 데이터의 옛 표기는 그대로 둠)
    for s in list(NEW_SRC) + list(NEW_EXIST):
        for t in lb[s]:
            if t not in guides:
                raise SystemExit(f"대상 없음: {s} -> {t}")
    for src, (old, new) in SWAP.items():
        if new not in guides:
            raise SystemExit(f"교체 대상 없음: {src} -> {new}")
    inc = {t: sum(1 for cs in lb.values() if t in cs) for t in guides}
    low = {k: (inc.get(k, 0), v) for k, v in REQ.items() if inc.get(k, 0) < v}
    if low:
        raise SystemExit(f"유입 하한 미달: {low}")
    for s in V133_NEW:
        if inc.get(s, 0) < 4:
            raise SystemExit(f"v133 신규 유입 미달: {s} {inc.get(s, 0)}")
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
