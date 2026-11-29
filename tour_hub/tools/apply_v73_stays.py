#!/usr/bin/env python3
"""v73 찐숙소 — 교토 4곳·두바이 4곳을 stays.json 에 넣는다(지역 44 → 46곳, 숙소 190 → 198곳).

    python3 tools/apply_v73_stays.py

값은 tools/v73_stays.py 가 2026-11-29 트립닷컴 상세 페이지(HTTP 200)에서 읽은
한국어명·주소·평점·리뷰 수·1박 최저가이며, 이미지는 images/stays/{region}-{id}.jpg (600×600).
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
TODAY = "2026-11-29"
BASIS = "트립닷컴 1박 평균 최저가(2026-11-29 조회) · 2인 · 세금·봉사료 포함 여부는 결제 화면에서 확인"

REGIONS = [
    {"id": "kyoto", "name": "교토", "country": "일본", "count": 4,
     "top": "호텔 게이한 교토에키 미나미",
     "note": "교토는 교토역 앞(이동 편의)과 기온·가와라마치(도보 관광), 우메코지(료칸·온천)로 나뉩니다. 첫날과 마지막 날은 역 앞, 중간 날은 기온 쪽이 동선에 맞습니다.",
     "listUrl": ("https://kr.trip.com/hotels/list?city=734&display=%EA%B5%90%ED%86%A0&optionId=734"
                 "&optionType=City&optionName=%EA%B5%90%ED%86%A0"
                 "&Allianceid=11407530&SID=336341874&trip_sub1=hotel_kyoto&trip_sub3=D21372570"),
     "cityId": "734", "scope": "intl", "hub": None,
     "guides": [{"slug": "kyoto-2n3d-course-budget", "label": "교토 2박3일"}]},
    {"id": "dubai", "name": "두바이", "country": "아랍에미리트", "count": 4,
     "top": "어드레스 다운타운",
     "note": "두바이는 다운타운(부르즈 할리파·두바이몰), 마리나·JBR(해변), 비즈니스베이(가성비 5성)로 갈립니다. 환승 1박이면 다운타운, 휴양이면 JBR입니다.",
     "listUrl": ("https://kr.trip.com/hotels/list?city=220&display=%EB%91%90%EB%B0%94%EC%9D%B4&optionId=220"
                 "&optionType=City&optionName=%EB%91%90%EB%B0%94%EC%9D%B4"
                 "&Allianceid=11407530&SID=336341874&trip_sub1=hotel_dubai&trip_sub3=D21372570"),
     "cityId": "220", "scope": "intl", "hub": None,
     "guides": [{"slug": "dubai-stopover-3n4d-guide", "label": "두바이 3박4일"}]},
]

HOTELS = [
    {"region": "kyoto", "id": "44406716", "name": "호텔 게이한 교토에키 미나미", "en": "Hotel Keihan Kyoto Ekiminami",
     "star": 4, "type": "hotel", "typeLabel": "호텔", "score": 9.4, "reviews": 2033,
     "zone": "교토역", "access": "교토부 교토시 미나미구 히가시쿠조 무로마치 55 · 교토역 하치조 서쪽 출구 도보 1분",
     "reason": "리뷰 2,033개·9.4 — 교토역 바로 앞이라 짐을 두고 시내로 나가기 좋고, 웰컴드링크와 무료 짐 보관이 후기에 자주 나옵니다. 1박 231,957원.",
     "price": 231957, "themes": ["station"], "pointTags": ["교토역 도보 1분", "무료 짐 보관"]},
    {"region": "kyoto", "id": "993512", "name": "교토 타워 호텔", "en": "Kyoto Tower Hotel",
     "star": 4, "type": "hotel", "typeLabel": "호텔", "score": 8.9, "reviews": 570,
     "zone": "교토역", "access": "교토부 교토시 시모교구 히가시시오코지초 721-1 교토타워빌딩 5~9층 · 교토역 도보 1분",
     "reason": "리뷰 570개·8.9 — 교토타워빌딩 5~9층이라 객실에서 역이 바로 보이고, 교토타워 전망대 할인권을 줍니다. 1박 220,128원.",
     "price": 220128, "themes": ["station", "value"], "pointTags": ["교토타워 전망대 할인", "역 앞"]},
    {"region": "kyoto", "id": "81430815", "name": "교토 우메코지 카덴쇼", "en": "Kyoto Umekoji Kadensho",
     "star": 4, "type": "ryokan", "typeLabel": "료칸", "score": 9.5, "reviews": 1013,
     "zone": "우메코지", "access": "교토부 교토시 시모교구 스자쿠우치하타초 41-10 · JR 우메코지 교토니시역 앞",
     "reason": "리뷰 1,013개·9.5 — 프라이빗 온천 5개와 노천탕을 갖춘 료칸형 숙소입니다. 교토역까지 한 정거장이라 관광 뒤 온천으로 피로를 풀기 좋습니다. 1박 436,047원.",
     "price": 436047, "themes": ["onsen"], "pointTags": ["프라이빗 온천 5개", "노천탕"]},
    {"region": "kyoto", "id": "48693617", "name": "교토 기온 호텔", "en": "Kyoto Gion Hotel",
     "star": 4, "type": "hotel", "typeLabel": "호텔", "score": 8.7, "reviews": 140,
     "zone": "기온", "access": "교토부 교토시 히가시야마구 기요모토초 2-354-6 · 기온 하나미코지 도보 1분",
     "reason": "리뷰 140개·8.7 — 하나미코지·야사카 신사가 도보 5분 안이라 저녁 산책과 식당 이동이 편합니다. 4곳 중 1박 요금이 가장 낮습니다. 1박 158,982원.",
     "price": 158982, "themes": ["value"], "pointTags": ["기온 도보", "가성비"]},
    {"region": "dubai", "id": "756239", "name": "어드레스 다운타운", "en": "Address Downtown",
     "star": 5, "type": "hotel", "typeLabel": "호텔", "score": 9.1, "reviews": 61,
     "zone": "다운타운", "access": "아랍에미리트 두바이 셰이크 모하메드 빈 라시드 블러바드 · 두바이몰 250m",
     "reason": "리뷰 61개·9.1 — 두바이몰과 분수 쇼가 도보 거리이고 부르즈 할리파까지 12분입니다. 환승 1박이나 첫 방문에 동선이 가장 짧습니다. 1박 1,767,843원.",
     "price": 1767843, "themes": ["pool"], "pointTags": ["두바이몰 250m", "분수 뷰"]},
    {"region": "dubai", "id": "2524715", "name": "래디슨 블루 레지던스 두바이 마리나", "en": "The Radisson Blu Hotel Apartment Dubai Marina",
     "star": 4, "type": "apartment", "typeLabel": "레지던스", "score": 9.2, "reviews": 106,
     "zone": "두바이 마리나", "access": "아랍에미리트 두바이 알 마르사 스트리트 · 두바이 마리나 도보 8분",
     "reason": "리뷰 106개·9.2 — 침실 1~2개 아파트형이라 주방과 세탁기를 쓸 수 있습니다. 마리나 산책로와 마리나 몰이 도보권입니다. 1박 500,200원.",
     "price": 500200, "themes": ["family", "pool"], "pointTags": ["아파트형", "마리나 도보"]},
    {"region": "dubai", "id": "41589315", "name": "파라마운트 호텔 두바이", "en": "Paramount Hotel Dubai",
     "star": 5, "type": "hotel", "typeLabel": "호텔", "score": 8.7, "reviews": 169,
     "zone": "비즈니스베이", "access": "아랍에미리트 두바이 비즈니스베이 · 두바이몰 차로 5분",
     "reason": "리뷰 169개·8.7 — 할리우드 콘셉트 5성으로 두바이몰까지 차로 5분, 1박 579,190원으로 다운타운 5성보다 3분의 1 수준입니다.",
     "price": 579190, "themes": ["value", "pool"], "pointTags": ["5성 가성비", "두바이몰 5분"]},
    {"region": "dubai", "id": "1774695", "name": "힐튼 두바이 주메이라", "en": "Hilton Dubai Jumeirah",
     "star": 5, "type": "hotel", "typeLabel": "호텔", "score": 9.5, "reviews": 136,
     "zone": "JBR", "access": "아랍에미리트 두바이 더 워크 · JBR 해변 도보 7분",
     "reason": "리뷰 136개·9.5 — 전용 해변과 야외 수영장 2개를 갖춘 JBR 리조트입니다. 아이 동반 휴양에 맞고, 1박 592,422원입니다.",
     "price": 592422, "themes": ["ocean", "pool", "family"], "pointTags": ["전용 해변", "JBR 도보"]},
]


def main() -> int:
    p = D / "stays.json"
    s = json.loads(p.read_text(encoding="utf-8"))
    have_regions = {r["id"] for r in s["regions"]}
    for r in REGIONS:
        if r["id"] not in have_regions:
            s["regions"].append(r)
    have = {h["id"] for h in s["hotels"]}
    added = 0
    for h in HOTELS:
        if h["id"] in have:
            continue
        img = ROOT / "images" / "stays" / f"{h['region']}-{h['id']}.jpg"
        assert img.exists(), img
        assert Image.open(img).size == (600, 600), img
        row = {
            "region": h["region"], "id": h["id"], "name": h["name"], "en": h["en"], "star": h["star"],
            "type": h["type"], "typeLabel": h["typeLabel"], "score": h["score"], "reviews": h["reviews"],
            "sub": {}, "zone": h["zone"], "access": h["access"], "reason": h["reason"], "price": h["price"],
            "priceBasis": BASIS, "img": f"images/stays/{h['region']}-{h['id']}.jpg",
            "url": ("https://kr.trip.com/hotels/detail/?cityId="
                    + ("734" if h["region"] == "kyoto" else "220")
                    + f"&hotelId={h['id']}&curr=KRW&Allianceid=11407530&SID=336341874"
                    + f"&trip_sub1=stays_{h['region']}_{h['id']}&trip_sub3=D21372570"),
            "themes": h["themes"], "pointTags": h["pointTags"],
        }
        s["hotels"].append(row)
        added += 1
    s["v73"] = (f"{TODAY}: 교토·두바이 지역(각 4곳)을 새로 넣었습니다. 트립닷컴 상세 페이지(HTTP 200)에서 "
                "한국어명·주소·평점·리뷰 수·1박 최저가를 확인했고, 요금 기준은 평균 최저가라 결제 화면에서 다시 확인해야 합니다.")
    p.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"[v73] hotels {len(s['hotels'])} · regions {len(s['regions'])} (added {added})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
