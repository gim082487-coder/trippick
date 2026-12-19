#!/usr/bin/env python3
"""v119: 신규 가이드 5편(479→484)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v119_guides.py

주제 선정 근거(기존 479편 슬러그·제목·키워드·본문 전수 대조 — 전용 글 0건):
  · 스리랑카 5박7일 — '스리랑카/콜롬보/캔디/엘라/갈레' 전용 글 0건(2026-05-25 무료 ETA 반영)
  · 네팔 6박8일 — '네팔/카트만두/포카라/푼힐/안나푸르나' 전용 글 0건(가이드 의무·TIMS 반영)
  · 멕시코시티 4박5일 — '멕시코시티/테오티우아칸/소치밀코' 전용 글 0건(칸쿤과 별개 도시)
  · 튀르키예 서부(파묵칼레·에페소·이즈미르) — '파묵칼레/에페소/이즈미르/셀축' 전용 글 0건
  · 케이프타운 5박7일 — '케이프타운/남아공/테이블마운틴' 전용 글 0건
  (브리프 예시 중 아테네·산토리니, 크로아티아, 이집트, 하와이, 카파도키아, 수하물 비교는 이미 전용 글이 있어 제외)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-19"

NEW = [
    {
        "slug": "sri-lanka-5n7d-colombo-kandy-ella-galle-guide",
        "category": "일정·경비",
        "navTitle": "스리랑카 5박7일 — 무료 ETA·시기리야 35달러",
        "h1": "스리랑카 5박7일, <em>무료 ETA</em>로 콜롬보·캔디·엘라·갈레",
        "seoTitle": "스리랑카 5박7일 — 무료 ETA·시기리야 35달러·나누오야→엘라 기차 | 트립픽",
        "dek": "스리랑카는 2026년 5월 25일부터 한국 여권 관광 ETA가 무료(30일)입니다. 시기리야 35달러(11,760루피아), 불치사·담불라 3,000루피아, 캔디~엘라 기차 대신 나누오야~엘라 기차 2시간 25분, 미리사 고래 20,000루피아까지 2026년 값으로 5박7일을 짰습니다.",
        "desc": "스리랑카 5박7일 정리. 무료 ETA 30일, 인천→콜롬보 직항 8시간 40분, 시기리야 35달러, 불치사·담불라 3,000루피아, 나누오야→엘라 기차, 얄라 사파리, 미리사 고래 20,000루피아, 2인 경비 324만 원까지.",
        "keywords": "스리랑카 여행, 스리랑카 5박7일, 스리랑카 비자, 스리랑카 ETA 무료, 시기리야 입장료, 캔디 불치사 입장료, 엘라 기차, 나누오야 엘라, 얄라 사파리, 미리사 고래 관찰, 갈레 포트, 스리랑카 경비, 콜롬보 항공",
        "image": "images/v119/sri-lanka-5n7d-colombo-kandy-ella-galle-guide.jpg",
        "ogImage": "images/og/v119-srilanka-og.jpg",
        "imageAlt": "시기리야 바위",
        "imageCredit": "사진: ShashiniCosta / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-powerbank-spidy", "cp-waterproof-sinji"],
        "related": [
            "nepal-6n8d-kathmandu-pokhara-annapurna-guide", "cape-town-south-africa-5n7d-table-mountain-guide",
            "india-golden-triangle-delhi-agra-jaipur-5n7d-guide", "kenya-masai-mara-safari-6n8d-guide",
            "travel-insurance-guide", "visa-free-stay-duration-guide",
        ],
        "ctaTitle": "스리랑카 항공·숙소",
        "ctaText": "인천→콜롬보 직항은 월·수 2편뿐입니다. 날짜를 정한 뒤 항공과 콜롬보·캔디 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-19 확인 · 스리랑카 이민국 ETA·중앙문화기금(2026-10-14)·스리랑카 철도청·공항공사·DWC · 1루피아 = 4.03원",
        "faq": [
            ["스리랑카는 비자가 필요한가요?",
             "무비자는 아니지만 한국 여권은 2026년 5월 25일부터 30일 관광 ETA가 무료입니다. 출발 전 공식 사이트 eta.gov.lk에서 받아야 하고, 복수 입국이 가능하며 수수료는 0원입니다."],
            ["캔디에서 엘라 가는 기차는 예약할 수 있나요?",
             "2026년 12월 현재 캔디~엘라 직행 기차는 사이클론 피해로 운행하지 않습니다. 캔디에서 차로 나누오야까지 2시간 30분~3시간 간 뒤 나누오야 09:00·14:30 기차(수요일은 13:00 엘라 오디세이)로 엘라까지 2시간 25분입니다. 지정석은 30일 전부터 철도청 예약 사이트에서 예약합니다."],
            ["시기리야 입장료는 얼마인가요?",
             "외국인 성인 35달러(11,760루피아, 2026-10-14 기준)이고 6~12세는 20달러입니다. 07:00~17:00 운영하고 박물관이 포함됩니다. 옆 피두랑갈라 바위는 1,000루피아(현금)로 시기리야를 바라보는 전망대입니다."],
            ["사파리와 고래 관찰 비용은?",
             "얄라는 2인 기준 공원 입장 32,096루피아(VAT 포함)에 코지 지프 반나절 16,500루피아로 약 48,596루피아(19만 6천 원)입니다. 미리사 고래 관찰은 20,000루피아(12세 이상)이고 11~4월만 운항합니다."],
            ["12월에 어디가 여행하기 좋나요?",
             "북동 몬순 시기라 동해안(트링코말리·아루감베이)은 비가 많고, 남·서해안(갈레·미리사)과 문화삼각지대(시기리야·담불라)가 여행하기 좋습니다. 고산지대 엘라는 아침 10도 안팎으로 쌀쌀합니다."],
        ],
    },
    {
        "slug": "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
        "category": "일정·경비",
        "navTitle": "네팔 6박8일 — 푼힐 3일·TIMS 2,000루피아",
        "h1": "네팔 6박8일, <em>푼힐 3,210m</em>와 카트만두·포카라",
        "seoTitle": "네팔 6박8일 — 도착비자 50달러·푼힐 트레킹·TIMS·ACAP | 트립픽",
        "dek": "네팔은 도착비자 30일 50달러이고, 푼힐·안나푸르나 트레킹은 면허 가이드와 여행사 발급 TIMS(2,000루피아), ACAP(3,000루피아)가 필요합니다. 12월 푼힐 일출은 영하 5~8도, 카트만두→포카라 비행기는 25분입니다.",
        "desc": "네팔 6박8일 정리. 도착비자 30일 50달러, 대한항공 직항 7시간 45분, 푼힐 3일 트레킹, TIMS 2,000·ACAP 3,000루피아, 가이드 30~40달러, 카트만두→포카라 25분, 2인 경비 410만 원까지.",
        "keywords": "네팔 여행, 네팔 6박8일, 네팔 비자, 네팔 도착비자, 푼힐 트레킹, 안나푸르나, TIMS 카드, ACAP 입장료, 카트만두 포카라, 포카라 패러글라이딩, 카트만두 입장료, 네팔 가이드 의무",
        "image": "images/v119/nepal-6n8d-kathmandu-pokhara-annapurna-guide.jpg",
        "ogImage": "images/og/v119-nepal-og.jpg",
        "imageAlt": "푼힐에서 본 안나푸르나 일출",
        "imageCredit": "사진: Ali Sabbagh / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-backpack-swisston"],
        "related": [
            "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", "india-golden-triangle-delhi-agra-jaipur-5n7d-guide",
            "georgia-tbilisi-kazbegi-4n5d-guide", "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide",
            "travel-insurance-guide", "visa-free-stay-duration-guide",
        ],
        "ctaTitle": "네팔 항공·트레킹",
        "ctaText": "대한항공 직항은 화·금 2편뿐입니다. 날짜를 정한 뒤 항공과 카트만두·포카라 숙소, 트레킹 허가를 함께 준비하세요.",
        "fxNote": "2026-12-19 확인 · 네팔 이민국·관광청(NTB)·NTNC·대한항공 · 1루피아 = 9.10원 · 1달러 = 1,344.09원",
        "faq": [
            ["네팔 비자는 얼마인가요?",
             "관광비자 15일 30달러, 30일 50달러, 90일 125달러이고 공항 도착비자나 온라인 신청이 가능합니다. 6박8일이면 30일 50달러면 충분하고, 10세 미만은 무료입니다."],
            ["푼힐 트레킹에 가이드가 꼭 필요한가요?",
             "2023년 3월 31일부터 네팔 관광청이 푼힐·안나푸르나 코스에 면허 가이드 동행과 여행사 발급 TIMS 카드(2,000루피아)를 요구합니다. 가이드는 하루 30~40달러입니다."],
            ["ACAP 입장료는 어떻게 사나요?",
             "안나푸르나 보전지역 입장료는 3,000루피아이고 카트만두·포카라 관광청 창구나 epermit.ntnc.org.np에서 삽니다. 온라인은 수수료 2.9%가 붙고, 체크포스트 발급은 두 배입니다."],
            ["12월 푼힐 날씨는 어떤가요?",
             "맑고 건조하지만 고레파니 밤이 영하 2~5도, 푼힐 일출 시간대가 영하 5~8도입니다. 낮은 5~15도이고, 둘째 주 이후 가벼운 눈이 올 수 있습니다."],
            ["카트만두에서 포카라까지 어떻게 가나요?",
             "비행기가 25~30분으로 7,000~16,000루피아이고, VIP 소파 버스는 1,600~1,800루피아로 8~12시간 걸립니다. 도로 공사로 버스가 지연되는 일이 잦아 짧은 일정이면 비행기를 권합니다."],
        ],
    },
    {
        "slug": "mexico-city-4n5d-teotihuacan-cdmx-guide",
        "category": "미주",
        "navTitle": "멕시코시티 4박5일 — 테오티우아칸 210페소·직항 13시간 55분",
        "h1": "멕시코시티 4박5일, <em>테오티우아칸</em>과 프리다·루차 리브레",
        "seoTitle": "멕시코시티 4박5일 — 테오티우아칸 210페소·프리다 320페소·직항 | 트립픽",
        "dek": "멕시코시티는 최대 180일 무비자이고 아에로멕시코 직항이 13시간 55분입니다. 테오티우아칸·국립인류학박물관·차풀테펙 성이 210페소, 프리다 칼로 박물관이 320페소(온라인만), 지하철 5페소, 공항 메트로버스 30페소입니다.",
        "desc": "멕시코시티 4박5일 정리. 최대 180일 무비자, 아에로멕시코 직항 13시간 55분, 테오티우아칸·인류학박물관 210페소, 프리다 칼로 320페소, 메트로 5페소, 공항 메트로버스 30페소, 2인 경비는 434만 원입니다.",
        "keywords": "멕시코시티 여행, 멕시코시티 4박5일, 멕시코 무비자, 테오티우아칸 입장료, 국립인류학박물관, 프리다 칼로 박물관, 소치밀코, 루차 리브레, 멕시코시티 지하철, 멕시코시티 공항, 아에로멕시코 직항, 멕시코시티 경비",
        "image": "images/v119/mexico-city-4n5d-teotihuacan-cdmx-guide.jpg",
        "ogImage": "images/og/v119-mexicocity-og.jpg",
        "imageAlt": "멕시코시티 벨라스 아르테스 미술관",
        "imageCredit": "사진: Jeses / Wikimedia Commons, CC BY-SA 2.5",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "cancun-all-inclusive-isla-mujeres-5n7d-guide", "new-york-4n5d-course-budget",
            "usa-rental-car-insurance-guide", "solo-travel-safety-photo-tips-guide",
            "overseas-card-dcc-atm-tips-guide", "visa-free-stay-duration-guide",
        ],
        "ctaTitle": "멕시코시티 항공·숙소",
        "ctaText": "아에로멕시코 직항이 매일 11:40에 뜹니다. 날짜를 정한 뒤 항공과 로마·콘데사 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-19 확인 · INAH·멕시코시티 정부·AICM·INM·아에로멕시코 · 1페소 = 66.8원",
        "faq": [
            ["멕시코는 비자 없이 갈 수 있나요?",
             "한국 일반여권은 최대 180일 무비자이고 별도 ETA는 없습니다. 다만 실제 체류 기간은 입국심사관이 정하므로 여권 도장의 출국 예정일을 확인하고 귀국 항공권·숙소 예약을 준비하세요."],
            ["입국신고서(FMM)는 써야 하나요?",
             "비행기로 들어오면 종이 FMM을 쓰지 않습니다. 여권 도장이나 자동 입국심사대의 QR로 받는 디지털 FMM(FMMd)이 체류 증빙이니 출국까지 저장해 두세요."],
            ["테오티우아칸은 어떻게 가나요?",
             "터미널 노르테에서 버스를 타면 편도 50~60페소·약 1시간이고 15~20분 간격입니다. 입장료는 210페소이고 08:00~17:00(마지막 입장 16:30) 운영합니다. 열기구는 평일 1,990페소부터입니다."],
            ["박물관 입장료와 휴관일은?",
             "테오티우아칸·국립인류학박물관·차풀테펙 성·템플로 마요르는 모두 210페소이고 월요일 휴관입니다. 프리다 칼로 박물관은 320페소로 온라인 시간 지정 예약만 하며 월요일 문을 닫습니다."],
            ["공항에서 시내까지 얼마인가요?",
             "메트로버스 L4가 30페소(45~75분), 우버·디디가 180~240페소, 공인 정액 택시가 410~425페소(콘데사 기준)입니다. 도착홀 호객 운전자는 무시하고 카운터나 앱 픽업 구역을 이용하세요."],
        ],
    },
    {
        "slug": "turkey-pamukkale-ephesus-izmir-guide",
        "category": "유럽·장거리",
        "navTitle": "파묵칼레·에페소 4박5일 — €30·€40, 셀축 2박",
        "h1": "튀르키예 서부 4박5일, <em>파묵칼레</em>와 에페소·이즈미르",
        "seoTitle": "파묵칼레·에페소 4박5일 — 입장료 €30·€40·셀축·이즈미르 교통 | 트립픽",
        "dek": "파묵칼레 €30, 에페소 €40, 테라스하우스 €15입니다. 셀축→파묵칼레는 차로 3시간, 이즈미르 공항→셀축은 İZBAN 전철 66~74분, 인천→이스탄불 직항은 12시간 안팎이고 한국 여권은 90일 무비자입니다.",
        "desc": "튀르키예 서부 4박5일 정리. 90일 무비자, 파묵칼레 €30·에페소 €40·테라스하우스 €15, 셀축→파묵칼레 3시간, 이즈미르 공항→셀축 전철, 인천→이스탄불 직항 12시간, 2인 경비는 292만 원으로 계산했습니다.",
        "keywords": "파묵칼레 여행, 에페소 여행, 튀르키예 서부, 파묵칼레 입장료, 에페소 입장료, 셀축 여행, 이즈미르 여행, 파묵칼레 가는 법, 셀축 파묵칼레, 에페소 테라스하우스, 이즈미르 공항 셀축, 튀르키예 무비자",
        "image": "images/v119/turkey-pamukkale-ephesus-izmir-guide.jpg",
        "ogImage": "images/og/v119-pamukkale-og.jpg",
        "imageAlt": "파묵칼레 석회붕",
        "imageCredit": "사진: Slyronit / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-waterproof-sinji"],
        "related": [
            "turkey-istanbul-cappadocia-guide", "athens-santorini-5n7d-guide",
            "egypt-cairo-luxor-tour-guide", "jordan-amman-petra-wadi-rum-5n7d-guide",
            "dubrovnik-split-plitvice-croatia-course", "visa-free-stay-duration-guide",
        ],
        "ctaTitle": "튀르키예 항공·숙소",
        "ctaText": "인천→이스탄불 직항은 매일 12시간 안팎입니다. 날짜를 정한 뒤 항공과 셀축·파묵칼레·이즈미르 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-19 확인 · 튀르키예 문화관광부 이즈미르 요금표·TCDD·İZBAN·터키항공 · 1리라 = 26.14원 · 1유로 = 1,438.85원",
        "faq": [
            ["튀르키예는 무비자인가요?",
             "한국 여권은 180일 중 90일 무비자입니다. 여권 잔여 유효기간 150일 이상(6개월 권장)이 필요하고, 관광 목적이면 비자 수수료는 없습니다."],
            ["파묵칼레와 에페소 입장료는?",
             "2026년 기준 파묵칼레(석회붕·히에라폴리스·박물관) €30, 에페소 €40, 테라스하우스 €15, 에페소 박물관 €10, 아야술루크·성 요한 성당 €6입니다. 2027년 4월 1일부터 €35·€45·€16으로 오릅니다."],
            ["셀축에서 파묵칼레까지 어떻게 가나요?",
             "차로 약 3시간(190km)이고, 대중교통은 셀축→데니즐리 기차·버스 3~4시간 뒤 데니즐리 버스터미널 76번 승강장에서 파묵칼레행 돌무쉬를 타면 20분입니다. 1박을 권합니다."],
            ["이즈미르 공항에서 에페소로 바로 갈 수 있나요?",
             "공항역에서 İZBAN을 타고 셀축까지 66~74분이면 닿습니다. 이즈미림 카드가 필요하고 은행 카드 비접촉 결제는 되지 않으며, 셀축역에서 에페소 하단 입구까지는 택시·돌무쉬로 3~4km입니다."],
            ["12월에 가도 되나요?",
             "네. 겨울 시간(10월 1일~4월 1일)이라 에페소 매표는 17:30, 파묵칼레 보행로는 17:00에 닫습니다. 이즈미르 12~16도, 파묵칼레 아침 0~5도로 옷을 겹쳐 입어야 합니다."],
        ],
    },
    {
        "slug": "cape-town-south-africa-5n7d-table-mountain-guide",
        "category": "일정·경비",
        "navTitle": "케이프타운 5박7일 — 테이블마운틴 475랜드·케이프포인트 592랜드",
        "h1": "케이프타운 5박7일, <em>테이블마운틴</em>과 펭귄·와인·사파리",
        "seoTitle": "케이프타운 5박7일 — 테이블마운틴 475랜드·케이프포인트·펭귄·경유 | 트립픽",
        "dek": "케이프타운은 30일 무비자이고 여권 빈 사증 페이지 2쪽이 필요합니다. 테이블마운틴 케이블카 왕복 475랜드, 케이프포인트 592랜드, 볼더스 펭귄 282랜드, 로벤섬 600랜드, 프란슈후크 와인 트램 370랜드입니다.",
        "desc": "케이프타운 5박7일 정리. 30일 무비자·여권 빈 페이지 2쪽, SATMS 여행자 신고, 테이블마운틴 475랜드, 케이프포인트 592랜드, 볼더스 펭귄 282랜드, 로벤섬 600랜드, 2인 경비는 564만 원입니다.",
        "keywords": "케이프타운 여행, 케이프타운 5박7일, 남아공 무비자, 테이블마운틴 케이블카 가격, 케이프포인트 입장료, 볼더스 펭귄, 로벤섬, 프란슈후크 와인 트램, 아퀼라 사파리, 남아공 여행자 신고, 케이프타운 경비",
        "image": "images/v119/cape-town-south-africa-5n7d-table-mountain-guide.jpg",
        "ogImage": "images/og/v119-capetown-og.jpg",
        "imageAlt": "케이프타운과 테이블마운틴",
        "imageCredit": "사진: Josep M. Gracia / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "kenya-masai-mara-safari-6n8d-guide", "morocco-marrakech-fes-sahara-6n8d-guide",
            "egypt-cairo-luxor-tour-guide", "peru-lima-cusco-machu-picchu-5n7d-guide",
            "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "케이프타운 항공·숙소",
        "ctaText": "인천~케이프타운은 도하·두바이·아디스아바바 경유로 21~24시간입니다. 날짜를 정한 뒤 항공과 워터프런트·캠프스베이 숙소를 비교하세요.",
        "fxNote": "2026-12-19 확인 · SANParks(2026-11-01~2027-10-31)·테이블마운틴 케이블카(2026-07-01~2027-06-30)·공항 공식 · 1랜드 = 75.9원",
        "faq": [
            ["남아공은 비자가 필요한가요?",
             "한국 여권은 30일 무비자입니다. 다만 여권에 미사용 사증 페이지 2쪽 이상, 출국 시점부터 30일 이상 유효기간이 있어야 하고, 2026년 8월 출범한 ETA는 한국인 의무가 아닙니다."],
            ["여행자 신고(SATMS)는 무엇인가요?",
             "2026년 7월 1일부터 남아공을 드나드는 모든 여행자는 최종 항공편 출발 24시간 안에 SARS 포털·SATMS 앱에서 온라인 여행자 신고를 무료로 제출해야 합니다. 종이 세관신고서를 대신합니다."],
            ["테이블마운틴 케이블카 요금은?",
             "왕복 475랜드(현장 530랜드), 편도 300랜드, 4~17세 230랜드이고 2026-07-01~2027-06-30 요금입니다. 바람·구름으로 멈추니 첫 차 07:30 무렵에 가고, 온라인 표는 7일 안에 쓰면 됩니다."],
            ["케이프포인트와 펭귄 요금은?",
             "케이프포인트(희망봉 구역)는 외국인 성인 592랜드, 볼더스 비치 펭귄은 282랜드이고 게이트에서 카드만 받습니다. 케이프포인트 푸니쿨라 왕복은 125랜드입니다."],
            ["12월에 케이프타운은 어떤 날씨인가요?",
             "남반구 한여름이라 낮 25도·밤 15도로 건조하고, 남동풍 '케이프 닥터'가 강해 케이블카·페리가 멈출 수 있습니다. 고래 관찰은 6~11월 시즌이라 12월에는 케이프반도·사파리로 대신하세요."],
        ],
    },
]

EXTRA = {
    "sri-lanka-5n7d-colombo-kandy-ella-galle-guide": {
        "hub": None, "regions": ["etc"], "tags": ["일정", "가성비"], "stayRegions": [],
        "takeaway": "한국 여권은 2026년 5월부터 무료 ETA 30일입니다. 시기리야 35달러·불치사 3,000루피아, 캔디~엘라 대신 나누오야~엘라 기차 2시간 25분, 미리사 고래 20,000루피아가 기본값입니다.",
        "facts": [["무료 ETA", "30일 · 수수료 0원"], ["시기리야", "35달러 · 11,760루피아"]],
    },
    "nepal-6n8d-kathmandu-pokhara-annapurna-guide": {
        "hub": None, "regions": ["etc"], "tags": ["트레킹", "가성비"], "stayRegions": [],
        "takeaway": "네팔은 도착비자 30일 50달러이고, 푼힐 트레킹은 가이드 30~40달러·TIMS 2,000·ACAP 3,000루피아가 필요합니다. 12월 푼힐 일출은 영하 5~8도입니다.",
        "facts": [["관광비자 30일", "50달러 · 67,204원"], ["TIMS+ACAP", "5,000루피아 · 45,500원"]],
    },
    "mexico-city-4n5d-teotihuacan-cdmx-guide": {
        "hub": None, "regions": ["long"], "tags": ["고대유적", "박물관"], "stayRegions": [],
        "takeaway": "멕시코시티는 최대 180일 무비자이고 직항 13시간 55분입니다. INAH 박물관·유적은 210페소, 프리다 칼로 320페소, 지하철 5페소, 공항 메트로버스 30페소입니다.",
        "facts": [["테오티우아칸", "210페소 · 14,028원"], ["프리다 칼로", "320페소 · 온라인만"]],
    },
    "turkey-pamukkale-ephesus-izmir-guide": {
        "hub": None, "regions": ["long"], "tags": ["고대유적", "온천"], "stayRegions": [],
        "takeaway": "튀르키예는 90일 무비자이고, 파묵칼레 €30·에페소 €40·테라스하우스 €15입니다. 셀축 2박+파묵칼레 1박+이즈미르 1박이 4박5일 최적 동선입니다.",
        "facts": [["파묵칼레", "€30 · 43,166원"], ["에페소", "€40 · 57,554원"]],
    },
    "cape-town-south-africa-5n7d-table-mountain-guide": {
        "hub": None, "regions": ["long"], "tags": ["사파리", "자연"], "stayRegions": [],
        "takeaway": "케이프타운은 30일 무비자(여권 빈 페이지 2쪽)이고, 테이블마운틴 케이블카 475랜드·케이프포인트 592랜드·볼더스 펭귄 282랜드·로벤섬 600랜드입니다. 12월은 한여름입니다.",
        "facts": [["테이블마운틴 왕복", "475랜드 · 36,052원"], ["케이프포인트", "592랜드 · 44,933원"]],
    },
}

BACK = {
    # 스리랑카
    "maldives-resort-transfer-budget": ["sri-lanka-5n7d-colombo-kandy-ella-galle-guide"],
    "india-golden-triangle-delhi-agra-jaipur-5n7d-guide": [
        "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", "nepal-6n8d-kathmandu-pokhara-annapurna-guide"],
    "entry-immigration-guide": ["sri-lanka-5n7d-colombo-kandy-ella-galle-guide"],
    "travel-insurance-guide": [
        "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
        "cape-town-south-africa-5n7d-table-mountain-guide"],
    "visa-free-stay-duration-guide": [
        "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
        "mexico-city-4n5d-teotihuacan-cdmx-guide"],
    "overseas-card-dcc-atm-tips-guide": [
        "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", "mexico-city-4n5d-teotihuacan-cdmx-guide"],
    # 네팔
    "georgia-tbilisi-kazbegi-4n5d-guide": ["nepal-6n8d-kathmandu-pokhara-annapurna-guide"],
    "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide": ["nepal-6n8d-kathmandu-pokhara-annapurna-guide"],
    "mongolia-ulaanbaatar-terelj-gobi-4n5d-course": ["nepal-6n8d-kathmandu-pokhara-annapurna-guide"],
    "overseas-sick-hospital-insurance-claim": ["nepal-6n8d-kathmandu-pokhara-annapurna-guide"],
    "southeast-asia-injection-guide": ["nepal-6n8d-kathmandu-pokhara-annapurna-guide"],
    # 멕시코시티
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": ["mexico-city-4n5d-teotihuacan-cdmx-guide"],
    "new-york-4n5d-course-budget": ["mexico-city-4n5d-teotihuacan-cdmx-guide"],
    "usa-rental-car-insurance-guide": ["mexico-city-4n5d-teotihuacan-cdmx-guide"],
    "solo-travel-safety-photo-tips-guide": [
        "mexico-city-4n5d-teotihuacan-cdmx-guide", "cape-town-south-africa-5n7d-table-mountain-guide"],
    # 튀르키예 서부
    "turkey-istanbul-cappadocia-guide": ["turkey-pamukkale-ephesus-izmir-guide"],
    "athens-santorini-5n7d-guide": ["turkey-pamukkale-ephesus-izmir-guide"],
    "egypt-cairo-luxor-tour-guide": [
        "turkey-pamukkale-ephesus-izmir-guide", "cape-town-south-africa-5n7d-table-mountain-guide"],
    "jordan-amman-petra-wadi-rum-5n7d-guide": ["turkey-pamukkale-ephesus-izmir-guide"],
    "dubrovnik-split-plitvice-croatia-course": ["turkey-pamukkale-ephesus-izmir-guide"],
    # 케이프타운
    "morocco-marrakech-fes-sahara-6n8d-guide": ["cape-town-south-africa-5n7d-table-mountain-guide"],
    "peru-lima-cusco-machu-picchu-5n7d-guide": ["cape-town-south-africa-5n7d-table-mountain-guide"],
    "international-driving-permit-guide": ["cape-town-south-africa-5n7d-table-mountain-guide"],
}

# v117·v118 신규 5편은 related 6·양방향 회귀 검증 대상이라 건드리지 않는다.
KEEP6 = {
    "germany-munich-neuschwanstein-romantic-road-guide", "los-angeles-3n4d-course-budget",
    "tromso-aurora-norway-3n4d-guide", "kenya-masai-mara-safari-6n8d-guide",
    "san-francisco-3n4d-course-budget", "yokohama-1n2d-minatomirai-daytrip-guide",
    "tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
    "orlando-5n7d-disney-universal-epic-guide", "hangzhou-2n3d-westlake-highspeed-rail-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v119pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v119pre")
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
        rec["read"] = 12
        g["guides"].append(rec)
    for src, dsts in BACK.items():
        if src not in known:
            print("  ! 없는 가이드:", src)
            continue
        for x in g["guides"]:
            if x["slug"] != src:
                continue
            rel = x.setdefault("related", [])
            orig_n = len(rel)
            for dst in dsts:
                if dst in rel:
                    rel.remove(dst)
                rel.insert(0, dst)
            cap = 6 if src in KEEP6 else max(6, min(orig_n, 8))
            if len(rel) > cap:
                del rel[cap:]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v119pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v119pre")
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
