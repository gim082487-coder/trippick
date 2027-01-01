#!/usr/bin/env python3
"""v133: 신규 가이드 5편(549→554)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v133_guides.py

주제 선정 근거(기존 549편 슬러그·제목·키워드 전수 대조 — 전용 글 0건, 2027-01-01):
  · 자메이카 몬테고베이·오초리오스·킹스턴 — 전용 글 0건(도미니카공화국·쿠바·마이애미 글만)
  · 북마케도니아 스코페·오흐리드 — 전용 글 0건(알바니아·세르비아·불가리아·그리스 글만)
  · 벨리즈 벨리즈시티·산이그나시오·카이커컬커 — 전용 글 0건(과테말라·온두라스·멕시코 글만)
  · 엘살바도르 산살바도르·산타아나·수치토토 — 전용 글 0건(과테말라·온두라스 글만)
  · 마다가스카르 안타나나리보·안다시베 — 전용 글 0건(케냐·탄자니아·세이셸·모리셔스 글만)
※ 알바니아·세이셸·몰디브·피지·팔라우는 기존 전용 글이 있어 제외, 에티오피아는 외교부 3단계
  (랄리벨라)·전역 2단계+특별여행주의보와 항공 중단으로 제외했다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2027-01-01"

JM = "jamaica-montego-bay-ocho-rios-kingston-4n5d-guide"
MK = "north-macedonia-skopje-ohrid-3n4d-guide"
BZ = "belize-belize-city-san-ignacio-caye-caulker-4n5d-guide"
SV = "el-salvador-san-salvador-santa-ana-suchitoto-3n4d-guide"
MG = "madagascar-antananarivo-andasibe-4n5d-guide"

NEW = [
    {
        "slug": JM,
        "category": "미주",
        "navTitle": "자메이카 4박5일 — 던스리버폴스 25달러·몬테고베이·킹스턴",
        "h1": "자메이카 4박5일, <em>몬테고베이</em>와 <em>오초리오스·킹스턴</em>",
        "seoTitle": "자메이카 4박5일 — 던스리버폴스 25달러·무비자 90일·왕복 282만 원 | 트립픽",
        "dek": "몬테고베이 힙 스트립과 오초리오스의 던스리버폴스, 킹스턴의 밥 말리 뮤지엄을 4박5일로 도는 코스와 2인 경비입니다.",
        "desc": "자메이카 4박5일 정리. 무비자 90일, 미국 1회 경유 17시간 30분~·왕복 2,817,500원~, 던스리버폴스 25달러, 블루홀 25달러, 밥 말리 뮤지엄 25달러, Knutsford 오초리오스 J$3,100, 2인 경비 약 700만 원.",
        "keywords": "자메이카 여행, 몬테고베이 여행, 오초리오스 여행, 킹스턴 여행, 자메이카 4박5일, 던스리버폴스, 블루홀, 밥 말리 뮤지엄, 힙 스트립, 마사 브레 강 래프팅, Knutsford Express, 몬테고베이 공항, 킹스턴 공항, 자메이카 무비자, 자메이카 환율, 자메이카 12월 날씨, 자메이카 경비, 제크 치킨",
        "image": f"images/v133/{JM}.jpg",
        "ogImage": "images/og/v133-jamaica-og.jpg",
        "imageAlt": "오초리오스 던스리버폴스의 계단식 폭포",
        "imageCredit": "사진: Dr. Thomas Liptak / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "dominican-republic-punta-cana-santo-domingo-5n7d-guide", "cuba-havana-varadero-5n7d-guide",
            "usa-miami-key-west-4n5d-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide",
            "peru-lima-cusco-machu-picchu-5n7d-guide", "us-esta-application-guide",
        ],
        "ctaTitle": "자메이카 항공·숙소",
        "ctaText": "인천→몬테고베이는 미국 1회 경유. 날짜를 정한 뒤 항공과 몬테고베이·오초리오스 숙소를 함께 비교하세요.",
        "fxNote": "2027년 1월 1일 09:02 고시 · PICA·MBJ 공항·Knutsford Express·UDC 2026-12 · 1달러 = 1,329.79원 · J$159.30",
        "faq": [
            ["자메이카는 무비자인가요?",
             "한국 일반여권은 관광 목적으로 무비자 90일입니다(자메이카 여권이민국 PICA 비자 명단 'SOUTH KOREA — NO visa required for 90 days'). 여권은 6개월 이상 유효해야 하고, 입국 때 귀국 항공권과 숙소 확인서를 요청할 수 있습니다."],
            ["인천에서 몬테고베이까지 비행시간은요?",
             "직항이 없고 애틀랜타·댈러스·시카고·토론토 등 1회 경유 17시간 30분~23시간 15분입니다. 2027년 1월 1일 조회 기준 아메리칸항공 공식 왕복 최저 2,817,500원(2~3월), KAYAK 평균 약 2,589,928원이고 미국 경유는 ESTA가 필요합니다."],
            ["던스리버폴스와 블루홀 입장료는요?",
             "던스리버폴스는 성인 25달러·어린이 17달러로 매일 08:30~16:00(크루즈 입항일 수~금요일 07:00)입니다. 블루홀(아일랜드 걸리 폴스)은 성인 25달러·10세 이하 15달러입니다."],
            ["공항에서 오초리오스·킹스턴으로 어떻게 가나요?",
             "몬테고베이공항 36번 데스크의 Knutsford Express가 오초리오스(드락스홀)까지 J$3,100·1시간 50분, 킹스턴까지 J$4,700·4시간이며 하루 8편(05:15~19:00)입니다. 온라인 예매가 J$100~200 싸고 짐 1개(50파운드)가 무료입니다."],
            ["12월 자메이카 날씨와 비용은요?",
             "12월은 건기 시작으로 몬테고베이·오초리오스 낮 28℃·밤 22℃, 킹스턴 낮 31℃·밤 22℃이고 비 온 날이 한 달 6~9일입니다. 2인 4박5일 경비는 항공 포함 약 700만 원(1인 약 350만 원)입니다."],
        ],
    },
    {
        "slug": MK,
        "category": "유럽·장거리",
        "navTitle": "북마케도니아 3박4일 — 오흐리드 카네오 교회·스코페 옛 바자르",
        "h1": "북마케도니아 3박4일, <em>스코페</em>와 <em>오흐리드</em>",
        "seoTitle": "북마케도니아 3박4일 — 오흐리드 카네오 교회·무비자 90일·왕복 131만 원 | 트립픽",
        "dek": "스코페 옛 바자르와 칼레 성벽, 오흐리드 호반의 카네오 교회와 사무엘 성채를 3박4일로 도는 코스와 2인 경비입니다.",
        "desc": "북마케도니아 3박4일 정리. 무비자 90일, 이스탄불 경유 15시간 55분~·왕복 1,312,300원~, 오흐리드 사무엘 성채 150디나르, 카네오 교회 150디나르, 스코페→오흐리드 버스 850~980디나르, 2인 경비 약 331만 원.",
        "keywords": "북마케도니아 여행, 스코페 여행, 오흐리드 여행, 북마케도니아 3박4일, 오흐리드 호수, 카네오 교회, 사무엘 성채, 스코페 옛 바자르, 스타라 차르시야, 돌다리, 칼레 성벽, 고고학박물관, 마트카 협곡, 스베티 나움, 밀레니엄 십자가, 스코페 공항버스, 북마케도니아 무비자, 북마케도니아 환율, 북마케도니아 12월 날씨, 북마케도니아 경비",
        "image": f"images/v133/{MK}.jpg",
        "ogImage": "images/og/v133-macedonia-og.jpg",
        "imageAlt": "오흐리드 호수 절벽 위의 성 요한 카네오 교회",
        "imageCredit": "사진: kallerna / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "albania-tirana-berat-saranda-ksamil-4n5d-guide", "serbia-belgrade-novi-sad-3n4d-guide",
            "bosnia-sarajevo-mostar-3n4d-guide", "montenegro-kotor-budva-durmitor-4n5d-guide",
            "bulgaria-sofia-plovdiv-rila-4n5d-guide", "greece-athens-delphi-meteora-6n7d-guide",
        ],
        "ctaTitle": "북마케도니아 항공·숙소",
        "ctaText": "인천→스코페는 이스탄불 1회 경유. 날짜를 정한 뒤 항공과 스코페·오흐리드 숙소를 함께 비교하세요.",
        "fxNote": "2027년 1월 1일 09:02 고시 · 북마케도니아 외무부·Erak Transporter·스코페버스터미널 2026-12 · 1유로 = 1,406.47원 · 1디나르 = 22.87원",
        "faq": [
            ["북마케도니아는 무비자인가요?",
             "한국 일반여권은 180일 중 90일까지 무비자입니다(북마케도니아 외무부 비자 명단). 북마케도니아는 셴겐 지역이 아니라 셴겐 체류일과 따로 계산되며, 여권은 도착일 기준 90일 이상 유효해야 합니다."],
            ["인천에서 스코페까지 어떻게 가나요?",
             "직항이 없고 터키항공 이스탄불 경유가 15시간 55분(00:05~08:00)~17시간 20분(10:40~20:00)으로 가장 빠릅니다. 2027년 1~3월 터키항공 공식 왕복 최저는 1,312,300원부터이고, 2회 경유 1,108,500원짜리도 있습니다."],
            ["공항에서 시내로 어떻게 가나요?",
             "에락 트랜스포터 셔틀버스가 199디나르(약 4,551원)·35~50분이고 하루 7~11편(홀리데이인·버스터미널·호텔 컨티넨탈 경유)입니다. 공식 공항 택시는 약 1,500디나르(25유로) 정액이고 우버·볼트는 없습니다."],
            ["스코페에서 오흐리드까지는요?",
             "직행 버스가 하루 9편(06:30~19:30)이고 850~980디나르·3시간 20분입니다. 왕복은 1,300~1,380디나르로 조금 쌉니다. 오흐리드에서는 카네오 교회 내부 150디나르, 사무엘 성채 150디나르(겨울 15:30 마감·월 휴관), 스베티 나움 배 왕복 1,200디나르입니다."],
            ["12월 북마케도니아 날씨는요?",
             "스코페 12월 평년 낮 5.1℃·밤 -2.4℃·강수 46mm, 오흐리드 낮 7.2℃·밤 0℃·강수 71mm입니다. 해가 16시 전후로 지므로 성채·협곡 같은 야외 일정은 오전~오후 3시에 넣으세요."],
        ],
    },
    {
        "slug": BZ,
        "category": "미주",
        "navTitle": "벨리즈 4박5일 — 카이커컬커·ATM 케이브 145달러·수난투니치",
        "h1": "벨리즈 4박5일, <em>카이커컬커</em>와 <em>산이그나시오</em>",
        "seoTitle": "벨리즈 4박5일 — ATM 케이브 145달러·수난투니치·무비자 90일 | 트립픽",
        "dek": "카이커컬커의 홀찬 스노클링과 산이그나시오의 수난투니치 유적·ATM 케이브를 4박5일로 도는 코스와 2인 경비입니다.",
        "desc": "벨리즈 4박5일 정리. 무비자 90일·미국 ESTA, LA 경유 19시간 32분·왕복 1,996,700원~, ATM 케이브 145달러, 홀찬 스노클링 80달러, 수난투니치 BZ$25, 수상택시 31달러, 2인 경비 약 612만 원.",
        "keywords": "벨리즈 여행, 카이커컬커 여행, 산이그나시오 여행, 벨리즈 4박5일, 홀찬 마린 리저브, 샤크레이얼리, ATM 케이브, 수난투니치, 카할페치, 알툰하, 카라콜, 벨리즈시티, 수상택시, 산페드로, 벨리즈 무비자, 벨리즈 환율, 벨리즈 12월 날씨, 벨리즈 경비, 미국 ESTA",
        "image": f"images/v133/{BZ}.jpg",
        "ogImage": "images/og/v133-belize-og.jpg",
        "imageAlt": "산이그나시오 수난투니치의 엘 카스티요 피라미드",
        "imageCredit": "사진: Denis Barthel / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "guatemala-antigua-atitlan-tikal-5n7d-guide", "honduras-roatan-copan-4n5d-guide",
            "cancun-all-inclusive-isla-mujeres-5n7d-guide", "peru-lima-cusco-machu-picchu-5n7d-guide",
            "us-esta-application-guide", "cuba-havana-varadero-5n7d-guide",
        ],
        "ctaTitle": "벨리즈 항공·숙소",
        "ctaText": "인천→벨리즈시티는 미국 1회 경유. 날짜를 정한 뒤 항공과 카이커컬커·산이그나시오 숙소를 함께 비교하세요.",
        "fxNote": "2027년 1월 1일 09:02 고시 · NICH e-티켓·BZE 공항·San Pedro Belize Express·Novelo's 버스 2026-12 · 1달러 = 1,329.79원 · 1BZ$ = 664.89원",
        "faq": [
            ["벨리즈는 무비자인가요?",
             "한국 일반여권은 90일 무비자입니다(벨리즈 이민국 비자 명단 'South Korea — NO'). 여권은 6개월 이상 유효해야 하고, 입국 때 1일 75달러 상당의 자금 증명과 출국 항공권을 요청할 수 있습니다."],
            ["인천에서 벨리즈시티까지 비행시간은요?",
             "직항이 없고 미국(LA·댈러스·애틀랜타·시애틀)을 경유합니다. 최단 총 비행 15시간 55분~, 트립닷컴 왕복 최저 1,996,700원(2027-02-05~10, 에어프레미아+알래스카, 19시간 32분/38시간 20분), KAYAK 최저 2,324,465원입니다. 미국 경유는 ESTA가 필요합니다."],
            ["벨리즈시티에서 카이커컬커·산이그나시오로 어떻게 가나요?",
             "카이커컬커는 수상택시 터미널에서 San Pedro Belize Express 수상택시 US$31(온라인 35.91)·45분~1시간이고 하루 8편입니다. 산이그나시오는 노벨로 버스터미널에서 일반 버스 BZ$12.75·2시간 15분~3시간, 셔틀이 US$20~입니다."],
            ["수난투니치와 ATM 케이브 요금은요?",
             "수난투니치는 NICH e-티켓 외국인 성인 BZ$25(08:00~17:00, 손수레 페리 07:30~16:00), 카할페치 BZ$20입니다. ATM 케이브는 라이선스 투어사만 판매하며 성인 US$145(12/20~1/6은 US$155)에 입장료·점심·장비가 포함됩니다. 카메라·스마트폰은 반입 금지입니다."],
            ["12월 벨리즈 날씨와 비용은요?",
             "12월은 건기 시작으로 산이그나시오 낮 29℃·밤 19℃, 카이커컬커 낮 27.3℃·밤 22.1℃이고 비가 한 달 17일 정도 내립니다. 2인 4박5일 경비는 항공 포함 약 612만 원입니다."],
        ],
    },
    {
        "slug": SV,
        "category": "미주",
        "navTitle": "엘살바도르 3박4일 — 산타아나 화산·수치토토·푸푸사",
        "h1": "엘살바도르 3박4일, <em>산살바도르</em>와 <em>산타아나·수치토토</em>",
        "seoTitle": "엘살바도르 3박4일 — 산타아나 화산 6달러·CA-4 무비자·왕복 205만 원 | 트립픽",
        "dek": "산살바도르 구시가지와 산타아나 화산 등반, 호수 마을 수치토토를 3박4일로 도는 코스와 2인 경비입니다.",
        "desc": "엘살바도르 3박4일 정리. CA-4 무비자 90일·관광 카드 폐지, 1회 경유 24시간 35분~·왕복 2,050,800원~, 산타아나 화산 6달러, 타수말 5달러, 호야데세렌 10달러, 푸푸사 0.5~1.5달러, 2인 경비 약 507만 원.",
        "keywords": "엘살바도르 여행, 산살바도르 여행, 산타아나 여행, 수치토토, 엘살바도르 3박4일, 산타아나 화산, 일라마테펙, 세로베르데, 타수말, 호야 데 세렌, 푸푸사, 팔라시오 나시오날, MUNA, 엘보케론, 푸에르타 델 디아블로, CA-4 무비자, 엘살바도르 환율, 엘살바도르 12월 날씨, 엘살바도르 경비",
        "image": f"images/v133/{SV}.jpg",
        "ogImage": "images/og/v133-elsalvador-og.jpg",
        "imageAlt": "산타아나 화산(일라마테펙)의 화구와 호수",
        "imageCredit": "사진: U.S. Air Force / Wikimedia Commons, Public domain",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "honduras-roatan-copan-4n5d-guide", "mexico-city-4n5d-teotihuacan-cdmx-guide",
            "cuba-havana-varadero-5n7d-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide",
            "peru-lima-cusco-machu-picchu-5n7d-guide", "us-esta-application-guide",
        ],
        "ctaTitle": "엘살바도르 항공·숙소",
        "ctaText": "인천→산살바도르는 미국 1회 경유. 날짜를 정한 뒤 항공과 산살바도르·산타아나 숙소를 함께 비교하세요.",
        "fxNote": "2027년 1월 1일 09:02 고시 · 엘살바도르 문화부·SAL 공항·현지 안내 2026-12 · 1달러 = 1,329.79원(미국달러 사용)",
        "faq": [
            ["엘살바도르는 무비자인가요?",
             "한국 일반여권은 CA-4 협정으로 과테말라·온두라스·니카라과·엘살바도르에 무비자 90일이고 4개국이 합산됩니다. 예전 12달러 관광 카드(TIM)는 2025년 5월 13일 폐지되어 지금은 내지 않습니다."],
            ["인천에서 산살바도르까지 비행시간은요?",
             "직항이 없고 1회 경유 24시간 35분~31시간 35분입니다. 트립닷컴 왕복 최저 2,050,800원(2027-01-23~27, 에어프레미아+아비앙카), KAYAK 최저 2,030,322원(2회 경유 48시간 35분)입니다. 미국 경유는 ESTA가 필요합니다."],
            ["산타아나 화산 등반 비용은요?",
             "세로베르데 입장 3달러 + 화산 등반 허가 3달러 + 의무 가이드 4달러로 1인 약 10달러입니다. 08:30에 출발해 왕복 3~4시간, 정상 화구호까지 오릅니다."],
            ["공항에서 시내·산타아나로 어떻게 가나요?",
             "공항(산 루이스 탈파)에서 산살바도르까지 우버 20~25달러·40~50분, 공식 택시 30~40달러, 공유 셔틀 10~15달러입니다. 산타아나는 55~65달러, 수치토토는 60~75달러(차량 1대)입니다."],
            ["엘살바도르 안전과 12월 날씨는요?",
             "2025년 살인 사건은 82건(10만 명당 1.3건)으로 크게 좋아졌고 미 국무부 여행경보도 1단계입니다. 다만 야간 이동은 자제하세요. 12월은 건기로 낮 30~31℃·밤 17~19℃, 비가 거의 오지 않습니다."],
        ],
    },
    {
        "slug": MG,
        "category": "유럽·장거리",
        "navTitle": "마다가스카르 4박5일 — 안다시베 인드리·로바·비자 35달러",
        "h1": "마다가스카르 4박5일, <em>안타나나리보</em>와 <em>안다시베</em>",
        "seoTitle": "마다가스카르 4박5일 — 안다시베 인드리·비자 35달러·왕복 188만 원 | 트립픽",
        "dek": "수도 안타나나리보의 로바와 렘러스 파크, 안다시베 국립공원의 인드리를 4박5일로 도는 코스와 2인 경비입니다.",
        "desc": "마다가스카르 4박5일 정리. 비자 1~15일 35달러, 아디스아바바 경유 19시간 40분·왕복 1,877,884원~, 안다시베 입장 45,000아리아리, 인드리 가이드 25,000아리아리, 2인 경비 약 497만 원.",
        "keywords": "마다가스카르 여행, 안타나나리보 여행, 안다시베 여행, 마다가스카르 4박5일, 인드리, 여우원숭이, 안다시베 국립공원, 만타디아, 렘러스 파크, 로바 궁전, 츠임바자자, 아날라켈리 시장, 이바토 공항, 마다가스카르 비자, 마다가스카르 eVisa, 마다가스카르 환율, 마다가스카르 12월 날씨, 마다가스카르 경비",
        "image": f"images/v133/{MG}.jpg",
        "ogImage": "images/og/v133-madagascar-og.jpg",
        "imageAlt": "안다시베 숲의 인드리(Indri indri)",
        "imageCredit": "사진: Charles J. Sharp / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "seychelles-mahe-praslin-ladigue-5n7d-guide", "mauritius-port-louis-le-morne-5n7d-guide",
            "kenya-masai-mara-safari-6n8d-guide", "tanzania-serengeti-ngorongoro-6n8d-guide",
            "cape-town-south-africa-5n7d-table-mountain-guide", "namibia-windhoek-sossusvlei-etosha-6n8d-guide",
        ],
        "ctaTitle": "마다가스카르 항공·숙소",
        "ctaText": "인천→안타나나리보는 아디스아바바 경유. 날짜를 정한 뒤 항공과 안타나나리보·안다시베 숙소를 함께 비교하세요.",
        "fxNote": "2027년 1월 1일 09:02 고시 · 마다가스카르 eVisa·ANGAP·TNR 공항 2026-12 · 1달러 = 1,329.79원 · 4,400아리아리/달러",
        "faq": [
            ["마다가스카르는 비자가 필요한가요?",
             "모든 국적에 비자가 필요합니다. 공식 사이트 evisamada-mg.com의 eVisa나 공항 도착 비자(같은 요금)로 받고, 1~15일 €30/US$35(16~30일 $41, 31~60일 $47, 61~90일 $59, 2026-02-16 인상)입니다. 여권은 6개월 이상 유효하고 빈 면 2쪽이 있어야 합니다."],
            ["인천에서 안타나나리보까지 비행시간은요?",
             "직항이 없고 에티오피아항공 아디스아바바 1회 경유가 가장 빠릅니다. 가는 편 00:10→13:50(19시간 40분), 오는 편 14:55→15:45(+1)(18시간 50분)이고, KAYAK 왕복 최저 1,877,884원(2027-01-31~02-10)입니다."],
            ["안다시베 국립공원 요금은요?",
             "외국인 성인 입장 45,000아리아리/일(어린이 25,000), 인드리 트레일 가이드 25,000아리아리, 만타디아 회로 가이드 40,000아리아리, 야간 산책 20,000~25,000아리아리이고 가이드 동반은 의무입니다. 결제는 아리아리 현금만 됩니다."],
            ["안타나나리보에서 안다시베까지 어떻게 가나요?",
             "RN2 포장도로로 140~150km·차 3~4시간입니다. 택시-브루스는 안타나나리보→모라망가 12,000아리아리 + 모라망가→안다시베 4,000아리아리(2인 왕복 64,000아리아리)이고, 기사 있는 차량은 1일 200,000~300,000아리아리(연료 별도)입니다."],
            ["마다가스카르 안전과 12월 날씨는요?",
             "외교부 여행경보는 전 지역 2단계(여행자제)이고 2025-12-11 특별여행주의보는 해제됐습니다. 안타나나리보의 67Ha·암보히마나리나·안드라부앙이·베사레치 구역은 피하고 야간 이동을 자제하세요. 12월은 우기로 낮 27℃·밤 16~17℃, 강수 약 226mm입니다."],
        ],
    },
]

EXTRA = {
    JM: {
        "hub": None, "regions": ["long"], "tags": ["일정", "바다", "겨울"], "stayRegions": [],
        "takeaway": "무비자 90일, 미국 1회 경유 17시간 30분~·왕복 2,817,500원~, 던스리버폴스 25·블루홀 25·밥 말리 뮤지엄 25달러, Knutsford 오초리오스 J$3,100, 2인 4박5일 약 700만 원.",
        "facts": [["던스리버폴스", "25달러 · 33,245원"], ["Knutsford 오초리오스", "J$3,100 · 25,878원"], ["2인 경비", "약 700만 원 · 항공 포함"]],
    },
    MK: {
        "hub": None, "regions": ["eu"], "tags": ["일정", "호수", "겨울"], "stayRegions": [],
        "takeaway": "무비자 90일, 이스탄불 경유 15시간 55분~·왕복 1,312,300원~, 공항버스 199디나르, 스코페→오흐리드 버스 850~980디나르·3시간 20분, 카네오 교회 150디나르, 2인 3박4일 약 331만 원.",
        "facts": [["오흐리드 사무엘 성채", "150디나르 · 3,430원"], ["스코페→오흐리드 버스", "850~980디나르 · 19,438원~"], ["2인 경비", "약 331만 원 · 항공 포함"]],
    },
    BZ: {
        "hub": None, "regions": ["long"], "tags": ["일정", "고대유적", "바다"], "stayRegions": [],
        "takeaway": "무비자 90일·미국 ESTA, LA 경유 19시간 32분·왕복 1,996,700원~, 수상택시 31달러, 수난투니치 BZ$25, ATM 케이브 145달러, 홀찬 스노클링 80달러, 2인 4박5일 약 612만 원.",
        "facts": [["수난투니치", "BZ$25 · 16,622원"], ["ATM 케이브", "145달러 · 192,820원"], ["2인 경비", "약 612만 원 · 항공 포함"]],
    },
    SV: {
        "hub": None, "regions": ["long"], "tags": ["일정", "화산", "고대유적"], "stayRegions": [],
        "takeaway": "CA-4 무비자 90일·관광 카드 폐지, 1회 경유 24시간 35분~·왕복 2,050,800원~, 산타아나 화산 6달러+가이드 4달러, 타수말 5달러, 호야데세렌 10달러, 2인 3박4일 약 507만 원.",
        "facts": [["산타아나 화산", "6달러 · 7,979원"], ["타수말 유적", "5달러 · 6,649원"], ["2인 경비", "약 507만 원 · 항공 포함"]],
    },
    MG: {
        "hub": None, "regions": ["long"], "tags": ["일정", "자연", "우기"], "stayRegions": [],
        "takeaway": "비자 1~15일 35달러, 아디스아바바 경유 19시간 40분·왕복 1,877,884원~, 안다시베 입장 45,000아리아리·인드리 가이드 25,000아리아리, 렘러스 파크 75,000아리아리, 2인 4박5일 약 497만 원.",
        "facts": [["안다시베 입장", "45,000아리아리 · 13,600원"], ["렘러스 파크", "75,000아리아리 · 22,667원"], ["2인 경비", "약 497만 원 · 항공 포함"]],
    },
}

# 새 편을 기존 글 related 맨 앞에 넣는다.
BACK = {
    # 자메이카
    "dominican-republic-punta-cana-santo-domingo-5n7d-guide": [JM],
    "cuba-havana-varadero-5n7d-guide": [JM, BZ, SV],
    "usa-miami-key-west-4n5d-guide": [JM],
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": [JM, BZ, SV],
    "mexico-city-4n5d-teotihuacan-cdmx-guide": [SV],
    "peru-lima-cusco-machu-picchu-5n7d-guide": [JM, BZ, SV],
    "us-esta-application-guide": [JM, BZ, SV],
    # 북마케도니아
    "albania-tirana-berat-saranda-ksamil-4n5d-guide": [MK],
    "serbia-belgrade-novi-sad-3n4d-guide": [MK],
    "bosnia-sarajevo-mostar-3n4d-guide": [MK],
    "montenegro-kotor-budva-durmitor-4n5d-guide": [MK],
    "bulgaria-sofia-plovdiv-rila-4n5d-guide": [MK],
    "greece-athens-delphi-meteora-6n7d-guide": [MK],
    # 벨리즈
    "guatemala-antigua-atitlan-tikal-5n7d-guide": [BZ],
    "honduras-roatan-copan-4n5d-guide": [BZ, SV],
    # 엘살바도르 (위에서 cuba·cancun·mexico-city·peru·us-esta·honduras 는 이미 처리)
    # 마다가스카르
    "seychelles-mahe-praslin-ladigue-5n7d-guide": [MG],
    "mauritius-port-louis-le-morne-5n7d-guide": [MG],
    "kenya-masai-mara-safari-6n8d-guide": [MG],
    "tanzania-serengeti-ngorongoro-6n8d-guide": [MG],
    "cape-town-south-africa-5n7d-table-mountain-guide": [MG],
    "namibia-windhoek-sossusvlei-etosha-6n8d-guide": [MG],
}

# related 6을 정확히 유지해야 하는 글(v116~v132 verify가 == 6 검사)에서 빼는 항목
DROP = {
    "dominican-republic-punta-cana-santo-domingo-5n7d-guide": ["usa-miami-key-west-4n5d-guide"],
    "cuba-havana-varadero-5n7d-guide": ["cancun-all-inclusive-isla-mujeres-5n7d-guide", "us-esta-application-guide", "travel-insurance-guide"],
    "usa-miami-key-west-4n5d-guide": ["new-york-4n5d-course-budget"],
    "guatemala-antigua-atitlan-tikal-5n7d-guide": ["mexico-city-4n5d-teotihuacan-cdmx-guide"],
    "honduras-roatan-copan-4n5d-guide": ["peru-lima-cusco-machu-picchu-5n7d-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    "mexico-city-4n5d-teotihuacan-cdmx-guide": ["bolivia-uyuni-salt-flat-5n7d-la-paz-guide"],
    "albania-tirana-berat-saranda-ksamil-4n5d-guide": ["dubrovnik-split-plitvice-croatia-course"],
    "serbia-belgrade-novi-sad-3n4d-guide": ["budapest-3n4d-course-nightview-guide"],
    "bosnia-sarajevo-mostar-3n4d-guide": ["dubrovnik-split-plitvice-croatia-course"],
    "montenegro-kotor-budva-durmitor-4n5d-guide": ["slovenia-ljubljana-bled-postojna-2n3d-guide"],
    "bulgaria-sofia-plovdiv-rila-4n5d-guide": ["turkey-istanbul-cappadocia-guide"],
    "greece-athens-delphi-meteora-6n7d-guide": ["italy-rome-florence-venice"],
    "seychelles-mahe-praslin-ladigue-5n7d-guide": ["maldives-resort-transfer-budget"],
    "mauritius-port-louis-le-morne-5n7d-guide": ["maldives-resort-transfer-budget"],
    "kenya-masai-mara-safari-6n8d-guide": ["egypt-cairo-luxor-tour-guide"],
    "tanzania-serengeti-ngorongoro-6n8d-guide": ["morocco-marrakech-fes-sahara-6n8d-guide"],
    "cape-town-south-africa-5n7d-table-mountain-guide": ["morocco-marrakech-fes-sahara-6n8d-guide"],
    "namibia-windhoek-sossusvlei-etosha-6n8d-guide": ["travel-insurance-guide"],
}

# v116~v132 verify의 NEW 목록(related == 6·역링크 >=5, v128~v132는 역링크 == 6) — 최종 확인용
KEEP6 = set(json.loads((ROOT / "tools" / "v133_keep6.json").read_text(encoding="utf-8"))) if (ROOT / "tools" / "v133_keep6.json").exists() else set()
STRICT = set(json.loads((ROOT / "tools" / "v133_strict.json").read_text(encoding="utf-8"))) if (ROOT / "tools" / "v133_strict.json").exists() else set()


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v133pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v133pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if not (120 <= len(item["desc"]) <= 155):
            raise SystemExit(f"desc length {len(item['desc'])} {item['slug']}")
        if len(item["seoTitle"]) > 70:
            raise SystemExit(f"seoTitle too long {len(item['seoTitle'])} {item['slug']}")
        if len(item["faq"]) != 5:
            raise SystemExit(f"faq != 5 {item['slug']}")
        if item["slug"] in have:
            raise SystemExit(f"이미 있음: {item['slug']}")
        rec = dict(item)
        rec["published"] = DATE
        rec["updated"] = DATE
        rec["read"] = 15
        g["guides"].append(rec)

    by = {x["slug"]: x for x in g["guides"]}
    for src, dsts in BACK.items():
        if src not in by:
            raise SystemExit("없는 가이드: " + src)
        x = by[src]
        rel = x.setdefault("related", [])
        for dst in dsts:
            if dst not in rel:
                rel.insert(0, dst)
        for d in DROP.get(src, []):
            if d in rel:
                rel.remove(d)
        if src in KEEP6 and len(rel) != 6:
            raise SystemExit(f"KEEP6 related length {len(rel)} for {src}: {rel}")
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v133pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v133pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"guides {len(g['guides'])}편 · extra {len(e['guides'])}편")
    for s in (JM, MK, BZ, SV, MG):
        x = by[s]
        back = [r for r in x["related"] if s in (by[r].get("related") or [])]
        print(s, "related", len(x["related"]), "back", len(back), "desc", len(x["desc"]),
              "seo", len(x["seoTitle"]), "nav", len(x["navTitle"]))
    # KEEP6 글들의 related 길이·역링크 확인
    bad = []
    for s in sorted(KEEP6):
        x = by[s]
        back = [r for r in x["related"] if s in (by[r].get("related") or [])]
        need = 6 if s in STRICT else 5
        if len(x["related"]) != 6 or len(back) < need:
            bad.append((s, len(x["related"]), len(back), need))
    if bad:
        raise SystemExit(f"KEEP6 check fail: {bad}")
    print(f"KEEP6 {len(KEEP6)}편 related 6·역링크 유지 OK (strict {len(STRICT)}편 back==6)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
