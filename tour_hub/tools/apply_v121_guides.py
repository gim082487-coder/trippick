#!/usr/bin/env python3
"""v121: 신규 가이드 5편(489→494)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v121_guides.py

주제 선정 근거(기존 489편 슬러그·제목·키워드·본문 전수 대조 — 전용 글 0건):
  · 오만 무스카트·와히바 사막 3박4일 — '오만/무스카트/와히바/닛와' 전용 글 0건
  · 인도네시아 자바 욕야카르타 3박4일 — '자바/욕야카르타/보로부두르/프람바난' 전용 글 0건
  · 미국 시애틀 3박4일 — '시애틀/레이니어산/스페이스 니들' 전용 글 0건
  · 발트 3국(빌뉴스·리가·탈린) 4박5일 — '빌뉴스/리가/발트' 전용 글 0건(헬싱키·탈린 페리 글은 별도)
  · 에콰도르 갈라파고스 6박8일 — '에콰도르/갈라파고스/키토' 전용 글 0건
  (브리프 예시 중 피렌체·피사·시에나, 브뤼셀·브뤼헤·겐트, 라오스 루앙프라방, 홋카이도 노보리벳츠·도야,
   나고야·시라카와고·다카야마, 제주 한라산은 이미 전용 글이 있어 제외)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-20"

NEW = [
    {
        "slug": "oman-muscat-wahiba-nizwa-3n4d-guide",
        "category": "일정·경비",
        "navTitle": "오만 무스카트·와히바 사막 3박4일 — 무비자 14일·4WD 32리얄",
        "h1": "오만 3박4일, <em>무비자 14일</em>로 무스카트·와히바 사막·닛와",
        "seoTitle": "오만 무스카트·와히바 사막 3박4일 — 무비자 14일·4WD·경비 | 트립픽",
        "dek": "오만은 한국 여권 무비자 14일이고 인천에서 도하·아부다비 경유로 15시간이면 닿습니다. 공항버스 1리얄, 시내 호텔 1박 25~45리얄, 와히바 사막 캠프 1박 45~80리얄, 닛와 요새 5리얄이 기준입니다.",
        "desc": "오만 3박4일 정리. 한국 여권 무비자 14일, 인천→무스카트 도하 경유 15시간, 공항버스 1리얄, 닛와 요새 5리얄, 와히바 사막 캠프 1박 45~80리얄, 4WD 32리얄~, 2인 경비 391만 원까지 계산했습니다.",
        "keywords": "오만 여행, 무스카트 여행, 오만 무비자, 오만 3박4일, 와히바 사막, 오만 사막 캠프, 닛와 요새, 와디 샤브, 빔마 싱크홀, 술탄 카부스 대모스크, 오만 렌터카, 오만 경비",
        "image": "images/v121/oman-muscat-wahiba-nizwa-3n4d-guide.jpg",
        "ogImage": "images/og/v121-oman-og.jpg",
        "imageAlt": "무스카트의 술탄 카부스 대모스크와 정원",
        "imageCredit": "사진: Mostafameraji / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "dubai-stopover-3n4d-guide", "doha-stopover-1n2d-qatar-guide",
            "turkey-istanbul-cappadocia-guide", "morocco-marrakech-fes-sahara-6n8d-guide",
            "visa-free-stay-duration-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "오만 항공·숙소",
        "ctaText": "인천→무스카트는 도하·아부다비 경유로 15시간 이상입니다. 날짜를 정한 뒤 항공과 무스카트·사막 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-20 확인 · 오만 외교부·왕립경찰(ROP)·Experience Oman·KAYAK · 1리얄 = 3,490원 · 1달러 = 1,342.28원",
        "faq": [
            ["오만은 비자가 필요한가요?",
             "한국 일반여권은 오만 외교부 1군 명단에 들어 최대 14일 무비자입니다. 연장·거주비자 전환은 안 되고, 14일을 넘으려면 출발 최소 4일 전 evisa.rop.gov.om에서 e-비자를 받아야 합니다. 우리 외교부 자료는 30일로 적혀 있어 14일 기준으로 일정을 잡는 편이 안전합니다."],
            ["와히바 사막에 일반 승용차로 갈 수 있나요?",
             "모래길이라 일반 승용차는 못 들어갑니다. 비디야·알와실 모임 장소에 차를 세우고 캠프 픽업(왕복 25~40리얄/차)을 부르거나 4WD를 빌리세요. 4WD는 하루 32~55리얄이고 제벨 아크다르 검문소도 4WD만 통과합니다."],
            ["사막 캠프 1박 비용은?",
             "기본 캠프 1인 20~35리얄, 식사 포함 중급 45~80리얄, 데저트 나이츠 2인룸 75리얄입니다. 대부분 석식·조식이 포함되고, 모래 언덕 드라이브 25리얄·낙타 15분 3리얄 등은 현장 결제입니다."],
            ["와디 샤브 보트와 입장료는?",
             "와디 샤브와 빔마 싱크홀 입장은 무료이고, 계곡 입구 보트만 1인 왕복 1리얄(현금)입니다. 보트는 약 17시에 끊기므로 13시 전에 건너야 동굴 폭포까지 다녀올 수 있습니다."],
            ["무스카트는 언제 가는 게 좋나요?",
             "11~3월이 낮 20~28℃로 가장 좋습니다. 6~8월은 40℃를 넘어 야외 유적·와디 일정이 어렵고, 12~2월은 호텔·캠프 값이 가장 높습니다."],
        ],
    },
    {
        "slug": "indonesia-java-yogyakarta-borobudur-3n4d-guide",
        "category": "동남아",
        "navTitle": "자바 욕야카르타 3박4일 — 보로부두르 455,000루피아·e-VOA",
        "h1": "자바 욕야카르타 3박4일, <em>보로부두르</em>와 프람바난·메라피",
        "seoTitle": "자바 욕야카르타 3박4일 — 보로부두르 455,000루피아·e-VOA | 트립픽",
        "dek": "욕야카르타는 보로부두르와 프람바난을 차로 1시간 안에 두고 있고, 인천에서 싱가포르 경유 왕복 41만 원대부터입니다. e-VOA 500,000루피아, 보로부두르 구조물 입장 455,000루피아, 월요일 사원 휴관이 핵심입니다.",
        "desc": "자바 욕야카르타 3박4일 정리. e-VOA 500,000루피아, 보로부두르 455,000루피아·일출 1,000,000루피아, 프람바난 400,000루피아, 공항철도 20,000루피아, 2인 경비 130만 원까지 계산했습니다.",
        "keywords": "욕야카르타 여행, 자바 여행, 보로부두르 입장료, 프람바난 입장료, 인도네시아 e-VOA, 욕야카르타 3박4일, 보로부두르 일출, 프람바난 라마야나, 메라피 지프, 욕야카르타 공항철도, 인도네시아 무비자",
        "image": "images/v121/indonesia-java-yogyakarta-borobudur-3n4d-guide.jpg",
        "ogImage": "images/og/v121-java-og.jpg",
        "imageAlt": "자바 보로부두르 사원의 불탑",
        "imageCredit": "사진: Jakub Hałun / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "bali-ubud-seminyak-3n4d-course", "bali-indonesia-travel-tips-essentials-guide",
            "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide", "singapore-3n4d-course-budget",
            "ho-chi-minh-3n4d-course-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "욕야카르타 항공·숙소",
        "ctaText": "인천→욕야카르타는 싱가포르·자카르타 경유뿐입니다. 날짜를 정한 뒤 항공과 말리오보르 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-20 확인 · 인도네시아 이민국 e-Visa·InJourney·KAI Commuter·Kraton 안내 · 1,000루피아 = 73.6원 · 1달러 = 1,342.28원",
        "faq": [
            ["인도네시아 비자는 얼마인가요?",
             "한국 여권은 도착비자(B1) 대상이고 e-VOA 500,000루피아(약 36,800원)로 30일 체류할 수 있습니다. evisa.imigrasi.go.id에서 출발 14일 전부터 신청하며, 1회 30일 연장(500,000루피아)이 가능합니다. 발리 관광세 150,000루피아는 자바에는 없습니다."],
            ["보로부두르는 언제 예약하나요?",
             "구조물 입장(455,000루피아)은 하루 1,200명 제한이라 1~2주 전 ticket.injourneydestination.id에서 시간 지정으로 예약하세요. 일출(1,000,000루피아)은 하루 100명이라 몇 주 전에 마감되고, 매주 월요일은 구조물 입장이 없습니다."],
            ["프람바난과 보로부두르를 하루에 둘 다 볼 수 있나요?",
             "차로 1시간 30분~2시간 거리라 가능하지만, 보로부두르 오전·프람바난 오후 늦게로 나누는 편이 좋습니다. 두 곳 모두 주요 사원은 월요일에 닫으므로 화~일 일정으로 잡으세요."],
            ["공항에서 시내까지 어떻게 가나요?",
             "YIA는 시내에서 35km 떨어져 있고, 공항철도(Commuter Line Bandara YIA)로 투구역까지 39분·20,000루피아입니다. Xpress는 35분·40,000~75,000루피아이고, 표는 Access by KAI·C-Access 앱에서 최대 7일 전에 삽니다."],
            ["메라피 화산 투어는 괜찮나요?",
             "메라피는 경보 3단계를 유지하고 정상 등반이 금지되어, 지프 투어는 화산관측소가 허용한 날에만 하한 구역에서 운영됩니다. 지프 1대 350,000~650,000루피아(4인), 일출 900,000루피아이고 출발 당일 상태를 확인하세요."],
        ],
    },
    {
        "slug": "seattle-3n4d-rainier-course-budget",
        "category": "미주",
        "navTitle": "시애틀 3박4일 — CityPASS 139달러·레이니어산·링크 3달러",
        "h1": "시애틀 3박4일, <em>CityPASS 139달러</em>와 레이니어산",
        "seoTitle": "시애틀 3박4일 — CityPASS 139달러·레이니어산·링크 3달러 | 트립픽",
        "dek": "시애틀은 인천에서 직항 9시간 50분, 공항에서 다운타운까지 링크 라이트레일 3달러·39분입니다. CityPASS 139달러로 스페이스 니들·수족관·칠리 가든을 묶고, 베인브리지 페리 11.35달러와 레이니어산(입장 30달러)을 더하는 3박4일입니다.",
        "desc": "시애틀 3박4일 정리. 직항 9시간 50분·왕복 107만 원~, 공항철도 3달러·39분, CityPASS 139달러, 베인브리지 페리 11.35달러, 레이니어산 입장 30달러, 2인 경비 456만 원까지 계산했습니다.",
        "keywords": "시애틀 여행, 시애틀 3박4일, 시애틀 CityPASS, 스페이스 니들, 칠리 가든, 레이니어산, 베인브리지 페리, 시애틀 공항철도, 미국 ESTA, 시애틀 호텔, 시애틀 경비",
        "image": "images/v121/seattle-3n4d-rainier-course-budget.jpg",
        "ogImage": "images/og/v121-seattle-og.jpg",
        "imageAlt": "커리 파크에서 본 시애틀 스카이라인과 스페이스 니들",
        "imageCredit": "사진: Guywelch2000 / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-waterproof-sinji"],
        "related": [
            "new-york-4n5d-course-budget", "los-angeles-3n4d-course-budget",
            "us-esta-application-guide", "usa-rental-car-insurance-guide",
            "overseas-card-dcc-atm-tips-guide", "hawaii-oahu-5n7d-course",
        ],
        "ctaTitle": "시애틀 항공·숙소",
        "ctaText": "인천→시애틀은 직항이 매일 3~4편입니다. 날짜를 정한 뒤 항공과 다운타운 호텔을 함께 비교하세요.",
        "fxNote": "2026-12-20 확인 · CBP ESTA·Sound Transit·WSDOT·NPS·Seattle CityPASS·워싱턴주 세무부 · 1달러 = 1,342.28원",
        "faq": [
            ["로스앤젤레스와 비교하면 어떤가요?",
             "시애틀은 직항 9시간 50분으로 LA(약 12시간)보다 가깝고, 시내가 걸어서 볼 수 있을 만큼 작아 렌터카 없이도 됩니다. 대신 11~3월 비가 잦고, 6~9월 성수기에는 호텔 값이 두 배 가까이 오릅니다."],
            ["CityPASS와 C3 중 뭘 사야 하나요?",
             "스페이스 니들·수족관·칠리 가든·하버 크루즈·MoPOP 중 4~5곳을 본다면 CityPASS 139달러가 맞습니다. 3곳만 본다면 C3 108달러가 낫고, 명소마다 온라인 예약이 필요합니다."],
            ["공항에서 다운타운까지 어떻게 가나요?",
             "링크 1호선으로 SeaTac/Airport역에서 웨스트레이크까지 39분·3달러입니다. 짐을 찾은 뒤 16번 캐러셀 쪽 인도교를 건너 주차 타워 4층을 지나면 역이 나오고, 막차 후에는 597 야간버스가 있습니다."],
            ["베인브리지 페리는 어떻게 타나요?",
             "콜먼 독(Pier 52)에서 도보 승객은 성인 11.35달러를 시애틀에서 한 번 내고 베인브리지에서 돌아올 때는 무료입니다. 35분 항해이고 예약이 없으며, 카드 결제에는 3% 수수료가 붙습니다."],
            ["레이니어산은 예약이 필요한가요?",
             "2026년에는 시간 지정 예약제를 시행하지 않습니다. 차량 입장권은 7일 유효 30달러이고 카드만 받습니다. 겨울에는 파라다이스 구역에 눈이 많이 쌓이고 일부 도로가 닫히니, 렌터카보다 호텔 픽업 투어(168~295달러)가 안전합니다."],
        ],
    },
    {
        "slug": "baltic-riga-vilnius-tallinn-4n5d-guide",
        "category": "유럽·장거리",
        "navTitle": "발트 3국 4박5일 — 버스 14.90유로·트라카이 12유로·쉥겐 90일",
        "h1": "발트 3국 4박5일, <em>빌뉴스·리가·탈린</em>을 버스로",
        "seoTitle": "발트 3국 4박5일 — 버스 14.90유로·트라카이 12유로·EES | 트립픽",
        "dek": "빌뉴스→리가→탈린은 608km 일직선입니다. Lux Express 버스가 구간당 4시간·14.90유로부터, 리가↔빌뉴스 직통 기차가 24유로~이고, 트라카이 섬성 12유로·검은머리집 10유로·탈린 수상비행기박물관 22유로가 기준입니다.",
        "desc": "발트 3국 4박5일 정리. 쉥겐 EES 시행, 도시 간 버스 14.90유로·기차 24유로, 트라카이 성 12유로, 게디미나스 탑 8유로, 검은머리집 10유로, 탈린 카드 24시간 48유로, 2인 경비 312만 원까지 계산했습니다.",
        "keywords": "발트 3국 여행, 빌뉴스 여행, 리가 여행, 탈린 여행, 발트3국 4박5일, 리가 탈린 버스, 빌뉴스 리가 기차, 트라카이 성, 검은머리집, 탈린 카드, 쉥겐 EES, 발트 경비",
        "image": "images/v121/baltic-riga-vilnius-tallinn-4n5d-guide.jpg",
        "ogImage": "images/og/v121-baltic-og.jpg",
        "imageAlt": "리가 구시가지의 시청사(라츠나움)와 광장",
        "imageCredit": "사진: PIERRE ANDRE LECLERCQ / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "helsinki-tallinn-ferry-2n3d-guide", "europe-ees-etias-guide",
            "nordic-copenhagen-stockholm-6n8d-guide", "prague-3n4d-course-budget-guide",
            "vienna-3n4d-course-budget-guide", "poland-krakow-warsaw-auschwitz-3n4d-guide",
        ],
        "ctaTitle": "발트 3국 항공·숙소",
        "ctaText": "인천→빌뉴스·리가·탈린은 바르샤바·헬싱키 경유가 일반적입니다. 날짜를 정한 뒤 항공과 구시가지 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-20 확인 · EU EES·Lux Express·Vivi·LTG Link·Visit Tallinn·Vabamu·트라카이 박물관 · 1유로 = 1,438.85원",
        "faq": [
            ["발트 3국은 비자가 필요한가요?",
             "한국 여권은 쉥겐 180일 중 90일 무비자입니다. 2026년 4월 10일부터 EES가 전면 시행되어 첫 입국 때 지문 4개와 얼굴 사진을 등록하고 출입국 도장은 찍지 않습니다."],
            ["빌뉴스·리가·탈린은 버스로 도나요?",
             "네. Lux Express 버스가 빌뉴스→리가 4시간·14.90~22유로, 리가→탈린 4시간 20분·14.90~23유로로 하루 여러 편 운행합니다. 리가↔빌뉴스 직통 기차는 24유로~·4시간~5시간 20분에 하루 2편입니다."],
            ["트라카이 성은 겨울에도 열나요?",
             "10~3월 성인 12유로이고, 12~2월에는 수요일~일요일 10:00~18:00만 엽니다. 빌뉴스에서 기차로 34분이면 갑니다."],
            ["탈린 카드는 사는 게 좋나요?",
             "수상비행기박물관(22유로)+쿠무(16)+니굴리스테(15)만 봐도 53유로라 24시간 카드(48유로)가 이득입니다. 월·화요일에 닫는 박물관이 많아 요일을 확인하세요."],
            ["12월에 가도 괜찮나요?",
             "낮 기온이 -5~2℃이고 오후 4시 무렵 해가 지지만 크리스마스 마켓이 열립니다. 주말 숙소가 25% 비싸지고 12월 31일 탈린은 1박 150유로까지 오릅니다."],
        ],
    },
    {
        "slug": "ecuador-galapagos-quito-6n8d-guide",
        "category": "미주",
        "navTitle": "에콰도르 갈라파고스 6박8일 — 입도료 220달러·무비자 90일",
        "h1": "갈라파고스 6박8일, <em>입도료 220달러</em>와 키토·바르톨로메",
        "seoTitle": "갈라파고스 6박8일 — 입도료 220달러·무비자 90일·육상 1,275달러 | 트립픽",
        "dek": "한국 여권 무비자 90일이고, 갈라파고스 입도에는 국립공원 200달러와 TCT 20달러가 듭니다. 키토→발트라 2시간 10분, 외국인 왕복 약 540달러, 5일 4박 육상 프로그램은 1인 1,275달러부터입니다.",
        "desc": "갈라파고스 6박8일 정리. 에콰도르 무비자 90일, 입도료 220달러(국립공원 200+TCT 20), 키토→발트라 2시간 10분·왕복 540달러, 5일 육상 1인 1,275달러, 2인 경비 1,090만 원까지 계산했습니다.",
        "keywords": "갈라파고스 여행, 에콰도르 여행, 갈라파고스 6박8일, 갈라파고스 입장료, 갈라파고스 TCT, 갈라파고스 크루즈, 키토 여행, 바르톨로메 섬, 발트라 공항, 에콰도르 무비자, 갈라파고스 경비",
        "image": "images/v121/ecuador-galapagos-quito-6n8d-guide.jpg",
        "ogImage": "images/og/v121-galapagos-og.jpg",
        "imageAlt": "갈라파고스 바르톨로메섬의 피나클 록",
        "imageCredit": "사진: kuhnmi / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "peru-lima-cusco-machu-picchu-5n7d-guide", "bolivia-uyuni-salt-flat-5n7d-la-paz-guide",
            "maldives-resort-transfer-budget", "travel-insurance-guide",
            "visa-free-stay-duration-guide", "hawaii-oahu-5n7d-course",
        ],
        "ctaTitle": "에콰도르 항공·숙소",
        "ctaText": "인천→키토는 암스테르담·애틀랜타 경유로 30시간 이상입니다. 날짜를 정한 뒤 항공과 키토·푸에르토아요라 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-20 확인 · 갈라파고스 국립공원·CGREG·에콰도르 외교부·아비앙카·LATAM·Midland Travel · 1달러 = 1,342.28원",
        "faq": [
            ["에콰도르는 무비자인가요?",
             "한국 여권은 관광 90일 무비자입니다. 단 최초 입국일부터 1년 동안 합산 90일이라 여러 번 갈 계획이면 대사관 공지를 확인하세요. 1회 90일 연장 제도가 있으나 자료마다 설명이 달라 공식 확인이 필요합니다."],
            ["갈라파고스 입도 수수료는 얼마인가요?",
             "외국인 성인은 국립공원 입장료 200달러(12세 미만 100달러)와 교통통제카드(TCT) 20달러를 냅니다. TCT는 온라인으로 미리 발급하고, 입장료는 발트라·산크리스토발 공항에서 달러 현금으로 냅니다."],
            ["키토에서 갈라파고스까지 어떻게 가나요?",
             "아비앙카와 LATAM만 운항하며 키토→발트라 직항 2시간 10~15분, 과야킬→발트라 1시간 30~55분입니다. 외국인 왕복은 약 540달러이고, 검색할 때 거주자 요금을 피해야 합니다."],
            ["크루즈와 육상 여행 중 뭐가 낫나요?",
             "크루즈는 1박 450~1,100달러로 섬을 옮겨 다니며 자고, 육상은 푸에르토아요라에 방을 두고 5일 4박 1인 1,275달러부터입니다. 6박8일 일정에는 육상이 기간과 가격 모두 맞습니다."],
            ["언제 가는 게 좋나요?",
             "스노클링과 맑은 바다는 6~11월 건기, 따뜻한 날씨와 번식 시즌은 12~5월입니다. 12~1월과 7~8월은 국내선·숙소가 가장 비쌉니다."],
        ],
    },
]

EXTRA = {
    "oman-muscat-wahiba-nizwa-3n4d-guide": {
        "hub": None, "regions": ["long"], "tags": ["사막", "일정"], "stayRegions": [],
        "takeaway": "한국 여권은 오만 무비자 14일이고, 인천→무스카트 도하 경유가 15시간 22분으로 가장 짧습니다. 공항버스 1리얄, 닛와 요새 5리얄, 와히바 사막 캠프 1박 45~80리얄이 기준입니다.",
        "facts": [["무비자", "14일 · 연장 불가"], ["사막 캠프", "1박 45~80리얄"]],
    },
    "indonesia-java-yogyakarta-borobudur-3n4d-guide": {
        "hub": None, "regions": ["id"], "tags": ["고대유적", "가성비"], "stayRegions": [],
        "takeaway": "e-VOA 500,000루피아로 30일 체류하고, 보로부두르 구조물 입장은 455,000루피아·프람바난 400,000루피아입니다. 두 사원 모두 월요일에 주요 구역이 닫습니다.",
        "facts": [["보로부두르", "455,000루피아 · 월 휴관"], ["e-VOA", "500,000루피아 · 30일"]],
    },
    "seattle-3n4d-rainier-course-budget": {
        "hub": None, "regions": ["long"], "tags": ["도시", "자연"], "stayRegions": [],
        "takeaway": "시애틀은 직항 9시간 50분, 공항→다운타운 링크 3달러·39분입니다. CityPASS 139달러·베인브리지 페리 11.35달러·레이니어산 입장 30달러가 기준입니다.",
        "facts": [["CityPASS", "139달러 · 명소 5곳"], ["링크 1호선", "3달러 · 39분"]],
    },
    "baltic-riga-vilnius-tallinn-4n5d-guide": {
        "hub": None, "regions": ["long"], "tags": ["유럽", "일정"], "stayRegions": [],
        "takeaway": "빌뉴스→리가→탈린은 버스 4시간·14.90유로부터이고, 트라카이 섬성 12유로(10~3월)·검은머리집 10유로·탈린 수상비행기박물관 22유로가 대표 요금입니다.",
        "facts": [["도시 간 버스", "4시간 · 14.90유로~"], ["트라카이 성", "12유로(10~3월)"]],
    },
    "ecuador-galapagos-quito-6n8d-guide": {
        "hub": None, "regions": ["long"], "tags": ["자연", "장거리"], "stayRegions": [],
        "takeaway": "에콰도르는 무비자 90일(1년 합산)이고, 갈라파고스 입도에는 국립공원 200달러와 TCT 20달러가 따로 듭니다. 키토→발트라 2시간 10분, 5일 육상 1,275달러부터입니다.",
        "facts": [["입도료", "200달러 + TCT 20달러"], ["육상 5일", "1인 1,275달러~"]],
    },
}

# v116~v120 신규 25편은 각 회차 verify가 related 6 고정을 보므로 건드리지 않는다.
KEEP6 = {
    "venice-1n2d-vaporetto-city-access-fee-guide", "doha-stopover-1n2d-qatar-guide",
    "almaty-kazakhstan-3n4d-guide", "fuji-yoshida-trail-2027-reservation-guide",
    "canada-eta-application-guide", "germany-munich-neuschwanstein-romantic-road-guide",
    "los-angeles-3n4d-course-budget", "tromso-aurora-norway-3n4d-guide",
    "kenya-masai-mara-safari-6n8d-guide", "san-francisco-3n4d-course-budget",
    "yokohama-1n2d-minatomirai-daytrip-guide", "tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
    "orlando-5n7d-disney-universal-epic-guide", "hangzhou-2n3d-westlake-highspeed-rail-guide",
    "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
    "mexico-city-4n5d-teotihuacan-cdmx-guide", "turkey-pamukkale-ephesus-izmir-guide",
    "cape-town-south-africa-5n7d-table-mountain-guide",
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "xiamen-gulangyu-2n3d-guide",
    "bhutan-6n7d-paro-thimphu-punakha-guide", "bora-bora-tahiti-5n7d-guide",
    "tanzania-serengeti-ngorongoro-6n8d-guide",
}

OM = "oman-muscat-wahiba-nizwa-3n4d-guide"
JV = "indonesia-java-yogyakarta-borobudur-3n4d-guide"
SE = "seattle-3n4d-rainier-course-budget"
BA = "baltic-riga-vilnius-tallinn-4n5d-guide"
EC = "ecuador-galapagos-quito-6n8d-guide"

BACK = {
    # 오만
    "dubai-stopover-3n4d-guide": [OM],
    "turkey-istanbul-cappadocia-guide": [OM],
    "morocco-marrakech-fes-sahara-6n8d-guide": [OM],
    # 자바
    "bali-ubud-seminyak-3n4d-course": [JV],
    "bali-indonesia-travel-tips-essentials-guide": [JV],
    "singapore-3n4d-course-budget": [JV],
    "ho-chi-minh-3n4d-course-guide": [JV],
    # 시애틀
    "new-york-4n5d-course-budget": [SE],
    "us-esta-application-guide": [SE],
    "usa-rental-car-insurance-guide": [SE],
    # 발트 3국
    "helsinki-tallinn-ferry-2n3d-guide": [BA],
    "europe-ees-etias-guide": [BA],
    "nordic-copenhagen-stockholm-6n8d-guide": [BA],
    "prague-3n4d-course-budget-guide": [BA],
    "vienna-3n4d-course-budget-guide": [BA],
    "poland-krakow-warsaw-auschwitz-3n4d-guide": [BA],
    # 갈라파고스
    "peru-lima-cusco-machu-picchu-5n7d-guide": [EC],
    "maldives-resort-transfer-budget": [EC],
    # 공통(여러 신규 글을 함께 연결)
    "travel-insurance-guide": [OM, JV, EC],
    "visa-free-stay-duration-guide": [OM, EC],
    "overseas-card-dcc-atm-tips-guide": [SE],
    "hawaii-oahu-5n7d-course": [SE, EC],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v121pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v121pre")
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
        rec["read"] = 13
        g["guides"].append(rec)
    for src, dsts in BACK.items():
        if src not in known:
            print("  ! 없는 가이드:", src)
            continue
        if src in KEEP6:
            print("  ! KEEP6 건드림 방지:", src)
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
    if not (DATA / "guide_extra.json.bak-v121pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v121pre")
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
