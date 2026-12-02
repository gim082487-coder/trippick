#!/usr/bin/env python3
"""v83: 신규 가이드 8편의 guides.json·guide_extra.json 항목을 추가하고 related 역링크를 건다.

    python3 tools/apply_v83_guides.py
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
        "slug": "tokyo-subway-pass-vs-suica-guide",
        "category": "일본",
        "navTitle": "스이카·PASMO vs 지하철 패스",
        "h1": "스이카로 탈까, <em>패스로 탈까</em> — 3월 14일 인상 후",
        "seoTitle": "도쿄 스이카·PASMO vs 지하철 패스 — 본전 계산 | 트립픽",
        "dek": "2026년 3월 14일부터 24·48·72시간권이 1,000·1,500·2,000엔입니다. 하루 3.8회면 72시간권 본전이고, 야마노테선·유리카모메는 스이카로 타야 합니다.",
        "desc": "도쿄 지하철 패스 2026년 인상 후 가격과 스이카를 비교했습니다. 13개 노선 범위, 본전 승차 횟수, 공항 교통, Welcome Suica와 QR 개찰까지 실제 요금으로 정리.",
        "keywords": "도쿄 지하철 패스 가격, Tokyo Subway Ticket 2026, 도쿄 스이카 패스 비교, 72시간권 본전, 도쿄메트로 24시간권 700엔, 유리카모메 요금, 나리타 스카이라이너, Welcome Suica",
        "image": "images/v83/tokyo-subway-pass-vs-suica-guide.jpg",
        "ogImage": "images/og/v83-tokyo-og.jpg",
        "imageAlt": "도쿄 지하철 긴자선 열차와 개찰구",
        "imageCredit": "사진: Wikimedia Commons, CC BY-SA",
        "toolHub": "tokyo",
        "tours": [],
        "essentials": ["tokyo-metro-pass", "tokyo-skyliner", "cp-powerbank-spidy"],
        "related": ["tokyo-subway-ticket", "japan-ic-card", "tokyo-3n4d-course-budget",
                    "tokyo-kamakura-enoshima-daytrip", "japan-shinkansen-jr-pass-guide", "japan-esim",
                    "tokyo-disney-parks"],
        "ctaTitle": "도쿄 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 도쿄 항공과 야마노테 안쪽 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 829.66원(2026-12-02 고시)",
        "faq": [
            ["2026년 도쿄 지하철 패스는 얼마인가요?",
             "24시간권 1,000엔, 48시간권 1,500엔, 72시간권 2,000엔입니다. 2026년 3월 14일부터 적용됐고, 어린이는 반액(500·750·1,000엔)입니다."],
            ["72시간권은 몇 번 타면 본전인가요?",
             "1회 178엔(메트로 IC 기본운임) 기준 하루 3.8회, 3일 12회입니다. 2,000엔 ÷ 3일 = 667엔이라 하루 4회만 타도 남습니다."],
            ["야마노테선도 탈 수 있나요?",
             "아닙니다. 패스는 도쿄메트로 9개 노선과 도에이 4개 노선만 됩니다. JR 야마노테선, 사철(오다큐·게이오·도큐 등), 유리카모메는 별도 요금입니다."],
            ["스이카 카드는 지금 살 수 있나요?",
             "네. 무기명 스이카·PASMO는 2025년 3월 1일부터 판매를 재개했습니다. 보증금 500엔이 포함되고, Welcome Suica는 보증금 없이 28일간 쓸 수 있습니다."],
            ["공항에 도착하자마자 패스를 켜도 되나요?",
             "권하지 않습니다. 나리타·하네다에서 시내로 가는 게이세이·게이큐·모노레일은 패스 대상이 아니라, 첫날 밤에 켜면 시간만 흐릅니다. 시내에 도착한 뒤 첫 개찰에서 켜세요."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "paris-museum-pass-vs-individual-tickets-guide",
        "category": "유럽·장거리",
        "navTitle": "파리 뮤지엄패스 vs 개별권",
        "h1": "뮤지엄패스는 <em>85·105·125유로</em>, 62유로는 옛날 값",
        "seoTitle": "파리 뮤지엄패스 2026 — 2일 85유로 본전 계산 | 트립픽",
        "dek": "2026년 뮤지엄패스는 2일 85·4일 105·6일 125유로입니다. 루브르 비유럽 32유로, 생트샤펠 22유로라 2일권은 4곳부터 본전입니다.",
        "desc": "파리 뮤지엄패스 2026년 가격과 개별 입장권을 비교했습니다. 루브르 32유로·오르세 16유로·베르사유 35유로 기준 본전 계산, 시간대 예약, 무료 입장까지 정리.",
        "keywords": "파리 뮤지엄패스 가격 2026, 뮤지엄패스 2일 85유로, 루브르 입장료 32유로, 오르세 16유로, 베르사유 파스포르 35유로, 생트샤펠 22유로, 파리 박물관 예약",
        "image": "images/v83/paris-museum-pass-vs-individual-tickets-guide.jpg",
        "ogImage": "images/og/v83-paris-og.jpg",
        "imageAlt": "파리 루브르 박물관 유리 피라미드",
        "imageCredit": "사진: Wikimedia Commons, CC BY-SA",
        "toolHub": "paris",
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-waterproof-sinji"],
        "related": ["paris-metro-navigo-guide", "paris-4n5d-budget", "paris-mont-saint-michel-giverny",
                    "paris-disneyland-ticket-transfer-guide", "europe-train-eurail-vs-point", "europe-shopping-tax-refund"],
        "ctaTitle": "파리 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 파리 항공과 1~6구 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "유로 기준 · 1유로 = 1,445.09원(2026-12-02 고시)",
        "faq": [
            ["2026년 파리 뮤지엄패스 가격은 얼마인가요?",
             "2일권 85유로, 4일권 105유로, 6일권 125유로입니다. 2024년의 62·77·92유로에서 크게 올랐습니다."],
            ["2일권은 몇 곳을 가야 본전인가요?",
             "한국인(비유럽) 성인 기준 4곳입니다. 루브르 32 + 오르세 16 + 생트샤펠 22 + 개선문 16 = 86유로로, 2일권 85유로와 거의 같습니다."],
            ["루브르 입장료는 얼마인가요?",
             "2026년 1월 14일부터 유럽 거주자 22유로, 비유럽 방문자 32유로입니다. 만 18세 미만은 무료입니다."],
            ["패스가 있어도 예약해야 하나요?",
             "네. 루브르, 베르사유, 생트샤펠, 오르세는 패스 소지자도 무료 시간대 예약이 필요합니다. 예약 없이 가면 입장이 거절될 수 있습니다."],
            ["아이와 함께면 패스를 사야 하나요?",
             "만 18세 미만은 국립 박물관이 무료라 아이 패스는 필요 없습니다. 성인만 사면 되고, 유럽 거주 만 26세 미만도 무료입니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "singapore-sentosa-universal-studios-guide",
        "category": "동남아",
        "navTitle": "센토사·유니버설 스튜디오",
        "h1": "센토사 입장은 <em>4달러</em>, USS는 76~89달러",
        "seoTitle": "싱가포르 센토사·USS — 입장 4달러·익스프레스 140 | 트립픽",
        "dek": "센토사 모노레일은 4달러(왕복 무료), USS 성인 1일권은 76~89달러입니다. 익스프레스는 12월 18~31일 140달러, 루지 4회는 34달러입니다.",
        "desc": "싱가포르 센토사와 유니버설 스튜디오를 2026년 요금으로 계산했습니다. 모노레일·케이블카·USS 날짜별 가격·익스프레스·루지·하루 동선과 2인 예산까지.",
        "keywords": "싱가포르 센토사 입장료, USS 입장권 가격 2026, 유니버설 스튜디오 익스프레스, 센토사 모노레일 4달러, 싱가포르 케이블카 스카이패스, 스카이라인 루지 가격, 센토사 하루 일정",
        "image": "images/v83/singapore-sentosa-universal-studios-guide.jpg",
        "ogImage": "images/og/v83-singapore-og.jpg",
        "imageAlt": "센토사 유니버설 스튜디오 입구와 지구본",
        "imageCredit": "사진: Wikimedia Commons, CC BY-SA",
        "toolHub": "singapore",
        "tours": [],
        "essentials": ["sg-uss-ticket", "sg-esim-trip-46011732", "cp-powerbank-spidy"],
        "related": ["singapore-3n4d-course-budget", "malaysia-penang-ipoh-langkawi-course",
                    "thailand-cities-comparison-guide", "bali-driver-nusa-penida-guide",
                    "hongkong-macau-3n4d-course", "travel-card-fees-comparison"],
        "ctaTitle": "싱가포르 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 싱가포르 항공과 센토사·시내 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "싱가포르달러 기준 · 1달러 = 1,027.75원(2026-12-02 고시)",
        "faq": [
            ["센토사 입장료는 얼마인가요?",
             "센토사 익스프레스 모노레일이 4싱가포르달러입니다. 섬 안 이동과 귀환은 무료이고, 보드워크로 걸으면 입장료가 없습니다."],
            ["유니버설 스튜디오 입장권은 얼마인가요?",
             "성인 1일권이 비수기 76달러, 12월 성수기 89달러입니다. 어린이(4~12세)는 날짜와 상관없이 69달러이고, 날짜 지정권이라 재입장은 안 됩니다."],
            ["익스프레스 패스는 꼭 사야 하나요?",
             "12월 18~31일처럼 붐비는 날은 140달러까지 오르지만 대기를 크게 줄여 줍니다. 평일 비수기에는 대기가 20~40분이라 없어도 됩니다."],
            ["루지 티켓은 몇 회가 남나요?",
             "4회 스마트세이버가 34달러로 1회당 8.5달러입니다. 2회 에센셜은 33달러로 1회당 16.5달러라, 4회권이 남습니다."],
            ["케이블카는 어떤 표를 사야 하나요?",
             "마운트페버선 왕복 33달러, 두 선을 다 타는 스카이패스가 35달러입니다. 섬 안에서 임비아와 실로소를 오갈 계획이면 스카이패스가 낫습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "osaka-hankyu-hanshin-pass-vs-icoca-guide",
        "category": "일본",
        "navTitle": "한큐·한신 패스 vs 이코카",
        "h1": "700엔 한큐 패스는 <em>없습니다</em>, 지금은 1,300엔",
        "seoTitle": "한큐·한신 패스 vs 이코카 — 1,300엔 본전 계산 | 트립픽",
        "dek": "한큐 투어리스트 패스 700엔은 단종됐고 2026년은 1,300엔 디지털입니다. 교토 왕복 820엔, 고베 왕복 660엔이라 한 도시면 이코카가 낫습니다.",
        "desc": "오사카 한큐·한신 패스와 이코카를 2026년 요금으로 비교했습니다. 700엔 패스 단종, 1,300·1,600엔 본전 계산, 교토·고베 구간 요금, 디지털 티켓 주의까지.",
        "keywords": "한큐 투어리스트 패스 단종, 한큐 1데이 패스 1300엔, 한큐한신 1데이 패스, 한신 투어리스트 패스 700엔, 오사카 교토 왕복 820엔, 이코카 보증금, 간사이 레일웨이 패스 라이트",
        "image": "images/v83/osaka-hankyu-hanshin-pass-vs-icoca-guide.jpg",
        "ogImage": "images/og/v83-osaka-og.jpg",
        "imageAlt": "오사카 우메다 한큐 전철 승강장",
        "imageCredit": "사진: Wikimedia Commons, CC BY-SA",
        "toolHub": "osaka",
        "tours": [],
        "essentials": ["osaka-amazing-pass", "jp-esim-usimsa-3d", "cp-powerbank-spidy"],
        "related": ["osaka-amazing-pass", "osaka-kyoto-3n4d", "osaka-kobe-nara-daytrip-guide",
                    "kyoto-arashiyama-fushimi-inari-1day-course", "japan-ic-card", "japan-shinkansen-jr-pass-guide"],
        "ctaTitle": "오사카 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 간사이 항공과 우메다·난바 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 829.66원(2026-12-02 고시)",
        "faq": [
            ["한큐 투어리스트 패스 700엔은 아직 있나요?",
             "없습니다. 2026년도판은 성인 전용 한큐 1데이 패스 1,300엔(QR 디지털)이고, 2일권은 판매하지 않습니다."],
            ["교토 당일치기는 패스가 이득인가요?",
             "아닙니다. 우메다~가와라마치 왕복이 820엔이라 1,300엔 패스보다 이코카가 480엔 쌉니다."],
            ["패스가 이기는 날은 언제인가요?",
             "교토와 고베를 하루에 도는 날입니다. 아라시야마 410 + 가와라마치 240 + 산노미야 640 + 우메다 330 = 1,620엔으로, 1,300엔 패스가 320엔 이깁니다."],
            ["한신 투어리스트 패스 500엔은요?",
             "한신 투어리스트 패스는 2024년 3월 31일 판매가 끝났습니다. 지금은 한큐·한신 1데이 패스 1,600엔이나 한신·산요 시사이드 QR 1day 2,350엔을 씁니다."],
            ["아이와 함께면 패스가 유리한가요?",
             "한큐 패스는 성인 전용이라 아이 요금이 없습니다. 아이는 이코카 어린이 카드나 어린이 승차권이 낫습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "guam-saipan-rental-car-license-guide",
        "category": "대만·괌",
        "navTitle": "괌·사이판 렌터카",
        "h1": "한국 면허로 <em>30일</em>, 최고 속도는 45mph",
        "seoTitle": "괌·사이판 렌터카 — 한국 면허 30일·45mph | 트립픽",
        "dek": "괌·사이판은 한국 면허로 입국일부터 30일 운전할 수 있습니다. 최고 속도 45mph, 스쿨버스는 양방향 정지, CDW는 하루 17~22달러입니다.",
        "desc": "괌·사이판 렌터카를 법 조항과 실제 요금으로 정리했습니다. 한국 면허 30일, 국제면허 필요 여부, CDW·ZDW·NOC 보험, 스쿨버스·속도 규칙, 5일 예산까지.",
        "keywords": "괌 렌터카 한국 면허, 사이판 운전면허 30일, 괌 국제면허증 필요, 괌 45mph 속도, 스쿨버스 정지 규칙, 괌 렌터카 보험 CDW, 사이판 렌터카 나이",
        "image": "images/v83/guam-saipan-rental-car-license-guide.jpg",
        "ogImage": "images/og/v83-guam-og.jpg",
        "imageAlt": "괌 해안도로를 달리는 렌터카",
        "imageCredit": "사진: Wikimedia Commons, CC BY-SA",
        "toolHub": "guam",
        "tours": [],
        "essentials": ["gu-esim-trip-101949204", "cp-passport-reindeer", "cp-waterproof-sinji"],
        "related": ["guam-4n5d-course", "guam-resorts", "guam-vs-saipan-comparison",
                    "saipan-3n4d-course-budget", "international-driving-permit-guide", "usa-rental-car-insurance-guide"],
        "ctaTitle": "괌 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 괌 항공과 투몬 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "달러 기준 · 1달러 = 1,328.02원(2026-12-02 고시)",
        "faq": [
            ["한국 면허로 괌에서 운전할 수 있나요?",
             "네. 괌 법 16 GCA §3101(c)(1)이 대한민국 면허 소지자에게 입국일부터 30일을 허용합니다. 사이판도 9 CMC §2203으로 30일입니다."],
            ["국제운전면허증이 꼭 필요한가요?",
             "법적으로는 필요 없지만, 괌 관광청 안내와 렌터카 회사가 요구할 수 있습니다. 한국 면허 원본과 국제면허증을 함께 가져가는 게 안전합니다."],
            ["최고 속도는 얼마인가요?",
             "섬 전체 상한이 45mph(약 72km/h)입니다. 시내는 25~35mph이고, 표지판이 더 낮으면 그 속도를 따라야 합니다."],
            ["스쿨버스가 서면 어떻게 하나요?",
             "반대 방향에서 오는 차도 완전히 정지해야 합니다. 위반하면 10~50달러 벌금이고, 사고가 나면 난폭운전으로 기소될 수 있습니다."],
            ["보험은 무엇을 들어야 하나요?",
             "CDW가 하루 17~22달러로 차량 손상을 5만 달러까지 보장합니다(자기부담 1,000달러). ZDW 10달러로 자기부담을 없애고, NOC 7달러로 휴차료를 면제할 수 있습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "vietnam-danang-bana-hills-cablecar-guide",
        "category": "동남아",
        "navTitle": "다낭 바나힐 케이블카",
        "h1": "바나힐은 <em>100만 동</em>, 90만 동은 옛날 값",
        "seoTitle": "다낭 바나힐 — 입장 100만 동·뷔페 130만 동 | 트립픽",
        "dek": "2026년 바나힐 외국인 성인은 100만 동, 뷔페 콤보는 130만 동입니다. 그랩 왕복 70만 동, 골든브릿지는 개장 직후 8~9시가 가장 낫습니다.",
        "desc": "다낭 바나힐을 2026년 요금으로 정리했습니다. 입장권 5종, 뷔페 콤보, 포함·제외 항목, 케이블카 시간, 골든브릿지 시간대, 그랩·셔틀, 2인 예산까지.",
        "keywords": "바나힐 입장권 가격 2026, 바나힐 케이블카 100만동, 바나힐 뷔페 콤보, 골든브릿지 시간, 다낭 바나힐 그랩, 바나힐 셔틀버스, 바나힐 3일권",
        "image": "images/v83/vietnam-danang-bana-hills-cablecar-guide.jpg",
        "ogImage": "images/og/v83-danang-og.jpg",
        "imageAlt": "바나힐 골든브릿지와 손 석상",
        "imageCredit": "사진: Wikimedia Commons, CC BY-SA",
        "toolHub": "danang",
        "tours": [],
        "essentials": ["danang-bana-hills", "vn-esim-usimsa-3d", "cp-waterproof-sinji"],
        "related": ["danang-hoian-3n5d", "danang-hoian-rainy", "danang-december-january-weather-guide",
                    "danang-vs-nhatrang-comparison", "vietnam-grab-payment-card-scam-guide", "vietnam-4cities-comparison-guide"],
        "ctaTitle": "다낭 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 다낭 항공과 미케비치 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "동 기준 · 100동 = 5.12원(2026-12-02 고시)",
        "faq": [
            ["2026년 바나힐 입장권은 얼마인가요?",
             "외국인 성인 1,000,000동(약 5만 1,200원), 어린이(1.0~1.4m)와 70세 이상 800,000동입니다. 1m 미만은 무료입니다."],
            ["뷔페 콤보가 이득인가요?",
             "점심 뷔페 단품이 380,000동이라, 콤보 추가액 300,000동보다 비쌉니다. 산 위에서 점심을 먹을 거면 콤보가 80,000동 이득입니다."],
            ["다낭에서 그랩으로 얼마인가요?",
             "편도 350,000~400,000동, 왕복 700,000동 안팎입니다. 셔틀버스는 1인 12,000~15,000원이고, 투어는 픽업·입장권이 묶여 있습니다."],
            ["골든브릿지는 언제 가야 하나요?",
             "케이블카가 08:00에 시작하므로 개장 직후 08:00~09:00이 사람이 적습니다. 10:30~14:00은 단체 투어로 가장 붐빕니다."],
            ["3일권은 어떻게 사나요?",
             "1일권을 산 뒤 매표소에서 업그레이드하고, 첫 입장 전에 안면등록(FaceID)을 해야 합니다. 2026년 5월 18일부터 적용된 규칙입니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "london-oyster-vs-contactless-card-guide",
        "category": "유럽·장거리",
        "navTitle": "런던 오이스터 vs 컨택트리스",
        "h1": "오이스터는 <em>10.50파운드</em>, 그마저 환불 안 됩니다",
        "seoTitle": "런던 오이스터 vs 컨택트리스 — 10.50파운드 | 트립픽",
        "dek": "오이스터 카드는 2026년 3월부터 10.50파운드(환불 불가)입니다. 컨택트리스는 발급비 0원에 요금·상한제가 같아, 1~5일이면 컨택트리스가 정답입니다.",
        "desc": "런던 오이스터와 컨택트리스 카드를 2026년 요금으로 비교했습니다. 발급비 10.50파운드, 1~2존 상한 8.90, 히드로 엘리자베스선 15.50, 해외결제 수수료까지.",
        "keywords": "런던 오이스터 카드 가격 2026, 오이스터 보증금 환불, 런던 컨택트리스 교통카드, 런던 데일리캡 8.90, 히드로 엘리자베스선 요금, 히드로 익스프레스 26파운드, 런던 버스 1.85",
        "image": "images/v83/london-oyster-vs-contactless-card-guide.jpg",
        "ogImage": "images/og/v83-london-og.jpg",
        "imageAlt": "런던 지하철 개찰구와 오이스터 리더기",
        "imageCredit": "사진: Wikimedia Commons, CC BY-SA",
        "toolHub": "london",
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-umbrella-crocodile"],
        "related": ["london-4n5d-course-budget", "london-transport-heathrow-guide", "paris-london-5n7d",
                    "travel-card-fees-comparison", "europe-ees-etias-guide", "europe-pickpocket-tax-refund-guide"],
        "ctaTitle": "런던 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 런던 항공과 1~2존 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "파운드 기준 · 1파운드 = 1,730.10원(2026-12-02 고시)",
        "faq": [
            ["오이스터 카드는 얼마인가요?",
             "2026년 3월 1일부터 10.50파운드입니다. 2025년 10파운드에서 올랐고, 이 수수료는 환불되지 않습니다."],
            ["컨택트리스와 요금이 다른가요?",
             "아닙니다. 요금과 일일·주간 상한이 오이스터와 똑같습니다. 발급비만 0원입니다."],
            ["1~2존 하루 상한은 얼마인가요?",
             "8.90파운드입니다. 1존만 타도 같고, 주간(월~일) 상한은 44.70파운드입니다."],
            ["히드로에서는 무엇이 싼가요?",
             "엘리자베스선이 패딩턴 14.60파운드, 1존 15.50파운드입니다. 히드로 익스프레스는 26파운드지만 30일 전 예약하면 10파운드부터입니다."],
            ["7일 트래블카드는 어떻게 사나요?",
             "오이스터에만 넣을 수 있습니다. 컨택트리스는 7일권이 없고 월~일 주간 상한으로 대신합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "hongkong-macau-ferry-turbojet-cotai-guide",
        "category": "중국",
        "navTitle": "홍콩-마카오 페리·대교 비교",
        "h1": "페리는 <em>194달러</em>로 올랐고, 금바는 65달러",
        "seoTitle": "홍콩-마카오 이동 — 터보젯 194·금바 65달러 | 트립픽",
        "dek": "2026년 4월 25일부터 터보젯 일반석이 194달러(주말 212·야간 242)입니다. 대교 셔틀은 65달러(밤 70)로, 2인 왕복이면 9만 원 차이입니다.",
        "desc": "홍콩-마카오 이동 3수단을 2026년 요금으로 비교했습니다. 터보젯·코타이젯 요금과 시간표, HZMB 금바 65달러, 터미널·출입국·2인 비용까지.",
        "keywords": "홍콩 마카오 페리 요금 2026, 터보젯 194홍콩달러, 코타이젯 가격, 강주아오 대교 셔틀 65달러, 금바 시간표, 홍콩 마카오 배 시간, 마카오 타이파 페리",
        "image": "images/v83/hongkong-macau-ferry-turbojet-cotai-guide.jpg",
        "ogImage": "images/og/v83-hongkong-og.jpg",
        "imageAlt": "홍콩 셩완 페리 터미널과 마카오행 페리",
        "imageCredit": "사진: Wikimedia Commons, CC BY-SA",
        "toolHub": "hongkong",
        "tours": [],
        "essentials": ["hk-esim-trip-93409303", "mo-esim-trip-100451304", "cp-passport-reindeer"],
        "related": ["hongkong-macau-3n4d-course", "hongkong-octopus-ael-guide", "hongkong-christmas-newyear-fireworks-guide",
                    "taiwan-hongkong-gift-list", "china-visa-free-alipay-wechat-pay-guide", "travel-card-fees-comparison"],
        "ctaTitle": "홍콩·마카오 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 홍콩 항공과 셩완·코타이 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "홍콩달러 기준 · 1달러 = 169.38원(2026-12-02 고시)",
        "faq": [
            ["터보젯 요금은 얼마인가요?",
             "2026년 4월 25일부터 일반석 주중 낮 194달러, 주말·공휴일 212달러, 야간 242달러입니다. 18:30 이후 출발이 야간입니다."],
            ["대교 셔틀(금바)은 얼마인가요?",
             "낮(06:00~23:59) 65달러, 밤(00:00~05:59) 70달러입니다. 24시간 운행하고, 피크에는 5~10분 간격입니다."],
            ["코타이젯과 터보젯 중 어느 쪽이 나은가요?",
             "코타이 호텔로 갈 때는 타이파 직행인 코타이젯이 편합니다. 요금은 코타이 192달러, 터보젯 194달러로 비슷합니다."],
            ["페리와 대교 버스 중 무엇이 빠른가요?",
             "문에서 문까지는 페리가 1시간 30분, 버스가 2시간~2시간 30분입니다. 대신 버스가 2인 왕복 9만 원쯤 쌉니다."],
            ["심야에는 어떻게 가나요?",
             "대교 셔틀이 24시간이라 가장 확실합니다. 페리는 자정 전 막차가 있어, 23시 이후에는 사실상 금바뿐입니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "tokyo-subway-pass-vs-suica-guide": {
        "hub": "tokyo", "regions": [], "tags": ["교통패스", "경비"],
        "takeaway": "2026-03-14부터 24·48·72시간권이 1,000·1,500·2,000엔. 하루 3.8회면 72시간권 본전, 야마노테선·유리카모메는 별도입니다.",
        "facts": [["72시간권", "2,000엔"], ["야마노테선", "불가"]],
    },
    "paris-museum-pass-vs-individual-tickets-guide": {
        "hub": "paris", "regions": [], "tags": ["예약", "경비"],
        "takeaway": "2026년 뮤지엄패스는 2일 85·4일 105·6일 125유로. 루브르 비유럽 32유로라 2일권은 4곳부터 본전입니다.",
        "facts": [["2일권", "85유로"], ["루브르", "32유로"]],
    },
    "singapore-sentosa-universal-studios-guide": {
        "hub": "singapore", "regions": [], "tags": ["예약", "경비"],
        "takeaway": "센토사 모노레일 4달러, USS 76~89달러, 익스프레스 90~140달러. 루지 4회 34달러가 1회당 가장 쌉니다.",
        "facts": [["모노레일", "4달러"], ["USS", "76~89달러"]],
    },
    "osaka-hankyu-hanshin-pass-vs-icoca-guide": {
        "hub": "osaka", "regions": [], "tags": ["교통패스", "경비"],
        "takeaway": "700엔 한큐 패스는 단종, 2026년은 1,300엔 디지털. 교토 왕복 820엔이라 한 도시면 이코카가 낫습니다.",
        "facts": [["한큐 1데이", "1,300엔"], ["교토 왕복", "820엔"]],
    },
    "guam-saipan-rental-car-license-guide": {
        "hub": "guam", "regions": [], "tags": ["렌터카", "경비"],
        "takeaway": "한국 면허로 30일 운전, 최고 45mph, 스쿨버스는 양방향 정지. CDW는 하루 17~22달러에 자기부담 1,000달러입니다.",
        "facts": [["한국 면허", "30일"], ["CDW", "17~22달러"]],
    },
    "vietnam-danang-bana-hills-cablecar-guide": {
        "hub": "danang", "regions": [], "tags": ["예약", "경비"],
        "takeaway": "2026년 바나힐 외국인 성인 100만 동, 뷔페 콤보 130만 동. 그랩 왕복 70만 동, 골든브릿지는 8~9시가 낫습니다.",
        "facts": [["성인 입장", "100만 동"], ["뷔페 콤보", "130만 동"]],
    },
    "london-oyster-vs-contactless-card-guide": {
        "hub": "london", "regions": [], "tags": ["교통패스", "경비"],
        "takeaway": "오이스터는 10.50파운드(환불 불가), 컨택트리스는 0원에 요금·상한 동일. 1~5일이면 컨택트리스가 정답입니다.",
        "facts": [["오이스터", "10.50파운드"], ["1~2존 상한", "8.90파운드"]],
    },
    "hongkong-macau-ferry-turbojet-cotai-guide": {
        "hub": "hongkong", "regions": [], "tags": ["교통패스", "경비"],
        "takeaway": "터보젯 194·212·242달러, 코타이젯 192·209·242달러, 대교 셔틀 65·70달러. 2인 왕복은 버스가 9만 원 쌉니다.",
        "facts": [["금바", "65달러"], ["터보젯", "194달러"]],
    },
}

BACK = {
    "tokyo-subway-ticket": "tokyo-subway-pass-vs-suica-guide",
    "japan-ic-card": "tokyo-subway-pass-vs-suica-guide",
    "tokyo-3n4d-course-budget": "tokyo-subway-pass-vs-suica-guide",
    "tokyo-kamakura-enoshima-daytrip": "tokyo-subway-pass-vs-suica-guide",
    "tokyo-disney-parks": "tokyo-subway-pass-vs-suica-guide",
    "tokyo-newyear-yearend-hours-guide": "tokyo-subway-pass-vs-suica-guide",
    "tokyo-winter-illumination-yearend-guide": "tokyo-subway-pass-vs-suica-guide",
    "japan-esim": "tokyo-subway-pass-vs-suica-guide",
    "paris-metro-navigo-guide": "paris-museum-pass-vs-individual-tickets-guide",
    "paris-4n5d-budget": "paris-museum-pass-vs-individual-tickets-guide",
    "paris-mont-saint-michel-giverny": "paris-museum-pass-vs-individual-tickets-guide",
    "paris-disneyland-ticket-transfer-guide": "paris-museum-pass-vs-individual-tickets-guide",
    "europe-train-eurail-vs-point": "paris-museum-pass-vs-individual-tickets-guide",
    "europe-shopping-tax-refund": "paris-museum-pass-vs-individual-tickets-guide",
    "singapore-3n4d-course-budget": "singapore-sentosa-universal-studios-guide",
    "malaysia-penang-ipoh-langkawi-course": "singapore-sentosa-universal-studios-guide",
    "thailand-cities-comparison-guide": "singapore-sentosa-universal-studios-guide",
    "bali-driver-nusa-penida-guide": "singapore-sentosa-universal-studios-guide",
    "osaka-amazing-pass": "osaka-hankyu-hanshin-pass-vs-icoca-guide",
    "osaka-kyoto-3n4d": "osaka-hankyu-hanshin-pass-vs-icoca-guide",
    "osaka-kobe-nara-daytrip-guide": "osaka-hankyu-hanshin-pass-vs-icoca-guide",
    "kyoto-arashiyama-fushimi-inari-1day-course": "osaka-hankyu-hanshin-pass-vs-icoca-guide",
    "japan-shinkansen-jr-pass-guide": "osaka-hankyu-hanshin-pass-vs-icoca-guide",
    "guam-4n5d-course": "guam-saipan-rental-car-license-guide",
    "guam-resorts": "guam-saipan-rental-car-license-guide",
    "guam-vs-saipan-comparison": "guam-saipan-rental-car-license-guide",
    "saipan-3n4d-course-budget": "guam-saipan-rental-car-license-guide",
    "international-driving-permit-guide": "guam-saipan-rental-car-license-guide",
    "usa-rental-car-insurance-guide": "guam-saipan-rental-car-license-guide",
    "danang-hoian-3n5d": "vietnam-danang-bana-hills-cablecar-guide",
    "danang-hoian-rainy": "vietnam-danang-bana-hills-cablecar-guide",
    "danang-december-january-weather-guide": "vietnam-danang-bana-hills-cablecar-guide",
    "danang-vs-nhatrang-comparison": "vietnam-danang-bana-hills-cablecar-guide",
    "vietnam-grab-payment-card-scam-guide": "vietnam-danang-bana-hills-cablecar-guide",
    "vietnam-4cities-comparison-guide": "vietnam-danang-bana-hills-cablecar-guide",
    "london-4n5d-course-budget": "london-oyster-vs-contactless-card-guide",
    "london-transport-heathrow-guide": "london-oyster-vs-contactless-card-guide",
    "paris-london-5n7d": "london-oyster-vs-contactless-card-guide",
    "travel-card-fees-comparison": "london-oyster-vs-contactless-card-guide",
    "europe-ees-etias-guide": "london-oyster-vs-contactless-card-guide",
    "europe-pickpocket-tax-refund-guide": "london-oyster-vs-contactless-card-guide",
    "hongkong-macau-3n4d-course": "hongkong-macau-ferry-turbojet-cotai-guide",
    "hongkong-octopus-ael-guide": "hongkong-macau-ferry-turbojet-cotai-guide",
    "hongkong-christmas-newyear-fireworks-guide": "hongkong-macau-ferry-turbojet-cotai-guide",
    "taiwan-hongkong-gift-list": "hongkong-macau-ferry-turbojet-cotai-guide",
    "china-visa-free-alipay-wechat-pay-guide": "hongkong-macau-ferry-turbojet-cotai-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v83pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v83pre")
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
    for src, dst in BACK.items():
        if src not in known:
            print("  ! 없는 가이드:", src)
            continue
        for x in g["guides"]:
            if x["slug"] == src:
                rel = x.setdefault("related", [])
                if dst in rel:
                    rel.remove(dst)
                # 가이드 페이지는 related 앞 5개만 렌더하므로 앞쪽에 넣는다
                rel.insert(1 if rel else 0, dst)
    for x in g["guides"]:
        rel = [r for r in (x.get("related") or []) if r in known]
        x["related"] = rel
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v83pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v83pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
