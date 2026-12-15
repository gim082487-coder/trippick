#!/usr/bin/env python3
"""v115: 신규 가이드 5편(459→464)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v115_guides.py

주제(기존 459편 슬러그·제목·키워드 대조):
  · 이탈리아 친퀘테레 — 'cinque/monterosso' 0건(로마·피렌체·베네치아 글과 별개)
  · 스페인 마요르카 — 'mallorca/palma/soller' 0건(바르셀로나·마드리드 글과 별개)
  · 태국 코사무이·앙통 — 'samui/ang thong' 0건(방콕·치앙마이 글과 별개)
  · 호주 케언즈·리프 — 'cairns/reef' 0건(시드니 글 1편뿐)
  · 조지아 트빌리시·카즈베기 — 'georgia/tbilisi/kazbegi' 0건
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-15"

NEW = [
    {
        "slug": "cinque-terre-monterosso-vernazza-daytrip-guide",
        "category": "유럽·장거리",
        "navTitle": "친퀘테레 — 카드 17.30유로·열차 단일권",
        "h1": "친퀘테레, <em>카드 두 종류</em>로 걷는 다섯 마을",
        "seoTitle": "친퀘테레 카드 2026 — 트레노 17.30~35유로·단일권 5~10 | 트립픽",
        "dek": "12월은 트레노 카드 1일 17.30유로, 성수기는 22~35유로입니다. 단일 기차표는 5·8·10유로에 75분 유효이고, 세 번 타면 카드가 이깁니다.",
        "desc": "친퀘테레 카드·열차 정리. 트레노 MS 1일 22~35유로(12월 17.30), 트레킹 10유로, 단일권 5·8·10유로·75분, 비아 델 아모레 2026 통합·예약제, 12월 19~20일 열차 중단까지 공식 확인.",
        "keywords": "친퀘테레 카드, 친퀘테레 트레노 카드, 친퀘테레 트레킹 카드, 친퀘테레 기차표, 비아 델 아모레 예약, 몬테로소 베르나차 산책로, 친퀘테레 당일치기, 라 스페치아 기차, 친퀘테레 1박2일, 친퀘테레 12월",
        "image": "images/v115/cinque-terre-monterosso-vernazza-daytrip-guide.jpg",
        "ogImage": "images/og/v115-cinqueterre-og.jpg",
        "imageAlt": "몬테로소 해안과 친퀘테레 마을",
        "imageCredit": "사진: trolvag / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-backpack-swisston", "cp-passport-reindeer"],
        "related": [
            "italy-rome-florence-venice", "italy-florence-uffizi-duomo-ticket-guide",
            "roma-pass-vs-omnia-card-colosseum-vatican-guide", "venice-dolomites-northern-italy-course",
            "europe-train-eurail-vs-point", "europe-pickpocket-tax-refund-guide",
        ],
        "ctaTitle": "친퀘테레 숙소·투어",
        "ctaText": "당일치기는 라 스페치아, 풍경은 마을 안 1박이 답입니다. 카드 값은 날짜 등급에 따라 두 배까지 벌어지니 출발일을 먼저 정하세요.",
        "fxNote": "2026-12-15 확인 · parconazionale5terre.it 요금표·Trenitalia 단일권 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["친퀘테레 카드는 얼마인가요?",
             "2026년 성수기(3월 14일~11월 1일) 트레노 MS 카드 1일은 A 22.00, B 29.50, C 35.00유로이고, 11월 2일~12월 31일은 17.30유로 단일입니다. 트레킹 카드는 1일 10.00유로(혼잡일 15.00유로)입니다."],
            ["기차만 타는데 카드가 필요한가요?",
             "마을 사이 이동만 한다면 단일권이 쌉니다. 성수기 단일권은 1회 5~10유로이고 75분간 1회만 유효합니다. 세 번 이상 타면 트레노 카드가 이득이고, 산책로까지 걸을 생각이면 카드가 필수입니다."],
            ["12월에 가도 열차가 다니나요?",
             "네, 다만 증편 열차(친퀘테레 익스프레스)는 11월 1일에 끝나 일반 지역열차가 30분 간격으로 섭니다. 12월 19~20일, 2027년 1월 9~10일·2월 6~7일 주말에는 선로 공사로 코르닐리아~라 스페치아 구간이 48시간 멈춥니다."],
            ["비아 델 아모레는 따로 사야 하나요?",
             "2026년부터 트레노 카드에 포함됐고 예약제입니다. 2025년까지 쓰던 플러스 카드는 폐지되어, 이제 선택지는 트레노와 트레킹 두 가지뿐입니다."],
            ["몇 박이 적당한가요?",
             "하루면 리오마조레·마나롤라·베르나차 세 곳이 한계입니다. 1박을 하면 몬테로소와 코르닐리아까지 넣고 해 질 무렵과 아침의 빈 마을을 볼 수 있습니다."],
        ],
    },
    {
        "slug": "mallorca-palma-soller-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "마요르카 3박4일 — 소예르 열차 30유로",
        "h1": "마요르카 3박4일, <em>겨울엔 버스</em>로 소예르",
        "seoTitle": "마요르카 3박4일 — 소예르 열차 30유로·TIB 무료·대성당 10 | 트립픽",
        "dek": "소예르 열차는 왕복 30유로지만 11월 23일~2월 1일 운휴입니다. 겨울엔 204번 버스(30분 간격)가 대신하고, TIB 교통은 카드로 2026년 무료입니다.",
        "desc": "마요르카 3박4일 정리. 소예르 열차 23·30유로·트램 10·콤보 40, 11/23~2/1 운휴, 204번 30분 간격, TIB·EMT 무료 카드 조건, 대성당 10유로·공항 A1 5유로까지 2026-12 확인.",
        "keywords": "마요르카 3박4일, 소예르 열차 가격, 소예르 트램, 팔마 대성당 입장료, 마요르카 렌터카, TIB 버스 무료, 팔마 공항 버스 A1, 발데모사 데이아, 칼라 데이아 가는 법, 마요르카 12월",
        "image": "images/v115/mallorca-palma-soller-3n4d-guide.jpg",
        "ogImage": "images/og/v115-mallorca-og.jpg",
        "imageAlt": "소예르 항구의 일몰",
        "imageCredit": "사진: Robert Wetzlmayr / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "barcelona",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-backpack-swisston", "cp-passport-reindeer"],
        "related": [
            "spain-barcelona-madrid", "barcelona-gaudi-montserrat-3n4d-guide",
            "spain-andalusia-seville-granada", "spain-travel-tips-siesta-dining-guide",
            "europe-ees-etias-guide", "barcelona-sagrada-familia-park-guell-guide",
        ],
        "ctaTitle": "마요르카 숙소·투어",
        "ctaText": "팔마 구시가지에 묵으면 대성당·항구가 도보권입니다. 서부 산악은 하루만 렌터카를 빌려 발데모사·데이아·소예르를 잇는 편이 효율적입니다.",
        "fxNote": "2026-12-15 확인 · trendesoller.com·tib.org·emtpalma.cat·catedraldemallorca.org 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["소예르 열차는 지금 운행하나요?",
             "2026년 11월 23일부터 2027년 2월 1일까지 운휴입니다. 그 기간에는 팔마 인테르모달에서 204번 버스(06:10~00:00, 30분 간격)로 소예르 35~40분, 포르트까지 45분입니다."],
            ["소예르 열차 요금은 얼마인가요?",
             "팔마~소예르 편도 23유로·왕복 30유로, 부뇨라 구간은 11·19유로입니다. 트램은 편도 10유로이고, 열차+트램 왕복 콤보가 40유로로 따로 사는 것보다 10유로 쌉니다."],
            ["대중교통이 정말 무료인가요?",
             "2026년에도 TIB 간선버스·기차·지하철이 타리헤타 우니카(또는 인테르모달) 카드로 0유로입니다. 현금이나 일반 은행카드는 정상 요금이고, 카드 잔액은 5유로 이상 두는 것이 권장됩니다."],
            ["공항에서 시내까지 어떻게 가나요?",
             "EMT A1 버스가 플라사 데스파냐까지 25분·5유로입니다. 택시는 50~70유로이고, 소예르로 바로 가는 버스나 열차는 공항에 없어 시내에서 갈아타야 합니다."],
            ["12월에 뭘 입어야 하나요?",
             "팔마 낮은 15~17도로 온화하지만 아침은 6~10도, 산악(발데모사·소예르)은 더 춥습니다. 얇은 패딩과 바람막이, 트레킹화를 챙기면 충분합니다."],
        ],
    },
    {
        "slug": "koh-samui-ang-thong-3n4d-guide",
        "category": "동남아",
        "navTitle": "코사무이 3박4일 — 앙통 12/16 재개",
        "h1": "코사무이 3박4일, <em>앙통이 열리는 날</em>",
        "seoTitle": "코사무이 3박4일 — 앙통 폐쇄 12/15까지·입장료 300바트 | 트립픽",
        "dek": "앙통 국립공원은 11월 1일~12월 15일 폐쇄, 12월 16일 재개입니다. 입장료는 성인 300바트, 투어는 1,800바트부터, 방콕 직항은 3,000바트부터입니다.",
        "desc": "코사무이·앙통 3박4일 정리. 앙통 11/1~12/15 폐쇄·12/16 재개, 입장료 300바트, 투어 1,800~3,000바트, BKK 직항 3,000~5,500바트, 페리 230~450바트, 숙소 지역 비교까지 확인.",
        "keywords": "코사무이 3박4일, 앙통 국립공원 폐쇄, 앙통 입장료 300바트, 앙통 투어 가격, 코사무이 직항, 수랏타니 페리, 코사무이 숙소 지역, 차웽 보풋 라마이, 코사무이 12월 날씨, 코사무이 송태우",
        "image": "images/v115/koh-samui-ang-thong-3n4d-guide.jpg",
        "ogImage": "images/og/v115-samui-og.jpg",
        "imageAlt": "차웽 해변과 코사무이 바다",
        "imageCredit": "사진: Damian Moore / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": "bangkok",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-backpack-swisston", "cp-neckpillow-rango"],
        "related": [
            "bangkok-3-packages", "thailand-cities-comparison-guide",
            "bangkok-thailand-travel-tips-scam-guide", "thailand-souvenir-list",
            "thai-songkran-chiangmai-bangkok-guide", "esim-roaming-insurance-guide",
        ],
        "ctaTitle": "코사무이 숙소·앙통 투어",
        "ctaText": "앙통은 재개 직후 배가 빨리 찹니다. 무료 취소가 되는 투어를 먼저 잡고, 숙소는 보풋이나 차웽 중 하나로 정하면 이동이 단순해집니다.",
        "fxNote": "2026-12-15 확인 · 태국 국립공원청(DNP)·방콕항공·시트란·라자·롬프라야 시각표 기준 · 1바트 = 39.50원",
        "faq": [
            ["앙통은 언제 갈 수 있나요?",
             "2026년은 11월 1일~12월 15일 폐쇄였고 12월 16일 재개 예정입니다. 재개는 날씨에 따라 며칠 밀릴 수 있어, 12월 하순 예약이라면 무료 취소 조건을 확인하세요."],
            ["입장료는 투어비에 포함되나요?",
             "대부분 별도입니다. 외국인 성인 300바트, 어린이(3~14세) 150바트를 당일 현금으로 냅니다. 일부 상품은 포함이라고 표시하니 예약 화면에서 확인하세요."],
            ["방콕에서 어떻게 가나요?",
             "방콕항공 BKK~USM 직항이 1시간 20분·3,000~5,500바트입니다. 값이 중요하면 돈므앙에서 수랏타니(URT)로 2,000바트 안팎으로 간 뒤 버스 1시간과 페리 1시간 30분(230바트~)을 더합니다."],
            ["페리는 어디서 타나요?",
             "본토 돈삭 부두에서 시트란(나톤·230바트), 라자(리빠노이·250바트)가 매시간, 롬프라야 카타마란이 45분·450바트로 뜹니다. 수랏타니 시내에서 돈삭까지 버스로 1시간 걸립니다."],
            ["12월에 가도 괜찮나요?",
             "12월 중순은 몬순 끝이라 비는 줄지만 파도가 남습니다. 배 멀미약을 준비하고 첫날은 가벼운 일정으로 두세요. 1~2월이 날씨는 가장 좋고 값도 가장 비쌉니다."],
        ],
    },
    {
        "slug": "cairns-great-barrier-reef-kuranda-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "케언즈 3박4일 — 리프 275달러·쿠란다 145.50",
        "h1": "케언즈 3박4일, <em>리프와 열대우림</em>을 하루씩",
        "seoTitle": "케언즈 3박4일 — 리프 275~338달러·쿠란다 콤보 145.50 | 트립픽",
        "dek": "리프 하루는 275~338달러에 EMC 8.50달러가 붙고, 쿠란다 콤보(열차+스카이레일)는 145.50달러입니다. 12월은 스팅어 시즌이라 입수복이 필요합니다.",
        "desc": "케언즈 3박4일 정리. 리프 투어 275~338달러·EMC 8.50, 쿠란다 콤보 145.50·스카이레일 왕복 111, 연료할증 10·이송 45, 12월 스팅어 시즌과 대안 일정까지 2026 공식 요금 확인.",
        "keywords": "케언즈 3박4일, 그레이트 배리어 리프 가격, 쿠란다 스카이레일 요금, 시닉 레일웨이 콤보, 리프 EMC, 케언즈 리프 투어 비교, 에스플러네이드 라군, 케언즈 12월 날씨, 케언즈 스팅어, 쿠란다 가는 법",
        "image": "images/v115/cairns-great-barrier-reef-kuranda-3n4d-guide.jpg",
        "ogImage": "images/og/v115-cairns-og.jpg",
        "imageAlt": "케언즈 그레이트 배리어 리프 항공 전경",
        "imageCredit": "사진: Ank Kumar / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "sydney",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-backpack-swisston", "cp-neckpillow-rango"],
        "related": [
            "sydney-australia-travel-tips-essentials-guide", "oceania-eta-nzeta",
            "flight-layover-transit-tips-guide", "travel-insurance-guide",
            "flight-cheap-booking-baggage", "overseas-rental-car-deposit-insurance-guide",
        ],
        "ctaTitle": "케언즈 리프·쿠란다 예약",
        "ctaText": "리프는 날씨가 결정합니다. 우기에는 출항 취소가 생기니 무료 취소 조건과 대체 날짜 가능 여부를 예약 전에 확인하세요.",
        "fxNote": "2026-12-15 확인 · skyrail.com.au 2026-04-01~2027-03-31 요금표·운영사 공식가·EMC 고시 기준 · 1호주달러 = 899.28원",
        "faq": [
            ["리프 투어는 얼마인가요?",
             "외곽 리프 당일 투어가 성인 275~338달러입니다. 에볼루션 275, 리프 익스피리언스 280, 오션 프리덤 289, 그레이트 어드벤처스 312, 리프 매직 325~, 퀵실버 338달러입니다."],
            ["EMC와 연료할증은 따로 내나요?",
             "EMC(환경관리부담금)는 1인 8.50달러로 대개 표에 포함돼 있습니다. 퀵실버·그레이트 어드벤처스는 연료할증 10달러(어린이 5달러)를 예약 시 따로 받고, 리프 매직은 받지 않습니다."],
            ["쿠란다는 어떻게 도나요?",
             "올라갈 때 시닉 레일웨이, 내려올 때 스카이레일(또는 반대) 콤보가 성인 145.50달러입니다. 스카이레일만 왕복하면 111달러, 시내 픽업을 붙이면 138달러입니다."],
            ["12월에 수영할 수 있나요?",
             "수영은 가능하지만 해파리(스팅어) 시즌이라 라이크라 슈트를 입어야 합니다. 투어사가 제공하고, 맨살로 들어가지 않는 것이 원칙입니다."],
            ["며칠이면 충분한가요?",
             "리프 하루, 쿠란다 하루면 핵심은 다 봅니다. 3박4일이면 첫날과 마지막 날을 이동·시내에 쓰고 두 개의 큰 투어를 넣기에 맞습니다."],
        ],
    },
    {
        "slug": "georgia-tbilisi-kazbegi-4n5d-guide",
        "category": "유럽·장거리",
        "navTitle": "조지아 4박5일 — 무비자 365일·마슈르카 20라리",
        "h1": "트빌리시·카즈베기 4박5일, <em>무비자 1년</em>의 나라",
        "seoTitle": "조지아 4박5일 — 무비자 365일·보험 의무·카즈베기 20라리 | 트립픽",
        "dek": "한국인은 무비자 365일이고, 2026년 1월부터 보장 3만 라리 보험증권이 필요합니다. 공항 337번은 1라리, 카즈베기 마슈르카는 20라리입니다.",
        "desc": "조지아 4박5일 정리. 무비자 365일·보험 3만 라리 의무, 337번 1라리, 메트로 1라리, 카즈베기 마슈르카 20라리·시각표, 게르게티 차 50~70라리, 2인 58만 원~까지 2026-12 확인.",
        "keywords": "조지아 4박5일, 트빌리시 카즈베기, 조지아 무비자 365일, 조지아 여행자보험 의무, 트빌리시 공항 337번, 메트로마니 카드, 카즈베기 마슈르카, 게르게티 삼위일체 성당, 조지아 와인 투어, 트빌리시 물가",
        "image": "images/v115/georgia-tbilisi-kazbegi-4n5d-guide.jpg",
        "ogImage": "images/og/v115-georgia-og.jpg",
        "imageAlt": "카즈베기 게르게티 삼위일체 성당",
        "imageCredit": "사진: Andrzej Wójtowicz / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-backpack-swisston", "cp-neckpillow-rango"],
        "related": [
            "flight-layover-transit-tips-guide", "travel-insurance-guide",
            "esim-roaming-insurance-guide", "europe-ees-etias-guide",
            "overseas-card-dcc-atm-tips-guide", "travel-card-fees-comparison",
        ],
        "ctaTitle": "트빌리시 숙소·투어",
        "ctaText": "구시가지에 묵으면 나리칼라·온천지구가 도보권입니다. 카즈베기는 1박을 넣어야 게르게티 성당을 아침 빛에 볼 수 있습니다.",
        "fxNote": "2026-12-15 확인 · 조지아 정령 255호·외교부·대사관 안내·티빌리시 교통 요금 기준 · 1라리 = 512원",
        "faq": [
            ["조지아는 정말 무비자인가요?",
             "네. 정령 255호 무비자 명단에 한국이 있고 1회 입국 365일까지 체류할 수 있습니다. 도착비자 제도는 없습니다. 다만 입국 목적을 설명하지 못하면 거절될 수 있어 귀국 항공권과 숙소 예약을 준비하세요."],
            ["여행자보험이 꼭 필요한가요?",
             "2026년 1월 1일부터 조지아 입국 관광객에게 보장 3만 라리(약 1,540만 원) 이상 건강·상해 보험이 요구됩니다. 영문 증서로, 체류 전 기간을 덮어야 합니다."],
            ["공항에서 시내까지 얼마인가요?",
             "337번 버스가 1라리(해외카드 1.50라리)로 1시간 걸립니다. 볼트는 25~35라리, 공항 공식 택시는 60~80라리입니다. 밤 11시 이후에는 버스가 없습니다."],
            ["카즈베기는 어떻게 가나요?",
             "디두베 버스터미널에서 마슈르카로 20라리·3시간입니다. 08시부터 저녁까지 여러 편이 있고 현금만 받습니다. 셰어택시는 40~60라리, 전용차 하루는 150~250라리입니다."],
            ["게르게티 성당은 걸어갈 수 있나요?",
             "6km 완만한 산길로 2시간쯤 걸립니다. 겨울에는 눈과 진창이라 차를 권합니다. 마을에서 왕복 차 50~70라리(1인 15~20라리)이고 45분 대기가 포함됩니다."],
        ],
    },
]

EXTRA = {
    "cinque-terre-monterosso-vernazza-daytrip-guide": {"hub": None, "regions": ["long"], "tags": ["일정", "교통패스"], "stayRegions": []},
    "mallorca-palma-soller-3n4d-guide": {"hub": "barcelona", "regions": ["long"], "tags": ["일정", "교통패스"], "stayRegions": []},
    "koh-samui-ang-thong-3n4d-guide": {"hub": "bangkok", "regions": ["sea"], "tags": ["일정", "섬"], "stayRegions": []},
    "cairns-great-barrier-reef-kuranda-3n4d-guide": {"hub": "sydney", "regions": ["long"], "tags": ["일정", "자연"], "stayRegions": []},
    "georgia-tbilisi-kazbegi-4n5d-guide": {"hub": None, "regions": ["long"], "tags": ["일정", "겨울"], "stayRegions": []},
}

HUB_TOP = {
    "barcelona": "mallorca-palma-soller-3n4d-guide",
    "bangkok": "koh-samui-ang-thong-3n4d-guide",
    "sydney": "cairns-great-barrier-reef-kuranda-3n4d-guide",
    "rome": "cinque-terre-monterosso-vernazza-daytrip-guide",
}

BACK = {
    "italy-rome-florence-venice": ["cinque-terre-monterosso-vernazza-daytrip-guide"],
    "italy-florence-uffizi-duomo-ticket-guide": ["cinque-terre-monterosso-vernazza-daytrip-guide"],
    "roma-pass-vs-omnia-card-colosseum-vatican-guide": ["cinque-terre-monterosso-vernazza-daytrip-guide"],
    "venice-dolomites-northern-italy-course": ["cinque-terre-monterosso-vernazza-daytrip-guide"],
    "italy-travel-tips-zlt-pickpocket-guide": ["cinque-terre-monterosso-vernazza-daytrip-guide"],
    "italy-9d-packages": ["cinque-terre-monterosso-vernazza-daytrip-guide"],
    "europe-train-eurail-vs-point": ["cinque-terre-monterosso-vernazza-daytrip-guide"],
    "europe-pickpocket-tax-refund-guide": ["cinque-terre-monterosso-vernazza-daytrip-guide",
                                           "mallorca-palma-soller-3n4d-guide"],
    "spain-barcelona-madrid": ["mallorca-palma-soller-3n4d-guide"],
    "barcelona-gaudi-montserrat-3n4d-guide": ["mallorca-palma-soller-3n4d-guide"],
    "spain-andalusia-seville-granada": ["mallorca-palma-soller-3n4d-guide"],
    "spain-travel-tips-siesta-dining-guide": ["mallorca-palma-soller-3n4d-guide"],
    "barcelona-sagrada-familia-park-guell-guide": ["mallorca-palma-soller-3n4d-guide"],
    "europe-ees-etias-guide": ["mallorca-palma-soller-3n4d-guide", "georgia-tbilisi-kazbegi-4n5d-guide"],
    "bangkok-3-packages": ["koh-samui-ang-thong-3n4d-guide"],
    "thailand-cities-comparison-guide": ["koh-samui-ang-thong-3n4d-guide"],
    "bangkok-thailand-travel-tips-scam-guide": ["koh-samui-ang-thong-3n4d-guide"],
    "thailand-souvenir-list": ["koh-samui-ang-thong-3n4d-guide"],
    "thai-songkran-chiangmai-bangkok-guide": ["koh-samui-ang-thong-3n4d-guide"],
    "sydney-australia-travel-tips-essentials-guide": ["cairns-great-barrier-reef-kuranda-3n4d-guide"],
    "oceania-eta-nzeta": ["cairns-great-barrier-reef-kuranda-3n4d-guide"],
    "newzealand-north-island-auckland-rotorua-guide": ["cairns-great-barrier-reef-kuranda-3n4d-guide"],
    "flight-layover-transit-tips-guide": ["cairns-great-barrier-reef-kuranda-3n4d-guide",
                                         "georgia-tbilisi-kazbegi-4n5d-guide"],
    "travel-insurance-guide": ["cairns-great-barrier-reef-kuranda-3n4d-guide",
                               "georgia-tbilisi-kazbegi-4n5d-guide"],
    "flight-cheap-booking-baggage": ["cairns-great-barrier-reef-kuranda-3n4d-guide"],
    "overseas-rental-car-deposit-insurance-guide": ["cairns-great-barrier-reef-kuranda-3n4d-guide"],
    "esim-roaming-insurance-guide": ["georgia-tbilisi-kazbegi-4n5d-guide", "koh-samui-ang-thong-3n4d-guide"],
    "overseas-card-dcc-atm-tips-guide": ["georgia-tbilisi-kazbegi-4n5d-guide"],
    "travel-card-fees-comparison": ["georgia-tbilisi-kazbegi-4n5d-guide"],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v115pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v115pre")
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
            for dst in dsts:
                if dst in rel:
                    rel.remove(dst)
                rel.insert(0, dst)
            if len(rel) > 8:
                del rel[8:]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v115pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v115pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v115pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v115pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        top = HUB_TOP.get(hub["slug"])
        if not top:
            continue
        guides = [x for x in (hub.get("guides") or []) if x != top]
        hub["guides"] = [top] + guides
        print(f"  허브 {hub['slug']}: {len(hub['guides'])}편")
    for slug, item in EXTRA.items():
        hub_slug = item.get("hub")
        if not hub_slug:
            continue
        for hub in h["cities"]:
            if hub["slug"] != hub_slug:
                continue
            guides = [x for x in (hub.get("guides") or []) if x != slug]
            hub["guides"] = guides + [slug]
            print(f"  허브 {hub_slug} + {slug} → {len(hub['guides'])}편")
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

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
