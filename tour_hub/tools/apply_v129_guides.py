#!/usr/bin/env python3
"""v129: 신규 가이드 5편(529→534)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v129_guides.py

주제 선정 근거(기존 529편 전수 대조 — 전용 글 0건, 2026-12-28):
  · 중국 충칭 3박4일 — 전용 글 0건(청두·윈난·시안·구이린·하이난 글만)
  · 호주 태즈메이니아 4박5일 — 전용 글 0건(시드니·멜버른·퍼스·골드코스트 글만)
  · 팔라우 4박5일 — 전용 글 0건(괌·사이판·보라보라·피지 글만)
  · 나미비아 6박8일 — 전용 글 0건(케냐·탄자니아·케이프타운·모로코 글만)
  · 몬테네그로 4박5일 — 전용 글 0건(크로아티아·슬로베니아·알바니아·그리스 글만)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-28"

CQ = "china-chongqing-3n4d-guide"
TS = "australia-tasmania-hobart-cradle-4n5d-guide"
PL = "palau-koror-rock-islands-4n5d-guide"
NM = "namibia-windhoek-sossusvlei-etosha-6n8d-guide"
MN = "montenegro-kotor-budva-durmitor-4n5d-guide"

NEW = [
    {
        "slug": CQ,
        "category": "중국",
        "navTitle": "중국 충칭 3박4일 — 홍야동 무료·케이블카 30위안·2인 168만 원",
        "h1": "중국 충칭 3박4일, <em>홍야동</em>과 <em>우룽 카르스트</em>",
        "seoTitle": "충칭 3박4일 — 무비자 30일·홍야동 야경·천생삼교 125위안 | 트립픽",
        "dek": "무비자 30일, 인천→충칭 3시간 55분. 홍야동 야경과 장강 케이블카, 우룽 천생삼교까지 3박4일에 담는 코스입니다.",
        "desc": "충칭 3박4일 정리. 무비자 30일, CA440 직항 3시간 55분·왕복 472,272원, 지하철 10호선 6~8위안, 홍야동 무료, 장강 케이블카 30위안, 야간 유람선 128위안, 우룽 천생삼교 비수기 125위안, 2인 경비 168만 원.",
        "keywords": "충칭 여행, 중국 충칭, 충칭 3박4일, 홍야동 야경, 홍야동 점등 시간, 장강 케이블카 가격, 양강 야간 유람선, 래플스시티 전망대, 리쯔바역, 츠치커우 고진, 우룽 카르스트, 천생삼교 입장료, 용수협 지봉, 다쭈석각, 중국 무비자 30일, 충칭 지하철 요금, 충칭 공항 K01, 충칭 훠궈, 충칭 12월 날씨, 충칭 경비",
        "image": f"images/v129/{CQ}.jpg",
        "ogImage": "images/og/v129-chongqing-og.jpg",
        "imageAlt": "밤에 금빛 조명이 켜진 충칭 홍야동 절벽 건물과 도시 스카이라인",
        "imageCredit": "사진: Deepak-nsk / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "china-yunnan-lijiang-dali-4n5d-guide", "chengdu-3n4d-course-guide",
            "china-hainan-sanya-4n5d-guide", "guilin-yangshuo-longji-3n4d-guide",
            "xian-terracotta-3n4d-guide", "china-visa-free-alipay-wechat-pay-guide",
        ],
        "ctaTitle": "충칭 항공·숙소",
        "ctaText": "인천→충칭은 중국국제항공 CA440 직항 3시간 55분입니다. 날짜를 정한 뒤 항공과 해방비·홍야동 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-28 09:02 고시 · 주한중국대사관·중국관광청·충칭 장베이공항·우룽 관광·대쭈석각연구원·WMO · 1위안 = 199.56원 · 1달러 = 1,333.33원",
        "faq": [
            ["중국 충칭은 무비자인가요? 얼마나 머물 수 있나요?",
             "한국 일반여권은 무비자 30일이고 2028년 12월 31일까지 연장됐습니다. 관광·비즈니스·친지·경유가 대상이고, 귀국 항공권과 숙소 주소를 준비하세요. 호텔은 주숙등기를 자동으로 처리합니다."],
            ["인천에서 충칭까지 비행시간과 항공편은요?",
             "중국국제항공 CA440이 매일 인천 14:00→충칭 16:55(3시간 55분), 귀국은 CA439 08:30→13:00(3시간 30분)입니다. KAYAK 기준 왕복 472,272원부터이고, CA454 야간 편이 2027년 1월 22일부터 추가됩니다."],
            ["충칭 공항에서 해방비까지는 어떻게 가나요?",
             "지하철 10호선 T3역에서 칭싱강 1호선 환승으로 6~8위안·50~65분입니다. K01 공항버스는 15위안·65분, 택시는 45~55위안·35분입니다. 모든 여객 편이 2025년 12월 23일부터 T3로 통합됐습니다."],
            ["홍야동과 장강 케이블카 요금·시간은요?",
             "홍야동은 무료이고 점등은 18:30~23:00입니다. 장강 케이블카는 편도 30위안·왕복 50위안, 겨울 08:00~21:00이고, 양강 야간 유람선은 128~138위안부터·약 45분입니다."],
            ["우룽 천생삼교는 얼마이고 어떻게 가나요?",
             "충칭동역→우룽남역 고속철이 35~46분·2등석 53~74위안이고, 관광객센터에서 셔틀로 갈아탑니다. 천생삼교는 비수기(11~2월) 125위안, 용수협 지봉은 85위안이며 운영은 08:30~16:30입니다."],
        ],
    },
    {
        "slug": TS,
        "category": "유럽·장거리",
        "navTitle": "호주 태즈메이니아 4박5일 — 크래들마운틴 30.70호주달러·2인 403만 원",
        "h1": "태즈메이니아 4박5일, <em>크래들마운틴</em>과 <em>호바트</em>",
        "seoTitle": "태즈메이니아 4박5일 — ETA 20호주달러·크래들마운틴·포트아서 | 트립픽",
        "dek": "한여름 태즈메이니아. 호바트 2박과 크래들마운틴·포트아서·브루니를 도는 4박5일, 렌터카와 국립공원 패스까지 정리했습니다.",
        "desc": "태즈메이니아 4박5일 정리. ETA 20호주달러, 인천→호바트 시드니 경유 14시간 40분·왕복 943,220원, SkyBus 24호주달러, 크래들마운틴 셔틀 15.50, 포트아서 55, MONA 45, 2인 경비 403만 원.",
        "keywords": "태즈메이니아 여행, 호주 태즈메이니아, 태즈메이니아 4박5일, 호바트 여행, 크래들마운틴, 도브호수, 포트아서 유적지, MONA 미술관, 살라망카 마켓, 브루니 아일랜드, 와인글래스베이, 호주 ETA, 호주 국립공원 패스, 크래들마운틴 셔틀, 호바트 렌터카, 호바트 공항 SkyBus, 태즈메이니아 12월 날씨, 태즈메이니아 경비",
        "image": f"images/v129/{TS}.jpg",
        "ogImage": "images/og/v129-tasmania-og.jpg",
        "imageAlt": "도브 호수의 보트하우스와 크래들마운틴",
        "imageCredit": "사진: Thennicke / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "sydney-4n5d-course", "melbourne-sydney-6n7d-guide",
            "australia-perth-fremantle-rottnest-4n5d-guide", "newzealand-south-island-queenstown-milford",
            "newzealand-north-island-auckland-rotorua-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "태즈메이니아 항공·숙소",
        "ctaText": "인천→호바트는 시드니 경유 14시간 40분~15시간입니다. 날짜를 정한 뒤 항공과 호바트·크래들마운틴 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-28 09:02 고시 · 호주 내무부 ETA·태즈메이니아 공원청·SkyBus·BOM·KAYAK 2026-12-27 · 1호주달러 = 868.06원",
        "faq": [
            ["호주 태즈메이니아는 비자가 필요한가요?",
             "한국 여권은 출발 전 호주 ETA(서브클래스 601)를 Australian ETA 앱에서 받아야 하고 수수료는 20호주달러(17,361원)입니다. 승인 후 12개월 복수 입국·1회 3개월 체류가 가능하고, 출발 최소 4주 전 신청을 권합니다."],
            ["인천에서 호바트까지 직항이 있나요?",
             "직항이 없습니다. 시드니 경유 젯스타·콴타스가 14시간 40분~15시간 05분으로 가장 빠르고, 브리즈번 경유는 16시간입니다. 2026년 12월 27일 KAYAK 기준 왕복 최저가는 943,220원입니다."],
            ["호바트 공항에서 시내까지 얼마인가요?",
             "SkyBus가 편도 24호주달러(20,833원)·왕복 44호주달러로 25~30분이고, 택시는 52~65호주달러입니다. 공항은 시내에서 17km·20분 거리이고 우버는 평균 36호주달러입니다."],
            ["크래들마운틴과 국립공원 요금은 얼마인가요?",
             "2개월 홀리데이 패스가 차량 98.35호주달러(85,374원), 크래들마운틴 아이콘 데이 패스가 성인 30.70호주달러(셔틀 포함)입니다. 셔틀만 따로 타면 72시간 15.50호주달러이고, 포트아서는 55호주달러·MONA는 45호주달러입니다."],
            ["12월 태즈메이니아 날씨와 옷차림은요?",
             "호바트 낮 21.0℃·밤 11.6℃이고 해가 20:45까지 있어 낮이 15시간 19분입니다. 강수는 53.7mm·비 온 날 7.4일로 적지만 하루에 날씨가 여러 번 바뀌어 바람막이·우산·자외선 차단제가 필요합니다. 크래들마운틴은 낮 18℃·밤 8℃입니다."],
        ],
    },
    {
        "slug": PL,
        "category": "일정·경비",
        "navTitle": "팔라우 4박5일 — 록아일랜드 투어 130달러·해파리호수 허가 100달러",
        "h1": "팔라우 4박5일, <em>록아일랜드</em>와 <em>해파리 호수</em>",
        "seoTitle": "팔라우 4박5일 — 무비자 30일·록아일랜드 130달러·2인 459만 | 트립픽",
        "dek": "직항은 없지만 무비자 30일. 타이베이 경유 중화항공과 록아일랜드·해파리 호수·바벨다오브까지 4박5일에 담는 코스입니다.",
        "desc": "팔라우 4박5일 정리. 무비자 30일·Palau Entry Form, 타이베이 경유 6시간 50분·왕복 97만 8천 원, 공항 택시 30달러, 록아일랜드 투어 130~156달러, 해파리 허가 100달러, 2인 경비 459만 원.",
        "keywords": "팔라우 여행, 팔라우 4박5일, 코롤 여행, 록아일랜드 투어, 해파리 호수, 밀키웨이, 롱비치, 바벨다오브, 응가르마우 폭포, 팔라우 무비자, Palau Entry Form, 팔라우 서약, 팔라우 허가증, 팔라우 택시 요금, 팔라우 다이빙, 중화항공 팔라우, 팔라우 12월 날씨, 팔라우 경비",
        "image": f"images/v129/{PL}.jpg",
        "ogImage": "images/og/v129-palau-og.jpg",
        "imageAlt": "팔라우 록아일랜드의 에메랄드빛 석회암 섬 항공 사진",
        "imageCredit": "사진: Luka Peternel / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "guam-4n5d-course", "saipan-3n4d-course-budget",
            "bora-bora-tahiti-5n7d-guide", "maldives-resort-transfer-budget",
            "fiji-nadi-denarau-yasawa-5n7d-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "팔라우 항공·숙소",
        "ctaText": "인천→코롤은 타이베이 경유 중화항공 주 4회·총 6시간 50분입니다. 날짜를 정한 뒤 항공과 코롤 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-28 09:02 고시 · 팔라우 법무부·관광청·중화항공·KAYAK 2026-12-23 · 1달러 = 1,333.33원",
        "faq": [
            ["팔라우는 무비자인가요? 입국 전에 무엇을 준비하나요?",
             "한국 여권은 무비자(도착 관광비자) 30일이고 30일 연장을 2회까지 할 수 있습니다(1회 50달러). 출발 72시간 안에 Palau Entry Form을 palautravel.pw에서 무료로 내고 QR을 저장하세요. 출국세 100달러(PPEF)는 항공권에 포함됩니다."],
            ["한국에서 팔라우 직항이 있나요?",
             "2026년 12월 기준 직항이 없습니다. 타이베이 경유 중화항공이 주 4회(월·목 09:40→14:35, 수·토 12:25→17:10)로 총 6시간 50분이고, 인천 왕복 97만 8천 원부터입니다. 괌·마닐라·도쿄 경유도 있습니다."],
            ["팔라우 공항에서 코롤 시내까지 택시는 얼마인가요?",
             "팔라우 관광청 요금표 기준 공항→코롤 시내가 30달러(40,000원), 밤 10시 이후는 40달러입니다. 15~20분 걸리고, 메융스·말라칼은 40달러(밤 50달러)입니다. 택시가 적어 밤 도착이면 호텔 픽업(약 25달러/인)을 예약하세요."],
            ["록아일랜드 투어와 해파리 호수 비용은 얼마인가요?",
             "록아일랜드 종일 투어가 130~140달러, 해파리 호수 포함 스페셜 투어가 140~156달러입니다. 별도로 록아일랜드 허가증 50달러 또는 해파리 호수 포함 허가증 100달러(5일·현금)를 코롤주정부 창구에서 사야 합니다."],
            ["12월 팔라우 날씨와 수온은요?",
             "12월 낮 30.7℃·밤 24.8℃로 덥고 습하며, 한 달 강수는 약 300mm·비 온 날 22~25일이지만 대부분 짧은 스콜입니다. 수온은 29℃로 스노클링에 좋고 일몰은 17:51입니다. 2~4월이 비교적 비가 적습니다."],
        ],
    },
    {
        "slug": NM,
        "category": "일정·경비",
        "navTitle": "나미비아 6박8일 — 소수스블레이·에토샤·샌드위치 하버 2인 659만 원",
        "h1": "나미비아 6박8일, <em>소수스블레이</em>와 <em>에토샤</em>",
        "seoTitle": "나미비아 6박8일 — 비자 NAD 1,600·소수스블레이·에토샤 | 트립픽",
        "dek": "사구와 소금호수, 해안 사막. 빈트후크 1박, 소수스블레이 2박, 스와코프문트 1박, 에토샤 2박으로 6박8일을 채우는 자가운전 코스입니다.",
        "desc": "나미비아 6박8일 정리. 비자 NAD 1,600, 아디스아바바 경유 20시간 10분·왕복 153만 원, 국립공원 1인 280+차 60NAD, 소수스블레이 셔틀 250, 샌드위치 하버 3,095, 2인 경비 659만 원.",
        "keywords": "나미비아 여행, 나미비아 6박8일, 빈트후크 여행, 소수스블레이, 데드블레이, 듄 45, 빅대디, 에토샤 국립공원, 스와코프문트, 샌드위치 하버, 케이프 크로스, 제일라 난파선, 나미비아 비자, 나미비아 국립공원 입장료, 나미비아 렌터카, Jimny, 나미비아 12월 날씨, 나미비아 경비",
        "image": f"images/v129/{NM}.jpg",
        "ogImage": "images/og/v129-namibia-og.jpg",
        "imageAlt": "나미비아 데드블레이의 하얀 점토 평원과 붉은 사구, 마른 나무",
        "imageCredit": "사진: Diego Delso / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "kenya-masai-mara-safari-6n8d-guide", "tanzania-serengeti-ngorongoro-6n8d-guide",
            "cape-town-south-africa-5n7d-table-mountain-guide", "morocco-marrakech-fes-sahara-6n8d-guide",
            "egypt-cairo-luxor-tour-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "나미비아 항공·숙소",
        "ctaText": "인천→빈트후크는 아디스아바바 경유 20시간 10분입니다. 날짜를 정한 뒤 항공과 빈트후크·소수스블레이·에토샤 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-28 09:02 고시 · 나미비아 내무부 GN 88/2025·MEFT GN 115/2026·NWR·Sandwich Harbour 4x4·KAYAK 2026-12-23 · 1달러 = 1,333.33원 · 1 NAD = 75.26원",
        "faq": [
            ["나미비아는 비자인가요? 수수료와 절차는요?",
             "한국 여권은 비자가 필요하고 도착비자 또는 전자비자로 들어갑니다. 12세 이상 1인 NAD 1,600(120,418원), 6~11세 NAD 800, 6세 미만 무료이고 최대 90일 복수 체류입니다. e-services.mhaiss.gov.na에서 미리 신청하면 공항에서 빠릅니다."],
            ["인천에서 빈트후크까지 비행시간은요?",
             "직항이 없고 에티오피아항공이 아디스아바바 경유로 인천 00:10→빈트후크 13:20, 총 20시간 10분입니다. 루프트한자 뮌헨 경유는 25시간 35분이고, KAYAK 왕복 최저가는 1,533,281원입니다."],
            ["나미비아 국립공원 입장료는 얼마인가요?",
             "2026년 4월 1일부터 외국인 성인 1인 1일 NAD 280, 차량 NAD 60입니다(2인+차량 하루 NAD 620). 에토샤·소수스블레이·케이프크로스 등이 같은 요금이고, 소수스블레이 2WD 셔틀은 성인 NAD 250~260입니다."],
            ["소수스블레이와 에토샤는 어떻게 도나요?",
             "렌터카가 사실상 필수이고, 4x4 지미는 1일 NAD 1,122입니다. 빈트후크→세스리엠 게이트가 334km·4~4.5시간, 게이트는 9~4월 06:00에 열며, 에토샤는 자가운전으로 워터홀을 돌 수 있습니다. 일몰 후 야간 운전은 금지입니다."],
            ["12월 나미비아 날씨는 어떤가요?",
             "12월은 남반구 한여름 우기입니다. 빈트후크 낮 32.8℃, 소수스블레이 35~40℃, 에토샤 33~37℃이고 오후 뇌우가 잦습니다. 스와코프문트는 20~25℃로 선선하고, 해안은 비가 거의 없습니다."],
        ],
    },
    {
        "slug": MN,
        "category": "유럽·장거리",
        "navTitle": "몬테네그로 4박5일 — 코토르 성벽 15유로·두르미토르 5유로·2인 359만 원",
        "h1": "몬테네그로 4박5일, <em>코토르</em>와 <em>두르미토르</em>",
        "seoTitle": "몬테네그로 4박5일 — 무비자 90일·코토르·부드바·두르미토르 | 트립픽",
        "dek": "아드리아해의 성벽 도시와 발칸 산악. 코토르 2박, 부드바 1박, 두르미토르 1박으로 4박5일에 담는 코스입니다.",
        "desc": "몬테네그로 4박5일 정리. 무비자 90일, 이스탄불 경유 14시간·왕복 110만 원, 티바트 공항 택시 30유로, 코토르 성벽 15유로, 두르미토르 5유로, 코토르→자블랴크 버스 20유로, 2인 경비 약 359만 원.",
        "keywords": "몬테네그로 여행, 몬테네그로 4박5일, 코토르 여행, 코토르 성벽, 산 조반니 요새, 코토르 케이블카, 페라스트, 성모암초, 블루케이브, 부드바 구시가, 스베티스테판, 두르미토르, 자블랴크, 검은 호수, 타라 다리, 몬테네그로 무비자, 티바트 공항, 몬테네그로 12월 날씨, 몬테네그로 경비",
        "image": f"images/v129/{MN}.jpg",
        "ogImage": "images/og/v129-montenegro-og.jpg",
        "imageAlt": "몬테네그로 스베티스테판 섬 마을과 아드리아해",
        "imageCredit": "사진: Marcin Konsek / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "dubrovnik-split-plitvice-croatia-course", "slovenia-ljubljana-bled-postojna-2n3d-guide",
            "albania-tirana-berat-saranda-ksamil-4n5d-guide", "greece-athens-delphi-meteora-6n7d-guide",
            "turkey-istanbul-cappadocia-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "몬테네그로 항공·숙소",
        "ctaText": "인천→티바트는 이스탄불 경유 14시간입니다. 날짜를 정한 뒤 항공과 코토르·부드바·자블랴크 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-28 09:02 고시 · 몬테네그로 정부 비자제도 개정령(2026-11-01)·코토르 관광청·두르미토르 국립공원·부스터닷컴·ERA5 · 1유로 = 1,428.57원",
        "faq": [
            ["몬테네그로는 무비자인가요? 얼마나 머물 수 있나요?",
             "한국 여권은 무비자 90일입니다(2026-11-01 시행 비자제도 개정령). 여권은 출국일부터 3개월 이상 유효해야 하고, 하루 최소 50유로의 자금과 숙소 주소를 준비하세요. 호텔이 숙박 등록(화이트 카드)을 처리합니다."],
            ["인천에서 몬테네그로까지 어떻게 가나요?",
             "직항이 없고 터키항공 이스탄불 경유가 총 14시간으로 가장 빠릅니다. 비엔나 14시간 25분, 뮌헨 14시간 50분이 뒤를 잇고, KAYAK 최저가 819,323원(포드고리차), Trip.com 티바트 왕복 1,097,600원부터입니다."],
            ["티바트 공항에서 코토르까지 얼마인가요?",
             "티바트 공항은 코토르에서 8km·15~20분이고 택시 정액은 30유로(42,857원)입니다. 공항 버스는 없고, 도보 21분 거리 티바트 버스터미널에서 버스를 타면 2.50~5유로입니다."],
            ["코토르 성벽과 두르미토르 입장료는 얼마인가요?",
             "코토르 성벽은 3~11월 15유로이고 12~2월은 무료~8유로입니다. 두르미토르 국립공원은 1인 1일 5유로, 검은 호수 보트는 시간당 10유로, 타라 다리는 무료입니다. 코토르 케이블카(왕복 20유로)는 겨울 운휴 가능성이 있습니다."],
            ["12월 몬테네그로 날씨는 어떤가요?",
             "코토르 낮 12.1℃·밤 6.5℃로 비가 많고(월 287mm·13.8일), 부드바는 12.4/8.3℃입니다. 자블랴크는 낮 0.8℃·밤 −6℃로 눈이 쌓여 방한복과 방수 신발이 필요합니다. 해안은 우산과 방수 외투를 챙기세요."],
        ],
    },
]

EXTRA = {
    CQ: {
        "hub": None, "regions": ["cn"], "tags": ["일정", "야경", "경비"], "stayRegions": [],
        "takeaway": "무비자 30일(2028-12-31까지), CA440 직항 3시간 55분·왕복 472,272원, 공항 지하철 10호선 6~8위안·K01 15위안·택시 45~55위안, 홍야동 무료(18:30~23:00 점등), 장강 케이블카 30/50위안, 야간 유람선 128위안~, 우룽 천생삼교 비수기 125위안. 2인 3박4일 약 168만 원.",
        "facts": [["홍야동 야경", "무료 · 18:30~23:00"], ["우룽 천생삼교", "비수기 125위안 · 24,945원"], ["2인 경비", "약 168만 원 · 항공 포함"]],
    },
    TS: {
        "hub": None, "regions": ["long"], "tags": ["일정", "자연", "경비"], "stayRegions": [],
        "takeaway": "ETA 20호주달러(17,361원), 인천→호바트 시드니 경유 14시간 40분·왕복 943,220원, SkyBus 24호주달러, 국립공원 홀리데이 패스 98.35호주달러, 크래들마운틴 아이콘 패스 30.70, 포트아서 55, MONA 45, 렌터카 79~108/일. 2인 4박5일 약 403만 원.",
        "facts": [["크래들마운틴 패스", "30.70호주달러 · 26,649원"], ["포트아서", "55호주달러 · 47,743원"], ["2인 경비", "약 403만 원 · 항공 포함"]],
    },
    PL: {
        "hub": None, "regions": ["etc"], "tags": ["일정", "해양", "경비"], "stayRegions": [],
        "takeaway": "무비자 30일·Palau Entry Form 72시간·PPEF 100달러 항공권 포함, 타이베이 경유 중화항공 주 4회 6시간 50분·왕복 97만 8천 원, 공항→코롤 택시 30달러, 록아일랜드 투어 130~156달러, 해파리 호수 포함 허가 100달러(현금). 2인 4박5일 약 459만 원.",
        "facts": [["록아일랜드 투어", "130~156달러"], ["해파리 호수 허가", "100달러 · 133,333원"], ["2인 경비", "약 459만 원 · 항공 포함"]],
    },
    NM: {
        "hub": None, "regions": ["etc"], "tags": ["일정", "사파리", "경비"], "stayRegions": [],
        "takeaway": "비자 NAD 1,600(120,418원), 아디스아바바 경유 20시간 10분·왕복 1,533,281원, 국립공원 1인 280+차 60NAD(2인+차 620), 소수스블레이 2WD 셔틀 250~260NAD, 샌드위치 하버 4x4 3,095NAD, 렌터카 지미 1,122NAD/일. 2인 6박8일 약 659만 원.",
        "facts": [["국립공원 2인+차", "NAD 620 · 46,661원"], ["샌드위치 하버 4x4", "NAD 3,095 · 232,935원"], ["2인 경비", "약 659만 원 · 항공 포함"]],
    },
    MN: {
        "hub": None, "regions": ["eu"], "tags": ["일정", "고대도시", "경비"], "stayRegions": [],
        "takeaway": "무비자 90일, 이스탄불 경유 14시간·왕복 1,097,600원, 티바트 공항 택시 30유로, 코토르 성벽 15유로(12~2월 무료~8유로), 두르미토르 5유로, 코토르→자블랴크 버스 20~23유로, 해안 관광세 1유로/인/박. 2인 4박5일 약 359만 원.",
        "facts": [["코토르 성벽", "15유로 · 21,429원"], ["두르미토르", "5유로 · 7,143원"], ["2인 경비", "약 359만 원 · 항공 포함"]],
    },
}

BACK = {
    # 충칭
    "china-yunnan-lijiang-dali-4n5d-guide": [CQ],
    "chengdu-3n4d-course-guide": [CQ],
    "china-hainan-sanya-4n5d-guide": [CQ],
    "guilin-yangshuo-longji-3n4d-guide": [CQ],
    "xian-terracotta-3n4d-guide": [CQ],
    "china-visa-free-alipay-wechat-pay-guide": [CQ],
    # 태즈메이니아
    "sydney-4n5d-course": [TS],
    "melbourne-sydney-6n7d-guide": [TS],
    "australia-perth-fremantle-rottnest-4n5d-guide": [TS],
    "newzealand-south-island-queenstown-milford": [TS],
    "newzealand-north-island-auckland-rotorua-guide": [TS],
    # 팔라우
    "guam-4n5d-course": [PL],
    "saipan-3n4d-course-budget": [PL],
    "bora-bora-tahiti-5n7d-guide": [PL],
    "maldives-resort-transfer-budget": [PL],
    "fiji-nadi-denarau-yasawa-5n7d-guide": [PL],
    # 나미비아
    "kenya-masai-mara-safari-6n8d-guide": [NM],
    "tanzania-serengeti-ngorongoro-6n8d-guide": [NM],
    "cape-town-south-africa-5n7d-table-mountain-guide": [NM],
    "morocco-marrakech-fes-sahara-6n8d-guide": [NM],
    "egypt-cairo-luxor-tour-guide": [NM],
    # 몬테네그로
    "dubrovnik-split-plitvice-croatia-course": [MN],
    "slovenia-ljubljana-bled-postojna-2n3d-guide": [MN],
    "albania-tirana-berat-saranda-ksamil-4n5d-guide": [MN],
    "greece-athens-delphi-meteora-6n7d-guide": [MN],
    "turkey-istanbul-cappadocia-guide": [MN],
    # 공용
    "travel-insurance-guide": [TS, PL, NM, MN],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v129pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v129pre")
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
            raise SystemExit("없는 가이드: " + src)
        x = by[src]
        rel = x.setdefault("related", [])
        prev_len = len(rel)
        for dst in dsts:
            if dst in rel:
                rel.remove(dst)
            rel.insert(0, dst)
        # 6편이던 기존 글이 역링크로 7편 이상이 되면 6편으로 유지한다(v128 방식).
        # 원래 7편 이상이던 허브 글(예: travel-insurance-guide)은 기존 회차 신규 글의 역링크를
        # 끊지 않도록 그대로 둔다.
        if prev_len <= 6 and len(rel) > 6:
            x["related"] = rel[:6]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v129pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v129pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"guides {len(g['guides'])}편 · extra {len(e['guides'])}편")
    for s in (CQ, TS, PL, NM, MN):
        x = by[s]
        back = [r for r in x["related"] if s in (by[r].get("related") or [])]
        print(s, "related", len(x["related"]), "back", len(back), "desc", len(x["desc"]), "seo", len(x["seoTitle"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
