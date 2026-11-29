#!/usr/bin/env python3
"""v71 — 신규 가이드 3편 메타데이터(guides.json·guide_extra.json) + 안산·대부도 숙소 4곳(stays.json).

    python3 tools/apply_v71_guides.py

값은 2026-11-29 확인분이다.
- 나트랑·달랏: 깜란공항 18번 버스 50,000동(50~60분), 꾸옥떼 300,000/360,000동, GSM 350,000/400,000동,
  FUTA 175,000동, 빈원더스 1,050,000동(16시 이후 700,000동), I-Resort 머드 400,000동(1~3인 탕),
  탑바 350,000동, 다딴라 80,000동·코스터3 250,000동, 케이블카 150,000동
- 일본 IC: Suica 1,000~10,000엔(보증금 500엔), Welcome Suica 28일·현금 충전만,
  Welcome Suica Mobile 180일, TOURIST PASMO 28일(2026-05-20), ICOCA 2,000엔, 환불 수수료 220엔
- 입국 세관: 800달러·술 2L/$400·담배 200개비·향수 100ml, 자진신고 30%(20만원 한도),
  미신고 40%(2년 3회 60%), 고시환율 1달러 1,342.82원
- 안산·대부도 숙소: 트립닷컴 목록(2026-12-10~11 · 2인 · 세금&서비스비용 포함)
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"


def load(n):
    return json.loads((D / n).read_text(encoding="utf-8"))


def save(n, o):
    (D / n).write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


NEW = [
    {
        "slug": "nha-trang-dalat-3n4d-course",
        "category": "동남아",
        "navTitle": "나트랑·달랏 3박4일 — 공항버스 5만동·빈원더스 105만동",
        "h1": "나트랑 3일, <em>달랏</em> 하루 — 이동부터 예산까지",
        "seoTitle": "나트랑·달랏 3박4일 코스 — 빈원더스·머드온천·예산 | 트립픽",
        "dek": ("나트랑과 달랏은 비행기도 기차도 없어 도로로만 이어집니다. 깜란공항 18번 버스 50,000동, "
                "나트랑–달랏 리무진 175,000동, 빈원더스 1,050,000동, I-Resort 머드 400,000동, "
                "다딴라 코스터 250,000동까지 2026년 11월 확인값으로 3박4일과 4박5일을 짰습니다."),
        "desc": ("나트랑·달랏 3박4일·4박5일(2026-11). 공항버스 50,000동, 나트랑–달랏 175,000동, "
                 "빈원더스 1,050,000동, 머드온천 400,000동, 코스터 250,000동, 2인 확정 406,727원."),
        "keywords": ("나트랑 달랏 3박4일, 나트랑 달랏 4박5일, 나트랑 자유여행 코스, 달랏 여행 코스, "
                     "깜란공항 시내 버스, 깜란공항 18번, 빈원더스 나트랑 입장권, 빈원더스 케이블카, "
                     "나트랑 머드온천, 아이리조트 가격, 탑바 머드온천, 다딴라 폭포 코스터, "
                     "달랏 케이블카, 나트랑 달랏 버스, 칸레 고개"),
        "published": "2026-11-29",
        "updated": "2026-11-29",
        "read": 13,
        "image": "images/v71/nha-trang-dalat-3n4d-course.jpg",
        "ogImage": "images/og/v71-nhatrang-dalat-og.jpg",
        "imageAlt": "나트랑 해변과 남중국해",
        "imageCredit": "사진: Pexels (Thang Nguyen)",
        "tours": [],
        "essentials": ["vn-esim-usimsa-3d", "cp-waterproof-sinji", "cp-umbrella-crocodile"],
        "related": ["nhatrang-3n4d-food-resort", "nhatrang-dalat-tour-vs-free",
                    "danang-vs-nhatrang-comparison", "vietnam-4cities-comparison-guide",
                    "vietnam-esim", "vietnam-souvenir-list"],
        "ctaTitle": "동화 환율과 경비를 한 화면에서",
        "ctaText": "동화 지출을 원화로 바꾸고, 같은 일정의 호텔 최저가를 날짜별로 비교할 수 있습니다.",
        "fxNote": "1동 0.0518원 · 2026-11-29 기준",
        "faq": [
            ["3박4일로 나트랑과 달랏을 둘 다 볼 수 있나요?",
             "가능하지만 마지막 날 일정이 빡빡합니다. 달랏에서 13:00에 출발해 깜란공항에 17:00 전후 도착하므로, 귀국편이 20시 이후여야 합니다. 저녁 8시 이전 출발편이라면 4박5일로 늘리거나 달랏을 빼는 편이 안전합니다."],
            ["깜란공항에서 시내 버스는 언제 다니나요?",
             "공항 공식 안내에는 18번 버스(닷머이·빈버스)가 1인 50,000동, 50~60분이라고만 적혀 있고 첫차·막차와 정류장 위치는 공개되지 않았습니다. 도착장 안내데스크에서 그날 운행을 확인하세요. 밤 10시 이후 도착이면 꾸옥떼 4인승 300,000동 고정 요금이 예측 가능합니다."],
            ["빈원더스 입장권은 얼마인가요?",
             "성인(140cm 이상) 기본 입장권이 1,050,000동이고 왕복 케이블카와 부가세가 포함됩니다. 16시 이후 입장권은 700,000동, 2일 무제한 1,350,000동, 3일 무제한 1,600,000동입니다. 100cm 미만은 무료이고 집라인은 별도입니다."],
            ["머드온천은 어디가 좋나요?",
             "가격은 I-Resort 머드 1~3인 탕 1인 400,000동, 탑바 1~2인 350,000동, 100 Egg 350,000동입니다. 워터파크와 수영복·수건이 필요하면 I-Resort, 가장 저렴하게 하려면 탑바, 공항 가는 길에 들르려면 100 Egg가 맞습니다. I-Resort는 매표가 16:30, 100 Egg는 17:00에 끝납니다."],
            ["2인 경비는 얼마인가요?",
             "항공과 식비를 빼고 공항버스·나트랑↔달랏 왕복·숙소 3박·빈원더스·머드온천·포나가르·다딴라 코스터3·케이블카를 더하면 2인 406,727원입니다. 숙소를 파나마(3박 165,339원)에서 아미아나 리조트(3박 785,619원)로 바꾸면 620,280원이 더 듭니다."],
        ],
    },
    {
        "slug": "japan-mobile-suica-pasmo-icoca-guide",
        "category": "준비물·경비",
        "navTitle": "모바일 스이카·파스모·이코카 — 발급·충전·환불 2026",
        "h1": "스이카·파스모·이코카, <em>폰으로</em> 발급하고 충전하는 법",
        "seoTitle": "일본 모바일 스이카·파스모·이코카 발급·충전·환불 | 트립픽",
        "dek": ("아이폰은 지갑 앱에서 3분, 안드로이드는 오사이후케이타이. Welcome Suica 28일, "
                "TOURIST PASMO 28일, Welcome Suica Mobile 180일, 보증금 500엔과 환불 수수료 220엔, "
                "해외 발급 카드의 공식 원칙까지 2026년 11월 확인값으로 정리했습니다."),
        "desc": ("일본 교통카드 2026-11. Apple Pay 스이카, Welcome Suica 28일·현금 충전, "
                 "Welcome Suica Mobile 180일, TOURIST PASMO 28일, 보증금 500엔·환불 220엔, "
                 "해외 카드 원칙 불가와 현금 충전 대안."),
        "keywords": ("일본 교통카드, 모바일 스이카, 애플페이 스이카, 스이카 충전, 웰컴 스이카, "
                     "Welcome Suica Mobile, 파스모, TOURIST PASMO, 이코카, 모바일 이코카, "
                     "애플페이 이코카, 스이카 보증금, 스이카 환불 220엔, 트래블로그 스이카, 트래블월렛 스이카"),
        "published": "2026-11-29",
        "updated": "2026-11-29",
        "read": 11,
        "image": "images/v71/japan-mobile-suica-pasmo-icoca-guide.jpg",
        "ogImage": "images/og/v71-suica-og.jpg",
        "imageAlt": "일본 JR 노선 개찰구",
        "imageCredit": "사진: Pexels (Tien Nguyen)",
        "tours": [],
        "essentials": ["jp-esim-usimsa-3d", "cp-passport-reindeer", "cp-powerbank-spidy"],
        "related": ["japan-ic-card", "tokyo-subway-ticket", "airport-arrival-city-transfer-guide",
                    "kansai-airport-osaka-kyoto-transfer", "japan-shinkansen-jr-pass-guide", "japan-esim"],
        "ctaTitle": "공항에서 시내까지 요금 비교",
        "ctaText": "공항별 열차·버스 요금과 소요 시간을 같은 표에서 비교할 수 있습니다.",
        "fxNote": "1엔 8.3788원 · 2026-11-29 기준",
        "faq": [
            ["아이폰 없이 안드로이드로도 스이카를 쓸 수 있나요?",
             "오사이후케이타이 대응 안드로이드라면 모바일 Suica·모바일 PASMO 앱으로 발급할 수 있습니다. 다만 앱에 등록하는 카드는 원칙적으로 일본 발급 카드여야 하고, 3D 세큐어가 필요합니다. 해외 카드가 막히면 역 기기·편의점에서 현금으로 충전하거나 Welcome Suica·TOURIST PASMO 실물 카드를 사는 편이 확실합니다."],
            ["트래블로그·트래블월렛으로 스이카를 충전할 수 있나요?",
             "공식 답은 '해외 발급 신용·데빗·선불카드는 원칙적으로 등록·이용 불가'입니다. 실사용 보고에서는 Mastercard 브랜드가 성공률이 높고 VISA는 카드마다 갈립니다. 실물카드 사용등록, 해외결제 차단 해제, 3D 세큐어 등록을 먼저 확인하고 1,000엔으로 시험하세요. 실패하면 현금 충전으로 넘어가면 됩니다."],
            ["3일만 있는데 카드를 사는 게 나을까요?",
             "보증금 없는 28일짜리가 계산이 쉽습니다. Welcome Suica 카드 1,000엔부터, TOURIST PASMO 1,000엔부터(나리타는 2,000엔만)이고, 아이폰이면 Apple Pay Suica에 1,000엔만 충전해도 됩니다. 남은 잔액은 환불되지 않으니 마지막 날 편의점에서 쓰세요."],
            ["잔액이 남으면 돌려받을 수 있나요?",
             "일반 Suica 카드와 ICOCA만 환불됩니다. 잔액에서 220엔을 빼고 보증금 500엔을 더해 돌려줍니다. Welcome Suica·TOURIST PASMO·Apple Pay Suica·Welcome Suica Mobile은 환불이 불가능하고 기간이 끝나면 잔액이 소멸합니다."],
            ["오사카에서 스이카를 써도 되나요?",
             "됩니다. Suica·PASMO·ICOCA는 전국의 IC 표지가 있는 철도·버스·가맹점에서 호환됩니다. ICOCA는 JR 서일본 구역에서 발급·환불 창구가 있고, 간사이에 오래 머물며 보증금을 돌려받을 계획이면 ICOCA가 편합니다."],
        ],
    },
    {
        "slug": "korea-customs-duty-free-limit-guide",
        "category": "준비물·경비",
        "navTitle": "입국 면세한도 $800 — 초과분 세액·자진신고 30% 감면",
        "h1": "입국 세관, <em>800달러</em> 넘으면 얼마를 내나",
        "seoTitle": "입국 면세한도 800달러 — 술 2L·담배 200개비·자진신고 | 트립픽",
        "dek": ("입국 세관은 1인 800달러가 기준입니다. 술 2L·400달러, 담배 200개비, 향수 100ml는 별도 면세. "
                "초과분 세액 계산, 자진신고 30% 감면(20만원 한도), 미신고 40% 가산세, "
                "모바일 세관신고까지 관세청 고시와 간이세율표로 정리했습니다."),
        "desc": ("입국 면세한도 800달러(2026-11). 술 2L·$400, 담배 200개비, 향수 100ml, "
                 "초과분 간이세율 15·18%, 자진신고 30% 감면 20만원 한도, 미신고 40% 가산세."),
        "keywords": ("입국 면세한도, 면세한도 800달러, 술 2리터 400달러, 담배 200개비, 향수 100ml, "
                     "자진신고 30% 감면, 20만원 한도, 미신고 가산세 40%, 여행자 세관신고 앱, "
                     "모바일 세관신고, 간이세율, 고급가방 45%, 가족 면세한도 합산, 농림축산물 검역"),
        "published": "2026-11-29",
        "updated": "2026-11-29",
        "read": 12,
        "image": "images/v71/korea-customs-duty-free-limit-guide.jpg",
        "ogImage": "images/og/v71-customs-og.jpg",
        "imageAlt": "공항 도착장의 여행객과 수하물",
        "imageCredit": "사진: Pexels (David Guerrero)",
        "tours": [],
        "essentials": ["cp-carrier-botn-20", "cp-luggagescale-homeplanet", "cp-powerbank-spidy"],
        "related": ["airport-checkin-customs-guide", "entry-immigration-guide", "travel-insurance-guide",
                    "travel-card-packing-guide", "passport-phone-lost-emergency", "packing-powerbank-liquid"],
        "ctaTitle": "800달러를 원화로 바로",
        "ctaText": "관세청 고시환율과 시장 환율을 같은 화면에서 비교해 과세 기준 금액을 확인할 수 있습니다.",
        "fxNote": "1달러 1,342.82원 · 관세청 고시환율(2026-11-29~12-05)",
        "faq": [
            ["800달러는 1인 기준인가요, 가족 합산인가요?",
             "1인 기준입니다. 가족이 함께 와도 각자 800달러씩 따로 적용되고, 한 사람 물건을 가족 수만큼 나눠 한도를 합칠 수 없습니다. 800달러를 넘는 물건 1개·1세트는 동반가족이 함께 들고 와도 1명이 반입한 것으로 봅니다."],
            ["면세점에서 산 물건도 800달러에 포함되나요?",
             "포함됩니다. 해외에서 산 물건, 선물받은 물건, 국내 면세점·출국장 면세점 구매품이 모두 합산됩니다. 입국장 인도장에서 받은 내국물품은 800달러에서 먼저 공제됩니다."],
            ["술을 3리터 가져오면 세금이 얼마인가요?",
             "2리터를 넘으면 면세 범위 안에 있던 병까지 전체 취득가격에 과세됩니다. 주류는 간이세율 대상이 아니라 관세·주세·교육세·부가세가 각각 붙기 때문에 액수가 품목·도수마다 달라집니다. 정확한 금액은 관세청 '여행자 세관신고' 앱의 예상세액 조회로 확인하세요."],
            ["자진신고하면 얼마를 아끼나요?",
             "세액의 30%를 감면받고 한도는 20만원입니다. 예를 들어 세액이 100,711원이면 30,213원을 빼고 70,498원만 냅니다. 신고하지 않고 적발되면 세액의 40%가 가산세로 붙고, 2년 안에 3회 이상이면 60%가 됩니다."],
            ["신고서는 꼭 작성해야 하나요?",
             "신고할 물품이 없으면 작성하지 않아도 됩니다(2023-05-01부터). 신고 대상이 있으면 종이 신고서나 '여행자 세관신고' 앱으로 내야 하고, 앱으로 내면 QR로 자동심사대를 통과하고 모바일로 세금을 낼 수 있습니다."],
        ],
    },
]

EXTRA = {
    "nha-trang-dalat-3n4d-course": {
        "hub": "",
        "regions": ["vn"],
        "tags": ["일정", "가성비"],
        "stayRegions": ["nhatrang"],
        "takeaway": ("나트랑과 달랏은 도로로만 이어집니다. 공항버스 50,000동, 나트랑–달랏 리무진 175,000동, "
                     "빈원더스 1,050,000동, 머드온천 400,000동, 2인 확정 지출 406,727원(항공·식비 제외)입니다. "
                     "3박4일은 마지막 날 13:00 달랏 출발·20시 이후 귀국편이 조건입니다."),
        "facts": [["깜란공항 버스", "50,000동 · 50~60분"], ["빈원더스", "1,050,000동 · 케이블카 포함"]],
    },
    "japan-mobile-suica-pasmo-icoca-guide": {
        "hub": "",
        "regions": ["jp"],
        "tags": ["교통패스", "가성비"],
        "stayRegions": [],
        "takeaway": ("아이폰은 지갑 앱에서 Apple Pay Suica를 3분에 발급하고, 짧은 여행은 Welcome Suica(28일·보증금 0)나 "
                     "TOURIST PASMO(28일·보증금 0), 3개월 이상은 일반 Suica·ICOCA(보증금 500엔·환불 220엔)가 맞습니다. "
                     "해외 발급 카드는 공식 원칙상 등록 불가라 현금 충전 대안을 준비하세요."),
        "facts": [["Suica 보증금", "500엔 · 환불 220엔"], ["Welcome Suica", "28일 · 현금 충전만"]],
    },
    "korea-customs-duty-free-limit-guide": {
        "hub": "",
        "regions": ["etc"],
        "tags": ["시즌·서류", "가성비"],
        "stayRegions": [],
        "takeaway": ("입국 면세는 1인 800달러이고 술 2L·400달러, 담배 200개비, 향수 100ml는 별도입니다. "
                     "초과분에 간이세율 15~18%가 붙고, 자진신고하면 세액의 30%(20만원 한도)를 감면받습니다. "
                     "미신고 적발은 40%, 2년 내 3회면 60% 가산세입니다."),
        "facts": [["면세 한도", "1인 $800 = 1,074,256원"], ["자진신고", "세액 30% · 20만원 한도"]],
    },
}

STAY_REGION = {
    "id": "ansan",
    "name": "안산·대부도",
    "country": "대한민국",
    "note": ("대부도 안 숙소는 방아머리해변 도보권 1곳이 확인됐고, 나머지는 안산 시내(한대앞·초지)로 "
             "대부도까지 차로 40~50분입니다. 1박2일이면 대부도 안, 당일치기면 안산 시내가 이동에 유리합니다."),
    "count": 4,
    "top": "호텔스퀘어 안산",
    "listUrl": ("https://kr.trip.com/hotels/list?city=90739&display=%EC%95%88%EC%82%B0&optionId=90739"
                "&optionType=City&optionName=%EC%95%88%EC%82%B0&Allianceid=11407530&SID=336341874"
                "&trip_sub1=hotel_ansan&trip_sub3=D21275837"),
    "cityId": "90739",
    "scope": "kr",
    "hub": None,
    "guides": [{"slug": "daebudo-daytrip-1n2d-course", "label": "대부도 당일치기·1박2일"}],
}

STAY_HOTELS = [
    {
        "region": "ansan",
        "id": "8981032",
        "name": "대부도호텔마리나",
        "en": "Daebudo Hotel Marina",
        "star": 2,
        "type": "hotel",
        "typeLabel": "호텔",
        "score": 8.2,
        "reviews": 29,
        "sub": {"청결도": "8.4", "시설": "7.6", "위치": "8.5", "서비스": "8.3"},
        "zone": "방아머리해변",
        "access": "경기도 안산시 단원구 대부북동 사근여길 5 · 방아머리해변 460m",
        "reason": "리뷰 29개·8.2 — 대부도 안에서 확인된 유일한 호텔로 방아머리해변까지 460m, 대부바다향기테마파크 490m입니다. 1박 90,000원.",
        "price": 90000,
        "priceBasis": "2026-12-10~11 · 1박 · 2인 · 세금·봉사료 포함 최저가",
        "img": "images/stays/ansan-8981032.jpg",
        "url": ("https://kr.trip.com/hotels/detail/?cityId=90739&hotelId=8981032&curr=KRW"
                "&Allianceid=11407530&SID=336341874&trip_sub1=stays_ansan_8981032&trip_sub3=D21372570"),
        "themes": ["ocean", "value"],
        "pointTags": ["방아머리 도보", "대부도 유일"],
    },
    {
        "region": "ansan",
        "id": "9034770",
        "name": "호텔 클로버",
        "en": "Hotel Clover",
        "star": 3,
        "type": "hotel",
        "typeLabel": "호텔",
        "score": 9.1,
        "reviews": 155,
        "sub": {"청결도": "9.0", "시설": "8.8", "위치": "9.5", "서비스": "9.0"},
        "zone": "한대앞역",
        "access": "경기도 안산시 상록구 양지편로 22 · 4호선 한대앞역 도보권",
        "reason": "리뷰 155개·9.1 — 위치 9.5로 한대앞역에서 가장 가깝습니다. 안산 시내에서 대부도 방면 버스로 갈아타기 좋고 1박 77,688원.",
        "price": 77688,
        "priceBasis": "2026-12-10~11 · 1박 · 2인 · 세금·봉사료 포함 최저가",
        "img": "images/stays/ansan-9034770.jpg",
        "url": ("https://kr.trip.com/hotels/detail/?cityId=90739&hotelId=9034770&curr=KRW"
                "&Allianceid=11407530&SID=336341874&trip_sub1=stays_ansan_9034770&trip_sub3=D21372570"),
        "themes": ["station", "value"],
        "pointTags": ["위치 최고", "역세권"],
    },
    {
        "region": "ansan",
        "id": "2637480",
        "name": "호텔스퀘어 안산",
        "en": "Hotel Square Ansan",
        "star": 4,
        "type": "hotel",
        "typeLabel": "호텔",
        "score": 9.1,
        "reviews": 210,
        "sub": {"청결도": "9.3", "시설": "9.1", "위치": "8.7", "서비스": "9.1"},
        "zone": "초지역",
        "access": "경기도 안산시 단원구 원시동 774-3 · 초지(신안산대학교)역 인근",
        "reason": "리뷰 210개·9.1 — 청결도 9.3으로 이번 조회분 중 가장 높습니다. 서해선·4호선 초지역이라 서울·수원에서 오가기 편하고 1박 86,407원.",
        "price": 86407,
        "priceBasis": "2026-12-10~11 · 1박 · 2인 · 세금·봉사료 포함 최저가",
        "img": "images/stays/ansan-2637480.jpg",
        "url": ("https://kr.trip.com/hotels/detail/?cityId=90739&hotelId=2637480&curr=KRW"
                "&Allianceid=11407530&SID=336341874&trip_sub1=stays_ansan_2637480&trip_sub3=D21372570"),
        "themes": ["station", "value"],
        "pointTags": ["청결 최고", "초지역"],
    },
    {
        "region": "ansan",
        "id": "2511872",
        "name": "아우라 호텔",
        "en": "Aura Tourist Hotel",
        "star": 3,
        "type": "hotel",
        "typeLabel": "호텔",
        "score": 9.0,
        "reviews": 190,
        "sub": {"청결도": "9.0", "시설": "8.8", "위치": "9.3", "서비스": "9.0"},
        "zone": "한대앞역",
        "access": "경기도 안산시 상록구 양지편로 10 · 4호선 한대앞역 도보권",
        "reason": "리뷰 190개·9.0 — 한대앞역 인근에서 가장 낮은 1박 68,456원입니다. 위치 9.3으로 역·먹자골목이 가깝습니다.",
        "price": 68456,
        "priceBasis": "2026-12-10~11 · 1박 · 2인 · 세금·봉사료 포함 최저가",
        "img": "images/stays/ansan-2511872.jpg",
        "url": ("https://kr.trip.com/hotels/detail/?cityId=90739&hotelId=2511872&curr=KRW"
                "&Allianceid=11407530&SID=336341874&trip_sub1=stays_ansan_2511872&trip_sub3=D21372570"),
        "themes": ["station", "value"],
        "pointTags": ["최저가", "한대앞역"],
    },
]


def main() -> int:
    g = load("guides.json")
    slugs = {x["slug"] for x in g["guides"]}
    added = 0
    for item in NEW:
        if item["slug"] in slugs:
            continue
        g["guides"].append(item)
        added += 1
    save("guides.json", g)

    ex = load("guide_extra.json")
    for slug, row in EXTRA.items():
        ex["guides"][slug] = row
    ex["guides"]["daebudo-daytrip-1n2d-course"]["stayRegions"] = ["ansan", "incheon"]
    save("guide_extra.json", ex)

    s = load("stays.json")
    if not any(r["id"] == STAY_REGION["id"] for r in s["regions"]):
        s["regions"].append(STAY_REGION)
    have = {h["id"] for h in s["hotels"]}
    for h in STAY_HOTELS:
        if h["id"] not in have:
            s["hotels"].append(h)
    s["source"]["checked"] = "2026-11-29"
    s["source"]["v71"] = ("2026-11-29: 안산·대부도 지역(4곳)을 새로 넣었습니다. 트립닷컴 숙소 목록을 "
                          "2026-12-10~11 · 성인 2명 · KRW · 세금&서비스비용 포함 조건으로 조회해 1박 최저가·평점·"
                          "리뷰 수를 그대로 옮겼고, 각 호텔 상세 페이지(HTTP 200)에서 한국어명·주소를 확인했습니다. "
                          "대부도 안 숙소는 방아머리해변 도보권 1곳이고 나머지 3곳은 안산 시내입니다.")
    save("stays.json", s)

    for item in NEW:
        print(f"  · {item['slug']} seoTitle {len(item['seoTitle'])}자 · desc {len(item['desc'])}자 · FAQ {len(item['faq'])}")
    print(f"[v71] guides {len(g['guides'])}편 (+{added}) · guide_extra {len(ex['guides'])} · "
          f"stays {len(s['hotels'])}곳 · 지역 {len(s['regions'])}곳")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
