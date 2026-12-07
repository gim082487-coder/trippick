#!/usr/bin/env python3
"""v99: 고검색량 신규 가이드 5편(384편)을 guides.json·guide_extra.json 에 넣고
기존 글·도시 허브와 양방향으로 잇는다.

    python3 tools/apply_v99_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-07"

NEW = [
    {
        "slug": "eurostar-paris-london-ticket-guide",
        "category": "유럽·장거리",
        "navTitle": "유로스타 파리–런던 — 75분 전 도착",
        "h1": "파리–런던, <em>공항 3시간 대신 2시간 16분</em>",
        "seoTitle": "유로스타 파리 런던 2026 — 요금·75분 전 도착·영국 ETA·수하물·비행기 비교 | 트립픽",
        "dek": "파리 북역에서 런던 세인트판크라스까지 2시간 16분입니다. 스탠더드 편도 €44부터지만 출발 75분 전에 도착해야 하고, 개찰구는 30분 전에 닫힙니다. 영국 ETA £20과 2026년 EES 등록까지 정리했습니다.",
        "desc": "유로스타 파리–런던 총정리. 2시간 16분, 스탠더드 €44부터, 75분 전 도착·30분 전 마감, 수하물 2+1·액체 제한 없음, 영국 ETA £20, EES 등록, 비행기·버스 비교. 2026-12-07 확인.",
        "keywords": "유로스타, 파리 런던 기차, 유로스타 요금, 유로스타 예약, 영국 ETA, 파리 북역, 세인트판크라스, 런던 가는 법",
        "image": "images/v99/eurostar-paris-london-ticket-guide.jpg",
        "ogImage": "images/og/v99-eurostar-og.jpg",
        "imageAlt": "런던 세인트판크라스역에 정차한 유로스타 e320",
        "imageCredit": "사진: Bailey Amiss / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": "paris",
        "tours": ["v74_london_pass", "v74_london_windsor"],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-adapter-nemotab", "cp-neckpillow-rango"],
        "related": ["paris-london-5n7d", "london-transport-heathrow-guide", "paris-metro-navigo-guide",
                    "uk-eta-application-guide", "europe-train-eurail-vs-point",
                    "london-oyster-vs-contactless-card-guide"],
        "ctaTitle": "파리·런던 항공·숙소 비교",
        "ctaText": "유로스타와 항공을 같은 날짜로 놓고, 공항 이동 시간까지 포함해 비교해 보세요.",
        "fxNote": "2026-12-07 확인 · 유로스타 공식 · €1=1,426.53원",
        "faq": [
            ["유로스타 파리–런던 요금은 얼마인가요?",
             "스탠더드가 왕복 기준 편도 €44(약 6만 2,800원), 1인 편도로는 €51부터입니다. 플러스는 약 €110, 프리미어는 €350 이상입니다. 요금은 남은 좌석에 따라 오르므로, 6주~3개월 전에 예약하는 편이 쌉니다. 금요일 저녁·일요일 저녁·방학 기간은 가장 비쌉니다."],
            ["몇 분 전에 역에 도착해야 하나요?",
             "스탠더드와 플러스는 파리 북역 75~90분 전, 런던 세인트판크라스 75분 전 도착을 권장합니다. 개찰구는 출발 30분 전에 닫힙니다. 프리미어는 45~60분 전 도착, 15분 전 마감입니다. 2026년부터 EES 등록이 더해져 줄이 길어질 수 있습니다."],
            ["한국 여권으로 유로스타를 타려면 무엇이 필요한가요?",
             "영국 입국을 위해 ETA가 필요합니다. 수수료 £20(약 3만 4,200원)이고 유효기간은 2년, 1회 체류는 6개월까지입니다. 영국 정부 웹사이트나 공식 ETA 앱에서 신청합니다. 파리에서 탈 때 프랑스 출국과 영국 입국 심사를 함께 하므로, 도착 후에는 심사가 없습니다."],
            ["짐은 얼마나 가져갈 수 있나요?",
             "스탠더드와 플러스는 큰 짐 2개와 기내 가방 1개, 프리미어는 3개와 1개입니다. 무게 제한이 없고, 런던 노선은 짐 한 개 길이가 85cm까지입니다. 액체류 제한도 없습니다. 직접 들 수 있어야 하고 이름표를 붙여야 합니다."],
            ["비행기보다 정말 빠른가요?",
             "문에서 문까지는 유로스타가 3시간 30분 안팎, 비행기는 4~5시간입니다. 비행기는 하늘에서 1시간 15분이지만 공항 이동과 보안·수속이 붙습니다. 2인 왕복 기준 유로스타는 25만 1,000원부터, 항공은 공항 이동을 더하면 26만~42만 원입니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "siem-reap-angkor-wat-3n4d-guide",
        "category": "동남아",
        "navTitle": "앙코르와트 3박4일 — 1일권 $37",
        "h1": "앙코르와트, <em>1일권 $37로 일출과 스몰서킷</em>",
        "seoTitle": "앙코르와트 3박4일 2026 — 입장권 $37·일출 05:00·툭툭 $20·시엠립 공항 50km | 트립픽",
        "dek": "앙코르 패스는 1일 $37, 3일 $62(7일 내), 7일 $72(30일 내)입니다. 공원은 05:00에 열고 앙코르와트는 17:30에 닫습니다. 전날 16:45 이후 표를 사면 그날 일몰은 공짜, 새 공항은 시내에서 50km입니다.",
        "desc": "앙코르와트 3박4일 총정리. 패스 $37/$62/$72, 3일권 7일 내 사용, 16:45 일몰 규칙, 앙코르와트 05:00~17:30, 툭툭 스몰 $18~25, 시엠립공항 택시 $35·셔틀 $8, e-비자·e-Arrival. 2026-12-07 확인.",
        "keywords": "앙코르와트 입장권, 앙코르 패스 가격, 시엠립 3박4일, 앙코르와트 일출, 툭툭 요금, 시엠립 공항, 캄보디아 전자비자, 캄보디아 e-arrival",
        "image": "images/v99/siem-reap-angkor-wat-3n4d-guide.jpg",
        "ogImage": "images/og/v99-angkor-og.jpg",
        "imageAlt": "앙코르와트 일출",
        "imageCredit": "사진: Christophe95 / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-umbrella-crocodile", "cp-waterproof-sinji"],
        "related": ["entry-immigration-guide", "visa-free-stay-duration-guide",
                    "bangkok-airport-suvarnabhumi-vs-donmueang-transfer-guide",
                    "southeast-asia-gift-list", "danang-hoian-3n5d"],
        "ctaTitle": "시엠립 항공·투어 비교",
        "ctaText": "직항 전세기와 경유 항공을 같은 날짜로 놓고, 공항에서 시내까지 50km를 포함해 계산하세요.",
        "fxNote": "2026-12-07 확인 · 앙코르 엔터프라이즈 · $1=1,317.52원",
        "faq": [
            ["앙코르 패스는 어떤 걸 사야 하나요?",
             "사원을 하루만 보면 1일권 $37, 이틀이면 3일권 $62가 1일권 2장($74)보다 $12 쌉니다. 3일권은 처음 사용한 날부터 7일 안에 아무 3일을 쓸 수 있고, 7일권은 30일 안에 7일을 씁니다. 12세 미만은 무료입니다."],
            ["일출은 몇 시에 봐야 하나요?",
             "공원은 05:00에 열고, 12월 일출은 06:15 전후입니다. 시내에서 04:15~04:30에 출발해야 하고, 전날 패스를 사 두면 입구에서 줄을 서지 않습니다. 서쪽 반사 연못이 유명하지만 사람이 가장 많습니다."],
            ["전날 저녁 일몰도 볼 수 있나요?",
             "다음 날짜의 1일권을 16:45 이후에 사면 그날 저녁 일몰 관람을 위해 입장할 수 있고, 이 저녁은 패스 사용일로 세지 않습니다. 표에 적힌 날짜는 바꿀 수 없으니 일몰 볼 날짜를 정하고 사세요."],
            ["시엠립 공항에서 시내까지 얼마인가요?",
             "새 공항(SAI)은 시내에서 약 50km, 차로 50~70분입니다. 공식 택시 카운터에서 세단 $35, 미니밴 $40~45이고, 공식 셔틀은 $8(왕복 $15)입니다. 그랩은 공항 픽업이 불안정하고 툭툭은 75~90분 걸려 권하지 않습니다."],
            ["비자는 어떻게 받나요?",
             "한국 여권은 무비자가 아니라 e-비자(공식 evisa.gov.kh)나 도착비자($30 현금·사진 1장)를 받습니다. 관광 비자는 30일이고 1회 30일 연장할 수 있습니다. 비자와 별개로 도착 7일 전부터 arrival.gov.kh에서 무료 e-Arrival을 내야 합니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "rovaniemi-aurora-santa-3n4d-guide",
        "category": "겨울·시즌",
        "navTitle": "로바니에미 3박4일 — 야간열차 €59",
        "h1": "로바니에미, <em>야간열차 €59로 아침에 북극권</em>",
        "seoTitle": "로바니에미 오로라 3박4일 2026 — 야간열차 €59·산타마을 무료·허스키 €63 | 트립픽",
        "dek": "헬싱키 19:29 야간열차가 07:20 로바니에미에 닿습니다. 침대칸은 €59부터, 산타클로스 마을 입장과 산타 만남은 무료입니다. 허스키 2.5km €63, 오로라 투어 €89부터, 12월 낮은 두 시간 남짓입니다.",
        "desc": "핀란드 로바니에미 3박4일. VR 야간열차 €59·11시간 51분, 핀에어 헬싱키–로바니에미 1시간 15분, 산타마을 무료·사진 €57, 허스키 €63·사파리 €189, 오로라 투어 €89, 방한복 대여 €35. 2026-12-07 확인.",
        "keywords": "로바니에미, 핀란드 오로라, 산타클로스 마을, 산타클로스 익스프레스, VR 야간열차, 허스키 사파리, 오로라 투어, 라플란드 겨울",
        "image": "images/v99/rovaniemi-aurora-santa-3n4d-guide.jpg",
        "ogImage": "images/og/v99-aurora-og.jpg",
        "imageAlt": "라플란드 상공의 오로라",
        "imageCredit": "사진: Vincent Guth vingtcent / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-powerbank-spidy", "cp-adapter-nemotab", "cp-neckpillow-rango", "cp-sleepmask-slipfit"],
        "related": ["japan-winter-clothing", "winter-travel-destinations",
                    "europe-night-train-ryanair-guide", "europe-ees-etias-guide",
                    "nordic-iceland-aurora-ringroad"],
        "ctaTitle": "헬싱키·로바니에미 항공 비교",
        "ctaText": "인천–헬싱키와 헬싱키–로바니에미를 같은 날짜로 놓고, 야간열차와 총액을 비교하세요.",
        "fxNote": "2026-12-07 확인 · VR·핀에어 · €1=1,426.53원",
        "faq": [
            ["오로라는 언제 보이나요?",
             "핀란드에서 오로라는 8월 말부터 4월 초까지, 보통 밤 21시~새벽 1시에 나타납니다. 가장 활발한 때는 9~10월과 2~3월이고, 12~1월은 밤이 길어 관측 시간이 많습니다. 라플란드에서 맑은 밤 2박에 한 번꼴(약 50%), 킬피스예르비는 75%입니다."],
            ["야간열차와 비행기 중 무엇이 낫나요?",
             "첫날을 아끼려면 야간열차입니다. 헬싱키 19:29 출발·로바니에미 07:20 도착으로 11시간 51분이고, 침대칸은 €59부터입니다. 비행기는 1시간 15분~1시간 55분이지만 공항 이동과 수속이 붙습니다. 짐이 많거나 일정이 짧으면 비행기가 편합니다."],
            ["산타클로스 마을 입장료는 얼마인가요?",
             "입장과 산타 만남은 무료입니다. 돈이 드는 것은 사진·영상 상품으로, 디지털 패키지가 5인까지 €57, A4 인화가 €42입니다. 산타 방 안에서는 개인 촬영이 안 됩니다. 12월 산타 오피스는 08:00~20:00에 엽니다."],
            ["12월에 얼마나 추운가요?",
             "로바니에미 12월은 평균 영하 8도 전후이고 밤에는 영하 20도까지 내려갑니다. 낮 길이도 동지 무렵 2시간 남짓입니다. 투어 대부분이 방한 점프수트와 부츠를 포함하므로, 따로 사기보다 대여(하루 €35~41)가 경제적입니다."],
            ["투어는 미리 예약해야 하나요?",
             "12월은 성수기라 허스키와 오로라 투어가 일찍 마감됩니다. 허스키 2.5km는 €63, 직접 모는 5km 사파리는 €189~201, 오로라 투어는 €89~149입니다. 오로라는 어떤 투어도 보장하지 않으므로, 못 보면 다음 날 무료 재참가 조건이 있는지 예약 화면에서 확인하세요."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "athens-santorini-5n7d-guide",
        "category": "유럽·장거리",
        "navTitle": "아테네·산토리니 — 페리 €46.50",
        "h1": "산토리니, <em>배 6시간과 비행기 50분</em>",
        "seoTitle": "그리스 아테네·산토리니 5박7일 2026 — 아크로폴리스 €30·페리 €46.50·케이블카 €10 | 트립픽",
        "dek": "아테네 공항에서 시내는 메트로 €9. 아크로폴리스는 €30에 시간 지정 입장, 11~3월은 08:00~17:00입니다. 피레우스–산토리니 페리는 6시간 6분 €46.50부터, 아테네–산토리니 항공은 45~55분 5만 원대입니다.",
        "desc": "그리스 5박7일. 아크로폴리스 €30·박물관 €20, 공항 메트로 €9·왕복 €16·3일권 €20, 페리 €46.50~82, 항공 12월 58,200원, 산토리니 케이블카 €10, 아크로티리 €20, 버스 €2.20. 2026-12-07 확인.",
        "keywords": "그리스 여행, 산토리니, 아테네, 아크로폴리스 입장권, 산토리니 페리, 피레우스, 이아 일몰, 산토리니 케이블카",
        "image": "images/v99/athens-santorini-5n7d-guide.jpg",
        "ogImage": "images/og/v99-santorini-og.jpg",
        "imageAlt": "산토리니 이아의 일몰",
        "imageCredit": "사진: Navin75 / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-umbrella-crocodile", "cp-waterproof-sinji"],
        "related": ["europe-pickpocket-tax-refund-guide", "rome-vatican-colosseum-booking-guide",
                    "barcelona-gaudi-montserrat-3n4d-guide", "europe-ees-etias-guide",
                    "paris-metro-navigo-guide"],
        "ctaTitle": "아테네·산토리니 항공·투어 비교",
        "ctaText": "인천–아테네와 아테네–산토리니를 한 화면에서 비교하고, 페리와 총액을 계산하세요.",
        "fxNote": "2026-12-07 확인 · 그리스 문화부·OASA · €1=1,426.53원",
        "faq": [
            ["아크로폴리스 입장권은 얼마인가요?",
             "성인 €30이고 1회만 입장할 수 있습니다. 그리스 문화부 공식 사이트(tickets.hh.gr)에서 날짜와 시간을 골라 예약하며, 120분 전까지 두 번까지 무료로 바꿀 수 있습니다. 11~3월 운영은 08:00~17:00, 마지막 입장은 닫기 20~30분 전입니다."],
            ["산토리니는 배와 비행기 중 무엇이 낫나요?",
             "짧은 일정이면 비행기입니다. 아테네–산토리니는 45~55분, 2026년 12월 편도 5만 8,200원부터입니다. 페리는 피레우스에서 6시간 6분, €46.50~82이고 문에서 문까지 8~9시간입니다. 배에서 에게해를 보는 것 자체가 목적이면 페리가 좋습니다."],
            ["아테네 공항에서 시내까지 얼마인가요?",
             "메트로 3호선이 편도 €9, 왕복 €16(30일 유효)입니다. 40분 걸리고 06:10~23:34에 다닙니다. 공항버스 X95는 €5.50에 60분, 택시는 주간 €50·야간 €65 정액입니다. 3일 관광권(€20)에는 공항 왕복 1회씩이 포함됩니다."],
            ["12월에 산토리니에 가도 되나요?",
             "가도 되지만 문 닫은 가게가 많습니다. 낮 10~15도로 한국보다 온화하고 유적·전망대는 열려 있습니다. 다만 바람이 강해 페리가 결항할 수 있고, 이아·피라 상점 절반 이상이 휴업합니다. 숙소는 난방과 온수를 확인하세요."],
            ["그리스에서 소매치기를 조심해야 하나요?",
             "아테네 메트로와 플라카·몽아스티라키는 소매치기가 많습니다. 가방은 몸 앞으로 메고, 여권과 지갑을 한곳에 모아 두지 마세요. 산토리니는 상대적으로 안전하지만 12월에 렌터카·ATV로 좁은 길을 다니는 것은 권하지 않습니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "passport-six-month-validity-country-guide",
        "category": "준비물·경비",
        "navTitle": "여권 6개월 — 나라별 기준표",
        "h1": "여권 6개월, <em>모든 나라 규칙이 아닙니다</em>",
        "seoTitle": "여권 유효기간 6개월 2026 — 나라별 기준표·입국일 계산·재발급 8일 | 트립픽",
        "dek": "베트남·대만·싱가포르·말레이시아·인도네시아는 입국일 기준 6개월, 일본·미국은 체류 기간만 유효하면 됩니다. 솅겐은 떠나는 날부터 3개월, 홍콩은 체류 후 1개월입니다. 계산 예시와 재발급 8일까지 정리했습니다.",
        "desc": "여권 유효기간 6개월 규정 총정리. 나라별 기준표(베트남·태국·대만·싱가포르 6개월, 일본·미국 없음, 솅겐 3개월, 홍콩 1개월), 입국일 계산법, 항공사 탑승 거부, 재발급 52,000원·8일, 긴급여권 제한. 2026-12-07 확인.",
        "keywords": "여권 유효기간, 여권 6개월, 여권 만료, 나라별 여권 유효기간, 여권 재발급 기간, 긴급여권, 입국 거부, 여권 유효기간 계산",
        "image": "images/v99/passport-six-month-validity-country-guide.jpg",
        "ogImage": "images/og/v99-passport-og.jpg",
        "imageAlt": "대한민국 여권 표지",
        "imageCredit": "사진: Direct700 / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-compress-urbantrip", "cp-luggagescale-homeplanet"],
        "related": ["passport-application-guide", "visa-free-stay-duration-guide",
                    "entry-immigration-guide", "passport-phone-lost-emergency",
                    "airline-ticket-cancellation-refund-fee-guide"],
        "ctaTitle": "여권 확인하고 항공권 비교",
        "ctaText": "가는 나라의 잔여 기간 기준을 확인한 뒤, 같은 날짜의 항공권과 숙소를 비교하세요.",
        "fxNote": "2026-12-07 확인 · 외교부 출입국정보·각국 대사관",
        "faq": [
            ["여권 6개월 규정은 법인가요?",
             "한국 법이 아니라 가는 나라가 정한 입국 조건입니다. 우리 출입국은 유효한 여권이면 출국을 허용하지만, 도착국의 입국 심사와 항공사 탑승 수속에서 잔여 기간을 봅니다. 나라마다 기준이 달라서 베트남은 6개월, 일본은 별도 기준이 없습니다."],
            ["어느 나라가 6개월을 요구하나요?",
             "베트남·대만·싱가포르·말레이시아·인도네시아·필리핀·태국·라오스·몽골이 6개월 기준을 둡니다. 필리핀은 공식 기준이 유효한 여권이지만 항공사가 체류 기간+6개월로 보는 경우가 많습니다. 중국은 체류 예정 기간, 비자 신청은 6개월 이상을 권장합니다."],
            ["6개월은 어느 날부터 세나요?",
             "나라마다 다릅니다. 베트남·대만·싱가포르는 입국일, 홍콩은 체류 마지막 날부터 1개월, 마카오는 3개월, 솅겐은 출국 예정일부터 3개월입니다. 밤 비행기로 출발해 다음 날 도착하면 도착일이 입국일입니다."],
            ["여권이 6개월 미만이면 출국 자체가 안 되나요?",
             "출국 심사는 유효한 여권이면 통과할 수 있습니다. 문제는 도착국 입국 심사와 항공사 탑승 수속입니다. 6개월을 요구하는 나라라면 탑승을 거절당할 수 있고, 6개월이 없는 일본·미국이라면 여권을 그대로 써도 됩니다."],
            ["재발급은 얼마나 걸리나요?",
             "성인 10년 58면은 52,000원이고, 온라인 신청은 근무일 기준 8일가량 걸립니다. 출발이 10일 안이면 긴급여권(50,000원)을 받을 수 있지만, 베트남은 긴급여권으로 무비자 입국이 안 되고 중국은 단순 경유만 인정합니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "eurostar-paris-london-ticket-guide": {
        "hub": "paris", "regions": ["eu", "fr"], "tags": ["교통", "비교"],
        "stayRegions": ["paris", "london"],
        "takeaway": "파리 북역–런던 세인트판크라스는 2시간 16분, 스탠더드 왕복 기준 편도 €44부터입니다. 75분 전 도착·30분 전 개찰구 마감이고, 한국 여권은 영국 ETA £20이 필요합니다.",
        "facts": [["스탠더드", "€44~ · 2시간 16분"], ["개찰구 마감", "출발 30분 전"]],
    },
    "siem-reap-angkor-wat-3n4d-guide": {
        "hub": None, "regions": ["sea"], "tags": ["일정", "입장권"],
        "takeaway": "앙코르 패스는 1일 $37, 3일 $62(7일 내), 7일 $72(30일 내)입니다. 16:45 이후 다음 날 표를 사면 그날 일몰이 공짜이고, 새 공항은 시내에서 50km·택시 $35입니다.",
        "facts": [["1일권", "$37 · 앙코르와트 05:00"], ["공항 택시", "$35 · 50~70분"]],
    },
    "rovaniemi-aurora-santa-3n4d-guide": {
        "hub": None, "regions": ["eu"], "tags": ["겨울", "오로라"],
        "takeaway": "헬싱키–로바니에미 야간열차는 11시간 51분, 침대칸 €59부터입니다. 산타클로스 마을 입장은 무료, 허스키 2.5km €63, 오로라 투어 €89부터이고 12월 낮은 2시간 남짓입니다.",
        "facts": [["야간열차", "€59~ · 11시간 51분"], ["허스키 2.5km", "€63"]],
    },
    "athens-santorini-5n7d-guide": {
        "hub": None, "regions": ["eu"], "tags": ["일정", "섬"],
        "takeaway": "아크로폴리스는 €30에 시간 지정 입장, 11~3월 08:00~17:00입니다. 피레우스–산토리니 페리는 6시간 6분 €46.50부터, 아테네–산토리니 항공은 45~55분 5만 8,200원부터입니다.",
        "facts": [["아크로폴리스", "€30 · 시간 지정"], ["페리", "€46.50~ · 6시간 6분"]],
    },
    "passport-six-month-validity-country-guide": {
        "hub": None, "regions": ["etc"], "tags": ["시즌·서류", "입국"],
        "takeaway": "6개월은 도착국 기준입니다. 베트남·대만·싱가포르는 입국일 기준 6개월, 일본·미국은 체류 기간만, 솅겐은 출국일부터 3개월입니다. 모자라면 재발급 8일, 긴급여권은 나라별 제한이 있습니다.",
        "facts": [["베트남·대만", "입국일 + 6개월"], ["솅겐", "출국일 + 3개월"]],
    },
}

# 기존 글에 새 글 역링크(앞쪽에 넣어 관련 글로 노출)
BACK = {
    "paris-london-5n7d": ["eurostar-paris-london-ticket-guide"],
    "london-transport-heathrow-guide": ["eurostar-paris-london-ticket-guide"],
    "paris-metro-navigo-guide": ["eurostar-paris-london-ticket-guide"],
    "uk-eta-application-guide": ["eurostar-paris-london-ticket-guide"],
    "entry-immigration-guide": ["siem-reap-angkor-wat-3n4d-guide",
                                "passport-six-month-validity-country-guide"],
    "visa-free-stay-duration-guide": ["siem-reap-angkor-wat-3n4d-guide",
                                      "passport-six-month-validity-country-guide"],
    "bangkok-airport-suvarnabhumi-vs-donmueang-transfer-guide": ["siem-reap-angkor-wat-3n4d-guide"],
    "japan-winter-clothing": ["rovaniemi-aurora-santa-3n4d-guide"],
    "winter-travel-destinations": ["rovaniemi-aurora-santa-3n4d-guide"],
    "europe-night-train-ryanair-guide": ["rovaniemi-aurora-santa-3n4d-guide"],
    "europe-ees-etias-guide": ["eurostar-paris-london-ticket-guide",
                               "rovaniemi-aurora-santa-3n4d-guide",
                               "athens-santorini-5n7d-guide"],
    "rome-vatican-colosseum-booking-guide": ["athens-santorini-5n7d-guide"],
    "barcelona-gaudi-montserrat-3n4d-guide": ["athens-santorini-5n7d-guide"],
    "europe-pickpocket-tax-refund-guide": ["athens-santorini-5n7d-guide"],
    "passport-application-guide": ["passport-six-month-validity-country-guide"],
}

# 도시 허브의 관련 가이드 목록에도 새 글을 넣는다(허브 ↔ 가이드 양방향)
HUB_ADD = {
    "paris": ["eurostar-paris-london-ticket-guide"],
    "london": ["eurostar-paris-london-ticket-guide"],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v99pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v99pre")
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
    if not (DATA / "guide_extra.json.bak-v99pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v99pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v99pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v99pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for city in h["cities"]:
        add = HUB_ADD.get(city["slug"]) or []
        guides = city.setdefault("guides", [])
        for slug in add:
            if slug in guides:
                guides.remove(slug)
            guides.insert(0, slug)
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편 · 허브 {len(h['cities'])}곳")
    for x in g["guides"][-5:]:
        print("  ·", x["slug"], "| related", len(x["related"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
