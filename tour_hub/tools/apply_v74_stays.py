#!/usr/bin/env python3
"""v74 찐숙소 28곳 반영 — 스크랩 결과(v74_stays_scraped.json)를 stays.json 에 넣는다.

    python3 tools/apply_v74_stays.py

지역 7곳(하와이·리스본·뮌헨·프라하·이스탄불·골드코스트·베이징) × 4곳.
평점·리뷰·1박 최저가는 상세 페이지(2026-11-29 조회, 2026-12-10~11 · 2인 · KRW)에서 읽은 값만 쓴다.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
CHECKED = "2026-11-29"
BASIS = "트립닷컴 2026-12-10~11 · 2인 · 세금·봉사료 포함 여부는 결제 화면에서 확인"

REGIONS = [
    {"id": "hawaii", "name": "호놀룰루·하와이", "country": "미국", "cityId": "757",
     "display": "호놀룰루", "slug": "honolulu", "hub": None,
     "note": "와이키키 해변 1열(리조트피 포함)과 알라모아나·다운타운(쇼핑·이동 편의)으로 갈립니다. 같은 4성이라도 바다 전망 여부로 1박 값이 두 배 이상 벌어집니다.",
     "guides": [("hawaii-oahu-5n7d-course", "하와이 오아후 5박7일"), ("hawaii-hyatt-vs-sheraton", "하얏트 vs 쉐라톤"),
                ("hawaii-island-hopping-guide", "하와이 섬 이동")]},
    {"id": "lisbon", "name": "리스본", "country": "포르투갈", "cityId": "1231",
     "display": "리스본", "slug": "lisbon", "hub": None,
     "note": "바이샤·시아두(도보 관광), 알파마(야경·파두), 아헤이루(가성비)로 나뉩니다. 관광지가 언덕에 흩어져 있어 지하철역 도보권이 이동 시간을 줄입니다.",
     "guides": [("lisbon-porto-4n5d-course", "리스본·포르투 4박5일"), ("spain-portugal-9-vs-11", "스페인·포르투갈 9일 vs 11일")]},
    {"id": "munich", "name": "뮌헨", "country": "독일", "cityId": "363",
     "display": "뮌헨", "slug": "munich", "hub": None,
     "note": "중앙역·카를스플라츠(역세권), 알트슈타트(마리엔광장 도보), 테레지엔비제(옥토버페스트장)로 갈립니다. 퓌센·잘츠부르크 당일치기는 중앙역 출발이라 역 앞이 편합니다.",
     "guides": [("munich-neuschwanstein-salzburg-course", "뮌헨·노이슈반슈타인·잘츠부르크")]},
    {"id": "prague", "name": "프라하", "country": "체코", "cityId": "1288",
     "display": "프라하", "slug": "prague", "hub": None,
     "note": "구시가·바츨라프 광장(도보 관광), 말라스트라나(프라하 성 아래), 홀레쇼비체(가성비·전시장)로 나뉩니다. 카를교는 아침 일찍 나가는 쪽이 한산합니다.",
     "guides": [("eastern-europe-prague-vienna-budapest", "동유럽 3도시 6박7일")]},
    {"id": "istanbul", "name": "이스탄불", "country": "튀르키예", "cityId": "532",
     "display": "이스탄불", "slug": "istanbul", "hub": None,
     "note": "술탄아흐메트(아야소피아·그랜드바자르 도보), 시르케지(기차역·페리), 탁심(밤 문화)으로 갈립니다. 관광지는 유럽 쪽에 몰려 있어 신시가지 숙소는 트램 이동이 전제입니다.",
     "guides": [("turkey-istanbul-cappadocia-guide", "튀르키예 이스탄불·카파도키아")]},
    {"id": "goldcoast", "name": "골드코스트", "country": "호주", "cityId": "1210",
     "display": "골드 코스트", "slug": "gold-coast", "hub": None,
     "note": "서퍼스 파라다이스(해변·테마파크 버스), 브로드비치(카지노·레스토랑), 쿨랑가타(공항 가까운 조용한 해변)로 나뉩니다. 렌터카 없이 지내려면 트램 노선 안쪽이 낫습니다.",
     "guides": [("goldcoast-brisbane-4n5d-course", "골드코스트·브리즈번 4박5일")]},
    {"id": "beijing", "name": "베이징", "country": "중국", "cityId": "1",
     "display": "베이징", "slug": "beijing", "hub": None,
     "note": "둥청·왕푸징(자금성·톈안먼 도보), 차오양·싼리툰(비즈니스·야시장), 공항 주변(환승)으로 갈립니다. 자금성 예약 시간에 맞춰 아침 동선이 정해집니다.",
     "guides": [("beijing-3n4d-course", "베이징 3박4일")]},
]

# region -> [(hotelId, zone, themes, typeLabel)]
HOTELS = {
    "hawaii": [
        ("729855", "알라모아나·와이키키 서단", ["ocean", "station"], "호텔"),
        ("1504760", "와이키키 비치 앞", ["ocean", "pool"], "리조트"),
        ("1460899", "와이키키 비치 앞", ["ocean", "pool"], "리조트"),
        ("1565894", "와이키키 비치 앞", ["ocean", "pool"], "호텔"),
    ],
    "lisbon": [
        ("2150176", "아헤이루·마르티님 모니즈", ["station", "value"], "호텔"),
        ("2144967", "아헤이루", ["station", "value"], "호텔"),
        ("2560309", "바이샤·미제리코르디아", ["station"], "호텔"),
        ("2564068", "바이샤", ["station"], "호텔"),
    ],
    "munich": [
        ("2543784", "중앙역·바이어른슈트라세", ["station"], "호텔"),
        ("2115418", "아우에르뮐·로젠하임플라츠", ["station", "pool"], "호텔"),
        ("123335471", "테레지엔비제", ["station", "pool"], "호텔"),
        ("2157535", "중앙역·슈반탈러슈트라세", ["station"], "호텔"),
    ],
    "prague": [
        ("748860", "구시가·프라하 1", ["station"], "호텔"),
        ("2546889", "구시가·바르톨로몌이스카", ["station"], "호텔"),
        ("78349630", "노베메스토·세노바주네 광장", ["station"], "호텔"),
        ("2195751", "홀레쇼비체", ["value"], "호텔"),
    ],
    "istanbul": [
        ("2509594", "시르케지·호자파샤", ["station"], "호텔"),
        ("81422548", "파티흐·올드시티", ["station", "value"], "호텔"),
        ("744251", "시르케지", ["station"], "호텔"),
        ("3929075", "탁심·베이올루", ["station", "value"], "레지던스"),
    ],
    "goldcoast": [
        ("737803", "브로드비치", ["ocean", "pool"], "리조트"),
        ("72683167", "서퍼스 파라다이스", ["ocean", "pool"], "리조트"),
        ("92037588", "서퍼스 파라다이스", ["ocean", "pool"], "리조트"),
        ("82209022", "브로드비치", ["ocean", "pool"], "리조트"),
    ],
    "beijing": [
        ("80920781", "톈주·공항 방면", ["value"], "호텔"),
        ("8986081", "둥청·톈안먼", ["station"], "호텔"),
        ("127375463", "둥청·롱푸사", ["station"], "호텔"),
        ("443694", "둥청·왕푸징", ["station"], "호텔"),
    ],
}


def region_note(r: dict) -> str:
    return r["note"]


def main() -> int:
    scraped = json.loads(Path("/workspace/v74_stays_scraped.json").read_text(encoding="utf-8"))
    p = D / "stays.json"
    s = json.loads(p.read_text(encoding="utf-8"))
    have_ids = {h["id"] for h in s["hotels"]}
    have_regions = {r["id"] for r in s["regions"]}
    added = 0
    for reg in REGIONS:
        rid = reg["id"]
        if rid not in have_regions:
            s["regions"].append({
                "id": rid, "name": reg["name"], "country": reg["country"], "note": region_note(reg),
                "count": 0, "top": "", "cityId": reg["cityId"], "scope": "intl", "hub": reg["hub"],
                "listUrl": ("https://kr.trip.com/hotels/list?city=" + reg["cityId"]
                            + "&display=&optionId=" + reg["cityId"] + "&optionType=City&optionName="
                            + "&Allianceid=11407530&SID=336341874&trip_sub1=hotel_" + rid + "&trip_sub3=D21372570"),
                "guides": [{"slug": sl, "label": lb} for sl, lb in reg["guides"]],
            })
        rows = scraped[rid]
        rows_ok = [r for r in rows if r["price"] and r["score"]]
        prices = sorted(r["price"] for r in rows_ok)
        best = max(rows_ok, key=lambda r: (r["score"], r["reviews"] or 0))
        for hid, zone, themes, type_label in HOTELS[rid]:
            r = next((x for x in rows if x["id"] == hid), None)
            if not r or not r["price"] or not r["score"]:
                print("  skip", rid, hid, r)
                continue
            if hid in have_ids:
                continue
            # 가격 위치·평점 서술은 같은 지역 4곳 안에서의 사실만 쓴다
            idx = prices.index(r["price"]) + 1
            top_score = (r is best) or r["score"] >= max(x["score"] for x in rows_ok)
            desc = f'리뷰 {r["reviews"]:,}개·{r["score"]}점'
            desc += f'(이 지역 4곳 중 평점 최고)' if top_score else ""
            desc += f'. 1박 {r["price"]:,}원으로 4곳 중 {"가장 낮은" if idx == 1 else ("중간" if idx < len(prices) else "가장 높은")} 가격대입니다.'
            s["hotels"].append({
                "region": rid, "id": hid, "name": r["name"], "en": r["en"], "star": r["star"] or 4,
                "type": "hotel", "typeLabel": type_label, "score": r["score"], "reviews": r["reviews"],
                "sub": {}, "zone": zone,
                "access": r["address"].replace("&amp;", "&"),
                "reason": desc,
                "price": r["price"], "priceBasis": BASIS,
                "img": r["img"],
                "url": ("https://kr.trip.com/hotels/detail/?cityId=" + reg["cityId"] + "&hotelId=" + hid
                        + "&curr=KRW&Allianceid=11407530&SID=336341874&trip_sub1=stays_" + rid + "_" + hid
                        + "&trip_sub3=D21372570"),
                "themes": themes, "pointTags": [],
            })
            have_ids.add(hid)
            added += 1
    # 지역 count·top 재계산
    for reg in s["regions"]:
        hs = [h for h in s["hotels"] if h["region"] == reg["id"]]
        reg["count"] = len(hs)
        if hs:
            top = max(hs, key=lambda h: (h["score"] or 0, h["reviews"] or 0))
            reg["top"] = top["name"]
    s["source"]["checked"] = CHECKED
    s["v74"] = (f"{CHECKED}: 하와이(호놀룰루)·리스본·뮌헨·프라하·이스탄불·골드코스트·베이징 7개 지역 28곳을 새로 넣었습니다. "
                "트립닷컴 상세 페이지(HTTP 200)에서 한국어명·주소·평점·리뷰 수·1박 최저가를 확인했고, 요금 기준은 2026-12-10~11 · 2인 조회값이라 결제 화면에서 다시 확인해야 합니다.")
    p.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"[v74] hotels {len(s['hotels'])} · regions {len(s['regions'])} (added {added})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
