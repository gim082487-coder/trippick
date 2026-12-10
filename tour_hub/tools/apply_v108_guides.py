#!/usr/bin/env python3
"""v108: 신규 가이드 5편(424→429)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v108_guides.py

브리프의 5개 주제 중 이탈리아 남부(포지타노·아말피·카프리)는 기존
`rome-south-italy-daytrip-guide`(폼페이 €20/€25·카프리 페리 €14.80·아말피 버스/페리·
1박2일 vs 당일치기 2인 경비)가 이미 전용으로 다루고 있어 중복을 피해
**슬로베니아(류블랴나·블레드·포스토이나)** 로 교체했다. 나머지 4개(프라하·비엔나·부다페스트·아부다비)는
전용 단독 글이 0건이라 그대로 제작했다. 프라하성 ‘B코스’, 비엔나 48·72시간권,
세체니 온도, 모스크 무료 입장은 2026년 기준 사실과 달라 본문에서 정정했다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-10"

NEW = [
    {
        "slug": "prague-3n4d-course-budget-guide",
        "category": "유럽·장거리",
        "navTitle": "프라하 3박4일 — 성 450 CZK·72시간권 350",
        "h1": "프라하 3박4일, <em>입장료부터</em> 다시 계산했습니다",
        "seoTitle": "프라하 3박4일 코스·경비 2026 — 프라하성 450 CZK·교통권·유람선 | 트립픽",
        "dek": "‘B코스 350 CZK’는 옛말입니다. 2026년 프라하성 주 회랑 450 CZK, 시계탑 350 CZK, 72시간권 350 CZK로 3박4일 동선과 2인 경비를 다시 짰습니다.",
        "desc": "프라하 3박4일 총정리. 프라하성 주 회랑 450 CZK, 시계탑 350 CZK(얼리버드 175), 72시간권 350 CZK, 공항 90분권 50 CZK, 유람선 360~450 CZK와 2인 현지 경비 2026-12-10 확인.",
        "keywords": "프라하 3박4일, 프라하 여행 경비, 프라하성 입장료, 프라하성 B코스, 프라하 교통권, 프라하 72시간권, 프라하 공항버스, 블타바 유람선, 프라하 천문시계탑, 프라하 환전",
        "image": "images/v108/prague-3n4d-course-budget-guide.jpg",
        "ogImage": "images/og/v108-prague-og.jpg",
        "imageAlt": "카를교에서 바라본 프라하성",
        "imageCredit": "사진: Godot13 / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-umbrella-crocodile"],
        "related": ["vienna-3n4d-course-budget-guide", "budapest-3n4d-course-nightview-guide",
                    "eastern-europe-prague-vienna-budapest", "europe-train-eurail-vs-point",
                    "europe-pickpocket-tax-refund-guide", "travel-card-fees-comparison"],
        "ctaTitle": "항공·숙소 먼저 고정",
        "ctaText": "성·시계탑 표는 현장 결제라, 항공과 숙소만 먼저 잡아도 예산의 70%가 정해집니다.",
        "fxNote": "2026-12-10 확인 · 프라하성(hrad.cz)·프라하 통합교통(PID)·프라하시 관광청 요금 기준 · 1 CZK = 58.70원",
        "faq": [
            ["프라하성 ‘B코스’를 사면 되나요?",
             "지금은 B코스라는 표가 없습니다. 공식 요금표에는 주 회랑 450 CZK, 상설 전시 300 CZK, 그림 갤러리 200 CZK, 대성당 남탑 200 CZK 네 종류만 있습니다. 성 비투스 대성당·구왕궁·성 게오르기우스 성당·황금소로를 보려면 주 회랑 450 CZK를 사면 됩니다."],
            ["프라하 교통권은 얼마인가요?",
             "2026년 1월 인상 후 30분 39 CZK(앱 36), 90분 50 CZK(앱 46), 24시간 150 CZK(앱 140), 72시간 350 CZK(앱 340)입니다. 3박4일이면 72시간권 한 장이면 되고, 개찰은 처음 한 번만 합니다."],
            ["공항에서 시내까지 가장 싼 방법은?",
             "트롤리버스 59번으로 지하철 A선 Nádraží Veleslavín까지 간 뒤 지하철로 이동하는 조합이 90분권 50 CZK(앱 46)입니다. 2024년 3월에 119번 버스가 59번 트롤리버스로 바뀌었고, 공항 익스프레스(AE)는 2026년부터 200 CZK입니다."],
            ["천문시계탑은 꼭 올라가야 하나요?",
             "정각 인형극은 광장에서 무료로 볼 수 있습니다. 탑 전망대는 성인 350 CZK이고, 4~12월 첫 1시간(09:00~10:00)에는 50% 할인돼 175 CZK입니다. 12월 25일과 1월 1일은 할인이 적용되지 않습니다."],
            ["2인 3박4일 현지 경비는 얼마쯤인가요?",
             "입장료·교통·식비·숙박세를 합쳐 2인 50만~70만 원입니다. 유대인 지구를 빼고 광장 밖에서 식사하면 50만 원 안쪽, 디너 크루즈를 넣으면 70만 원을 넘습니다. 항공과 숙소는 별도입니다."],
        ],
    },
    {
        "slug": "vienna-3n4d-course-budget-guide",
        "category": "유럽·장거리",
        "navTitle": "비엔나 3박4일 — 쇤브룬 42유로·7일권 28.90",
        "h1": "비엔나 3박4일, <em>궁전 두 곳</em>이 예산의 절반입니다",
        "seoTitle": "비엔나 3박4일 코스·경비 2026 — 쇤브룬 42유로·벨베데레 23유로·교통 | 트립픽",
        "dek": "2026년에 쇤브룬 ‘그랜드 투어’가 사라지고 48·72시간 교통권도 폐지됐습니다. 팰리스 티켓 42유로, 벨베데레 23유로, 7일권 28.90유로로 3박4일을 다시 계산했습니다.",
        "desc": "비엔나 3박4일 정리. 쇤브룬 팰리스 42유로(옛 그랜드 투어), 벨베데레 상궁 23유로, 슈테판 대성당 남탑 8유로, 24시간권 10.20유로·7일권 28.90유로, 카페 센트럴 휴업과 2인 경비까지 2026-12-10 확인.",
        "keywords": "비엔나 3박4일, 비엔나 여행 경비, 쇤브룬 궁전 입장료, 쇤브룬 그랜드 투어, 벨베데레 키스, 비엔나 교통권, 비엔나 72시간권 폐지, 비엔나 카페, 자허토르테, 비엔나 공항 열차",
        "image": "images/v108/vienna-3n4d-course-budget-guide.jpg",
        "ogImage": "images/og/v108-vienna-og.jpg",
        "imageAlt": "쇤브룬 궁전 정면",
        "imageCredit": "사진: Dietmar Rabich / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-compress-urbantrip"],
        "related": ["prague-3n4d-course-budget-guide", "budapest-3n4d-course-nightview-guide",
                    "eastern-europe-prague-vienna-budapest", "munich-neuschwanstein-salzburg-course",
                    "tourist-tax-accommodation-fee-guide", "europe-train-eurail-vs-point"],
        "ctaTitle": "궁전 표는 시간 지정으로",
        "ctaText": "쇤브룬·벨베데레 모두 입장 시간을 지정해야 하니, 항공 확정 후 바로 표를 끊으세요.",
        "fxNote": "2026-12-10 확인 · 쇤브룬(schoenbrunn.at)·벨베데레·슈테판 대성당·비엔나 교통공사 요금 기준 · 1유로 = 1,436.78원",
        "faq": [
            ["쇤브룬 ‘그랜드 투어’는 없어졌나요?",
             "2026년부터 상품명이 바뀌었습니다. 그랜드 투어는 ‘팰리스 티켓 42유로(약 75분·본관 전체)’, 임페리얼 투어는 ‘스테이트 아파트먼트 30유로(약 40분)’로 팔립니다. 현장에는 시간 지정이 필수이고, 정원과 글로리에테는 무료입니다."],
            ["비엔나 48·72시간 교통권을 살 수 있나요?",
             "2026년 1월부터 판매가 중단됐습니다. 지금은 1회권 3.20유로(앱 3.00), 24시간권 10.20유로(앱 9.70), 7일권 28.90유로(앱 25.20)입니다. 3박4일이면 24시간권 3장(앱 29.10유로)보다 7일권 25.20유로가 쌉니다."],
            ["벨베데레 ‘키스’는 어느 관인가요?",
             "상궁(Oberes Belvedere) 상설전입니다. 상궁 23유로, 하궁 20유로, 2관 통합 32유로이고, 19세 미만은 무료입니다. 상궁은 시간 지정 예약이 필요하고 보통 09:00~18:00에 운영합니다."],
            ["공항에서 시내까지 얼마인가요?",
             "REX7 열차가 5.50유로(시 경계 2.30 + 시내 3.20)로 약 20분 걸려 중앙역에 닿습니다. CAT은 14.90유로(왕복 24.90)로 21분 만에 Wien Mitte까지 갑니다. 2026년 9월부터 2027년 10월까지 공사로 S7은 St. Marx까지만 운행합니다."],
            ["카페 센트럴은 지금 문을 열었나요?",
             "2026년 3월 16일부터 전면 보수로 닫혔고, 겨울 재개관 예정입니다. 같은 회사가 Freyung 3에서 임시 카페 DECENTRAL을 운영하며 멜랑주 5.40유로, 아펠스트루델 5.90유로입니다. 전통 카페는 게데크(자리값) 2~5유로가 붙을 수 있습니다."],
        ],
    },
    {
        "slug": "budapest-3n4d-course-nightview-guide",
        "category": "유럽·장거리",
        "navTitle": "부다페스트 3박4일 — 야경·온천 14,000 Ft",
        "h1": "부다페스트 3박4일, <em>야경과 온천</em>으로 짜면 이렇습니다",
        "seoTitle": "부다페스트 3박4일 코스·경비 2026 — 국회 14,000 Ft·세체니·야경 유람선 | 트립픽",
        "dek": "한국 여권은 국회의사당이 비EEA 요금 14,000포린트입니다. 세체니 온천 요일별 요금, 22시에 꺼지는 조명, 72시간 교통권까지 2인 경비로 정리했습니다.",
        "desc": "부다페스트 3박4일. 국회의사당 14,000 Ft(비EEA), 세체니 13,200~15,800 Ft, 어부의 요새 1,700 Ft, 야경 유람선 7,500 Ft, 72시간권 5,750 Ft와 2인 경비 2026-12-10 확인.",
        "keywords": "부다페스트 3박4일, 부다페스트 여행 경비, 국회의사당 투어, 세체니 온천 요금, 어부의 요새 입장료, 다뉴브 야경 유람선, 부다페스트 교통권, 부다페스트 카드, 포린트 환전",
        "image": "images/v108/budapest-3n4d-course-nightview-guide.jpg",
        "ogImage": "images/og/v108-budapest-og.jpg",
        "imageAlt": "다뉴브강과 국회의사당 야경",
        "imageCredit": "사진: Florian Fèvre / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-waterproof-sinji", "cp-compress-urbantrip"],
        "related": ["prague-3n4d-course-budget-guide", "vienna-3n4d-course-budget-guide",
                    "eastern-europe-prague-vienna-budapest", "europe-shopping-tax-refund",
                    "europe-night-train-ryanair-guide", "tourist-tax-accommodation-fee-guide"],
        "ctaTitle": "국회 투어는 미리",
        "ctaText": "국회의사당은 공식 판매처 한 곳뿐이고 당일 표가 거의 없으니 2~3주 전에 예약하세요.",
        "fxNote": "2026-12-10 확인 · 국회의사당(parlament.hu)·세체니 온천·BKK·부다바르 운영사 요금 기준 · 1포린트 = 3.90원",
        "faq": [
            ["국회의사당 입장료가 왜 두 배인가요?",
             "EEA(유럽경제지역) 시민과 그 외 국적으로 요금이 갈립니다. 성인 기준 EEA 7,000포린트, 비EEA 14,000포린트이고, 온라인 예약 수수료(399포린트 + 2.5%)가 붙어 실제 결제는 14,749포린트가 됩니다. 한국 여권은 비EEA입니다."],
            ["세체니 온천은 언제가 가장 싼가요?",
             "월~목 평일 일일권이 13,200포린트, 금~일 14,800포린트, 성수기·공휴일 15,800포린트입니다. 월~금 09시 전 입장하는 굿모닝권은 10,500포린트(금요일 11,800)로 현장에서만 살 수 있습니다."],
            ["야경 유람선은 몇 시가 좋나요?",
             "다뉴브 외관 조명이 22:00에 꺼지므로 19:00~20:45 출항을 골라야 합니다. 22:15 이후 배는 불 꺼진 건물만 보게 됩니다. MAHART 저녁 크루즈가 7,500포린트로 가장 무난합니다."],
            ["어부의 요새는 돈을 내야 하나요?",
             "아래 테라스와 성벽 산책은 무료이고, 맨 위 전망대만 1,700포린트(14세 미만·학생·EU 연금자 850)입니다. 2026년에는 1월 2일~12월 23일만 유료이고 12월 24일~1월 1일은 무료입니다."],
            ["교통권과 부다페스트 카드 중 무엇이 낫나요?",
             "교통만 필요하면 72시간권 5,750포린트로 충분합니다. 부다페스트 카드 72시간은 26,990포린트(할인가)로 차액이 2만 포린트가 넘지만, 국립미술관·루카치 온천 등 무료 입장이 붙어 유료 명소 3곳 이상이면 이득입니다."],
        ],
    },
    {
        "slug": "abu-dhabi-1n2d-daytrip-louvre-guide",
        "category": "유럽·장거리",
        "navTitle": "아부다비 1박2일 — 모스크 10·루브르 70디르함",
        "h1": "아부다비, 두바이에서 <em>버스 25디르함</em>으로 다녀오기",
        "seoTitle": "아부다비 1박2일·당일치기 2026 — 모스크 10디르함·루브르 70·버스 25 | 트립픽",
        "dek": "2026년 9월부터 그랜드 모스크가 유료(10디르함)가 됐고 아바야 대여도 없어졌습니다. 루브르 70디르함, E101 버스 25디르함으로 당일치기와 1박2일을 비교했습니다.",
        "desc": "아부다비 당일치기·1박2일 총정리. 그랜드 모스크 10디르함, 루브르 70디르함, 카스르 알 와탄 65디르함, E101 버스 25디르함, 페라리 월드 345디르함, 아바야 대여 중단과 2인 경비까지 2026-12-10 확인.",
        "keywords": "아부다비 여행, 아부다비 당일치기, 셰이크 자이드 그랜드 모스크 입장료, 루브르 아부다비 입장료, 카스르 알 와탄, 두바이 아부다비 버스, E101 버스, 페라리 월드 입장권, 아부다비 복장",
        "image": "images/v108/abu-dhabi-1n2d-daytrip-louvre-guide.jpg",
        "ogImage": "images/og/v108-abudhabi-og.jpg",
        "imageAlt": "셰이크 자이드 그랜드 모스크",
        "imageCredit": "사진: Guilhem Vellut from Annecy, France / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-waterproof-sinji"],
        "related": ["dubai-stopover-3n4d-guide", "airport-arrival-city-transfer-guide",
                    "overseas-card-payment-exchange-rate-guide", "travel-card-fees-comparison",
                    "jet-lag-adjustment-3day-plan-guide", "overseas-trip-budget-tiers-guide"],
        "ctaTitle": "모스크·루브르 시간 먼저",
        "ctaText": "모스크 09시, 루브르 11시30분으로 시간을 고정하면 하루에 세 곳이 들어갑니다.",
        "fxNote": "2026-12-10 확인 · 모스크센터(szgmc.gov.ae)·루브르 아부다비·RTA·아부다비 모빌리티 안내 기준 · 1디르함 = 359.20원",
        "faq": [
            ["그랜드 모스크 입장료는 얼마인가요?",
             "2026년 9월부터 관광객 10디르함(약 3,600원)입니다. 에미리츠 ID 소지자 5디르함, 여행사 경유 8디르함이고, 예배자와 60세 이상은 무료입니다. 무료 문화 가이드투어(30~45분)는 그대로 운영됩니다."],
            ["아바야를 빌릴 수 있나요?",
             "2026년부터 무료 대여를 하지 않습니다. 옷이 규정에 맞지 않으면 수크 알 자미에서 45디르함에 사야 합니다. 여성은 발목까지 덮는 헐렁한 옷과 머리 가림이 필요하고, 남성은 발목 길이 바지와 소매 있는 셔츠를 입어야 합니다."],
            ["두바이에서 버스로 얼마나 걸리나요?",
             "E101(이븐 바투타)은 1시간 45분, E100(알 구바이바)은 2시간~2시간 10분이고 요금은 25디르함입니다. 첫차는 04:30 전후, 막차는 00:45~02:00이라 당일치기가 가능합니다."],
            ["루브르 아부다비는 월요일에 쉬나요?",
             "2026년 12월 현재 공식 안내에는 휴관일이 없습니다. 갤러리는 월~목 10:00~18:30, 금~일 10:00~20:30이고, 돔과 카페는 자정까지 엽니다. 성인 70디르함, 18세 미만은 무료입니다."],
            ["페라리 월드를 넣으려면 일정이 어떻게 되나요?",
             "당일치기에는 넣기 어렵습니다. 1박2일로 늘려 둘째 날 오전에 야스섬을 넣는 구성이 현실적이고, 1일권 345디르함(7일 전 결제 시 10% 할인)입니다. 2인 기준 파크 입장만 24만 8,000원이 붙습니다."],
        ],
    },
    {
        "slug": "slovenia-ljubljana-bled-postojna-2n3d-guide",
        "category": "유럽·장거리",
        "navTitle": "슬로베니아 2박3일 — 블레드 19·동굴 34.90유로",
        "h1": "슬로베니아 2박3일, <em>류블랴나 거점</em>이면 이렇게 됩니다",
        "seoTitle": "슬로베니아 2박3일 2026 — 류블랴나·블레드성 19유로·포스토이나 34.90 | 트립픽",
        "dek": "블레드성 19유로, 플레트나 보트 20유로, 포스토이나 동굴 34.90유로. 류블랴나를 거점으로 2박3일에 담는 동선과 겨울에 닫히는 곳을 정리했습니다.",
        "desc": "슬로베니아 2박3일 정리. 류블랴나성 15유로, 블레드성 19유로, 플레트나 보트 20유로, 포스토이나 동굴 34.90유로, 류블랴나–블레드 버스 7~10유로, 2인 현지 경비 71만 원까지 2026-12-10 확인.",
        "keywords": "슬로베니아 여행, 류블랴나 2박3일, 블레드 호수, 블레드성 입장료, 플레트나 보트, 포스토이나 동굴 입장료, 빈트가르 협곡, 프레드야마 성, 류블랴나 카드",
        "image": "images/v108/slovenia-ljubljana-bled-postojna-2n3d-guide.jpg",
        "ogImage": "images/og/v108-slovenia-og.jpg",
        "imageAlt": "블레드 호수와 섬",
        "imageCredit": "사진: Petar Milošević / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-compress-urbantrip", "cp-luggagescale-homeplanet"],
        "related": ["prague-3n4d-course-budget-guide", "vienna-3n4d-course-budget-guide",
                    "eastern-europe-prague-vienna-budapest", "munich-neuschwanstein-salzburg-course",
                    "europe-train-eurail-vs-point", "europe-ees-etias-guide"],
        "ctaTitle": "블레드·동굴은 하루씩",
        "ctaText": "블레드와 포스토이나는 반대 방향이라 같은 날 묶으면 이동만 3시간입니다.",
        "fxNote": "2026-12-10 확인 · 블레드성·포스토이나 동굴·류블랴나성·류블랴나 관광청·SŽ 안내 기준 · 1유로 = 1,436.78원",
        "faq": [
            ["빈트가르 협곡은 겨울에 갈 수 있나요?",
             "빈트가르는 4월~10월에만 운영합니다. 12월에는 입구가 닫혀 있어 갈 수 없고, 대신 블레드 호수 둘레길(약 6km)이나 성 전망대로 일정을 바꿔야 합니다. 성수기에는 온라인 시간 지정이 필수입니다."],
            ["블레드 호수 섬에는 어떻게 가나요?",
             "플레트나 보트 왕복이 성인 20유로(4~12세 10유로), 현금 결제입니다. 20분 걸려 건너가 섬에서 약 40분 머물고 같은 배로 돌아옵니다. 전기 보트는 16유로, 섬 성당 입장은 별도 12유로입니다."],
            ["포스토이나 동굴은 얼마이고 어떻게 가나요?",
             "공식 티켓숍 기준 성인 34.90유로(90분 투어)입니다. 류블랴나에서 버스 45~50분·5~6유로로 동굴 입구에 바로 서고, 기차는 1시간 12분·5.80유로에 역에서 도보 25분 또는 무료 셔틀입니다. 겨울에는 투어가 하루 2~3회뿐입니다."],
            ["류블랴나 카드가 이득인가요?",
             "24시간 41유로, 48시간 49유로, 72시간 54유로입니다. 성(19유로)·시내버스 무제한·시티투어를 합치면 72시간 카드가 비슷해지고, 명소를 3곳 이상 들어가면 이득입니다. 블레드·포스토이나처럼 시외로 나가는 날은 적용되지 않습니다."],
            ["2인 2박3일 현지 경비는 얼마인가요?",
             "입장료·교통·식비를 합쳐 2인 71만 원 안팎입니다. 동굴(2인 6만 9,800유로 상당 10만 원)과 블레드성(2인 5만 4,600원)이 큰 항목이고, 빈트가르가 닫히는 겨울에는 그 값이 빠집니다."],
        ],
    },
]

BACK = {
    "eastern-europe-prague-vienna-budapest": [
        "prague-3n4d-course-budget-guide", "vienna-3n4d-course-budget-guide",
        "budapest-3n4d-course-nightview-guide", "slovenia-ljubljana-bled-postojna-2n3d-guide"],
    "europe-train-eurail-vs-point": [
        "prague-3n4d-course-budget-guide", "vienna-3n4d-course-budget-guide",
        "slovenia-ljubljana-bled-postojna-2n3d-guide"],
    "munich-neuschwanstein-salzburg-course": [
        "vienna-3n4d-course-budget-guide", "slovenia-ljubljana-bled-postojna-2n3d-guide"],
    "tourist-tax-accommodation-fee-guide": [
        "vienna-3n4d-course-budget-guide", "budapest-3n4d-course-nightview-guide"],
    "europe-pickpocket-tax-refund-guide": ["prague-3n4d-course-budget-guide"],
    "europe-shopping-tax-refund": ["budapest-3n4d-course-nightview-guide"],
    "europe-night-train-ryanair-guide": ["budapest-3n4d-course-nightview-guide"],
    "dubai-stopover-3n4d-guide": ["abu-dhabi-1n2d-daytrip-louvre-guide"],
    "airport-arrival-city-transfer-guide": ["abu-dhabi-1n2d-daytrip-louvre-guide"],
    "jet-lag-adjustment-3day-plan-guide": ["abu-dhabi-1n2d-daytrip-louvre-guide"],
    "overseas-trip-budget-tiers-guide": [
        "abu-dhabi-1n2d-daytrip-louvre-guide", "slovenia-ljubljana-bled-postojna-2n3d-guide"],
    "europe-ees-etias-guide": ["slovenia-ljubljana-bled-postojna-2n3d-guide"],
    "travel-card-fees-comparison": ["abu-dhabi-1n2d-daytrip-louvre-guide",
                                    "prague-3n4d-course-budget-guide"],
    "overseas-card-payment-exchange-rate-guide": ["abu-dhabi-1n2d-daytrip-louvre-guide"],
    "europe-switzerland-italy-rail-luggage-guide": [
        "vienna-3n4d-course-budget-guide", "slovenia-ljubljana-bled-postojna-2n3d-guide"],
    "italy-rome-florence-venice": ["vienna-3n4d-course-budget-guide"],
    "hotel-booking-timing-refund-tips": ["vienna-3n4d-course-budget-guide",
                                         "budapest-3n4d-course-nightview-guide"],
    "travel-adapter-voltage-world-guide": ["abu-dhabi-1n2d-daytrip-louvre-guide"],
    "winter-december-best6": ["budapest-3n4d-course-nightview-guide",
                              "vienna-3n4d-course-budget-guide"],
    "passport-six-month-validity-country-guide": [
        "abu-dhabi-1n2d-daytrip-louvre-guide", "slovenia-ljubljana-bled-postojna-2n3d-guide"],
    "entry-immigration-guide": ["abu-dhabi-1n2d-daytrip-louvre-guide"],
}

TAIL = {"europe-ees-etias-guide": "slovenia-ljubljana-bled-postojna-2n3d-guide"}

EXTRA = {
    "prague-3n4d-course-budget-guide": {"hub": None, "regions": ["eu"], "tags": ["코스", "경비"], "stayRegions": []},
    "vienna-3n4d-course-budget-guide": {"hub": None, "regions": ["eu"], "tags": ["코스", "궁전"], "stayRegions": []},
    "budapest-3n4d-course-nightview-guide": {"hub": None, "regions": ["eu"], "tags": ["야경", "온천"], "stayRegions": []},
    "abu-dhabi-1n2d-daytrip-louvre-guide": {"hub": None, "regions": ["me"], "tags": ["당일치기", "중동"], "stayRegions": []},
    "slovenia-ljubljana-bled-postojna-2n3d-guide": {"hub": None, "regions": ["eu"], "tags": ["호수", "동굴"], "stayRegions": []},
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v108pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v108pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        rec = dict(item)
        rec["published"] = DATE
        rec["updated"] = DATE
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
    for src, tail in TAIL.items():
        for x in g["guides"]:
            if x["slug"] == src and tail in (x.get("related") or []):
                x["related"].remove(tail)
                x["related"].append(tail)
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v108pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v108pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    by = {x["slug"]: x for x in g["guides"]}
    for item in NEW:
        s = item["slug"]
        back = [r for r in by[s]["related"] if s in (by[r].get("related") or [])]
        print(f"  · {s} | related {len(by[s]['related'])} · 양방향 {len(back)} · faq {len(item['faq'])}"
              f" · desc {len(item['desc'])}자 · title {len(item['seoTitle'])}자")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
