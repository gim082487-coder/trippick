#!/usr/bin/env python3
"""v127: 신규 가이드 5편(519→524)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v127_guides.py

주제 선정 근거(기존 519편 전수 대조 — 전용 글 0건):
  · 아르헨티나 부에노스아이레스·이과수 6박8일 — 전용 글 0건(브라질·페루·볼리비아·콜롬비아 글만)
  · 쿠바 아바나·바라데로 5박7일 — 전용 글 0건(멕시코·칸쿤 글만)
  · 중국 윈난 리장·다리 4박5일 — 전용 글 0건(청두·시안·구이린·싼야 글만)
  · 라오스 비엔티안·방비엥 3박4일 — 전용 글 0건(루앙프라방 글만)
  · 호주 퍼스·프리맨틀·로트네스트 4박5일 — 전용 글 0건(시드니·멜버른·골드코스트·케언스 글만)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-26"

AR = "argentina-buenos-aires-iguazu-6n8d-guide"
CU = "cuba-havana-varadero-5n7d-guide"
YN = "china-yunnan-lijiang-dali-4n5d-guide"
LA = "laos-vientiane-vang-vieng-3n4d-guide"
PE = "australia-perth-fremantle-rottnest-4n5d-guide"

NEW = [
    {
        "slug": AR,
        "category": "미주",
        "navTitle": "아르헨티나 부에노스아이레스·이과수 6박8일 — 이과수 60,000페소·지하철 1,966페소",
        "h1": "아르헨티나 6박8일, <em>부에노스아이레스</em>와 <em>이과수 폭포</em>",
        "seoTitle": "아르헨티나 부에노스아이레스·이과수 6박8일 — 2인 644만 원 | 트립픽",
        "dek": "인천에서 23시간 경유. 12월 남반구의 한여름(부에노스아이레스 29℃, 이과수 31℃)에 구시가지와 폭포를 6박8일에 담는 코스입니다.",
        "desc": "아르헨티나 부에노스아이레스·이과수 6박8일 정리. 무비자 90일, EZE 공항버스 16,500페소, 지하철 1,966페소, 이과수 입장 60,000페소, Teatro Colón 37,000페소, 12월 29℃, 2인 경비 644만 원까지 계산했습니다.",
        "keywords": "아르헨티나 여행, 부에노스아이레스 여행, 이과수 폭포, 아르헨티나 6박8일, 이과수 국립공원 입장료, Gran Aventura, Teatro Colón, MALBA, 레콜레타, 라보카 카미니토, 팔레르모, 아르헨티나 무비자, EZE 공항버스, 티엔다 레온, 아르헨티나 환율, 아르헨티나 경비, 아르헨티나 12월",
        "image": f"images/v127/{AR}.jpg",
        "ogImage": "images/og/v127-argentina-og.jpg",
        "imageAlt": "이과수 폭포의 아르헨티나 쪽 폭포와 정글",
        "imageCredit": "사진: Horacio Cambeiro / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "brazil-rio-iguazu-5n7d-guide", "peru-lima-cusco-machu-picchu-5n7d-guide",
            "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "colombia-bogota-cartagena-5n7d-guide",
            "mexico-city-4n5d-teotihuacan-cdmx-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "아르헨티나 항공·숙소",
        "ctaText": "인천→부에노스아이레스는 멕시코시티·애틀랜타·댈러스 경유로 23시간대입니다. 날짜를 정한 뒤 항공과 부에노스아이레스·이과수 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-26 확인 · 주한 아르헨티나 대사관·APN·Red SUBE(12-01)·Teatro Colón·MALBA·WMO · 1페소 = 0.8193원",
        "faq": [
            ["아르헨티나는 무비자인가요? 미국 경유 시 무엇이 필요한가요?",
             "관광 목적 무비자 90일입니다. 다만 인천에서 직항이 없어 미국(멕시코시티·애틀랜타·댈러스) 경유 시 ESTA 40.62달러(54,232원)가 필수이고, 유럽(마드리드) 경유는 에어사이드 환승이면 입국심사가 없습니다. 여권은 6개월 이상 남아야 합니다."],
            ["EZE 공항에서 부에노스아이레스 시내까지 얼마인가요?",
             "Tienda León 버스가 웹·앱 16,500페소(13,518원), 현장 20,000페소로 1시간입니다. 공식 택시 Taxi Ezeiza는 60,000~66,000페소(49,158~54,074원)로 50분입니다. 버스 8번은 SUBE 등록 시 1,337페소입니다."],
            ["이과수 국립공원 입장료와 보트 가격은요?",
             "외국인 성인 입장은 60,000페소(49,158원)로 2026년 6월 1일부터 인상됐고 생태열차가 포함됩니다. 첫날 입장권을 보관하면 72시간 안에 둘째 날 50%(30,000페소)입니다. Gran Aventura 보트는 100,000페소(81,930원)·약 2시간·만 12세 이상입니다."],
            ["부에노스아이레스→이과수 항공은 얼마나 걸리나요?",
             "AEP(호르헤 뉴베리)→IGR(이과수) 1시간 55분으로 JetSMART·아에롤리네아스가 하루 77편 안팎을 띄웁니다. 편도 35달러, 왕복 86달러(114,820원)부터이고 12월은 왕복 평균 152~250달러까지 오릅니다."],
            ["12월 아르헨티나 날씨와 옷차림은요?",
             "부에노스아이레스 29.0℃/18.5℃·비 9일, 이과수 31.3℃/19.8℃·비 10일(219mm)입니다. 반팔에 얇은 겉옷이면 되고 이과수는 방수 재킷·방수팩이 필수입니다. 해가 20시 무렵까지 남습니다."],
        ],
    },
    {
        "slug": CU,
        "category": "미주",
        "navTitle": "쿠바 아바나·바라데로 5박7일 — e-Visa 90일·바라데로 올인클루시브",
        "h1": "쿠바 5박7일, <em>아바나</em>와 <em>바라데로</em>",
        "seoTitle": "쿠바 아바나·바라데로 5박7일 — e-Visa 90일·2인 683만 원 | 트립픽",
        "dek": "클래식카와 말레콘, 카리브해 백사장까지. 아바나 3박과 바라데로 올인클루시브 2박을 5박7일에 담는 코스입니다.",
        "desc": "쿠바 아바나·바라데로 5박7일 정리. e-Visa 90일, 공항 택시 $25~35, Viazul 15유로, 카피톨리오 $20, 바라데로 올인클루시브 $80~280, 12월 27℃, 2인 경비 683만 원까지 계산했습니다.",
        "keywords": "쿠바 여행, 아바나 여행, 바라데로 여행, 쿠바 5박7일, 쿠바 e-Visa, D'Viajeros, 쿠바 무비자, 쿠바 환율, 쿠바 CUP, 클래식카 투어, 비냐레스, 바라데로 올인클루시브, 말레콘, 카피톨리오, 쿠바 경비, 쿠바 12월",
        "image": f"images/v127/{CU}.jpg",
        "ogImage": "images/og/v127-cuba-og.jpg",
        "imageAlt": "아바나 말레콘 해안도로를 달리는 클래식카와 도시 스카이라인",
        "imageCredit": "사진: kuhnmi / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "mexico-city-4n5d-teotihuacan-cdmx-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide",
            "colombia-bogota-cartagena-5n7d-guide", "us-esta-application-guide",
            "travel-insurance-guide", "currency-payment-fees",
        ],
        "ctaTitle": "쿠바 항공·숙소",
        "ctaText": "인천→아바나는 멕시코시티·마드리드 경유로 16~25시간대입니다. 날짜를 정한 뒤 항공과 아바나 카사·바라데로 리조트를 함께 비교하세요.",
        "fxNote": "2026-12-26 확인 · 쿠바 외교부(evisacuba.cu)·이민국(D'Viajeros)·BCC·Viazul·ETECSA·Nomad·ERA5 · 1달러 = 1,335.11원 · 1유로 = 1,430.62원",
        "faq": [
            ["쿠바는 무비자인가요? e-Visa는 어떻게 받나요?",
             "무비자 대상이 아니라 e-Visa가 필요합니다. 2026년 1월 1일부터 종이 관광카드가 폐지돼 evisacuba.cu에서 신청하며, 1회 입국·체류 90일(90일 1회 연장 가능)에 수수료는 약 22유로(31,474원)~50달러입니다. D'Viajeros QR(도착 7일 전~당일)과 의료보험 증서도 준비하세요."],
            ["하바나 공항에서 시내까지 얼마인가요?",
             "공식 택시가 25~35달러(33,378~46,729원)로 25~35분입니다. Viazul 버스는 10유로(14,306원)·40분이고 하루 2편입니다. 사전 예약 트랜스퍼는 35~50달러입니다."],
            ["하바나→바라데로는 어떻게 가나요?",
             "Viazul 버스가 15유로(21,459원)로 4시간, 하루 2편(08:10·16:25)입니다. 공항 T3에서 바로 바라데로 호텔로 가는 버스는 17유로이고, 택시는 135~140달러입니다. 표는 전날 역 창구에서 현금으로 사세요."],
            ["쿠바에서 카드가 되나요? 얼마를 현금으로 가져가나요?",
             "2026년 6월부터 해외 발급 Visa·Mastercard가 사실상 중단돼 달러·유로 현금이 필요합니다. 공식 환율은 1달러=934 CUP(2026-12-25), 암시장은 968~970 CUP입니다. 카드가 거의 안 되니 리조트 잔금과 식대를 넉넉히 현금으로 준비하세요."],
            ["12월 쿠바 날씨와 정전은요?",
             "아바나 12월 낮 27.0℃·밤 20.4℃, 강수 45.1mm·비 8.2일로 허리케인 시즌이 막 끝난 건기 초입입니다. 다만 정전이 하루 6~12시간씩 있으니 보조배터리와 손전등을 준비하세요."],
        ],
    },
    {
        "slug": YN,
        "category": "중국",
        "navTitle": "중국 윈난 리장·다리 4박5일 — 옥룡설산 100위안·고속철 다리 105위안",
        "h1": "중국 윈난 리장·다리 4박5일, <em>옥룡설산</em>과 <em>리장 고성</em>",
        "seoTitle": "윈난 리장·다리 4박5일 — 옥룡설산 100위안·2인 221만 원 | 트립픽",
        "dek": "해발 2,000m 고원의 고속철 여행. 다리 2박과 리장 2박으로 삼탑·이해·옥룡설산·리장 고성을 4박5일에 담는 코스입니다.",
        "desc": "중국 윈난 리장·다리 4박5일 정리. 무비자 30일, 쿤밍→다리 고속철 105위안, 옥룡설산 입장 100위안·대케이블카 120위안, 삼탑 75위안, 리장 고성 목부 40위안, 2인 경비 221만 원까지 계산했습니다.",
        "keywords": "윈난 여행, 리장 여행, 다리 여행, 리장 고성, 옥룡설산, 위룽쉐산, 빙천대케이블카, 란웨에구, 삼탑, 이해, 얼하이, 창산, 호도협, 향그리라, 송찬린, 윈난 고속철, 쿤밍 직항, 중국 무비자, 리장 경비, 윈난 12월",
        "image": f"images/v127/{YN}.jpg",
        "ogImage": "images/og/v127-yunnan-og.jpg",
        "imageAlt": "리장 고성의 기와지붕 물결",
        "imageCredit": "사진: CEphoto, Uwe Aranas / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "chengdu-3n4d-course-guide", "xian-terracotta-3n4d-guide",
            "guilin-yangshuo-longji-3n4d-guide", "china-hainan-sanya-4n5d-guide",
            "china-visa-free-alipay-wechat-pay-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "윈난 항공·숙소",
        "ctaText": "인천→쿤밍은 아침 MU2004와 저녁 KE161 직항이 운항합니다. 날짜를 정한 뒤 항공과 다리·리장 고성 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-26 확인 · 국가이민관리국·중국동방항공·대한항공·12306·옥룡설산 관광구·WMO · 1위안 = 199.56원",
        "faq": [
            ["중국 윈난은 무비자인가요? 얼마나 머물 수 있나요?",
             "한국 일반여권은 중국 전역 무비자 30일로 2028년 12월 31일까지 연장됐습니다. 입국 카드를 작성해 키오스크나 심사대에 내고, 여권 잔여 유효기간이 6개월 이상이어야 합니다."],
            ["쿤밍에서 리장·다리 고성까지 어떻게 가요?",
             "고속철로 쿤밍→다리 1시간 55분~2시간 46분(105~155.5위안), 다리→리장 1시간 36분~2시간 30분(56~80위안), 리장→쿤밍 3시간 29분~4시간 52분(166~199위안)입니다. 12306 앱에서 15일 전 표가 열립니다."],
            ["옥룡설산 입장료와 케이블카 예약은요?",
             "입장 100위안 + 관광버스 20위안이 기본이고 빙천대 대케이블카 120위안, 윈산핑 40위안, 마오뉴핑 45위안입니다. 입장권과 케이블카는 7일 전 위챗 미니프로그램에서 예약하며, 얼굴 인증 후 같은 신분증으로 90일에 한 번만 살 수 있습니다."],
            ["리장 고성 입장료와 고성 유지비는 얼마인가요?",
             "리장 고성은 입장료가 없고 목부 40위안, 만고루 35위안입니다. 고성 유지비 50위안 제도는 2025년 8월 1일 시행됐지만 2026년에는 실제 징수가 거의 이뤄지지 않고 있습니다."],
            ["윈난 12월 날씨와 고산증은요?",
             "리장 14.9℃/0.5℃·강수 10.4mm(2.5일), 다리 16.5℃/3.5℃, 쿤밍 16.0℃/4.8℃입니다. 아침·밤은 0℃ 안팎이라 다운재킷이 필요하고, 옥룡설산 빙천대는 해발 4,506m로 고산증에 주의해야 합니다."],
        ],
    },
    {
        "slug": LA,
        "category": "동남아",
        "navTitle": "라오스 비엔티안·방비엥 3박4일 — LCR 열차 52분·열기구 90달러~",
        "h1": "라오스 3박4일, <em>비엔티안</em>과 <em>방비엥</em>",
        "seoTitle": "라오스 비엔티안·방비엥 3박4일 — LCR 열차 52분·2인 99만 원 | 트립픽",
        "dek": "고속철로 이어지는 라오스 3박4일. 비엔티안 1박과 방비엥 2박으로 탓루앙·블루라군·튜빙·열기구를 담는 코스입니다.",
        "desc": "라오스 비엔티안·방비엥 3박4일 정리. 무비자 30일, 공항 택시 100,000~180,000킵, LCR 열차 15.97달러, 블루라군 20,000킵, 열기구 90~135달러, 2인 경비 99만 원까지 계산했습니다.",
        "keywords": "라오스 여행, 비엔티안 여행, 방비엥 여행, 라오스 3박4일, 방비엥 열기구, 블루라군, 튜빙, LCR 열차, 비엔티안 공항, 탓루앙, 파투사이, 라오스 무비자, LDIF, 라오스 환율, 라오스 경비, 방비엥 12월",
        "image": f"images/v127/{LA}.jpg",
        "ogImage": "images/og/v127-laos-og.jpg",
        "imageAlt": "방비엥 카르스트 산봉우리와 들녘의 반영",
        "imageCredit": "사진: Basile Morin / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "luang-prabang-4n5d-guide", "chiang-mai-3n4d-course",
            "hanoi-halong-3n4d-course", "siem-reap-angkor-wat-3n4d-guide",
            "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "라오스 항공·숙소",
        "ctaText": "인천→비엔티안은 직항으로 낮 출발(QV924)과 밤 출발(7C2401)이 있습니다. 날짜를 정한 뒤 항공과 비엔티안·방비엥 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-26 확인 · 라오스 이민국(LDIF)·주라오스 대사관·LCR·ERA5·WMO · 1,000킵 = 59.84원",
        "faq": [
            ["라오스는 무비자인가요? 입국 준비물은요?",
             "한국 여권은 무비자 30일(연장 불가)이고, 입국 전 LDIF QR을 만들고 숙소 예약증·왕복 항공권·현금 경비(미화 1,000달러 권장)를 준비하세요. 2026년 10월 대사관 공지로 검문이 강화됐고 신용카드는 인정되지 않습니다."],
            ["비엔티안→방비엥은 어떻게 가나요?",
             "LCR 고속철이 하루 6편으로 52분~1시간 19분이고 2등석 15.97~17.82달러(21,322~23,792원)입니다. 비엔티안역은 시내에서 14km, 방비엥역은 마을까지 3~4km 떨어져 툭툭 30,000~50,000킵을 더해 잡으세요."],
            ["방비엥 열기구와 튜빙 가격은요?",
             "열기구는 1인 90~135달러(120,160~180,240원), 파라모터는 52~110달러입니다. 튜빙은 튜브 60,000~80,000킵+보증금 60,000킵+강 이용료 20,000킵으로 약 90,000~120,000킵이고 18시 전에 반납해야 합니다."],
            ["비엔티안 공항에서 시내까지 얼마인가요?",
             "공식 택시가 100,000~180,000킵(5,984~10,771원)으로 10~20분입니다. 호출 앱 Loca는 80,000~150,000킵, 낮 공항버스는 15,000킵입니다. 시내가 공항에서 3~4km밖에 안 됩니다."],
            ["12월 라오스 날씨와 옷차림은요?",
             "비엔티안 12월 낮 27.4℃·밤 18.2℃, 강수 5mm·비 오는 날 1일로 건기 초입이고 11월~2월이 최적기입니다. 아침·밤엔 긴팔이 필요하고 한낮 자외선이 강합니다."],
        ],
    },
    {
        "slug": PE,
        "category": "유럽·장거리",
        "navTitle": "호주 퍼스·프리맨틀·로트네스트 4박5일 — 로트네스트 페리 A$87.50",
        "h1": "호주 퍼스·프리맨틀 4박5일, <em>로트네스트</em>의 쿼카",
        "seoTitle": "호주 퍼스·프리맨틀·로트네스트 4박5일 — ETA A$20·2인 323만 원 | 트립픽",
        "dek": "호주에서 가장 해가 긴 도시. 퍼스 4박을 거점으로 프리맨틀과 로트네스트 섬, 피너클스 사막을 4박5일에 담는 코스입니다.",
        "desc": "호주 퍼스·프리맨틀·로트네스트 4박5일 정리. ETA A$20, Airport Line A$3.50, 로트네스트 페리 A$87.50, 프리맨틀 감옥 A$25, 피너클스 투어 A$269, 2인 경비 323만 원까지 계산했습니다.",
        "keywords": "퍼스 여행, 프리맨틀 여행, 로트네스트 섬, 쿼카, 호주 퍼스, 퍼스 4박5일, 호주 ETA, Australian ETA, Airport Line, Transperth, 프리맨틀 감옥, 퍼스 민트, 피너클스, 마거릿 리버, Caversham, 퍼스 경비, 퍼스 12월",
        "image": f"images/v127/{PE}.jpg",
        "ogImage": "images/og/v127-perth-og.jpg",
        "imageAlt": "사우스퍼스에서 바라본 퍼스 스카이라인과 스완강",
        "imageCredit": "사진: Calistemon / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "sydney-4n5d-course", "melbourne-sydney-6n7d-guide",
            "goldcoast-brisbane-4n5d-course", "cairns-great-barrier-reef-kuranda-3n4d-guide",
            "sydney-australia-travel-tips-essentials-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "퍼스 항공·숙소",
        "ctaText": "인천→퍼스는 덴파사르·광저우·홍콩·쿠알라룸푸르 경유로 13~20시간대입니다. 날짜를 정한 뒤 항공과 퍼스 CBD·프리맨틀 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-26 확인 · 호주 내무부(ETA)·Transperth·Rottnest Island Authority·프리맨틀 감옥·퍼스 민트·Caversham·BoM · 1호주달러 = 870.32원",
        "faq": [
            ["퍼스 가려면 비자가 필요한가요? ETA는 어떻게 받나요?",
             "무비자가 아니라 ETA(subclass 601)가 필요합니다. Australian ETA 앱에서만 신청하고 1인 20호주달러(17,406원), 12개월 복수 입국에 입국당 3개월입니다. 동반자 각자 신청하고 출발 4주 전에 미리 받으세요."],
            ["퍼스 공항에서 시내까지 어떻게 가나요?",
             "Airport Line 기차가 Airport Central에서 퍼스 역까지 20분이고, 컨택트리스 3.50호주달러(3,046원)입니다. 12~15분 간격이고 첫차 05:30·막차 00:05(금·토 01:20)입니다. 택시는 38~58호주달러입니다."],
            ["로트네스트 섬 페리와 자전거 요금은요?",
             "프리맨틀 출발 Rottnest Express 당일 왕복이 입도료 21.50호주달러 포함 87.50호주달러(76,153원)로 30분입니다. 자전거는 35호주달러(13시 이후 20달러), 스노클 세트 23호주달러입니다."],
            ["퍼스에서 꼭 해야 할 액티비티는요?",
             "프리맨틀 감옥 Convict Prison Tour 25호주달러, Caversham Wildlife Park 39호주달러, 피너클스·란셀린 4WD 당일투어 269호주달러(점심 포함)가 대표적입니다. Kings Park와 엘리자베스 키는 무료입니다."],
            ["12월 퍼스 날씨와 준비물은요?",
             "12월 낮 29.6℃·밤 16.6℃, 강수 9.6mm·비 오는 날 3.2일로 가장 건조한 달입니다. 자외선이 아주 강해 선글라스·모자·차단제가 필수이고, 230V I형 플러그 어댑터를 챙기세요."],
        ],
    },
]

EXTRA = {
    AR: {
        "hub": None, "regions": ["long"], "tags": ["일정", "자연", "경비"], "stayRegions": [],
        "takeaway": "무비자 90일, EZE→시내 Tienda León 16,500페소·택시 60,000페소, Subte 1,966페소, 이과수 입장 60,000페소(2일차 50%), Gran Aventura 100,000페소, Teatro Colón 37,000페소가 기준. 2인 6박8일 약 644만 원.",
        "facts": [["이과수 입장", "60,000페소 · 49,158원"], ["EZE→시내", "16,500페소 · 13,518원"], ["지하철(Subte)", "1,966페소 · 1,611원"]],
    },
    CU: {
        "hub": None, "regions": ["long"], "tags": ["일정", "해변", "경비"], "stayRegions": [],
        "takeaway": "e-Visa 90일(22유로~)·D'Viajeros QR·의료보험 필수, 공항 택시 $25~35, Viazul 하바나↔바라데로 15유로, 바라데로 올인클루시브 1인 1박 $80~280. 2인 5박7일 약 683만 원.",
        "facts": [["e-Visa", "90일 · 22유로~"], ["공항 택시", "$25~35 · 33,378~46,729원"], ["바라데로 올인", "$80~280 · 1인 1박"]],
    },
    YN: {
        "hub": None, "regions": ["cn"], "tags": ["일정", "자연", "고대유적"], "stayRegions": [],
        "takeaway": "무비자 30일, 쿤밍→다리 고속철 105~155.5위안·2시간, 다리→리장 56~80위안, 옥룡설산 입장 100위안+셔틀 20위안+대케이블카 120위안, 삼탑 75위안. 2인 4박5일 약 221만 원.",
        "facts": [["옥룡설산", "100위안 · 19,956원"], ["대케이블카", "120위안 · 23,947원"], ["삼탑", "75위안 · 14,967원"]],
    },
    LA: {
        "hub": None, "regions": ["sea"], "tags": ["일정", "자연", "액티비티"], "stayRegions": [],
        "takeaway": "무비자 30일(연장 불가)·LDIF QR, 공항 택시 100,000~180,000킵, LCR 열차 2등석 15.97~17.82달러·52분, 블루라군 20,000킵, 튜빙 90,000~120,000킵, 열기구 $90~135. 2인 3박4일 약 99만 원.",
        "facts": [["LCR 열차 2등석", "$15.97~17.82 · 21,322~23,792원"], ["열기구", "$90~135 · 120,160~180,240원"], ["블루라군", "20,000킵 · 1,196원"]],
    },
    PE: {
        "hub": None, "regions": ["long"], "tags": ["일정", "해변", "자연"], "stayRegions": [],
        "takeaway": "ETA A$20(앱 전용), Airport Line A$3.50·20분, 로트네스트 페리 A$87.50(입도료 포함)·자전거 A$35, 프리맨틀 감옥 A$25, Caversham A$39, 피너클스 투어 A$269. 2인 4박5일 약 323만 원.",
        "facts": [["호주 ETA", "A$20 · 17,406원"], ["로트네스트 페리", "A$87.50 · 76,153원"], ["Airport Line", "A$3.50 · 3,046원"]],
    },
}

BACK = {
    # 아르헨티나
    "brazil-rio-iguazu-5n7d-guide": [AR],
    "peru-lima-cusco-machu-picchu-5n7d-guide": [AR],
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide": [AR],
    "colombia-bogota-cartagena-5n7d-guide": [AR, CU],
    "mexico-city-4n5d-teotihuacan-cdmx-guide": [AR, CU],
    # 쿠바
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": [CU],
    "us-esta-application-guide": [CU],
    "currency-payment-fees": [CU],
    # 윈난
    "chengdu-3n4d-course-guide": [YN],
    "xian-terracotta-3n4d-guide": [YN],
    "guilin-yangshuo-longji-3n4d-guide": [YN],
    "china-hainan-sanya-4n5d-guide": [YN],
    "china-visa-free-alipay-wechat-pay-guide": [YN],
    # 라오스
    "luang-prabang-4n5d-guide": [LA],
    "chiang-mai-3n4d-course": [LA],
    "hanoi-halong-3n4d-course": [LA],
    "siem-reap-angkor-wat-3n4d-guide": [LA],
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide": [LA],
    # 퍼스
    "sydney-4n5d-course": [PE],
    "melbourne-sydney-6n7d-guide": [PE],
    "goldcoast-brisbane-4n5d-course": [PE],
    "cairns-great-barrier-reef-kuranda-3n4d-guide": [PE],
    "sydney-australia-travel-tips-essentials-guide": [PE],
    # 공용
    "travel-insurance-guide": [AR, CU, YN, LA, PE],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v127pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v127pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            for x in g["guides"]:
                if x["slug"] == item["slug"]:
                    x.update(item)
                    x["updated"] = DATE
            print("이미 있음(메타 갱신):", item["slug"])
            continue
        rec = dict(item)
        rec["published"] = DATE
        rec["updated"] = DATE
        rec["read"] = 15
        g["guides"].append(rec)

    by = {x["slug"]: x for x in g["guides"]}
    for src, dsts in BACK.items():
        if src not in by:
            print("  ! 없는 가이드:", src)
            continue
        x = by[src]
        rel = x.setdefault("related", [])
        prev_len = len(rel)
        for dst in dsts:
            if dst in rel:
                rel.remove(dst)
            rel.insert(0, dst)
        # 이전 회차 verify 가 정확히 6편을 기대하는 신규 가이드(=지금 6편이던 글)만 6편으로 자른다
        if prev_len == 6 and len(rel) > 6:
            x["related"] = rel[:6]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v127pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v127pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"guides {len(g['guides'])}편 · extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
