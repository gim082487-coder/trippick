#!/usr/bin/env python3
"""v105: 신규 가이드 5편(409→414)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v105_guides.py

주제는 기존 409편의 슬러그·seoTitle·키워드·본문을 전수 대조해 겹치지 않는 것으로 골랐다.
(브리프 예시 5주제는 모두 기존 글과 중복 — 렌터카 국제면허 `international-driving-permit-guide`,
 마카오 1박2일 `macau-1n2d-ferry-bus-guide`, 교토 아라시야마 `kyoto-arashiyama-fushimi-inari-1day-course`,
 발리 우붓·스미냑 `bali-ubud-seminyak-3n4d-course`, 나고야·시라카와고 `nagoya-ghibli-shirakawago-takayama-course`.
 대신 나가사키(전용 글 0건)·이시가키/미야코지마(0건)·우즈베키스탄(0건)·코펜하겐/스톡홀름(0건)·
 렌터카 보증금·면책보험 총정리(국가별 비교 0건)로 교체했다.)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-09"

NEW = [
    {
        "slug": "nagasaki-2n3d-tram-hashima-guide",
        "category": "일본",
        "navTitle": "나가사키 2박3일 — 직항 주 4회·전차 150엔",
        "h1": "나가사키 2박 3일, <em>전차 150엔</em>으로 군함도까지",
        "seoTitle": "나가사키 2박3일 2026 — 직항 주 4회·전차 150엔·군함도 4,700엔·글러버 1,300엔 | 트립픽",
        "dek": "인천–나가사키 직항은 2026년 겨울 월·화·목·토 주 4회, 08:00 출발 09:30 도착입니다. 전차는 150엔 균일, 군함도는 4,700엔에 상륙료 650엔. 2026년 4월 1일 입장료 인상분까지 반영해 2박 3일을 계산했습니다.",
        "desc": "나가사키 2박3일 총정리. 대한항공 직항 주 4회(10/25~3/27)·1시간 30분, 공항버스 1,400엔 43분, 전차 150엔·1일권 600엔, 군함도 4,700+650엔(조기 3,800~4,500), 글러버 1,300·로프웨이 1,900·데지마 1,100·원폭자료관 200엔, 2인 130만~174만 원. 2026-12-09 확인.",
        "keywords": "나가사키 여행, 나가사키 2박3일, 나가사키 직항, 나가사키 전차, 나가사키 1일권, 군함도 크루즈, 하시마 상륙, 글러버 정원, 이나사산 야경, 나가사키 원폭자료관, 오우라천주당, 데지마",
        "image": "images/v105/nagasaki-2n3d-tram-hashima-guide.jpg",
        "ogImage": "images/og/v105-nagasaki-og.jpg",
        "imageAlt": "이나사산에서 내려다본 나가사키 야경",
        "imageCredit": "사진: Konstantin Leonov / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["jp-esim-usimsa-1d", "cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer"],
        "related": ["fukuoka-2n3d-budget-course-guide", "hiroshima-miyajima-2n3d-guide",
                    "kumamoto-aso-mount-kurokawa-onsen-course", "japan-small-cities-comparison",
                    "japan-ic-card", "japan-travel-tips-2026-essentials-guide"],
        "ctaTitle": "나가사키 항공·공항 이동",
        "ctaText": "직항이 월·화·목·토만 뜨니, 날짜를 먼저 고정하고 숙소를 잡는 순서가 안전합니다.",
        "fxNote": "2026-12-09 확인 · 대한항공 겨울 스케줄·나가사키전기궤도·야마사해운·나가사키시 요금",
        "faq": [
            ["인천–나가사키 직항은 매일 있나요?",
             "아닙니다. 2026년 10월 25일~2027년 3월 27일 월·화·목·토 주 4회입니다. 인천 08:00 출발 09:30 도착, 나가사키 10:40 출발 12:20 도착이고 수·금·일은 직항이 없습니다."],
            ["나가사키 전차 요금은 얼마인가요?",
             "거리와 상관없이 어른 150엔, 어린이 80엔입니다. 종이 1일권은 600엔으로 4번째 승차부터 본전이고, 모바일 24시간권은 700엔입니다. 교통계 IC 카드로 2구간 이내면 110엔입니다."],
            ["군함도 상륙 비용과 시간은?",
             "야마사해운 기준 성인 승선료 4,700엔에 상륙료 650엔이 별도입니다. 조기 예약하면 3,800~4,500엔으로 내려갑니다. 09:00·13:00 두 편이고 소요는 약 2시간 30분입니다."],
            ["입장료가 올랐다던데요?",
             "2026년 4월 1일부터 올랐습니다. 글러버 정원 1,300엔, 이나사산 로프웨이 왕복 1,900엔, 데지마 1,100엔입니다. 원폭자료관은 200엔으로 동결됐고 고교생 이하는 무료입니다."],
            ["마지막 날 몇 시에 움직여야 하나요?",
             "비행기가 10:40 출발이라 09:40까지 공항에 있어야 합니다. 시내에서 버스로 43분이니 08:50 전후 버스를 타고, 그 뒤 일정은 넣지 않는 편이 안전합니다."],
        ],
    },
    {
        "slug": "ishigaki-miyakojima-4n5d-guide",
        "category": "일본",
        "navTitle": "이시가키·미야코지마 4박5일 — 직항 2시간 40분",
        "h1": "이시가키·미야코지마 4박 5일, <em>두 섬 30분</em>",
        "seoTitle": "이시가키·미야코지마 4박5일 2026 — 직항 2시간40분·섬 사이 30분·렌터카 6,679엔 | 트립픽",
        "dek": "인천–이시가키 직항은 진에어 09:50 출발 12:30 도착, 12월 지정일에만 뜹니다. 두 섬 사이는 비행기 30분·하루 3편뿐이고 배는 없습니다. 12월 낮 최고 23.0도·22.2도, 렌터카 1일 3,300~9,000엔으로 4박 5일을 짰습니다.",
        "desc": "이시가키·미야코지마 4박5일. 진에어 직항 LJ361 09:50→12:30(12월 1~22·24·27·29·31일), 이시가키공항 버스 550엔, 다케토미 페리 970/1,880엔, ISG–MMY 30분 하루 3편, 카비라만 그라스보트 2,300엔, 렌터카 이시가키 평균 6,679·미야코 9,014엔, 2인 250만~320만 원. 2026-12-09 확인.",
        "keywords": "이시가키 여행, 미야코지마 여행, 이시가키 직항, 진에어 이시가키, 야에야마, 다케토미섬 페리, 카비라만 그라스보트, 이라부대교, 히가시헤나자키, 미야코 렌터카, 오키나와 겨울",
        "image": "images/v105/ishigaki-miyakojima-4n5d-guide.jpg",
        "ogImage": "images/og/v105-ishigaki-og.jpg",
        "imageAlt": "이시가키 카비라만",
        "imageCredit": "사진: 663highland / Wikimedia Commons, CC BY 2.5",
        "toolHub": None,
        "tours": [],
        "essentials": ["jp-esim-usimsa-3d", "cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer"],
        "related": ["okinawa-3n4d-course", "okinawa-churaumi-northern-course",
                    "okinawa-kerama-snorkeling-ferry-tokashiki-guide", "okinawa-winter-whale-watching-course",
                    "okinawa-kokusai-street-senagajima-guide", "okinawa-travel-tips-weather-driving-guide"],
        "ctaTitle": "이시가키·미야코 항공·렌터카",
        "ctaText": "직항 운항일과 섬 사이 3편이 일정의 뼈대입니다. 항공을 먼저 확정하고 렌터카를 붙이세요.",
        "fxNote": "2026-12-09 확인 · 진에어·南ぬ島石垣空港 시간표·안에이관광·기상청 평년값·렌터카 검색가",
        "faq": [
            ["인천–이시가키 직항은 매일 있나요?",
             "아닙니다. 진에어 LJ361이 09:50 출발 12:30 도착으로 하루 1편인데, 2026년 12월은 1~22일·24일·27일·29일·31일에만 운항합니다. 나머지 날은 나하에서 갈아탑니다."],
            ["이시가키에서 미야코지마로 배로 갈 수 있나요?",
             "여객선은 없습니다. 비행기로 30~35분, 하루 3편(08:30·14:45·19:05)뿐입니다. 요금은 편도 1만 엔 안팎이고 조기 예약하면 6,500엔대도 나옵니다."],
            ["12월에 수영할 수 있나요?",
             "기온은 낮 최고 23.0도(이시가키)·22.2도(미야코)이고 해면 수온은 23~25도입니다. 들어갈 수는 있지만 물에서 나오면 금방 추우니 웨트수트를 빌려주는 투어를 고르세요."],
            ["렌터카는 얼마인가요?",
             "12월 중순 평일 기준 이시가키 경차 3,300~6,400엔, 미야코 4,000~7,000엔입니다. 두 섬 평균은 6,679엔·9,014엔이고 연말에는 1만 엔을 넘습니다."],
            ["다케토미섬은 당일로 다녀올 수 있나요?",
             "가능합니다. 페리 편도 970엔·왕복 1,880엔, 15~20분이고 2026년 10월부터 막배가 17:50입니다. 입도 협력금 300엔은 별도입니다."],
        ],
    },
    {
        "slug": "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide",
        "category": "일정·경비",
        "navTitle": "우즈베키스탄 5박6일 — 무비자 30일·아프로시욥",
        "h1": "우즈베키스탄 5박 6일, <em>실크로드 세 도시</em>",
        "seoTitle": "우즈베키스탄 5박6일 2026 — 무비자 30일·아프로시욥 311,000솜·레기스탄 100,000솜 | 트립픽",
        "dek": "한국 여권은 30일 무비자, 인천–타슈켄트는 7시간 10분입니다. 아프로시욥으로 타슈켄트–사마르칸트 2시간 13분(311,000솜), 사마르칸트–부하라 1시간 37분(225,000솜). 입장료와 환율까지 2026년 12월 값으로 계산했습니다.",
        "desc": "우즈베키스탄 5박6일. 30일 무비자·여권 6개월, 인천–타슈켄트 주 12편 7시간 10분(HY512 10:00→13:10), 귀국 HY511 22:30→08:40, 아프로시욥 311,000·225,000솜, 레기스탄 100,000·구르에미르 75,000·아르크 60,000솜, 부하라역은 카간 12~15km, 2인 250만~350만 원. 2026-12-09 확인.",
        "keywords": "우즈베키스탄 여행, 우즈베키스탄 무비자, 타슈켄트 여행, 사마르칸트 여행, 부하라 여행, 아프로시욥 열차, 레기스탄 입장료, 실크로드 여행, 우즈베키스탄 경비, 부하라 카간역, 우즈베키스탄 환율",
        "image": "images/v105/uzbekistan-tashkent-samarkand-bukhara-5n6d-guide.jpg",
        "ogImage": "images/og/v105-uzbek-og.jpg",
        "imageAlt": "사마르칸트 레기스탄 광장",
        "imageCredit": "사진: Bobyrr / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": ["mongolia-ulaanbaatar-terelj-gobi-4n5d-course", "turkey-istanbul-cappadocia-guide",
                    "egypt-cairo-luxor-tour-guide", "dubai-stopover-3n4d-guide",
                    "visa-free-stay-duration-guide", "overseas-trip-budget-tiers-guide"],
        "ctaTitle": "타슈켄트 항공·투어",
        "ctaText": "요일별 직항 편이 다르고 기차표가 60일 전에 열립니다. 항공과 기차를 같은 주에 맞춰 잡으세요.",
        "fxNote": "2026-12-09 확인 · 우즈베키스탄 대사관·우즈베키스탄철도·유적 매표소·open.er-api 환율",
        "faq": [
            ["우즈베키스탄은 무비자로 갈 수 있나요?",
             "네, 관광 목적 30일 무비자입니다. 여권은 도착일 기준 6개월 이상 남아야 하고, 숙박 등록은 호텔이 자동으로 처리합니다. 무비자 체류는 연장할 수 없습니다."],
            ["아프로시욥 기차표는 언제 열리나요?",
             "출발 60일 전 타슈켄트 시간 오전 10시에 열립니다. 타슈켄트–사마르칸트 이코노미 311,000솜(2시간 13분), 사마르칸트–부하라 225,000솜(1시간 37분)입니다."],
            ["인천–타슈켄트 직항은 어떤 편이 있나요?",
             "우즈베키스탄항공·센트럼항공·카놋샤크가 주 12편 띄웁니다. HY512가 10:00 출발 13:10 도착(월·화·수·금), 귀국 HY511은 22:30 출발 08:40 도착입니다. 소요는 7시간 10분입니다."],
            ["유적 입장료는 얼마인가요?",
             "레기스탄 100,000솜, 구르에미르 60,000~75,000솜, 샤히진다 60,000~80,000솜, 아르크 50,000~60,000솜입니다. 사마르칸트 네 곳을 다 보면 1인 300,000솜 안팎입니다."],
            ["환전은 어떻게 하나요?",
             "1달러가 약 12,000솜, 1,000솜이 약 110원입니다. 구겨지거나 낙서한 달러 지폐는 거절되니 새 지폐로 준비해 공항이나 시내 은행에서 바꾸세요."],
        ],
    },
    {
        "slug": "nordic-copenhagen-stockholm-6n8d-guide",
        "category": "유럽·장거리",
        "navTitle": "코펜하겐·스톡홀름 6박8일 — SJ 5시간 35분",
        "h1": "코펜하겐·스톡홀름 6박 8일, <em>낮 6시간</em>의 겨울",
        "seoTitle": "코펜하겐·스톡홀름 6박8일 2026 — SAS 직항·SJ 5시간35분·코펜하겐 카드 589DKK | 트립픽",
        "dek": "인천–코펜하겐은 SAS 야간편 23:45 출발 05:25 도착, 스톡홀름 직항은 없습니다. 두 도시 사이는 SJ 기차 5시간 35분(SEK 646~1,140). 12월 낮이 6~7시간뿐이라 빛에 맞춰 6박 8일을 짰습니다.",
        "desc": "코펜하겐·스톡홀름 6박8일. SAS SK988 23:45→05:25(A350), 스톡홀름 직항 없음, 공항 지하철 30DKK, 코펜하겐 카드 24시간 589DKK, 티볼리 210DKK(11/13~1/3), SJ 5시간35분 SEK 646~1,140, 바사 195SEK·SL 24시간 180SEK·아를란다 340SEK, 2인 480만~650만 원. 2026-12-09 확인.",
        "keywords": "북유럽 여행, 코펜하겐 여행, 스톡홀름 여행, 코펜하겐 카드, 티볼리 입장료, SJ 기차, 바사 박물관, 스톡홀름 패스, 아를란다 익스프레스, 덴마크 스웨덴 기차, 북유럽 겨울",
        "image": "images/v105/nordic-copenhagen-stockholm-6n8d-guide.jpg",
        "ogImage": "images/og/v105-nordic-og.jpg",
        "imageAlt": "겨울 뉘하운",
        "imageCredit": "사진: kallerna / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-sleepmask-slipfit"],
        "related": ["norway-fjords-flam-bergen-oslo-course", "nordic-iceland-aurora-ringroad",
                    "rovaniemi-aurora-santa-3n4d-guide", "europe-train-eurail-vs-point",
                    "europe-ees-etias-guide", "swiss-travel-pass-vs-half-fare-guide"],
        "ctaTitle": "코펜하겐 항공·기차",
        "ctaText": "겨울 운항일이 줄어드는 노선입니다. 항공 날짜를 먼저 잡고 기차를 1개월 전에 붙이세요.",
        "fxNote": "2026-12-09 확인 · SAS·SJ·코펜하겐 카드·바사·SL·DOT 요금 / 1SEK=127.49원·1DKK=191.46원",
        "faq": [
            ["인천–스톡홀름 직항이 있나요?",
             "없습니다. 코펜하겐(SAS 주 3~4회)이나 헬싱키(핀에어 매일)에서 갈아탑니다. 코펜하겐–스톡홀름은 비행기 1시간 15분, 기차 5시간 35분입니다."],
            ["코펜하겐–스톡홀름 기차는 얼마인가요?",
             "SJ 2등석 조기 예약이 SEK 646~1,140이고 5시간 35분~5시간 50분 걸립니다. 직행 스널토게트는 14:57 출발 21:17 도착으로 SEK 299부터입니다."],
            ["코펜하겐 카드는 사는 게 이득인가요?",
             "24시간 589 DKK입니다. 티볼리 210 DKK와 로젠보리·국립박물관을 함께 보면 본전을 넘고, 공항 교통도 포함입니다. 산책 위주라면 30 DKK 교통권으로 충분합니다."],
            ["겨울에 티볼리가 열리나요?",
             "크리스마스 시즌으로 2026년 11월 13일~2027년 1월 3일 엽니다. 12월 24일은 닫고, 입장 210 DKK·승차권 229 DKK가 따로입니다."],
            ["스톡홀름 공항은 어떻게 나가나요?",
             "아를란다 익스프레스 340 SEK·18분, 플리그부사르나 버스 129 SEK·40분, 통근열차 약 200 SEK·38분입니다. SL 패스로는 통근열차를 탈 수 없습니다."],
        ],
    },
    {
        "slug": "overseas-rental-car-deposit-insurance-guide",
        "category": "준비물·경비",
        "navTitle": "해외 렌터카 보증금·면책보험 — 나라별 비교",
        "h1": "해외 렌터카, <em>보증금과 면책</em>부터 확인",
        "seoTitle": "해외 렌터카 보증금·면책보험 2026 — 독일 +300유로·일본 0엔·CDW 1,100엔 | 트립픽",
        "dek": "같은 차라도 보증금은 독일 +300유로, 노르웨이 +5,000크로네, 일본 0엔처럼 갈립니다. 일본은 면책보상 1,100엔으로도 NOC 2만~5만 엔이 남고, 괌은 자기부담 500달러에 면책보험 26.95달러가 붙습니다. 예약 전 확인할 것만 정리했습니다.",
        "desc": "해외 렌터카 보증금·면책보험 총정리. 국제면허 9,000원·1년, 보증금 독일·프랑스·이탈리아 +300유로, 영국 +300파운드, 노르웨이 +5,000크로네, 호주 신용 200·직불 500호주달러, 일본 0엔, 일본 CDW 1,100·안심 2,200엔, NOC 2만/5만 엔, 괌 500달러·26.95달러, 사이판 7.95달러. 2026-12-09 확인.",
        "keywords": "해외 렌터카, 렌터카 보증금, 렌터카 디파짓, 국제운전면허증, 렌터카 면책보험, CDW, 일본 렌터카 보험, NOC, 괌 렌터카, 렌터카 신용카드, 렌터카 주유 정책",
        "image": "images/v105/overseas-rental-car-deposit-insurance-guide.jpg",
        "ogImage": "images/og/v105-rental-og.jpg",
        "imageAlt": "공항 렌터카 카운터",
        "imageCredit": "사진: AutoRentals / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-adapter-nemotab", "cp-carrier-botn-20"],
        "related": ["international-driving-permit-guide", "japan-rental-car-etc-guide",
                    "usa-rental-car-insurance-guide", "southeast-asia-rental-car-license-guide",
                    "guam-saipan-rental-car-license-guide", "travel-insurance-guide"],
        "ctaTitle": "렌터카 예약 전 비교",
        "ctaText": "보증금과 자기부담금을 같은 표에 놓고, 카드 한도까지 확인한 뒤 예약하세요.",
        "fxNote": "2026-12-09 확인 · 경찰민원24·Sixt·Europcar 약관·타임즈카렌터카·알라모코리아",
        "faq": [
            ["국제운전면허증은 얼마이고 얼마나 유효한가요?",
             "수수료 9,000원, 유효기간은 발급일부터 1년입니다. 여권·한국 면허증·사진(3.5×4.5cm)을 준비하고, 운전할 때는 국제면허·한국면허·여권 3종을 함께 소지해야 합니다."],
            ["렌터카 보증금은 얼마나 잡히나요?",
             "나라마다 다릅니다. 독일·프랑스·이탈리아·오스트리아는 대여료에 +300유로, 영국 +300파운드, 노르웨이 +5,000크로네, 스위스 +300CHF, 호주는 신용 200·직불 500호주달러, 일본은 0원입니다."],
            ["체크카드로 보증금을 잡을 수 있나요?",
             "대부분 안 됩니다. 주운전자 본인 명의의 실물 신용카드가 필요하고, 체크·직불·선불카드는 거절되거나 계좌 잔액을 묶습니다. 한도는 보증금과 대여료를 합친 금액보다 커야 합니다."],
            ["일본 렌터카 보험은 어디까지 들어야 하나요?",
             "면책보상 1,100엔은 대물·차량 각 5만 엔만 없애고 NOC(2만~5만 엔)는 남깁니다. NOC까지 없애려면 2,200엔짜리 상위 보상을 넣어야 합니다."],
            ["괌 렌터카 자기부담은 얼마인가요?",
             "CDW를 넣어도 500달러가 남습니다. 0원으로 만들려면 하루 26.95달러(사이판 7.95달러)짜리 면책보험을 추가해야 합니다. 캐나다는 500~1,000캐나다달러에 하루 4.99달러입니다."],
        ],
    },
]

BACK = {
    "fukuoka-2n3d-budget-course-guide": ["nagasaki-2n3d-tram-hashima-guide"],
    "hiroshima-miyajima-2n3d-guide": ["nagasaki-2n3d-tram-hashima-guide"],
    "kumamoto-aso-mount-kurokawa-onsen-course": ["nagasaki-2n3d-tram-hashima-guide"],
    "japan-small-cities-comparison": ["nagasaki-2n3d-tram-hashima-guide"],
    "japan-ic-card": ["nagasaki-2n3d-tram-hashima-guide"],
    "japan-travel-tips-2026-essentials-guide": ["nagasaki-2n3d-tram-hashima-guide"],
    "okinawa-3n4d-course": ["ishigaki-miyakojima-4n5d-guide"],
    "okinawa-churaumi-northern-course": ["ishigaki-miyakojima-4n5d-guide"],
    "okinawa-kerama-snorkeling-ferry-tokashiki-guide": ["ishigaki-miyakojima-4n5d-guide"],
    "okinawa-winter-whale-watching-course": ["ishigaki-miyakojima-4n5d-guide"],
    "okinawa-kokusai-street-senagajima-guide": ["ishigaki-miyakojima-4n5d-guide"],
    "okinawa-travel-tips-weather-driving-guide": ["ishigaki-miyakojima-4n5d-guide"],
    "mongolia-ulaanbaatar-terelj-gobi-4n5d-course": ["uzbekistan-tashkent-samarkand-bukhara-5n6d-guide"],
    "turkey-istanbul-cappadocia-guide": ["uzbekistan-tashkent-samarkand-bukhara-5n6d-guide"],
    "egypt-cairo-luxor-tour-guide": ["uzbekistan-tashkent-samarkand-bukhara-5n6d-guide"],
    "dubai-stopover-3n4d-guide": ["uzbekistan-tashkent-samarkand-bukhara-5n6d-guide"],
    "visa-free-stay-duration-guide": ["uzbekistan-tashkent-samarkand-bukhara-5n6d-guide"],
    "overseas-trip-budget-tiers-guide": ["uzbekistan-tashkent-samarkand-bukhara-5n6d-guide"],
    "norway-fjords-flam-bergen-oslo-course": ["nordic-copenhagen-stockholm-6n8d-guide"],
    "nordic-iceland-aurora-ringroad": ["nordic-copenhagen-stockholm-6n8d-guide"],
    "rovaniemi-aurora-santa-3n4d-guide": ["nordic-copenhagen-stockholm-6n8d-guide"],
    "europe-train-eurail-vs-point": ["nordic-copenhagen-stockholm-6n8d-guide"],
    "europe-ees-etias-guide": ["nordic-copenhagen-stockholm-6n8d-guide"],
    "swiss-travel-pass-vs-half-fare-guide": ["nordic-copenhagen-stockholm-6n8d-guide"],
    "international-driving-permit-guide": ["overseas-rental-car-deposit-insurance-guide"],
    "japan-rental-car-etc-guide": ["overseas-rental-car-deposit-insurance-guide"],
    "usa-rental-car-insurance-guide": ["overseas-rental-car-deposit-insurance-guide"],
    "southeast-asia-rental-car-license-guide": ["overseas-rental-car-deposit-insurance-guide"],
    "guam-saipan-rental-car-license-guide": ["overseas-rental-car-deposit-insurance-guide"],
    "travel-insurance-guide": ["overseas-rental-car-deposit-insurance-guide"],
}

EXTRA = {
    "nagasaki-2n3d-tram-hashima-guide": {"hub": None, "regions": ["jp"], "tags": ["2박3일", "온천"], "stayRegions": []},
    "ishigaki-miyakojima-4n5d-guide": {"hub": None, "regions": ["jp"], "tags": ["섬", "4박5일"], "stayRegions": ["okinawa"]},
    "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide": {"hub": None, "regions": ["etc"], "tags": ["중앙아시아", "5박6일"], "stayRegions": []},
    "nordic-copenhagen-stockholm-6n8d-guide": {"hub": None, "regions": ["etc"], "tags": ["북유럽", "6박8일"], "stayRegions": []},
    "overseas-rental-car-deposit-insurance-guide": {"hub": None, "regions": ["etc"], "tags": ["렌터카", "준비"], "stayRegions": []},
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v105pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v105pre")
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
    if not (DATA / "guide_extra.json.bak-v105pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v105pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 오키나와 허브에 이시가키·미야코 글을 넣는다(허브 → 글 내부 링크)
    hp = DATA / "city_hubs.json"
    data = json.loads(hp.read_text(encoding="utf-8"))
    for hub in data["cities"]:
        if hub["slug"] == "okinawa":
            lst = hub.setdefault("guides", [])
            if "ishigaki-miyakojima-4n5d-guide" not in lst:
                lst.insert(0, "ishigaki-miyakojima-4n5d-guide")
    hp.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    by = {x["slug"]: x for x in g["guides"]}
    for item in NEW:
        s = item["slug"]
        back = [r for r in by[s]["related"] if s in (by[r].get("related") or [])]
        print(f"  · {s} | related {len(by[s]['related'])} · 양방향 {len(back)} · faq {len(item['faq'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
