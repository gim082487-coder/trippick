#!/usr/bin/env python3
"""v123: 신규 가이드 5편(499→504)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v123_guides.py

주제 선정 근거(기존 499편 전수 대조 — 전용 글 0건):
  · 아제르바이잔 바쿠 3박4일 — '아제르바이잔/바쿠/처녀의 탑' 전용 글 0건
  · 아르메니아 예레반 3박4일 — '아르메니아/예레반/가르니/타테브' 전용 글 0건
  · 콜롬비아 보고타·카르타헤나 5박7일 — '콜롬비아/보고타/카르타헤나' 전용 글 0건
  · 세이셸 마헤·프라슬랭·라디그 5박7일 — '세이셸/마헤/프라슬랭/라디그' 전용 글 0건
  · 브라질 리우·이과수 5박7일 — '브라질/리우데자네이루/이과수' 전용 글 0건
  (브리프 예시의 알마티·우즈베키스탄·페루·몰디브·로바니에미·스코틀랜드·스리랑카·크로아티아는
   이미 전용 글이 있어 제외)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-22"

NEW = [
    {
        "slug": "azerbaijan-baku-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "아제르바이잔 바쿠 3박4일 — 처녀의 탑 19 AZN·H1 1.30 AZN",
        "h1": "아제르바이잔 바쿠 3박4일, <em>처녀의 탑</em>과 불의 언덕·헤이다르 센터",
        "seoTitle": "아제르바이잔 바쿠 3박4일 — 처녀의 탑 19 AZN·불의 언덕·경비 | 트립픽",
        "dek": "아제르바이잔은 2026년 7월부터 2027년 6월까지 한국 여권에 한시적 무비자(3회·1회 30일)를 열었습니다. 카스피해 바쿠에서 구시가·처녀의 탑·야나르 다그·고부스탄을 3박4일에 묶는 코스입니다.",
        "desc": "아제르바이잔 바쿠 3박4일 정리. 한시적 무비자 30일, 인천→바쿠 1회 경유 12시간, H1 공항버스 1.30 AZN, 처녀의 탑 19 AZN·시르반샤 궁전 24 AZN·야나르 다그 통합 25 AZN·고부스탄 15 AZN, 2인 경비 280만 원까지 계산했습니다.",
        "keywords": "아제르바이잔 여행, 바쿠 여행, 바쿠 3박4일, 처녀의 탑 입장료, 시르반샤 궁전, 야나르 다그, 아테시가, 고부스탄 암각화, 머드볼케이노, 헤이다르 알리예프 센터, 바쿠카드, 아제르바이잔 무비자, 바쿠 경비",
        "image": "images/v123/azerbaijan-baku-3n4d-guide.jpg",
        "ogImage": "images/og/v123-baku-og.jpg",
        "imageAlt": "바쿠 구시가지의 처녀의 탑과 고대 목욕탕 돔",
        "imageCredit": "사진: Diego Delso / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "armenia-yerevan-3n4d-guide", "georgia-tbilisi-kazbegi-4n5d-guide",
            "turkey-istanbul-cappadocia-guide", "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide",
            "dubai-stopover-3n4d-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "바쿠 항공·숙소",
        "ctaText": "인천→바쿠는 직항이 없어 타슈켄트·알마티·이스탄불·두바이에서 갈아탑니다. 날짜를 정한 뒤 항공과 구시가·28 May역 주변 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-22 확인 · 주아제르바이잔 대사관·아제르바이잔 외교부·BakuBus·BakıKart·iTicket·KAYAK · 1마나트 = 784.31원 · 1달러 = 1,333.33원",
        "faq": [
            ["아제르바이잔은 무비자인가요?",
             "2026년 7월 1일부터 2027년 6월 30일까지 한국 일반여권은 한시적 무비자입니다. 총 3회, 1회 30일까지이고 관광 목적만 해당합니다. 15일 이상 머물면 체류지 등록이 필요하며(호텔이 대행), 2027년 7월 1일 이후 출발이면 ASAN 전자비자를 확인하세요."],
            ["공항에서 시내까지 어떻게 가나요?",
             "H1 에어로익스프레스 버스가 24시간 운행하며 요금은 1.30 AZN, 28 May역까지 15~30분입니다. 현금을 받지 않으므로 터미널 출구에서 바쿠카드를 사거나 신용카드·애플페이·구글페이로 태그하세요. 택시는 약 20~30 AZN입니다."],
            ["처녀의 탑·시르반샤 궁전 요금은?",
             "2026년 기준 외국인 성인은 처녀의 탑 19 AZN, 시르반샤 궁전(보물관 포함) 24 AZN이고 모두 매일 10:00~19:00에 엽니다. 오래된 자료의 5~9 AZN은 현지인 요금이거나 지난 가격입니다."],
            ["야나르 다그·고부스탄은 어떻게 보나요?",
             "야나르 다그와 아테시가는 통합권 25 AZN(72시간 유효), 머드볼케이노까지 포함하면 35 AZN입니다. 고부스탄 암각화 보호구역은 iTicket에서 15 AZN에 시간 지정으로 예약합니다. 두 곳은 바쿠에서 서로 반대 방향이므로 차량·투어로 나눠 가는 게 좋습니다."],
            ["바쿠는 언제 가는 게 좋나요?",
             "4~6월과 9~10월이 걷기 좋습니다. 12월은 낮 10℃·밤 6℃로 춥지 않지만 풍속이 약 26km/h로 강해 체감온도가 낮고 해가 17:15에 집니다. 방풍 재킷과 장갑을 챙기세요."],
        ],
    },
    {
        "slug": "armenia-yerevan-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "아르메니아 예레반 3박4일 — 무비자 180일·가르니 1,500드람",
        "h1": "아르메니아 예레반 3박4일, <em>아라라트산</em>과 가르니·게하르트·타테브",
        "seoTitle": "아르메니아 예레반 3박4일 — 무비자 180일·가르니·타테브 | 트립픽",
        "dek": "아르메니아는 한국 여권으로 1년에 180일 무비자입니다. 예레반에서 아라라트산을 바라보고 가르니 신전·게하르트 수도원·세반 호수·타테브를 3박4일에 묶습니다.",
        "desc": "아르메니아 예레반 3박4일 정리. 1년 180일 무비자, 인천→예레반 1회 경유 19시간, 공항 100번 버스 500드람, 가르니 신전 1,500드람, 타테브 케이블카 겨울 5,500드람, 2인 경비 351만 원까지 계산했습니다.",
        "keywords": "아르메니아 여행, 예레반 여행, 아르메니아 3박4일, 아르메니아 무비자, 가르니 신전, 게하르트 수도원, 세반 호수, 타테브 수도원, 타테브 케이블카, 마테나다란, 카스카드, 아라라트산, 예레반 경비",
        "image": "images/v123/armenia-yerevan-3n4d-guide.jpg",
        "ogImage": "images/og/v123-yerevan-og.jpg",
        "imageAlt": "아라라트산을 배경으로 본 예레반 도심",
        "imageCredit": "사진: Սէրուժ Ուրիշեան (Serouj Ourishian) / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "azerbaijan-baku-3n4d-guide", "georgia-tbilisi-kazbegi-4n5d-guide",
            "turkey-istanbul-cappadocia-guide", "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide",
            "abu-dhabi-1n2d-daytrip-louvre-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "예레반 항공·숙소",
        "ctaText": "인천→예레반은 직항이 없어 이스탄불·두바이·바르샤바에서 갈아탑니다. 날짜를 정한 뒤 항공과 공화국 광장·카스카드 주변 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-22 확인 · 아르메니아 외교부·visitor.am·hartak.am·tatever.am·KAYAK · 1,000드람 = 3,728원 · 1달러 = 1,333.33원",
        "faq": [
            ["아르메니아는 무비자인가요?",
             "한국은 아르메니아의 일방 무비자 대상국입니다. 1년 중 180일까지 비자 없이 체류할 수 있고 전자여행허가나 입국신고서도 필요 없습니다. 여권은 체류 기간 동안 유효하면 됩니다."],
            ["공항에서 시내까지 어떻게 가나요?",
             "100번 버스가 24시간 운행하며 500드람(약 1,864원)이고 프랑스 광장까지 20~30분입니다. 201번 버스는 300드람이지만 07:00~22:00에만 다니고 현금만 받습니다. GG·Yandex Go 앱 택시는 2,000~4,000드람입니다."],
            ["예레반 시내 교통은 어떻게 쓰나요?",
             "버스·지하철 1회 150드람이고 1일권은 900드람입니다. 2025년부터 시내 대중교통은 현금을 받지 않아 교통카드(500드람)나 아르메니아 은행 카드·Telcell·애플페이·구글페이로 결제해야 합니다."],
            ["타테브 케이블카 요금과 운영은?",
             "겨울(12~2월) 왕복 5,500드람, 3~11월 9,000드람이고 편도는 약 6,500드람입니다. 눈·바람으로 운항이 중단되는 날이 있어 당일 tatever.am에서 확인하세요. 타테브 수도원 자체는 무료입니다."],
            ["예레반은 언제 가는 게 좋나요?",
             "4~5월과 9~10월이 가장 좋습니다. 12월은 낮 3.6~6℃, 밤 -3~-5.7℃로 춥고 눈이 내리며 낮 길이가 9시간 19분에 그칩니다. 방한 외투와 미끄럼 방지 신발을 챙기세요."],
        ],
    },
    {
        "slug": "colombia-bogota-cartagena-5n7d-guide",
        "category": "미주",
        "navTitle": "콜롬비아 보고타·카르타헤나 5박7일 — 몬세라테 35,000페소·성 38,000페소",
        "h1": "콜롬비아 5박7일, <em>보고타</em>와 카르타헤나·로사리오 제도",
        "seoTitle": "콜롬비아 보고타·카르타헤나 5박7일 — 무비자 90일·경비 | 트립픽",
        "dek": "콜롬비아는 한국 여권으로 90일 무비자(연 180일)입니다. 고도 2,640m 보고타의 금박물관·몬세라테·소금대성당과 카리브해 카르타헤나·로사리오 제도를 5박7일에 묶습니다.",
        "desc": "콜롬비아 보고타·카르타헤나 5박7일 정리. 무비자 90일, 국내선 1시간 33분, 몬세라테 35,000페소·금박물관 21,000페소·소금대성당 125,000페소·산펠리페 성 38,000페소, 2인 경비 593만 원까지 계산했습니다.",
        "keywords": "콜롬비아 여행, 보고타 여행, 카르타헤나 여행, 콜롬비아 5박7일, 콜롬비아 무비자, 몬세라테, 금박물관, 지파키라 소금대성당, 산펠리페 성, 로사리오 제도, 카르타헤나 성벽, 보고타 국내선, 콜롬비아 경비",
        "image": "images/v123/colombia-bogota-cartagena-5n7d-guide.jpg",
        "ogImage": "images/og/v123-colombia-og.jpg",
        "imageAlt": "몬세라테에서 내려다본 보고타 도심",
        "imageCredit": "사진: Steffen Schmitz (more photos) / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "peru-lima-cusco-machu-picchu-5n7d-guide", "brazil-rio-iguazu-5n7d-guide",
            "jordan-amman-petra-wadi-rum-5n7d-guide", "visa-free-stay-duration-guide",
            "travel-insurance-guide", "overseas-card-dcc-atm-tips-guide",
        ],
        "ctaTitle": "콜롬비아 항공·숙소",
        "ctaText": "인천→보고타는 직항이 없어 토론토·애틀랜타·이스탄불에서 갈아탑니다. 날짜를 정한 뒤 국제선과 보고타·카르타헤나 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-22 확인 · 주콜롬비아 대사관·Migración Colombia·TransMilenio·ETCAR·Parques Nacionales·KAYAK · 1,000페소 = 391.5원 · 1달러 = 1,333.33원",
        "faq": [
            ["콜롬비아는 무비자인가요?",
             "한국 일반여권은 관광 목적으로 90일 무비자이고, 콜롬비아 외교부에 온라인으로 연장을 신청하면 90일을 더 받아 1년 중 180일까지 체류할 수 있습니다. 입국 때 왕복·출국 항공권과 숙소 예약을 요구할 수 있습니다."],
            ["Check-Mig는 꼭 써야 하나요?",
             "법적 의무는 아니지만 공식 사이트에서 무료로 출발 72시간~1시간 전에 작성하면 입국 심사가 빨라집니다. migracioncolombia.gov.co의 Check-Mig만 공식이며, 결제를 요구하는 유사 사이트는 사기입니다."],
            ["보고타에서 카르타헤나까지 어떻게 가나요?",
             "국내선 직항이 하루 31~34편 있고 1시간 33분 걸립니다. 왕복 최저 255,129페소(JetSMART)지만 12월 성수기 평균은 503,268페소까지 오르니 일찍 예약하세요."],
            ["소금대성당과 몬세라테 요금은?",
             "지파키라 소금대성당은 외국인 성인 Basic 125,000페소이고 매일 09:00~16:40에 입장합니다. 몬세라테 케이블카·푸니쿨라 왕복은 월~토 35,000페소, 일요일 21,000페소입니다."],
            ["로사리오 제도 투어 비용은?",
             "공유 보트 투어가 1인 65~166달러이고, 여기에 국립공원 입장료 13,500페소와 부두 이용료 18,000페소(합계 31,500페소)가 별도로 붙는 경우가 많습니다. 2026년 3월부터 공원 안전보험도 의무입니다."],
        ],
    },
    {
        "slug": "seychelles-mahe-praslin-ladigue-5n7d-guide",
        "category": "유럽·장거리",
        "navTitle": "세이셸 5박7일 — TA €12.06·페리 €56·앙스 수르스다르장 150루피",
        "h1": "세이셸 5박7일, <em>마헤·프라슬랭·라디그</em> 섬 호핑",
        "seoTitle": "세이셸 5박7일 — 마헤·프라슬랭·라디그·TA €12.06·경비 | 트립픽",
        "dek": "세이셸은 비자가 없지만 출발 전 Travel Authorisation(TA)이 필수입니다. 마헤 2박·프라슬랭 2박·라디그 1박으로 앙스 라지오·발레 드 메·앙스 수르스다르장을 5박7일에 담습니다.",
        "desc": "세이셸 마헤·프라슬랭·라디그 5박7일 정리. Travel Authorisation €12.06, 페리 마헤→프라슬랭 €56, 앙스 수르스다르장 150루피, 발레 드 메 450루피, 2인 경비 578만 원까지 계산했습니다.",
        "keywords": "세이셸 여행, 세이셸 5박7일, 세이셸 비자, Travel Authorisation, 마헤 여행, 프라슬랭, 라디그, 앙스 수르스다르장, 앙스 라지오, 발레 드 메, 세이셸 페리, 세이셸 경비, 세이셸 환율",
        "image": "images/v123/seychelles-mahe-praslin-ladigue-5n7d-guide.jpg",
        "ogImage": "images/og/v123-seychelles-og.jpg",
        "imageAlt": "라디그 섬 앙스 수르스다르장의 화강암 해변",
        "imageCredit": "사진: NorbertNagel / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "maldives-resort-transfer-budget", "honeymoon-destinations-budget-guide",
            "travel-card-fees-comparison", "esim-roaming-insurance-guide",
            "travel-insurance-guide", "tanzania-serengeti-ngorongoro-6n8d-guide",
        ],
        "ctaTitle": "세이셸 항공·숙소",
        "ctaText": "인천→마헤는 직항이 없어 아부다비·두바이·도하·아디스아바바에서 갈아탑니다. 날짜를 정한 뒤 항공과 마헤·프라슬랭 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-22 확인 · 세이셸 외교부·이민국·SEBS·SIF·SPTC·Cat Cocos·KAYAK · 1루피 = 92.32원 · 1유로 = 1,428.57원 · 1달러 = 1,333.33원",
        "faq": [
            ["세이셸은 비자가 필요한가요?",
             "비자는 필요 없지만 모든 방문자는 출발 전에 Travel Authorisation(TA)을 받아야 합니다. 공식 사이트 seychelles.govtas.com 또는 Seychelles E-Border 앱에서 출발 30일 이내에 신청하며, 표준(24시간) 수수료는 €12.06입니다."],
            ["도착하면 얼마나 머물 수 있나요?",
             "공항에서 무료로 Visitor's Permit이 나오고 최초 3개월(90일) 체류가 가능합니다. 연장은 3개월마다 5,000루피이고 최대 12개월까지입니다. 귀국·출국 항공권, 숙소 확약, 1일 150달러 이상의 자금이 필요합니다."],
            ["섬 사이는 어떻게 이동하나요?",
             "Cat Cocos 페리가 마헤↔프라슬랭을 1시간 15분에 €56(항만세 €2 별도), 마헤↔라디그를 1시간 10분에 €68에 잇습니다. 프라슬랭↔라디그는 Cat Rose로 15분·€15입니다. 12월 성수기에는 미리 예약하세요."],
            ["라디그에서는 어떻게 다니나요?",
             "공공버스와 렌터카가 없어 자전거를 하루 100~160루피에 빌려 다닙니다. 앙스 수르스다르장은 L'Union Estate를 통해 들어가야 해 성인 150루피를 내고, 16:30 이후에 사면 다음 날에도 유효합니다."],
            ["세이셸은 언제 가는 게 좋나요?",
             "4~5월과 10~11월이 건조하고 좋습니다. 12월은 낮 30℃·바다 28℃로 따뜻하지만 북서 몬순으로 비가 잦고(22일) 연말에는 숙소가 1년 중 가장 비쌉니다. 남·동쪽 해변이 잔잔합니다."],
        ],
    },
    {
        "slug": "brazil-rio-iguazu-5n7d-guide",
        "category": "미주",
        "navTitle": "브라질 리우·이과수 5박7일 — 코르코바두 R$139·이과수 134헤알",
        "h1": "브라질 리우·이과수 5박7일, <em>코르코바두</em>와 폭포 양쪽",
        "seoTitle": "브라질 리우·이과수 5박7일 — 코르코바두 R$139·무비자 90일 | 트립픽",
        "dek": "브라질은 한국 여권으로 90일 무비자(연 180일)입니다. 리우의 코르코바두·슈가로프·코파카바나와 이과수 폭포 브라질·아르헨티나 양쪽을 5박7일에 묶습니다.",
        "desc": "브라질 리우·이과수 5박7일 정리. 무비자 90일, 리우 3박·이과수 2박, 코르코바두 R$139·슈가로프 R$210, 이과수 브라질 134헤알·아르헨티나 60,000페소, 국내선 2시간 15분, 2인 경비 606만 원까지 계산했습니다.",
        "keywords": "브라질 여행, 리우데자네이루 여행, 이과수 폭포, 브라질 5박7일, 브라질 무비자, 코르코바두 열차, 슈가로프 케이블카, 이과수 국립공원, 포스 두 이과수, 푸에르토 이과수, 리우 국내선, 브라질 경비",
        "image": "images/v123/brazil-rio-iguazu-5n7d-guide.jpg",
        "ogImage": "images/og/v123-brazil-og.jpg",
        "imageAlt": "리우데자네이루 코르코바두 정상의 그리스도상과 슈가로프",
        "imageCredit": "사진: Arne Müseler / Wikimedia Commons, CC BY-SA 3.0 de",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "colombia-bogota-cartagena-5n7d-guide", "peru-lima-cusco-machu-picchu-5n7d-guide",
            "ecuador-galapagos-quito-6n8d-guide", "visa-free-stay-duration-guide",
            "travel-insurance-guide", "travel-card-fees-comparison",
        ],
        "ctaTitle": "브라질 항공·숙소",
        "ctaText": "인천→리우는 직항이 없어 두바이·애틀랜타·암스테르담에서 갈아탑니다. 날짜를 정한 뒤 국제선·국내선과 리우·포스 두 이과수 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-22 확인 · 주한 브라질 대사관·RIOgaleão·Trem do Corcovado·Parque Bondinho·Cataratas do Iguaçu·APN·KAYAK · 1헤알 = 234.92원 · 1,000페소 = 820원",
        "faq": [
            ["브라질은 무비자인가요?",
             "한국 일반여권은 관광 목적으로 90일 무비자이고, 연방경찰에서 최장 90일을 연장하면 1년 중 180일까지 체류할 수 있습니다. 여권은 6개월 이상 유효한 것을 권장하고 귀국 항공권을 준비하세요."],
            ["리우에서 이과수까지 어떻게 가나요?",
             "GOL·LATAM 직항이 매일 있고 2시간 10~15분 걸립니다. 편도 102,022원, 왕복 292,641원부터이며 14주 전에 예약하면 막판보다 약 61% 저렴합니다."],
            ["이과수 폭포 입장료는?",
             "브라질 쪽은 외국인 성인 134헤알(입장 131+기금 3), 아르헨티나 쪽은 2026년 6월부터 60,000페소입니다. 아르헨티나 쪽은 72시간 안에 재방문하면 50% 할인됩니다."],
            ["코르코바두와 슈가로프 요금은?",
             "코르코바두 열차는 왕복 이동과 입장을 포함해 성인 R$139, 슈가로프 케이블카는 2026년 12월 기준 R$210입니다. 둘 다 시간 지정·온라인 예약이 좋고, 코르코바두는 에스컬레이터 보수로 계단 구간이 있을 수 있습니다."],
            ["브라질은 언제 가는 게 좋나요?",
             "리우는 6~8월 겨울 건기가 선선하고 비가 적습니다. 12월은 낮 30℃·밤 23℃로 덥고 소나기가 잦으며, 2월 카니발은 항공·숙소가 최고가입니다."],
        ],
    },
]

EXTRA = {
    "azerbaijan-baku-3n4d-guide": {
        "hub": None, "regions": ["long"], "tags": ["일정", "고대유적"], "stayRegions": [],
        "takeaway": "아제르바이잔은 2026-07-01~2027-06-30 한시적 무비자(3회·1회 30일)이고, 공항 H1 버스 1.30 AZN, 처녀의 탑 19 AZN, 시르반샤 궁전 24 AZN, 야나르 다그·아테시가 통합 25 AZN이 기준입니다.",
        "facts": [["처녀의 탑", "19 AZN · 14,902원"], ["공항 H1", "1.30 AZN · 24시간"]],
    },
    "armenia-yerevan-3n4d-guide": {
        "hub": None, "regions": ["long"], "tags": ["고대유적", "겨울"], "stayRegions": [],
        "takeaway": "아르메니아는 1년 180일 무비자이고, 공항 100번 버스 500드람, 가르니 신전 1,500드람, 타테브 케이블카 겨울 왕복 5,500드람이 기준입니다.",
        "facts": [["가르니 신전", "1,500드람 · 5,591원"], ["타테브 케이블카", "겨울 5,500드람"]],
    },
    "colombia-bogota-cartagena-5n7d-guide": {
        "hub": None, "regions": ["long"], "tags": ["일정", "해변"], "stayRegions": [],
        "takeaway": "콜롬비아는 무비자 90일(연 180일)이고, 보고타 몬세라테 35,000페소·금박물관 21,000페소·소금대성당 125,000페소, 카르타헤나 산펠리페 성 38,000페소가 기준입니다.",
        "facts": [["몬세라테", "35,000페소 · 13,702원"], ["산펠리페 성", "38,000페소 · 14,876원"]],
    },
    "seychelles-mahe-praslin-ladigue-5n7d-guide": {
        "hub": None, "regions": ["long"], "tags": ["해변", "휴양"], "stayRegions": [],
        "takeaway": "세이셸은 Travel Authorisation €12.06이 필수이고, 페리 마헤→프라슬랭 €56·프라슬랭→라디그 €15, 앙스 수르스다르장 150루피, 발레 드 메 450루피가 기준입니다.",
        "facts": [["Travel Authorisation", "€12.06 · 24시간"], ["페리", "€56 / €15 · 항만세 별도"]],
    },
    "brazil-rio-iguazu-5n7d-guide": {
        "hub": None, "regions": ["long"], "tags": ["자연", "일정"], "stayRegions": [],
        "takeaway": "브라질은 무비자 90일(연 180일)이고, 코르코바두 열차 R$139·슈가로프 케이블카 R$210·이과수 브라질 134헤알·아르헨티나 60,000페소가 기준입니다.",
        "facts": [["코르코바두", "R$139 · 32,648원"], ["이과수", "브라질 R$134 · 아르헨티나 60,000페소"]],
    },
}

AZ = "azerbaijan-baku-3n4d-guide"
AM = "armenia-yerevan-3n4d-guide"
CO = "colombia-bogota-cartagena-5n7d-guide"
SC = "seychelles-mahe-praslin-ladigue-5n7d-guide"
BR = "brazil-rio-iguazu-5n7d-guide"

BACK = {
    "georgia-tbilisi-kazbegi-4n5d-guide": [AZ, AM],
    "turkey-istanbul-cappadocia-guide": [AZ, AM],
    "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide": [AZ, AM],
    "dubai-stopover-3n4d-guide": [AZ],
    "travel-insurance-guide": [AZ, AM, CO, SC, BR],
    "abu-dhabi-1n2d-daytrip-louvre-guide": [AM],
    "peru-lima-cusco-machu-picchu-5n7d-guide": [CO, BR],
    "jordan-amman-petra-wadi-rum-5n7d-guide": [CO],
    "visa-free-stay-duration-guide": [CO, BR],
    "overseas-card-dcc-atm-tips-guide": [CO],
    "maldives-resort-transfer-budget": [SC],
    "honeymoon-destinations-budget-guide": [SC],
    "travel-card-fees-comparison": [SC, BR],
    "esim-roaming-insurance-guide": [SC],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v123pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v123pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            for x in g["guides"]:
                if x["slug"] == item["slug"]:
                    x.update(item)
                    x["published"] = DATE
                    x["updated"] = DATE
            print("이미 있음(메타 갱신):", item["slug"])
            continue
        rec = dict(item)
        rec["published"] = DATE
        rec["updated"] = DATE
        rec["read"] = 15
        g["guides"].append(rec)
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
                rel.insert(0, dst)
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v123pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v123pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    by = {x["slug"]: x for x in g["guides"]}
    for item in NEW:
        s = item["slug"]
        back = [r for r in by[s]["related"] if s in (by[r].get("related") or [])]
        print(f"  · {s} | related {len(by[s]['related'])} · 양방향 {len(back)} · faq {len(item['faq'])}"
              f" · desc {len(item['desc'])}자 · title {len(item['seoTitle'])}자"
              f" · 검색설명 {'ok' if 120 <= len(item['desc']) <= 155 else 'CHECK'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
