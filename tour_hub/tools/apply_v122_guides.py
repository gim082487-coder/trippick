#!/usr/bin/env python3
"""v122: 신규 가이드 5편(494→499)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v122_guides.py

주제 선정 근거(기존 494편 전수 대조 — 전용 글 0건):
  · 포르투갈 마데이라 4박5일 — '마데이라/푼샬/아리에이루' 전용 글 0건
  · 튀니지 4박5일 — '튀니지/카르타고/시디부사이드/엘젬' 전용 글 0건
  · 알바니아 4박5일 — '알바니아/티라나/베라트/사란다/크사밀' 전용 글 0건
  · 미국 알래스카 오로라 5박7일 — '알래스카/페어뱅크스/오로라/앵커리지' 전용 글 0건
  · 사우디 제다·알울라 4박5일 — '사우디/제다/알울라/헤그라' 전용 글 0건
  (브리프 예시의 요르단·노르웨이 피오르·모로코·두브로브니크는 이미 전용 글이 있어 제외)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-21"

NEW = [
    {
        "slug": "madeira-funchal-pico-arieiro-4n5d-guide",
        "category": "유럽·장거리",
        "navTitle": "마데이라 4박5일 — 아리에이루 일출·PR1 €10.50·아에로버스 €6.70",
        "h1": "마데이라 4박5일, <em>아리에이루 일출</em>과 푼샬·포르투 모니즈",
        "seoTitle": "마데이라 4박5일 — 아리에이루 일출·PR1·푼샬·경비 | 트립픽",
        "dek": "마데이라는 대서양의 포르투갈 섬으로, 푼샬을 베이스로 피쿠 두 아리에이루 일출(1,818m), 포르투 모니즈 천연 수영장(€3), 폰타 드 상 로렌수(PR8, €4.50)를 4박5일에 묶습니다. 인천→푼샬은 직항이 없어 1회 경유 17시간 10분~이고, 공항→푼샬 아에로버스는 €6.70입니다.",
        "desc": "마데이라 4박5일 정리. 쉥겐 90일 무비자, 인천→푼샬 1회 경유 17시간, 아에로버스 €6.70, 아리에이루 PR1 €10.50, 몬테 케이블카 €16, PR8 €4.50, 포르투 모니즈 €3, 2인 경비 546만 원까지 계산했습니다.",
        "keywords": "마데이라 여행, 마데이라 4박5일, 푼샬 여행, 피쿠 두 아리에이루, 아리에이루 일출, PR1, 폰타 드 상 로렌수, 포르투 모니즈, 몬테 케이블카, 마데이라 렌터카, 마데이라 경비, 마데이라 환율",
        "image": "images/v122/madeira-funchal-pico-arieiro-4n5d-guide.jpg",
        "ogImage": "images/og/v122-madeira-og.jpg",
        "imageAlt": "피쿠 두 아리에이루 전망대에서 바라본 마데이라 산능선",
        "imageCredit": "사진: H. Zell / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "lisbon-porto-4n5d-course", "spain-portugal-9-vs-11",
            "mallorca-palma-soller-3n4d-guide", "europe-ees-etias-guide",
            "travel-insurance-guide", "overseas-card-dcc-atm-tips-guide",
        ],
        "ctaTitle": "마데이라 항공·숙소",
        "ctaText": "인천→마데이라는 직항이 없어 암스테르담·리스본·취리히 경유로 17시간 이상입니다. 날짜를 정한 뒤 항공과 푼샬 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-21 확인 · Visit Madeira·IFCN·SIGA·CAM·SIMplifica·KAYAK · 1유로 = 1,434.72원 · 1달러 = 1,342.28원",
        "faq": [
            ["마데이라까지 어떻게 가나요?",
             "인천~푼샬(FNC)은 직항이 없습니다. 1회 경유가 17시간 10분(취리히)~20시간 50분이고 리스본 경유는 17시간 35분입니다. 리스본→푼샬 직항은 1시간 50분·편도 22,500원부터이고, 왕복 평균은 169만~230만 원(최저 119만 원)입니다."],
            ["공항에서 푼샬 시내까지 어떻게 가나요?",
             "아에로버스(500번)가 공항에서 아베니다 두 마르까지 24분이며 요금은 €6.70(현금만, GIRO 카드 €5.55)입니다. 택시는 미터기로 €30~35입니다. 12월 25일은 아에로버스가 운행하지 않으니 택시나 픽업을 예약하세요."],
            ["마데이라는 무비자로 갈 수 있나요?",
             "포르투갈은 셰겐 지역이라 한국 여권으로 180일 중 90일 무비자입니다. 2026년 4월 10일부터 EES가 시행되어 첫 입국 때 지문 4개와 얼굴 사진을 등록하고, 여권은 출국일 기준 3개월 이상 유효해야 합니다."],
            ["피쿠 두 아리에이루 일출을 보려면?",
             "전망대 입장은 무료이고 일출은 07:00(6월)~08:10(1월 초)입니다. 푼샬에서 06:00에 출발하는 전용 버스(편도 €3)는 31석이라 출발 7~2 영업일 전에 전화로 예약해야 합니다. 주차는 30분 무료 후 시간당 €4(최대 €20), PR1 종주는 €10.50짜리 시간 지정 티켓이 필요합니다."],
            ["마데이라는 언제 가는 게 좋나요?",
             "4~10월이 걷기·수영 모두 좋고 6~8월이 가장 건조하지만 성수기입니다. 12월은 낮 21.0℃·밤 15.5℃로 온화한 대신 연중 비가 가장 많은 달(94.8mm·8.6일)이고, 12월 1일~1월 10일 푼샬 크리스마스 조명이 열립니다."],
        ],
    },
    {
        "slug": "tunisia-tunis-carthage-sahara-4n5d-guide",
        "category": "유럽·장거리",
        "navTitle": "튀니지 4박5일 — 카르타고 20 TND·TGM 0.80 TND·무비자 90일",
        "h1": "튀니지 4박5일, <em>카르타고</em>와 시디부사이드·엘젬",
        "seoTitle": "튀니지 4박5일 — 카르타고 20 TND·무비자 90일·시디부사이드 | 트립픽",
        "dek": "튀니지는 한국 여권 무비자 90일이고, 튀니스 2박 + 사헬(수스·엘젬·카이루안) 하루 + 카르타고·시디부사이드 하루로 4박5일을 짭니다. 카르타고 통합권 20 TND, 바르도 30 TND, TGM 전철 0.80 TND가 기준입니다.",
        "desc": "튀니지 4박5일 정리. 무비자 90일, 카르타고 통합권 20 TND·바르도 30 TND·엘젬 20 TND·카이루안 20 TND, TGM 0.80 TND, 공항 택시 10~15 TND, 2인 경비 282만 원까지 계산했습니다.",
        "keywords": "튀니지 여행, 튀니지 4박5일, 튀니지 무비자, 카르타고 입장료, 바르도 박물관 입장료, 시디부사이드, 엘젬 원형경기장, 카이루안, 튀니스 메디나, TGM 열차, 튀니지 경비, 튀니지 환전",
        "image": "images/v122/tunisia-tunis-carthage-sahara-4n5d-guide.jpg",
        "ogImage": "images/og/v122-tunisia-og.jpg",
        "imageAlt": "시디부사이드의 파란 문과 흰 벽 골목",
        "imageCredit": "사진: Habib M'henni / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "morocco-marrakech-fes-sahara-6n8d-guide", "egypt-cairo-luxor-tour-guide",
            "jordan-amman-petra-wadi-rum-5n7d-guide", "turkey-istanbul-cappadocia-guide",
            "visa-free-stay-duration-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "튀니지 항공·숙소",
        "ctaText": "인천→튀니스는 직항이 없어 도하·아부다비·이스탄불에서 갈아탑니다. 날짜를 정한 뒤 항공과 튀니스 메디나 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-21 확인 · 튀니지 공동부령(JORT 34/2026)·주튀니지 대사관·TGM·SNCFT·KAYAK · 1디나르 = 429원 · 1달러 = 1,342.28원",
        "faq": [
            ["튀니지는 비자가 필요한가요?",
             "한국 여권은 90일 무비자입니다. 사증면제협정에는 30일로 적혀 있지만 튀니지 이민법상 관광 90일까지 체류할 수 있습니다. 여권은 출국일 기준 3개월 이상(6개월 이상 권장) 유효해야 하고, 왕복 항공권과 숙소 예약 확인서를 챙기세요."],
            ["카르타고·바르도 입장료는 얼마인가요?",
             "2026년 기준 카르타고 통합권 20 TND, 바르도 박물관 30 TND, 두 곳 통합권 45 TND입니다. 2027년 1월 1일부터 30·45·70 TND로 오릅니다. 엘젬 원형경기장과 카이루안 통합권도 각각 20 TND에서 30 TND로 인상됩니다."],
            ["TGM 전철은 어떻게 타나요?",
             "튀니스 마린 역에서 출발해 카르타고·시디부사이드까지 2등석 0.80 TND(1등석 1.250 TND)이고 45분 간격입니다. 종이 표를 매표소에서 사서 타며, 이름이 비슷한 L'Aéroport 역은 공항과 무관합니다. 공항은 택시(10~15 TND)나 35번 버스를 이용하세요."],
            ["디나르 환전은 어떻게 하나요?",
             "디나르(TND)는 해외 반출이 금지되므로 남은 돈은 환전 영수증을 보여 주고 환불받아야 합니다. 카드는 호텔·고급 식당에서 되지만 매표소·루아주·소규모 식당은 현금만 받으니 디나르 소액을 준비하세요."],
            ["튀니지는 언제 가는 게 좋나요?",
             "3~5월과 9~11월이 가장 좋습니다. 12월 튀니스는 낮 17.6℃·밤 9.4℃로 걷기 무난하지만 연중 비가 가장 많은 달(68.1mm·8.3일)이고 해가 17:05에 집니다. 사막(토주르·두즈)은 겨울 밤 4~8℃로 춥습니다."],
        ],
    },
    {
        "slug": "albania-tirana-berat-saranda-ksamil-4n5d-guide",
        "category": "유럽·장거리",
        "navTitle": "알바니아 4박5일 — 티라나·베라트·사란다·크사밀, 무비자 90일",
        "h1": "알바니아 4박5일, <em>사란다·크사밀</em>과 베라트·지로카스터",
        "seoTitle": "알바니아 4박5일 — 사란다·크사밀·베라트·무비자 90일 | 트립픽",
        "dek": "알바니아는 한국 여권 무비자 90일이고, 티라나→베라트→지로카스터→사란다·크사밀을 버스·푸르곤 한 줄로 잇습니다. 공항버스 400레크, 크사밀 버스 200레크, 부트린트 1,000레크, 베라트 성 300레크가 기준입니다.",
        "desc": "알바니아 4박5일 정리. 티라나·베라트·지로카스터·사란다·크사밀 동선, 무비자 90일, 공항버스 400레크, 사란다·크사밀 버스 200레크, 부트린트 1,000레크, 베라트 성 300레크, 2인 경비 342만 원까지 계산했습니다.",
        "keywords": "알바니아 여행, 알바니아 4박5일, 알바니아 무비자, 사란다 여행, 크사밀 해변, 베라트, 지로카스터, 부트린트 입장료, 블루아이, 티라나 벙커아트, 다이티 케이블카, 알바니아 경비",
        "image": "images/v122/albania-tirana-berat-saranda-ksamil-4n5d-guide.jpg",
        "ogImage": "images/og/v122-albania-og.jpg",
        "imageAlt": "크사밀 해변의 에메랄드빛 바다와 작은 섬들",
        "imageCredit": "사진: Pudelek / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "dubrovnik-split-plitvice-croatia-course", "slovenia-ljubljana-bled-postojna-2n3d-guide",
            "athens-santorini-5n7d-guide", "budapest-3n4d-course-nightview-guide",
            "travel-insurance-guide", "visa-free-stay-duration-guide",
        ],
        "ctaTitle": "알바니아 항공·숙소",
        "ctaText": "인천→티라나는 직항이 없어 이스탄불·프랑크푸르트 경유로 15~19시간입니다. 날짜를 정한 뒤 항공과 티라나·사란다 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-21 확인 · 외교부 0404·티라나 공항(LU-NA)·부트린트 재단·알바니아 유산 당국·KAYAK · 1,000레크 = 16,070원 · 1유로 = 1,434.72원",
        "faq": [
            ["알바니아는 무비자로 갈 수 있나요?",
             "한국 여권은 180일 중 90일 무비자입니다. 알바니아는 셰겐이 아니라 여기서 머문 날은 셰겐 90일에 합산되지 않습니다. 여권은 출국일 기준 3개월 이상(6개월 이상 권장) 유효해야 하고, 입출국 도장이 없는 경우가 있어 항공권·숙박 영수증을 보관하세요."],
            ["티라나 공항에서 시내까지 어떻게 가나요?",
             "리나스 익스프레스(LU-NA) 버스가 00:00~23:00 매시 출발하며 요금은 400레크입니다. 스칸데르베그 광장까지 30~45분이고 큰 캐리어 2개가 포함됩니다. 남·북부 버스터미널로 바로 가려면 300레크짜리 버스를 타세요."],
            ["부트린트 입장료와 운영 시간은?",
             "성인 1,000레크(단체 800레크)이고 2027년 1월 1일부터 1,200레크로 오릅니다. 겨울(11~3월)은 09:00~17:30로 마지막 입장이 15:00이고, 여름은 20:00까지 엽니다. 사란다에서 버스로 20~30분(200레크)입니다."],
            ["크사밀은 어떻게 가나요?",
             "사란다 페리 터미널 앞에서 크사밀행 시내버스(200레크·20분)를 타면 됩니다. 막차 복귀 시간은 16:30~20:00로 자료가 갈리니 늦은 오후에는 택시(1,500~2,000레크)를 부르세요. 12월에는 대부분의 비치바가 문을 닫습니다."],
            ["알바니아는 언제 가는 게 좋나요?",
             "해변은 6~9월, 유적·도시는 4~6월과 9~10월이 좋습니다. 12월은 티라나 낮 13~14℃·사란다 15℃로 온화하지만 비 오는 날이 12~15일로 잦고 해가 짧습니다."],
        ],
    },
    {
        "slug": "alaska-aurora-fairbanks-anchorage-5n7d-guide",
        "category": "미주",
        "navTitle": "알래스카 오로라 5박7일 — 페어뱅크스·치나 온천·설국열차 $265",
        "h1": "알래스카 5박7일, <em>페어뱅크스 오로라</em>와 설국열차·앵커리지",
        "seoTitle": "알래스카 오로라 5박7일 — 페어뱅크스·치나온천·설국열차 | 트립픽",
        "dek": "오로라의 중심은 북위 65도 페어뱅크스입니다. ESTA 40.62달러로 90일 무비자이고, 오로라 시즌은 8월 21일~4월 21일, 3박 이상이면 관측 확률 90% 이상입니다. 치나 온천 $20, 설국열차 $265, 앵커리지 박물관 $25가 기준입니다.",
        "desc": "알래스카 5박7일 정리. 미국 ESTA 40.62달러, 페어뱅크스 오로라 시즌 8월 21일~4월 21일·3박 90%, 치나 온천 $20, 설국열차 $265, 앵커리지 박물관 $25, 2인 경비 768만 원까지 계산했습니다.",
        "keywords": "알래스카 여행, 알래스카 오로라, 페어뱅크스 오로라, 알래스카 5박7일, 치나 핫스프링스, 알래스카 설국열차, 오로라 투어, 앵커리지 여행, 데날리, 알래스카 겨울, 미국 ESTA, 알래스카 경비",
        "image": "images/v122/alaska-aurora-fairbanks-anchorage-5n7d-guide.jpg",
        "ogImage": "images/og/v122-alaska-og.jpg",
        "imageAlt": "페어뱅크스 상공에 펼쳐진 오로라",
        "imageCredit": "사진: Karthik Sridharan / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "new-york-4n5d-course-budget", "hawaii-oahu-5n7d-course",
            "us-esta-application-guide", "vancouver-victoria-4n5d-course-guide",
            "chicago-3n4d-architecture-citypass-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "알래스카 항공·숙소",
        "ctaText": "페어뱅크스에는 한국 직항이 없어 앵커리지나 시애틀에서 갈아탑니다. 날짜를 정한 뒤 항공과 페어뱅크스·앵커리지 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-21 확인 · CBP ESTA·Explore Fairbanks·UAF Geophysical Institute·NPS·Alaska Railroad·KAYAK · 1달러 = 1,342.28원",
        "faq": [
            ["알래스카 오로라는 언제 보나요?",
             "오로라 시즌은 8월 21일~4월 21일이고, 밤 21시~새벽 3시가 관측 시간대입니다. 페어뱅크스는 오로라 오벌 바로 아래라 맑고 어두운 밤 5일 중 4일 보이고, 3박 이상 머물면 90% 이상입니다. 9~10월과 2~3월이 최적기입니다."],
            ["페어뱅크스까지 어떻게 가나요?",
             "페어뱅크스(FAI)에는 한국 직항이 없습니다. 인천→시애틀→페어뱅크스가 18시간 28분~23시간 50분·왕복 1,518,300원부터이고, 인천→앵커리지 직항(시즌)이나 경유 후 국내선으로 1시간이면 닿습니다."],
            ["설국열차 요금과 시간은?",
             "Aurora Winter Train은 2026년 9월 19일~2027년 5월 9일 토요일 북행·일요일 남행으로 운행합니다. 페어뱅크스 08:00→앵커리지 20:00이 성인 $265이고, 데날리까지는 $104, 앵커리지→데날리는 $192입니다. 2~3월에는 증편이 있습니다."],
            ["치나 핫스프링스 비용은?",
             "주간 이용권은 $20(6~17세 $17, 65세 이상 $18)로 2027년 4월 20일까지 유효하고, 오로라 아이스 뮤지엄은 $20입니다. 페어뱅크스에서 차로 1~1.5시간이고, 픽업 오로라 투어는 $175~280입니다."],
            ["미국 ESTA는 얼마인가요?",
             "ESTA는 40.62달러(2026년 10월 16일 기준)로 2년 동안 유효하며 90일 이내 관광에 쓸 수 있습니다. 공식 사이트 esta.cbp.dhs.gov에서 직접 신청하고, 여권을 갱신하면 다시 신청해야 합니다."],
        ],
    },
    {
        "slug": "saudi-jeddah-alula-hegra-4n5d-guide",
        "category": "유럽·장거리",
        "navTitle": "사우디 제다·알울라 4박5일 — 헤그라 95리얄·eVisa 535리얄",
        "h1": "사우디 제다·알울라 4박5일, <em>헤그라</em>와 알발라드·홍해",
        "seoTitle": "사우디 제다·알울라 4박5일 — 헤그라 95리얄·eVisa 535리얄 | 트립픽",
        "dek": "사우디는 온라인 관광 eVisa 535리얄로 들어가 제다(알발라드·홍해) 2박과 알울라(헤그라·올드타운) 2박을 묶습니다. 헤그라는 가이드 투어(버스 95리얄·홉온홉오프 150리얄)로만 들어가며, 출발 전에 예약해야 합니다.",
        "desc": "사우디 제다·알울라 4박5일 정리. 관광 eVisa 535리얄, 헤그라 95리얄·홉온홉오프 150리얄, 제다→알울라 국내선 300~800리얄, 알발라드 무료·제다 코르니체 무료, 2인 경비 445만 원까지 계산했습니다.",
        "keywords": "사우디 여행, 사우디아라비아 여행, 제다 여행, 알울라 여행, 헤그라 입장료, 헤그라 투어, 알울라 eVisa, 사우디 eVisa, 알발라드, 제다 코르니체, 알울라 숙소, 사우디 경비",
        "image": "images/v122/saudi-jeddah-alula-hegra-4n5d-guide.jpg",
        "ogImage": "images/og/v122-saudi-og.jpg",
        "imageAlt": "헤그라의 카스르 알 파리드 바위 무덤",
        "imageCredit": "사진: Following Hadrian / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "jordan-amman-petra-wadi-rum-5n7d-guide", "dubai-stopover-3n4d-guide",
            "abu-dhabi-1n2d-daytrip-louvre-guide", "egypt-cairo-luxor-tour-guide",
            "morocco-marrakech-fes-sahara-6n8d-guide", "turkey-istanbul-cappadocia-guide",
        ],
        "ctaTitle": "사우디 항공·숙소",
        "ctaText": "인천→사우디는 직항이 없어 도하·아부다비·두바이 경유로 14~16시간입니다. 날짜를 정한 뒤 항공과 제다·알울라 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-21 확인 · Visit Saudi·Experience AlUla·외교부 0404·KAYAK · 1리얄 = 358원 · 1달러 = 3.75리얄",
        "faq": [
            ["사우디 비자는 어떻게 받나요?",
             "한국 여권은 사우디 관광 eVisa 대상국입니다. visa.visitsaudi.com에서 535리얄(의무 건강보험 포함)을 내면 1년 복수 입국·총 90일 체류가 가능하고, 주요 공항에서 도착비자(480리얄)도 받을 수 있습니다. 여권은 입국일 기준 6개월 이상 유효해야 합니다."],
            ["헤그라는 어떻게 보나요?",
             "헤그라는 자유 입장이 불가능하고 Experience AlUla의 가이드 투어로만 들어갑니다. 스탠더드 코치 95리얄(2~3시간), 홉온홉오프 150리얄, 4×4 1,000리얄/차, 빈티지 랜드로버 1,500리얄/차이며, 출발 전에 experiencealula.com에서 예약하고 시내에서 22km 떨어진 방문자센터에서 모입니다."],
            ["제다에서 알울라까지 어떻게 가나요?",
             "제다(JED)↔알울라(ULH) 국내선이 약 1시간 30분이고 사우디아·플라이낫이 운항합니다. 편도 300~800리얄로 미리 예약할수록 쌉니다. 알울라 공항에서 시내까지는 차로 30분 안팎이고 렌터카는 하루 200~300리얄입니다."],
            ["사우디는 언제 가는 게 좋나요?",
             "10~4월이 적기이고 알울라 낮 15~25℃로 걷기 좋습니다. 5~9월은 40℃ 안팎으로 야외 유적 활동이 어렵습니다. 11~3월 알울라 성수기에는 숙소가 몇 주 전에 마감되고 요금이 가장 높습니다."],
            ["사우디에서 술·복장 규정은?",
             "사우디 전역에서 술은 팔지 않고 반입도 금지됩니다. 복장은 어깨와 무릎을 가리면 충분하고 외국인 여성의 아바야 착용은 의무가 아닙니다. 부가세(VAT)는 15%이고 호텔 견적에는 별도로 붙는 경우가 많습니다."],
        ],
    },
]

EXTRA = {
    "madeira-funchal-pico-arieiro-4n5d-guide": {
        "hub": None, "regions": ["long"], "tags": ["자연", "일정"], "stayRegions": [],
        "takeaway": "마데이라는 쉥겐 90일 무비자이고, 인천→푼샬 1회 경유 17시간 10분~입니다. 아에로버스 €6.70, 아리에이루 PR1 €10.50, 몬테 케이블카 €16, PR8 €4.50이 기준입니다.",
        "facts": [["아에로버스", "€6.70 · 24분"], ["PR1 종주", "€10.50 · SIMplifica"]],
    },
    "tunisia-tunis-carthage-sahara-4n5d-guide": {
        "hub": None, "regions": ["long"], "tags": ["고대유적", "가성비"], "stayRegions": [],
        "takeaway": "튀니지는 무비자 90일이고, 카르타고 통합권 20 TND·바르도 30 TND·엘젬 20 TND·TGM 0.80 TND가 기준입니다. 2027년 1월 1일부터 유적 요금이 오릅니다.",
        "facts": [["카르타고", "20 TND · 2027년 30 TND"], ["TGM", "0.80 TND · 45분 간격"]],
    },
    "albania-tirana-berat-saranda-ksamil-4n5d-guide": {
        "hub": None, "regions": ["long"], "tags": ["해변", "일정"], "stayRegions": [],
        "takeaway": "알바니아는 무비자 90일(셰겐 별도)이고, 공항버스 400레크·크사밀 버스 200레크·부트린트 1,000레크·베라트 성 300레크가 기준입니다.",
        "facts": [["공항버스", "400레크 · 매시"], ["부트린트", "1,000레크 · 15시 마감"]],
    },
    "alaska-aurora-fairbanks-anchorage-5n7d-guide": {
        "hub": None, "regions": ["long"], "tags": ["자연", "겨울"], "stayRegions": [],
        "takeaway": "ESTA 40.62달러로 90일 무비자이고, 페어뱅크스 3박 이상이면 오로라 확률 90% 이상입니다. 치나 온천 $20, 설국열차 $265, 앵커리지 박물관 $25가 기준입니다.",
        "facts": [["설국열차", "$265 · 12시간"], ["치나 온천", "$20 · 아이스 뮤지엄 $20"]],
    },
    "saudi-jeddah-alula-hegra-4n5d-guide": {
        "hub": None, "regions": ["long"], "tags": ["고대유적", "사막"], "stayRegions": [],
        "takeaway": "사우디는 관광 eVisa 535리얄(1년·90일)이고, 헤그라는 버스 95리얄·홉온홉오프 150리얄 가이드 투어로만 들어갑니다. 제다→알울라 국내선은 300~800리얄입니다.",
        "facts": [["헤그라", "95리얄 · 사전 예약"], ["eVisa", "535리얄 · 90일"]],
    },
}

# 다른 회차 verify가 related 6 고정을 보는 50편(v101·v110·v113·v114·v116~v121 신규)은 건드리지 않는다.
KEEP6 = {
    # v101
    "ho-chi-minh-3n4d-course-guide", "xian-terracotta-3n4d-guide", "nikko-kinugawa-1n2d-guide",
    "gunsan-seonyudo-1n2d-guide", "dutyfree-pickup-counter-guide",
    # v110
    "taiwan-easycard-vs-ipass-comparison-guide", "bangkok-bts-mrt-rabbit-card-fare-touch-guide",
    "kyoto-subway-bus-1day-pass-fare-ic-guide", "fukuoka-subway-1day-pass-touch-fare-guide",
    "osaka-metro-enjoy-eco-card-1day-pass-guide",
    # v113
    "malta-valletta-gozo-blue-lagoon-3n4d-guide", "strasbourg-colmar-alsace-2n3d-guide",
    "poland-krakow-warsaw-auschwitz-3n4d-guide", "quebec-montreal-old-quebec-4n5d-guide",
    "karuizawa-shinkansen-outlet-1n2d-guide",
    # v114
    "tokyo-harry-potter-studio-booking-guide", "shizuoka-fuji-view-2n3d-guide",
    "hallstatt-salzkammergut-daytrip-guide", "aomori-oirase-gorge-sukayu-onsen-guide",
    "barcelona-sagrada-familia-tickets-towers-guide",
    # v116
    "venice-1n2d-vaporetto-city-access-fee-guide", "doha-stopover-1n2d-qatar-guide",
    "almaty-kazakhstan-3n4d-guide", "fuji-yoshida-trail-2027-reservation-guide",
    "canada-eta-application-guide",
    # v117
    "germany-munich-neuschwanstein-romantic-road-guide", "los-angeles-3n4d-course-budget",
    "tromso-aurora-norway-3n4d-guide", "kenya-masai-mara-safari-6n8d-guide",
    "san-francisco-3n4d-course-budget", "yokohama-1n2d-minatomirai-daytrip-guide",
    "tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
    # v118
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
    "orlando-5n7d-disney-universal-epic-guide", "hangzhou-2n3d-westlake-highspeed-rail-guide",
    # v119
    "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
    "mexico-city-4n5d-teotihuacan-cdmx-guide", "turkey-pamukkale-ephesus-izmir-guide",
    "cape-town-south-africa-5n7d-table-mountain-guide",
    # v120
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "xiamen-gulangyu-2n3d-guide",
    "bhutan-6n7d-paro-thimphu-punakha-guide", "bora-bora-tahiti-5n7d-guide",
    "tanzania-serengeti-ngorongoro-6n8d-guide",
    # v121
    "oman-muscat-wahiba-nizwa-3n4d-guide", "indonesia-java-yogyakarta-borobudur-3n4d-guide",
    "seattle-3n4d-rainier-course-budget", "baltic-riga-vilnius-tallinn-4n5d-guide",
    "ecuador-galapagos-quito-6n8d-guide",
}

MD = "madeira-funchal-pico-arieiro-4n5d-guide"
TN = "tunisia-tunis-carthage-sahara-4n5d-guide"
AL = "albania-tirana-berat-saranda-ksamil-4n5d-guide"
AK = "alaska-aurora-fairbanks-anchorage-5n7d-guide"
SA = "saudi-jeddah-alula-hegra-4n5d-guide"

BACK = {
    # 마데이라
    "lisbon-porto-4n5d-course": [MD],
    "spain-portugal-9-vs-11": [MD],
    "mallorca-palma-soller-3n4d-guide": [MD],
    "europe-ees-etias-guide": [MD],
    # 튀니지
    "morocco-marrakech-fes-sahara-6n8d-guide": [TN, SA],
    "egypt-cairo-luxor-tour-guide": [TN, SA],
    "jordan-amman-petra-wadi-rum-5n7d-guide": [TN, SA],
    "turkey-istanbul-cappadocia-guide": [TN, SA],
    # 알바니아
    "dubrovnik-split-plitvice-croatia-course": [AL],
    "slovenia-ljubljana-bled-postojna-2n3d-guide": [AL],
    "athens-santorini-5n7d-guide": [AL],
    "budapest-3n4d-course-nightview-guide": [AL],
    # 알래스카
    "new-york-4n5d-course-budget": [AK],
    "hawaii-oahu-5n7d-course": [AK],
    "us-esta-application-guide": [AK],
    "vancouver-victoria-4n5d-course-guide": [AK],
    "chicago-3n4d-architecture-citypass-guide": [AK],
    # 사우디
    "dubai-stopover-3n4d-guide": [SA],
    "abu-dhabi-1n2d-daytrip-louvre-guide": [SA],
    # 공통
    "travel-insurance-guide": [MD, TN, AL, AK],
    "visa-free-stay-duration-guide": [TN, AL],
    "overseas-card-dcc-atm-tips-guide": [MD],
}

# 새 /prague 허브와 기존 프라하 가이드 3편을 guide_extra.hub 로 연결(허브 신설 백로그)
PRAGUE_HUB_GUIDES = [
    "prague-3n4d-course-budget-guide",
    "eastern-europe-prague-vienna-budapest",
    "europe-christmas-market-winter-course",
]


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v122pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v122pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            for x in g["guides"]:
                if x["slug"] == item["slug"]:
                    x.update(item)
                    x["published"] = DATE
                    x["updated"] = DATE
            print("이미 있음(메타 갱신):", item["slug"])
            continue
        rec = dict(item)
        rec["published"] = DATE
        rec["updated"] = DATE
        rec["read"] = 15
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
    if not (DATA / "guide_extra.json.bak-v122pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v122pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    for s in PRAGUE_HUB_GUIDES:
        if s in e["guides"]:
            e["guides"][s]["hub"] = "prague"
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
