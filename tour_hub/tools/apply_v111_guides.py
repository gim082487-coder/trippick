#!/usr/bin/env python3
"""v111: 신규 가이드 5편(439→444)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v111_guides.py

주제는 고검색량 패스·도시 가이드로, 기존 439편에 같은 주제의 전용 글이 0건인 곳이다.
  · 서울 기후동행카드 단기권 — 기존 서울 글은 코스·맛집 중심
  · 비짓부산패스 — 기존 부산 글은 해운대·요트·페리 중심
  · 로마 패스 vs 옴니아 — 기존 로마 글은 예약 절차·광장 코스 중심
  · 아이 암스테르담 시티카드 vs GVB — 기존 암스테르담 글은 운하·미술관 예약 중심
  · 에든버러·스코틀랜드 3박4일 — 스코틀랜드 전용 글 0건
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-11"

NEW = [
    {
        "slug": "seoul-climate-card-tourist-pass-guide",
        "category": "국내",
        "navTitle": "기후동행카드 단기권 — 1일 5,000원",
        "h1": "서울 3일, <em>10,000원</em>으로 다닙니다",
        "seoTitle": "서울 기후동행카드 단기권 2026 — 1일 5,000·3일 10,000·30일권 폐지 | 트립픽",
        "dek": "단기권은 1일 5,000원, 3일 10,000원, 7일 20,000원입니다. 신분당선·GTX는 안 되고 인천공항은 하차만, 따릉이는 빠집니다. 30일권이 2026년 10월 폐지된 이유까지 정리했습니다.",
        "desc": "서울 기후동행카드 단기권 정리. 1일 5,000·2일 8,000·3일 10,000·5일 15,000·7일 20,000, 공항철도 하차만, 신분당선·GTX 제외, 실물카드 3,000원, K-패스·모두의 카드 비교까지 2026-12-11 확인.",
        "keywords": "서울 기후동행카드 단기권, 기후동행카드 1일권 5000원, 3일권 10000원, 기후동행카드 30일권 폐지, 인천공항 하차, 신분당선 제외, 따릉이 미포함, K-패스 차이, 모두의 카드",
        "image": "images/v111/seoul-climate-card-tourist-pass-guide.jpg",
        "ogImage": "images/og/v111-seoul-og.jpg",
        "imageAlt": "서울 지하철 청량리역 승강장",
        "imageCredit": "사진: LERK / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "seoul",
        "tours": ["seoul_night_citybus", "seoul_nami_garden"],
        "essentials": ["cp-powerbank-spidy", "cp-adapter-nemotab", "cp-carrier-botn-20"],
        "related": [
            "seoul-korea-travel-tips-transit-apps-guide", "seoul-gyeongbokgung-bukchon-hanbok-guide",
            "seoul-yeouido-hannam-seongsu-2n3d-course", "seoul-seongsu-bukchon-1d",
            "visit-busan-pass-24-48h-big3-big5-guide", "incheon-airport-smartpass-lounge",
        ],
        "ctaTitle": "서울 3일 고정",
        "ctaText": "하루 3회 이상 타면 3일권 10,000원이 답입니다. 공항철도 승차권만 따로 챙기세요.",
        "fxNote": "2026-12-11 확인 · 서울시 교통정책과·서울시 물가정보·국토교통부 K-패스 기준",
        "faq": [
            ["기후동행카드 단기권은 얼마인가요?",
             "1일 5,000원, 2일 8,000원, 3일 10,000원, 5일 15,000원, 7일 20,000원입니다. 청소년 7일권은 13,000원이지만 2027년 1월 1일부터 중단됩니다. 단기권에는 따릉이와 한강버스가 포함되지 않습니다."],
            ["아이폰에서도 쓸 수 있나요?",
             "모바일카드는 안드로이드 OS 12 이상만 됩니다. 아이폰은 실물카드를 사야 하고 카드값 3,000원이 듭니다. 실물카드는 티머니 카드&페이에 등록해야 환불이 됩니다."],
            ["인천공항에서 서울로 올 때 쓸 수 있나요?",
             "안 됩니다. 인천공항 T1·T2는 하차만 가능하고 승차는 안 됩니다. 서울에서 공항으로 나가는 것은 되지만, 공항철도 직통열차는 별도 승차권이 필요합니다."],
            ["30일권은 왜 없어졌나요?",
             "2026년 1월 정부의 모두의 카드(K-패스) 정액제와 겹치면서 정리됐습니다. 선불 30일권은 2026년 8월 31일까지 충전, 9월 29일까지 사용했고 10월 1일 운영이 끝났습니다. 서울시민은 기후동행패스로 옮겼고, 단기권만 계속 팝니다."],
            ["환불은 어떻게 되나요?",
             "충전금에서 대중교통 실사용액과 수수료 500원을 뺀 금액을 돌려받습니다. 사용 기간 안에만 신청할 수 있고, 기간이 지나면 정상·분실·고장 카드 모두 환불이 안 됩니다. 국내 계좌가 없으면 티머니 본사에서 현금으로 받습니다."],
        ],
    },
    {
        "slug": "visit-busan-pass-24-48h-big3-big5-guide",
        "category": "국내",
        "navTitle": "비짓부산패스 — BIG3 45,000",
        "h1": "부산 패스, <em>세 곳만 골라도</em> 남습니다",
        "seoTitle": "비짓부산패스 2026 — 24시간 55,000·BIG3 45,000·BIG5 손익 계산 | 트립픽",
        "dek": "24시간 55,000원, BIG3 45,000원입니다. 외국인 전용이고 스카이캡슐은 빠집니다. 엑스더스카이·송도케이블카·해변열차 조합이면 정가 69,000원이라 24,000원이 남습니다.",
        "desc": "비짓부산패스 손익 정리. 24h 55,000·48h 85,000·BIG3 45,000·BIG5 65,000, 외국인 전용, 해변열차 모든역권 포함·스카이캡슐 제외, 엑스더스카이 29,000·송도 24,000까지 2026-12-11 확인.",
        "keywords": "비짓부산패스 가격, 비짓부산패스 빅3 빅5 차이, 부산패스 외국인 전용, 해운대 해변열차 패스, 스카이캡슐 포함 여부, 부산엑스더스카이 입장료, 송도해상케이블카 크리스탈",
        "image": "images/v111/visit-busan-pass-24-48h-big3-big5-guide.jpg",
        "ogImage": "images/og/v111-busan-og.jpg",
        "imageAlt": "해운대 해수욕장과 부산 해안",
        "imageCredit": "사진: bryan... / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": "busan",
        "tours": ["busan_sunset_night", "busan_withyacht"],
        "essentials": ["cp-powerbank-spidy", "cp-waterproof-sinji"],
        "related": [
            "busan-haeundae-gwangalli-2d", "busan-yacht", "gyeongju-hwangridangil-2d",
            "busan-fukuoka-ferry-new-camellia-guide", "seoul-climate-card-tourist-pass-guide",
            "seoul-korea-travel-tips-transit-apps-guide",
        ],
        "ctaTitle": "부산 1박2일",
        "ctaText": "A그룹에서 가장 비싼 곳을 먼저 채우고, B그룹은 해변열차·송도케이블카로 정리하면 BIG3가 남습니다.",
        "fxNote": "2026-12-11 확인 · visitbusanpass.com·각 명소 운영사·부산시티투어 기준",
        "faq": [
            ["한국인도 비짓부산패스를 살 수 있나요?",
             "없습니다. 외국인 전용이라 한국 국적자는 구매도 사용도 안 되고, 제휴 시설에서 패스를 내면 입장을 거절당할 수 있습니다. 외국인 여행자는 여권을 들고 다니세요."],
            ["24시간권과 BIG3 중 무엇이 유리한가요?",
             "하루에 값이 센 곳을 3곳 이상 돌면 24시간권(55,000원)이 낫고, 이틀에 걸쳐 3곳만 돌면 BIG3(45,000원)가 쌉니다. BIG3는 첫 입장 후 180일 동안 쓸 수 있어 날짜를 나눠도 됩니다."],
            ["해운대 스카이캡슐도 포함되나요?",
             "아닙니다. 패스에는 해변열차 모든역권(16,000원)만 들어가고, 스카이캡슐은 1대 기준 50,000~60,000원을 따로 내야 합니다. 편도만 팔고 왕복은 없습니다."],
            ["패스 시간은 언제부터 시작되나요?",
             "24·48시간권은 첫 무료 명소에서 입장권을 받은 시각부터입니다. 달력 날짜가 아니라 시간으로 세니, 늦은 오후에 시작하면 다음 날 오전에 끝납니다. BIG3·BIG5는 첫 사용 후 180일입니다."],
            ["모바일 패스로 지하철·버스를 탈 수 있나요?",
             "안 됩니다. 교통카드 기능은 실물 카드에만 있고, 그것도 별도로 충전해야 합니다. 모바일 패스는 실물 카드로 교환할 수도 없습니다."],
        ],
    },
    {
        "slug": "roma-pass-vs-omnia-card-colosseum-vatican-guide",
        "category": "유럽·장거리",
        "navTitle": "로마 패스 vs 옴니아 — 38 vs 149유로",
        "h1": "로마 패스, <em>바티칸은 없습니다</em>",
        "seoTitle": "로마 패스 2026 — 48h 38유로·72h 62.90 vs 옴니아 149유로 손익 | 트립픽",
        "dek": "로마 패스는 48시간 38유로, 72시간 62.90유로이고 바티칸은 포함되지 않습니다. 콜로세움·보르게세 예약 수수료 2유로와 아레나 제외까지 계산했습니다.",
        "desc": "로마 패스 vs 옴니아 카드 정리. 48h 38·72h 62.90, 무료 1~2곳, 콜로세움 18·예약 2유로·아레나 제외, 바티칸 20(+5), ATAC 22, 옴니아 149의 손익분기까지 2026-12-11 확인.",
        "keywords": "로마 패스 가격, 로마 패스 72시간 62.90, 로마 패스 바티칸 포함, 옴니아 카드 149유로, 콜로세움 예약 수수료 2유로, 로마 패스 아레나 제외, ATAC 72시간",
        "image": "images/v111/roma-pass-vs-omnia-card-colosseum-vatican-guide.jpg",
        "ogImage": "images/og/v111-rome-og.jpg",
        "imageAlt": "로마 콜로세움과 포로 로마노",
        "imageCredit": "사진: Wilfredo Rodríguez / Wikimedia Commons, CC0",
        "toolHub": "rome",
        "tours": ["it_colosseum", "it_vat_guided"],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer"],
        "related": [
            "rome-vatican-colosseum-booking-guide", "rome-trevi-pantheon-spanish-steps-guide",
            "italy-rome-florence-venice", "paris-museum-pass-vs-individual-tickets-guide",
            "italy-travel-tips-zlt-pickpocket-guide", "rome-south-italy-daytrip-guide",
        ],
        "ctaTitle": "로마 3일 고정",
        "ctaText": "콜로세움·보르게세·바티칸을 3일에 나누면 패스 72시간 + 바티칸 25유로가 옴니아보다 50유로 이상 쌉니다.",
        "fxNote": "2026-12-11 확인 · romapass.it·omniavaticanrome.org·museivaticani.va·ATAC 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["로마 패스로 바티칸 박물관에 갈 수 있나요?",
             "안 됩니다. 바티칸은 로마시가 아니라 바티칸시국이라 로마 패스에 없습니다. 바티칸까지 한 장으로 묶는 상품은 옴니아 카드뿐입니다."],
            ["콜로세움 예약이 꼭 필요한가요?",
             "필수입니다. 로마 패스 소지자도 로마 패스 앱에서 날짜·시간을 잡아야 하고, 티켓토네 수수료 2유로가 붙습니다. 최소 10일, 성수기는 20일 전에 예약하세요."],
            ["48시간과 72시간 중 무엇이 이득인가요?",
             "72시간(62.90유로)은 무료 2곳이라 콜로세움과 보르게세를 채우면 정가 34유로를 아낍니다. 48시간(38유로)은 무료 1곳뿐이라, 2일 일정이면 패스 없이 개별 구매(53유로)가 더 쌉니다."],
            ["옴니아 149유로는 값어치가 있나요?",
             "바티칸+로마 패스 72시간+관광버스+라테라노+마메르티노를 모두 쓰면 값이 맞습니다. 다만 2027년 1월 1일부터 사용하는 카드에는 관광버스가 빠지니, 그 뒤 여행이면 로마 패스와 바티칸을 따로 사는 편이 낫습니다."],
            ["콜로세움 아레나·지하층도 패스로 들어가나요?",
             "안 됩니다. 패스는 1·2층 일반 관람만 되고 아레나·지하층·벨베데레는 제외입니다. 그쪽을 보려면 풀 익스피리언스 24유로를 따로 사야 합니다."],
        ],
    },
    {
        "slug": "amsterdam-i-amsterdam-city-card-vs-gvb-guide",
        "category": "유럽·장거리",
        "navTitle": "암스테르담 카드 — 67~140유로",
        "h1": "암스테르담 카드, <em>반 고흐는 없습니다</em>",
        "seoTitle": "아이 암스테르담 시티카드 vs GVB 2026 — 67~140유로 손익 계산 | 트립픽",
        "dek": "시티카드는 24시간 67유로부터이고 GVB 교통·운하 크루즈·자전거가 포함됩니다. 반 고흐(25유로)와 안네 프랑크의 집(16.50유로), 공항 열차는 빠집니다.",
        "desc": "아이 암스테르담 시티카드 정리. 24h 67·48h 94·72h 115·96h 130·120h 140유로, 반 고흐·안네 프랑크 미포함, GVB 72h 21.50, NS 공항 5.50, 박물관 정가와 손익까지 2026-12-11 확인.",
        "keywords": "아이 암스테르담 시티카드 가격, 암스테르담 시티카드 반고흐 포함, 안네 프랑크의 집 미포함, GVB 72시간 21.50, 암스테르담 공항 열차 5.50, 시티카드 120시간, 익스플로러 카드",
        "image": "images/v111/amsterdam-i-amsterdam-city-card-vs-gvb-guide.jpg",
        "ogImage": "images/og/v111-amsterdam-og.jpg",
        "imageAlt": "암스테르담 프린센그라흐트 운하",
        "imageCredit": "사진: Aforaseem / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "amsterdam",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer"],
        "related": [
            "amsterdam-canal-cruise-anne-frank-vangogh-guide", "belgium-brussels-bruges-ghent-2n3d-guide",
            "paris-london-5n7d", "europe-ees-etias-guide",
            "swiss-travel-pass-vs-half-fare-guide", "berlin-3n4d-guide",
        ],
        "ctaTitle": "암스테르담 3일",
        "ctaText": "박물관 4곳+크루즈면 72시간 카드, 2곳이면 GVB 72시간이 답입니다. 반 고흐·안네 프랑크는 따로 예약하세요.",
        "fxNote": "2026-12-11 확인 · iamsterdam.com·GVB·각 박물관 공식 요금 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["반 고흐 미술관과 안네 프랑크의 집이 포함되나요?",
             "둘 다 포함되지 않습니다. 반 고흐는 25유로(2027년 26유로), 안네 프랑크의 집은 16.50유로(2027년 17유로)를 따로 내고 각각 예약해야 합니다. 시티카드로는 할인도 안 됩니다."],
            ["공항에서 시내로 카드로 갈 수 있나요?",
             "안 됩니다. 스키폴 공항 열차는 NS라서 편도 5.50유로를 따로 내야 합니다. 공항까지 한 장으로 묶으려면 암스테르담 트래블 티켓(1일 20유로)을 사야 합니다."],
            ["24시간과 72시간 중 어느 쪽이 이득인가요?",
             "24시간(67유로)은 큰 박물관 3곳+교통이면 본전입니다. 72시간(115유로)은 박물관 4곳+교통+크루즈(20유로)를 쓰면 개별 127유로보다 쌉니다. 3일 동안 박물관 2곳만 보면 GVB 72시간(21.50유로)이 훨씬 쌉니다."],
            ["익스플로러 카드는 무엇이 다른가요?",
             "익스플로러는 3·5·7곳을 고르는 카드로 5일 유효하고 GVB 교통이 없습니다. 디지털로만 팝니다. 교통·크루즈·자전거까지 필요하면 토털 익스피리언스를 골라야 합니다."],
            ["크루즈와 자전거는 어떻게 쓰나요?",
             "운하 크루즈는 1회 포함이고 10:00~18:00 사이에 타면 됩니다. 예약은 필요 없습니다. 자전거는 24시간 1회 대여가 포함되며 보증금은 별도입니다."],
        ],
    },
    {
        "slug": "edinburgh-scotland-highlands-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "에든버러 3박4일 — 성 23.50",
        "h1": "에든버러 3박4일, <em>증기기차는 4월부터</em>",
        "seoTitle": "에든버러·스코틀랜드 하이랜드 3박4일 — 성 23.50·자코바이트 76 | 트립픽",
        "dek": "에든버러성 온라인 23.50파운드, 공항 트램 7.90파운드, 하이랜드 1일 투어 56파운드입니다. 자코바이트는 2027년 4월 5일~10월 29일에만 다닙니다.",
        "desc": "에든버러·스코틀랜드 3박4일 정리. 성 23.50(현장 26), 공항 트램 7.90, 스카이 3일 투어 220, 자코바이트 76·4~10월, 스코트레일 몰레이그 9.20, 1인 예산까지 2026-12-11 확인.",
        "keywords": "에든버러 3박4일, 에든버러성 입장료 23.50, 에든버러 공항 트램 7.90, 스카이섬 3일 투어 가격, 자코바이트 증기기관차 2027, 스코틀랜드 하이랜드 투어, 글렌피넌 고가교",
        "image": "images/v111/edinburgh-scotland-highlands-3n4d-guide.jpg",
        "ogImage": "images/og/v111-edinburgh-og.jpg",
        "imageAlt": "겨울 에든버러성",
        "imageCredit": "사진: Peulle / Wikimedia Commons, CC BY 4.0",
        "toolHub": "london",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-umbrella-crocodile", "cp-passport-reindeer"],
        "related": [
            "london-4n5d-course-budget", "london-harry-potter-studio-booking-guide",
            "uk-eta-application-guide", "europe-train-eurail-vs-point",
            "london-transport-heathrow-guide", "europe-ees-etias-guide",
        ],
        "ctaTitle": "에든버러 3박",
        "ctaText": "성을 온라인으로 먼저 잡고, 이틀은 하이랜드에 쓰세요. 4~10월이 아니면 증기기차 대신 스코트레일입니다.",
        "fxNote": "2026-12-11 확인 · Edinburgh Trams·Historic Environment Scotland·West Coast Railways·ScotRail·Timberbush 기준 · 1파운드 = 1,757.98원",
        "faq": [
            ["자코바이트 증기기관차는 언제 타나요?",
             "2027년 시즌은 4월 5일~10월 29일(오전편 매일), 오후편은 5월 3일~9월 24일입니다. 성인 스탠더드 76파운드, 1등석 116파운드이고 편도 표는 없이 당일 왕복만 팝니다. 예약 수수료가 최소 3.75파운드 붙습니다."],
            ["에든버러성 티켓은 얼마인가요?",
             "온라인 성인 23.50파운드, 현장 26파운드입니다. 경로·실업 19/21파운드, 어린이(7~15세) 11.50/13파운드이고 오디오가이드는 4파운드입니다. 온라인에서 매진되면 현장에서도 팔지 않습니다."],
            ["공항에서 시내까지 어떻게 가나요?",
             "트램이 편도 7.90파운드·오픈 리턴 9.50파운드로 프린시스 스트리트까지 30~35분입니다. 에어링크 100번 버스는 6파운드·왕복 8.50파운드로 25분입니다. 시내만 다니면 시티 데이 6파운드면 됩니다."],
            ["스카이섬은 당일치기로 가능한가요?",
             "사실상 어렵습니다. 에든버러에서 스카이섬까지 왕복 10시간이 넘어 3일 투어(220~225파운드)가 최소 단위입니다. 하루만 내려면 로크네스·글렌코 1일 투어(55~65파운드)를 고르세요."],
            ["증기기차를 못 타면 무엇으로 가나요?",
             "스코트레일 디젤 열차가 같은 선로를 1시간 24분에 달립니다. 포트 윌리엄–몰레이그 편도 9.20파운드부터이고 어드밴스는 5파운드대까지 내려갑니다. 글렌피넌 고가교도 같은 구간입니다."],
        ],
    },
]

BACK = {
    # 서울
    "seoul-korea-travel-tips-transit-apps-guide": ["seoul-climate-card-tourist-pass-guide"],
    "seoul-gyeongbokgung-bukchon-hanbok-guide": ["seoul-climate-card-tourist-pass-guide"],
    "seoul-yeouido-hannam-seongsu-2n3d-course": ["seoul-climate-card-tourist-pass-guide"],
    "seoul-seongsu-bukchon-1d": ["seoul-climate-card-tourist-pass-guide"],
    "seoul-lotteworld-everland-ticket-transfer-guide": ["seoul-climate-card-tourist-pass-guide"],
    "incheon-airport-smartpass-lounge": ["seoul-climate-card-tourist-pass-guide"],
    # 부산
    "busan-haeundae-gwangalli-2d": ["visit-busan-pass-24-48h-big3-big5-guide"],
    "busan-yacht": ["visit-busan-pass-24-48h-big3-big5-guide"],
    "busan-incheon-departure-cruise-guide": ["visit-busan-pass-24-48h-big3-big5-guide"],
    "busan-fukuoka-ferry-new-camellia-guide": ["visit-busan-pass-24-48h-big3-big5-guide"],
    "gyeongju-hwangridangil-2d": ["visit-busan-pass-24-48h-big3-big5-guide"],
    "ulleung-2n3d": ["visit-busan-pass-24-48h-big3-big5-guide"],
    # 로마
    "rome-vatican-colosseum-booking-guide": ["roma-pass-vs-omnia-card-colosseum-vatican-guide"],
    "rome-trevi-pantheon-spanish-steps-guide": ["roma-pass-vs-omnia-card-colosseum-vatican-guide"],
    "rome-south-italy-daytrip-guide": ["roma-pass-vs-omnia-card-colosseum-vatican-guide"],
    "italy-rome-florence-venice": ["roma-pass-vs-omnia-card-colosseum-vatican-guide"],
    "italy-9d-packages": ["roma-pass-vs-omnia-card-colosseum-vatican-guide"],
    "italy-florence-uffizi-duomo-ticket-guide": ["roma-pass-vs-omnia-card-colosseum-vatican-guide"],
    "italy-travel-tips-zlt-pickpocket-guide": ["roma-pass-vs-omnia-card-colosseum-vatican-guide"],
    "paris-museum-pass-vs-individual-tickets-guide": ["roma-pass-vs-omnia-card-colosseum-vatican-guide"],
    # 암스테르담
    "amsterdam-canal-cruise-anne-frank-vangogh-guide": ["amsterdam-i-amsterdam-city-card-vs-gvb-guide"],
    "belgium-brussels-bruges-ghent-2n3d-guide": ["amsterdam-i-amsterdam-city-card-vs-gvb-guide"],
    "berlin-3n4d-guide": ["amsterdam-i-amsterdam-city-card-vs-gvb-guide"],
    "paris-london-5n7d": ["amsterdam-i-amsterdam-city-card-vs-gvb-guide", "edinburgh-scotland-highlands-3n4d-guide"],
    "europe-ees-etias-guide": ["amsterdam-i-amsterdam-city-card-vs-gvb-guide", "edinburgh-scotland-highlands-3n4d-guide"],
    "europe-christmas-market-winter-course": ["amsterdam-i-amsterdam-city-card-vs-gvb-guide"],
    "swiss-travel-pass-vs-half-fare-guide": ["amsterdam-i-amsterdam-city-card-vs-gvb-guide"],
    # 에든버러·영국
    "london-4n5d-course-budget": ["edinburgh-scotland-highlands-3n4d-guide"],
    "london-harry-potter-studio-booking-guide": ["edinburgh-scotland-highlands-3n4d-guide"],
    "uk-eta-application-guide": ["edinburgh-scotland-highlands-3n4d-guide"],
    "london-transport-heathrow-guide": ["edinburgh-scotland-highlands-3n4d-guide"],
    "london-uk-travel-tips-essentials-guide": ["edinburgh-scotland-highlands-3n4d-guide"],
    "london-oyster-vs-contactless-card-guide": ["edinburgh-scotland-highlands-3n4d-guide"],
    "europe-train-eurail-vs-point": ["edinburgh-scotland-highlands-3n4d-guide", "roma-pass-vs-omnia-card-colosseum-vatican-guide"],
}

EXTRA = {
    "seoul-climate-card-tourist-pass-guide": {"hub": "seoul", "regions": ["kr"], "tags": ["교통패스", "가성비"], "stayRegions": []},
    "visit-busan-pass-24-48h-big3-big5-guide": {"hub": "busan", "regions": ["kr"], "tags": ["교통패스", "입장권"], "stayRegions": []},
    "roma-pass-vs-omnia-card-colosseum-vatican-guide": {"hub": "rome", "regions": ["long"], "tags": ["패스", "예약"], "stayRegions": []},
    "amsterdam-i-amsterdam-city-card-vs-gvb-guide": {"hub": "amsterdam", "regions": ["long"], "tags": ["패스", "교통"], "stayRegions": []},
    "edinburgh-scotland-highlands-3n4d-guide": {"hub": "london", "regions": ["long"], "tags": ["패스", "일정"], "stayRegions": []},
}

HUB_TOP = {
    "seoul": "seoul-climate-card-tourist-pass-guide",
    "busan": "visit-busan-pass-24-48h-big3-big5-guide",
    "rome": "roma-pass-vs-omnia-card-colosseum-vatican-guide",
    "amsterdam": "amsterdam-i-amsterdam-city-card-vs-gvb-guide",
    "london": "edinburgh-scotland-highlands-3n4d-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v111pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v111pre")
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
    if not (DATA / "guide_extra.json.bak-v111pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v111pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v111pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v111pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        top = HUB_TOP.get(hub["slug"])
        if not top:
            continue
        guides = [x for x in (hub.get("guides") or []) if x != top]
        hub["guides"] = [top] + guides
        print(f"  허브 {hub['slug']}: {len(hub['guides'])}편")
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
