#!/usr/bin/env python3
"""v125: 신규 가이드 5편(509→514)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v125_guides.py

주제 선정 근거(기존 509편 전수 대조 — 전용 글 0건):
  · 필리핀 마닐라·따가이따이 3박4일 — 전용 글 0건(세부·보라카이·보홀·팔라완 글에서 언급만)
  · 튀르키예 안탈리아·페티예 4박5일 — 전용 글 0건(이스탄불·카파도키아·파묵칼레 글만)
  · 그리스 크레타·로도스 5박7일 — 전용 글 0건(아테네·산토리니 글만)
  · 포르투갈 알가르브 4박5일 — 전용 글 0건(리스본·포르투·마데이라 글만)
  · 이탈리아 시칠리아 4박5일 — 전용 글 0건(로마·나폴리·밀라노·베네치아 글만)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-24"

NEW = [
    {
        "slug": "manila-tagaytay-3n4d-guide",
        "category": "동남아",
        "navTitle": "필리핀 마닐라·따가이따이 3박4일 — 포르트 ₱75·스카이랜치 ₱150",
        "h1": "필리핀 마닐라·따가이따이 3박4일, <em>인트라무로스</em>와 따알 화산",
        "seoTitle": "마닐라·따가이따이 3박4일 — 포르트 ₱75·Grab ₱300~500 | 트립픽",
        "dek": "인천에서 4시간 15분이면 닿는 마닐라. 인트라무로스 성곽도시 2박과 따알 화산이 내려다보이는 따가이따이 1박을 3박4일에 묶는 코스입니다. 2026-12-24 공식 요금 기준으로 교통·입장료·2인 경비를 계산했습니다.",
        "desc": "필리핀 마닐라·따가이따이 3박4일 정리. 무비자 30일·eTravel 무료, Grab ₱300~500, 포르트 산티아고 ₱75, 국립박물관 무료, 스카이랜치 12월 ₱150, 따알 전망, 2인 경비 130만 원까지 계산했습니다.",
        "keywords": "마닐라 여행, 따가이따이 여행, 필리핀 3박4일, 인트라무로스, 포르트 산티아고, 카사 마닐라, 국립박물관 무료, 따알 화산, 따가이따이 스카이랜치, 피플스파크, eTravel, 필리핀 무비자, NAIA 공항택시, 쿠폰택시, 마카티 숙소, 마닐라 경비",
        "image": "images/v125/manila-tagaytay-3n4d-guide.jpg",
        "ogImage": "images/og/v125-manila-og.jpg",
        "imageAlt": "따가이따이 능선에서 바라본 따알 호수와 화산",
        "imageCredit": "사진: Ralff Nestor Nacor / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "cebu-3n4d-course", "boracay-3n4d-course-budget",
            "palawan-el-nido-coron-course", "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
            "sea-grab-taxi-scam-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "마닐라 항공·숙소",
        "ctaText": "인천→마닐라 직항은 매일 11편으로 4시간 15~30분입니다. 날짜를 정한 뒤 항공과 마카티·BGC 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-24 확인 · 필리핀 이민국·eTravel·NNIC·LTFRB·LRTA·MRT-3·인트라무로스청·국립박물관·따가이따이시·PAGASA·KAYAK · 1페소 = 20.83원",
        "faq": [
            ["필리핀은 무비자인가요? eTravel은 어떻게 하나요?",
             "한국 일반여권은 관광 목적 30일 무비자이고 현지에서 29일 연장할 수 있습니다. 출발 72시간 안에 etravel.gov.ph에서 무료로 등록해 QR을 받아야 하며, 수수료를 요구하는 사이트는 사칭입니다. 여권은 출국일 기준 6개월 이상 남아야 합니다."],
            ["공항에서 마카티·인트라무로스까지 얼마인가요?",
             "Grab이 마카티 ₱300~500, BGC ₱300~600, 인트라무로스 ₱300~550이고 25~60분 걸립니다. 도착층 쿠폰택시는 마카티 ₱330, 인트라무로스 ₱530, 비논도 ₱610이고, 노란 공항택시는 미터로 ₱450~700입니다."],
            ["인트라무로스와 국립박물관 입장료는요?",
             "인트라무로스 성벽 구역은 무료이고 포르트 산티아고·카사 마닐라·발루아르테가 각 ₱75, 무세오 데 인트라무로스와 산 아구스틴 박물관이 ₱200입니다. 국립박물관 단지(미술관·인류학관·자연사관)는 무료이며 매일 09:00~18:00입니다."],
            ["따가이따이는 어떻게 가고 뭐가 있나요?",
             "부엔디아 DLTB 버스가 ₱110~170에 약 2시간, PITX에서도 탈 수 있습니다. 피플스파크 ₱50, 피크닉 그로브 ₱75, 스카이랜치 ₱150(12월·주말·연휴)이고 스카이 아이 관람차는 ₱200입니다."],
            ["따알 화산 트레킹·보트 투어는 지금도 있나요?",
             "없습니다. PHIVOLCS가 2026년 11월 16일 기준 경보 1단계를 유지하며 화산섬 출입과 호수 보트 운항을 금지하고 있습니다. 지금은 따가이따이 능선 전망대에서 보는 것만 가능합니다."],
        ],
    },
    {
        "slug": "turkey-antalya-fethiye-4n5d-guide",
        "category": "유럽·장거리",
        "navTitle": "튀르키예 안탈리아·페티예 4박5일 — 페르게 €11·바바다 케이블카 ₺890",
        "h1": "튀르키예 안탈리아·페티예 4박5일, <em>카레이치</em>와 올뤼데니즈",
        "seoTitle": "안탈리아·페티예 4박5일 — 페르게 €11·올뤼데니즈 ₺150 | 트립픽",
        "dek": "겨울에도 낮 17℃인 튀르키예 지중해 리비에라. 안탈리아 카레이치 2박과 페티예·올뤼데니즈 2박으로 로마 유적과 석호·패러글라이딩을 4박5일에 담는 코스입니다.",
        "desc": "튀르키예 안탈리아·페티예 4박5일 정리. 무비자 90일, AntRay 트램 ₺42, 페르게 €11·아스펜도스 €15, 올뤼데니즈 자연공원 ₺150, 바바다 케이블카 ₺890, 2인 경비 286만 원까지 계산했습니다.",
        "keywords": "안탈리아 여행, 페티예 여행, 올뤼데니즈, 튀르키예 4박5일, 카레이치, 하드리아누스 문, 페르게 입장료, 아스펜도스, 안탈리아 트램, Antalyakart, 안탈리아→페티예 버스, 바바다 케이블카, 올뤼데니즈 패러글라이딩, 나비 계곡, 튀르키예 무비자, 안탈리아 경비",
        "image": "images/v125/turkey-antalya-fethiye-4n5d-guide.jpg",
        "ogImage": "images/og/v125-antalya-og.jpg",
        "imageAlt": "페티예 올뤼데니즈의 청록빛 석호와 해변",
        "imageCredit": "사진: Hsuparneeuq / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "turkey-istanbul-cappadocia-guide", "turkey-pamukkale-ephesus-izmir-guide",
            "greece-crete-rhodes-5n7d-guide", "georgia-tbilisi-kazbegi-4n5d-guide",
            "europe-ees-etias-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "안탈리아 항공·숙소",
        "ctaText": "인천→안탈리아는 이스탄불 경유가 기본으로 14시간 53분입니다. 날짜를 정한 뒤 항공과 카레이치·올뤼데니즈 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-24 확인 · 튀르키예 외교부·문화관광부 muze.gov.tr·Antalyakart·Batı Antalya·Pamukkale·Numbeo·KAYAK · 1리라 = 26.00원 · 1유로 = 1,428.57원",
        "faq": [
            ["튀르키예는 무비자인가요?",
             "한국 일반여권은 180일 중 90일 무비자입니다. 여권은 체류기간에 60일을 더한 기간(90일 체류 시 150일) 이상 남아야 하고, 6개월 이상 남은 여권을 권장합니다. 왕복 항공권과 숙소 주소를 요구받을 수 있습니다."],
            ["안탈리아 공항에서 시내는 어떻게 가나요?",
             "AntRay T1A 트램이 공항에서 이스메트파샤(카레이치 입구)까지 31~33분에 갑니다. Antalyakart 기준 ₺42, 해외 은련카드 ₺50이고, 카드값은 ₺100이며 1시간 내 환승 1회가 무료입니다. 막차는 00:05입니다."],
            ["안탈리아 고고학박물관은 열었나요?",
             "아니요. 2025년 9월 옛 건물이 철거돼 2026년 12월 현재 휴관 중이고 재개장일이 잡히지 않았습니다. 대신 무료인 카레이치·하드리아누스 문·민족지 박물관과 유료인 카레이치 박물관(₺80)을 보고, 로마 유적은 페르게 €11·아스펜도스 €15로 가세요."],
            ["안탈리아에서 페티예·올뤼데니즈로 어떻게 가나요?",
             "안탈리아 오토가르에서 페티예 직행버스가 ₺490~500에 3시간~3시간 30분 운행합니다. 해안 경유(카슈·칼칸)는 5시간 30분~6시간이 걸립니다. 페티예 오토가르에서 올뤼데니즈까지는 돌무시로 25~35분입니다."],
            ["올뤼데니즈 석호와 바바다 케이블카 요금은?",
             "올뤼데니즈 자연공원(석호) 입장료가 1인 ₺150(차량 ₺750)이고 벨제크즈 공용 해변은 무료입니다. 바바다 케이블카는 왕복 ₺890(겨울 ₺700), 패러글라이딩 탠덤은 ₺5,000~7,000입니다. 강풍 시 케이블카·패러글라이딩이 취소됩니다."],
        ],
    },
    {
        "slug": "greece-crete-rhodes-5n7d-guide",
        "category": "유럽·장거리",
        "navTitle": "그리스 크레타·로도스 5박7일 — 크노소스 €20·린도스 €20·페리 €21~",
        "h1": "그리스 크레타·로도스 5박7일, <em>크노소스</em>와 기사단의 섬",
        "seoTitle": "크레타·로도스 5박7일 — 크노소스 €20·페리 €21~ | 트립픽",
        "dek": "12월에도 낮 17℃인 에게해. 크레타 3박으로 크노소스와 헤라클리온 고고학박물관을, 로도스 2박으로 기사단 궁전과 린도스를 보는 5박7일 코스입니다.",
        "desc": "그리스 크레타·로도스 5박7일 정리. 쉥겐 90일, 크노소스·헤라클리온 박물관·기사단 궁전·린도스 각 €20, 헤라클리온 공항버스 €1.30, 페리 €21~26.50, 발로스 €40, 2인 경비 381만 원까지 계산했습니다.",
        "keywords": "크레타 여행, 로도스 여행, 그리스 섬 5박7일, 크노소스 입장료, 헤라클리온 고고학박물관, 헤라클리온 공항버스, 발로스 크루즈, 엘라포니시, 로도스 기사단 궁전, 린도스 아크로폴리스, 로도스 페리, 시미 섬, 그리스 무비자, EES, 크레타 경비",
        "image": "images/v125/greece-crete-rhodes-5n7d-guide.jpg",
        "ogImage": "images/og/v125-crete-og.jpg",
        "imageAlt": "로도스 린도스 아크로폴리스와 에게해",
        "imageCredit": "사진: Manfred Werner (Tsui) / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "athens-santorini-5n7d-guide", "albania-tirana-berat-saranda-ksamil-4n5d-guide",
            "turkey-antalya-fethiye-4n5d-guide", "malta-valletta-gozo-blue-lagoon-3n4d-guide",
            "europe-ees-etias-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "크레타·로도스 항공·숙소",
        "ctaText": "인천에서 그리스 섬 직항은 없어 아테네·헬싱키·이스탄불에서 갈아탑니다. 날짜를 정한 뒤 항공과 헤라클리온·로도스 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-24 확인 · EU 집행위·그리스 문화부 hh.gr·헤라클리온 고고학박물관·RODA·KTEL·Ferryhopper·WMO·KAYAK · 1유로 = 1,428.57원",
        "faq": [
            ["그리스는 무비자인가요? EES·ETIAS는?",
             "한국 일반여권은 쉥겐 90/180일 무비자입니다. 2026년 4월 10일부터 EES가 전면 시행 중이라 첫 입국 때 지문 4개와 얼굴을 등록합니다. ETIAS는 2026년 12월 현재 아직 운영 전이라 신청할 수 없습니다."],
            ["크노소스와 헤라클리온 박물관 요금은요?",
             "각각 성인 €20(할인 €10·€12)이고 통합권은 없습니다. 크노소스는 시간지정 입장, 겨울 08:30~17:30입니다. 18세 이하와 EU 25세 이하는 무료이며, 11~3월 첫째·셋째 일요일은 무료입니다."],
            ["헤라클리온에서 로도스로 어떻게 가나요?",
             "블루스타 페리가 주 2~4회, 10~13시간에 €21~26.50입니다. 직항 항공은 없고 아테네 경유만 있어 12월에는 페리 날짜를 먼저 정하고 숙소를 잡는 편이 안전합니다."],
            ["로도스 공항과 린도스 버스는요?",
             "RODA 공항버스가 시내까지 30~40분에 €2~3이고 택시는 €18~29입니다. 린도스행 KTEL 버스는 €6.00에 약 1시간 5분이며 겨울 평일 6회, 마지막이 14:35입니다."],
            ["12월에 사마리아 협곡·나비 계곡을 갈 수 있나요?",
             "아니요. 사마리아 협곡은 보통 10월 중~4월 중 닫히고 로도스 나비 계곡도 11월~봄 폐쇄입니다. 대신 크노소스·박물관·기사단 궁전·린도스 같은 유적과 구시가지가 연중 열립니다."],
        ],
    },
    {
        "slug": "portugal-algarve-faro-lagos-4n5d-guide",
        "category": "유럽·장거리",
        "navTitle": "포르투갈 알가르브 4박5일 — 파루→라고스 €8.30·폰타 보트 €19~",
        "h1": "포르투갈 알가르브 4박5일, <em>폰타 다 피에다드</em>와 베나길",
        "seoTitle": "알가르브 4박5일 — 파루→라고스 €8.30·사그레스 €10 | 트립픽",
        "dek": "12월에도 낮 17℃, 비 오는 날이 7일뿐인 포르투갈 남부. 파루 1박과 라고스 3박으로 절벽 해안·베나길 동굴·사그레스 곶을 돌고, 성수기 반값 숙소를 잡는 코스입니다.",
        "desc": "포르투갈 알가르브 4박5일 정리. 쉥겐 90일, 파루 공항버스 €2.85, 파루→라고스 기차 €8.30, 폰타 다 피에다드 보트 €19~25, 사그레스 요새 €10, A22 무료, 2인 경비 329만 원까지 계산했습니다.",
        "keywords": "알가르브 여행, 포르투갈 남부 4박5일, 파루 여행, 라고스 여행, 폰타 다 피에다드, 베나길 동굴, 프라이아 다 마리냐, 사그레스 요새, 상 비센트 곶, 실베스 성, 파루 공항버스, 파루→라고스 기차, 알가르브 렌터카, A22 무료, 포르투갈 12월, 알가르브 경비",
        "image": "images/v125/portugal-algarve-faro-lagos-4n5d-guide.jpg",
        "ogImage": "images/og/v125-algarve-og.jpg",
        "imageAlt": "알가르브 프라이아 다 마리냐의 절벽과 아치",
        "imageCredit": "사진: Tobi 87 / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "lisbon-porto-4n5d-course", "madeira-funchal-pico-arieiro-4n5d-guide",
            "spain-andalusia-seville-granada", "morocco-marrakech-fes-sahara-6n8d-guide",
            "europe-ees-etias-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "파루·알가르브 항공·숙소",
        "ctaText": "인천→파루는 직항이 없어 암스테르담·취리히·로마·리스본에서 갈아탑니다. 날짜를 정한 뒤 항공과 라고스 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-24 확인 · EU 집행위·포르투갈 CP·파루 공항·라고스시·실베스시·사그레스·IMO·Bed&Market·WMO·KAYAK · 1유로 = 1,428.57원",
        "faq": [
            ["포르투갈은 무비자인가요?",
             "한국 일반여권은 쉥겐 90/180일 무비자입니다. 2026년 4월 10일부터 EES가 전면 시행 중이고 ETIAS는 아직 운영 전입니다. 여권은 출국일 기준 3개월 이상 남아야 합니다."],
            ["파루 공항에서 라고스·알부페이라로 어떻게 가나요?",
             "공항에 기차역은 없습니다. 14·16번 버스로 파루 시내 기차역까지 20분(€2.85) 간 뒤 파루→라고스 기차 €8.30(1시간 17~37분)을 타는 것이 쌉니다. 택시는 알부페이라 €55~70, 라고스 €85~105입니다."],
            ["폰타 다 피에다드와 베나길 동굴 투어 요금은요?",
             "폰타 다 피에다드 그로토 보트가 €19~25(1~1시간 15분), 카약 €35~40입니다. 베나길은 2024년 8월 13일부터 배에서 내리거나 수영하는 것이 금지되어 모터보트는 내부 2분, 가이드 카약은 8분만 허용됩니다."],
            ["사그레스 요새와 실베스 성 입장료는요?",
             "사그레스 요새는 €10(09:30~17:30, 12/25·1/1·1/22 휴관), 실베스 성은 €2.80(박물관 포함 €3.90)입니다. 상 비센트 곶 등대와 폰타 다 피에다드 전망은 무료입니다."],
            ["12월 알가르브 날씨와 비용은요?",
             "파루 기준 낮 17.1℃·밤 9.7℃, 비 오는 날 7일, 바다 18~19℃로 걷기 좋은 겨울입니다. 대신 12월 19일~1월 6일 성탄 연휴에는 라고스 숙박 중간값이 €200~310까지 오르니 12월 초·중순이나 1월 중순을 노리세요."],
        ],
    },
    {
        "slug": "italy-sicily-palermo-catania-taormina-4n5d-guide",
        "category": "유럽·장거리",
        "navTitle": "이탈리아 시칠리아 4박5일 — 에트나 Tour 3000 €82·타오르미나 €14",
        "h1": "이탈리아 시칠리아 4박5일, <em>팔레르모</em>와 에트나",
        "seoTitle": "시칠리아 4박5일 — 에트나 €82·타오르미나 €14·Alibus €4 | 트립픽",
        "dek": "팔레르모 2박과 카타니아·타오르미나 2박으로 아랍-노르만 유산, 타오르미나 그리스 극장, 에트나 화산을 4박5일에 담는 코스입니다. 2026-12-24 공식 요금 기준입니다.",
        "desc": "이탈리아 시칠리아 4박5일 정리. 쉥겐 90일, 카타니아 Alibus €4, 팔레르모↔카타니아 기차 €17.20, 타오르미나 극장 €14, 에트나 Tour 3000 €82, 신전의 계곡 €14, 2인 경비 361만 원까지 계산했습니다.",
        "keywords": "시칠리아 여행, 팔레르모 여행, 카타니아 여행, 타오르미나, 에트나 화산, 시칠리아 4박5일, 노르만 왕궁, 카펠라 팔라티나, 몬레알레, 타오르미나 고대 극장, 에트나 케이블카, 에트나 Tour 3000, 신전의 계곡, 시라쿠사, 카타니아 공항버스, 팔레르모 공항버스, 시칠리아 경비",
        "image": "images/v125/italy-sicily-palermo-catania-taormina-4n5d-guide.jpg",
        "ogImage": "images/og/v125-sicily-og.jpg",
        "imageAlt": "타오르미나 그리스 극장과 에트나 화산",
        "imageCredit": "사진: Nicolas Chadeville / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "italy-rome-florence-venice", "naples-amalfi-positano-capri-4n5d-guide",
            "rome-south-italy-daytrip-guide", "malta-valletta-gozo-blue-lagoon-3n4d-guide",
            "europe-ees-etias-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "시칠리아 항공·숙소",
        "ctaText": "인천→카타니아·팔레르모는 직항이 없어 이스탄불·로마·취리히·암스테르담에서 갈아탑니다. 날짜를 정한 뒤 항공과 팔레르모·카타니아 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-24 확인 · EU 집행위·이탈리아 문화부·시칠리아 관광청·Funivia dell'Etna·AMTS·Prestia e Comandè·Etna Trasporti·Interbus·Trenitalia·WMO·KAYAK · 1유로 = 1,428.57원",
        "faq": [
            ["시칠리아는 무비자인가요?",
             "이탈리아(쉥겐) 90/180일 무비자입니다. 2026년 4월 10일부터 EES가 시행 중이고 ETIAS는 아직 운영 전입니다. 여권은 출국일 기준 3개월 이상 남아야 합니다."],
            ["카타니아·팔레르모 공항에서 시내로 어떻게 가나요?",
             "카타니아는 Alibus(AMTS)가 €4에 15~25분, 90분 내 시내버스 무료 환승을 줍니다. 팔레르모는 Prestia e Comandè 버스가 €6.50(온라인 €6)에 50분, 30분 간격입니다. 팔레르모 공항 기차는 €6.80입니다."],
            ["팔레르모와 카타니아는 어떻게 오가나요?",
             "기차가 2시간 57분에 €17.20이고, SAIS 버스는 €14입니다. 카타니아 공항·시내에서 타오르미나로는 Etna Trasporti(ET07)·Interbus(IN14) 버스가 €7에 85~90분 운행합니다."],
            ["에트나 화산 투어는 얼마고 어떻게 가나요?",
             "케이블카 왕복은 €54, 케이블카+4x4+가이드인 Tour 3000은 €82입니다. 대중교통은 AST 버스가 카타니아에서 08:15 출발·16:30 귀환, 왕복 €6.60입니다. 강풍·적설 시 운휴하니 전날 확인하세요."],
            ["타오르미나 극장과 팔레르모 왕궁 입장료는요?",
             "타오르미나 고대 극장은 €14, 노르만 왕궁·카펠라 팔라티나는 €19입니다. 왕궁은 화·수요일이 닫혀 카펠라 팔라티나만 €10으로 열리니 요일을 확인하세요. 신전의 계곡은 €14입니다."],
        ],
    },
]

EXTRA = {
    "manila-tagaytay-3n4d-guide": {
        "hub": None, "regions": ["ph"], "tags": ["일정", "가성비"], "stayRegions": [],
        "takeaway": "필리핀은 30일 무비자에 eTravel(무료) 72시간 전 등록이고, Grab 마카티 ₱300~500·쿠폰택시 ₱330·포르트 산티아고 ₱75·국립박물관 무료·스카이랜치 ₱150(12월)이 기준입니다. 따알 화산섬은 경보 1단계로 출입 금지입니다.",
        "facts": [["포르트 산티아고", "₱75 · 1,562원"], ["스카이랜치 12월", "₱150 · 3,124원"], ["따가이따이 버스", "₱121 · 2,520원"]],
    },
    "turkey-antalya-fethiye-4n5d-guide": {
        "hub": None, "regions": ["long"], "tags": ["해변", "자연"], "stayRegions": [],
        "takeaway": "튀르키예는 180일 중 90일 무비자(여권 150일 이상)이고, AntRay 트램 ₺42, 페르게 €11·아스펜도스 €15, 안탈리아→페티예 버스 ₺490~500, 올뤼데니즈 자연공원 ₺150, 바바다 케이블카 ₺890이 기준입니다. 안탈리아 고고학박물관은 휴관 중입니다.",
        "facts": [["페르게", "€11 · 15,714원"], ["바바다 케이블카", "₺890 · 23,140원"], ["안탈리아→페티예 버스", "₺490~500 · 12,740~13,000원"]],
    },
    "greece-crete-rhodes-5n7d-guide": {
        "hub": None, "regions": ["eu"], "tags": ["고대유적", "섬"], "stayRegions": [],
        "takeaway": "그리스는 쉥겐 90일 무비자이고, 크노소스·헤라클리온 박물관·기사단 궁전·린도스가 각 €20(통합권 없음), 헤라클리온 공항버스 €1.30, 로도스 공항버스 €2~3, 린도스 버스 €6.00, 헤라클리온→로도스 페리 €21~26.50이 기준입니다.",
        "facts": [["크노소스", "€20 · 28,571원"], ["기사단 궁전", "€20 · 28,571원"], ["헤라클리온→로도스 페리", "€21~26.50"]],
    },
    "portugal-algarve-faro-lagos-4n5d-guide": {
        "hub": None, "regions": ["long"], "tags": ["해변", "자연"], "stayRegions": [],
        "takeaway": "포르투갈은 쉥겐 90일 무비자이고, 파루 공항버스 €2.85, 파루→라고스 기차 €8.30, 폰타 다 피에다드 보트 €19~25, 사그레스 요새 €10, 실베스 성 €2.80이 기준입니다. 베나길 동굴은 배에서 내리는 것이 금지입니다.",
        "facts": [["파루→라고스 기차", "€8.30 · 11,857원"], ["폰타 다 피에다드 보트", "€19~25 · 27,143~35,714원"], ["사그레스 요새", "€10 · 14,286원"]],
    },
    "italy-sicily-palermo-catania-taormina-4n5d-guide": {
        "hub": None, "regions": ["long"], "tags": ["고대유적", "자연"], "stayRegions": [],
        "takeaway": "시칠리아는 쉥겐 90일 무비자이고, 카타니아 Alibus €4, 팔레르모 공항버스 €6.50, 팔레르모↔카타니아 기차 €17.20, 타오르미나 극장 €14, 에트나 Tour 3000 €82·케이블카 €54, 신전의 계곡 €14가 기준입니다.",
        "facts": [["에트나 Tour 3000", "€82 · 117,143원"], ["타오르미나 극장", "€14 · 20,000원"], ["팔레르모↔카타니아 기차", "€17.20 · 24,571원"]],
    },
}

MN = "manila-tagaytay-3n4d-guide"
AN = "turkey-antalya-fethiye-4n5d-guide"
CR = "greece-crete-rhodes-5n7d-guide"
AL = "portugal-algarve-faro-lagos-4n5d-guide"
SI = "italy-sicily-palermo-catania-taormina-4n5d-guide"

BACK = {
    "cebu-3n4d-course": [MN],
    "boracay-3n4d-course-budget": [MN],
    "palawan-el-nido-coron-course": [MN],
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide": [MN],
    "sea-grab-taxi-scam-guide": [MN],
    "travel-insurance-guide": [MN, AN, CR, AL, SI],
    "turkey-istanbul-cappadocia-guide": [AN],
    "turkey-pamukkale-ephesus-izmir-guide": [AN],
    "georgia-tbilisi-kazbegi-4n5d-guide": [AN],
    "europe-ees-etias-guide": [AN, CR, AL, SI],
    "athens-santorini-5n7d-guide": [CR],
    "albania-tirana-berat-saranda-ksamil-4n5d-guide": [CR],
    "malta-valletta-gozo-blue-lagoon-3n4d-guide": [CR, SI],
    "lisbon-porto-4n5d-course": [AL],
    "madeira-funchal-pico-arieiro-4n5d-guide": [AL],
    "spain-andalusia-seville-granada": [AL],
    "morocco-marrakech-fes-sahara-6n8d-guide": [AL],
    "italy-rome-florence-venice": [SI],
    "naples-amalfi-positano-capri-4n5d-guide": [SI],
    "rome-south-italy-daytrip-guide": [SI],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v125pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v125pre")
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
    # v122·v124 신규는 이전 verify 가 related 정확히 6편을 기대하므로 역링크로 7편이 되면 뒤에서 자른다
    TRIM6 = {"naples-amalfi-positano-capri-4n5d-guide",
             "madeira-funchal-pico-arieiro-4n5d-guide",
             "albania-tirana-berat-saranda-ksamil-4n5d-guide",
             "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
             "turkey-pamukkale-ephesus-izmir-guide"}
    for x in g["guides"]:
        if x["slug"] in TRIM6 and len(x["related"]) > 6:
            x["related"] = x["related"][:6]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v125pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v125pre")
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
