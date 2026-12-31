#!/usr/bin/env python3
"""v132: 신규 가이드 5편(544→549)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v132_guides.py

주제 선정 근거(기존 544편 슬러그·제목·키워드 전수 대조 — 전용 글 0건, 2026-12-31):
  · 슬로바키아 브라티슬라바·하이타트라 — 전용 글 0건(체코·오스트리아·헝가리·폴란드 글만)
  · 키프로스 파포스·리마솔·아이아나파 — 전용 글 0건(그리스·튀르키예·몰타 글만)
  · 불가리아 소피아·플로브디프·릴라 — 전용 글 0건(루마니아·세르비아·보스니아 글만)
  · 우루과이 몬테비데오·푼타델에스테·콜로니아 — 전용 글 0건(아르헨티나·브라질·칠레 글만)
  · 온두라스 로아탄·코판 — 전용 글 0건(과테말라 글에 '온두라스' 언급 1건뿐)
※ 브리프 예시 중 에콰도르·탄자니아·볼리비아·코스타리카·튀니지·조지아·파라과이는 전용 글이 있거나
  (파라과이는 핵심 명소 검색량이 낮아) 제외하고, 전용 글이 없던 5곳으로 확정했다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-31"

SK = "slovakia-bratislava-high-tatras-4n5d-guide"
CY = "cyprus-paphos-limassol-ayia-napa-4n5d-guide"
BG = "bulgaria-sofia-plovdiv-rila-4n5d-guide"
UY = "uruguay-montevideo-punta-del-este-colonia-3n4d-guide"
HN = "honduras-roatan-copan-4n5d-guide"

NEW = [
    {
        "slug": SK,
        "category": "유럽·장거리",
        "navTitle": "슬로바키아 4박5일 — 브라티슬라바 성 14유로·타트라 전철 6유로",
        "h1": "슬로바키아 4박5일, <em>브라티슬라바</em>와 <em>하이타트라</em>",
        "seoTitle": "슬로바키아 4박5일 — 브라티슬라바 성 14유로·하이타트라·무비자 90일 | 트립픽",
        "dek": "오스트리아 비엔나에서 버스로 1시간, 브라티슬라바 구시가지와 하이타트라 산악열차를 4박5일로 도는 코스와 2인 경비입니다.",
        "desc": "슬로바키아 4박5일 정리. 셴겐 무비자 90일, 비엔나 직항 13시간 5분·왕복 114만 원~, 브라티슬라바 성 14유로, 데빈 성 6유로, 하이타트라 기차 4시간·전철 24시간 6유로, 2인 경비 약 349만 원.",
        "keywords": "슬로바키아 여행, 브라티슬라바 여행, 브라티슬라바 4박5일, 하이타트라, 타트라 산맥, 슈트르스케 플레소, 브라티슬라바 성, 데빈 성, 미하엘 문, 파란 교회, UFO 교량, 비엔나 공항 버스, 포프라트, 타트라 전철, 슬로바키아 무비자, 셴겐, 슬로바키아 환율, 슬로바키아 12월 날씨, 슬로바키아 경비",
        "image": f"images/v132/{SK}.jpg",
        "ogImage": "images/og/v132-slovakia-og.jpg",
        "imageAlt": "브라티슬라바 성의 네 모서리 탑과 흰 외벽",
        "imageCredit": "사진: Uoaei1 / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "prague-3n4d-course-budget-guide", "vienna-3n4d-course-budget-guide",
            "budapest-3n4d-course-nightview-guide", "poland-krakow-warsaw-auschwitz-3n4d-guide",
            "slovenia-ljubljana-bled-postojna-2n3d-guide", "dubrovnik-split-plitvice-croatia-course",
        ],
        "ctaTitle": "슬로바키아 항공·숙소",
        "ctaText": "인천→비엔나 직항과 경유를 같은 날짜로 놓고, 비엔나공항에서 브라티슬라바까지 버스 1시간을 함께 계산하세요.",
        "fxNote": "2026년 12월 31일 09:02 고시 · SHMÚ·snm.sk·mmb.sk·ZSSK·Slovak Lines 2026-12 · 1유로 = 1,414.43원",
        "faq": [
            ["슬로바키아는 무비자인가요?",
             "한국 일반여권은 셴겐 무비자 90일(180일 중)이고 슬로바키아에서 보낸 날도 셴겐 전체 기간에 합산됩니다. 2025년 10월부터 EES 지문·얼굴 등록이 있고 ETIAS는 아직 시행 전입니다."],
            ["인천에서 브라티슬라바까지 어떻게 가나요?",
             "대한항공 인천–비엔나 직항이 13시간 5분(월·수·금·일), 왕복 1,139,900원부터입니다. 비엔나공항에서 Slovak Lines 102806번 버스로 1시간·5.90유로부터 브라티슬라바에 닿습니다. 브라티슬라바 자체 공항은 한국 직항이 없습니다."],
            ["브라티슬라바 성과 데빈 성 입장료는요?",
             "브라티슬라바 성 박물관은 성인 14유로(화 휴관, 10:00~18:00), 데빈 성은 겨울 6유로(월 휴관, 10:00~16:00)입니다. 성 정원과 구시가지는 무료입니다."],
            ["하이타트라는 어떻게 가나요?",
             "브라티슬라바에서 포프라트-타트리 특급이 매시간 다니고 4시간 3분·2등석 약 21유로입니다. 슈트르바역에서 톱니열차로 슈트르스케 플레소에 오르고, 타트라 전철·톱니열차 24시간권은 6유로입니다."],
            ["12월 슬로바키아 날씨는요?",
             "브라티슬라바 12월 평년은 낮 3.6℃·밤 -1.6℃, 강수 42.7mm이고 하이타트라(1,350m)는 낮에도 영하권입니다. 패딩·장갑·방수 부츠를 챙기고 해가 16시 전후로 집니다."],
        ],
    },
    {
        "slug": CY,
        "category": "유럽·장거리",
        "navTitle": "키프로스 4박5일 — 파포스 유적 4.50유로·리마솔·아이아나파",
        "h1": "키프로스 4박5일, <em>파포스</em>와 <em>리마솔·아이아나파</em>",
        "seoTitle": "키프로스 4박5일 — 파포스 유적 4.50유로·무비자 90일·왕복 83만 원 | 트립픽",
        "dek": "파포스 유적공원과 아프로디테의 바위, 리마솔의 쿠리온, 아이아나파 해식 동굴을 4박5일로 도는 코스와 2인 경비입니다.",
        "desc": "키프로스 4박5일 정리. 무비자 90일(셴겐 아님), 라르나카 경유 16시간 45분·왕복 834,753원~, 파포스 유적공원 4.50유로, 톰스 오브 더 킹스 2.50유로, 시외버스 5유로, 2인 경비 약 287만 원.",
        "keywords": "키프로스 여행, 파포스 여행, 리마솔 여행, 아이아나파, 키프로스 4박5일, 파포스 유적공원, 아프로디테의 바위, 페트라 투 로미우, 톰스 오브 더 킹스, 쿠리온, 리마솔 성, 라르나카, 니코시아, 트루도스, 키프로스 무비자, 키프로스 환율, 키프로스 12월 날씨, 키프로스 경비, 키프로스 시외버스",
        "image": f"images/v132/{CY}.jpg",
        "ogImage": "images/og/v132-cyprus-og.jpg",
        "imageAlt": "페트라 투 로미우(아프로디테의 바위) 해변",
        "imageCredit": "사진: Diego Delso / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "greece-crete-rhodes-5n7d-guide", "athens-santorini-5n7d-guide",
            "greece-athens-delphi-meteora-6n7d-guide", "turkey-antalya-fethiye-4n5d-guide",
            "malta-valletta-gozo-blue-lagoon-3n4d-guide", "turkey-istanbul-cappadocia-guide",
        ],
        "ctaTitle": "키프로스 항공·숙소",
        "ctaText": "인천→라르나카는 1회 경유. 날짜를 정한 뒤 항공과 리마솔·파포스 숙소를 함께 비교하세요.",
        "fxNote": "2026년 12월 31일 09:02 고시 · Visit Cyprus·문화재청·Intercity Buses·교통부 2026-12 · 1유로 = 1,414.43원",
        "faq": [
            ["키프로스는 무비자인가요? 셴겐인가요?",
             "키프로스는 EU 회원국이지만 셴겐은 아닙니다. 한국 여권은 남부(키프로스 공화국)에 무비자 90일(180일 중)이고 라르나카·파포스 공항으로 입국해야 합니다. 튀르키예를 거쳐 북부 에르잔 공항으로 들어가면 남부 입국이 거부될 수 있습니다."],
            ["인천에서 키프로스까지 비행시간은요?",
             "직항이 없고 1회 경유 16시간 45분~19시간 55분입니다. 2026년 12월 기준 KAYAK 왕복 최저 834,753원(프랑크푸르트 경유 루프트한자)이고, 카타르항공 도하 경유는 1,337,302원입니다."],
            ["파포스 유적 입장료와 운영 시간은요?",
             "파포스 유적공원은 성인 4.50유로, 톰스 오브 더 킹스 2.50유로, 파포스 성 2.50유로입니다. 겨울(9월 16일~4월 15일) 08:30~17:00이고 크리스마스·새해·정교회 부활절만 휴관합니다."],
            ["도시 간 버스는 얼마인가요?",
             "라르나카–리마솔, 리마솔–파포스, 라르나카–아이아나파가 편도 5유로, 라르나카–파포스가 10유로입니다. 기사에게 현금으로만 팔고 카드는 받지 않습니다."],
            ["12월 키프로스 날씨와 물놀이는요?",
             "파포스·리마솔 낮 19℃·밤 9~10℃, 바다 수온 19℃이고 비가 8~12일 옵니다. 12월 초까지는 수영하는 사람도 있지만 겨울 비수기라 아이아나파 리조트는 상당수 문을 닫습니다."],
        ],
    },
    {
        "slug": BG,
        "category": "유럽·장거리",
        "navTitle": "불가리아 4박5일 — 소피아·플로브디프·릴라 수도원·유로 전환",
        "h1": "불가리아 4박5일, <em>소피아</em>와 <em>플로브디프·릴라</em>",
        "seoTitle": "불가리아 4박5일 — 릴라 수도원·플로브디프 기차 5.62유로·무비자 90일 | 트립픽",
        "dek": "황금 돔의 소피아와 유네스코 보야나 교회, 릴라 수도원, 로마 원형극장의 플로브디프를 4박5일로 도는 코스입니다.",
        "desc": "불가리아 4박5일 정리. 셴겐 무비자 90일·2026년 유로 전환, 뮌헨 경유 16시간 25분·왕복 714,932원~, 보야나 교회 10유로, 릴라 수도원 무료, 플로브디프 기차 5.62유로, 2인 경비 약 245만 원.",
        "keywords": "불가리아 여행, 소피아 여행, 플로브디프 여행, 릴라 수도원, 불가리아 4박5일, 알렉산더 네프스키 대성당, 보야나 교회, 성 소피아 교회, 로마 원형극장, 카파나, 블라고에브그라드, 소피아 지하철, 소피아 공항, 불가리아 무비자, 셴겐, 불가리아 유로, 불가리아 환율, 불가리아 12월 날씨, 불가리아 경비",
        "image": f"images/v132/{BG}.jpg",
        "ogImage": "images/og/v132-bulgaria-og.jpg",
        "imageAlt": "산 협곡에 둘러싸인 릴라 수도원의 중정",
        "imageCredit": "사진: Raggatt2000 / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "romania-bucharest-brasov-bran-4n5d-guide", "serbia-belgrade-novi-sad-3n4d-guide",
            "bosnia-sarajevo-mostar-3n4d-guide", "montenegro-kotor-budva-durmitor-4n5d-guide",
            "greece-athens-delphi-meteora-6n7d-guide", "turkey-istanbul-cappadocia-guide",
        ],
        "ctaTitle": "불가리아 항공·숙소",
        "ctaText": "인천→소피아는 뮌헨·이스탄불 경유. 날짜를 정한 뒤 항공과 소피아·플로브디프 숙소를 함께 비교하세요.",
        "fxNote": "2026년 12월 31일 09:02 고시 · 불가리아 외무부·BDZ·소피아 도시교통·릴라 수도원 2026-12 · 1유로 = 1,414.43원",
        "faq": [
            ["불가리아는 무비자인가요? 화폐는요?",
             "한국 여권은 셴겐 무비자 90일(180일 중)입니다. 불가리아는 2025년 1월 육로까지 셴겐에 완전 가입했고, 2026년 1월 1일부터 화폐가 유로(EUR)로 바뀌었습니다(고정환율 1유로=1.95583레프)."],
            ["인천에서 소피아까지 비행시간은요?",
             "직항이 없고 루프트한자 뮌헨·프랑크푸르트 경유가 16시간 25분~17시간 5분으로 가장 빠릅니다. 2026년 12월 검색 기준 왕복 714,932원부터, 터키항공 이스탄불 경유는 1,043,775원부터입니다."],
            ["보야나 교회와 알렉산더 네프스키 입장료는요?",
             "알렉산더 네프스키 대성당은 무료, 지하 종교미술 박물관은 10유로(월 휴관·목요일 2유로)입니다. 보야나 교회는 10유로이고 10분씩 9명 제한으로 관람하며, 65번 버스로 17분 거리입니다."],
            ["릴라 수도원은 어떻게 가나요?",
             "소피아에서 수도원 직행버스가 확인되지 않습니다. 중앙버스터미널에서 블라고에브그라드까지 7유로·2시간 안팎 간 뒤 택시로 20~30분 더 가거나 반나절 투어를 예약하세요. 입장은 무료이고 박물관 묶음권은 12유로입니다."],
            ["소피아에서 플로브디프는요?",
             "BDZ 기차 2등석 편도 5.62유로(왕복 9유로)·2시간 45분~3시간 14분이고, 버스는 8.50~11유로·2시간 안팎입니다. 2026년 11월 2일부터 2027년 3월 19일까지 일부 기차는 이스카르·포두야네에서 갈아탑니다."],
        ],
    },
    {
        "slug": UY,
        "category": "미주",
        "navTitle": "우루과이 3박4일 — 몬테비데오·푼타델에스테·콜로니아",
        "h1": "우루과이 3박4일, <em>몬테비데오</em>와 <em>푼타델에스테·콜로니아</em>",
        "seoTitle": "우루과이 3박4일 — 카사푸에블로 600페소·무비자 90일·왕복 220만 원 | 트립픽",
        "dek": "몬테비데오 구시가지와 라 플라타 산책로, 푼타델에스테의 라 마노, 유네스코 콜로니아를 3박4일로 도는 코스입니다.",
        "desc": "우루과이 3박4일 정리. 무비자 90일, 경유 40시간 45분·왕복 2,196,720원~, 카사푸에블로 600페소, 테아트로 솔리스 400페소, 푼타델에스테 버스 2시간 15분·10~15달러, 2인 경비 약 543만 원.",
        "keywords": "우루과이 여행, 몬테비데오 여행, 푼타델에스테, 콜로니아 델 사크라멘토, 우루과이 3박4일, 시우다드 비에하, 메르카도 델 푸에르토, 테아트로 솔리스, 안데스 1972, 라 마노, 카사푸에블로, 라 플라타 산책로, 부에노스아이레스 페리, 부케부스, 우루과이 무비자, 우루과이 환율, 우루과이 12월 날씨, 우루과이 경비",
        "image": f"images/v132/{UY}.jpg",
        "ogImage": "images/og/v132-uruguay-og.jpg",
        "imageAlt": "푼타델에스테 브라바 해변 모래 위로 솟은 다섯 손가락 조각상",
        "imageCredit": "사진: María Cecilia / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "argentina-buenos-aires-iguazu-6n8d-guide", "brazil-rio-iguazu-5n7d-guide",
            "chile-santiago-atacama-6n8d-guide", "peru-lima-cusco-machu-picchu-5n7d-guide",
            "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "colombia-bogota-cartagena-5n7d-guide",
        ],
        "ctaTitle": "우루과이 항공·숙소",
        "ctaText": "인천→몬테비데오는 멕시코시티·상파울루 경유. 날짜를 정한 뒤 항공과 몬테비데오 숙소를 함께 비교하세요.",
        "fxNote": "2026년 12월 31일 09:02 고시 · 우루과이 관광청·Buquebus·COT·각 운영기관 2026-12 · 1달러 = 1,333.33원 · 1페소 = 32.20원",
        "faq": [
            ["우루과이는 무비자인가요?",
             "한국 일반여권은 관광 목적으로 90일까지 무비자입니다. 여권은 체류 기간 유효(6개월 이상 권장)하고, 입국심사에서 귀국 항공권과 숙소 주소를 요청할 수 있습니다."],
            ["인천에서 몬테비데오까지 어떻게 가나요?",
             "직항이 없습니다. 2026년 12월 기준 라탐칠레가 멕시코시티·상파울루를 거쳐 가는 편 40시간 45분·왕복 2,196,720원으로 가장 쌉니다. 미국 경유는 ESTA가 필요합니다."],
            ["부에노스아이레스에서 페리로 갈 수 있나요?",
             "네. 부에노스아이레스→콜로니아 페리가 1시간 10분~1시간 30분·40~90달러, 몬테비데오 직행 부케부스가 2시간 30분·70~150달러입니다. 출국·입국 심사가 출발 터미널에서 끝납니다."],
            ["몬테비데오 명소 입장료는요?",
             "시우다드 비에하와 라 플라타 산책로, 메르카도 델 푸에르토는 무료입니다. 테아트로 솔리스 투어 400페소(수요일 무료), 안데스 1972 박물관 8달러, 카사푸에블로 600페소입니다."],
            ["12월 우루과이 날씨는요?",
             "남반구 초여름으로 몬테비데오 낮 26.0℃·밤 16.3℃, 강수 92.7mm·비 온 날 7일이고 일조가 하루 8~9시간입니다. 자외선이 강하고 12월 중순부터 성수기라 푼타델에스테 숙소가 오릅니다."],
        ],
    },
    {
        "slug": HN,
        "category": "미주",
        "navTitle": "온두라스 4박5일 — 로아탄 다이빙 45달러·코판 유적 20달러",
        "h1": "온두라스 4박5일, <em>로아탄</em>과 <em>코판</em>",
        "seoTitle": "온두라스 4박5일 — 코판 유적 20달러·로아탄 다이빙·CA-4 무비자 90일 | 트립픽",
        "dek": "카리브해 로아탄의 산호초 다이빙과 마야 유적 코판을 4박5일로 도는 코스와 2인 경비입니다.",
        "desc": "온두라스 4박5일 정리. CA-4 무비자 90일, 인천→로아탄 16시간 18분, 코판 유적 20달러·터널 15달러, 로아탄 펀다이빙 45달러~, 산페드로술라 왕복 2,275,911원~, 코판 2박·로아탄 2박, 2인 경비 약 603만 원.",
        "keywords": "온두라스 여행, 로아탄 여행, 코판 유적, 온두라스 4박5일, 로아탄 다이빙, 웨스트베이, 웨스트엔드, 코판 루이나스, 마야 유적, 상형문자 계단, 조각박물관, 루나 하구아르, 마카우 마운틴, 산페드로술라, CA-4 무비자, 온두라스 환율, 온두라스 12월 날씨, 온두라스 경비, 온두라스 여행경보",
        "image": f"images/v132/{HN}.jpg",
        "ogImage": "images/og/v132-honduras-og.jpg",
        "imageAlt": "로아탄 웨스트베이의 백사장과 청록빛 카리브해",
        "imageCredit": "사진: Pi3.124 / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "guatemala-antigua-atitlan-tikal-5n7d-guide", "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
            "panama-panama-city-san-blas-5n7d-guide", "peru-lima-cusco-machu-picchu-5n7d-guide",
            "cancun-all-inclusive-isla-mujeres-5n7d-guide", "dominican-republic-punta-cana-santo-domingo-5n7d-guide",
        ],
        "ctaTitle": "온두라스 항공·숙소",
        "ctaText": "인천→산페드로술라·로아탄은 미국 경유. 날짜를 정한 뒤 항공과 코판·로아탄 숙소를 함께 비교하세요.",
        "fxNote": "2026년 12월 31일 09:02 고시 · IHAH·코판 로터리클럽·현지 다이브숍 2026-12 · 1달러 = 1,333.33원 · 1렘피라 = 49.62원",
        "faq": [
            ["온두라스는 무비자인가요?",
             "한국 일반여권은 CA-4 협정으로 과테말라·엘살바도르·니카라과·온두라스에 무비자 90일이고 4개국이 합산됩니다. 여권은 6개월 이상 유효해야 하며, 온라인 세관 신고서 QR을 도착 전에 작성합니다."],
            ["인천에서 로아탄까지 비행시간은요?",
             "직항이 없고 댈러스 경유 16시간 18분, 애틀랜타 경유 16시간 50분입니다. 미국을 경유하므로 ESTA가 필요합니다."],
            ["코판 유적 입장료와 시간은요?",
             "외국인 성인 20달러(그레이트 플라자+라스 세풀투라스), 터널 15달러, 조각박물관 10달러입니다. 08:00~16:00이고, 산페드로술라에서 버스로 3~4시간·170km입니다."],
            ["로아탄 다이빙 비용은요?",
             "펀다이빙 1회 45달러(3회 이상 35달러), 2회 110달러, 오픈워터 자격증 350~450달러입니다. 마린파크 이용료 1일 3달러가 따로 듭니다."],
            ["온두라스 안전과 12월 날씨는요?",
             "외교부는 온두라스 전역에 여행자제 2단계를 안내합니다. 야간 이동을 피하고 해 지기 전 숙소에 도착하세요. 12월 로아탄은 낮 25~28℃·우기 소나기, 코판은 낮 24~25℃·밤 15~16℃입니다."],
        ],
    },
]

EXTRA = {
    SK: {
        "hub": None, "regions": ["eu"], "tags": ["일정", "도시", "겨울"], "stayRegions": [],
        "takeaway": "셴겐 무비자 90일, 대한항공 비엔나 직항 13시간 5분·왕복 1,139,900원~, Slovak Lines 버스 5.90유로·1시간, 브라티슬라바 성 14유로·데빈 성 6유로, 타트라 특급 4시간 3분·21유로, 전철 24시간 6유로. 2인 4박5일 약 349만 원.",
        "facts": [["브라티슬라바 성", "14유로 · 19,802원"], ["타트라 전철 24시간", "6유로 · 8,487원"], ["2인 경비", "약 349만 원 · 항공 포함"]],
    },
    CY: {
        "hub": None, "regions": ["eu"], "tags": ["일정", "고대유적", "바다"], "stayRegions": [],
        "takeaway": "무비자 90일(셴겐 아님), 라르나카 1회 경유 16시간 45분·왕복 834,753원~, 파포스 유적공원 4.50·톰스 오브 더 킹스 2.50·리마솔 성 4.50유로, 시외버스 5유로, 아프로디테의 바위 무료. 2인 4박5일 약 287만 원.",
        "facts": [["파포스 유적공원", "4.50유로 · 6,365원"], ["시외버스", "5유로 · 7,072원"], ["2인 경비", "약 287만 원 · 항공 포함"]],
    },
    BG: {
        "hub": None, "regions": ["eu"], "tags": ["일정", "고대유적", "겨울"], "stayRegions": [],
        "takeaway": "셴겐 무비자 90일·2026년 유로 전환, 루프트한자 뮌헨 경유 16시간 25분·왕복 714,932원~, 소피아 지하철 0.80유로, 보야나 교회 10·네프스키 지하 10유로, 플로브디프 기차 5.62유로, 릴라 수도원 무료. 2인 4박5일 약 245만 원.",
        "facts": [["보야나 교회", "10유로 · 14,144원"], ["플로브디프 기차", "5.62유로 · 7,949원"], ["2인 경비", "약 245만 원 · 항공 포함"]],
    },
    UY: {
        "hub": None, "regions": ["long"], "tags": ["일정", "고대도시", "경비"], "stayRegions": [],
        "takeaway": "무비자 90일, 라탐칠레 경유 40시간 45분·왕복 2,196,720원~, 카사푸에블로 600페소·테아트로 솔리스 400페소·안데스 1972 8달러, 푼타델에스테 버스 2시간 15분·10~15달러, 콜로니아 버스 2시간 45분·12~18달러. 2인 3박4일 약 543만 원.",
        "facts": [["카사푸에블로", "600페소 · 19,320원"], ["푼타델에스테 버스", "10~15달러 · 13,333원"], ["2인 경비", "약 543만 원 · 항공 포함"]],
    },
    HN: {
        "hub": None, "regions": ["long"], "tags": ["일정", "고대유적", "다이빙"], "stayRegions": [],
        "takeaway": "CA-4 무비자 90일, 인천→로아탄 16시간 18분·산페드로술라 왕복 2,275,911원~, 코판 유적 20·터널 15·조각박물관 10달러, 로아탄 펀다이빙 45달러~, 마린파크 1일 3달러, SAP→RTB 국내선 80~140달러. 2인 4박5일 약 603만 원.",
        "facts": [["코판 유적", "20달러 · 26,666원"], ["로아탄 펀다이빙", "45달러 · 59,999원"], ["2인 경비", "약 603만 원 · 항공 포함"]],
    },
}

# 새 편을 기존 글 related에 맨 앞으로 넣는다.
# KEEP6: related 6을 정확히 유지해야 하는 글(이전 회차 verify가 == 6 검사) → 넣은 만큼 다른 항목을 빼서 6 유지.
BACK = {
    # 슬로바키아
    "prague-3n4d-course-budget-guide": [SK],
    "vienna-3n4d-course-budget-guide": [SK],
    "budapest-3n4d-course-nightview-guide": [SK],
    "poland-krakow-warsaw-auschwitz-3n4d-guide": [SK],
    "slovenia-ljubljana-bled-postojna-2n3d-guide": [SK],
    "dubrovnik-split-plitvice-croatia-course": [SK],
    # 키프로스
    "greece-crete-rhodes-5n7d-guide": [CY],
    "athens-santorini-5n7d-guide": [CY],
    "greece-athens-delphi-meteora-6n7d-guide": [CY, BG],
    "turkey-antalya-fethiye-4n5d-guide": [CY],
    "malta-valletta-gozo-blue-lagoon-3n4d-guide": [CY],
    "turkey-istanbul-cappadocia-guide": [CY, BG],
    # 불가리아
    "romania-bucharest-brasov-bran-4n5d-guide": [BG],
    "serbia-belgrade-novi-sad-3n4d-guide": [BG],
    "bosnia-sarajevo-mostar-3n4d-guide": [BG],
    "montenegro-kotor-budva-durmitor-4n5d-guide": [BG],
    # 우루과이
    "argentina-buenos-aires-iguazu-6n8d-guide": [UY],
    "brazil-rio-iguazu-5n7d-guide": [UY],
    "chile-santiago-atacama-6n8d-guide": [UY],
    "peru-lima-cusco-machu-picchu-5n7d-guide": [UY, HN],
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide": [UY],
    "colombia-bogota-cartagena-5n7d-guide": [UY],
    # 온두라스
    "guatemala-antigua-atitlan-tikal-5n7d-guide": [HN],
    "costa-rica-san-jose-arenal-monteverde-6n8d-guide": [HN],
    "panama-panama-city-san-blas-5n7d-guide": [HN],
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": [HN],
    "dominican-republic-punta-cana-santo-domingo-5n7d-guide": [HN],
}

KEEP6 = {
    "greece-athens-delphi-meteora-6n7d-guide", "romania-bucharest-brasov-bran-4n5d-guide",
    "serbia-belgrade-novi-sad-3n4d-guide", "bosnia-sarajevo-mostar-3n4d-guide",
    "montenegro-kotor-budva-durmitor-4n5d-guide", "chile-santiago-atacama-6n8d-guide",
    "guatemala-antigua-atitlan-tikal-5n7d-guide", "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
    "panama-panama-city-san-blas-5n7d-guide", "dominican-republic-punta-cana-santo-domingo-5n7d-guide",
    "greece-crete-rhodes-5n7d-guide", "turkey-antalya-fethiye-4n5d-guide",
    "argentina-buenos-aires-iguazu-6n8d-guide", "brazil-rio-iguazu-5n7d-guide",
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "colombia-bogota-cartagena-5n7d-guide",
}

STRICT = {  # v128~v131 verify는 역링크 == 6 까지 검사
    "greece-athens-delphi-meteora-6n7d-guide", "romania-bucharest-brasov-bran-4n5d-guide",
    "serbia-belgrade-novi-sad-3n4d-guide", "bosnia-sarajevo-mostar-3n4d-guide",
    "montenegro-kotor-budva-durmitor-4n5d-guide", "chile-santiago-atacama-6n8d-guide",
    "guatemala-antigua-atitlan-tikal-5n7d-guide", "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
    "panama-panama-city-san-blas-5n7d-guide", "dominican-republic-punta-cana-santo-domingo-5n7d-guide",
}

DROP = {
    "greece-athens-delphi-meteora-6n7d-guide": ["travel-insurance-guide", "spain-valencia-3n4d-guide"],
    "romania-bucharest-brasov-bran-4n5d-guide": ["poland-krakow-warsaw-auschwitz-3n4d-guide"],
    "serbia-belgrade-novi-sad-3n4d-guide": ["dubrovnik-split-plitvice-croatia-course"],
    "bosnia-sarajevo-mostar-3n4d-guide": ["budapest-3n4d-course-nightview-guide"],
    "montenegro-kotor-budva-durmitor-4n5d-guide": ["dubrovnik-split-plitvice-croatia-course"],
    "chile-santiago-atacama-6n8d-guide": ["travel-insurance-guide"],
    "guatemala-antigua-atitlan-tikal-5n7d-guide": ["peru-lima-cusco-machu-picchu-5n7d-guide"],
    "costa-rica-san-jose-arenal-monteverde-6n8d-guide": ["cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    "panama-panama-city-san-blas-5n7d-guide": ["colombia-bogota-cartagena-5n7d-guide"],
    "dominican-republic-punta-cana-santo-domingo-5n7d-guide": ["cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    "greece-crete-rhodes-5n7d-guide": ["europe-ees-etias-guide"],
    "turkey-antalya-fethiye-4n5d-guide": ["travel-insurance-guide"],
    "argentina-buenos-aires-iguazu-6n8d-guide": ["peru-lima-cusco-machu-picchu-5n7d-guide"],
    "brazil-rio-iguazu-5n7d-guide": ["colombia-bogota-cartagena-5n7d-guide"],
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide": ["kenya-masai-mara-safari-6n8d-guide"],
    "colombia-bogota-cartagena-5n7d-guide": ["brazil-rio-iguazu-5n7d-guide"],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v132pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v132pre")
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
        if src in KEEP6:
            if len(rel) != 6:
                raise SystemExit(f"KEEP6 related length {len(rel)} for {src}: {rel}")
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v132pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v132pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"guides {len(g['guides'])}편 · extra {len(e['guides'])}편")
    for s in (SK, CY, BG, UY, HN):
        x = by[s]
        back = [r for r in x["related"] if s in (by[r].get("related") or [])]
        print(s, "related", len(x["related"]), "back", len(back), "desc", len(x["desc"]),
              "seo", len(x["seoTitle"]), "nav", len(x["navTitle"]))
    # KEEP6 글들의 related 길이·역링크 확인
    for s in sorted(KEEP6):
        x = by[s]
        back = [r for r in x["related"] if s in (by[r].get("related") or [])]
        need = 6 if s in STRICT else 5
        if len(x["related"]) != 6 or len(back) < need:
            raise SystemExit(f"KEEP6 check fail {s}: len {len(x['related'])} back {len(back)} (need {need})")
    print("KEEP6 16편 related 6·역링크 유지 OK (strict 10편 back==6)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
