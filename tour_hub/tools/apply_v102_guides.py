#!/usr/bin/env python3
"""v102: 신규 가이드 5편(394→399)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v102_guides.py

주제는 기존 394편의 슬러그·제목·본문 키워드와 전수 대조해 겹치지 않는 것으로 골랐다.
(몽골/울란바토르/테를지 0건 · 도쿄 2박3일 0건 · 국내 호캉스·온천 단독 글 0건 · 신혼여행 0건 ·
 예산 구간별 추천 0건)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-08"

NEW = [
    {
        "slug": "mongolia-ulaanbaatar-terelj-gobi-4n5d-course",
        "category": "일정·경비",
        "navTitle": "몽골 4박5일 — 테를지 15,000투그릭",
        "h1": "몽골 4박 5일, <em>테를지 15,000투그릭·기마상 30,000투그릭</em>",
        "seoTitle": "몽골 4박5일 2026 — 무비자 90일·테를지 15,000투그릭·고비 4일 165달러 | 트립픽",
        "dek": "무비자는 관광 90일, 적용 기한 2026년 12월 31일. 직항 3시간 40분, 공항버스 15,000·택시 100,000투그릭, 테를지 입장 15,000·기마상 30,000투그릭, 고비 조인 4일 165~200달러. 2인 현지 경비 42만~58만 원으로 계산했습니다.",
        "desc": "몽골 4박5일 총정리. 무비자 90일(~2026-12-31), 직항 3시간 40분, 공항버스 15,000·택시 100,000투그릭, 테를지 입장 15,000+차량 3,000, 기마상 30,000, 고비 조인 4일 165~200달러, 게르 1박 6만~8만 투그릭. 2026-12-08 확인.",
        "keywords": "몽골 여행, 몽골 4박5일, 울란바토르 여행, 테를지 국립공원, 칭기즈칸 기마상, 고비 사막 투어, 몽골 무비자, 몽골 환율, 게르 숙박, 몽골 경비",
        "image": "images/v102/mongolia-ulaanbaatar-terelj-gobi-4n5d-course.jpg",
        "ogImage": "images/og/v102-mongolia-og.jpg",
        "imageAlt": "테를지 국립공원의 거북바위와 초원",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": ["visa-free-stay-duration-guide", "entry-immigration-guide",
                    "travel-card-fees-comparison", "packing-powerbank-liquid",
                    "overseas-trip-budget-tiers-guide", "travel-insurance-guide"],
        "ctaTitle": "몽골 항공·숙소 비교",
        "ctaText": "인천 직항 6편의 출발 시각을 같은 날짜로 놓고, 공항버스와 택시 값을 함께 계산하세요.",
        "fxNote": "2026-12-08 확인 · 1,000투그릭=361원 · 주몽골 대사관·공항 요금 고시",
        "faq": [
            ["몽골은 비자 없이 갈 수 있나요?",
             "관광 목적이면 90일까지 무비자입니다. 다만 몽골 정부의 적용 기한이 2026년 12월 31일까지라, 2027년 1월 이후 출국은 대사관 공지를 다시 확인해야 합니다. 취업·유학·장기 거주는 비자가 필요합니다."],
            ["공항에서 시내까지 얼마인가요?",
             "공항버스가 수흐바타르 광장행 15,000투그릭(약 5,400원), 5 Shar행 10,000투그릭이고 24시간 운행합니다. 공식 택시는 스탠다드 기준 100,000투그릭(약 3만 6,000원) 정액입니다. 시내버스는 1,000투그릭입니다."],
            ["테를지 국립공원 입장료는 얼마인가요?",
             "외국인 15,000투그릭, 차량 1대당 3,000투그릭입니다. 거북바위는 무료, 아리야발 사원은 5,000투그릭, 칭기즈칸 기마상은 30,000투그릭입니다."],
            ["고비 사막은 4박 5일에 넣을 수 있나요?",
             "넣을 수는 있지만 시내·테를지가 빠집니다. 고비 3박 4일 조인 투어가 1인 165~200달러, 국내선 포함 프라이빗이 1,168~1,450달러입니다. 고비 투어는 5월 중순~9월 중순에 몰리고, 12월에는 캠프를 닫는 곳이 많습니다."],
            ["12월에 가면 게르에서 잘 수 있나요?",
             "테를지 게르 캠프는 10월 중순~4월 말에 문을 닫는 곳이 많습니다. 12~2월이면 게르 1박 대신 시내 호텔과 당일투어로 바꾸고, 투어사에 운영 여부를 먼저 확인하세요."],
        ],
    },
    {
        "slug": "tokyo-2n3d-weekend-course-budget",
        "category": "일본",
        "navTitle": "도쿄 2박3일 — 48시간권 1,500엔",
        "h1": "도쿄 2박 3일, <em>48시간권 1,500엔</em>과 하루 한 권역",
        "seoTitle": "도쿄 2박3일 2026 — 지하철 48시간권 1,500엔·하네다 590엔·숙소 20만원대 | 트립픽",
        "dek": "2박 3일은 관광일이 하루 반입니다. 하네다면 게이큐 590엔, 나리타면 게이세이 1,060엔. 지하철 48시간권 1,500엔, 스카이트리 1,800엔, 숙소 2박 41만 원부터. 2인 현지 경비 74만 원으로 계산했습니다.",
        "desc": "도쿄 2박3일 총정리. 나리타 게이세이 1,060엔·스카이라이너 2,580엔, 하네다 게이큐 590엔, 지하철 48시간권 1,500엔, 스카이트리 1,800엔·시부야 스카이 2,700엔, 숙소 2박 41만 원~, 2인 74만 원. 2026-12-08 확인.",
        "keywords": "도쿄 2박3일, 도쿄 여행 경비, 도쿄 지하철 패스, 도쿄 공항 이동, 나리타 스카이라이너, 하네다 게이큐, 시부야 스카이, 도쿄 숙소, 도쿄 주말여행, 도쿄 전망대",
        "image": "images/v102/tokyo-2n3d-weekend-course-budget.jpg",
        "ogImage": "images/og/v102-tokyo2-og.jpg",
        "imageAlt": "도쿄 시부야 스크램블 교차로",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "tokyo",
        "tours": [],
        "essentials": ["cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango", "cp-adapter-nemotab"],
        "related": ["tokyo-3n4d-course-budget", "tokyo-narita-skyliner-nex-bus-guide",
                    "tokyo-subway-ticket", "tokyo-food-route",
                    "tokyo-shibuya-sky-reservation-sunset-guide", "japan-ic-card"],
        "ctaTitle": "도쿄 항공·숙소 비교",
        "ctaText": "하네다와 나리타를 같은 날짜로 놓고, 숙소 2박 값까지 합쳐 총액으로 비교하세요.",
        "fxNote": "2026-12-08 확인 · 100엔=819원 · 게이세이·도쿄메트로 공식",
        "faq": [
            ["2박 3일에 지하철 패스는 어떤 걸 사야 하나요?",
             "48시간권 1,500엔입니다. 관광일이 이틀이고, 1회 200엔 기준 8회 타면 본전입니다. 72시간권(2,000엔)은 3박 4일 이상일 때 이득입니다. JR 야마노테선은 패스로 못 타므로 스이카로 결제하세요."],
            ["나리타와 하네다 중 어디가 유리한가요?",
             "하네다가 시내까지 짧습니다. 하네다→신주쿠는 게이큐+JR 590엔·45~60분이고, 나리타→우에노는 게이세이 본선 1,060엔·82분 또는 스카이라이너 2,580엔·36~41분입니다. 2박 3일은 시간이 짧아 하네다가 낫습니다."],
            ["2인 2박 3일 현지 경비는 얼마인가요?",
             "숙소 2박 410,470원, 공항 왕복 34,726원, 지하철 48시간권 24,570원, 스이카 24,570원, 전망대 1곳 29,484원, 식사 5끼 15만 원으로 2인 74만 원입니다. 디즈니를 넣으면 2인 14만 5,782원이 더해집니다."],
            ["전망대는 어디를 골라야 하나요?",
             "유료는 스카이트리 1,800엔과 시부야 스카이 2,700엔이 대표입니다. 시부야 스카이는 일몰대가 먼저 매진되니 2주 전에 예약하세요. 무료로는 도쿄도청·캐럿타워·아사쿠사 문화관광센터가 있습니다."],
            ["디즈니를 넣으면 일정이 어떻게 바뀌나요?",
             "관광일이 하루로 줄어듭니다. 1데이 패스포트가 8,900엔~이고, 넣는다면 2일차를 디즈니로 쓰고 3일차 오전에 한 권역만 도는 구성이 남습니다. 이때 지하철은 24시간권(1,000엔)이 맞습니다."],
        ],
    },
    {
        "slug": "korea-hotelcation-onsen-winter-guide",
        "category": "국내",
        "navTitle": "국내 호캉스·온천 — 1박 5만 8,607원~",
        "h1": "국내 호캉스·온천, <em>1박 5만 8,607원</em>부터",
        "seoTitle": "국내 호캉스·온천 2026 — 1박 5만 8,607원~·실내 수영장·온천 24곳 비교 | 트립픽",
        "dek": "12월에 쓸 수 있는 실내 수영장·온천이 붙은 숙소 24곳을 1박 2인·세금 포함으로 비교했습니다. 속초 9만 원대, 강릉 12만 원대, 거제 5만 8천 원대부터 60만 원대 리조트까지, 예약 전 확인할 5가지를 정리했습니다.",
        "desc": "국내 호캉스·온천 총정리. 속초 체스터톤스 90,408원, 거제 돔관광호텔 58,607원, 강릉 탑스텐 128,908원, 여수 소노캄 266,086원, 파라다이스시티 608,257원. 1박 2인·세금 포함, 조식·풀 운영·2객실 조건 확인. 2026-11 조회.",
        "keywords": "호캉스, 국내 호캉스, 온천 호텔, 국내 온천, 실내 수영장 호텔, 겨울 호캉스, 강릉 호텔, 속초 호텔, 여수 리조트, 거제 리조트, 제주 호텔",
        "image": "images/v102/korea-hotelcation-onsen-winter-guide.jpg",
        "ogImage": "images/og/v102-hotelcation-og.jpg",
        "imageAlt": "겨울 바다가 보이는 호텔 인피니티 풀",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-umbrella-crocodile", "cp-powerbank-spidy", "cp-neckpillow-rangen", "cp-adapter-nemotab"],
        "related": ["busan-haeundae-gwangalli-2d", "gangwon-gangneung-winter-sea-2d",
                    "yeosu-night-sea-2d", "jeju-east-west-rental-car-course",
                    "gangwon-ski", "gyeongju-hwangridangil-2d"],
        "ctaTitle": "국내 호텔 1박 비교",
        "ctaText": "같은 날짜로 지역만 바꿔 1박 최저가를 비교하고, 조식·시설권 포함 여부까지 확인하세요.",
        "fxNote": "2026-11 조회 · 트립닷컴 1박 2인 세금 포함",
        "faq": [
            ["12월에 국내 호캉스 1박 최저가는 얼마인가요?",
             "이 글에서 조회한 값 중 가장 낮은 곳은 거제 돔관광호텔 58,607원(루프탑 풀)과 송정 더퍼스트오션 63,150원입니다. 온천 수영장이 붙은 곳은 속초 체스터톤스 90,408원부터입니다."],
            ["실내 수영장과 온천은 어떻게 다른가요?",
             "수영장형은 낮에 물놀이하고 방에서 쉬는 쪽이고, 온천형은 대욕장·사우나가 중심입니다. 겨울에는 야외 풀이 닫는 곳이 많아, 실내·온수 풀인지 확인해야 합니다."],
            ["예약 전에 무엇을 확인해야 하나요?",
             "조식 포함 여부, 풀·온천 운영 시간, 객실 수 조건(2객실 최소 상품은 표시가가 2배), 주말 요금, 취소 마감 다섯 가지입니다. 특히 대욕장은 휴무일이 있는 곳이 있습니다."],
            ["2인 40만 원대 리조트는 값어치가 있나요?",
             "씨메르·워터파크가 붙은 복합리조트는 시설 이용료가 숙박비에 포함되지 않는 경우가 많습니다. 2인 시설권을 더하면 1박 총액이 10만 원 이상 올라가므로, 숙박+시설권 패키지와 비교하세요."],
            ["아이와 갈 때 유리한 숙소는 어디인가요?",
             "실내 워터파크가 있는 인스파이어 리조트(532,014원)와 소노캄 거제(235,774원)가 대표입니다. 풀 수심·구명조끼 대여·조식 시간을 먼저 확인하고, 바비큐는 12월에 실내 가능 여부를 물어보세요."],
        ],
    },
    {
        "slug": "honeymoon-destinations-budget-guide",
        "category": "일정·경비",
        "navTitle": "신혼여행 7곳 — 4박 숙소 10만 원부터",
        "h1": "신혼여행 7곳, <em>4박 숙소 10만 원</em>부터 858만 원까지",
        "seoTitle": "신혼여행 추천 7곳 2026 — 4박 숙소 10만 원~·몰디브 세금 28.7%·ESTA | 트립픽",
        "dek": "같은 4박이라도 발리 10만 원대, 괌 50만 원대, 하와이 283만 원대입니다. 몰디브는 세금 28.7%와 그린택스가 붙고 전송이 2인 28만~145만 원. 7곳을 숙소·입국비·전송 같은 기준에 놓았습니다.",
        "desc": "신혼여행 예산 총정리. 발리 4박 109,156원~, 괌 501,896원~, 하와이 2,836,408원~, 몰디브 세금 28.7%+그린택스 1인 1박 12달러, 전송 2인 28만~145만 원, 발리 입국비 2인 92,690원, 하와이 ESTA 40.62달러. 2026-12-08 확인.",
        "keywords": "신혼여행 추천, 허니문 추천, 신혼여행 예산, 몰디브 신혼여행, 발리 신혼여행, 하와이 신혼여행, 푸꾸옥 리조트, 괌 신혼여행, 신혼여행 비용, 몰디브 그린택스",
        "image": "images/v102/honeymoon-destinations-budget-guide.jpg",
        "ogImage": "images/og/v102-honeymoon-og.jpg",
        "imageAlt": "발리 해변 리조트의 수영장과 야자수",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-powerbank-spidy", "cp-umbrella-crocodile"],
        "related": ["maldives-resort-transfer-budget", "bali-ubud-seminyak-3n4d-course",
                    "hawaii-oahu-5n7d-course", "phu-quoc-3n4d-4n5d-course",
                    "guam-vs-saipan-comparison", "travel-insurance-guide"],
        "ctaTitle": "신혼여행 항공·리조트 비교",
        "ctaText": "목적지를 두 곳으로 좁혀 같은 날짜의 항공과 4박 리조트 총액을 나란히 놓아 보세요.",
        "fxNote": "2026-12-08 확인 · 1달러=1,312원 · 트립닷컴 4박 환산",
        "faq": [
            ["신혼여행 4박 숙소비는 목적지별로 얼마인가요?",
             "2인 4박 기준으로 발리 109,156~1,242,200원, 세부 173,660~552,024원, 푸꾸옥 207,912~2,369,452원, 나트랑 220,452~1,047,492원, 괌 501,896~1,902,212원, 하와이 2,836,408~8,578,188원, 몰디브 리조트 1,640,400~5,244,000원입니다."],
            ["몰디브는 왜 표시가보다 비싼가요?",
             "서비스 10%와 GST 17%가 순서대로 붙어 28.7%가 더해지고, 그린택스가 1인 1박 12달러씩 별도로 붙습니다. 표시가 $300이면 2인 1박 실결제가 약 $410입니다."],
            ["몰디브 전송은 얼마인가요?",
             "스피드보트가 1인 왕복 $140~260, 수상비행기가 $490~725, 국내선+보트가 $414입니다. 수상비행기는 오후 3시 30분 이후 도착편을 태우지 않아, 늦게 도착하면 하루를 잃습니다."],
            ["입국 서류는 어디를 준비해야 하나요?",
             "발리는 도착비자 50만 루피아와 관광세 15만 루피아(2인 92,690원), 하와이는 ESTA 40.62달러, 괌은 무료 ETA, 베트남·필리핀은 무비자입니다. 하와이는 ESTA 승인 전에 항공권을 결제하면 안 됩니다."],
            ["하와이는 몇 박이 적당한가요?",
             "5박 7일입니다. 직항 8시간 50분에 시차가 19시간이라 4박 5일이면 실제로 움직이는 낮이 두 번뿐입니다. 1박을 더하는 비용이 관광 하루를 사는 값입니다."],
        ],
    },
    {
        "slug": "overseas-trip-budget-tiers-guide",
        "category": "준비물·경비",
        "navTitle": "1인 60만~120만 원 — 어디까지 가나",
        "h1": "1인 <em>60만~120만 원</em>으로 가는 해외여행",
        "seoTitle": "해외여행 예산 2026 — 1인 63만 원 홍콩부터 121만 원 다낭까지 총액 비교 | 트립픽",
        "dek": "지금 팔리는 패키지 최저가가 1인 63만 원(홍콩·마카오 3박5일)입니다. 1인 90만~120만 원에 오사카·방콕·다낭이 들어오고, 자유여행으로 바꾸면 2인 187만 원(1인 93만 5,000원)입니다. 예산 구간별로 실제 값과 계산식을 정리했습니다.",
        "desc": "해외여행 예산 총정리. 홍콩 3박5일 630,403원, 나트랑 759,050원, 후쿠오카 804,130원, 오사카 996,550원, 방콕 1,086,303원, 다낭 1,211,530원. 방콕 2인 131만·오사카 187만, 숙소 1박 최저가 비교. 2026-12-08 확인.",
        "keywords": "해외여행 예산, 100만원 해외여행, 50만원 해외여행, 해외여행 경비, 패키지 가격 비교, 자유여행 경비, 방콕 3박4일 경비, 오사카 3박4일 경비, 항공권 싸게, 숙소 1박 최저가",
        "image": "images/v102/overseas-trip-budget-tiers-guide.jpg",
        "ogImage": "images/og/v102-budget-og.jpg",
        "imageAlt": "공항 출발장의 여행 가방과 탑승 안내판",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-powerbank-spidy", "cp-umbrella-crocodile", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": ["bangkok-3n4d-budget", "osaka-kyoto-3n4d", "saipan-3n4d-course-budget",
                    "paris-4n5d-budget", "solo-vs-couple-travel-budget",
                    "flight-cheap-booking-baggage"],
        "ctaTitle": "항공·숙소 총액 비교",
        "ctaText": "출발일을 3일 단위로 바꿔 항공 최저가를 먼저 잡고, 남은 예산으로 숙소 등급을 정하세요.",
        "fxNote": "2026-12-08 확인 · 패키지 1인·항공 포함 · 도시별 2인 총액",
        "faq": [
            ["1인 100만 원으로 어디까지 갈 수 있나요?",
             "오사카 3박4일 패키지 996,550원, 방콕 3박5일 1,086,303원, 다낭 4박5일 1,211,530원이 이 구간입니다. 자유여행이면 방콕 3박4일 2인 131만 원(1인 65만 5,685원), 오사카·교토 2인 187만 원(1인 93만 5,000원)입니다."],
            ["1인 50만 원대 해외여행이 가능한가요?",
             "지금 판매 중인 패키지 최저가가 1인 630,403원(홍콩·마카오 3박5일)이라, 50만 원대는 항공 특가가 잡힐 때만 가능합니다. 비수기 평일 출발·숙소 등급 하향·일정 1일 축소를 겹쳐야 합니다."],
            ["패키지와 자유여행 중 무엇이 싼가요?",
             "같은 일정이면 대개 패키지가 10만 원 이상 쌉니다. 항공을 단체로 끊기 때문입니다. 다만 출발일·좌석을 고르기 어렵고 노쇼핑 여부를 확인해야 하므로, 자유여행으로 요일을 옮겨 총액을 맞추는 방법도 있습니다."],
            ["숙소 값이 가장 싼 도시는 어디인가요?",
             "조회 기준 1박 2인 최저가가 방콕 38,837원, 오사카 45,749원, 다낭 76,453원, 파리 197,653원, 도쿄 205,235원 순입니다. 같은 돈으로 도쿄는 1박도 어렵고, 방콕은 3박이 11만 원대입니다."],
            ["총액에 안 보이는 돈은 얼마나 붙나요?",
             "eSIM 1,000~3만 원, 여행자보험 1만~3만 원, 공항 왕복 1만~2만 원, 환전·기념품 5만 원 이상으로 1인 10만 원 안팎이 더해집니다. 예산 마지막 줄에 기타 10만 원을 넣어 두세요."],
        ],
    },
]

BACK = {
    "visa-free-stay-duration-guide": ["mongolia-ulaanbaatar-terelj-gobi-4n5d-course"],
    "entry-immigration-guide": ["mongolia-ulaanbaatar-terelj-gobi-4n5d-course"],
    "travel-card-fees-comparison": ["mongolia-ulaanbaatar-terelj-gobi-4n5d-course"],
    "packing-powerbank-liquid": ["mongolia-ulaanbaatar-terelj-gobi-4n5d-course"],
    "travel-insurance-guide": ["mongolia-ulaanbaatar-terelj-gobi-4n5d-course", "honeymoon-destinations-budget-guide"],
    "tokyo-3n4d-course-budget": ["tokyo-2n3d-weekend-course-budget"],
    "tokyo-narita-skyliner-nex-bus-guide": ["tokyo-2n3d-weekend-course-budget"],
    "tokyo-subway-ticket": ["tokyo-2n3d-weekend-course-budget"],
    "tokyo-food-route": ["tokyo-2n3d-weekend-course-budget"],
    "tokyo-shibuya-sky-reservation-sunset-guide": ["tokyo-2n3d-weekend-course-budget"],
    "japan-ic-card": ["tokyo-2n3d-weekend-course-budget"],
    "busan-haeundae-gwangalli-2d": ["korea-hotelcation-onsen-winter-guide"],
    "gangwon-gangneung-winter-sea-2d": ["korea-hotelcation-onsen-winter-guide"],
    "yeosu-night-sea-2d": ["korea-hotelcation-onsen-winter-guide"],
    "jeju-east-west-rental-car-course": ["korea-hotelcation-onsen-winter-guide"],
    "gangwon-ski": ["korea-hotelcation-onsen-winter-guide"],
    "gyeongju-hwangridangil-2d": ["korea-hotelcation-onsen-winter-guide"],
    "maldives-resort-transfer-budget": ["honeymoon-destinations-budget-guide"],
    "bali-ubud-seminyak-3n4d-course": ["honeymoon-destinations-budget-guide"],
    "hawaii-oahu-5n7d-course": ["honeymoon-destinations-budget-guide"],
    "phu-quoc-3n4d-4n5d-course": ["honeymoon-destinations-budget-guide"],
    "guam-vs-saipan-comparison": ["honeymoon-destinations-budget-guide"],
    "bangkok-3n4d-budget": ["overseas-trip-budget-tiers-guide"],
    "osaka-kyoto-3n4d": ["overseas-trip-budget-tiers-guide"],
    "saipan-3n4d-course-budget": ["overseas-trip-budget-tiers-guide"],
    "paris-4n5d-budget": ["overseas-trip-budget-tiers-guide"],
    "solo-vs-couple-travel-budget": ["overseas-trip-budget-tiers-guide"],
    "flight-cheap-booking-baggage": ["overseas-trip-budget-tiers-guide"],
}

EXTRA = {
    "mongolia-ulaanbaatar-terelj-gobi-4n5d-course": {
        "hub": None, "regions": ["etc"], "tags": ["동선", "경비"], "stayRegions": [],
    },
    "tokyo-2n3d-weekend-course-budget": {
        "hub": "tokyo", "regions": ["jp"], "tags": ["패스", "경비"], "stayRegions": ["tokyo"],
    },
    "korea-hotelcation-onsen-winter-guide": {
        "hub": None, "regions": ["kr"], "tags": ["숙소", "온천"], "stayRegions": [],
    },
    "honeymoon-destinations-budget-guide": {
        "hub": None, "regions": ["etc"], "tags": ["숙소", "경비"], "stayRegions": [],
    },
    "overseas-trip-budget-tiers-guide": {
        "hub": None, "regions": ["etc"], "tags": ["경비", "항공"], "stayRegions": [],
    },
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v102post").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v102post")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        g["guides"].append(dict(item))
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
    if not (DATA / "guide_extra.json.bak-v102pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v102pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 도쿄 허브 목록에도 새 글을 넣는다(허브 → 글 내부 링크)
    hp = DATA / "city_hubs.json"
    data = json.loads(hp.read_text(encoding="utf-8"))
    for hub in data["cities"]:
        if hub["slug"] == "tokyo":
            lst = hub.setdefault("guides", [])
            if "tokyo-2n3d-weekend-course-budget" not in lst:
                lst.insert(0, "tokyo-2n3d-weekend-course-budget")
    hp.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    by = {x["slug"]: x for x in g["guides"]}
    for item in NEW:
        s = item["slug"]
        back = [r for r in by[s]["related"] if s in (by[r].get("related") or [])]
        print(f"  · {s} | related {len(by[s]['related'])} · 양방향 {len(back)} · faq {len(item['faq'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
