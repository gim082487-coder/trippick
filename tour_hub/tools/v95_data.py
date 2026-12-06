#!/usr/bin/env python3
"""v95 데이터 — ① 스위스·암스테르담 도시 허브 ② 교토 맛집 5곳 ③ 스위스·암스테르담 가이드 연결.

    python3 tools/v95_data.py

- city_hubs.json 에 switzerland(zurich)·amsterdam 추가 (33 → 35곳)
- tripcom.json 에 취리히·암스테르담 숙소 목록, 서울–취리히·서울–암스테르담 항공권 추가
  (숙소 URL 은 kr.trip.com 도시 목록 city=434 취리히 / city=176 암스테르담 — 2026-12-06 열어 제목 확인)
- restaurants.json 에 kyoto 5곳 — 공식 메뉴판·공식 안내로 가격·영업시간·휴무 확인(2026-12-06),
  지도 링크는 place_id 대신 Google 지도 검색 URL(mapQ)을 쓴다(place_id 미확보).
- guides.json 의 스위스 가이드 4편·암스테르담 1편에 toolHub 를 붙여 새 허브로 연결.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-06"


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def dump(name: str, obj) -> None:
    (DATA / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def backup(name: str, tag: str) -> None:
    src, dst = DATA / name, DATA / f"{name}.bak-{tag}"
    if not dst.exists():
        shutil.copy2(src, dst)


# ---------------------------------------------------------------- tripcom
TRIPCOM_ADD = {
    "hotels": [
        {
            "city": "취리히",
            "flag": "ch",
            "sub": "중앙역·구시가지 · 3~4성",
            "note": "역 도보권 우선",
            "url": ("https://kr.trip.com/hotels/list?city=434&Allianceid=11407530"
                    "&SID=336341874&trip_sub1=hotel_zurich&trip_sub3=D21372570"),
            "cityId": "zurich",
            "tags": ["value", "station"],
        },
        {
            "city": "암스테르담",
            "flag": "nl",
            "sub": "운하 링·박물관 지구 · 3~4성",
            "note": "중앙역·박물관 지구",
            "url": ("https://kr.trip.com/hotels/list?city=176&Allianceid=11407530"
                    "&SID=336341874&trip_sub1=hotel_amsterdam&trip_sub3=D21372570"),
            "cityId": "amsterdam",
            "tags": ["value"],
        },
    ],
    "flights": [
        {
            "route": "서울 → 취리히",
            "sub": "인천 출발 · 취리히(ZRH) · 1회 경유",
            "url": ("https://kr.trip.com/flights/Seoul-to-Zurich/tickets-SEL-ZRH?flighttype=S"
                    "&dcity=SEL&acity=ZRH&Allianceid=11407530&SID=336341874"
                    "&trip_sub1=flight_sel_zrh&trip_sub3=D21275837"),
            "tags": ["flight"],
        },
        {
            "route": "서울 → 암스테르담",
            "sub": "인천 출발 · 스키폴(AMS) · 직항·경유",
            "url": ("https://kr.trip.com/flights/Seoul-to-Amsterdam/tickets-SEL-AMS?flighttype=S"
                    "&dcity=SEL&acity=AMS&Allianceid=11407530&SID=336341874"
                    "&trip_sub1=flight_sel_ams&trip_sub3=D21275837"),
            "tags": ["flight"],
        },
    ],
}

# ---------------------------------------------------------------- 도시 허브
SWISS_GUIDES = [
    "switzerland-travel-tips-saving-guide",
    "swiss-interlaken-grindelwald-first-guide",
    "switzerland-jungfrau-zermatt-pass",
    "swiss-travel-pass-vs-half-fare-guide",
]

HUBS_ADD = [
    {
        "slug": "switzerland",
        "name": "스위스",
        "nav": "스위스",
        "cityIds": ["zurich"],
        "country": "ch",
        "flag": "ch",
        "kicker": "SWITZERLAND",
        "seoTitle": "스위스 여행 — 패스·융프라우·그린델발트·취리히 숙소 총정리 (2026년 12월) | 트립픽",
        "metaDesc": (
            "스위스 트래블 패스 3일 254프랑·하프 페어 카드 150프랑, 융프라우 왕복 281프랑(하프페어 140.60프랑), "
            "그린델발트 피르스트 76프랑, 12월 낮 4도·일몰 16:40, 취리히 숙소와 관련 가이드 4편을 한 페이지에. "
            "2026년 12월 6일 확인 기준입니다."
        ),
        "keywords": (
            "스위스 여행, 스위스 패스, 스위스 트래블 패스 가격, 하프 페어 카드, 융프라우요흐 비용, "
            "그린델발트 피르스트, 인터라켄 여행, 체르마트, 취리히 숙소, 취리히 항공권, 스위스 물가, 스위스 12월"
        ),
        "h1": "스위스 여행, <em>패스·산악열차·숙소</em>를 한 페이지에",
        "intro": (
            "스위스는 한 끼 30프랑, 산악열차 왕복 280프랑짜리 나라입니다. 그래서 결론이 패스에서 갈립니다. "
            "장거리를 3일 안에 세 번 이상 옮기면 트래블 패스 3일 254프랑이, 한 도시에 머물며 융프라우만 오르면 "
            "하프 페어 카드 150프랑이 이깁니다. 융프라우요흐 왕복은 정가 281프랑이지만 하프 페어로 140.60프랑, "
            "그린델발트 피르스트 곤돌라는 76프랑(하프 페어 38프랑)입니다. 12월 도시는 낮 4도·일몰 16:40이라 "
            "산악 일정은 오전에 잡아야 하고, 취리히 숙소는 중앙역 도보권이 짐에 유리합니다. 아래에서 패스 계산, "
            "산악열차, 4박5일 동선, 숙소 순서로 확인하세요."
        ),
        "tours": [],
        "tourNote": (
            "스위스는 단독 버스투어보다 기차·곤돌라로 직접 도는 쪽이 일반적이라, 상품 대신 패스 계산과 "
            "구간 요금을 숫자로 정리했습니다. 아래 가이드 4편에서 패스 본전과 산악열차 요금을 먼저 확인하세요."
        ),
        "giftFallback": (
            "스위스는 유럽연합이 아니라 출국 때 세관 확인을 거치는 별도 환급 절차를 씁니다. 초콜릿·시계처럼 "
            "현지에서 사는 품목은 가게에서 서류를 받아 공항에서 처리해야 하니, 준비물 링크로 출발 전에 챙길 것만 모았습니다."
        ),
        "foodFallback": (
            "스위스 맛집은 아직 영업 상태와 메뉴 가격을 확인하지 못했습니다. 대신 마트(Coop·Migros) 샌드위치 "
            "5~8프랑, 레스토랑 점심 20~30프랑, 저녁 35~60프랑 기준으로 식비를 잡으면 됩니다. 아래 가이드에 "
            "마트 식사와 수돗물로 하루 식비를 줄이는 방법이 있습니다."
        ),
        "hotels": ["zurich"],
        "flight": "취리히",
        "tripcomCity": "zurich",
        "image": "images/v93/switzerland-travel-tips-saving-guide.jpg",
        "imageAlt": "스위스 인터라켄의 호수와 알프스 산",
        "imageW": 1200,
        "imageH": 800,
        "guides": SWISS_GUIDES,
        "tips": [
            {"k": "트래블 패스", "v": "3일 254 · 4일 309 · 6일 399프랑"},
            {"k": "하프 페어", "v": "150프랑(1개월) · 열차·곤돌라 50%"},
            {"k": "융프라우", "v": "왕복 281프랑 · 하프페어 140.60프랑"},
            {"k": "피르스트", "v": "곤돌라 왕복 76프랑 · 하프페어 38프랑"},
            {"k": "12월", "v": "낮 4도 · 일몰 16:40 · 산악은 오전"},
        ],
        "updated": DATE,
        "imageCredit": "사진: Ank Kumar / Wikimedia Commons, CC BY-SA 4.0",
    },
    {
        "slug": "amsterdam",
        "name": "암스테르담",
        "nav": "암스테르담",
        "cityIds": ["amsterdam"],
        "country": "nl",
        "flag": "nl",
        "kicker": "AMSTERDAM",
        "seoTitle": "암스테르담 여행 — 반고흐·안네 프랑크·운하 크루즈·숙소 총정리 (2026년 12월) | 트립픽",
        "metaDesc": (
            "암스테르담 반고흐 미술관 25유로(2027년 26유로), 안네 프랑크의 집 16.50유로·6주 전 화요일 10시 오픈, "
            "운하 크루즈 13.50유로부터, 12월 일몰 16:29, 스키폴 공항에서 중앙역 15~20분, 숙소와 가이드 1편을 "
            "한 페이지에. 2026년 12월 6일 확인 기준입니다."
        ),
        "keywords": (
            "암스테르담 여행, 암스테르담 반고흐 미술관 예약, 안네 프랑크의 집 티켓, 암스테르담 운하 크루즈 가격, "
            "암스테르담 숙소, 스키폴 공항 시내 이동, 암스테르담 12월 날씨, 암스테르담 2박3일"
        ),
        "h1": "암스테르담 여행, <em>예약 3곳·운하·숙소</em>를 한 페이지에",
        "intro": (
            "암스테르담에서 시간을 정해야 하는 건 세 곳입니다. 반고흐 미술관 25유로, 안네 프랑크의 집 16.50유로, "
            "운하 크루즈 13.50유로부터. 앞의 두 곳은 시간지정 온라인 티켓만 받고, 안네 프랑크의 집은 6주 전 "
            "화요일 10시에 표가 한 번에 풀립니다. 이 구조를 모르면 현장에서 두 곳 다 놓칩니다. 12월 일몰은 16:29라 "
            "운하 크루즈는 낮 시간에, 박물관은 오전 첫 시간에 잡는 편이 낫습니다. 숙소는 운하 링(중앙역 도보), "
            "박물관 지구, 스키폴 공항 셋 중에서 고르면 됩니다. 아래에서 예약, 요금, 동선, 숙소 순서로 확인하세요."
        ),
        "tours": [],
        "tourNote": (
            "암스테르담은 시내가 좁아 걸어서 도는 쪽이 빠릅니다. 버스투어 대신 반고흐·안네 프랑크·운하 크루즈 "
            "예약 시간을 축으로 하루를 짜는 게 일반적이라, 아래 가이드에서 예약 오픈 시각과 동선을 확인하세요."
        ),
        "giftFallback": (
            "네덜란드는 유럽연합 국가라 출국 때 공항에서 텍스리펀을 받습니다. 스트룹와플·치즈처럼 부피가 있는 "
            "기념품보다, 출발 전에 챙겨야 하는 어댑터·보조배터리 같은 준비물 링크만 모았습니다."
        ),
        "foodFallback": (
            "암스테르담 맛집은 아직 영업 상태와 메뉴 가격을 확인하지 못했습니다. 대신 스트룹와플 3~5유로, "
            "패스트푸드 한 끼 10~15유로, 레스토랑 저녁 25~40유로 기준으로 식비를 잡으면 됩니다."
        ),
        "hotels": ["amsterdam"],
        "flight": "암스테르담",
        "tripcomCity": "amsterdam",
        "image": "images/v92/amsterdam-canal-cruise-anne-frank-vangogh-guide.jpg",
        "imageAlt": "암스테르담 담락 운하와 집들",
        "imageW": 1200,
        "imageH": 800,
        "guides": ["amsterdam-canal-cruise-anne-frank-vangogh-guide"],
        "tips": [
            {"k": "반고흐", "v": "25유로 · 12월 09:00~17:00"},
            {"k": "안네 프랑크", "v": "16.50유로 · 6주 전 화요일 10시"},
            {"k": "운하 크루즈", "v": "1시간 13.50유로부터"},
            {"k": "공항→중앙역", "v": "기차 15~20분"},
            {"k": "12월", "v": "일몰 16:29 · 크루즈는 낮에"},
        ],
        "updated": DATE,
        "imageCredit": "사진: Basile Morin / Wikimedia Commons, CC BY-SA 4.0",
    },
]

# ---------------------------------------------------------------- 교토 맛집
KYOTO = {
    "id": "kyoto",
    "name": "교토",
    "flag": "f-jp",
    "country": "jp",
    "checked": DATE,
    "fx": "100엔 = 821원(2026-12-06)",
    "intro": (
        "교토는 역 앞 라멘부터 니시키 시장 다시마키까지, 한 끼 700~1,900엔 안에서 다섯 곳이 이어집니다. "
        "아침은 06:00에 여는 本家第一旭, 점심은 三条 かつくら, 오후 간식은 니시키 시장 三木鶏卵과 "
        "出町ふたば, 저녁은 1861년 창업 니신소바 松葉 순서입니다. 값은 모두 2026년 12월 6일 공식 메뉴판·"
        "공식 안내에서 확인한 세금 포함 가격이고, 환율은 100엔 = 821원입니다."
    ),
    "items": [
        {
            "id": "ky-daiichiasahi",
            "area": "교토역",
            "name": "本家第一旭 本店",
            "nameKo": "혼케 다이이치아사히 본점",
            "category": "라멘",
            "slot": "아침",
            "dish": "교토 쇼유 라멘 (차슈·구조네기·모야시)",
            "price": "980엔 · 약 8,000원 (특제 1,230엔 · 미니 830엔)",
            "hours": "06:00~翌01:00",
            "closed": "목요일",
            "wait": "피크 30~40분 · 31석 · 예약 불가",
            "tip": (
                "1947년 창업, 라멘 WEST 백명점 7년 연속. 후시미 생쇼유 스프에 차슈·구조네기·모야시. "
                "교토역 도보 4분이라 새벽 도착이나 아침 첫 끼로 동선이 맞습니다. 교자 350엔·라이스 200엔."
            ),
            "caution": "현금·카드·QR 가능",
            "mapQ": "本家第一旭 本店 京都",
            "rating": "4.0",
            "reviews": "9,253",
        },
        {
            "id": "ky-katsukura",
            "area": "데라마치·산조",
            "name": "名代とんかつ かつくら 三条本店",
            "nameKo": "나다이 돈카츠 카츠쿠라 산조 본점",
            "category": "돈카츠",
            "slot": "점심",
            "dish": "히레카츠 정식 · 야사이마키카츠",
            "price": "1,800엔~ · 약 14,800원 (예산 1,500~2,999엔)",
            "hours": "11:00~21:00 (L.O. 20:30)",
            "closed": "없음 (연중무휴)",
            "wait": "점심 20분 안팎 · 예약 불가",
            "tip": (
                "교토에서 시작한 돈카츠 체인 본점. 2026년 12월 3일부터 '겨울 정식'을 냅니다. "
                "다시·양배추·밥 리필이 무료이고, 1인 예산은 1,500~2,999엔입니다. "
                "교토시청 앞역 도보 3분이라 니시키 시장·데라마치 쇼핑과 붙여 잡기 좋습니다."
            ),
            "caution": "카드·전자머니·QR 가능",
            "mapQ": "名代とんかつ かつくら 三条本店 京都",
        },
        {
            "id": "ky-mikikeiran",
            "area": "니시키 시장",
            "name": "三木鶏卵 錦 本店",
            "nameKo": "미키케이란 니시키 본점",
            "category": "다시마키",
            "slot": "간식",
            "dish": "다시마키 (소 690 · 중 1,050 · 대 1,700엔)",
            "price": "690엔 · 약 5,700원부터",
            "hours": "09:00~17:00",
            "closed": "연초(12월 21일~1월 7일) 외 무휴",
            "wait": "줄 서서 즉석 5~10분 · 포장",
            "tip": (
                "1928년 창업 다시마키 전문점. 니시키 시장 지하수와 리시리 곤부로 다시를 내고, "
                "강불에서 앞으로 마는 '교와키' 방식입니다. 오세치·정월 상차림용으로 사는 집이 많아 "
                "연말에는 오전에 나갑니다. 우마키 2,800엔, 후쿠사야키 580엔."
            ),
            "caution": "현금·카드·QR 가능 · 연초 휴무",
            "mapQ": "三木鶏卵 錦 本店 京都",
        },
        {
            "id": "ky-demachifutaba",
            "area": "데마치야나기",
            "name": "出町ふたば",
            "nameKo": "데마치 후타바",
            "category": "화과자",
            "slot": "간식",
            "dish": "名代豆餅 (아카엔도 콩 모치)",
            "price": "280엔 · 약 2,300원 (이나카다이후쿠 300엔)",
            "hours": "08:30~17:30",
            "closed": "화요일·제4수요일 (공휴일이면 다음날)",
            "wait": "주말 30분 이상 · 현금만",
            "tip": (
                "1899년 창업. 홋카이도 후라노산 아카엔도 콩과 시가현 하부타모치 쌀로 만드는 명대 콩모치가 "
                "간판입니다. 당일 소비이고, 다이닝 없이 포장만 합니다. 가모가와 델타·시모가모 신사 "
                "들르는 날 동선에 넣으세요. 데마치야나기역 도보 2분."
            ),
            "caution": "현금만 · 카드·QR 불가",
            "mapQ": "出町ふたば 京都",
        },
        {
            "id": "ky-matsuba",
            "area": "기온·시조",
            "name": "総本家にしんそば 松葉",
            "nameKo": "소혼케 니신소바 마츠바",
            "category": "소바",
            "slot": "저녁",
            "dish": "니신소바 (간 청어 조림을 얹은 온소바)",
            "price": "1,870엔 · 약 15,300원 (시그레고항 세트 2,255엔)",
            "hours": "10:30~21:00 (L.O. 20:30)",
            "closed": "수요일 (공휴일이면 영업)",
            "wait": "회전 빠름 · 110석",
            "tip": (
                "1861년 창업, 니신소바 원조. 난좌 옆·가모가와를 끼고 앉습니다. 청어를 먼저 먹고 "
                "국물에 풀어 먹는 방식이고, 유리네 우동 1,200엔·가모세이로 2,420엔도 있습니다. "
                "기온 산책 후 저녁으로 잡기 좋고, 시조 대교를 건너면 폰토초입니다."
            ),
            "caution": "카드·전자머니 가능 · 수요일 휴무",
            "mapQ": "総本家にしんそば松葉 京都",
        },
    ],
}


def main() -> int:
    # 0) 교토 허브 — 맛집 5곳 연결·소개·메타 갱신 (v95)
    backup("city_hubs.json", "v95")
    _h = load("city_hubs.json")
    _hubs = {h["slug"]: h for h in _h["cities"]}
    if "kyoto" in _hubs:
        k = _hubs["kyoto"]
        k["restaurants"] = "kyoto"
        k["updated"] = DATE
        k["seoTitle"] = "교토 여행 코스·버스·맛집 5곳·숙소 총정리 (2026년 12월) | 트립픽"
        k["metaDesc"] = (
            "교토 버스 230엔·1일권 1,100엔, 청수사·금각사 500엔, 맛집 5곳(라면 980엔·니신소바 1,870엔·"
            "다시마키 690엔·콩모치 280엔), 버스투어 2인 160,900원, 숙소 4곳 158,982원부터. 2026년 12월 확인."
        )
        k["intro"] = k["intro"].rstrip() + (
            " 맛집은 교토역 라멘 980엔부터 니시키 시장 다시마키 690엔, 기온 니신소바 1,870엔까지 다섯 곳을 "
            "2026년 12월 6일 공식 메뉴판으로 확인해 실었습니다."
        )
    # v95 신규 가이드 → 소속 허브 guides 목록 맨 앞에 연결
    _new = {
        "osaka": ["osaka-newyear-hatsumode-hours-guide"],
        "kyoto": ["kyoto-hatsumode-okera-crowd-guide"],
        "fukuoka": ["fukuoka-newyear-sansha-mairi-guide"],
        "tokyo": ["tokyo-fukubukuro-hatsuuri-2027-guide"],
        "taipei": ["taipei-newyear-101-countdown-beitou-onsen-guide"],
        "chiangmai": ["chiangmai-bangkok-cool-season-guide"],
        "paris": ["paris-london-january-sale-shopping-guide"],
        "nagoya": ["shirakawago-winter-lightup-2027-guide"],
        "jeju": ["jeju-winter-camellia-tangerine-guide"],
    }
    import re as _re
    for _h2 in _h["cities"]:
        _n = len(_h2.get("guides") or [])
        if _n and _h2.get("metaDesc"):
            _h2["metaDesc"] = _re.sub(r"관련 가이드 \d+편", f"관련 가이드 {_n}편", _h2["metaDesc"])
    for _slug, _slugs in _new.items():
        if _slug not in _hubs:
            continue
        _cur = [x for x in (_hubs[_slug].get("guides") or []) if x not in _slugs]
        _hubs[_slug]["guides"] = _slugs + _cur
        _hubs[_slug]["updated"] = DATE
    dump("city_hubs.json", _h)

    # 1) tripcom 숙소·항공권
    backup("tripcom.json", "v95")
    tc = load("tripcom.json")
    have_h = {h.get("cityId") for h in tc["hotels"]}
    for h in TRIPCOM_ADD["hotels"]:
        if h["cityId"] not in have_h:
            tc["hotels"].append(h)
    have_f = {f["route"] for f in tc["flights"]}
    for f in TRIPCOM_ADD["flights"]:
        if f["route"] not in have_f:
            tc["flights"].append(f)
    dump("tripcom.json", tc)
    print(f"[v95] tripcom 숙소 {len(tc['hotels'])} · 항공 {len(tc['flights'])}")

    # 2) 도시 허브 2곳
    backup("city_hubs.json", "v95")
    hubs = load("city_hubs.json")
    have = {h["slug"] for h in hubs["cities"]}
    for h in HUBS_ADD:
        if h["slug"] in have:
            hubs["cities"] = [h if x["slug"] == h["slug"] else x for x in hubs["cities"]]
        else:
            hubs["cities"].append(h)
    hubs["updated"] = DATE
    hubs["indexTitle"] = (f"도시별 여행 페이지 {len(hubs['cities'])}곳 — 투어·맛집·선물·숙소 한 번에 | 트립픽")
    dump("city_hubs.json", hubs)
    print(f"[v95] 도시 허브 {len(hubs['cities'])}곳")

    # 3) 교토 맛집
    backup("restaurants.json", "v95")
    rest = load("restaurants.json")
    rest["cities"] = [c for c in rest["cities"] if c["id"] != "kyoto"] + [KYOTO]
    rest["note"] = (
        rest["note"].split(" v95(")[0]
        + " v95(2026-12-06): 교토 5곳을 추가했습니다. 本家第一旭 본점·松葉·三木鶏卵·出町ふたば·かつくら 三条본점으로, "
        "가격은 각 가게 공식 메뉴판·공식 안내(2026-12-06 확인)에 적힌 세금 포함 가격만 실었고 100엔 = 821원으로 환산했습니다. "
        "교토 5곳의 지도 링크는 place_id 대신 Google 지도 검색 링크(지도에서 영업시간·임시휴무 확인)를 씁니다."
    )
    rest["checked"] = DATE
    dump("restaurants.json", rest)
    print(f"[v95] 맛집 도시 {len(rest['cities'])}곳 · 교토 {len(KYOTO['items'])}곳")

    # 4) 가이드 → 허브 연결
    backup("guides.json", "v95")
    g = load("guides.json")
    link = {s: "switzerland" for s in SWISS_GUIDES}
    link["amsterdam-canal-cruise-anne-frank-vangogh-guide"] = "amsterdam"
    n = 0
    for item in g["guides"]:
        if item["slug"] in link:
            item["toolHub"] = link[item["slug"]]
            n += 1
    dump("guides.json", g)

    backup("guide_extra.json", "v95")
    e = load("guide_extra.json")
    for slug, hub in link.items():
        ex = e["guides"].setdefault(slug, {})
        ex["hub"] = hub
    dump("guide_extra.json", e)
    print(f"[v95] 가이드 {n}편 toolHub 연결 (스위스 4 · 암스테르담 1)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
