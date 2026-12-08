#!/usr/bin/env python3
"""v104: 신규 가이드 5편(404→409)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v104_guides.py

주제는 기존 404편의 슬러그·seoTitle·키워드·본문을 전수 대조해 겹치지 않는 것으로 골랐다.
(밴쿠버·빅토리아 전용 글 0건 · 특별기내식 전용 글 0건 · 조호르바루 0건 · 설연휴/대체공휴일 0건 ·
 인천공항 '밤새기·샤워·수면' 전용 글 0건. 브리프의 푸켓 3박4일은 `phuket-3n4d-budget`(피피섬·빠통·예산)이
 이미 있어 제외했고, 인천공항 심야 리무진은 `incheon-airport-parking-bus`(§심야버스 4개 노선)와
 겹쳐 '수면·샤워' 중심으로 재구성하고 교통은 요약+링크로 줄였다.)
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
        "slug": "vancouver-victoria-4n5d-course-guide",
        "category": "미주",
        "navTitle": "밴쿠버·빅토리아 4박5일 — 페리 1시간 35분",
        "h1": "밴쿠버·빅토리아 4박 5일, <em>페리 1시간 35분</em>",
        "seoTitle": "밴쿠버·빅토리아 4박5일 2026 — 직항 9시간 45분·페리 22.05CAD·2인 304만 원 | 트립픽",
        "dek": "인천–밴쿠버 직항은 하루 4편·9시간 45분~10시간 5분, 12월 낮 최고 6.6도에 비 온 날 20.5일입니다. 밴쿠버→빅토리아는 페리 성인 22.05캐나다달러, 부차트 가든 41캐나다달러. 2인 4박 5일을 확인값으로 계산했습니다.",
        "desc": "밴쿠버·빅토리아 4박5일 총정리. 인천 직항 4편 9시간 45분, eTA 7캐나다달러, Canada Line 10.70캐나다달러, BC페리 성인 22.05·차+운전자 115.50캐나다달러, 캐필라노 75·그라우스 89·부차트 41캐나다달러, 숙소 1박 3만~25만 원, 2인 304만~324만 원. 2026-12-08 확인.",
        "keywords": "밴쿠버 여행, 밴쿠버 4박5일, 빅토리아 여행, 캐나다 eTA, BC페리 요금, 부차트 가든, 캐필라노 현수교, 그라우스산, 스탠리파크, 밴쿠버 경비",
        "image": "images/v104/vancouver-victoria-4n5d-course-guide.jpg",
        "ogImage": "images/og/v104-vancouver-og.jpg",
        "imageAlt": "밴쿠버 스탠리파크 해안 산책로",
        "imageCredit": "사진: Dietmar Rabich / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-powerbank-spidy", "cp-neckpillow-rango"],
        "related": ["canada-banff-rockies-course", "us-east-canada-10d", "new-york-4n5d-course-budget",
                    "flight-layover-transit-tips-guide", "travel-insurance-guide",
                    "first-overseas-trip-preparation-guide"],
        "ctaTitle": "밴쿠버 항공·숙소 비교",
        "ctaText": "12월 초와 연말은 같은 좌석도 값이 다릅니다. 날짜를 3일 단위로 바꿔 항공을 잡고, 4박 중 2박만 다운타운에 두세요.",
        "fxNote": "2026-12-08 확인 · 1캐나다달러=922.51원 · TransLink·BC페리·캐필라노·그라우스·부차트 공식 요금",
        "faq": [
            ["인천에서 밴쿠버까지 얼마나 걸리나요?",
             "직항 평균 9시간 45분~10시간 5분이고 하루 4편입니다. 대한항공 KE071이 18:15(11:00 도착), 에어캐나다 AC064가 18:55(11:45), 티웨이 TW531이 20:40(13:45, 화·목·토·일), KE075가 22:55(15:40)에 뜹니다. 주 24편입니다."],
            ["캐나다 입국에 비자가 필요한가요?",
             "한국 여권은 관광 비자가 필요 없고 eTA만 받으면 됩니다. 캐나다 정부 공식 사이트에서 7캐나다달러(약 6,458원)를 내고 신청하며, 대부분 몇 분 안에 승인됩니다. 항공권을 끊기 전에 신청하세요."],
            ["빅토리아는 어떻게 가나요?",
             "BC페리 Tsawwassen–Swartz Bay 노선으로 1시간 35분입니다. 성인 편도 21캐나다달러에 5% 유류할증이 붙어 22.05캐나다달러, 차와 운전자는 110캐나다달러(할증 포함 115.50)입니다. 첫 배 07:00, 막배 21:00이고 하루 11~12편입니다."],
            ["부차트 가든은 언제 가야 하나요?",
             "12월 1일~1월 6일은 15:00에 열어 21:00에 닫고 성인 41캐나다달러(세금 포함)입니다. 1월 7~17일은 10:00~16:30에 성인 25.20캐나다달러이고, 1월 18~31일은 직원 휴무로 닫습니다. 12월에는 오후 일정으로 넣으세요."],
            ["2인 4박 5일 경비는 얼마인가요?",
             "항공 1인 90만 원을 가정하면 2인 304만~324만 원입니다. 숙소 4박 41만~61만 원(1박 10만~15만 원), 페리 왕복 81,366원, 캐필라노와 부차트 입장료 220,942원, 식사 50만 원을 포함한 값입니다."],
        ],
    },
    {
        "slug": "airline-special-meal-request-guide",
        "category": "준비물·경비",
        "navTitle": "특별기내식 — 출발 24시간 전 무료",
        "h1": "특별기내식, <em>출발 24시간 전</em>이면 무료",
        "seoTitle": "특별기내식 신청 2026 — 대한항공 24시간·공동운항 48시간·LCC 72시간 총정리 | 트립픽",
        "dek": "저염식·채식·어린이식은 추가 요금이 없고 일반식보다 먼저 나옵니다. 대한항공·아시아나는 출발 24시간 전, 공동운항 48시간, 에어프레미아 영업일 48시간, 진에어 48시간, 티웨이 3일, 제주항공 72시간. 코드와 함정까지 정리했습니다.",
        "desc": "특별기내식 신청 총정리. 대한항공·아시아나 출발 24시간 전 무료, 공동운항 48시간, 에어프레미아 영업일 48시간, 진에어 48시간, 티웨이 3일, 제주항공 72시간. AVML·VGML·LSML·GFML·CHML 코드와 유아·어린이식 연령 기준, 알레르기 주의. 2026-12-08 확인.",
        "keywords": "특별기내식, 기내식 신청, 채식 기내식, 저염식 기내식, 어린이 기내식, 유아식 신청, 대한항공 특별기내식, 아시아나 특별기내식, 진에어 사전주문 기내식, 기내식 코드",
        "image": "images/v104/airline-special-meal-request-guide.jpg",
        "ogImage": "images/og/v104-meal-og.jpg",
        "imageAlt": "항공사 기내식 트레이",
        "imageCredit": "사진: User:Mattes / Wikimedia Commons, Public domain",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-neckpillow-rango", "cp-sleepmask-slipfit", "cp-powerbank-spidy", "cp-washbag-bromi"],
        "related": ["airplane-seat-upgrade-mileage-lounge-guide", "airline-seat-selection-tips-guide",
                    "flight-layover-transit-tips-guide", "packing-powerbank-liquid",
                    "travel-medication-rules-guide", "kids-family-travel-flight-tips-guide"],
        "ctaTitle": "노선별 기내식 서비스 확인",
        "ctaText": "같은 항공사라도 단거리와 해외 출발편은 메뉴가 다릅니다. 예약 전에 노선과 운항사를 함께 확인하세요.",
        "fxNote": "2026-12-08 확인 · 대한항공·아시아나항공·에어프레미아·진에어·티웨이항공 공식 안내",
        "faq": [
            ["특별기내식은 돈을 내나요?",
             "대한항공·아시아나항공은 운임에 기내식이 포함돼 있어 무료입니다. 제주항공·진에어·티웨이항공은 기내식을 유료 사전 주문 상품으로 운영하므로 돈을 냅니다. 다만 티웨이항공의 유럽·시드니·밴쿠버 등 장거리 노선은 2식이 무상 제공됩니다."],
            ["언제까지 신청해야 하나요?",
             "대한항공·아시아나는 출발 24시간 전, 대한항공 공동운항편은 48시간 전, 에어프레미아는 영업일 기준 48시간 전입니다. 진에어 48시간, 티웨이항공 3일, 제주항공 72시간 전까지입니다. 영업일 기준은 주말이 끼면 실제 마감이 더 빨라집니다."],
            ["채식은 어떤 걸 골라야 하나요?",
             "달걀·유제품을 먹으면 서양식 채식(VLML), 먹지 않으면 순수 채식(VGML)입니다. 아시아식 매운 채식은 AVML입니다. ‘채식’이라고만 말하면 원치 않는 트레이가 나올 수 있으니 예약 화면에서 코드를 지정하세요."],
            ["유아식과 어린이식은 어떻게 다른가요?",
             "유아식은 만 2세 미만 이유식 단계, 어린이식은 만 2~12세용입니다. 기준일은 탑승일이라 생일이 여행 기간에 끼면 출국편과 귀국편 자격이 달라집니다. 요람은 11kg·75cm 이하이고 출발 48시간 전에 따로 신청해야 합니다."],
            ["신청한 기내식을 기내에서 바꿀 수 있나요?",
             "바꿀 수 없습니다. 한 번 지정하면 해당 구간의 모든 식사가 같은 기준으로 나오고, 기내에서 일반식으로 교체되지 않습니다. 출발 전에 항공사 예약조회에서 취소·재신청해야 합니다."],
        ],
    },
    {
        "slug": "singapore-johor-bahru-1n2d-guide",
        "category": "동남아",
        "navTitle": "싱가포르→조호르바루 1박2일 — 육로 국경",
        "h1": "싱가포르→조호르바루 1박 2일, <em>육로 국경 넘기</em>",
        "seoTitle": "싱가포르 조호르바루 1박2일 2026 — CW1 2.60S$·레고랜드 205링깃·MDAC | 트립픽",
        "dek": "크란지에서 CW1 2.60싱가포르달러면 라킨까지, 우드랜즈에서는 셔틀 테브라우 5싱가포르달러로 5분입니다. 레고랜드는 1일 테마파크 성인 205링깃. MDAC(육로)와 컨택트리스 결제까지 1박 2일로 정리했습니다.",
        "desc": "싱가포르→조호르바루 1박2일. CW1 2.60싱가포르달러, 셔틀 테브라우 5싱가포르달러·5분, MDAC 3일 이내 무료, 레고랜드 테마파크 성인 205링깃, 숙소 1박 2만 7,662원부터, 2인 32만~45만 원. 2026-12-08 확인.",
        "keywords": "조호르바루 여행, 싱가포르 조호르바루, 육로 국경, CW1 버스, 셔틀 테브라우, 레고랜드 말레이시아 입장권, MDAC, JB 센트럴, KSL 호텔, 싱가포르 1박2일",
        "image": "images/v104/singapore-johor-bahru-1n2d-guide.jpg",
        "ogImage": "images/og/v104-johor-og.jpg",
        "imageAlt": "레고랜드 말레이시아 리조트 입구",
        "imageCredit": "사진: Mohd Fazlin Mohd Effendy Ooi / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-powerbank-spidy", "cp-bostonbag-mongddang"],
        "related": ["singapore-3n4d-course-budget", "malaysia-kuala-lumpur-2n3d-guide",
                    "singapore-changi-jewel-rain-vortex-guide", "singapore-travel-tips-etiquette-fine-guide",
                    "visa-free-stay-duration-guide", "entry-immigration-guide"],
        "ctaTitle": "조호르바루·싱가포르 숙소 비교",
        "ctaText": "같은 1박이라도 조호르바루는 싱가포르의 3분의 1입니다. 두 도시를 나란히 놓고 총액으로 비교하세요.",
        "fxNote": "2026-12-08 확인 · 1링깃=315.26원 · 1싱가포르달러=1,015.23원 · LTA·KTMB·레고랜드 공식",
        "faq": [
            ["싱가포르에서 조호르바루까지 얼마나 걸리나요?",
             "크란지 MRT에서 CW1으로 라킨까지 40~90분, 우드랜즈에서 셔틀 테브라우로 JB 센트럴까지 약 5분입니다. 버스는 국경에서 두 번 내려 심사하므로 시간대에 따라 3시간까지 늘어납니다."],
            ["MDAC는 꼭 내야 하나요?",
             "한국 여권은 말레이시아 90일 무비자이지만 MDAC(전자 입국신고)는 필요합니다. 육로 국경에도 적용되고, 도착 3일 이내에 무료로 제출하며 여행 수단을 ‘LAND’로 골라야 합니다. 국경을 넘을 때마다 새로 제출하는 것이 원칙입니다."],
            ["버스 요금을 현금으로 낼 수 있나요?",
             "코즈웨이링크(CW)는 2026년 10월 1일부터 현금을 받지 않습니다. 만자링크, 컨택트리스 비자·마스터카드, 해당 정류장의 이지링크, 루고 QR 중 하나가 필요합니다."],
            ["레고랜드 입장권은 얼마인가요?",
             "1일 테마파크가 성인 205링깃(약 64,629원), 아동·경로 175링깃입니다. 테마파크+SEA LIFE는 285링깃, 3개 파크 콤보는 345링깃이고 만 3세 미만은 무료입니다. 홈페이지의 ‘RM69부터’는 수족관 온라인 요금이라 테마파크와 다릅니다."],
            ["1박 2일 2인 경비는 얼마인가요?",
             "국경 버스·기차 15,400원, 숙소 3만~6만 원, 레고랜드 129,258원, 그랩 4회 31,526~44,136원, 식사 16만 원으로 32만~45만 원입니다. 레고랜드를 빼면 20만 원 아래로 내려갑니다."],
        ],
    },
    {
        "slug": "seollal-2027-overseas-trip-guide",
        "category": "계절·월별",
        "navTitle": "2027 설연휴 — 2월 6~9일·연차 3일이면 9일",
        "h1": "2027 설연휴 해외여행, <em>2월 6~9일</em>",
        "seoTitle": "2027 설연휴 해외여행 2026 — 2월 6~9일·일본 32.6%·인천공항 24.7만 | 트립픽",
        "dek": "2027년 설날은 2월 7일, 연휴는 2월 6~9일이고 2월 9일이 대체공휴일입니다. 연차 3일이면 2월 14일까지 9일. 설 연휴 출발 예약은 일본 32.6%·동남아 31.7%·중국 13.8%로 몰립니다.",
        "desc": "2027 설연휴 해외여행 총정리. 설날 2/7, 연휴 2/6~9(대체공휴일 2/9), 연차 3일이면 9일. 설 연휴 예약 일본 32.6%·동남아 31.7%·중국 13.8%, 1분기 예약 +28.7%, 지난 설 인천공항 일평균 23만 1,010명·최다 24만 7,104명, 2인 3박4일 154만~236만 원. 2026-12-08 확인.",
        "keywords": "2027 설연휴, 설날 연휴, 2월 6일, 대체공휴일 2월 9일, 설 연휴 해외여행, 2월 해외여행지, 인천공항 설 연휴, 설 연휴 항공권, 연차 3일 9일, 설날 여행",
        "image": "images/v104/seollal-2027-overseas-trip-guide.jpg",
        "ogImage": "images/og/v104-seollal-og.jpg",
        "imageAlt": "설날 세배를 하는 가족",
        "imageCredit": "사진: Korea.net / Korean Culture and Information Service / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-compress-urbantrip", "cp-carrier-botn-20", "cp-passport-reindeer", "cp-luggagescale-homeplanet"],
        "related": ["winter-travel-destinations", "winter-december-best6", "overseas-trip-budget-tiers-guide",
                    "first-overseas-trip-preparation-guide", "airport-checkin-customs-guide",
                    "incheon-airport-overnight-sleep-shower-guide"],
        "ctaTitle": "설 연휴 항공·숙소",
        "ctaText": "2월 6일 출발과 2월 9일 귀국은 값이 가장 높습니다. 하루만 옮겨도 총액이 달라집니다.",
        "fxNote": "2026-12-08 확인 · 우주항공청 2027 월력요항·인천국제공항공사·여행사 예약 집계",
        "faq": [
            ["2027년 설날과 연휴는 언제인가요?",
             "설날은 2월 7일(일)이고 연휴는 2월 6일(토)~2월 9일(화) 나흘입니다. 설날이 일요일과 겹쳐 2월 9일이 대체공휴일이 됐습니다. 2월 10~12일 연차 3일을 더하면 2월 14일까지 9일을 쉴 수 있습니다."],
            ["설 연휴에 어디로 가장 많이 가나요?",
             "2027년 설 연휴 출발 예약은 일본 32.6%, 동남아 31.7%, 중국 13.8% 순이고 세 지역이 약 78%입니다. 1분기 전체로는 동남아 38.9%, 일본 26.4%, 중국 18.7% 순이며 일본+중국 합산이 45.1%로 동남아를 앞섰습니다."],
            ["인천공항은 얼마나 붐비나요?",
             "2026년 설 연휴(2월 13~18일)에 6일간 138만 6,057명, 하루 평균 23만 1,010명을 처리했습니다. 2월 14일에는 24만 7,104명으로 개항 이후 최다를 기록했습니다. 출국은 3시간이 아니라 3시간 30분 전에 도착하는 기준으로 잡으세요."],
            ["항공권은 언제 예약하는 게 좋나요?",
             "12월에 비교해 1월 초에 확정하는 편이 낫습니다. 2027년 1분기 예약은 전년보다 28.7% 늘어 좌석이 빨리 닫히고, 1월 중순부터는 남은 좌석만 비싸게 풀립니다. 숙소는 취소 가능 조건으로 먼저 잡으세요."],
            ["2인 3박 4일 경비는 얼마인가요?",
             "일본·동남아는 154만~236만 원, 괌·사이판은 215만~320만 원으로 계산됩니다. 항공 2인 90만~130만 원, 숙소 3박 24만~54만 원, 식사 32만 원을 가정한 값입니다."],
        ],
    },
    {
        "slug": "incheon-airport-overnight-sleep-shower-guide",
        "category": "준비물·경비",
        "navTitle": "인천공항 밤새기 — 다락휴 3시간 32,000원",
        "h1": "인천공항에서 밤새기, <em>다락휴 3시간 32,000원</em>",
        "seoTitle": "인천공항 밤새기 2026 — 다락휴 32,000원·스파앳홈 12,000원·샤워실·막차 | 트립픽",
        "dek": "다락휴는 3시간 32,000원·12시간 69,000원이고 2027년 1월 18일부터 T1은 리뉴얼로 예약을 받지 않습니다. 스파앳홈 사우나는 24시간 12,000원, 면세구역 샤워실은 05~23시. 막차와 심야버스까지 정리했습니다.",
        "desc": "인천공항 밤새기 총정리. 다락휴 T1·T2 3시간 32,000원·12시간 69,000원, T1 2027-01-18부터 예약 불가, 스파앳홈 24시간 샤워·입욕 12,000원, T2 샤워 단독 10,000원, 유료 샤워실 05~23시 30분, 공항철도 막차 T1 23:38·첫차 05:14, 2인 32만~45만 원. 2026-12-08 확인.",
        "keywords": "인천공항 밤새기, 인천공항 다락휴, 다락휴 요금, 스파앳홈, 스파온에어, 인천공항 샤워실, 인천공항 수면실, 냅존, 공항철도 막차, 새벽 비행기",
        "image": "images/v104/incheon-airport-overnight-sleep-shower-guide.jpg",
        "ogImage": "images/og/v104-overnight-og.jpg",
        "imageAlt": "인천공항 제1터미널 출국장",
        "imageCredit": "사진: Arne Müseler / Wikimedia Commons, CC BY-SA 3.0 de",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-sleepmask-slipfit", "cp-neckpillow-rango", "cp-washbag-bromi", "cp-powerbank-spidy"],
        "related": ["incheon-airport-parking-bus", "incheon-airport-terminal1-vs-terminal2-guide",
                    "incheon-airport-smartpass-lounge", "flight-layover-transit-tips-guide",
                    "first-overseas-trip-preparation-guide", "seollal-2027-overseas-trip-guide"],
        "ctaTitle": "새벽 출발 전 숙소 비교",
        "ctaText": "공항 안 3시간과 공항 밖 1박을 같은 기준으로 놓고, 이동 시간까지 더해 비교하세요.",
        "fxNote": "2026-12-08 확인 · 인천국제공항공사 시설 안내·운영사 요금표·공항철도 시간표",
        "faq": [
            ["다락휴 요금은 얼마인가요?",
             "낮(Day Use) 3시간 기준 싱글 32,000원, 싱글+샤워 38,000원, 더블 41,000원, 더블+샤워 48,000원입니다. 밤(Overnight)은 입실부터 12시간으로 싱글 69,000원, 싱글+샤워 79,000원, 더블 85,000원, 더블+샤워 94,000원이고 추가 1시간은 10,000원입니다."],
            ["2027년에도 다락휴를 쓸 수 있나요?",
             "T1 다락휴는 2027년 1월 18일부터 리뉴얼로 예약을 받지 않습니다. T2 다락휴는 정상 운영하므로, 1월 중순 이후 T1에서 출발한다면 T2로 가거나 공항 밖 숙소를 잡아야 합니다. 두 터미널은 셔틀로 15~20분 걸립니다."],
            ["샤워만 할 수 있는 곳이 있나요?",
             "세 곳입니다. 면세구역 4층 유료 샤워실(05~23시, 30분, 수건 포함)은 출국심사 후에만 갈 수 있고, 스파앳홈은 12,000원에 2시간 사우나까지 쓸 수 있습니다. T2 다락휴는 비투숙객 샤워만 1시간 10,000원이고 T1은 단독 샤워가 없습니다."],
            ["밤 도착인데 서울로 갈 수 있나요?",
             "공항철도 서울역행 막차는 T1 23:38, T2 23:32이고 그 뒤 열차는 디지털미디어시티까지만 갑니다. 자정 이후에는 심야버스 N6000(강남) 17,000원, N6701(서울역) 18,000원이 있고, 새벽 2~3시대는 배차가 1시간 30분~2시간 벌어집니다."],
            ["출국심사 후에 잘 곳이 있나요?",
             "무료 냅존·릴렉스존이 T1 4층 면세구역 동·서편에 24시간 열려 있고, 스카이허브 라운지도 24시간입니다(21:30~22:00 브레이크). 환승객이라면 4층 11번 게이트 부근 환승호텔을 확인하세요."],
        ],
    },
]

BACK = {
    "canada-banff-rockies-course": ["vancouver-victoria-4n5d-course-guide"],
    "us-east-canada-10d": ["vancouver-victoria-4n5d-course-guide"],
    "new-york-4n5d-course-budget": ["vancouver-victoria-4n5d-course-guide"],
    "airplane-seat-upgrade-mileage-lounge-guide": ["airline-special-meal-request-guide"],
    "airline-seat-selection-tips-guide": ["airline-special-meal-request-guide"],
    "travel-medication-rules-guide": ["airline-special-meal-request-guide"],
    "kids-family-travel-flight-tips-guide": ["airline-special-meal-request-guide"],
    "flight-layover-transit-tips-guide": ["airline-special-meal-request-guide", "incheon-airport-overnight-sleep-shower-guide", "vancouver-victoria-4n5d-course-guide"],
    "packing-powerbank-liquid": ["airline-special-meal-request-guide"],
    "singapore-3n4d-course-budget": ["singapore-johor-bahru-1n2d-guide"],
    "malaysia-kuala-lumpur-2n3d-guide": ["singapore-johor-bahru-1n2d-guide"],
    "singapore-changi-jewel-rain-vortex-guide": ["singapore-johor-bahru-1n2d-guide"],
    "singapore-travel-tips-etiquette-fine-guide": ["singapore-johor-bahru-1n2d-guide"],
    "visa-free-stay-duration-guide": ["singapore-johor-bahru-1n2d-guide"],
    "entry-immigration-guide": ["singapore-johor-bahru-1n2d-guide"],
    "winter-travel-destinations": ["seollal-2027-overseas-trip-guide"],
    "winter-december-best6": ["seollal-2027-overseas-trip-guide"],
    "overseas-trip-budget-tiers-guide": ["seollal-2027-overseas-trip-guide"],
    "airport-checkin-customs-guide": ["seollal-2027-overseas-trip-guide"],
    "first-overseas-trip-preparation-guide": ["seollal-2027-overseas-trip-guide", "incheon-airport-overnight-sleep-shower-guide", "vancouver-victoria-4n5d-course-guide"],
    "travel-insurance-guide": ["vancouver-victoria-4n5d-course-guide"],
    "incheon-airport-parking-bus": ["incheon-airport-overnight-sleep-shower-guide"],
    "incheon-airport-terminal1-vs-terminal2-guide": ["incheon-airport-overnight-sleep-shower-guide"],
    "incheon-airport-smartpass-lounge": ["incheon-airport-overnight-sleep-shower-guide"],
}

EXTRA = {
    "vancouver-victoria-4n5d-course-guide": {"hub": None, "regions": ["etc"], "tags": ["장거리", "경비"], "stayRegions": []},
    "airline-special-meal-request-guide": {"hub": None, "regions": ["etc"], "tags": ["항공", "준비"], "stayRegions": []},
    "singapore-johor-bahru-1n2d-guide": {"hub": None, "regions": ["sg", "my"], "tags": ["국경", "1박2일"], "stayRegions": ["singapore"]},
    "seollal-2027-overseas-trip-guide": {"hub": None, "regions": ["etc"], "tags": ["시즌", "경비"], "stayRegions": []},
    "incheon-airport-overnight-sleep-shower-guide": {"hub": None, "regions": ["kr"], "tags": ["공항", "준비"], "stayRegions": ["seoul"]},
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v104pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v104pre")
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
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v104pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v104pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 싱가포르 허브에 조호르바루 글을 넣는다(허브 → 글 내부 링크)
    hp = DATA / "city_hubs.json"
    data = json.loads(hp.read_text(encoding="utf-8"))
    for hub in data["cities"]:
        if hub["slug"] == "singapore":
            lst = hub.setdefault("guides", [])
            if "singapore-johor-bahru-1n2d-guide" not in lst:
                lst.insert(0, "singapore-johor-bahru-1n2d-guide")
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
