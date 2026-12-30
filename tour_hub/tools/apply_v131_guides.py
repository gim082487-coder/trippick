#!/usr/bin/env python3
"""v131: 신규 가이드 5편(539→544)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v131_guides.py

주제 선정 근거(기존 539편 슬러그·제목·키워드 전수 대조 — 전용 글 0건, 2026-12-30):
  · 파나마 파나마시티·산블라스 — 전용 글 0건(코스타리카·콜롬비아·도미니카·멕시코 글만)
  · 과테말라 안티구아·아티틀란·티칼 — 전용 글 0건(멕시코·코스타리카·벨리즈 글 없음)
  · 보스니아 사라예보·모스타르 — 전용 글 0건(세르비아·몬테네그로·크로아티아 글만)
  · 루마니아 부쿠레슈티·브라쇼프·브란성 — 전용 글 0건(헝가리·체코·오스트리아·폴란드 글만)
  · 키르기스스탄 비슈케크·이식쿨·카라콜 — 전용 글 0건(카자흐스탄·우즈베키스탄·몽골 글만)
※ 브리프 예시(파나마·부탄·콜롬비아·스리랑카·코르시카·퀘벡) 중 부탄·콜롬비아·스리랑카·퀘벡은 모두 전용 글이 있어,
  전용 글이 없던 파나마·과테말라·보스니아·루마니아·키르기스스탄 5곳으로 확정했다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-30"

PA = "panama-panama-city-san-blas-5n7d-guide"
GT = "guatemala-antigua-atitlan-tikal-5n7d-guide"
BA = "bosnia-sarajevo-mostar-3n4d-guide"
RO = "romania-bucharest-brasov-bran-4n5d-guide"
KG = "kyrgyzstan-bishkek-issyk-kul-karakol-5n7d-guide"

NEW = [
    {
        "slug": PA,
        "category": "미주",
        "navTitle": "파나마 5박7일 — 파나마 운하 17.22달러·산블라스 1박",
        "h1": "파나마 5박7일, <em>파나마 운하</em>와 <em>산블라스</em>",
        "seoTitle": "파나마 5박7일 — 운하 17.22달러·산블라스 1박·2인 약 492만 원 | 트립픽",
        "dek": "운하 갑문과 유네스코 구시가지, 카리브해 산블라스 1박을 5박7일로 도는 코스와 2인 경비입니다.",
        "desc": "파나마 5박7일 정리. 무비자 90일, 미라플로레스 운하 17.22달러, 카스코 비에호 무료, 산블라스 1박 2일 180달러·쿠나 입장료 22달러, 공항 택시 30달러, 왕복 143만 원~, 2인 경비 약 492만 원. 파나마시티·산블라스 코스.",
        "keywords": "파나마 여행, 파나마시티 여행, 파나마 5박7일, 파나마 운하, 미라플로레스 갑문, 카스코 비에호, 파나마 비에호, 비오무세오, 산블라스 여행, 쿠나 얄라, 산블라스 1박, 보카스델토로, 토쿠멘공항, 파나마 메트로, 파나마 무비자, 파나마 환율, 파나마 경비, 파나마 12월 날씨, 파나마시티 호텔",
        "image": f"images/v131/{PA}.jpg",
        "ogImage": "images/og/v131-panama-og.jpg",
        "imageAlt": "해 질 무렵 파나마시티의 고층 빌딩 스카이라인과 태평양",
        "imageCredit": "사진: Dr. Thomas Liptak / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            GT, "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
            "colombia-bogota-cartagena-5n7d-guide",
            "dominican-republic-punta-cana-santo-domingo-5n7d-guide",
            "mexico-city-4n5d-teotihuacan-cdmx-guide", "usa-miami-key-west-4n5d-guide",
        ],
        "ctaTitle": "파나마 항공·숙소",
        "ctaText": "인천→파나마시티는 로스앤젤레스 경유. 날짜를 정한 뒤 항공과 파나마시티 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-30 09:02 고시 · 파나마운하청·토쿠멘공항·파나마 메트로·VisitPanama 2026-12-30 · 1달러 = 1,331.56원",
        "faq": [
            ["파나마는 무비자인가요?",
             "한국 일반여권은 2001년 8월 9일 발효된 사증면제협정으로 관광 목적 무비자 90일입니다. 입국 때 귀국 항공권과 숙소 주소를 요청할 수 있고, 파나마는 미국 달러를 그대로 쓰며 발보아가 1:1로 함께 통용됩니다."],
            ["인천에서 파나마시티까지 어떻게 가나요?",
             "직항이 없습니다. 인천→로스앤젤레스 11시간 10분 뒤 로스앤젤레스→파나마시티 6시간 25분(코파항공)이 비행 17시간 35분으로 가장 짧고, 경유 대기까지 20~24시간입니다. 2026년 12월 기준 왕복 1,438,333원부터 검색됩니다."],
            ["파나마 운하는 언제 가야 배를 보나요?",
             "미라플로레스 갑문은 08:00~18:00(매표 17:00까지), 성인 17.22달러입니다. 배는 오전 9시 전후와 오후 1시 50분~2시 10분 이후에 주로 지나가므로 공식 일일 통과 시간표를 확인하고 08:00 또는 13:40까지 도착하세요."],
            ["산블라스 투어는 얼마인가요?",
             "1일 투어가 110~149달러, 1박 2일이 140~250달러(4륜구동·배·숙소·식사 포함)이고, 외국인 쿠나 얄라 입장료 22달러와 카르티 항구세 2~3달러는 현금으로 따로 냅니다. 픽업은 05:00~05:30이며 검문소에서 여권을 확인합니다."],
            ["12월 파나마 날씨와 복장은요?",
             "파나마시티 12월 평년은 낮 29.2℃·밤 24.6℃, 강수 101mm·비 온 날 17일이고 12월 중순부터 건기가 됩니다. 습도가 높아 반팔에 얇은 겉옷, 소나기용 우산, 산블라스용 보조배터리와 수건을 챙기세요."],
        ],
    },
    {
        "slug": GT,
        "category": "미주",
        "navTitle": "과테말라 5박7일 — 안티구아·아티틀란·티칼 Q150",
        "h1": "과테말라 5박7일, <em>안티구아</em>와 <em>아티틀란·티칼</em>",
        "seoTitle": "과테말라 5박7일 — 안티구아·아티틀란·티칼 Q150·2인 약 534만 원 | 트립픽",
        "dek": "화산 고원도시 안티구아, 아티틀란호 1박, 정글 속 마야 유적 티칼까지 5박7일 코스와 경비입니다.",
        "desc": "과테말라 5박7일 정리. CA-4 무비자 90일·DJRV, 애틀랜타 경유 18시간 15분·왕복 174만 원~, 티칼 Q150·일출 Q100, 안티구아 셔틀 17달러, 아티틀란 보트 Q25, 2인 경비 약 534만 원.",
        "keywords": "과테말라 여행, 안티구아 여행, 아티틀란 호수, 티칼 유적, 과테말라 5박7일, 과테말라시티, 파나하첼, 산 페드로 라 라구나, 플로레스, 파카야 화산, 아카테낭고, CA-4 무비자, DJRV, 티칼 입장료, 티칼 일출, 과테말라 셔틀, 과테말라 환율, 과테말라 12월 날씨, 과테말라 경비, 과테말라 국내선",
        "image": f"images/v131/{GT}.jpg",
        "ogImage": "images/og/v131-guatemala-og.jpg",
        "imageAlt": "정글 위로 솟은 티칼 4호 신전의 유적",
        "imageCredit": "사진: Simon Burchell / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            PA, "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
            "mexico-city-4n5d-teotihuacan-cdmx-guide",
            "colombia-bogota-cartagena-5n7d-guide",
            "dominican-republic-punta-cana-santo-domingo-5n7d-guide",
            "peru-lima-cusco-machu-picchu-5n7d-guide",
        ],
        "ctaTitle": "과테말라 항공·숙소",
        "ctaText": "인천→과테말라시티는 애틀랜타·로스앤젤레스 경유. 날짜를 정한 뒤 항공과 안티구아 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-30 09:02 고시 · 과테말라 이민청(IGM)·문화체육부 매표소·현지 셔틀사 2026-12 · 1달러 = 1,331.56원 · 1케찰 = 174.36원",
        "faq": [
            ["과테말라는 비자가 필요한가요?",
             "한국 일반여권은 CA-4 협정으로 과테말라·온두라스·엘살바도르·니카라과에 무비자 90일이고, 체류 기간은 4개국이 합산됩니다. 출입국 전 sat.gob.gt에서 무료 DJRV 전자신고서를 작성해 QR을 보여 주세요."],
            ["인천에서 과테말라시티까지 어떻게 가나요?",
             "직항이 없습니다. KE35(인천 10:35→애틀랜타 10:05)+델타 DL1953(11:17→과테말라시티 13:50)이 총 18시간 15분이고, 에어프레미아+알래스카는 16시간 39분에 도착합니다. 2026년 12월 왕복 최저 1,738,200원입니다."],
            ["티칼 입장료와 일출은요?",
             "외국인 입장권은 Q150(06:00~18:00)이고 일출(04:00~06:00)은 Q100 추가에 공인 가이드가 필수입니다. 박물관 Q30, 공식 매표소에서 Extranjeros 표를 사고 PDF와 여권을 지참하세요."],
            ["안티구아·아티틀란 이동은요?",
             "공항→안티구아 셔틀 17달러(1시간 30분), 안티구아→파나하첼 18달러(3시간), 파나하첼→공항 32달러입니다. 아티틀란 배는 파나하첼에서 산 페드로·산티아고까지 Q25입니다."],
            ["12월 과테말라 날씨는요?",
             "안티구아 낮 26℃·밤 13℃, 아티틀란 24/15℃, 플로레스·티칼 29/20℃로 건기 시작이라 비가 적습니다. 밤에는 13℃까지 내려가 겉옷이 필요하고 티칼은 모기 기피제를 챙기세요."],
        ],
    },
    {
        "slug": BA,
        "category": "유럽·장거리",
        "navTitle": "보스니아 사라예보·모스타르 3박4일 — 기차 16.90마르카·무비자 90일",
        "h1": "보스니아 사라예보·모스타르 3박4일, <em>바슈차르시야</em>와 <em>스타리 모스트</em>",
        "seoTitle": "사라예보·모스타르 3박4일 — 무비자 90일·기차 16.90마르카 | 트립픽",
        "dek": "오스만 시장과 전쟁의 기억이 겹친 사라예보, 유네스코 다리 도시 모스타르를 3박4일로 도는 코스입니다.",
        "desc": "보스니아 3박4일 정리. 무비자 90일, 이스탄불 경유 16시간 50분·왕복 94만 원~, 사라예보→모스타르 기차 2시간·16.90마르카, 터널 오브 호프 20, 케이블카 30, 사라예보 2박·모스타르 1박, 2인 경비 약 313만 원.",
        "keywords": "보스니아 여행, 사라예보 여행, 모스타르 여행, 사라예보 3박4일, 바슈차르시야, 세빌리 분수, 터널 오브 호프, 전쟁아동박물관, 비예치니차, 트레베비치 케이블카, 스타리 모스트, 모스타르 구 다리, 코스키 메흐메드 파샤 모스크, 사라예보 모스타르 기차, 보스니아 무비자, 보스니아 환율, 보스니아 12월 날씨, 보스니아 경비",
        "image": f"images/v131/{BA}.jpg",
        "ogImage": "images/og/v131-bosnia-og.jpg",
        "imageAlt": "네레트바 강 위로 아치를 그린 모스타르 스타리 모스트",
        "imageCredit": "사진: Berthold Werner / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "serbia-belgrade-novi-sad-3n4d-guide", "montenegro-kotor-budva-durmitor-4n5d-guide",
            "dubrovnik-split-plitvice-croatia-course", "slovenia-ljubljana-bled-postojna-2n3d-guide",
            "budapest-3n4d-course-nightview-guide", "albania-tirana-berat-saranda-ksamil-4n5d-guide",
        ],
        "ctaTitle": "사라예보 항공·숙소",
        "ctaText": "인천→사라예보는 이스탄불·두바이 경유. 날짜를 정한 뒤 항공과 사라예보·모스타르 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-30 09:02 고시 · 보스니아 외무부·ŽFBH·사라예보 공항·GRAS 2026-12 · 1유로 = 1,418.44원 · 1마르카 = 725.24원",
        "faq": [
            ["보스니아는 무비자인가요?",
             "한국 여권은 첫 입국일부터 6개월 중 90일까지 무비자입니다. 귀국 항공권과 숙소 주소를 요청할 수 있고, 호텔이 숙박 등록을 처리합니다."],
            ["인천에서 사라예보까지 비행시간은요?",
             "직항이 없고 터키항공 이스탄불 경유가 16시간 50분(TK21 10:40→IST, TK1025 19:35→사라예보 19:30)으로 가장 빠릅니다. 2026년 12월 왕복 최저 943,220원(에미레이트 두바이 경유), 터키항공 1,164,371원입니다."],
            ["공항에서 시내까지는요?",
             "공항버스가 5마르카·40~45분에 바슈차르시야까지 이어지고, 미터기 택시는 약 31마르카(짐 5마르카/개)입니다. 2026년 3월 요금 인상 뒤에는 미터기 요금만 받아야 합니다."],
            ["사라예보→모스타르는 어떻게 가나요?",
             "기차가 07:15·16:46 출발해 약 2시간, 2등석 16.90마르카(왕복 27.10)입니다. 버스는 36마르카·2시간 42분이고 하루 여러 편입니다."],
            ["모스타르 다리 다이버와 입장료는요?",
             "스타리 모스트는 무료이고 코스키 메흐메드 파샤 모스크 12마르카, 구 다리 박물관 10마르카입니다. 다이버 점프는 5~10월에 주로 하며 겨울에는 드뭅니다."],
        ],
    },
    {
        "slug": RO,
        "category": "유럽·장거리",
        "navTitle": "루마니아 부쿠레슈티·브라쇼프·브란성 4박5일 — 왕복 75만 원·브란 100레우",
        "h1": "루마니아 <em>부쿠레슈티</em>·<em>브라쇼프</em>·브란성 4박5일",
        "seoTitle": "루마니아 4박5일 — 브란성 100레우·브라쇼프 기차 2시간 10분 | 트립픽",
        "dek": "의회궁과 테르메 온천의 부쿠레슈티, 중세 도시 브라쇼프와 브란성·펠레슈성을 4박5일로 도는 코스입니다.",
        "desc": "루마니아 4박5일 정리. 셴겐 무비자 90일, 뮌헨 경유 18시간 30분·왕복 75만 원~, 의회궁 85레우, 브란성 100레우, 흑색교회 30레우, 테르메 71레우, 부쿠레슈티 2박·브라쇼프 2박, 2인 경비 약 258만 원.",
        "keywords": "루마니아 여행, 부쿠레슈티 여행, 브라쇼프 여행, 브란성, 드라큘라 성, 펠레슈성, 시나이아, 흑색교회, 탐파 케이블카, 의회궁, 테르메 부쿠레슈티, 부쿠레슈티 브라쇼프 기차, 루마니아 무비자, 셴겐, 루마니아 환율, 루마니아 12월 날씨, 루마니아 경비",
        "image": f"images/v131/{RO}.jpg",
        "ogImage": "images/og/v131-romania-og.jpg",
        "imageAlt": "숲과 언덕 위 바위산에 올라앉은 브란성",
        "imageCredit": "사진: Asurnipal / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "budapest-3n4d-course-nightview-guide", "prague-3n4d-course-budget-guide",
            "vienna-3n4d-course-budget-guide", "poland-krakow-warsaw-auschwitz-3n4d-guide",
            "serbia-belgrade-novi-sad-3n4d-guide", "montenegro-kotor-budva-durmitor-4n5d-guide",
        ],
        "ctaTitle": "루마니아 항공·숙소",
        "ctaText": "인천→부쿠레슈티는 뮌헨·이스탄불 경유. 날짜를 정한 뒤 항공과 부쿠레슈티·브라쇼프 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-30 09:02 고시 · 루마니아 외무부·CFR·STB·bran-castle.com·peles.ro 2026-12 · 1유로 = 1,418.44원 · 1레우 = 265.18원",
        "faq": [
            ["루마니아는 비자인가요?",
             "한국 여권은 셴겐 무비자 90일(180일 중)이고 루마니아는 2025년 1월 셴겐에 전면 가입했습니다. 2026년 4월 10일부터 EES가 시행돼 첫 입국 때 지문·얼굴을 등록하고 ETIAS는 아직 시행 전입니다."],
            ["브란성과 펠레슈성 입장료·휴관은요?",
             "둘 다 성인 100레우입니다. 브란성은 연중 열고 월요일만 12:00 개장, 펠레슈성은 월·화 휴관에 12월 25~26일·1월 1~2일도 닫습니다. 펠레슈 표는 bilete.peles.ro에서 시간 지정으로만 삽니다."],
            ["부쿠레슈티→브라쇼프 기차는요?",
             "하루 51~52편이 다니고 IC 535가 07:18→09:28(2시간 10분·83.50레우)로 가장 빠릅니다. IR은 68.50~73레우, R은 39.50레우부터입니다."],
            ["공항에서 시내까지 요금은요?",
             "공항 기차가 6.50레우·25분에 북역까지 가고 40분 간격·24시간입니다. 버스 100번은 3레우·90분 유효에 피아차 우니리까지 30~42분입니다."],
            ["12월 루마니아 날씨는요?",
             "부쿠레슈티 4/-3℃, 브라쇼프 3/-4℃이고 해가 오후 4시 40분 무렵에 집니다. 패딩·장갑·방수 신발을 챙기고 테르메 온천(3시간 71~88레우)을 저녁에 넣으면 좋습니다."],
        ],
    },
    {
        "slug": KG,
        "category": "일정·경비",
        "navTitle": "키르기스스탄 5박7일 — 알라-아르차 250솜·이식쿨·카라콜 스키",
        "h1": "키르기스스탄 5박7일, <em>비슈케크</em>와 <em>이식쿨·카라콜</em>",
        "seoTitle": "키르기스스탄 5박7일 — 무비자 30일·알라-아르차 250솜·스키 1,800솜 | 트립픽",
        "dek": "천산 산맥의 알라-아르차와 이식쿨호, 스키 타운 카라콜을 5박7일로 도는 코스와 2인 경비입니다.",
        "desc": "키르기스스탄 5박7일 정리. 무비자 30일, 알마티 경유 6시간 40분·왕복 65만 원~, 공항 택시 800솜, 알라-아르차 250솜, 부라나 220솜, 카라콜 스키 1,800솜, 비슈케크 3박·카라콜 2박, 2인 경비 약 209만 원.",
        "keywords": "키르기스스탄 여행, 비슈케크 여행, 비슈케크 5박7일, 알라-아르차, 이식쿨호, 카라콜, 카라콜 스키장, 부라나 탑, 오시 바자르, 던간 모스크, 프르제발스키, 마나스 공항, 알마티 경유, 중앙아시아 여행, 키르기스스탄 무비자, 키르기스스탄 환율, 키르기스스탄 12월 날씨, 키르기스스탄 경비",
        "image": f"images/v131/{KG}.jpg",
        "ogImage": "images/og/v131-kyrgyzstan-og.jpg",
        "imageAlt": "천산 산맥 아래 펼쳐진 이식쿨호의 푸른 물",
        "imageCredit": "사진: Bgag / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "almaty-kazakhstan-3n4d-guide", "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide",
            "mongolia-ulaanbaatar-terelj-gobi-4n5d-course", "georgia-tbilisi-kazbegi-4n5d-guide",
            "armenia-yerevan-3n4d-guide", "azerbaijan-baku-3n4d-guide",
        ],
        "ctaTitle": "키르기스스탄 항공·숙소",
        "ctaText": "인천→비슈케크는 알마티·타슈켄트 경유. 날짜를 정한 뒤 항공과 비슈케크·카라콜 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-30 09:02 고시 · 키르기스스탄 전자비자 포털·마나스공항·알라-아르차 공원·카라콜 스키장 2026-12 · 1달러 = 1,331.56원 · 1솜 = 15.22원",
        "faq": [
            ["키르기스스탄은 무비자인가요?",
             "한국 여권은 60일 중 30일까지 무비자입니다(2025-12-31 시행). 30일 이하는 등록이 필요 없고, 30일을 넘으면 입국 5일 안에 등록해야 합니다."],
            ["인천에서 비슈케크까지 비행시간은요?",
             "겨울에는 직항이 없습니다. 에어아스타나 알마티 경유가 인천→알마티 6시간 40분+알마티→비슈케크 55분으로 가장 빠르고, 타슈켄트 경유도 있습니다. 2026년 12월 왕복 최저 651,800원입니다."],
            ["공항에서 시내까지는요?",
             "공식 공항택시가 중심가까지 800솜·약 30분 고정가입니다. 급행버스 153번은 122솜(현금 140솜)이고 얀덱스 고는 500~1,000솜입니다."],
            ["알라-아르차와 부라나 요금은요?",
             "알라-아르차 국립공원 입장이 250솜, 케이블카 왕복 600솜, 1번 버스 50~60솜입니다. 부라나 탑은 220솜(현금만)이고 마르슈루트카 353+212번으로 150솜에 갑니다."],
            ["카라콜 스키장 비용은요?",
             "2026/27 성인 일일 패스는 주중 1,800솜, 금~월 2,000솜, 성수기(12/26~1/12) 2,300솜이고 렌탈 900~1,500솜·전자 카드 300솜이 별도입니다."],
        ],
    },
]

EXTRA = {
    PA: {
        "hub": None, "regions": ["long"], "tags": ["일정", "자연", "경비"], "stayRegions": [],
        "takeaway": "무비자 90일, 미라플로레스 갑문 17.22달러(배 오전 9시·오후 2시), 파나마 비에호 17달러, 비오무세오 20달러, 산블라스 1박 2일 180달러·쿠나 입장료 22달러, 공항 택시 30달러. 2인 5박7일 약 492만 원.",
        "facts": [["미라플로레스 갑문", "17.22달러 · 22,929원"], ["산블라스 1박", "180달러~ · 239,680원"], ["2인 경비", "약 492만 원 · 항공 포함"]],
    },
    GT: {
        "hub": None, "regions": ["long"], "tags": ["일정", "고대유적", "자연"], "stayRegions": [],
        "takeaway": "CA-4 무비자 90일·DJRV, 애틀랜타 경유 18시간 15분·왕복 1,738,200원, 티칼 Q150·일출 Q100, 안티구아 셔틀 17달러, 아티틀란 보트 Q25, 파카야 투어 25달러. 2인 5박7일 약 534만 원.",
        "facts": [["티칼 입장", "Q150 · 26,154원"], ["파카야 투어", "25달러 · 33,289원"], ["2인 경비", "약 534만 원 · 항공 포함"]],
    },
    BA: {
        "hub": None, "regions": ["eu"], "tags": ["일정", "고대도시", "경비"], "stayRegions": [],
        "takeaway": "무비자 90일, 이스탄불 경유 16시간 50분·왕복 943,220원~, 공항버스 5마르카, 사라예보→모스타르 기차 2시간·16.90마르카, 터널 오브 호프 20·전쟁아동박물관 15·케이블카 30마르카. 2인 3박4일 약 313만 원.",
        "facts": [["터널 오브 호프", "20마르카 · 14,505원"], ["모스타르 기차", "16.90마르카 · 12,256원"], ["2인 경비", "약 313만 원 · 항공 포함"]],
    },
    RO: {
        "hub": None, "regions": ["eu"], "tags": ["일정", "고대도시", "경비"], "stayRegions": [],
        "takeaway": "셴겐 무비자 90일, 뮌헨 경유 18시간 30분·왕복 756,414원, 부쿠레슈티→브라쇼프 기차 2시간 10분·83.50레우, 의회궁 85·브란성 100·흑색교회 30레우, 테르메 71레우. 2인 4박5일 약 258만 원.",
        "facts": [["브란성", "100레우 · 26,518원"], ["브라쇼프 기차", "83.50레우 · 22,142원"], ["2인 경비", "약 258만 원 · 항공 포함"]],
    },
    KG: {
        "hub": None, "regions": ["etc"], "tags": ["일정", "자연", "스키"], "stayRegions": [],
        "takeaway": "무비자 30일(60일 중), 알마티 경유 6시간 40분+55분·왕복 651,800원, 공항 택시 800솜, 알라-아르차 250솜·케이블카 600솜, 부라나 220솜, 카라콜 스키 주중 1,800솜. 2인 5박7일 약 209만 원.",
        "facts": [["알라-아르차", "250솜 · 3,806원"], ["카라콜 스키", "1,800솜 · 27,403원"], ["2인 경비", "약 209만 원 · 항공 포함"]],
    },
}

BACK = {
    # 파나마
    "costa-rica-san-jose-arenal-monteverde-6n8d-guide": [PA],
    "colombia-bogota-cartagena-5n7d-guide": [PA],
    "dominican-republic-punta-cana-santo-domingo-5n7d-guide": [PA],
    "mexico-city-4n5d-teotihuacan-cdmx-guide": [PA],
    "usa-miami-key-west-4n5d-guide": [PA],
    # 과테말라
    "costa-rica-san-jose-arenal-monteverde-6n8d-guide": [GT, PA],
    "mexico-city-4n5d-teotihuacan-cdmx-guide": [GT, PA],
    "colombia-bogota-cartagena-5n7d-guide": [GT, PA],
    "dominican-republic-punta-cana-santo-domingo-5n7d-guide": [GT, PA],
    "peru-lima-cusco-machu-picchu-5n7d-guide": [GT],
    # 보스니아
    "serbia-belgrade-novi-sad-3n4d-guide": [BA, RO],
    "montenegro-kotor-budva-durmitor-4n5d-guide": [BA, RO],
    "dubrovnik-split-plitvice-croatia-course": [BA, RO],
    "slovenia-ljubljana-bled-postojna-2n3d-guide": [BA],
    "budapest-3n4d-course-nightview-guide": [BA, RO],
    "albania-tirana-berat-saranda-ksamil-4n5d-guide": [BA],
    # 루마니아
    "prague-3n4d-course-budget-guide": [RO],
    "vienna-3n4d-course-budget-guide": [RO],
    "poland-krakow-warsaw-auschwitz-3n4d-guide": [RO],
    # 키르기스스탄
    "almaty-kazakhstan-3n4d-guide": [KG],
    "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide": [KG],
    "mongolia-ulaanbaatar-terelj-gobi-4n5d-course": [KG],
    "georgia-tbilisi-kazbegi-4n5d-guide": [KG],
    "armenia-yerevan-3n4d-guide": [KG],
    "azerbaijan-baku-3n4d-guide": [KG],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v131pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v131pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if len(item["desc"]) > 155:
            raise SystemExit(f"desc too long {item['slug']}: {len(item['desc'])}")
        if len(item["desc"]) < 120:
            raise SystemExit(f"desc too short {item['slug']}: {len(item['desc'])}")
        if len(item["seoTitle"]) > 70:
            raise SystemExit(f"seoTitle too long {item['slug']}: {len(item['seoTitle'])}")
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
        prev_len = len(rel)
        for dst in dsts:
            if dst in rel:
                rel.remove(dst)
            rel.insert(0, dst)
        if prev_len <= 6 and len(rel) > 6:
            x["related"] = rel[:6]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v131pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v131pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"guides {len(g['guides'])}편 · extra {len(e['guides'])}편")
    for s in (PA, GT, BA, RO, KG):
        x = by[s]
        back = [r for r in x["related"] if s in (by[r].get("related") or [])]
        print(s, "related", len(x["related"]), "back", len(back), "desc", len(x["desc"]),
              "seo", len(x["seoTitle"]), "nav", len(x["navTitle"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
