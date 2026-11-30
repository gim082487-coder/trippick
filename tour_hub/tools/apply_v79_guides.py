#!/usr/bin/env python3
"""v79: 신규 가이드 8편의 guides.json·guide_extra.json 항목을 추가하고 related 역링크를 건다.

    python3 tools/apply_v79_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

NEW = [
    {
        "slug": "incheon-airport-fast-track-t1-t2-guide",
        "category": "준비물·경비",
        "navTitle": "인천공항 출국 — 스마트패스·SES·우대출구",
        "h1": "인천공항 출국, <em>스마트패스는 출국장 입구</em>만 줄여 줍니다",
        "seoTitle": "인천공항 출국 수속 — 스마트패스·SES·우대출구 | 트립픽",
        "dek": "스마트패스는 출국장 입구와 일부 탑승구만, 출국심사는 SES가 따로입니다. T1 2·5번·T2 1D·2C·2D 전용 출국장, 만 7세 미만 우대출구, 공항철도 4,750원·직통 13,000원까지.",
        "desc": "인천공항 T1·T2 출국 절차를 스마트패스·자동출입국심사(SES)·교통약자·다자녀 우대출구로 나눠 정리했습니다. 등록 조건, 전용 출국장 위치, 공항철도·리무진·심야버스 요금과 07시 비행기 첫차 계산까지 2026-11-30 확인값.",
        "keywords": "인천공항 스마트패스, 자동출입국심사 SES, 인천공항 교통약자 우대출구, 다자녀 우대 출국, 인천공항 T1 T2 차이, 공항철도 첫차, 심야버스 N6000, 인천공항 출국 3시간",
        "image": "images/v79/incheon-airport-fast-track-t1-t2-guide.jpg",
        "ogImage": "images/og/v79-incheon-og.jpg",
        "imageAlt": "인천공항 제1여객터미널 출국층 체크인 카운터",
        "imageCredit": "사진: Arne Müseler / Wikimedia Commons, CC BY-SA 3.0 de",
        "toolHub": "seoul",
        "tours": ["seoul_night_citybus", "seoul_nami_garden"],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy"],
        "related": ["airport-checkin-customs-guide", "airport-arrival-city-transfer-guide",
                    "incheon-airport-smartpass-lounge", "incheon-airport-parking-bus",
                    "korea-tax-free-overseas-card-dcc-guide", "seoul-yeouido-hannam-seongsu-2n3d-course"],
        "ctaTitle": "인천공항 출국일로 항공권 비교",
        "ctaText": "터미널과 출발 시각을 넣으면 공항철도·리무진 도착 시간과 함께 항공권을 비교합니다.",
        "fxNote": "원화 기준 · 2026-11-30 요금",
        "faq": [
            ["스마트패스를 등록하면 출국심사도 빨라지나요?",
             "아닙니다. 스마트패스는 출국장 입구와 참여 항공사의 일부 탑승구만 얼굴로 통과하는 서비스이고, 출국심사는 법무부 자동출입국심사(SES)를 따로 이용해야 합니다. 보안검색도 생략되지 않습니다."],
            ["아이와 함께 출국하면 어느 줄을 쓰나요?",
             "만 7세 미만 유소아는 스마트패스 등록 대상이 아니라 교통약자 우대출구를 씁니다. 임산부·유소아는 동반 3인까지 함께 이용할 수 있고, T1은 2~5번 출국장 측문, T2는 1번(1D)·2번(2A) 출국장에 있습니다."],
            ["07시 비행기에 공항철도 첫차로 갈 수 있나요?",
             "서울역 05:20 일반열차가 T1에 06:19에 도착해 겨우 됩니다. 직통열차 첫차는 06:00이라 08시 이전 비행기에는 늦습니다. 짐이 많거나 가족 여행이면 심야버스나 리무진을 쓰세요."],
            ["스마트패스는 몇 살부터 등록할 수 있나요?",
             "만 7세 이상이면 등록할 수 있고, 만 14세 미만은 법정대리인 동의가 필요합니다. 안면정보(ID)는 한 번 등록으로 5년간 쓰며, 여권을 재발급하면 다시 등록해야 합니다."],
            ["T1과 T2 중 어디로 가야 하나요?",
             "항공사가 정합니다. 스마트패스 탑승구 참여 항공사 기준으로 T2는 대한항공·아시아나항공·진에어·에어서울·에어부산, T1은 제주항공·에어프레미아·이스타항공·트리니티항공·캐세이퍼시픽·에바항공입니다. 항공권에 찍힌 터미널을 먼저 확인하세요."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
    {
        "slug": "japan-shinkansen-smart-ex-luggage-guide",
        "category": "일본",
        "navTitle": "신칸센 스마트EX — 특대 수하물·좌석 요금",
        "h1": "신칸센 특대 수하물, <em>예약은 무료</em>인데 안 하면 1,000엔입니다",
        "seoTitle": "신칸센 스마트EX 예약·특대 수하물·좌석 요금 | 트립픽",
        "dek": "도쿄–신오사카 자유석 13,870엔·노조미 지정석 14,520엔. 3변 합 160cm 넘으면 특대 수하물 좌석 예약 필수(무료·미예약 1,000엔), 자유석에는 공간이 없습니다.",
        "desc": "신칸센 스마트EX 요금표와 특대 수하물 규정을 2026-11-30 확인값으로 정리했습니다. 구간별 자유석·지정석·그린차, 시즌 변동, EX 하야토쿠 21·7, 캐리어 크기별 판정, 예약 실수까지.",
        "keywords": "신칸센 스마트EX, 특대 수하물 160cm, 신칸센 캐리어 예약, 도쿄 신오사카 신칸센 요금, EX 하야토쿠 21, 노조미 지정석, 신칸센 자유석 특대수하물",
        "image": "images/v79/japan-shinkansen-smart-ex-luggage-guide.jpg",
        "ogImage": "images/og/v79-shinkansen-og.jpg",
        "imageAlt": "도카이도 신칸센 N700S 노조미",
        "imageCredit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "tokyo",
        "tours": ["v78_tokyo_fuji_hakone_owakudani", "tokyo_kamakura_enoshima", "v73_kamakura_enoden"],
        "essentials": ["jp-esim-usimsa-3d", "cp-carrier-botn-20", "cp-luggagescale-homeplanet"],
        "related": ["japan-shinkansen-jr-pass-guide", "tokyo-3n4d-course-budget",
                    "osaka-kyoto-3n4d", "japan-ic-card", "tokyo-fuji-tour",
                    "takamatsu-naoshima-art-island-course"],
        "ctaTitle": "신칸센 구간을 내 날짜로",
        "ctaText": "도쿄·오사카 숙소와 항공을 같은 기준으로 놓고, 신칸센 1회 이동을 넣은 총액을 비교합니다.",
        "fxNote": "엔 기준 · 100엔 = 836.88원",
        "faq": [
            ["특대 수하물 기준은 무엇인가요?",
             "3변의 합이 160cm를 넘고 250cm 이하인 짐입니다. 보관 공간이 딸린 지정석을 예약하면 추가 요금이 없고, 예약 없이 반입하면 1,000엔(세금 포함)이 부과됩니다."],
            ["자유석에 큰 캐리어를 들고 탈 수 있나요?",
             "자유석에는 특대 수하물 공간이 없습니다. JR도카이는 자유석 반입 자체를 허용하지 않으므로, 큰 캐리어가 있으면 지정석을 예약해야 합니다."],
            ["지정석은 자유석보다 얼마 비싼가요?",
             "도쿄–신오사카 노조미 기준 자유석 13,870엔, 지정석 14,520엔으로 650엔 차이입니다. 히카리·고다마 지정석은 14,200엔입니다."],
            ["스마트EX는 언제부터 예약할 수 있나요?",
             "승차일 1년 전 05:30부터 표시 출발 4분 전까지입니다. EX 하야토쿠 21은 21일 전 23:30, 하야토쿠 7은 7일 전 23:30까지입니다."],
            ["연말에 노조미 자유석을 탈 수 있나요?",
             "12월 25일~1월 5일은 노조미가 전 좌석 지정석으로 운행해 자유석이 없습니다. 이 기간에는 히카리·고다마 자유석을 쓰거나 지정석을 예약하세요."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
    {
        "slug": "vietnam-grab-payment-card-scam-guide",
        "category": "동남아",
        "navTitle": "베트남 그랩 — 카드 4%·공항 픽업·사기 예방",
        "h1": "베트남 그랩, <em>해외 카드는 4% 더</em> 나갑니다",
        "seoTitle": "베트남 그랩 결제 4%·공항 픽업·택시 사기 | 트립픽",
        "dek": "2024-03-18부터 해외 발급 카드는 그랩 요금의 4%가 붙습니다. 다낭 1·2번 레인 등 공항 픽업 위치, 미터 택시 기본요금, 사기 6유형, 도시 간 이동 요금까지.",
        "desc": "베트남 그랩 결제 수수료 4%와 현금 비교, 공항별 픽업 레인, 미터 조작·가짜 기사 대처, 다낭–호이안·다낭–후에 등 도시 간 이동 요금을 2026-11-30 확인값으로 정리했습니다.",
        "keywords": "베트남 그랩, 그랩 카드 수수료 4%, 다낭 공항 그랩, 베트남 택시 사기, 미터 택시 마이린, 다낭 호이안 그랩 요금, 베트남 리무진 버스",
        "image": "images/v79/vietnam-grab-payment-card-scam-guide.jpg",
        "ogImage": "images/og/v79-grab-og.jpg",
        "imageAlt": "호이안 강변의 등불과 배",
        "imageCredit": "사진: 트립픽 보유 이미지(2026)",
        "toolHub": "danang",
        "tours": ["danang_marble_hoian", "dn_p2"],
        "essentials": ["vn-esim-usimsa-3d", "danang-airport-pickup"],
        "related": ["sea-grab-taxi-scam-guide", "danang-hoian-3n5d",
                    "danang-vs-nhatrang-comparison", "vietnam-esim",
                    "currency-payment-fees", "danang-december-january-weather-guide"],
        "ctaTitle": "다낭 이동을 미리 잡기",
        "ctaText": "공항 픽업과 호이안 투어를 함께 비교하면 야간 도착에서 흥정 없이 이동할 수 있습니다.",
        "fxNote": "동 기준 · 100동 = 5.17원",
        "faq": [
            ["그랩 카드 결제가 현금보다 비싼가요?",
             "네. 2024년 3월 18일부터 베트남 밖에서 발급된 카드로 결제하면 최종 요금의 4%(부가세 포함, 팁 제외)가 붙습니다. 400,000동이면 16,000동이 더 나갑니다."],
            ["공항에서는 어디서 그랩을 타나요?",
             "앱에 표시된 픽업 지점으로 가야 합니다. 다낭은 국제선 터미널 GrabCar 1·2번 레인, 하노이는 8·11번 기둥 부근, 호찌민은 국제선 도착층 주차장 구역입니다."],
            ["미터 택시 기본요금은 얼마인가요?",
             "마이린·비나선 4인승이 11,000~12,000동, km당 14,000~16,500동이고 Xanh SM은 기본 10,000~11,000동입니다. 첫 숫자가 이보다 높으면 출발 전에 내리세요."],
            ["공항 호객을 피하려면 어떻게 하나요?",
             "전체 구간을 앱에서 예약하고, 차량 번호판과 기사 이름을 앱 화면과 비교한 뒤 타세요. 진짜 기사는 터미널 안까지 손님을 찾아오지 않습니다."],
            ["다낭에서 호이안까지 얼마인가요?",
             "그랩 4인승 250,000~400,000동(40~55분)이고 7인승은 100,000동 정도 더 비쌉니다. 시내버스는 20,000~35,000동이지만 환승이 필요합니다."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
    {
        "slug": "taiwan-lucky-land-5000-ntd-guide",
        "category": "대만·괌",
        "navTitle": "대만 여행지원금 2026 — 5,000+3,000 NTD",
        "h1": "대만 럭키랜드는 끝났고, <em>2026년 10월</em>부터 새 사업입니다",
        "seoTitle": "대만 여행지원금 2026 신청·수령·사용처 | 트립픽",
        "dek": "럭키랜드는 2025-09-30 종료. 새 사업은 2026-10-10~2027-03-31, 재방문 5,000+동행 3,000 NTD, 입국 7~90일 전 등록, 매주 수요일 추첨, 7-ELEVEN 수령.",
        "desc": "대만 여행지원금을 2026-11-30 공식 사이트로 확인했습니다. 기존 럭키랜드와 달라진 점, 재방문·동행 자격, 등록 입력 항목, 추첨·당첨·24시간 인증·7-ELEVEN 수령 절차, 사용처까지.",
        "keywords": "대만 여행지원금 2026, 대만 럭키랜드 종료, Return to Taiwan Double Your Luck, 대만 5000대만달러, 대만 여행지원금 신청, 7-11 수령, 이지카드 충전",
        "image": "images/v79/taiwan-lucky-land-5000-ntd-guide.jpg",
        "ogImage": "images/og/v79-taiwan-og.jpg",
        "imageAlt": "지우펀 계단 골목 야경",
        "imageCredit": "사진: 트립픽 보유 이미지(2026)",
        "toolHub": "taipei",
        "tours": ["v78_taipei_101_palace", "tw_g"],
        "essentials": ["tw-esim-usimsa-3d", "cp-adapter-nemotab"],
        "related": ["taipei-3n4d-course-budget", "taiwan-transport-thsr-guide",
                    "taiwan-souvenir-list", "taipei-yehliu",
                    "taipei-jiufen-shifen-pingxi-guide", "currency-payment-fees"],
        "ctaTitle": "입국일 기준으로 등록 시점 계산",
        "ctaText": "대만 입국일을 정하면 등록 가능 시점(7~90일 전)과 추첨 주차를 함께 확인할 수 있습니다.",
        "fxNote": "대만달러 기준 · 1NT$ = 40.4907원",
        "faq": [
            ["럭키랜드는 아직 운영하나요?",
             "Taiwan the Lucky Land는 2025년 9월 30일 종료됐습니다. 2026년 10월 10일부터는 ‘Return to Taiwan, Double Your Luck’이라는 새 사업이 운영 중입니다."],
            ["누가 신청할 수 있나요?",
             "2023년 1월 1일부터 신청 전날까지 대만 입국 이력이 있는 외국인 재방문객입니다. 3~90일 체류, 단체여행 아님 조건을 채워야 하고, 동행 친구·가족 1명을 함께 등록할 수 있습니다."],
            ["언제 등록해야 하나요?",
             "대만 입국 예정일 7~90일 전입니다. 등록은 2026년 10월 1일 10시에 열렸고, 추첨은 매주 수요일 12시(대만 시간)에 입국 전까지 누적 진행됩니다."],
            ["당첨되면 어디서 받나요?",
             "입국 후 24시간 안에 메일 링크에서 귀국 항공권을 올려 인증하고, QR을 받은 뒤 24시간 안에 7-ELEVEN에서 여권과 QR을 제시합니다. 이지카드·iPASS·icash에 충전되며 카드가 없으면 직접 사야 합니다."],
            ["5,000대만달러로 무엇을 할 수 있나요?",
             "전자 선불카드에 충전되므로 지하철·버스·편의점·일부 철도에 씁니다. 3박4일이면 교통·간식·한 끼 정도가 2,400~4,600NT 안에서 해결됩니다."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
    {
        "slug": "seoul-yeouido-hannam-seongsu-2n3d-course",
        "category": "국내",
        "navTitle": "서울 2박3일 — 성수·한남·여의도·경복궁",
        "h1": "서울 2박3일, <em>강북과 강남을 언제 넘느냐</em>가 절반입니다",
        "seoTitle": "서울 2박3일 코스 — 성수·한남·여의도·경복궁 | 트립픽",
        "dek": "1일 성수·서울숲, 2일 경복궁·북촌·한남, 3일 여의도·한강. 지하철 1,550원, 경복궁 3,000원, 한강 유람선 18,900원, 2인 58만~105만 원 계산.",
        "desc": "서울 2박3일 코스를 권역별로 끊어 정리했습니다. 일자별 시간표, 궁궐 요금·휴관, 북촌 관람시간, 한강·전망대 요금, 숙소 2박 실제 최저가와 2인 예산까지 2026-11-30 확인값.",
        "keywords": "서울 2박3일, 서울 여행 코스, 성수 카페, 한남동 데이트, 여의도 한강, 경복궁 입장료, 서울 지하철 요금, 서울 2박3일 경비",
        "image": "images/v79/seoul-yeouido-hannam-seongsu-2n3d-course.jpg",
        "ogImage": "images/og/v79-seoul-og.jpg",
        "imageAlt": "서울 성수동 골목",
        "imageCredit": "사진: Pexels (거열 박)",
        "toolHub": "seoul",
        "tours": ["seoul_night_citybus", "seoul_nami_garden"],
        "essentials": ["cp-adapter-nemotab", "cp-umbrella-crocodile"],
        "related": ["seoul-seongsu-bukchon-1d", "incheon-yeongjongdo-2d",
                    "busan-haeundae-gwangalli-2d", "gyeongju-hwangridangil-2d",
                    "incheon-airport-fast-track-t1-t2-guide", "currency-payment-fees"],
        "ctaTitle": "서울 숙소를 역세권으로",
        "ctaText": "2호선·3호선 환승역 기준으로 숙소를 비교하면 이동이 하루 두 번으로 줄어듭니다.",
        "fxNote": "원화 기준 · 2026-11-30 요금",
        "faq": [
            ["경복궁은 언제 쉬나요?",
             "화요일 휴관입니다. 성인 3,000원이고 한복을 입으면 무료이며, 11월~2월은 17:00에 닫고 16:00까지 입장합니다."],
            ["2박3일 2인 예산은 얼마인가요?",
             "숙소·식비·교통·입장료를 넣어 절약형 약 57만 8천 원, 표준형 약 105만 2천 원입니다. 항공은 제외한 현지 경비입니다."],
            ["서울 지하철 요금은 얼마인가요?",
             "기본 1,550원(10km까지)이고 5km마다 100원이 붙습니다. 환승은 30분 내 무료·할인이고 21시~07시는 60분입니다."],
            ["북촌은 몇 시까지 갈 수 있나요?",
             "주민 보호 구역은 10:00~17:00에만 관람할 수 있습니다. 위반 시 과태료 10만 원이 안내돼 있으니 오후 일정으로 잡으세요."],
            ["12월에도 한강 유람선을 탈 수 있나요?",
             "유람선은 운항합니다. 반포 달빛무지개분수는 3월 16일~10월 31일만 가동하므로 12월에는 볼 수 없습니다."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
    {
        "slug": "kumamoto-aso-mount-kurokawa-onsen-course",
        "category": "일본",
        "navTitle": "구마모토·아소·쿠로카와 2박3일",
        "h1": "아소 화구는 지금 못 봅니다 — <em>쿠사센리·쿠로카와</em>로 갑니다",
        "seoTitle": "구마모토·아소·쿠로카와 온천 2박3일 코스 | 트립픽",
        "dek": "화구는 분화경계레벨 2로 1km 출입 금지, 쿠사센리·화산박물관·쿠로카와로 대체. 입욕 테가타 1,500엔, 공항 리무진 1,400엔, 2인 70만 원 계산.",
        "desc": "구마모토 2박3일을 아소 화구 규제(2026-11 레벨 2)에 맞춰 다시 짰습니다. 아소 등산선·규슈횡단버스 시각과 요금, 쿠로카와 입욕 테가타, 렌터카 비교, 2인 예산까지.",
        "keywords": "구마모토 여행, 아소산 화구 규제, 쿠로카와 온천 입욕 테가타, 아소 쿠사센리, 구마모토 2박3일, 규슈횡단버스, 아소 화산박물관",
        "image": "images/v79/kumamoto-aso-mount-kurokawa-onsen-course.jpg",
        "ogImage": "images/og/v79-kumamoto-og.jpg",
        "imageAlt": "쿠사센리에서 본 아소 나카다케 화구 연기",
        "imageCredit": "사진: そらみみ / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": "fukuoka",
        "tours": ["v73_jr_kyushu_pass", "v78_fukuoka_beppu_yufuin"],
        "essentials": ["jp-esim-usimsa-3d", "cp-carrier-botn-20"],
        "related": ["kyushu-rail-pass-yufuin-beppu", "fukuoka-yufuin",
                    "fukuoka-yufuin-3n4d-course", "beppu-onsen-1n2d-course",
                    "japan-ryokan-onsen-etiquette-budget", "japan-rental-car-etc-guide"],
        "ctaTitle": "규슈 숙소와 렌터카를 함께",
        "ctaText": "쿠로카와 료칸과 구마모토 시내 호텔을 같은 날짜로 비교하고, 렌터카 포함 총액을 확인하세요.",
        "fxNote": "엔 기준 · 100엔 = 836.88원",
        "faq": [
            ["아소 화구를 볼 수 있나요?",
             "2026년 11월 중순 기준 분화경계레벨 2로 제1화구 약 1km 안은 출입이 금지돼 있고, 화구 견학도 재개되지 않았습니다. 출발 전날과 당일 아침에 규제 단계를 다시 확인하세요."],
            ["쿠로카와 온천은 어떻게 이용하나요?",
             "입욕 테가타 1,500엔(어린이 700엔) 한 장으로 노천탕 25곳 중 3곳에 들어갑니다. 3곳 중 1곳은 음식·기념품으로 바꿀 수 있고, 유효기간은 6개월입니다."],
            ["구마모토에서 아소까지 얼마인가요?",
             "특급 아소보이! 3,080엔(1시간 30분), 규슈횡단버스 1,800엔(1시간 51분), 쿠사센리·산조 직행버스 2,200엔입니다. 버스는 일부 편이 예약제입니다."],
            ["공항에서 시내까지 얼마인가요?",
             "리무진 버스 1,400엔입니다. 2026년 8월 1일부터 1,200엔에서 올랐고, 사쿠라마치까지 약 50분, 구마모토역까지 약 60분 걸립니다."],
            ["겨울에 렌터카를 빌려도 되나요?",
             "가능하지만 산간 도로라 스터드리스 타이어가 필요하고 국제운전면허증을 준비해야 합니다. 2인은 버스가 8,000~1만 7,000엔 더 쌉니다."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
    {
        "slug": "takamatsu-naoshima-art-island-course",
        "category": "일본",
        "navTitle": "다카마쓰·나오시마 2박3일 — 페리·지추",
        "h1": "나오시마는 <em>배 시간</em>이 일정을 정합니다",
        "seoTitle": "다카마쓰·나오시마 2박3일 — 페리·지추 예약 | 트립픽",
        "dek": "다카마쓰–미야노우라 페리 680엔 50분·막배 17:00, 지추 2,500엔 예약 필수(매진 시 현장 판매 없음), 이에 공통권 1,200엔, 우동 소 320엔.",
        "desc": "다카마쓰·나오시마 예술섬 2박3일 코스입니다. 페리·고속선 시각과 요금, 지추·이에·미나미데라 예약 규칙, 데시마 겨울 휴관, 사누키 우동 가격과 2인 예산까지 2026-11-30 확인값.",
        "keywords": "나오시마 페리 시간, 지추미술관 예약, 다카마쓰 나오시마 2박3일, 이에 프로젝트 공통권, 데시마 미술관 휴관, 사누키 우동 가격, 세토우치 예술섬",
        "image": "images/v79/takamatsu-naoshima-art-island-course.jpg",
        "ogImage": "images/og/v79-naoshima-og.jpg",
        "imageAlt": "나오시마 미야노우라 해변과 노란 호박",
        "imageCredit": "사진: KimonBerlin / Wikimedia Commons, CC BY-SA 2.0",
        "tours": [],
        "essentials": ["jp-esim-usimsa-3d", "cp-adapter-nemotab"],
        "related": ["japan-small-cities-comparison", "japan-shinkansen-jr-pass-guide",
                    "osaka-kyoto-3n4d", "japan-ic-card",
                    "japan-shinkansen-smart-ex-luggage-guide", "currency-payment-fees"],
        "ctaTitle": "다카마쓰 항공·숙소 비교",
        "ctaText": "지추 예약 시간을 먼저 정하고, 그 시간에 맞는 배편과 숙소를 함께 비교하세요.",
        "fxNote": "엔 기준 · 100엔 = 836.88원",
        "faq": [
            ["지추미술관은 예약해야 하나요?",
             "날짜·시간 지정 사전예약이 필수입니다. 온라인이 매진되면 당일 창구 판매도 하지 않으므로, 날짜가 정해지면 바로 예약하세요."],
            ["다카마쓰에서 나오시마까지 얼마인가요?",
             "페리 680엔(약 50분), 고속여객선 1,590엔(약 30분)입니다. 페리는 하루 5편, 고속선은 3편이고 예약 없이 선착순입니다."],
            ["마지막 배는 몇 시인가요?",
             "미야노우라에서 다카마쓰로 가는 페리 막배가 17:00, 고속여객선이 19:45입니다. 페리 왕복표를 샀다가 고속선으로 바꾸려면 차액 910엔을 냅니다."],
            ["우동 한 그릇은 얼마인가요?",
             "우에하라야 본점 기준 가케·부카케 소 320엔, 대 420엔이고 튀김은 150~220엔입니다. 현금만 받고 일요일은 쉽니다."],
            ["겨울에 데시마를 넣을 수 있나요?",
             "12~2월에는 화·수·목요일에 휴관합니다. 주중 여행이면 데시마 대신 다카마쓰 시내(리쓰린공원·다마모공원)로 바꾸는 편이 낫습니다."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
    {
        "slug": "korea-tax-free-overseas-card-dcc-guide",
        "category": "준비물·경비",
        "navTitle": "해외결제 DCC 차단·트래블카드·면세 800달러",
        "h1": "원화로 결제하면 <em>3~8%</em>를 더 냅니다",
        "seoTitle": "해외결제 DCC 차단·트래블카드·면세한도 | 트립픽",
        "dek": "해외 원화결제(DCC)는 3~8% 추가. 카드사 앱에서 사전 차단하면 끝나고, 트래블카드는 1.2%를 면제합니다. 입국 면세한도 800달러와 자진신고 30% 감면까지.",
        "desc": "해외결제 DCC 3~8% 구조와 차단 방법, 트래블카드 5종 조건 비교, 해외 ATM·원화 환급 수수료, 입국 면세한도 800달러와 주류·담배·향수 기준, 자진신고 감면 계산을 2026-11-30 확인값으로.",
        "keywords": "해외원화결제 차단, DCC 3~8%, 트래블카드 수수료 비교, 입국 면세한도 800달러, 자진신고 30% 감면, 트래블로그 신한 SOL트래블, 해외결제 수수료",
        "image": "images/v79/korea-tax-free-overseas-card-dcc-guide.jpg",
        "ogImage": "images/og/v79-dcc-og.jpg",
        "imageAlt": "해외 매장의 카드 결제 단말기",
        "imageCredit": "사진: Alper Çuğun / Wikimedia Commons, CC BY 2.0",
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-washbag-bromi"],
        "related": ["currency-payment-fees", "travel-card-fees-comparison",
                    "korea-customs-duty-free-limit-guide", "airport-checkin-customs-guide",
                    "japan-donki-tax-free-guide", "europe-shopping-tax-refund"],
        "ctaTitle": "출국 전 결제 설정 점검",
        "ctaText": "항공·숙소를 결제하기 전에 결제 통화와 카드 수수료를 함께 확인하면 같은 상품도 총액이 달라집니다.",
        "fxNote": "달러 기준 · 1달러 = 1,335.1135원",
        "faq": [
            ["DCC(원화결제)가 무엇인가요?",
             "해외 가맹점이 결제 금액을 현지 통화 대신 원화로 바꿔 승인하는 서비스입니다. 금융감독원 안내 기준 3~8%가 추가로 붙고, 원화가 다시 달러로 환산되며 환전 수수료가 한 번 더 붙습니다."],
            ["원화결제를 막으려면 어떻게 하나요?",
             "카드사 앱·홈페이지·콜센터에서 ‘해외원화결제(DCC) 사전 차단’을 신청하면 됩니다. 카드별로 신청해야 할 수 있고, 신청 후 등록 상태를 다시 확인하세요."],
            ["트래블카드는 정말 수수료가 0원인가요?",
             "브랜드·카드사 수수료는 면제되지만 무료 환전 통화 수, ATM 무료 한도, 남은 외화 환급 조건이 카드마다 다릅니다. 현지 ATM 운영사 수수료는 어느 카드든 붙을 수 있습니다."],
            ["입국 면세한도는 얼마인가요?",
             "1인당 800달러이고, 별도로 주류 2L·400달러 이하, 담배 200개비, 향수 100ml가 면세됩니다. 만 19세 미만은 주류·담배 면세가 없습니다."],
            ["면세 초과하면 세금이 얼마인가요?",
             "800달러 초과분에 품목별 세율을 적용합니다. 자진신고하면 관세의 30%(20만 원 한도)가 감면되고, 미신고 적발 시 40%(2년 내 2회 이상 60%) 가산세가 붙습니다."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
]

EXTRA = {
    "incheon-airport-fast-track-t1-t2-guide": {
        "hub": "seoul", "regions": ["kr"], "tags": ["시즌·서류"],
        "takeaway": "스마트패스는 출국장 입구와 일부 탑승구만 줄여 주고, 출국심사는 SES를 따로 써야 합니다. 아이가 만 7세 미만이면 교통약자 우대출구가 실제로 가장 빠릅니다.",
        "facts": [["스마트패스", "만 7세 이상 · ID 5년"], ["전용 출국장", "T1 2·5번 / T2 1D·2C·2D"]],
    },
    "japan-shinkansen-smart-ex-luggage-guide": {
        "hub": "tokyo", "regions": ["jp"], "tags": ["교통패스"],
        "takeaway": "3변 합 160cm를 넘으면 특대 수하물 좌석을 예약해야 하고, 예약은 무료지만 안 하면 1,000엔입니다. 자유석에는 그 공간이 아예 없습니다.",
        "facts": [["도쿄–신오사카", "자유석 13,870 · 지정석 14,520엔"], ["미예약 수수료", "1,000엔"]],
    },
    "vietnam-grab-payment-card-scam-guide": {
        "hub": "danang", "regions": ["vn"], "tags": ["가성비"],
        "takeaway": "그랩은 현금이 4% 싸지만, 공항에서는 요금보다 픽업 레인과 번호판 확인이 먼저입니다. 큰 구간만 현금으로 내는 조합이 가장 안전합니다.",
        "facts": [["해외 카드", "요금의 4%(VAT 포함)"], ["다낭공항→호이안", "250,000~400,000동"]],
    },
    "taiwan-lucky-land-5000-ntd-guide": {
        "hub": "taipei", "regions": ["twgu"], "tags": ["시즌·서류"],
        "takeaway": "럭키랜드는 끝났고, 지금은 재방문객 5,000+동행 3,000 NTD 사업입니다. 입국 7~90일 전에 등록하고, 당첨되면 입국 24시간 안에 인증해야 합니다.",
        "facts": [["행사 기간", "2026-10-10~2027-03-31"], ["등록", "입국 7~90일 전"]],
    },
    "seoul-yeouido-hannam-seongsu-2n3d-course": {
        "hub": "seoul", "regions": ["kr"], "tags": ["가성비"],
        "takeaway": "서울 2박3일은 성수·경복궁·여의도를 하루씩 끊으면 이동이 12회로 줄어듭니다. 궁 휴관일(화)과 북촌 관람 시간(10~17시)만 피하면 됩니다.",
        "facts": [["지하철", "기본 1,550원"], ["2인 예산", "57만 8천~105만 2천 원"]],
    },
    "kumamoto-aso-mount-kurokawa-onsen-course": {
        "hub": None, "regions": ["jp"], "tags": ["숙소"],
        "takeaway": "아소 화구는 레벨 2로 볼 수 없고, 대신 쿠사센리·화산박물관·쿠로카와 온천이 중심입니다. 입욕 테가타 1,500엔으로 3곳을 고르는 게 핵심입니다.",
        "facts": [["화구", "레벨 2 · 1km 출입 금지"], ["입욕 테가타", "1,500엔 · 3곳"]],
    },
    "takamatsu-naoshima-art-island-course": {
        "hub": None, "regions": ["jp"], "tags": ["교통패스"],
        "takeaway": "지추 예약 시간을 먼저 잡고 08:12 페리를 맞추는 순서가 정답입니다. 페리 막배 17:00을 놓치면 섬에서 자야 합니다.",
        "facts": [["페리", "680엔 · 50분"], ["지추", "평일 2,500엔 · 예약 필수"]],
    },
    "korea-tax-free-overseas-card-dcc-guide": {
        "hub": None, "regions": ["etc"], "tags": ["가성비", "시즌·서류"],
        "takeaway": "카드 수수료 1%보다 원화결제 3~8%가 훨씬 큽니다. 출국 전 DCC 차단을 켜고, 면세한도 800달러와 자진신고 30% 감면을 함께 기억하세요.",
        "facts": [["DCC", "3~8% 추가"], ["면세한도", "800달러 + 주류 2L·담배 200개비"]],
    },
}

BACK = {
    "airport-checkin-customs-guide": "incheon-airport-fast-track-t1-t2-guide",
    "incheon-airport-smartpass-lounge": "incheon-airport-fast-track-t1-t2-guide",
    "airport-arrival-city-transfer-guide": "incheon-airport-fast-track-t1-t2-guide",
    "incheon-airport-parking-bus": "incheon-airport-fast-track-t1-t2-guide",
    "japan-shinkansen-jr-pass-guide": "japan-shinkansen-smart-ex-luggage-guide",
    "tokyo-3n4d-course-budget": "japan-shinkansen-smart-ex-luggage-guide",
    "osaka-kyoto-3n4d": "japan-shinkansen-smart-ex-luggage-guide",
    "japan-ic-card": "japan-shinkansen-smart-ex-luggage-guide",
    "sea-grab-taxi-scam-guide": "vietnam-grab-payment-card-scam-guide",
    "danang-hoian-3n5d": "vietnam-grab-payment-card-scam-guide",
    "vietnam-esim": "vietnam-grab-payment-card-scam-guide",
    "danang-vs-nhatrang-comparison": "vietnam-grab-payment-card-scam-guide",
    "taipei-3n4d-course-budget": "taiwan-lucky-land-5000-ntd-guide",
    "taiwan-transport-thsr-guide": "taiwan-lucky-land-5000-ntd-guide",
    "taipei-jiufen-shifen-pingxi-guide": "taiwan-lucky-land-5000-ntd-guide",
    "seoul-seongsu-bukchon-1d": "seoul-yeouido-hannam-seongsu-2n3d-course",
    "incheon-yeongjongdo-2d": "seoul-yeouido-hannam-seongsu-2n3d-course",
    "kyushu-rail-pass-yufuin-beppu": "kumamoto-aso-mount-kurokawa-onsen-course",
    "beppu-onsen-1n2d-course": "kumamoto-aso-mount-kurokawa-onsen-course",
    "fukuoka-yufuin-3n4d-course": "kumamoto-aso-mount-kurokawa-onsen-course",
    "japan-small-cities-comparison": "takamatsu-naoshima-art-island-course",
    "currency-payment-fees": "korea-tax-free-overseas-card-dcc-guide",
    "travel-card-fees-comparison": "korea-tax-free-overseas-card-dcc-guide",
    "korea-customs-duty-free-limit-guide": "korea-tax-free-overseas-card-dcc-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v79pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v79pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        item = dict(item)
        item["read"] = 12
        g["guides"].append(item)
    for src, dst in BACK.items():
        if src not in known:
            print("  ! 없는 가이드:", src)
            continue
        for x in g["guides"]:
            if x["slug"] == src:
                rel = x.setdefault("related", [])
                if dst not in rel:
                    rel.append(dst)
    for x in g["guides"]:
        rel = [r for r in (x.get("related") or []) if r in known]
        x["related"] = rel
    g["updated"] = "2026-12-01"
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v79pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v79pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
