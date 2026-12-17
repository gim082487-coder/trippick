#!/usr/bin/env python3
"""v117: 신규 가이드 5편(469→474)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v117_guides.py

주제 선정 근거(기존 469편 슬러그·제목·키워드 전수 대조):
  · 독일 뮌헨·노이슈반슈타인·로맨틱가도 — 'germany/munich/neuschwanstein' 0건
  · 로스앤젤레스 3박4일 — 'los-angeles/LA' 0건(미서부 캐년·라스베이거스 일정 글과 역할 분리)
  · 트롬쇠 오로라 — 'tromso' 0건(아이슬란드 링로드·로바니에미와 별개 도시)
  · 케냐 마사이마라 사파리 — 'kenya/safari' 0건(이집트·모로코와 별개)
  · 샌프란시스코 3박4일 — 'san-francisco' 0건(가오슝·타이난은 기존 kaohsiung-tainan-3n4d-course 와 중복이라 제외)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-17"

NEW = [
    {
        "slug": "germany-munich-neuschwanstein-romantic-road-guide",
        "category": "유럽·장거리",
        "navTitle": "뮌헨·노이슈반슈타인 5박7일 — 성 21유로·바이에른권 47유로",
        "h1": "뮌헨 5박7일, <em>성</em> 하나에 21유로, 기차 하루에 47유로",
        "seoTitle": "뮌헨·노이슈반슈타인 5박7일 — 성 21유로·바이에른권 47유로 | 트립픽",
        "dek": "노이슈반슈타인성은 21유로에 예약 수수료 2.50유로, 18세 미만은 무료입니다. 뮌헨 공항에서 시내는 15.10유로, 퓌센·로맨틱가도는 바이에른권 47유로(2인)로 다닙니다.",
        "desc": "뮌헨·노이슈반슈타인 5박7일 정리. 성 21유로·수수료 2.50유로, 공항 S반 15.10유로, MVV 4.20유로, 바이에른권 1인 35·2인 47유로, 퓌센 버스 3유로, 도이칠란트티켓 63유로까지 2026년 공식 요금으로 계산.",
        "keywords": "뮌헨 여행, 노이슈반슈타인성 입장료, 뮌헨 5박7일, 로맨틱가도 기차, 바이에른권 가격, 뮌헨 공항 시내, 퓌센 가는 법, 독일 기차 여행, 도이칠란트티켓, 뮌헨 명소 입장료",
        "image": "images/v117/germany-munich-neuschwanstein-romantic-road-guide.jpg",
        "ogImage": "images/og/v117-munich-og.jpg",
        "imageAlt": "노이슈반슈타인성과 알프스 풍경",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "europe-train-eurail-vs-point", "europe-ees-etias-guide",
            "europe-night-train-ryanair-guide", "prague-3n4d-course-budget-guide",
            "switzerland-jungfrau-zermatt-pass", "italy-rome-florence-venice",
        ],
        "ctaTitle": "뮌헨 숙소·기차",
        "ctaText": "성 표는 온라인에서 먼저 팔립니다. 숙소를 중앙역 앞에 잡으면 퓌센·로맨틱가도 기차가 편합니다.",
        "fxNote": "2026-12-17 확인 · 바이에른 궁전관리국·MVV·DB 공식 요금 · 1유로 = 1,472.04원",
        "faq": [
            ["노이슈반슈타인성 표는 얼마인가요?",
             "성인 21유로에 온라인 예약 수수료 2.50유로가 붙어 23.50유로입니다. 18세 미만은 무료지만 무료권에도 수수료 2.50유로를 냅니다. 할인권은 20유로이고, 호엔슈방가우성은 23.50유로입니다."],
            ["표는 언제 사야 하나요?",
             "가능한 한 일찍 공식 온라인숍에서 사세요. 현장 티켓센터는 당일분만 팔고 오전에 매진되는 날이 많습니다. 전화·이메일 예약은 받지 않고, 교환·환불도 되지 않습니다."],
            ["뮌헨에서 성까지 어떻게 가나요?",
             "뮌헨 중앙역에서 퓌센까지 기차로 2시간 3분(보통 부흐로이 환승)이고, 퓌센역에서 버스 73·78번으로 9~15분입니다. 버스는 편도 3유로, 하루권 8.90유로이고 퓌센카르테가 있으면 무료입니다."],
            ["기차 하루권은 무엇이 이득인가요?",
             "시외로 나가는 날은 바이에른권이 정답입니다. 1인 35유로, 2인 47유로, 5인 83유로이고 평일은 9시부터, 주말은 0시부터 유효합니다. 한 달 이상이면 도이칠란트티켓 63유로가 낫습니다."],
            ["공항에서 시내까지 얼마인가요?",
             "S반으로 40분, M-5 편도 15.10유로입니다. 같은 날 두 번 이상 타면 17.50유로 하루권, 2인 이상이면 32.60유로 단체권이 이득입니다."],
        ],
    },
    {
        "slug": "los-angeles-3n4d-course-budget",
        "category": "미주",
        "navTitle": "LA 3박4일 — 디즈니랜드 104~224달러·플라이어웨이 15달러",
        "h1": "LA 3박4일, <em>디즈니</em> 하루 값이 날짜로 두 배",
        "seoTitle": "LA 3박4일 — 디즈니랜드 104~224달러·플라이어웨이 15달러 | 트립픽",
        "dek": "디즈니랜드 1일권은 티어제로 104~224달러입니다. 공항에서 유니언역은 플라이어웨이 15달러, 지하철은 1.75달러에 하루 5달러 상한입니다.",
        "desc": "LA 3박4일 정리. 디즈니랜드 티어별 104~224달러·파크호퍼 179~319달러, 플라이어웨이 15달러, 메트로 1.75달러·하루 5달러 상한, 게티 주차 25달러, ESTA 40.62달러까지 2026년 값으로 계산.",
        "keywords": "LA 3박4일, 로스앤젤레스 여행, 디즈니랜드 티켓 가격, 유니버설 스튜디오 할리우드, LA 공항 시내, 플라이어웨이 요금, LA 메트로 요금, 게티 센터 주차, 미국 ESTA, LA 경비",
        "image": "images/v117/los-angeles-3n4d-course-budget.jpg",
        "ogImage": "images/og/v117-losangeles-og.jpg",
        "imageAlt": "로스앤젤레스 다운타운 스카이라인",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-powerbank-spidy"],
        "related": [
            "san-francisco-3n4d-course-budget", "la-las-vegas-grand-canyon-course",
            "us-west-4canyons", "usa-rental-car-insurance-guide",
            "us-esta-application-guide", "new-york-4n5d-course-budget",
        ],
        "ctaTitle": "LA 숙소·테마파크",
        "ctaText": "디즈니는 날짜에 따라 값이 두 배 넘게 차이 납니다. 날짜를 먼저 정하고 티켓·숙소를 함께 비교하세요.",
        "fxNote": "2026-12-17 확인 · 디즈니 티켓 달력·LAX·LA메트로 공식 요금 · 1달러 = 1,353.18원",
        "faq": [
            ["디즈니랜드 1일권은 얼마인가요?",
             "1파크 기준 104달러(0티어)에서 224달러(6티어)까지이고, 파크호퍼는 179~319달러입니다. 세금 별도이고, 12월 18~31일은 대부분 6티어입니다."],
            ["2일권이 이득인가요?",
             "2일 1파크권은 335달러로, 1일권 두 장(최대 448달러)보다 쌉니다. 다만 3박4일이면 디즈니는 하루만 가는 편이 다른 일정과 균형이 맞습니다."],
            ["공항에서 시내까지 어떻게 가나요?",
             "플라이어웨이가 유니언역까지 15달러(30분 간격)입니다. 현금은 받지 않고 컨택리스 카드·애플페이만 됩니다. 가장 싼 방법은 무료 셔틀과 메트로를 이어 타는 1.75달러입니다."],
            ["차 없이 다닐 수 있나요?",
             "다운타운·할리우드·코리아타운은 메트로로 충분합니다. 디즈니랜드(애너하임)는 환승이 두 번이라 렌터카 하루나 애너하임 1박이 편합니다."],
            ["입국에 무엇이 필요한가요?",
             "ESTA 40.62달러(10.62 + 승인 30달러)를 출발 72시간 전에 받고, 여권은 6개월 이상 유효해야 합니다. 검색 상위 대행 사이트는 20~80달러를 더 받습니다."],
        ],
    },
    {
        "slug": "tromso-aurora-norway-3n4d-guide",
        "category": "겨울·시즌",
        "navTitle": "트롬쇠 오로라 3박4일 — 케이블카 645크로네·버스 50크로네",
        "h1": "트롬쇠 3박4일, <em>오로라</em>는 첫날 밤에 잡습니다",
        "seoTitle": "트롬쇠 오로라 3박4일 — 케이블카 645크로네·투어 1,285크로네 | 트립픽",
        "dek": "오로라 투어는 대형버스 1,285크로네부터, 케이블카 왕복 645크로네, 시내버스 50크로네입니다. 극야는 11월 말~1월 중순입니다.",
        "desc": "트롬쇠 오로라 3박4일 정리. 피엘헤이센 645크로네·무료 셔틀, 시내버스 50·한산 30크로네, 오로라 투어 1,285~2,300크로네, 개썰매 2,190~3,290크로네, 공항버스 125크로네까지 확인.",
        "keywords": "트롬쇠 오로라, 트롬쇠 3박4일, 노르웨이 오로라 투어, 피엘헤이센 케이블카, 트롬쇠 개썰매, 극야 시기, 트롬쇠 버스 요금, 오로라 시즌, 북유럽 겨울 여행, 트롬쇠 경비",
        "image": "images/v117/tromso-aurora-norway-3n4d-guide.jpg",
        "ogImage": "images/og/v117-tromso-og.jpg",
        "imageAlt": "트롬쇠 상공의 오로라",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-neckpillow-rango"],
        "related": [
            "nordic-iceland-aurora-ringroad", "rovaniemi-aurora-santa-3n4d-guide",
            "norway-fjords-flam-bergen-oslo-course", "winter-travel-destinations",
            "travel-insurance-guide", "europe-ees-etias-guide",
        ],
        "ctaTitle": "트롬쇠 숙소·투어",
        "ctaText": "오로라 투어는 첫날 밤과 둘째 날 밤을 나눠 잡으세요. 구름이 끼면 재시도할 날이 필요합니다.",
        "fxNote": "2026-12-17 확인 · 피엘헤이센·스비퍼·비지트트롬쇠 공식 요금 · 1NOK = 133.62원",
        "faq": [
            ["오로라 투어는 얼마인가요?",
             "대형버스 추격이 1,285크로네, 17인 미니버스가 1,759크로네, 식사 포함 소규모가 2,300크로네부터입니다. 방한복·온음료·사진 2장이 포함되는 상품이 많습니다."],
            ["오로라는 언제 보나요?",
             "시즌은 9월~4월이고 활동 시간은 21시~02시입니다. 트롬쇠는 11월 말~1월 중순이 극야라 낮에도 해가 뜨지 않습니다. 5~7월 백야에는 보이지 않습니다."],
            ["케이블카 값과 가는 법은?",
             "피엘헤이센 왕복 성인 645크로네, 어린이 310크로네, 가족 1,360크로네입니다. 11월 30일부터 시내 호텔↔케이블카 무료 셔틀이 표에 포함되고, 09:00~22:00에 다닙니다."],
            ["시내버스는 얼마인가요?",
             "스비퍼 1존 성인 50크로네이고, 평일 09~14시·17~01시에는 30크로네입니다. 24시간권 140크로네, 7일권 327크로네입니다."],
            ["겨울에 무엇을 입어야 하나요?",
             "울 베이스 + 플리스 + 방수 겉옷, 방수 부츠와 두꺼운 양말, 장갑 2켤레가 기본입니다. 투어에서 방한복을 빌려도 양말·장갑·모자는 본인 것이 필요합니다."],
        ],
    },
    {
        "slug": "kenya-masai-mara-safari-6n8d-guide",
        "category": "일정·경비",
        "navTitle": "케냐 마사이마라 6박8일 — 공원료 하루 200달러",
        "h1": "케냐 사파리 6박8일, <em>공원료</em>가 숙박비보다 큽니다",
        "seoTitle": "케냐 마사이마라 사파리 6박8일 — 공원료 200달러·eTA 30달러 | 트립픽",
        "dek": "마사이마라 입장료는 7~12월 하루 200달러, 1~6월 100달러입니다. eTA는 30달러, 나이로비→마라 경비행기는 편도 245.60달러부터입니다.",
        "desc": "케냐 마사이마라 6박8일 정리. 공원료 200/100달러·암보셀리 90달러, eTA 30달러, 사파리링크 편도 245.60달러, 셸드릭 20+80달러, 황열·검역 조건까지 2026년 값으로 계산.",
        "keywords": "케냐 사파리, 마사이마라 6박8일, 케냐 eTA, 마사이마라 입장료, 사파리 경비, 나이로비 경비행기, 셸드릭 코끼리, 케냐 황열, 대이동 시기, 케냐 여행 준비물",
        "image": "images/v117/kenya-masai-mara-safari-6n8d-guide.jpg",
        "ogImage": "images/og/v117-kenya-og.jpg",
        "imageAlt": "마사이마라 사바나의 코끼리",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-adapter-nemotab"],
        "related": [
            "egypt-cairo-luxor-tour-guide", "morocco-marrakech-fes-sahara-6n8d-guide",
            "travel-insurance-guide", "southeast-asia-injection-guide",
            "overseas-sick-hospital-insurance-claim", "visa-free-stay-duration-guide",
        ],
        "ctaTitle": "케냐 사파리·나이로비 숙소",
        "ctaText": "사파리는 공원료 일수와 캠프 등급이 값을 가릅니다. 견적서에 공원료·차량·게임드라이브 횟수를 적어 달라고 하세요.",
        "fxNote": "2026-12-17 확인 · 케냐 eTA 포털·나록카운티·KWS·사파리링크 요금 · 1달러 = 1,353.18원",
        "faq": [
            ["마사이마라 입장료는 얼마인가요?",
             "성인 1인 1일 기준 7~12월 200달러, 1~6월 100달러입니다. 9~17세는 50달러, 8세 이하는 무료입니다. 2인이 3일 머물면 성수기 1,200달러입니다."],
            ["케냐 입국에 무엇이 필요한가요?",
             "eTA 30달러(카드 수수료 포함 34달러 안팎)를 etakenya.go.ke에서 받습니다. 90일 체류가 가능하고, 승인 후 90일 안에 입국해야 합니다. 여권은 6개월 이상 유효해야 합니다."],
            ["황열 예방접종이 필요한가요?",
             "케냐는 황열 위험국을 경유·출국한 경우에만 증명서를 요구합니다. 도하·두바이 경유는 불필요하지만 에티오피아 등 위험국 경유는 필요합니다. 귀국 시에는 케냐가 검역관리지역이라 건강상태 질문서 대상입니다."],
            ["나이로비에서 마라까지 얼마인가요?",
             "윌슨 공항에서 경비행기로 편도 245.60달러(세금 포함), 왕복 406.70달러입니다. 비행시간은 40~80분이고 수하물은 15kg 소프트백만 됩니다."],
            ["언제 가면 싼가요?",
             "6월이 가장 좋습니다. 공원료가 100달러로 절반이면서 대이동이 시작됩니다. 7~10월은 대이동 절정이지만 공원료가 200달러이고 캠프도 6개월 전에 찹니다."],
        ],
    },
    {
        "slug": "san-francisco-3n4d-course-budget",
        "category": "미주",
        "navTitle": "샌프란시스코 3박4일 — 알카트라즈 47.95달러·BART 11.80달러",
        "h1": "샌프란시스코 3박4일, <em>차 없이</em> 다니는 도시",
        "seoTitle": "샌프란시스코 3박4일 — 알카트라즈 47.95달러·BART 11.80달러 | 트립픽",
        "dek": "알카트라즈는 47.95달러로 90일 전에 표가 열립니다. 공항은 BART 11.80달러·29분, 케이블카 9달러, 3일 패스포트 35달러입니다.",
        "desc": "샌프란시스코 3박4일 정리. 알카트라즈 47.95·나이트 59.65달러, BART 11.80달러, Muni 2.85·케이블카 9달러·패스포트 15/35/47달러, 뮤어우즈 예약까지 2026년 값 계산.",
        "keywords": "샌프란시스코 3박4일, 알카트라즈 티켓, 금문교 여행, BART 공항 요금, 케이블카 가격, 뮤니 패스포트, 뮤어우즈 예약, 나파밸리 투어, 미국 서부 여행, 샌프란시스코 경비",
        "image": "images/v117/san-francisco-3n4d-course-budget.jpg",
        "ogImage": "images/og/v117-sanfrancisco-og.jpg",
        "imageAlt": "금문교와 샌프란시스코 시내",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "los-angeles-3n4d-course-budget", "us-west-4canyons",
            "la-las-vegas-grand-canyon-course", "usa-rental-car-insurance-guide",
            "us-esta-application-guide", "new-york-4n5d-course-budget",
        ],
        "ctaTitle": "샌프란시스코 숙소·투어",
        "ctaText": "알카트라즈는 90일 전에 표가 열리고 금방 매진됩니다. 여행 날짜가 정해지면 표부터 확인하세요.",
        "fxNote": "2026-12-17 확인 · 알카트라즈 시티크루즈·SFMTA·BART·SFO 공식 요금 · 1달러 = 1,353.18원",
        "faq": [
            ["알카트라즈 표는 얼마이고 언제 사나요?",
             "데이 투어 성인 47.95달러(세금 포함·예약 수수료 없음)입니다. 표는 90일 전부터 열리고, 성수기에는 한 달 전에 매진됩니다. 겨울 데이 투어 막배는 13:35입니다."],
            ["공항에서 시내까지 어떻게 가나요?",
             "BART로 11.80달러·29분입니다. 다만 평일 첫차가 05시, 일요일은 08시경이라 심야·일요일 아침에는 SamTrans 292(2.05달러)나 라이드헤일을 씁니다."],
            ["교통 패스는 무엇이 이득인가요?",
             "케이블카를 두 번 이상 타면 패스포트가 이득입니다. 1일 15달러, 3일 35달러, 7일 47달러이고 케이블카가 포함됩니다. Muni만 타면 1일권 5.70달러면 됩니다."],
            ["뮤어우즈는 예약이 필요한가요?",
             "필요합니다. 입장과 주차를 따로 예약해야 하고, 차량이나 투어로 40분 거리입니다. 나파밸리와 같은 날 묶으면 이동만 5시간이라 하나만 고르는 편이 낫습니다."],
            ["차 없이 3박4일이 가능한가요?",
             "가능합니다. 시내는 Muni와 케이블카로 충분하고 공항도 BART로 연결됩니다. 다만 뮤어우즈·나파밸리는 차량이나 투어가 필요합니다."],
        ],
    },
]

EXTRA = {
    "germany-munich-neuschwanstein-romantic-road-guide": {
        "hub": None, "regions": ["long"], "tags": ["일정", "교통패스"], "stayRegions": [],
        "takeaway": "노이슈반슈타인성은 21유로에 수수료 2.50유로이고 온라인 판매분이 먼저 팔립니다. 시외로 나가는 날은 바이에른권(2인 47유로)이 정답입니다.",
        "facts": [["성 입장료", "21유로 · 수수료 2.50유로"], ["바이에른권 2인", "47유로 · 69,186원"]],
    },
    "los-angeles-3n4d-course-budget": {
        "hub": None, "regions": ["etc"], "tags": ["테마파크", "가성비"], "stayRegions": [],
        "takeaway": "디즈니랜드 1일권은 티어제로 104~224달러입니다. 12월 말은 6티어, 1월 평일은 0티어라 날짜만 바꿔도 30만 원이 차이납니다.",
        "facts": [["디즈니 1일", "104~224달러 · 티어제"], ["플라이어웨이", "15달러 · 유니언역"]],
    },
    "tromso-aurora-norway-3n4d-guide": {
        "hub": None, "regions": ["long"], "tags": ["겨울", "오로라"], "stayRegions": [],
        "takeaway": "오로라 투어는 첫날 밤에 잡으세요. 대형버스 1,285크로네, 미니버스 1,759크로네이고, 케이블카 왕복은 645크로네입니다.",
        "facts": [["오로라 투어", "1,285~2,300크로네"], ["케이블카 왕복", "645크로네 · 86,184원"]],
    },
    "kenya-masai-mara-safari-6n8d-guide": {
        "hub": None, "regions": ["etc"], "tags": ["사파리", "경비"], "stayRegions": [],
        "takeaway": "마사이마라 공원료는 7~12월 200달러, 1~6월 100달러입니다. 6월이면 같은 3일 일정이 2인 81만 원 쌉니다.",
        "facts": [["마사이마라", "200/100달러 · 1인 1일"], ["eTA", "30달러 · 90일 체류"]],
    },
    "san-francisco-3n4d-course-budget": {
        "hub": None, "regions": ["etc"], "tags": ["가성비", "일정"], "stayRegions": [],
        "takeaway": "알카트라즈는 47.95달러이고 90일 전에 표가 열립니다. 공항은 BART 11.80달러로 29분, 케이블카는 1회 9달러입니다.",
        "facts": [["알카트라즈", "47.95달러 · 90일 전"], ["BART 공항", "11.80달러 · 29분"]],
    },
}

BACK = {
    # 독일
    "europe-train-eurail-vs-point": ["germany-munich-neuschwanstein-romantic-road-guide"],
    "europe-ees-etias-guide": ["germany-munich-neuschwanstein-romantic-road-guide", "tromso-aurora-norway-3n4d-guide"],
    "europe-night-train-ryanair-guide": ["germany-munich-neuschwanstein-romantic-road-guide"],
    "prague-3n4d-course-budget-guide": ["germany-munich-neuschwanstein-romantic-road-guide"],
    "switzerland-jungfrau-zermatt-pass": ["germany-munich-neuschwanstein-romantic-road-guide"],
    "italy-rome-florence-venice": ["germany-munich-neuschwanstein-romantic-road-guide"],
    # 미서부
    "la-las-vegas-grand-canyon-course": ["los-angeles-3n4d-course-budget", "san-francisco-3n4d-course-budget"],
    "us-west-4canyons": ["los-angeles-3n4d-course-budget", "san-francisco-3n4d-course-budget"],
    "usa-rental-car-insurance-guide": ["los-angeles-3n4d-course-budget", "san-francisco-3n4d-course-budget"],
    "us-esta-application-guide": ["los-angeles-3n4d-course-budget", "san-francisco-3n4d-course-budget"],
    "new-york-4n5d-course-budget": ["los-angeles-3n4d-course-budget", "san-francisco-3n4d-course-budget"],
    "hawaii-oahu-5n7d-course": ["los-angeles-3n4d-course-budget"],
    # 북유럽
    "nordic-iceland-aurora-ringroad": ["tromso-aurora-norway-3n4d-guide"],
    "rovaniemi-aurora-santa-3n4d-guide": ["tromso-aurora-norway-3n4d-guide"],
    "norway-fjords-flam-bergen-oslo-course": ["tromso-aurora-norway-3n4d-guide"],
    "winter-travel-destinations": ["tromso-aurora-norway-3n4d-guide"],
    "travel-insurance-guide": ["tromso-aurora-norway-3n4d-guide", "kenya-masai-mara-safari-6n8d-guide"],
    # 아프리카·검역
    "egypt-cairo-luxor-tour-guide": ["kenya-masai-mara-safari-6n8d-guide"],
    "morocco-marrakech-fes-sahara-6n8d-guide": ["kenya-masai-mara-safari-6n8d-guide"],
    "southeast-asia-injection-guide": ["kenya-masai-mara-safari-6n8d-guide"],
    "overseas-sick-hospital-insurance-claim": ["kenya-masai-mara-safari-6n8d-guide"],
    "visa-free-stay-duration-guide": ["kenya-masai-mara-safari-6n8d-guide"],
}

# 허브가 없는 신규 5편은 HUB_TOP 을 쓰지 않는다.
HUB_TOP: dict[str, str] = {}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v117pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v117pre")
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
        rec["read"] = 12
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
            if len(rel) > 8:
                del rel[8:]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v117pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v117pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        top = HUB_TOP.get(hub["slug"])
        if not top:
            continue
        guides = [x for x in (hub.get("guides") or []) if x != top]
        hub["guides"] = [top] + guides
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
