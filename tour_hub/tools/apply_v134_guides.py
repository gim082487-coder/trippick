#!/usr/bin/env python3
"""v134: 신규 가이드 5편(554→559)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v134_guides.py

주제 선정 근거(기존 554편 슬러그·제목·키워드 전수 대조 — 전용 글 0건, 2027-01-02):
  · 룩셈부르크 룩셈부르크시·비안덴·뮐러탈 — 전용 글 0건(벨기에·프랑스·독일 글만)
  · 몰도바 키시너우·오르헤이울 베키·크리코바 — 전용 글 0건(루마니아·불가리아 글만)
  · 브루나이 반다르스리브가완·울루 템부롱 — 전용 글 0건(말레이시아·싱가포르 글만)
  · 보츠와나 마운 오카방고·초베 카사네 — 전용 글 0건(케냐·탄자니아·남아공·나미비아 글만)
  · 니카라과 그라나다·레온·오메테페 — 전용 글 0건(과테말라·온두라스·코스타리카·파나마 글만)
※ 외교부 여행경보 3·4단계·여행금지 나라(에티오피아·베네수엘라·미얀마·수단 등)는 제외했고,
  선택한 5곳은 모두 2단계 이하(룩셈부르크·몰도바·브루나이 없음, 보츠와나 1단계, 니카라과 2단계)다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2027-01-02"

LU = "luxembourg-city-vianden-mullerthal-3n4d-guide"
MD = "moldova-chisinau-orheiul-vechi-cricova-3n4d-guide"
BN = "brunei-bandar-seri-begawan-ulu-temburong-3n4d-guide"
BW = "botswana-maun-okavango-chobe-kasane-4n5d-guide"
NI = "nicaragua-granada-leon-ometepe-4n5d-guide"

NEW = [
    {
        "slug": LU,
        "category": "유럽·장거리",
        "navTitle": "룩셈부르크 3박4일 — 복 카제마트 11유로·비안덴 성·전국 교통 무료",
        "h1": "룩셈부르크 3박4일, <em>룩셈부르크시</em>와 <em>비안덴 성</em>",
        "seoTitle": "룩셈부르크 3박4일 — 복 카제마트 11유로·교통 무료·왕복 95만 원~ | 트립픽",
        "dek": "구시가지와 복 카제마트, 북쪽 비안덴 성과 뮐러탈을 3박4일로 도는 코스와 2인 경비입니다. 전국 버스·트램·기차 2등석이 무료입니다.",
        "desc": "룩셈부르크 3박4일 정리. 셴겐 무비자 90일·EES, 프랑크푸르트 1회 경유 17시간 05분·왕복 956,330원~, 복 카제마트 11유로, 비안덴 성 13유로, 뮤담 10유로, 전국 대중교통 무료, 2인 약 344만 원.",
        "keywords": "룩셈부르크 여행, 룩셈부르크 3박4일, 룩셈부르크시, 비안덴 성, 뮐러탈, 복 카제마트, 코르니슈, 그룬트, 뮤담, 룩셈부르크 무료 교통, 룩셈부르크 트램, 에히터나흐, 셴겐 무비자, EES, 룩셈부르크 환율, 룩셈부르크 1월 날씨, 룩셈부르크 경비",
        "image": f"images/v134/{LU}.jpg",
        "ogImage": "images/og/v134-luxembourg-og.jpg",
        "imageAlt": "비안덴 성과 우르 계곡",
        "imageCredit": "사진: Flocci Nivis / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "belgium-brussels-bruges-ghent-2n3d-guide", "amsterdam-canal-cruise-anne-frank-vangogh-guide",
            "strasbourg-colmar-alsace-2n3d-guide", "berlin-3n4d-guide",
            "paris-4n5d-budget", "hallstatt-salzkammergut-daytrip-guide",
        ],
        "ctaTitle": "룩셈부르크 항공·숙소",
        "ctaText": "인천→룩셈부르크는 프랑크푸르트·아부다비 1회 경유. 날짜를 정한 뒤 항공과 중앙역·구시가지 숙소를 함께 비교하세요.",
        "fxNote": "2027년 1월 2일 09:02 고시 · Luxtram·Mobiliteit.lu·각 박물관 2026-12 · 1유로 = 1,406.47원",
        "faq": [
            ["룩셈부르크는 무비자인가요?",
             "한국 일반여권은 셴겐 지역 180일 중 90일 무비자입니다. EES(입국 지문·얼굴 등록)가 2025년 10월부터 시행 중이고 ETIAS는 2026년 12월 기준 아직 시행 전입니다. 여권은 입국일 기준 6개월 이상 유효해야 하고 귀국 항공권·숙소 주소를 확인할 수 있습니다."],
            ["인천에서 룩셈부르크까지 비행시간과 최저가는요?",
             "직항은 없고 루프트한자 프랑크푸르트 경유 17시간 05분(12:55→22:00)이 가장 빠르며, 1회 경유 최단 평균은 16시간 56분입니다. 에티하드 아부다비 경유는 21시간 20분·귀국 17시간 05분이고, 2027년 1월 21~25일 왕복 956,330원이 최저로 잡혔습니다(에티하드 공식 1,043,300원·KAYAK 보통 806,728~1,418,712원)."],
            ["공항에서 시내로 어떻게 가나요? 교통비는요?",
             "핀델 공항에서 트램 1호선이 시내·중앙역까지 25분 안팎으로 다니며(2025년 3월 연장), 첫 트램 05:03·마지막 00:06, 낮에는 8분 간격입니다. 16번·29번 버스도 10~15분 간격으로 다닙니다. 룩셈부르크는 전국 버스·트램·기차 2등석이 무료이고, 1등석(2시간 3유로·1일 6유로)과 국경을 넘는 RegioZone(3·5유로)만 유료입니다."],
            ["복 카제마트와 비안덴 성 입장료·운영 시간은요?",
             "복 카제마트는 성인 11유로(학생·60세 이상 9유로, 4~12세 5.50유로)이고 겨울(1월 2일~3월 27일)에는 10:45~14:45만 입장합니다. 1월 2일은 연말 특별 운영(12/26~1/3 09:45~17:00)입니다. 비안덴 성은 성인 13유로, 겨울 매일 10:00~16:00(마지막 입장 15:30)이고 뮤담은 10유로·수요일 18~21시 무료입니다."],
            ["1월 날씨와 2인 경비는요?",
             "1월은 평균 최고 4℃·최저 −1℃, 강수 69mm·비 오는 날 12일, 일조 3.6시간으로 가장 추운 달입니다. 2인 3박4일 경비는 항공 포함 약 344만 원(1인 약 172만 원)이고, 항공을 빼면 2인 현지 경비가 약 153만 원입니다."],
        ],
    },
    {
        "slug": MD,
        "category": "유럽·장거리",
        "navTitle": "몰도바 3박4일 — 크리코바 400레우·오르헤이울 베키·무비자 90일",
        "h1": "몰도바 3박4일, <em>키시너우</em>와 <em>오르헤이울 베키·크리코바</em>",
        "seoTitle": "몰도바 3박4일 — 크리코바 400레우·오르헤이울 베키·왕복 92만 원~ | 트립픽",
        "dek": "키시너우 중심부와 오르헤이울 베키 동굴 수도원, 지하 와인 도시 크리코바·밀레슈티 미치를 3박4일로 도는 코스와 2인 경비입니다.",
        "desc": "몰도바 3박4일 정리. 무비자 90일(셴겐 아님), 터키항공 이스탄불 경유 17시간 05분·왕복 1,139,100원~, 크리코바 400레우~, 밀레슈티 미치 350레우~, 공항버스 30번 6레우, 2인 약 317만 원.",
        "keywords": "몰도바 여행, 키시너우 여행, 몰도바 3박4일, 오르헤이울 베키, 크리코바 와인, 밀레슈티 미치, 키시너우 공항, 공항버스 30번, 스테판 첼 마레, 개선문, 부투체니, 몰도바 무비자, 몰도바 환율, 몰도바 1월 날씨, 몰도바 경비, 몰도바 와인",
        "image": f"images/v134/{MD}.jpg",
        "ogImage": "images/og/v134-moldova-og.jpg",
        "imageAlt": "오르헤이울 베키의 라우트 강 절벽과 동굴 수도원",
        "imageCredit": "사진: Julian Nyča / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "budapest-3n4d-course-nightview-guide", "prague-3n4d-course-budget-guide",
            "vienna-3n4d-course-budget-guide", "poland-krakow-warsaw-auschwitz-3n4d-guide",
            "slovenia-ljubljana-bled-postojna-2n3d-guide", "georgia-tbilisi-kazbegi-4n5d-guide",
        ],
        "ctaTitle": "몰도바 항공·숙소",
        "ctaText": "인천→키시너우는 이스탄불·프랑크푸르트 경유. 날짜를 정한 뒤 항공과 키시너우 중심가 숙소를 함께 비교하세요.",
        "fxNote": "2027년 1월 2일 09:02 고시 · 크리코바·밀레슈티 미치·키시너우 공항 2026-08~12 · 1유로 = 1,406.47원 · 1레우 ≈ 70.9원",
        "faq": [
            ["몰도바는 무비자인가요?",
             "한국 일반여권은 180일 중 90일 무비자입니다. 몰도바는 셴겐 지역이 아니라 다른 유럽 체류일과 따로 계산되는 것이 장점입니다. 여권은 출국일 기준 6개월 이상 유효해야 하고 귀국 항공권·숙소 주소를 확인할 수 있습니다."],
            ["인천에서 키시너우까지 어떻게 가나요?",
             "직항은 없습니다. 터키항공 이스탄불 1회 경유가 가는 편 17시간 05분(10:40→20:45)으로 가장 빠르고 왕복 1,139,100원부터입니다. 트립닷컴 기준 왕복 최저는 루프트한자 2회 경유 920,200원(1/21~28), KAYAK 최저 798,028원(루프트한자 1/27~2/1)입니다."],
            ["공항에서 시내로 어떻게 가나요?",
             "키시너우 공항에서 버스 30번(또는 165번)이 시내까지 30~40분이고 요금은 6레우(약 425원)이며 06:00~23:00에 1시간에 2~3편 다닙니다. 짐이 있거나 밤에는 Yango·Bolt 앱 택시가 100~200레우(15~25분)로 저렴합니다."],
            ["크리코바·밀레슈티 미치·오르헤이울 베키 요금은요?",
             "크리코바는 기본 투어가 400레우(약 28,400원)부터, 시음 상품은 700~3,100레우입니다. 밀레슈티 미치는 기본 350레우, 와인 3종 시음 800레우, 식사 포함 1,200~2,200레우입니다. 둘 다 사전 예약 필수입니다. 오르헤이울 베키 동굴 수도원은 무료(기부제), 부투체니 방문자 센터는 15~20레우입니다."],
            ["1월 날씨와 2인 경비는요?",
             "키시너우 1월은 평균 −1℃(평균 최고 2.4℃·최저 −4.8℃), 강수 35mm·6일, 일조 2.4시간입니다. 한파 시 −15℃ 아래로 내려갈 수 있습니다. 2인 3박4일 경비는 항공 포함 약 317만 원(1인 약 158만 원)이고 항공 제외 현지 경비는 약 89만 원입니다."],
        ],
    },
    {
        "slug": BN,
        "category": "동남아",
        "navTitle": "브루나이 3박4일 — 인천 직항 5시간 20분·울루 템부롱·왕실 박물관 B$5",
        "h1": "브루나이 3박4일, <em>반다르스리브가완</em>과 <em>울루 템부롱</em>",
        "seoTitle": "브루나이 3박4일 — 인천 직항 5시간 20분·울루 템부롱·무비자 30일 | 트립픽",
        "dek": "황금 돔 사원과 캄퐁 아예르 수상마을, 울루 템부롱 국립공원 캐노피를 3박4일로 도는 코스와 2인 경비입니다.",
        "desc": "브루나이 3박4일 정리. 무비자 30일·E-Arrival Card, 로열브루나이 직항 5시간 20분·1월 왕복 745,800원~, 오마르 알리 사이푸딘 사원 무료, 왕실 레갈리아 박물관 B$5, 울루 템부롱 투어 B$80~120, 2인 약 241만 원.",
        "keywords": "브루나이 여행, 반다르스리브가완, 브루나이 3박4일, 오마르 알리 사이푸딘 사원, 캄퐁 아예르, 울루 템부롱 국립공원, 왕실 레갈리아 박물관, 자메 아스르 모스크, 가동 야시장, 나시 카톡, 로열브루나이, 브루나이 무비자, 브루나이 환율, 브루나이 1월 날씨, 브루나이 경비",
        "image": f"images/v134/{BN}.jpg",
        "ogImage": "images/og/v134-brunei-og.jpg",
        "imageAlt": "반다르스리브가완의 오마르 알리 사이푸딘 사원과 석호",
        "imageCredit": "사진: Bernard Spragg. NZ / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "malaysia-kuala-lumpur-2n3d-guide", "kota-kinabalu-3n4d-course",
            "malaysia-penang-ipoh-langkawi-course", "singapore-3n4d-course-budget",
            "singapore-johor-bahru-1n2d-guide", "bali-ubud-seminyak-3n4d-course",
        ],
        "ctaTitle": "브루나이 항공·숙소",
        "ctaText": "인천→반다르스리브가완은 로열브루나이 직항 주 3회. 날짜를 정한 뒤 항공과 수도 중심부 숙소를 함께 비교하세요.",
        "fxNote": "2027년 1월 2일 09:02 고시 · 브루나이 관광청·박물관 2026-12 · 1B$ = 1,020.41원(SGD 1:1 고정)",
        "faq": [
            ["브루나이는 무비자인가요?",
             "한국 일반여권은 30일 무비자입니다. 모든 입국자가 출발 전에 전자입국카드(E-Arrival Card)를 온라인으로 무료 작성해야 하고, 여권은 입국일 기준 6개월 이상 유효해야 하며 귀국 항공권과 숙소 주소를 준비하세요."],
            ["인천에서 브루나이 직항과 항공권 가격은요?",
             "로열브루나이항공이 주 3회 직항을 운항하며 비행시간은 5시간 20~35분입니다. 2027년 1월 왕복 최저는 공식 사이트 기준 745,800원(1/19~30)이고, 5월 541,400원·3월 663,600원보다 비쌉니다. KAYAK 최저는 517,893원(4월)이고 마닐라 경유 519,225원부터입니다."],
            ["공항에서 시내까지, 시내 교통은요?",
             "버스가 B$1(06:00~20:00)이고 택시는 미터제 시작 B$3.50에 250m 또는 15초마다 B$0.20씩 오르며 공항 할증 B$3, 18:00~06:00 50% 할증이 붙습니다. 그랩·우버가 없어 현지 앱 DART를 쓰고, 캄퐁 아예르 수상택시는 B$1~5입니다."],
            ["울루 템부롱 국립공원 비용과 준비물은요?",
             "허가 여행사의 당일투어가 1인 B$80~120이고 현장 접수는 불가능해 미리 예약해야 합니다. 숲 바닥에서 약 50m 높이의 캐노피 산책로가 핵심이고, 롱보트 이동이 있어 운동화·물·방충제·우비·여벌 옷을 챙기세요."],
            ["1월 날씨와 2인 경비는요?",
             "1월 평균 27.1℃·낮 약 31℃인 우기로 강수량 337mm(12월 398mm)입니다. 짧고 강한 소나기가 잦아 오전에 야외 일정을 몰고 오후엔 실내로 이동하세요. 2인 3박4일 경비는 항공 포함 약 241만 원(1인 약 120만 원)입니다."],
        ],
    },
    {
        "slug": BW,
        "category": "유럽·장거리",
        "navTitle": "보츠와나 4박5일 — 초베 P270·오카방고 모코로·무비자 90일",
        "h1": "보츠와나 4박5일, <em>마운 오카방고</em>와 <em>초베 카사네</em>",
        "seoTitle": "보츠와나 4박5일 — 초베 게임드라이브 475풀라·오카방고·왕복 258만 원 | 트립픽",
        "dek": "마운의 오카방고 델타 모코로와 카사네의 초베 국립공원 게임드라이브·선셋크루즈를 4박5일로 도는 코스와 2인 경비입니다.",
        "desc": "보츠와나 4박5일 정리. 무비자 90일·여행경보 1단계, 아디스아바바 경유 19시간 25분·왕복 2,577,800원~, 초베·모레미 P270/일, 게임드라이브·크루즈 BWP 475~498, 모코로, 2인 약 645만 원.",
        "keywords": "보츠와나 여행, 보츠와나 4박5일, 마운, 카사네, 오카방고 델타, 초베 국립공원, 모코로, 모레미, 사파리, 빅토리아 폴스, 에어 보츠와나, 초베 공원 요금, 보츠와나 무비자, 보츠와나 환율, 보츠와나 1월 날씨, 보츠와나 경비, 말라리아",
        "image": f"images/v134/{BW}.jpg",
        "ogImage": "images/og/v134-botswana-og.jpg",
        "imageAlt": "초베 국립공원의 코끼리 가족",
        "imageCredit": "사진: Diego Delso / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-waterproof-sinji"],
        "related": [
            "morocco-marrakech-fes-sahara-6n8d-guide", "egypt-cairo-luxor-tour-guide",
            "dubai-stopover-3n4d-guide", "abu-dhabi-1n2d-daytrip-louvre-guide",
            "india-golden-triangle-delhi-agra-jaipur-5n7d-guide", "jordan-amman-petra-wadi-rum-5n7d-guide",
        ],
        "ctaTitle": "보츠와나 항공·숙소",
        "ctaText": "인천→마운은 아디스아바바 경유. 날짜를 정한 뒤 항공과 마운·카사네 숙소를 함께 비교하세요.",
        "fxNote": "2027년 1월 2일 09:02 고시 · DWNP 요금표·현지 운영사 2026-07~12 · 1달러 = 1,329.79원 · 1풀라 ≈ 93.48원",
        "faq": [
            ["보츠와나는 무비자인가요?",
             "한국 일반여권은 무비자 90일(달력연도당 90일)입니다. 여권은 입국일 기준 6개월 이상 유효하고 빈 사증란 2~3쪽이 있어야 합니다. 황열 위험국을 경유하면 예방접종 증명을 요구할 수 있고, 외교부 여행경보는 1단계(여행유의)입니다."],
            ["인천에서 마운·카사네까지 어떻게 가나요?",
             "직항은 없고 에티오피아항공 아디스아바바 1회 경유가 가는 편 19시간 25분(00:10→12:35), 오는 편 19시간 25분이며 왕복 2,577,800원(1월 6~10일)부터입니다. 가보로네는 왕복 1,575,800원, 에미레이트+보츠와나항공 1,131,700원부터입니다. 마운–카사네는 에어 보츠와나 국내선이 약 45분(주 4회)입니다."],
            ["공원 입장료는 얼마인가요?",
             "초베·모레미 게임 리저브는 외국인 성인 1인 1일 P270(약 25,240원)이고, 보츠와나 현지 투어사 동반 시 P190입니다. 차량 요금은 별도입니다. 마카디카디·넥사이팬·중앙 칼라하리는 P190, 카마 코뿔소 보호구역은 P117입니다."],
            ["초베·오카방고 투어 요금은요?",
             "초베 3시간 게임드라이브와 3시간 선셋크루즈가 각각 1인 BWP 475~498이고 공원 입장료·차량료는 보통 별도입니다. 모코로·보트 투어는 BWP 300~600대, 델타 플라이인 캠프는 1인 1박 US$676~2,300, 모코로 2박 2일 패키지는 US$625입니다."],
            ["1월 날씨와 2인 경비는요?",
             "1월은 우기로 마운 낮 32℃·밤 21℃·강수 96.5mm(약 14일), 카사네 낮 34℃·밤 21℃·38.5mm입니다. 오후 소나기가 잦고 비포장 도로가 질척거립니다. 2인 4박5일 경비는 항공 포함 약 645만 원(1인 약 323만 원)입니다."],
        ],
    },
    {
        "slug": NI,
        "category": "미주",
        "navTitle": "니카라과 4박5일 — 레온 대성당 4달러·오메테페·CA-4 무비자 90일",
        "h1": "니카라과 4박5일, <em>그라나다</em>와 <em>레온·오메테페</em>",
        "seoTitle": "니카라과 4박5일 — 레온 대성당 지붕 4달러·오메테페·왕복 218만 원~ | 트립픽",
        "dek": "식민도시 그라나다와 레온 대성당 지붕, 화산섬 오메테페를 4박5일로 도는 코스와 2인 경비입니다.",
        "desc": "니카라과 4박5일 정리. CA-4 무비자 90일·관광세 10달러, 멕시코시티 경유 38시간 50분·왕복 최저 2,177,769원, 레온 대성당 지붕 4달러, 메르세드 종탑 70~100코르도바, 마사야 화산 10달러, 2인 약 540만 원.",
        "keywords": "니카라과 여행, 그라나다 여행, 레온 여행, 오메테페, 니카라과 4박5일, 마사야 화산, 이슬레타스, 레온 대성당, 메르세드 종탑, 오호 데 아구아, 엘 세이보, 콘셉시온 화산, CA-4 무비자, 니카라과 환율, 니카라과 1월 날씨, 니카라과 경비",
        "image": f"images/v134/{NI}.jpg",
        "ogImage": "images/og/v134-nicaragua-og.jpg",
        "imageAlt": "니카라과호와 오메테페의 콘셉시온 화산",
        "imageCredit": "사진: Milei.vencel / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "cancun-all-inclusive-isla-mujeres-5n7d-guide", "peru-lima-cusco-machu-picchu-5n7d-guide",
            "new-york-4n5d-course-budget", "usa-sanfrancisco-yosemite-monterey-course",
            "la-las-vegas-grand-canyon-course", "us-esta-application-guide",
        ],
        "ctaTitle": "니카라과 항공·숙소",
        "ctaText": "인천→마나과는 멕시코시티·미국 경유. 날짜를 정한 뒤 항공과 그라나다·레온·오메테페 숙소를 함께 비교하세요.",
        "fxNote": "2027년 1월 2일 09:02 고시 · KAYAK·트립닷컴 2027-01-01 · 현지 안내 2026-09~12 · 1달러 = 1,329.79원 · 1달러 = 36.79코르도바",
        "faq": [
            ["니카라과는 무비자인가요?",
             "한국 일반여권은 CA-4 협정으로 과테말라·온두라스·엘살바도르·니카라과에 무비자 90일이며 4개국이 합산됩니다. 입국 시 관광세 US$10을 현금으로 내고 세관신고서를 작성합니다. 여권은 입국일 기준 6개월 이상 유효해야 하고 외교부 여행경보는 2단계(여행자제)입니다."],
            ["인천에서 마나과까지 비행시간은요?",
             "직항은 없습니다. 아에로멕시코 멕시코시티 1회 경유가 가는 편 38시간 50분(11:40→다음 날 11:30), 귀국 26시간 40분이고, KAYAK 왕복 최저 2,177,769원(3회 경유)·보통 1,765,033~2,456,678원입니다. 트립닷컴 최저는 4,263,700원(2회 경유)입니다. 미국을 경유하면 ESTA가 필요합니다."],
            ["그라나다·레온·오메테페 입장료는요?",
             "그라나다 메르세드 종탑 C$70~100, 대성당 종탑 C$35, 이슬레타스 보트 공동 C$300(전세 C$900~1,200), 마사야 화산 야간 US$10, 레온 대성당 내부 무료·지붕 US$4, 오메테페 페리 US$3~5(70분), 오호 데 아구아 US$10, 엘 세이보 박물관 US$8입니다."],
            ["도시 간 이동은 어떻게 하나요?",
             "그라나다→리바스 급행 C$100(90분), 리바스→산호르헤 페리항 C$30(25분), 그라나다→마나과 급행 C$80(70분), 마나과→레온 미니버스 C$70~80(2시간)입니다. 그라나다→레온은 마나과 환승 버스(약 C$125·4시간) 또는 문투문 셔틀(US$18~25·3시간 30분)을 이용합니다."],
            ["1월 날씨와 2인 경비는요?",
             "1월은 건기로 그라나다 낮 30℃·밤 22℃, 레온 낮 33℃·밤 21℃이고 비는 거의 오지 않습니다(레온 1mm). 자외선이 매우 강합니다. 2인 4박5일 경비는 항공 포함 약 540만 원(1인 약 270만 원)입니다."],
        ],
    },
]

EXTRA = {
    LU: {
        "hub": None, "regions": ["long"], "tags": ["일정", "도시", "겨울"], "stayRegions": [],
        "takeaway": "셴겐 무비자 90일·EES, 프랑크푸르트 1회 경유 17시간 05분·왕복 956,330원~, 전국 대중교통 무료, 복 카제마트 11유로, 비안덴 성 13유로, 2인 3박4일 약 344만 원.",
        "facts": [["복 카제마트", "11유로 · 15,471원"], ["비안덴 성", "13유로 · 18,284원"], ["2인 경비", "약 344만 원 · 항공 포함"]],
    },
    MD: {
        "hub": None, "regions": ["long"], "tags": ["일정", "와인", "겨울"], "stayRegions": [],
        "takeaway": "무비자 90일(셴겐 아님), 터키항공 이스탄불 경유 17시간 05분·왕복 1,139,100원~, 크리코바 400레우~, 밀레슈티 미치 350레우~, 공항버스 30번 6레우, 2인 3박4일 약 317만 원.",
        "facts": [["크리코바 투어", "400레우~ · 28,400원"], ["밀레슈티 미치", "350레우~ · 24,800원"], ["2인 경비", "약 317만 원 · 항공 포함"]],
    },
    BN: {
        "hub": None, "regions": ["sea"], "tags": ["일정", "자연", "우기"], "stayRegions": [],
        "takeaway": "무비자 30일·E-Arrival Card, 로열브루나이 직항 5시간 20분·1월 왕복 745,800원~, 오마르 알리 사이푸딘 사원 무료, 왕실 레갈리아 박물관 B$5, 울루 템부롱 B$80~120, 2인 3박4일 약 241만 원.",
        "facts": [["왕실 레갈리아 박물관", "B$5 · 5,102원"], ["울루 템부롱 투어", "B$80~120 · 81,600원~"], ["2인 경비", "약 241만 원 · 항공 포함"]],
    },
    BW: {
        "hub": None, "regions": ["long"], "tags": ["일정", "자연", "우기"], "stayRegions": [],
        "takeaway": "무비자 90일·여행경보 1단계, 에티오피아항공 아디스아바바 경유 19시간 25분·왕복 2,577,800원~, 초베·모레미 P270/일, 게임드라이브·크루즈 BWP 475~498, 2인 4박5일 약 645만 원.",
        "facts": [["초베·모레미 입장", "P270/일 · 25,240원"], ["초베 게임드라이브", "BWP 475~498"], ["2인 경비", "약 645만 원 · 항공 포함"]],
    },
    NI: {
        "hub": None, "regions": ["long"], "tags": ["일정", "화산", "고대유적"], "stayRegions": [],
        "takeaway": "CA-4 무비자 90일·관광세 US$10, 멕시코시티 경유 38시간 50분·왕복 최저 2,177,769원, 레온 대성당 지붕 US$4, 마사야 화산 US$10, 오메테페 페리 US$3~5, 2인 4박5일 약 540만 원.",
        "facts": [["레온 대성당 지붕", "US$4 · 5,319원"], ["마사야 화산 야간", "US$10 · 13,298원"], ["2인 경비", "약 540만 원 · 항공 포함"]],
    },
}

BACK = {
    # 룩셈부르크
    "belgium-brussels-bruges-ghent-2n3d-guide": [LU],
    "amsterdam-canal-cruise-anne-frank-vangogh-guide": [LU],
    "strasbourg-colmar-alsace-2n3d-guide": [LU],
    "berlin-3n4d-guide": [LU],
    "paris-4n5d-budget": [LU],
    "hallstatt-salzkammergut-daytrip-guide": [LU],
    # 몰도바
    "budapest-3n4d-course-nightview-guide": [MD],
    "prague-3n4d-course-budget-guide": [MD],
    "vienna-3n4d-course-budget-guide": [MD],
    "poland-krakow-warsaw-auschwitz-3n4d-guide": [MD],
    "slovenia-ljubljana-bled-postojna-2n3d-guide": [MD],
    "georgia-tbilisi-kazbegi-4n5d-guide": [MD],
    # 브루나이
    "malaysia-kuala-lumpur-2n3d-guide": [BN],
    "kota-kinabalu-3n4d-course": [BN],
    "malaysia-penang-ipoh-langkawi-course": [BN],
    "singapore-3n4d-course-budget": [BN],
    "singapore-johor-bahru-1n2d-guide": [BN],
    "bali-ubud-seminyak-3n4d-course": [BN],
    # 보츠와나
    "morocco-marrakech-fes-sahara-6n8d-guide": [BW],
    "egypt-cairo-luxor-tour-guide": [BW],
    "dubai-stopover-3n4d-guide": [BW],
    "abu-dhabi-1n2d-daytrip-louvre-guide": [BW],
    "india-golden-triangle-delhi-agra-jaipur-5n7d-guide": [BW],
    "jordan-amman-petra-wadi-rum-5n7d-guide": [BW],
    # 니카라과
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": [NI],
    "peru-lima-cusco-machu-picchu-5n7d-guide": [NI],
    "new-york-4n5d-course-budget": [NI],
    "usa-sanfrancisco-yosemite-monterey-course": [NI],
    "la-las-vegas-grand-canyon-course": [NI],
    "us-esta-application-guide": [NI],
}

# v101~v114의 오래된 verify가 related == 6을 검사하는 글 — 새 편을 넣고 비보호 항목 하나를 뺀다
DROP = {
    "strasbourg-colmar-alsace-2n3d-guide": ["europe-train-eurail-vs-point"],
    "hallstatt-salzkammergut-daytrip-guide": ["europe-pickpocket-tax-refund-guide"],
}

V133_NEW = ["jamaica-montego-bay-ocho-rios-kingston-4n5d-guide", "north-macedonia-skopje-ohrid-3n4d-guide",
            "belize-belize-city-san-ignacio-caye-caulker-4n5d-guide", "el-salvador-san-salvador-santa-ana-suchitoto-3n4d-guide",
            "madagascar-antananarivo-andasibe-4n5d-guide"]
KEEP6 = sorted(set(json.loads((ROOT / "tools" / "v133_keep6.json").read_text(encoding="utf-8"))) | set(V133_NEW))
STRICT = sorted(set(json.loads((ROOT / "tools" / "v133_strict.json").read_text(encoding="utf-8"))) | set(V133_NEW))


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v134pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v134pre")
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
        for r in item["related"]:
            if r not in have:
                raise SystemExit(f"related 없음 {item['slug']} -> {r}")
        rec = dict(item)
        rec["published"] = DATE
        rec["updated"] = DATE
        rec["read"] = 15
        g["guides"].append(rec)

    by = {x["slug"]: x for x in g["guides"]}
    for src, dsts in BACK.items():
        if src not in by:
            raise SystemExit("없는 가이드: " + src)
        if src in KEEP6 or src in STRICT:
            raise SystemExit("KEEP6/STRICT 가이드에 자유 추가: " + src)
        x = by[src]
        rel = x.setdefault("related", [])
        for dst in dsts:
            if dst not in rel:
                rel.insert(0, dst)
        for d in DROP.get(src, []):
            if d in rel:
                rel.remove(d)
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v134pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v134pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    (ROOT / "tools" / "v134_keep6.json").write_text(json.dumps(KEEP6, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v134_strict.json").write_text(json.dumps(STRICT, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"guides {len(g['guides'])}편 · extra {len(e['guides'])}편")
    for s in (LU, MD, BN, BW, NI):
        x = by[s]
        back = [r for r in x["related"] if s in (by[r].get("related") or [])]
        print(s, "related", len(x["related"]), "back", len(back), "desc", len(x["desc"]),
              "seo", len(x["seoTitle"]), "nav", len(x["navTitle"]))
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
