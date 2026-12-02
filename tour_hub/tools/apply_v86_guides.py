#!/usr/bin/env python3
"""v86: 신규 가이드 8편의 guides.json·guide_extra.json 항목을 추가하고 related 역링크를 건다.

    python3 tools/apply_v86_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-02"

NEW = [
    {
        "slug": "japan-visit-japan-web-qr-code-entry-guide",
        "category": "준비물·경비",
        "navTitle": "비짓재팬웹 2026 — QR·면세 환급",
        "h1": "비짓재팬웹 QR 하나, <em>면세는 출국 환급</em>으로",
        "seoTitle": "비짓재팬웹 2026 총정리 — QR·동반가족·면세 환급·출국세 | 트립픽",
        "dek": "2026년 11월 1일부터 면세는 출국 환급 방식입니다. 입국심사·세관 QR은 하나로 통합됐고, 한국인 패스트트랙은 2025년 6월 시범으로 끝났습니다.",
        "desc": "비짓재팬웹 2026 등록 순서와 QR 쓰임새를 정리했습니다. 동반가족 10명, 면세 리펀드 전환, 7개 공항 환급 수속, 출국세 3,000엔까지 공식 자료로 확인.",
        "keywords": "비짓재팬웹 2026, Visit Japan Web 등록 방법, 일본 입국 QR, 세관신고 QR, 면세 리펀드 2026, 비짓재팬웹 동반가족, 일본 출국세 3000엔, 간사이공항 면세 환급",
        "image": "images/v86/japan-visit-japan-web-qr-code-entry-guide.jpg",
        "ogImage": "images/og/v86-vjw-og.jpg",
        "imageAlt": "나리타 공항 제1터미널 도착 로비와 입국심사 안내판",
        "imageCredit": "사진: Kentaro Iemoto / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": None,
        "tours": ["tk_g", "os_g"],
        "essentials": ["jp-esim-trip-37658069", "cp-passport-reindeer", "cp-adapter-nemotab"],
        "related": ["visit-japan-web-guide", "entry-immigration-guide", "japan-esim",
                    "japan-donki-tax-free-guide", "japan-shopping-gift-list",
                    "airport-checkin-customs-guide", "japan-convenience-store-must-buy"],
        "ctaTitle": "일본 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 일본 항공과 공항 근처 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 829.66원(2026-12-02 고시)",
        "faq": [
            ["비짓재팬웹 등록은 의무인가요?",
             "아닙니다. 종이 입국카드와 세관신고서로도 입국할 수 있습니다. 다만 등록하면 공항에서 작성 시간을 줄일 수 있습니다."],
            ["입국심사와 세관 QR은 따로인가요?",
             "2026년 현재 하나로 통합되어 있습니다. 입국심사대와 세관 전자신고 단말기에 같은 QR을 보여 줍니다."],
            ["동반가족은 몇 명까지 등록되나요?",
             "최대 10명입니다. 동시에 입국·귀국할 때만 등록할 수 있고, 입국심사 QR은 1인당 1개입니다."],
            ["한국인 입국심사 패스트트랙이 있나요?",
             "2025년 6월 1~30일 하네다·후쿠오카에서 한시 운영된 제도로, 현재는 상시 운영하지 않습니다."],
            ["2026년 11월부터 면세는 어떻게 바뀌나요?",
             "매장에서 세금 포함 가격으로 결제하고, 출국할 때 세관 확인을 거쳐 소비세 상당액을 환급받습니다. 세관 확인 전에 면세품을 쓰면 환급되지 않습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "osaka-kansai-airport-haruka-vs-rapit-guide",
        "category": "일본",
        "navTitle": "간사이공항 하루카 vs 라피트",
        "h1": "간사이공항, <em>난바 970엔</em>·교토 2,700엔",
        "seoTitle": "간사이공항 이동 비교 — 하루카 2,700엔 vs 라피트 1,670엔 | 트립픽",
        "dek": "난바는 공항급행 970엔, 우메다는 하루카 1,900엔, 교토는 하루카 2,700엔입니다. 하루카 할인권은 2026년 11월 1일부터 올랐습니다.",
        "desc": "간사이공항에서 난바·우메다·교토로 가는 하루카·라피트·공항급행·리무진버스를 2026년 요금으로 비교했습니다. 2인 총액과 막차, 터미널별 동선까지.",
        "keywords": "간사이공항 시내 이동, 하루카 2026 가격, 라피트 1670엔, 공항급행 970엔, 간사이공항 리무진버스 1800엔, 하루카 할인권 2700엔, 간사이공항 막차",
        "image": "images/v86/osaka-kansai-airport-haruka-vs-rapit-guide.jpg",
        "ogImage": "images/og/v86-kix-og.jpg",
        "imageAlt": "난카이 라피트 50000계 열차가 역에 진입하는 모습",
        "imageCredit": "사진: Daniel Lu / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "osaka",
        "tours": ["os_g", "osaka_kyoto_nara_small"],
        "essentials": ["osaka-nankai-rapit", "osaka-usj-pickup", "jp-esim-usimsa-3d"],
        "related": ["kansai-airport-osaka-kyoto-transfer", "osaka-kyoto-3n4d", "osaka-usj-transfer",
                    "osaka-amazing-pass", "osaka-hankyu-hanshin-pass-vs-icoca-guide",
                    "kyoto-2n3d-course-budget", "airport-arrival-city-transfer-guide"],
        "ctaTitle": "오사카 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 간사이공항 항공과 난바·우메다 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 829.66원(2026-12-02 고시)",
        "faq": [
            ["난바까지 가장 싼 방법은 무엇인가요?",
             "난카이 공항급행 970엔입니다. 45분 정도 걸리고, 라피트는 1,670엔(디지털 1,410엔)으로 34~49분입니다."],
            ["하루카 할인권은 얼마인가요?",
             "2026년 11월 1일 구매분부터 덴노지 1,600엔, 오사카·신오사카 1,900엔, 교토 2,700엔입니다."],
            ["하루카 할인권을 일본에서 살 수 있나요?",
             "아닙니다. 해외 발급 여권과 단기체류 조건이라 일본 국내에서는 판매하지 않습니다. 출발 전에 온라인으로 사야 합니다."],
            ["심야에 도착하면 어떻게 가나요?",
             "공항급행 막차가 23:55, 라피트가 23시 전후, 하루카가 22:16입니다. 그 이후에는 우메다행 심야버스 2,700엔이 사실상 유일합니다."],
            ["제2터미널에 도착하면 시간이 더 걸리나요?",
             "네. 무료 셔틀로 제1터미널까지 5분 이동해야 철도·리무진을 탈 수 있어 20분 정도 여유가 더 필요합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "fukuoka-yufuin-no-mori-vs-bus-reservation-guide",
        "category": "일본",
        "navTitle": "유후인노모리 vs 고속버스",
        "h1": "유후인노모리, <em>한 달 전 10시</em>가 승부",
        "seoTitle": "유후인노모리 예약 — 승차일 1개월 전 10시·매진 대안 | 트립픽",
        "dek": "유후인노모리 6,130엔, 버스 3,250엔. 기차는 승차일 1개월 전 10:00, 버스는 전월 같은 날 08:00에 예약이 열립니다. 매진 시 대안까지.",
        "desc": "후쿠오카에서 유후인 가는 유후인노모리와 고속버스를 2026년 시간표로 비교했습니다. 예약 오픈 시각, 2인 왕복 총액, 매진 시 우회로, 규슈패스 손익까지.",
        "keywords": "유후인노모리 예약, 유후인노모리 6130엔, 후쿠오카 유후인 버스 3250엔, 유후인노모리 1개월 전 10시, 유후인 고속버스 예약, 규슈패스 유후인, 유후인노모리 매진",
        "image": "images/v86/fukuoka-yufuin-no-mori-vs-bus-reservation-guide.jpg",
        "ogImage": "images/og/v86-yufuin-og.jpg",
        "imageAlt": "유후인노모리 기차가 규슈 철로를 달리는 모습",
        "imageCredit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "fukuoka",
        "tours": ["v78_fukuoka_beppu_yufuin", "fk_g", "v73_jr_kyushu_pass"],
        "essentials": ["jp-esim-usimsa-3d", "cp-powerbank-spidy", "cp-neckpillow-rango"],
        "related": ["fukuoka-yufuin", "fukuoka-yufuin-3n4d-course", "yufuin-ryokan-beppu-hell-onsen-guide",
                    "kyushu-rail-pass-yufuin-beppu", "japan-ryokan-onsen-etiquette-budget",
                    "osaka-vs-fukuoka-comparison", "fukuoka-mojiko-shimonoseki-daytrip"],
        "ctaTitle": "후쿠오카 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 후쿠오카 항공과 하카타·유후인 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 829.66원(2026-12-02 고시)",
        "faq": [
            ["유후인노모리 예약은 언제 열리나요?",
             "승차일 1개월 전 같은 날 오전 10시(일본 시간)입니다. 12월 20일 승차분은 11월 20일 10시에 열립니다."],
            ["버스는 언제 예약할 수 있나요?",
             "승차일의 전월 같은 날 오전 8시부터입니다. 기차보다 2시간 먼저 열립니다."],
            ["유후인노모리 요금은 얼마인가요?",
             "하카타–유후인 일반권 6,130엔, 인터넷 한정 큐슈 넷 티켓 5,600엔입니다. 전 좌석 지정석입니다."],
            ["매진되면 어떻게 가나요?",
             "같은 구간 특급 유후, 고쿠라·오이타 경유, 고속버스, 렌터카 순으로 확인하세요. 버스도 전 좌석 예약제입니다."],
            ["규슈패스로 유후인노모리를 탈 수 있나요?",
             "운임은 패스로 처리되지만 좌석을 따로 예약해야 합니다. 패스만으로는 탑승할 수 없습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "bangkok-airport-suvarnabhumi-vs-donmueang-transfer-guide",
        "category": "동남아",
        "navTitle": "수완나품 vs 돈므앙 이동",
        "h1": "방콕 두 공항, <em>45밧과 30밧</em>",
        "seoTitle": "방콕 공항 이동 — 수완나품 45밧 vs 돈므앙 30밧 | 트립픽",
        "dek": "수완나품은 공항철도 45밧, 돈므앙은 A1·A2 버스 30밧 또는 레드라인 33밧입니다. 2인까지는 철도, 4인은 차량이 편합니다.",
        "desc": "방콕 수완나품과 돈므앙 공항에서 시내로 가는 방법을 2026년 요금으로 비교했습니다. 공항철도·레드라인·버스·택시·그랩, 심야 막차와 숙소별 경로까지.",
        "keywords": "수완나품 공항 시내, 돈므앙 공항 시내, 방콕 공항철도 45밧, 돈므앙 A1 버스 30밧, SRT 레드라인 33밧, 방콕 공항 택시 50밧, 방콕 심야 공항",
        "image": "images/v86/bangkok-airport-suvarnabhumi-vs-donmueang-transfer-guide.jpg",
        "ogImage": "images/og/v86-bangkok-og.jpg",
        "imageAlt": "수완나품 공항철도 열차가 승강장에 정차한 모습",
        "imageCredit": "사진: My Train Pix / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": "bangkok",
        "tours": ["bangkok_floating_market", "bk_p1"],
        "essentials": ["th-esim-trip-46275998", "cp-powerbank-spidy", "cp-waterproof-sinji"],
        "related": ["bangkok-airport", "bangkok-3n4d-course", "bangkok-3n4d-budget",
                    "bangkok-3-packages", "bangkok-pattaya-3n5d-course-budget",
                    "thailand-cities-comparison-guide", "airport-arrival-city-transfer-guide"],
        "ctaTitle": "방콕 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 방콕 항공과 수쿰윗·실롬 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "바트 기준 · 1밧 = 39.14원(2026-12-02 고시)",
        "faq": [
            ["수완나품에서 시내까지 가장 싼 방법은?",
             "공항철도(ARL) 15~45밧입니다. 파야타이까지 27~30분이고, BTS·MRT 환승 요금은 따로 듭니다."],
            ["돈므앙에서는 어떻게 나가나요?",
             "A1·A2 버스 30밧, SRT 레드라인 33밧, 택시·그랩 300~450밧입니다. 공항철도는 없습니다."],
            ["택시 요금은 얼마인가요?",
             "미터 요금에 공항 할증 50밧과 톨비 70~110밧이 붙어 수완나품에서 350~500밧입니다."],
            ["심야에 도착하면?",
             "ARL은 24:00, 레드라인은 23:52 전후에 끊깁니다. 이후에는 택시·그랩뿐입니다."],
            ["두 공항을 갈아타려면 시간이 얼마나 필요하나요?",
             "차로 1시간 이상, 정체 시 2시간 가까이 걸립니다. 환승 간격은 최소 4시간을 권합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "da-nang-hoian-grab-vs-charter-car-price-guide",
        "category": "동남아",
        "navTitle": "다낭→호이안 그랩 vs 단독차",
        "h1": "다낭에서 호이안, <em>2인은 그랩</em> 4인은 차량",
        "seoTitle": "다낭 호이안 이동 — 그랩 30만동 vs 단독차 18달러 | 트립픽",
        "dek": "다낭에서 호이안까지 30km, 40~60분입니다. 그랩 280,000~380,000동, 기사 포함 단독차 220,000~270,000동. 4인이면 단독차가 더 쌉니다.",
        "desc": "다낭에서 호이안으로 가는 그랩·택시·단독차·합승 셔틀·버스를 2026년 요금으로 비교했습니다. 야간 귀환, 바가지 예방, 호이안 입장권까지.",
        "keywords": "다낭 호이안 이동, 다낭 호이안 그랩 요금, 다낭 호이안 단독차 18달러, 호이안 입장권 120000동, 다낭 호이안 버스 02번, 호이안 야경 귀환",
        "image": "images/v86/da-nang-hoian-grab-vs-charter-car-price-guide.jpg",
        "ogImage": "images/og/v86-hoian-og.jpg",
        "imageAlt": "호이안 올드타운 일본교와 등불",
        "imageCredit": "사진: Alexkom000 / Wikimedia Commons, CC BY 4.0",
        "toolHub": "danang",
        "tours": ["danang_marble_hoian", "dn_p2"],
        "essentials": ["danang-airport-pickup", "vn-esim-lingsim-1d", "cp-powerbank-spidy"],
        "related": ["danang-hoian-3n5d", "danang-hoian-rainy", "danang-december-january-weather-guide",
                    "danang-vs-nhatrang-comparison", "vietnam-grab-payment-card-scam-guide",
                    "vietnam-4cities-comparison-guide", "danang-food-route"],
        "ctaTitle": "다낭 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 다낭 항공과 미케·호이안 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "동 기준 · 100동 = 5.12원(2026-12-02 고시)",
        "faq": [
            ["다낭에서 호이안까지 그랩 요금은?",
             "4인승 280,000~380,000동, 7인승 350,000~450,000동입니다. 40~60분 걸립니다."],
            ["단독차는 얼마인가요?",
             "5인승 편도 220,000~270,000동(약 18달러), 7인승 270,000동 안팎입니다. 왕복 대기 포함은 36~45달러입니다."],
            ["4인이면 무엇이 싼가요?",
             "7인승 단독차가 그랩 7인승보다 쌀 수 있습니다. 예약 차량 270,000동 vs 그랩 350,000~450,000동입니다."],
            ["밤에 돌아올 때는?",
             "22시가 넘으면 그랩 호출이 늦어집니다. 저녁 식사 전에 왕복 차량을 잡거나 21시 전에 호출하세요."],
            ["호이안 입장권은 꼭 사야 하나요?",
             "거리를 걷는 데는 필요 없고, 일본교·회관·박물관에 들어갈 때 80,000동(3곳) 또는 120,000동(5곳)권을 삽니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "singapore-ez-link-vs-tourist-pass-vs-contactless-guide",
        "category": "동남아",
        "navTitle": "싱가포르 교통카드 3종",
        "h1": "싱가포르, <em>8일이 갈림길</em>",
        "seoTitle": "싱가포르 교통카드 — 이지링크 vs 투어리스트패스 vs 컨택트리스 | 트립픽",
        "dek": "1~8일은 해외 컨택트리스 카드(하루 S$0.60), 9일 이상은 이지링크, 하루 7회 이상은 투어리스트 패스 3일 S$29가 답입니다.",
        "desc": "싱가포르 이지링크·투어리스트 패스·해외 컨택트리스 카드를 2026년 요금으로 비교했습니다. 12월 26일 인상, 본전 승차 횟수, 공항 이동까지.",
        "keywords": "싱가포르 교통카드, 이지링크 10달러, 투어리스트 패스 29달러, 싱가포르 컨택트리스 수수료 0.60, 싱가포르 지하철 요금 2026, 창이공항 MRT",
        "image": "images/v86/singapore-ez-link-vs-tourist-pass-vs-contactless-guide.jpg",
        "ogImage": "images/og/v86-singapore-og.jpg",
        "imageAlt": "싱가포르 MRT 개찰구",
        "imageCredit": "사진: Pizza1016 / Wikimedia Commons, 퍼블릭 도메인",
        "toolHub": "singapore",
        "tours": ["singapore_halfday", "sg_night_bus"],
        "essentials": ["sg-esim-trip-46011732", "sg-attractions-pass", "cp-powerbank-spidy"],
        "related": ["singapore-3n4d-course-budget", "singapore-sentosa-universal-studios-guide",
                    "travel-card-fees-comparison", "hongkong-octopus-ael-guide",
                    "malaysia-penang-ipoh-langkawi-course", "thailand-cities-comparison-guide"],
        "ctaTitle": "싱가포르 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 싱가포르 항공과 MRT 역 근처 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "싱가포르달러 기준 · 1달러 = 1,027.75원(2026-12-02 고시)",
        "faq": [
            ["어떤 카드가 가장 싼가요?",
             "1~8일 여행은 해외 컨택트리스 카드가 가장 쌉니다. 하루 S$0.60 수수료가 붙지만 카드값이 없습니다."],
            ["이지링크는 얼마인가요?",
             "S$10이고, 이 중 S$5는 환불되지 않는 카드값, S$5가 충전 잔액입니다."],
            ["투어리스트 패스는 언제 이득인가요?",
             "1회 S$1.59 기준으로 1일권은 11회, 2일권은 하루 8회, 3일권은 하루 7회를 넘어야 이득입니다."],
            ["12월 26일부터 요금이 오르나요?",
             "네. 성인 카드 요금이 12~13전 오릅니다. 3.2km 이하는 S$1.28→1.40, 최장 구간은 2.57→2.70입니다."],
            ["센토사 모노레일도 패스로 타나요?",
             "아닙니다. 센토사 익스프레스, RWS8, 급행·프리미엄 버스는 패스에서 제외됩니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "hongkong-airport-express-ael-vs-bus-guide",
        "category": "중국",
        "navTitle": "홍콩 AEL vs 공항버스",
        "h1": "홍콩 AEL <em>HK$120</em>, 버스는 34.6",
        "seoTitle": "홍콩 공항 이동 — AEL HK$120 vs A21 HK$34.6 | 트립픽",
        "dek": "AEL은 홍콩역 24분 HK$120, A21은 침사추이까지 84분 HK$34.6입니다. 2인 그룹권 HK$170, 4인은 1인당 HK$70입니다.",
        "desc": "홍콩공항에서 시내로 가는 AEL·공항버스·심야버스·택시를 2026년 요금으로 비교했습니다. 그룹권, 무료 MTR 환승, 옥토퍼스 비용까지.",
        "keywords": "홍콩 공항철도 요금, AEL 120홍콩달러, 홍콩 A21 버스 34.6, 홍콩 공항 그룹권, 홍콩 무료 MTR 환승, 홍콩 심야버스 N21, 옥토퍼스 200",
        "image": "images/v86/hongkong-airport-express-ael-vs-bus-guide.jpg",
        "ogImage": "images/og/v86-hk-og.jpg",
        "imageAlt": "홍콩공항 공항철도 승강장",
        "imageCredit": "사진: WiNG / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": "hongkong",
        "tours": ["v74_hongkong_airport_express", "hongkong_peak_night"],
        "essentials": ["hk-esim-trip-93409303", "cp-adapter-nemotab", "cp-powerbank-spidy"],
        "related": ["hongkong-octopus-ael-guide", "hongkong-macau-3n4d-course",
                    "hongkong-macau-ferry-turbojet-cotai-guide", "macau-1n2d-ferry-bus-guide",
                    "hongkong-christmas-newyear-fireworks-guide", "travel-card-fees-comparison",
                    "china-visa-free-alipay-wechat-pay-guide"],
        "ctaTitle": "홍콩 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 홍콩 항공과 센트럴·침사추이 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "홍콩달러 기준 · 1달러 = 169.38원(2026-12-02 고시)",
        "faq": [
            ["AEL 요금은 얼마인가요?",
             "홍콩역 HK$120, 카울룽 HK$105, 칭이 HK$73입니다. 옥토퍼스·비접촉 카드·QR 기준이고, 1회권은 HK$10 더 비쌉니다."],
            ["2인 그룹권이 이득인가요?",
             "네. 홍콩역 기준 2인 HK$170으로 1인당 HK$85, 개별 태그보다 HK$35씩 쌉니다."],
            ["무료 MTR 환승은 어떻게 되나요?",
             "같은 카드로 1시간 안에 환승하면 MTR 구간이 무료입니다. 침사추이 도보 환승은 카드·QR이 제외됩니다."],
            ["침사추이 숙소면 무엇을 타나요?",
             "A21 버스 HK$34.6이 환승 없이 거리까지 갑니다. 84분 기준이지만 정류장이 숙소 가깝습니다."],
            ["자정 넘어 도착하면?",
             "N21 HK$23.8(침사추이), N11 HK$32.1(센트럴)이 있습니다. 배차가 20~60분이라 택시도 함께 비교하세요."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "taiwan-taipei-airport-mrt-vs-kuokuang-bus-guide",
        "category": "대만·괌",
        "navTitle": "타오위안 MRT vs 1819 버스",
        "h1": "타이베이 공항, <em>MRT 160</em> vs 버스 133",
        "seoTitle": "타오위안 공항 이동 — MRT 160 vs 국광 1819 133 | 트립픽",
        "dek": "공항 MRT는 160대만달러로 35~39분, 국광 1819는 133~164대만달러로 55분입니다. 막차는 MRT 23:35, 1819는 심야에도 다닙니다.",
        "desc": "타오위안 공항에서 타이베이로 가는 MRT 직통·일반·1819 버스·택시를 2026년 요금으로 비교했습니다. 이지카드, 막차, 터미널별 승강장까지.",
        "keywords": "타오위안 공항 MRT 160, 국광버스 1819 133, 타이베이 공항 시내, 이지카드 100, 타오위안 공항 막차 23:35, 타이베이 시내 체크인",
        "image": "images/v86/taiwan-taipei-airport-mrt-vs-kuokuang-bus-guide.jpg",
        "ogImage": "images/og/v86-taipei-og.jpg",
        "imageAlt": "타오위안 공항 MRT 직통 열차",
        "imageCredit": "사진: Subscriptshoe9 / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "taipei",
        "tours": ["v78_taipei_yehliu_jiufen", "tw_g"],
        "essentials": ["tw-esim-lingsim-1d", "cp-powerbank-spidy", "cp-adapter-nemotab"],
        "related": ["taiwan-transport-thsr-guide", "taipei-3n4d-course-budget", "taipei-yehliu",
                    "taipei-jiufen-shifen-pingxi-guide", "taipei-food-route",
                    "taiwan-souvenir-list", "taiwan-lucky-land-5000-ntd-guide"],
        "ctaTitle": "타이베이 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 타이베이 항공과 타이베이역·시먼 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "대만달러 기준 · 1달러 = 40.34원(2026-12-02 고시)",
        "faq": [
            ["공항 MRT 요금은 얼마인가요?",
             "타이베이역까지 160대만달러입니다. 2025년 1월 2일부터 150대만달러 할인이 끝났습니다."],
            ["직통과 일반 열차 요금이 다른가요?",
             "같습니다. 직통이 35~39분, 일반이 49~53분이라 직통을 타는 편이 낫습니다."],
            ["1819 버스는 얼마인가요?",
             "좌석 배열에 따라 133대만달러(4인석 열) 또는 164대만달러(3인석 열)입니다."],
            ["밤늦게 도착하면 어떻게 가나요?",
             "MRT 막차는 23:35 전후입니다. 그 이후에는 1819 버스가 심야에도 운행하고, 놓치면 택시 1,000대만달러 이상입니다."],
            ["이지카드는 보증금인가요?",
             "아닙니다. NT$100은 환불되지 않는 카드값이고, 교통비는 따로 충전해야 합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "japan-visit-japan-web-qr-code-entry-guide": {
        "hub": "", "regions": [], "tags": ["입국", "면세"],
        "takeaway": "VJW는 의무가 아니지만 QR 하나로 입국·세관을 끝냅니다. 2026-11-01부터 면세는 출국 환급, 출국세는 3,000엔입니다.",
        "facts": [["출국세", "3,000엔"], ["면세 환급", "2026-11-01"]],
    },
    "osaka-kansai-airport-haruka-vs-rapit-guide": {
        "hub": "osaka", "regions": [], "tags": ["공항이동", "경비"],
        "takeaway": "난바 970엔(급행)·1,410엔(라피트 디지털), 우메다 1,900엔, 교토 2,700엔(하루카 할인). 하루카 할인권은 2026-11-01 인상.",
        "facts": [["교토 하루카", "2,700엔"], ["라피트", "1,410엔"]],
    },
    "fukuoka-yufuin-no-mori-vs-bus-reservation-guide": {
        "hub": "fukuoka", "regions": [], "tags": ["예약", "교통"],
        "takeaway": "유후인노모리 6,130엔(넷 5,600), 버스 3,250엔(조기 2,880). 기차는 1개월 전 10:00, 버스는 전월 같은 날 08:00 예약 오픈.",
        "facts": [["기차", "6,130엔"], ["버스", "3,250엔"]],
    },
    "bangkok-airport-suvarnabhumi-vs-donmueang-transfer-guide": {
        "hub": "bangkok", "regions": [], "tags": ["공항이동", "경비"],
        "takeaway": "수완나품 ARL 45밧, 돈므앙 A1·A2 30밧·레드라인 33밧. 2인까지 철도, 4인은 차량이 편합니다.",
        "facts": [["ARL", "45밧"], ["A1 버스", "30밧"]],
    },
    "da-nang-hoian-grab-vs-charter-car-price-guide": {
        "hub": "danang", "regions": [], "tags": ["교통", "경비"],
        "takeaway": "그랩 4인승 280,000~380,000동, 단독차 5인승 220,000~270,000동. 4인이면 7인승 단독차가 그랩보다 쌀 수 있습니다.",
        "facts": [["그랩", "28만~38만동"], ["단독차", "18달러"]],
    },
    "singapore-ez-link-vs-tourist-pass-vs-contactless-guide": {
        "hub": "singapore", "regions": [], "tags": ["교통패스", "경비"],
        "takeaway": "1~8일 컨택트리스(하루 S$0.60), 9일 이상 이지링크, 하루 7회 이상이면 3일 패스 S$29. 12/26부터 12~13전 인상.",
        "facts": [["이지링크", "S$10"], ["3일 패스", "S$29"]],
    },
    "hongkong-airport-express-ael-vs-bus-guide": {
        "hub": "hongkong", "regions": [], "tags": ["공항이동", "경비"],
        "takeaway": "AEL HK$120(24분), A21 HK$34.6(84분). 2인 그룹 HK$170, 4인 그룹 1인당 HK$70. 같은 날 왕복은 돌아오는 편 무료.",
        "facts": [["AEL", "HK$120"], ["A21", "HK$34.6"]],
    },
    "taiwan-taipei-airport-mrt-vs-kuokuang-bus-guide": {
        "hub": "taipei", "regions": [], "tags": ["공항이동", "경비"],
        "takeaway": "공항 MRT 160대만달러(35~39분), 1819 133~164대만달러(55분). 23:35 이후는 1819, 이지카드 값 NT$100은 환불 불가.",
        "facts": [["MRT", "NT$160"], ["1819", "NT$133"]],
    },
}

# 신규 글의 related를 그대로 역방향으로 건다(양방향 검사 대응).
BACK = {}
for item in NEW:
    for target in item["related"]:
        BACK.setdefault(target, []).append(item["slug"])


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v86pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v86pre")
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
    if not (DATA / "guide_extra.json.bak-v86pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v86pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
