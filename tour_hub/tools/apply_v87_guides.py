#!/usr/bin/env python3
"""v87: 신규 가이드 6편의 guides.json·guide_extra.json 항목을 추가하고 related 역링크를 건다.

    python3 tools/apply_v87_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-02"
FX = "엔 기준 · 100엔 = 829.66원(2026-12-02 고시)"

NEW = [
    {
        "slug": "osaka-travel-tips-mistake-prevention-guide",
        "category": "일본",
        "navTitle": "오사카 실수 방지 — 난바 vs 우메다",
        "h1": "오사카, <em>숙소 위치</em>가 절반입니다",
        "seoTitle": "오사카 여행 꿀팁 2026 — 난바 vs 우메다·짐 배송·USJ·도톤보리 줄 | 트립픽",
        "dek": "난바는 공항 970엔, 우메다는 하루카 1,900엔입니다. 짐은 12:30 전 배송, USJ는 개장 60~90분 전, 도톤보리 줄은 11:20과 18:00에 갈립니다.",
        "desc": "오사카 여행에서 실제로 틀리는 지점만 모았습니다. 난바·우메다 숙소 선택, 공항 이동, 코인락커와 당일 배송, USJ 12월 혼잡과 1일권 가격, 도톤보리 웨이팅, 교통패스 본전까지 2026년 값으로.",
        "keywords": "오사카 여행 꿀팁, 오사카 난바 우메다 숙소, 간사이공항 난바 970엔, 오사카 짐 배송, 오사카 코인락커 요금, USJ 12월 혼잡, 도톤보리 웨이팅, 오사카 주유패스 3500엔",
        "image": "images/v87/osaka-travel-tips-mistake-prevention-guide.jpg",
        "ogImage": "images/og/v87-osaka-og.jpg",
        "imageAlt": "밤의 도톤보리 에비스바시와 네온 간판",
        "imageCredit": "사진: そらみみ / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": "osaka",
        "tours": ["os_g", "osaka_kyoto_nara_small"],
        "essentials": ["osaka-amazing-pass", "osaka-usj-pickup", "jp-esim-usimsa-3d"],
        "related": ["osaka-food-route", "osaka-usj-winter-super-nintendo-guide",
                    "osaka-kansai-airport-haruka-vs-rapit-guide", "osaka-amazing-pass",
                    "kansai-airport-osaka-kyoto-transfer", "osaka-namba-umeda-shopping-taxfree",
                    "osaka-hankyu-hanshin-pass-vs-icoca-guide"],
        "ctaTitle": "오사카 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 간사이공항 항공과 난바·우메다 숙소를 같은 기준으로 계산합니다.",
        "fxNote": FX,
        "faq": [
            ["난바와 우메다 중 어디에 묵어야 하나요?",
             "공항에서 970엔으로 바로 오고 도톤보리를 걸어 다닐 거라면 난바, 교토·고베로 자주 나가거나 조용한 숙소를 원하면 우메다가 맞습니다. 우메다는 하루카 할인권 1,900엔입니다."],
            ["공항에서 짐을 호텔로 보낼 수 있나요?",
             "오사카시 5개 구와 교토시 4개 구의 호텔(민박 제외)만 됩니다. 12:30까지 접수하고 20:00 이후 도착하며, 120 사이즈 캐리어 1개가 3,420엔입니다."],
            ["USJ는 12월에 언제 가는 게 좋나요?",
             "12월 1~3일, 8~10일, 15~17일 평일이 상대적으로 한산합니다. 5·12일과 26~30일은 대혼잡이라, 인기 어트랙션을 노리면 공식 개장 60~90분 전에 도착해야 합니다."],
            ["도톤보리 줄을 줄이려면 어떻게 하나요?",
             "점심은 11:20, 저녁은 18:00에 들어가면 대기 없이 앉는 경우가 많습니다. 미즈노는 줄 설 때 주문을 확정하고, 다루마는 1인 1드링크가 붙습니다."],
            ["오사카 주유패스는 언제 이득인가요?",
             "유료 시설 2곳 이상을 오전부터 돌 때 이득입니다. 1일권 3,500엔 중 교통 가치는 600~800엔이라, 15시 이후에 시작하면 본전을 못 뽑습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "fukuoka-travel-tips-local-guide",
        "category": "일본",
        "navTitle": "후쿠오카 실전 — 셔틀·야타이·라멘",
        "h1": "후쿠오카, <em>국제선</em>에 내리면 셔틀부터",
        "seoTitle": "후쿠오카 여행 꿀팁 2026 — 국제선 셔틀·하카타 락커·나카스 야타이 | 트립픽",
        "dek": "국제선과 국내선은 활주로를 사이에 두고 떨어져 있습니다. 무료 셔틀 10분, 하카타 260엔, 야타이는 18~19시에 1인 1음료·1음식이 기본입니다.",
        "desc": "후쿠오카에서 실제로 걸리는 지점을 정리했습니다. 국제선·국내선 셔틀, 공항에서 하카타·텐진, 코인락커 요금, 나카스 야타이 규칙과 예산, 라멘 줄, 근교 배차까지 2026년 값으로.",
        "keywords": "후쿠오카 여행 꿀팁, 후쿠오카 공항 국제선 셔틀, 하카타역 코인락커 1000엔, 나카스 야타이 규칙, 하카타 라멘 줄, 다자이후 480엔, 유후인 버스 3250엔",
        "image": "images/v87/fukuoka-travel-tips-local-guide.jpg",
        "ogImage": "images/og/v87-fukuoka-og.jpg",
        "imageAlt": "나카스의 야타이와 야키토리",
        "imageCredit": "사진: Nesnad / Wikimedia Commons, CC BY 4.0",
        "toolHub": "fukuoka",
        "tours": ["v78_fukuoka_dazaifu_yufuin", "fk_g", "v73_fuk_airport_bus"],
        "essentials": ["jp-esim-usimsa-3d", "cp-powerbank-spidy", "cp-neckpillow-rango"],
        "related": ["fukuoka-hakata-tenjin-shopping-guide", "fukuoka-yufuin",
                    "fukuoka-yufuin-no-mori-vs-bus-reservation-guide",
                    "fukuoka-mojiko-shimonoseki-daytrip", "kyushu-rail-pass-yufuin-beppu",
                    "osaka-vs-fukuoka-comparison", "japan-ryokan-onsen-etiquette-budget"],
        "ctaTitle": "후쿠오카 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 후쿠오카 항공과 하카타·텐진 숙소를 같은 기준으로 계산합니다.",
        "fxNote": FX,
        "faq": [
            ["국제선에 도착하면 하카타까지 어떻게 가나요?",
             "1층 5번 승강장에서 무료 셔틀을 타고 국내선으로 이동한 뒤 지하철로 갈아탑니다. 셔틀 10분에 지하철 260엔, 짐 찾는 시간을 빼면 25~30분입니다."],
            ["하카타역 대형 락커는 얼마인가요?",
             "JR 락커 대형 1,000엔, 지하철 락커 대형 900엔, 24시간 예약형 대형 1,000엔입니다. 유인 보관소는 크기와 관계없이 1개 1,000엔입니다."],
            ["나카스 야타이에서 지켜야 할 규칙은?",
             "1인 1음료와 1음식이 기본이고, 가격은 게시해야 합니다. 현금만 받는 가게가 많고, 45분~1시간 안에 자리를 비켜 주는 것이 예의입니다."],
            ["라멘 줄을 피하려면 언제 가야 하나요?",
             "평일 14~17시는 15~30분, 새벽 3~5시는 10분 안쪽입니다. 주말 점심과 관광 성수기는 60~120분을 각오해야 합니다."],
            ["유후인은 버스와 기차 중 무엇이 먼저 열리나요?",
             "버스가 전월 같은 날 08:00, 기차가 승차일 1개월 전 10:00에 열립니다. 버스가 2시간 먼저라, 주말·성수기는 버스를 먼저 잡는 편이 안전합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "japan-travel-tips-2026-essentials-guide",
        "category": "준비물·경비",
        "navTitle": "일본 2026 주의사항 — 면세·출국세·오토시",
        "h1": "2026년 일본, <em>세금</em>부터 달라졌습니다",
        "seoTitle": "일본 여행 주의사항 2026 — 면세 환급·출국세 3,000엔·오토시·쓰레기 | 트립픽",
        "dek": "2026년 11월부터 면세는 출국 후 환급, 7월부터 출국세는 3,000엔입니다. 오사카 숙박세와 오토시까지, 모르면 하루 1~2만 원이 새는 항목만 모았습니다.",
        "desc": "2026년 일본 여행의 제도 변화와 현지 매너를 정리했습니다. 면세 리펀드 4단계, 출국세 3,000엔, 오사카 숙박세, ATM 수수료, 오토시, 쓰레기·흡연 규칙, 긴급 연락처까지.",
        "keywords": "일본 여행 주의사항 2026, 일본 면세 환급 2026, 일본 출국세 3000엔, 오사카 숙박세 200엔, 일본 오토시, 일본 ATM 수수료 110엔, 일본 쓰레기 매너",
        "image": "images/v87/japan-travel-tips-2026-essentials-guide.jpg",
        "ogImage": "images/og/v87-japan-og.jpg",
        "imageAlt": "간사이공항 제1터미널 면세점",
        "imageCredit": "사진: Fotointheworld / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": ["tk_g", "os_g"],
        "essentials": ["jp-esim-trip-37658069", "cp-passport-reindeer", "cp-adapter-nemotab"],
        "related": ["japan-visit-japan-web-qr-code-entry-guide", "japan-donki-tax-free-guide",
                    "japan-drugstore-matsukiyo-donki-shopping-guide", "japan-ic-card",
                    "japan-restaurant-reservation-guide", "japan-souvenir-list",
                    "travel-card-fees-comparison"],
        "ctaTitle": "일본 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 일본 항공과 도시별 숙소를 같은 기준으로 계산합니다.",
        "fxNote": FX,
        "faq": [
            ["2026년 11월부터 면세는 어떻게 바뀌었나요?",
             "매장에서 세금 포함 가격으로 결제하고, 출국일에 세관 확인을 받은 뒤 소비세를 돌려받습니다. 최소 구매액은 같은 매장·같은 날 세전 5,000엔, 출국 기한은 90일입니다."],
            ["출국세는 얼마인가요?",
             "2026년 7월 1일 이후 발권분은 1인 1회 3,000엔입니다. 2026년 6월 30일까지 발권한 항공권은 1,000엔이 적용되고, 2세 미만과 24시간 내 환승객은 면제입니다."],
            ["오사카 숙박세는 얼마인가요?",
             "1인 1박 숙박료가 5,000엔 미만이면 면제, 5,000~15,000엔 200엔, 15,000~20,000엔 400엔, 20,000엔 이상 500엔입니다. 체크인 때 숙박비와 따로 받는 경우가 많습니다."],
            ["ATM 수수료는 얼마인가요?",
             "세븐은행 ATM에서 해외 발급 카드는 1만 엔 이하 110엔, 1만 엔 초과 220엔입니다. 1회 인출 한도는 10만 엔이고 24시간 이용할 수 있습니다."],
            ["오토시는 꼭 내야 하나요?",
             "이자카야에서 나오는 작은 안주 값으로 1인 200~1,000엔이 붙습니다. 대개 거절할 수 없고, 메뉴에 적어 두는 가게도 있습니다. 앉기 전에 오토시가 있는지 물어보면 됩니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "osaka-fukuoka-local-gift-list-guide",
        "category": "일본",
        "navTitle": "오사카·후쿠오카 한정 선물",
        "h1": "오사카·후쿠오카, <em>그 지역에서만</em> 사는 선물",
        "seoTitle": "오사카·후쿠오카 한정 선물 2026 — 551·리쿠로·通りもん·공항 면세 | 트립픽",
        "dek": "551 냉장 4개 1,080엔, 리쿠로 1,065엔, 通りもん 8개 1,500엔, ひよ子 10개 1,923엔. 공항 면세구역과 백화점 지하 한정까지.",
        "desc": "오사카·후쿠오카에서만 살 수 있는 선물을 공식 가격으로 정리했습니다. 간사이공항·후쿠오카공항 면세점 한정, 하카타 한큐 한정, 액체·육가공품 반입 규정까지.",
        "keywords": "오사카 선물 추천, 551 냉장 1080엔, 리쿠로 치즈케이크 1065엔, 후쿠오카 선물 通りもん 1500엔, ひよ子 1923엔, 간사이공항 면세점 한정, 후쿠오카공항 면세점",
        "image": "images/v87/osaka-fukuoka-local-gift-list-guide.jpg",
        "ogImage": "images/og/v87-gift-og.jpg",
        "imageAlt": "백화점 지하 식품관의 과자 진열",
        "imageCredit": "사진: ayustety / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": "osaka",
        "tours": ["os_g", "fk_g", "v73_fuk_airport_bus"],
        "essentials": ["osaka-nankai-rapit", "cp-compress-urbantrip", "jp-esim-usimsa-3d"],
        "related": ["japan-souvenir-list", "japan-shopping-gift-list", "japan-donki-tax-free-guide",
                    "fukuoka-hakata-tenjin-shopping-guide", "osaka-namba-umeda-shopping-taxfree",
                    "japan-drugstore-matsukiyo-donki-shopping-guide", "japan-convenience-store-must-buy"],
        "ctaTitle": "오사카·후쿠오카 항공 비교",
        "ctaText": "출발일과 인원을 넣으면 두 도시 항공과 숙소를 같은 기준으로 계산합니다.",
        "fxNote": FX,
        "faq": [
            ["오사카에서 손님용으로 무엇이 좋나요?",
             "551하라이 냉장 돼지만두 4개 1,080엔과 리쿠로 치즈케이크 1,065엔이 기본입니다. 둘 다 냉장 3~5일이라 마지막 날 사야 합니다."],
            ["후쿠오카 한정 과자는 무엇인가요?",
             "通りもん 8개 1,500엔, ひよ子 10개 1,923엔, めんべい 8봉 860엔이 대표입니다. 2026년 11월 1일 가격 개정으로 通りもん은 5·8·16·32개 규격으로 바뀌었습니다."],
            ["공항 면세점에서도 세관 환급을 받아야 하나요?",
             "아닙니다. 출국심사 후 면세구역의 공항 면세점은 이미 면세 가격이라 환급 절차가 없습니다. 시내 면세점만 2026년 11월부터 출국 후 환급입니다."],
            ["명란이나 생햄도 가져갈 수 있나요?",
             "육류·육가공품은 원칙적으로 반입 금지입니다. 명란·생햄·육포는 공항에서 폐기되거나 과태료 대상이 될 수 있으니 과자·센베이로 바꾸세요."],
            ["551 따뜻한 만두를 선물로 가져갈 수 있나요?",
             "가능하지만 당일 소비가 원칙이고 냄새·보관 온도 문제가 있습니다. 장거리 비행이면 냉장 4개입 1,080엔을 사서 아이스팩과 함께 위탁하는 편이 안전합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "japan-budget-gift-list-coworker-parents-guide",
        "category": "준비물·경비",
        "navTitle": "일본 선물 — 직장·부모님·아이",
        "h1": "누구에게 무엇을, <em>1,000엔 이하</em>부터",
        "seoTitle": "일본 선물 대상별·예산별 2026 — 직장 81엔·부모님 698엔·아이 110엔 | 트립픽",
        "dek": "직장은 치로리안 81엔·めんべい 107엔, 부모님은 휴족시간 698엔·동전파스 724엔, 친구는 PABLO 1,296엔, 아이는 100엔숍 110엔입니다.",
        "desc": "일본 선물을 대상별로 나눴습니다. 직장 답례 1,000엔 이하, 인원별 총액, 부모님·어른, 친구·연인, 아이, 면세 5,000엔과 세관 800달러까지 2026년 가격으로.",
        "keywords": "일본 선물 추천, 일본 직장 답례 1000엔, 치로리안 810엔, めんべい 860엔, 휴족시간 698엔, 동전파스 724엔, 일본 기념품 예산, 일본 세관 800달러",
        "image": "images/v87/japan-budget-gift-list-coworker-parents-guide.jpg",
        "ogImage": "images/og/v87-budget-og.jpg",
        "imageAlt": "551하라이 매장 앞의 돼지만두",
        "imageCredit": "사진: spinachdip / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": None,
        "tours": ["os_p2", "fk_p1"],
        "essentials": ["cp-compress-urbantrip", "cp-luggagescale-homeplanet", "cp-bostonbag-mongddang"],
        "related": ["japan-souvenir-list", "japan-shopping-gift-list",
                    "japan-convenience-store-must-buy",
                    "japan-drugstore-matsukiyo-donki-shopping-guide", "japan-donki-tax-free-guide",
                    "airport-checkin-customs-guide", "japan-ic-card"],
        "ctaTitle": "일본 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 일본 항공과 숙소를 같은 기준으로 계산합니다.",
        "fxNote": FX,
        "faq": [
            ["직장 동료 20명에게 나눠 줄 예산은?",
             "치로리안 10본 810엔을 2개 사면 1,620엔, めんべい 16봉 1,600엔이면 1봉 100엔입니다. 通りもん 20개는 3,520엔이라 인원이 많을수록 소분형이 유리합니다."],
            ["부모님께 1,000엔 이하로 무엇이 좋나요?",
             "휴족시간 18매 698~980엔, 동전파스 78매 724엔이 가장 반응이 좋습니다. 가볍고 한국에서 찾기 어려우며, 1,000엔 안쪽입니다."],
            ["아이 선물은 얼마가 적당한가요?",
             "100엔숍 110엔, 가챠 300~500엔(중앙값 400엔), 치로리안 4본 378엔이면 충분합니다. 깨지지 않고 바로 먹거나 가지고 놀 수 있는 것이 기준입니다."],
            ["면세 5,000엔은 어떻게 채우나요?",
             "같은 매장·같은 날 세전 5,000엔입니다. 10% 상품은 세금 포함 5,500엔, 식료품 8%는 5,400엔이 기준선이고, 한 매장에서 못 채우면 환급이 0원입니다."],
            ["세관 800달러는 1인 기준인가요?",
             "네. 1인 800달러까지 면세이고, 주류는 2L·400달러, 담배는 200개비, 향수는 100ml가 별도 한도입니다. 초과분은 자진신고하면 관세 30%를 감면받습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "japan-travel-apps-qr-checklist-guide",
        "category": "일본",
        "navTitle": "일본 여행 앱 세팅 — QR·IC·eSIM",
        "h1": "출발 전 <em>앱 6개</em>만 세팅하면 끝",
        "seoTitle": "일본 여행 앱 2026 — 비짓재팬웹 QR·모바일 스이카·GO·eSIM | 트립픽",
        "dek": "비짓재팬웹 QR, eSIM, 오프라인 지도, 모바일 IC, GO Pay를 D-14부터 순서대로. 해외판 안드로이드는 모바일 스이카가 안 됩니다.",
        "desc": "일본 여행 전에 세팅할 앱을 순서대로 정리했습니다. 구글 지도 오프라인, 타베로그, 파파고, GO 택시, 비짓재팬웹, 모바일 스이카·이코카, eSIM까지 2026년 기준.",
        "keywords": "일본 여행 앱, 비짓재팬웹 QR, 모바일 스이카 안드로이드, 일본 eSIM 설치, GO 택시 해외번호, 타베로그 사용법, 일본 오프라인 지도",
        "image": "images/v87/japan-travel-apps-qr-checklist-guide.jpg",
        "ogImage": "images/og/v87-apps-og.jpg",
        "imageAlt": "도쿄메트로 이야바시역 개찰구",
        "imageCredit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": ["tk_g", "os_g"],
        "essentials": ["jp-esim-usimsa-1d", "cp-powerbank-spidy", "cp-adapter-nemotab"],
        "related": ["japan-mobile-suica-pasmo-icoca-guide", "japan-ic-card", "japan-esim",
                    "japan-visit-japan-web-qr-code-entry-guide",
                    "japan-restaurant-reservation-guide", "japan-donki-tax-free-guide",
                    "airport-arrival-city-transfer-guide"],
        "ctaTitle": "일본 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 일본 항공과 공항 근처 숙소를 같은 기준으로 계산합니다.",
        "fxNote": FX,
        "faq": [
            ["일본에서 꼭 필요한 앱은 무엇인가요?",
             "구글 지도, 타베로그, 파파고, GO, 비짓재팬웹, 모바일 IC 6개면 대부분 해결됩니다. 지도는 오프라인 저장, 번역은 카메라 모드를 미리 켜 두세요."],
            ["안드로이드폰으로 모바일 스이카를 쓸 수 있나요?",
             "해외에서 산 안드로이드폰은 일본형 FeliCa가 없어 안 됩니다. 일본에서 산 오사이후케이타이 지원 기기만 가능하고, 그 외에는 실물 카드를 사야 합니다."],
            ["eSIM은 언제 설치해야 하나요?",
             "출국 전에 설치해 두고, 일본 도착 후 데이터 로밍을 켜는 순서가 안전합니다. 설치 후 삭제하면 재설치가 안 되는 상품이 많으니 QR 메일을 보관하세요."],
            ["GO 택시를 해외 번호로 가입하면 어떻게 되나요?",
             "2025년 6월 이후 해외 전화번호로 가입하면 차내 결제를 고를 수 없고 GO Pay만 씁니다. Visa·Mastercard·JCB·AMEX·Diners 카드를 미리 등록해야 합니다."],
            ["비짓재팬웹은 꼭 등록해야 하나요?",
             "의무는 아닙니다. 종이 입국카드와 세관신고서로도 입국할 수 있지만, 등록하면 QR 하나로 입국·세관을 끝낼 수 있고 7개 공항에서 면세 수속도 됩니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "osaka-travel-tips-mistake-prevention-guide": {
        "hub": "osaka", "regions": [], "tags": ["실수방지", "짐"],
        "takeaway": "난바면 공항 970엔, 짐은 12:30 전 호텔 배송, USJ는 개장 60~90분 전, 도톤보리 줄은 11:20·18:00이 답입니다.",
        "facts": [["공항→난바", "970엔"], ["USJ 1일권", "9,400~11,900엔"]],
    },
    "fukuoka-travel-tips-local-guide": {
        "hub": "fukuoka", "regions": [], "tags": ["공항", "야타이"],
        "takeaway": "국제선은 무료 셔틀 10분+지하철 260엔, 하카타 락커 대형 1,000엔, 야타이는 18~19시에 1인 1음료·1음식입니다.",
        "facts": [["하카타까지", "260엔"], ["야타이 1곳", "2,000~3,000엔"]],
    },
    "japan-travel-tips-2026-essentials-guide": {
        "hub": "", "regions": [], "tags": ["제도", "매너"],
        "takeaway": "면세는 2026-11-01부터 출국 환급, 출국세는 7월부터 3,000엔, 오사카 숙박세는 200~500엔입니다.",
        "facts": [["출국세", "3,000엔"], ["면세 환급", "2026-11-01"]],
    },
    "osaka-fukuoka-local-gift-list-guide": {
        "hub": "osaka", "regions": [], "tags": ["선물", "한정"],
        "takeaway": "551 냉장 4개 1,080엔·리쿠로 1,065엔·通りもん 8개 1,500엔·ひよ子 10개 1,923엔. 공항 면세구역은 환급 절차가 없습니다.",
        "facts": [["551 냉장", "1,080엔"], ["通りもん 8개", "1,500엔"]],
    },
    "japan-budget-gift-list-coworker-parents-guide": {
        "hub": "", "regions": [], "tags": ["선물", "예산"],
        "takeaway": "직장은 81~107엔 소분형, 부모님은 698~724엔 파스류, 친구는 1,296엔 디저트, 아이는 110엔·가챠 400엔이 기준입니다.",
        "facts": [["직장 1개", "81엔"], ["부모님", "698엔"]],
    },
    "japan-travel-apps-qr-checklist-guide": {
        "hub": "", "regions": [], "tags": ["앱", "준비"],
        "takeaway": "QR·eSIM·오프라인 지도·모바일 IC·GO Pay를 출발 전에. 해외판 안드로이드는 모바일 스이카 불가, JR은 컨택트리스 불가입니다.",
        "facts": [["필수 앱", "6개"], ["이코카 보증금", "500엔"]],
    },
}

BACK = {}
for item in NEW:
    for target in item["related"]:
        BACK.setdefault(target, []).append(item["slug"])


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v87pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v87pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        item = dict(item)
        item["read"] = 12
        item["related"] = [r for r in item["related"] if r in known]
        g["guides"].append(item)
    for src, dsts in BACK.items():
        if src not in known:
            print("  ! 없는 가이드:", src)
            continue
        for x in g["guides"]:
            if x["slug"] != src:
                continue
            rel = x.setdefault("related", [])
            for dst in dsts:
                if dst in rel:
                    rel.remove(dst)
                rel.insert(1 if rel else 0, dst)
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v87pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v87pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
