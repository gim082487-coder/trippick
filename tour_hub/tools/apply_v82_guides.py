#!/usr/bin/env python3
"""v82: 신규 가이드 8편의 guides.json·guide_extra.json 항목을 추가하고 related 역링크를 건다.

    python3 tools/apply_v82_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-01"

NEW = [
    {
        "slug": "kanazawa-shirakawago-toyama-alpine-course",
        "category": "일본",
        "navTitle": "가나자와·시라카와고·다테야마 3박4일",
        "h1": "알펜루트는 <em>12월 1일 지금 닫혀 있습니다</em>",
        "seoTitle": "가나자와·시라카와고·다테야마 알펜루트 3박4일 — 시라카와고 버스 2,900엔·겐로쿠엔 320엔 | 트립픽",
        "dek": "알펜루트 2026 시즌은 11월 30일 끝났고 2027년 4월 중순 재개입니다. 시라카와고 버스는 12월 1일부터 2,900엔, 겐로쿠엔+성 공통권은 500엔, 오기자와~무로도 왕복은 12,300엔입니다.",
                "desc": "가나자와·시라카와고·다테야마 알펜루트 3박4일을 2026년 공식 요금으로 정리했습니다. 알펜루트 시즌, 구간 운임, 도야마·나가노 입구 비교, 호쿠리쿠 패스 3종, 겐로쿠엔 320엔, 12월 1일 인상된 시라카와고 버스 2,900엔, 2인 예산까지.",
        "keywords": "알펜루트 요금, 다테야마 구로베 알펜루트 시즌, 시라카와고 버스 요금, 가나자와 겐로쿠엔 입장료, 호쿠리쿠 아치패스, 시라카와고 라이트업 2027, 오기자와 무로도 왕복, 가나자와 3박4일",
        "image": "images/v82/kanazawa-shirakawago-toyama-alpine-course.jpg",
        "ogImage": "images/og/v82-kanazawa-og.jpg",
        "imageAlt": "눈이 덮인 겐로쿠엔 정원의 등롱과 소나무",
        "imageCredit": "사진: tab2_dawa / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["jp-esim-usimsa-3d", "cp-carrier-botn-20", "cp-adapter-nemotab"],
        "related": ["nagoya-ghibli-shirakawago-takayama-course", "japan-shinkansen-jr-pass-guide",
                    "japan-shinkansen-smart-ex-luggage-guide", "japan-ic-card",
                    "japan-winter-clothing", "japan-ryokan-onsen-etiquette-budget"],
        "ctaTitle": "호쿠리쿠 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 고마쓰·도야마 항공과 가나자와·다카야마 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 832.33원(2026-12-01 고시)",
        "faq": [
            ["알펜루트는 지금 탈 수 있나요?",
             "아닙니다. 2026 시즌은 4월 15일 개통해 11월 30일 끝났고, 다음 개통은 2027년 4월 중순입니다. 다테야마역~오기자와 구간은 겨울에 전 구간 휴업합니다."],
            ["오기자와에서 무로도까지 왕복 얼마인가요?",
             "성인 12,300엔, 어린이 6,150엔입니다. 편도는 6,850엔이고, 다테야마역~오기자와는 편도 10,940엔·왕복 19,680엔입니다."],
            ["시라카와고 버스 요금이 올랐나요?",
             "2026년 12월 1일부터 다카야마~시라카와고와 시라카와고~가나자와가 각각 2,900엔, 다카야마~가나자와 직행이 4,400엔입니다. 이전보다 100~200엔 올랐습니다."],
            ["겐로쿠엔과 가나자와성을 같이 보면 얼마인가요?",
             "따로 내면 320엔+320엔=640엔이지만, '겐로쿠엔+1 이용권'이 500엔입니다. 65세 이상은 증명서를 내면 둘 다 무료입니다."],
            ["호쿠리쿠 아치패스는 언제 이득인가요?",
             "도쿄~가나자와를 왕복하고 가나자와~도야마까지 쓰면 35,000엔(7일)이 개별 발권보다 쌉니다. 알펜루트 본체와 노히버스는 포함되지 않습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "aomori-hakodate-tohoku-winter-course",
        "category": "일본",
        "navTitle": "아오모리·하코다테 도호쿠 3박4일",
        "h1": "도쿄에서 하코다테까지 <em>3시간 57분</em>",
        "seoTitle": "아오모리·하코다테 3박4일 — 신칸센 24,200엔·패스 40,000엔·로프웨이 1,800엔 | 트립픽",
        "dek": "도쿄~신하코다테호쿠토는 최속 3시간 57분·24,200엔, JR East-South Hokkaido 패스는 2026년 3월부터 40,000엔입니다. 하코다테산 로프웨이는 왕복 1,800엔, 겨울 상행 막차 20시 30분입니다.",
        "desc": "아오모리·하코다테 3박 4일을 2026년 공식 요금으로 계산했습니다. 하야부사 요금과 소요, 패스 2종 비교, 하코다테라이너 470엔, 로프웨이·고료카쿠타워·와랏세 요금, 겨울 산길 폐쇄, 오누마 반나절, 2인 예산까지.",
        "keywords": "하코다테 신칸센 요금, 도쿄 하코다테 4시간, JR East-South Hokkaido 패스, 하코다테산 로프웨이, 고료카쿠타워 입장료, 네부타 와랏세, 아오모리 겨울 여행, 하코다테 3박4일",
        "image": "images/v82/aomori-hakodate-tohoku-winter-course.jpg",
        "ogImage": "images/og/v82-hakodate-og.jpg",
        "imageAlt": "하코다테산에서 내려다본 하코다테 야경",
        "imageCredit": "사진: Satellizer / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["jp-esim-usimsa-3d", "cp-neckpillow-rango", "cp-compress-urbantrip"],
        "related": ["sapporo-hokkaido-3n4d-winter", "hokkaido-asahikawa-noboribetsu-winter-course",
                    "sapporo-snow-festival-2027-guide", "japan-winter-clothing",
                    "japan-shinkansen-jr-pass-guide", "japan-ic-card"],
        "ctaTitle": "하코다테 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 하코다테·아오모리 항공과 모토마치 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 832.33원(2026-12-01 고시)",
        "faq": [
            ["도쿄에서 하코다테까지 얼마나 걸리나요?",
             "하야부사로 3시간 57분~4시간 27분입니다. 종점은 하코다테역이 아니라 신하코다테호쿠토역이라, 하코다테라이너로 20분(470엔) 더 타야 합니다."],
            ["패스는 얼마인가요?",
             "JR East-South Hokkaido 패스가 2026년 3월 14일부터 40,000엔(6일)입니다. 센다이에서 출발하면 JR Tohoku-South Hokkaido 패스 32,000엔으로 충분합니다."],
            ["하코다테산 로프웨이 요금과 막차는?",
             "왕복 1,800엔(편도 1,200엔)이고, 10월 1일~4월 19일은 상행 막차가 20시 30분입니다. 12월 31일~1월 3일은 17시 30분으로 당겨집니다."],
            ["겨울에 차로 하코다테산에 올라갈 수 있나요?",
             "아닙니다. 등산도로가 2026년 11월 9일 11시부터 2027년 4월 12일 11시까지 동절기 폐쇄입니다. 겨울에는 로프웨이만 답입니다."],
            ["아이와 함께 가면 패스가 이득인가요?",
             "6~11세는 어른의 반액입니다. 도쿄 왕복이면 성인 40,000엔, 어린이 20,000엔이고, 개별 발권(왕복 48,400엔)보다 쌉니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "dubrovnik-split-plitvice-croatia-course",
        "category": "유럽",
        "navTitle": "크로아티아 두브로브니크·스플리트·플리트비체 5박6일",
        "h1": "성벽은 <em>40유로에서 20유로</em>로 내려갔습니다",
        "seoTitle": "크로아티아 5박6일 — 두브로브니크 성벽 20유로(12월)·플리트비체 10유로·패스 40유로 | 트립픽",
        "dek": "두브로브니크 성벽은 2026년 11월 30일까지 40유로, 12월 1일부터 20유로입니다. 플리트비체는 11~12월 10유로, 6~9월 40유로. 쿠나는 없어졌고 유로만 씁니다.",
        "desc": "크로아티아 두브로브니크·스플리트·플리트비체 5박 6일을 2026년 공식 요금으로 정리했습니다. 성벽·두브로브니크 패스 계절 요금, 플리트비체 1일·2일권, 공항 셔틀 10유로, 스플리트~두브로브니크 버스와 카타마란 시즌, 2인 예산까지.",
        "keywords": "두브로브니크 성벽 입장료, 두브로브니크 패스, 플리트비체 입장료 2026, 크로아티아 유로, 스플리트 두브로브니크 버스, 두브로브니크 5박6일, 크로아티아 여행 경비",
        "image": "images/v82/dubrovnik-split-plitvice-croatia-course.jpg",
        "ogImage": "images/og/v82-croatia-og.jpg",
        "imageAlt": "두브로브니크 구시가와 성벽, 붉은 지붕",
        "imageCredit": "사진: donald judge / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-carrier-botn-20", "cp-waterproof-sinji"],
        "related": ["italy-rome-florence-venice", "eastern-europe-prague-vienna-budapest",
                    "europe-train-eurail-vs-point", "europe-pickpocket-tax-refund-guide",
                    "europe-ees-etias-guide", "europe-shopping-tax-refund"],
        "ctaTitle": "크로아티아 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 두브로브니크 인·스플리트 아웃 항공과 구시가 숙소를 함께 비교합니다.",
        "fxNote": "유로 기준 · 1유로 = 1,447.18원(2026-12-01 고시)",
        "faq": [
            ["12월에 성벽 입장료가 얼마인가요?",
             "성인 20유로, 7~18세 5유로입니다. 2026년 11월 30일까지는 40유로·15유로였고, 12월 1일부터 동절기 요금이 적용됩니다."],
            ["두브로브니크 패스를 사야 하나요?",
             "12월에는 성벽 단독이 20유로, 24시간 패스가 40유로입니다. 박물관 2곳(각 10유로 안팎)과 시내버스를 쓸 계획이면 패스가 이득이고, 성벽만 걸으면 단독이 낫습니다."],
            ["플리트비체 입장료는 얼마인가요?",
             "2026년 성인 1일권이 1~3월·11~12월 10유로, 4~5월·10월 23유로, 6~9월 40유로(16시 이후 25유로)입니다. 전기보트와 파노라마 열차가 포함됩니다."],
            ["겨울에 스플리트에서 두브로브니크로 배를 탈 수 있나요?",
             "없습니다. 여객 카타마란은 4~10월만 다니고, 11월부터 4월까지는 버스가 유일합니다. 버스는 15~30유로, 3시간 45분~4시간 30분입니다."],
            ["쿠나를 환전해야 하나요?",
             "아닙니다. 크로아티아는 2023년부터 유로를 쓰고 쿠나는 통화가 아닙니다. 남은 쿠나가 있다면 은행에서 유로로 바꿔야 합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "norway-fjords-flam-bergen-oslo-course",
        "category": "유럽",
        "navTitle": "노르웨이 오슬로·플롬·베르겐 4박5일",
        "h1": "같은 피오르드가 <em>359크로네와 2,698크로네</em>로 갈립니다",
        "seoTitle": "노르웨이 피오르드 4박5일 — 베르겐선 359크로네·플롬산악열차 538·크루즈 550 | 트립픽",
        "dek": "오슬로~베르겐 베르겐선은 조기 예약 시 359크로네부터, 임박하면 600~1,200크로네입니다. 플롬산악열차 538크로네, 네뢰이피오르드 크루즈 550크로네, 플뢰이바넨 겨울 왕복 145크로네.",
        "desc": "노르웨이 오슬로·플롬·베르겐 4박 5일을 2026년 요금으로 계산했습니다. 베르겐선 등급과 요금, 플롬산악열차, 네뢰이피오르드 크루즈, 노르웨이 인 어 너트셸 패키지와 직접 예약 비교, 플뢰이바넨·오슬로패스, 2인 예산까지.",
        "keywords": "베르겐선 요금, 오슬로 베르겐 기차, 플롬산악열차 가격, 네뢰이피오르드 크루즈, 노르웨이 인 어 너트셸, 플뢰이바넨 요금, 오슬로패스 2026, 노르웨이 4박5일",
        "image": "images/v82/norway-fjords-flam-bergen-oslo-course.jpg",
        "ogImage": "images/og/v82-norway-og.jpg",
        "imageAlt": "플롬 마을과 네뢰이피오르드의 물빛",
        "imageCredit": "사진: Harvey Barrison / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-umbrella-crocodile", "cp-carrier-botn-20", "cp-powerbank-spidy"],
        "related": ["swiss-travel-pass-vs-half-fare-guide", "europe-night-train-ryanair-guide",
                    "europe-switzerland-italy-rail-luggage-guide", "europe-christmas-market-winter-course",
                    "europe-ees-etias-guide", "italy-9d-packages"],
        "ctaTitle": "노르웨이 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 오슬로 인·베르겐 아웃 항공과 플롬 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "크로네 기준 · 1크로네 = 135.06원(2026-12-01 고시)",
        "faq": [
            ["오슬로에서 베르겐까지 기차 요금은?",
             "동적 요금제라 날짜·구매 시점에 따라 다릅니다. 몇 주 전에 사는 로우페어가 359크로네부터이고, 임박하면 600~1,200크로네입니다. 플렉스·환불권은 더 비쌉니다."],
            ["플롬산악열차는 얼마인가요?",
             "뮈르달~플롬 편도 538크로네, 왕복 675크로네입니다(노르웨이 베스트 왕복 900크로네). 20km를 55분에 내려가며 표고 860m를 떨어뜨립니다."],
            ["네뢰이피오르드 크루즈 요금과 겨울 시간은?",
             "성인 편도 550크로네, 왕복 815크로네입니다. 겨울(10월 16일~12월 31일)에는 플롬 14시 20분, 구드방엔 11시 30분 하루 한 편씩만 뜹니다."],
            ["패키지와 직접 예약 중 무엇이 싼가요?",
             "직접 끊으면 1인 1,800~2,100크로네, 패키지는 2,698크로네부터입니다. 차이는 연결 보장 값이라, 다음 날 일정이 빡빡하면 패키지가 편합니다."],
            ["베르겐 플뢰이바넨 겨울 요금은?",
             "10월 1일~12월 31일, 1월 1일~3월 31일은 왕복 성인 145크로네·편도 80크로네입니다. 여름에는 왕복 200~220크로네로 올라갑니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "seoul-lotteworld-everland-ticket-transfer-guide",
        "category": "국내",
        "navTitle": "에버랜드·롯데월드·한국민속촌·서울스카이 비교",
        "h1": "에버랜드는 <em>12월이 16,000원</em> 쌉니다",
                "seoTitle": "에버랜드·롯데월드 입장료 2026 — 55,000원·온라인 46,900원·Q-PASS | 트립픽",
        "dek": "에버랜드 종일권은 10월 71,000원, 11월 65,000원, 12월 55,000원입니다. 롯데월드는 정가 67,000원이지만 당일 온라인 예매가 46,900원, 한국민속촌은 대중교통 17,000원, 서울스카이는 33,000원입니다.",
        "desc": "에버랜드·롯데월드·한국민속촌·서울스카이를 2026년 12월 기준 실제 지불 가격으로 비교했습니다. 월별 정가와 할인, Plan-it·매직패스·Q-PASS, 광역버스 3,200원과 셔틀 12,000원, 주차, 겨울 운휴까지.",
        "keywords": "에버랜드 입장료 2026, 에버랜드 12월 가격, 롯데월드 종합이용권, 롯데월드 온라인 할인, 매직패스 가격, 한국민속촌 입장료, 서울스카이 입장권, 에버랜드 셔틀버스",
        "image": "images/v82/seoul-lotteworld-everland-ticket-transfer-guide.jpg",
        "ogImage": "images/og/v82-themepark-og.jpg",
        "imageAlt": "에버랜드 매직트리와 겨울 조명",
        "imageCredit": "사진: Wikiwater2020 / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": "seoul",
        "tours": [],
        "essentials": ["cp-powerbank-spidy", "cp-carrier-botn-20", "cp-umbrella-crocodile"],
        "related": ["tokyo-disney-parks", "osaka-usj-winter-super-nintendo-guide",
                    "seoul-seongsu-bukchon-1d", "seoul-yeouido-hannam-seongsu-2n3d-course",
                    "gangwon-ski", "busan-haeundae-gwangalli-2d"],
        "ctaTitle": "서울 숙소와 입장권을 한 번에",
        "ctaText": "잠실·강남 숙소와 에버랜드·롯데월드 입장권을 같은 날짜 기준으로 비교합니다.",
        "fxNote": "원화 기준 · 2026-12-01 확인",
        "faq": [
            ["에버랜드 12월 입장료는 얼마인가요?",
             "종일권이 대인·청소년 55,000원, 소인·경로 45,000원입니다. 11월은 65,000원·55,000원, 10월은 71,000원·61,000원이었습니다."],
            ["롯데월드를 가장 싸게 가는 방법은?",
             "당일 온라인·모바일 예매가 성인 46,900원입니다. 매표소 정가 67,000원보다 20,100원 쌉니다. 제휴카드를 쓰면 32,500원까지 내려갑니다."],
            ["매직패스는 입장권에 포함되나요?",
             "아닙니다. 별도 상품이고 롯데월드 앱에서만 팝니다. Light 54,000원, Standard A·B 65,000원, Premium 80,000원입니다."],
            ["한국민속촌은 얼마인가요?",
             "정가가 주중 37,000원·주말 39,000원이고, 대중교통 이용자는 17,000원, 외국인은 22,000원(2026년까지), 한복 착용자는 19,000원입니다. 할인은 중복되지 않습니다."],
            ["에버랜드에 대중교통으로 가려면?",
             "강남·신논현에서 5002번, 서울역·명동에서 4105번, 잠실·수서에서 5700번이 3,200원입니다. 기흥역에서 에버라인 1,750원, 역에서 정문까지 무료 셔틀도 있습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "japan-drugstore-matsukiyo-donki-shopping-guide",
        "category": "일본",
        "navTitle": "일본 드럭스토어 4곳 비교 (돈키·마츠키요·츠루하·선드럭)",
        "h1": "면세는 이제 <em>출국 후 환급</em>입니다",
        "seoTitle": "일본 드럭스토어 면세 2026 — 11월 1일 환급 방식·5,000엔·돈키 쿠폰 5~7% | 트립픽",
        "dek": "2026년 11월 1일부터 세금 포함으로 사고 출국 때 환급받습니다. 최저 5,000엔(세전), 소모품 포장·50만 엔 한도 폐지. 돈키 쿠폰은 11,000엔 5%·33,000엔 7%, 마츠키요는 3·5·7%입니다.",
        "desc": "일본 드럭스토어 돈키호테·마츠키요·츠루하·선드럭을 2026년 11월 제도 개편 기준으로 비교했습니다. 환급 방식과 기한, 5,000엔 기준, 쿠폰 조건과 중복 규칙, 30,000엔 계산 예시, 봉투값, 한국 반입 제한 성분까지.",
        "keywords": "일본 면세 2026, 리펀드 방식, 일본 드럭스토어 면세, 돈키호테 쿠폰, 마츠키요 쿠폰, 일본 면세 5000엔, 감기약 반입 금지, 일본 쇼핑",
        "image": "images/v82/japan-drugstore-matsukiyo-donki-shopping-guide.jpg",
        "ogImage": "images/og/v82-drugstore-og.jpg",
        "imageAlt": "일본 마쓰모토키요시 드럭스토어 매장",
        "imageCredit": "사진: Mr.ちゅらさん / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "osaka",
        "tours": [],
        "essentials": ["jp-esim-usimsa-3d", "cp-luggagescale-homeplanet", "cp-carrier-natgeo-28"],
        "related": ["japan-donki-tax-free-guide", "japan-souvenir-list",
                    "korea-tax-free-overseas-card-dcc-guide", "airport-checkin-customs-guide",
                    "europe-shopping-tax-refund", "japan-esim"],
        "ctaTitle": "일본 쇼핑 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 도쿄·오사카 항공과 면세점 인근 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 832.33원(2026-12-01 고시)",
        "faq": [
            ["2026년 11월부터 면세가 어떻게 바뀌었나요?",
             "매장에서 세금을 빼는 방식이 끝나고, 세금 포함 가격으로 산 뒤 출국할 때 세관 확인을 거쳐 소비세 상당액을 환급받는 '리펀드 방식'이 됐습니다."],
            ["면세 최저 금액은 얼마인가요?",
             "같은 날 같은 매장에서 세전 5,000엔 이상입니다. 일반 물품과 소모품을 합산하고, 소모품 50만 엔 상한과 전용 포장 의무는 폐지됐습니다."],
            ["돈키호테 쿠폰은 얼마부터인가요?",
             "세금 포함 11,000엔 이상이면 5%, 33,000엔 이상이면 7%입니다. 면세 회계에서만 쓸 수 있고 다른 할인·majica와 중복되지 않습니다."],
            ["환급은 언제, 어떻게 받나요?",
             "구매일부터 90일 안에 출국해 공항 키오스크나 Visit Japan Web으로 세관 확인을 받고, 대행사 사이트에 180일 안에 수령 방법을 등록합니다. PPIH는 자체 환급 수수료를 받지 않습니다."],
            ["일본 감기약을 한국에 가져가도 되나요?",
             "노스카핀·코타르닌이 든 종합감기약은 반입이 제한되고, 디히드로코데인은 마약류라 처방이 필요합니다. 성분표를 확인하고, 애매한 약은 따로 계산하세요."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "malaysia-penang-ipoh-langkawi-course",
        "category": "동남아",
        "navTitle": "말레이시아 페낭·이포·랑카위 4박5일",
        "h1": "랑카위로 가는 배는 <em>하루 세 편</em>뿐입니다",
        "seoTitle": "말레이시아 4박5일 — ETS 48링깃·페낭힐 40링깃·랑카위 스카이캡 55~87링깃 | 트립픽",
        "dek": "KL→이포 ETS는 48~54링깃·2시간, 페낭힐 외국인 왕복 40링깃, 랑카위 스카이캡은 55~87링깃입니다. 랑카위 페리는 2026년 3월부터 하루 3편, 페낭에서는 비행기 35분이 답입니다.",
        "desc": "말레이시아 페낭·이포·랑카위 4박 5일을 2026년 요금으로 정리했습니다. ETS 등급별 운임과 예약 규칙, 페낭 페리 2링깃, 페낭힐 요금·운행, 랑카위 페리 감편과 외국인 요금, 스카이캡 가격 편차와 정기점검, 2인 예산까지.",
        "keywords": "말레이시아 ETS 요금, 쿠알라룸푸르 이포 기차, 페낭힐 케이블카 가격, 랑카위 스카이캡 요금, 랑카위 페리, 페낭 랑카위 비행기, 말레이시아 4박5일",
        "image": "images/v82/malaysia-penang-ipoh-langkawi-course.jpg",
        "ogImage": "images/og/v82-malaysia-og.jpg",
        "imageAlt": "랑카위 섬과 바다, 케이블카 상부역",
        "imageCredit": "사진: Marufish / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-carrier-botn-20", "cp-compress-urbantrip"],
        "related": ["malaysia-kuala-lumpur-2n3d-guide", "singapore-3n4d-course-budget",
                    "thailand-cities-comparison-guide", "vietnam-4cities-comparison-guide",
                    "bali-driver-nusa-penida-guide"],
        "ctaTitle": "말레이시아 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 쿠알라룸푸르·페낭 항공과 조지타운·랑카위 숙소를 함께 비교합니다.",
        "fxNote": "링깃 기준 · 1링깃 = 321.85원(2026-12-01 고시)",
        "faq": [
            ["KL에서 이포까지 기차 요금은?",
             "ETS 기준 48~54링깃, 2시간~2시간 34분입니다. 등급과 날짜에 따라 35~68링깃까지 벌어지고, 온라인 판매는 출발 15분 전에 닫힙니다."],
            ["페낭힐 케이블카 외국인 요금은?",
             "성인 왕복 40링깃(노멀 레인), 80링깃(익스프레스 레인)입니다. 어린이 20·40링깃, 시니어 30·60링깃이고, 상행 막차는 22시입니다."],
            ["랑카위 스카이캡은 얼마인가요?",
             "공식 안내는 외국인 성인 표준 55링깃이지만, 2026년 온라인 예약 페이지는 87링깃을 받습니다. 유리바닥 102~105링깃, 360도 135~155링깃이고, 스카이브릿지는 +6링깃입니다."],
            ["랑카위에 배로 가려면 어디서 타나요?",
             "쿠알라 페를리스(1시간 15분, 외국인 45링깃) 또는 쿠알라 케다(1시간 45분, 55링깃)입니다. 2026년 3월부터 하루 3편 안팎이라 배 시간에 맞춰 기차를 잡아야 합니다."],
            ["페낭에서 랑카위로 배가 있나요?",
             "2026년에는 페낭~랑카위 직항 여객선이 없습니다. 비행기로 35분이 가장 빠르고, 배로 가려면 본토 쿠알라 페를리스까지 육로로 나가야 합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "usa-sanfrancisco-yosemite-monterey-course",
        "category": "유럽·장거리",
        "navTitle": "미국 샌프란시스코·요세미티·몬터레이 4박5일",
        "h1": "요세미티는 <em>예약 없이</em> 들어가고, 대신 1인 $100",
        "seoTitle": "샌프란시스코·요세미티·몬터레이 4박5일 — 요세미티 비거주자 $100·알카트라즈 $47.95 | 트립픽",
        "dek": "2026년 요세미티는 차량 예약제가 없습니다. 대신 비거주자 16세 이상 1인 100달러가 붙어 2인이면 235달러, 3인 이상은 250달러 패스가 쌉니다. 알카트라즈 47.95달러, 뮤니 2.85달러, BART 11.15달러.",
        "desc": "미국 샌프란시스코·요세미티·몬터레이 4박 5일을 2026년 공식 요금으로 계산했습니다. 요세미티 예약 폐지와 비거주자 요금, 인원별 비교, 알카트라즈 투어, 뮤니·BART·클리퍼, 수족관 65달러와 17마일 드라이브, 2인 예산까지.",
        "keywords": "요세미티 예약 2026, 요세미티 입장료 비거주자, 알카트라즈 티켓 가격, 샌프란시스코 뮤니 요금, BART 공항 요금, 몬터레이 수족관 입장료, 17마일 드라이브, 미국 서부 4박5일",
        "image": "images/v82/usa-sanfrancisco-yosemite-monterey-course.jpg",
        "ogImage": "images/og/v82-usa-og.jpg",
        "imageAlt": "샌프란시스코 금문교 전경",
        "imageCredit": "사진: Daniel L. Lu / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-carrier-natgeo-28", "cp-neckpillow-rango", "cp-powerbank-spidy"],
        "related": ["new-york-4n5d-course-budget", "hawaii-oahu-5n7d-course",
                    "usa-rental-car-insurance-guide", "travel-card-fees-comparison",
                    "hawaii-island-hopping-guide", "travel-insurance-guide"],
        "ctaTitle": "미국 서부 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 샌프란시스코 항공과 요세미티·몬터레이 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "달러 기준 · US$1 = 1,328.02원(2026-12-01 고시)",
        "faq": [
            ["요세미티는 2026년에 예약이 필요한가요?",
             "필요 없습니다. 2026년에는 날짜·시간대 예약제를 시행하지 않고, 여름 성수기와 파이어폴 기간에도 예약 없이 입장합니다. 입장료는 따로 냅니다."],
            ["비거주자 요금은 얼마인가요?",
             "차량 35달러에 16세 이상 1인당 100달러가 더 붙습니다. 2인이면 235달러, 3인 이상이면 250달러짜리 비거주자 아메리카 더 뷰티풀 패스가 더 쌉니다."],
            ["알카트라즈 티켓은 얼마이고 언제 예약하나요?",
             "데이 투어 성인 47.95달러, 5~11세 29.15달러, 62세 이상 45.15달러입니다. 90일 전부터 판매하고 성수기에는 2~3주 전에 매진됩니다."],
            ["샌프란시스코 시내 교통은 얼마인가요?",
             "뮤니 단일 승차가 클리퍼 2.85달러·현금 3.00달러이고 120분 환승이 됩니다. 공항에서 시내까지 BART는 편도 11.15달러입니다."],
            ["몬터레이 수족관과 17마일 드라이브는?",
             "수족관은 성인 65달러(온라인만), 5~17세·70세 이상 50달러입니다. 17마일 드라이브는 차량 12.50달러이고, 페블비치 리조트 식당에서 35달러 이상 쓰면 환급됩니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "kanazawa-shirakawago-toyama-alpine-course": {
        "hub": None, "regions": [], "tags": ["교통패스", "숙소"],
        "takeaway": "알펜루트 2026 시즌은 11월 30일 종료, 2027년 4월 중순 재개. 시라카와고 버스는 12월 1일부터 2,900엔, 겐로쿠엔+성 공통권은 500엔입니다.",
        "facts": [["오기자와~무로도 왕복", "12,300엔"], ["시라카와고 버스", "2,900엔"]],
    },
    "aomori-hakodate-tohoku-winter-course": {
        "hub": None, "regions": [], "tags": ["교통패스", "겨울"],
        "takeaway": "도쿄~신하코다테호쿠토는 3시간 57분·24,200엔, JR East-South Hokkaido 패스는 40,000엔. 로프웨이는 왕복 1,800엔에 겨울 막차 20시 30분입니다.",
        "facts": [["도쿄→하코다테", "3시간 57분"], ["패스", "40,000엔"]],
    },
    "dubrovnik-split-plitvice-croatia-course": {
        "hub": None, "regions": [], "tags": ["경비", "숙소"],
        "takeaway": "성벽은 12월부터 20유로, 플리트비체는 11~12월 10유로. 크로아티아는 쿠나가 없고 유로만 씁니다.",
        "facts": [["성벽(12월)", "20유로"], ["플리트비체(12월)", "10유로"]],
    },
    "norway-fjords-flam-bergen-oslo-course": {
        "hub": None, "regions": [], "tags": ["교통패스", "경비"],
        "takeaway": "베르겐선은 조기 예약 359크로네부터, 플롬산악열차 538크로네, 크루즈 550크로네. 패키지는 2,698크로네부터입니다.",
        "facts": [["플롬산악열차", "538크로네"], ["크루즈 편도", "550크로네"]],
    },
    "seoul-lotteworld-everland-ticket-transfer-guide": {
        "hub": "seoul", "regions": [], "tags": ["예약", "경비"],
        "takeaway": "에버랜드 12월 종일권 55,000원, 롯데월드 당일 온라인 46,900원, 한국민속촌 대중교통 17,000원, 서울스카이 33,000원입니다.",
        "facts": [["에버랜드(12월)", "55,000원"], ["롯데월드 온라인", "46,900원"]],
    },
    "japan-drugstore-matsukiyo-donki-shopping-guide": {
        "hub": "osaka", "regions": [], "tags": ["선물", "경비"],
        "takeaway": "2026년 11월 1일부터 세금 포함으로 사고 출국 때 환급. 최저 5,000엔, 돈키 쿠폰은 11,000엔 5%·33,000엔 7%입니다.",
        "facts": [["면세 최저", "5,000엔"], ["돈키 쿠폰", "5~7%"]],
    },
    "malaysia-penang-ipoh-langkawi-course": {
        "hub": None, "regions": [], "tags": ["교통패스", "경비"],
        "takeaway": "KL~이포 ETS 48~54링깃, 페낭힐 40링깃, 스카이캡 55~87링깃. 랑카위 페리는 하루 3편으로 줄어 페낭에서는 비행기가 답입니다.",
        "facts": [["페낭힐", "40링깃"], ["스카이캡", "55~87링깃"]],
    },
    "usa-sanfrancisco-yosemite-monterey-course": {
        "hub": None, "regions": [], "tags": ["경비", "숙소"],
        "takeaway": "2026년 요세미티는 예약 없이 입장하지만 비거주자 16세 이상 1인 100달러가 붙습니다. 알카트라즈 47.95달러, 뮤니 2.85달러.",
        "facts": [["요세미티 비거주자", "1인 $100"], ["알카트라즈", "$47.95"]],
    },
}

BACK = {
    "nagoya-ghibli-shirakawago-takayama-course": "kanazawa-shirakawago-toyama-alpine-course",
    "japan-shinkansen-jr-pass-guide": "kanazawa-shirakawago-toyama-alpine-course",
    "japan-shinkansen-smart-ex-luggage-guide": "kanazawa-shirakawago-toyama-alpine-course",
    "japan-ic-card": "aomori-hakodate-tohoku-winter-course",
    "japan-winter-clothing": "aomori-hakodate-tohoku-winter-course",
    "sapporo-hokkaido-3n4d-winter": "aomori-hakodate-tohoku-winter-course",
    "sapporo-snow-festival-2027-guide": "aomori-hakodate-tohoku-winter-course",
    "hokkaido-asahikawa-noboribetsu-winter-course": "aomori-hakodate-tohoku-winter-course",
    "italy-rome-florence-venice": "dubrovnik-split-plitvice-croatia-course",
    "eastern-europe-prague-vienna-budapest": "dubrovnik-split-plitvice-croatia-course",
    "europe-train-eurail-vs-point": "dubrovnik-split-plitvice-croatia-course",
    "europe-pickpocket-tax-refund-guide": "dubrovnik-split-plitvice-croatia-course",
    "europe-ees-etias-guide": "dubrovnik-split-plitvice-croatia-course",
    "europe-shopping-tax-refund": "dubrovnik-split-plitvice-croatia-course",
    "venice-dolomites-northern-italy-course": "dubrovnik-split-plitvice-croatia-course",
    "swiss-travel-pass-vs-half-fare-guide": "norway-fjords-flam-bergen-oslo-course",
    "europe-night-train-ryanair-guide": "norway-fjords-flam-bergen-oslo-course",
    "europe-switzerland-italy-rail-luggage-guide": "norway-fjords-flam-bergen-oslo-course",
    "europe-christmas-market-winter-course": "norway-fjords-flam-bergen-oslo-course",
    "italy-9d-packages": "norway-fjords-flam-bergen-oslo-course",
    "osaka-usj-winter-super-nintendo-guide": "seoul-lotteworld-everland-ticket-transfer-guide",
    "tokyo-disney-parks": "seoul-lotteworld-everland-ticket-transfer-guide",
    "seoul-seongsu-bukchon-1d": "seoul-lotteworld-everland-ticket-transfer-guide",
    "seoul-yeouido-hannam-seongsu-2n3d-course": "seoul-lotteworld-everland-ticket-transfer-guide",
    "gangwon-ski": "seoul-lotteworld-everland-ticket-transfer-guide",
    "busan-haeundae-gwangalli-2d": "seoul-lotteworld-everland-ticket-transfer-guide",
    "japan-donki-tax-free-guide": "japan-drugstore-matsukiyo-donki-shopping-guide",
    "japan-souvenir-list": "japan-drugstore-matsukiyo-donki-shopping-guide",
    "korea-tax-free-overseas-card-dcc-guide": "japan-drugstore-matsukiyo-donki-shopping-guide",
    "airport-checkin-customs-guide": "japan-drugstore-matsukiyo-donki-shopping-guide",
    "japan-esim": "japan-drugstore-matsukiyo-donki-shopping-guide",
    "malaysia-kuala-lumpur-2n3d-guide": "malaysia-penang-ipoh-langkawi-course",
    "singapore-3n4d-course-budget": "malaysia-penang-ipoh-langkawi-course",
    "thailand-cities-comparison-guide": "malaysia-penang-ipoh-langkawi-course",
    "vietnam-4cities-comparison-guide": "malaysia-penang-ipoh-langkawi-course",
    "bali-driver-nusa-penida-guide": "malaysia-penang-ipoh-langkawi-course",
    "new-york-4n5d-course-budget": "usa-sanfrancisco-yosemite-monterey-course",
    "hawaii-oahu-5n7d-course": "usa-sanfrancisco-yosemite-monterey-course",
    "usa-rental-car-insurance-guide": "usa-sanfrancisco-yosemite-monterey-course",
    "travel-card-fees-comparison": "usa-sanfrancisco-yosemite-monterey-course",
    "hawaii-island-hopping-guide": "usa-sanfrancisco-yosemite-monterey-course",
    "travel-insurance-guide": "usa-sanfrancisco-yosemite-monterey-course",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v82pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v82pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        item = dict(item)
        item["read"] = 12
        item["related"] = [r for r in item["related"] if r in known]
        g["guides"].append(item)
    for src, dst in BACK.items():
        if src not in known:
            print("  ! 없는 가이드:", src)
            continue
        for x in g["guides"]:
            if x["slug"] == src:
                rel = x.setdefault("related", [])
                if dst in rel:
                    rel.remove(dst)
                # 가이드 페이지는 related 앞 5개만 렌더하므로 앞쪽에 넣는다
                rel.insert(1 if rel else 0, dst)
    for x in g["guides"]:
        rel = [r for r in (x.get("related") or []) if r in known]
        x["related"] = rel
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v82pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v82pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
