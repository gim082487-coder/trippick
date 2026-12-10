#!/usr/bin/env python3
"""v109: 신규 가이드 5편(429→434)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v109_guides.py

주제는 기존 429편에 전용 글이 0건인 곳으로 골랐다.
  · 가고시마(사쿠라지마·이부스키) — 큐슈 가이드는 후쿠오카·벳푸·구마모토만 있었음
  · 오카야마·구라시키 — 산요 본선 축에 전용 글 없음
  · 베를린 — 독일은 뮌헨·노이슈반슈타인 글만 있었음
  · 끄라비 — 태국은 방콕·치앙마이·푸껫 글만 있었음
  · 벨기에(브뤼셀·브뤼헤·겐트) — 서유럽 4개국 패키지 글 외에 단독 글 없음
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-11"

NEW = [
    {
        "slug": "kagoshima-2n3d-sakurajima-ibusuki-guide",
        "category": "일본",
        "navTitle": "가고시마 2박3일 — 페리 250엔·모래찜질 1,500엔",
        "h1": "가고시마 2박3일, <em>사쿠라지마</em>를 배로 건너갑니다",
        "seoTitle": "가고시마 2박3일 코스·경비 2026 — 사쿠라지마 페리 250엔·이부스키 모래찜질 | 트립픽",
        "dek": "사쿠라지마 페리 250엔, 시내 전차 200엔, 이부스키 모래찜질 1,500엔. 2026년에 바뀐 가고시마 요금으로 2박3일 동선과 2인 경비를 다시 짰습니다.",
        "desc": "가고시마 2박3일 총정리. 사쿠라지마 페리 250엔·15분, 시내 전차 200엔·1일권 700엔, 센간엔 1,600엔, 이부스키 모래찜질 1,500엔, 공항버스 1,500엔과 2인 경비까지 2026-12-11 확인.",
        "keywords": "가고시마 2박3일, 가고시마 여행, 사쿠라지마 페리, 사쿠라지마 가는 법, 이부스키 모래찜질, 사락, 센간엔 입장료, 가고시마 시내전차, 가고시마 공항버스, 가고시마 경비",
        "image": "images/v109/kagoshima-2n3d-sakurajima-ibusuki-guide.jpg",
        "ogImage": "images/og/v109-kagoshima-og.jpg",
        "imageAlt": "사쿠라지마와 가고시마 시내",
        "imageCredit": "사진: そらみみ / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-compress-urbantrip"],
        "related": [
            "fukuoka-yufuin-3n4d-course", "kyushu-rail-pass-yufuin-beppu",
            "kumamoto-aso-mount-kurokawa-onsen-course", "beppu-onsen-1n2d-course",
            "japan-rental-car-etc-guide", "japan-travel-tips-2026-essentials-guide",
        ],
        "ctaTitle": "가고시마추오에 2박 고정",
        "ctaText": "사쿠라지마와 이부스키가 모두 1시간 안이라, 숙소를 옮기지 않으면 이동이 절반으로 줄어듭니다.",
        "fxNote": "2026-12-11 확인 · 가고시마시·가고시마시 교통국·센간엔·사락·남국교통·JR규슈 기준 · 100엔 = 838원",
        "faq": [
            ["사쿠라지마 페리는 24시간 다니나요?",
             "아닙니다. 2025년 10월 1일부터 24시간 운항이 끝나 04:00~23:30에만 다닙니다. 낮에는 15분 간격이고 편도 250엔, 15분 걸립니다. 심야에 공항에 도착하면 택시로 시내에 들어가야 합니다."],
            ["가고시마 시내 전차는 얼마인가요?",
             "2026년 8월 1일부터 전 노선 균일 200엔입니다(이전 170엔). 1일권은 700엔, 24시간권은 900엔, 나이트패스는 300엔이고 나이트패스는 3~4월·7~8월·12~1월에만 팝니다. 하루 4회 이상 타면 1일권이 이득입니다."],
            ["공항에서 시내까지 어떻게 가나요?",
             "국내선 터미널 8번 승강장에서 리무진버스가 가고시마추오역까지 직행 38분, 1,500엔입니다. 2026년 4월 1일 개정 운임이고 라피카·터치 결제 할인은 폐지됐습니다. 텐몬칸까지는 46분 걸립니다."],
            ["이부스키 모래찜질은 예약해야 하나요?",
             "예약 없이 갈 수 있습니다. 8:30에 열고 20:00까지 접수하며, 모래찜질만 1,500엔, 큰 목욕탕까지 2,100엔입니다. 평일 12:00~13:00은 접수를 쉬고, 2026년 12월 14~18일은 설비 점검으로 휴관합니다."],
            ["렌터카 없이도 2박3일이 되나요?",
             "됩니다. 시내는 전차와 도보, 사쿠라지마는 페리와 섬내 버스·택시, 이부스키는 JR로 움직이면 됩니다. 렌터카는 사쿠라지마를 차로 한 바퀴 돌거나 기리시마까지 올라갈 때만 필요합니다."],
        ],
    },
    {
        "slug": "okayama-kurashiki-2n3d-guide",
        "category": "일본",
        "navTitle": "오카야마 2박3일 — 후락원 500엔·카와후네 1,000엔",
        "h1": "오카야마 2박3일, <em>정원과 창고 골목</em>을 한 번에",
        "seoTitle": "오카야마·구라시키 2박3일 2026 — 후락원 500엔·오하라 2,000엔·카와후네 | 트립픽",
        "dek": "후락원 500엔, 후락원+오카야마성 800엔, 오하라 미술관 2,000엔. 2026년 10월에 오른 구라시키 카와후네 1,000엔까지 반영해 2박3일을 짰습니다.",
        "desc": "오카야마·구라시키 2박3일 정리. 후락원 500엔, 오카야마성 공통권 800엔, 오하라 미술관 2,000엔, 카와후네 1,000엔, JR 330엔·17분, 공항버스 1,000엔까지 2026-12-11 확인.",
        "keywords": "오카야마 2박3일, 구라시키 여행, 후락원 입장료, 오카야마성 공통권, 구라시키 미관지구, 오하라 미술관 입장료, 구라시키 카와후네, 오카야마 공항버스, 구라시키 JR",
        "image": "images/v109/okayama-kurashiki-2n3d-guide.jpg",
        "ogImage": "images/og/v109-okayama-og.jpg",
        "imageAlt": "후락원과 오카야마성",
        "imageCredit": "사진: Motokoka / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-compress-urbantrip"],
        "related": [
            "kyoto-2n3d-course-budget", "hiroshima-miyajima-2n3d-guide",
            "osaka-kobe-nara-daytrip-guide", "japan-shinkansen-jr-pass-guide",
            "japan-small-cities-comparison", "japan-travel-tips-2026-essentials-guide",
        ],
        "ctaTitle": "오카야마역에 2박",
        "ctaText": "공항버스·JR·노면전차가 역 앞에서 출발해, 구라시키를 당일로 다녀오기 가장 편한 위치입니다.",
        "fxNote": "2026-12-11 확인 · 오카야마현·오카야마시·오하라 미술관·구라시키 관광컨벤션뷰로·오카야마 공항 기준 · 100엔 = 838원",
        "faq": [
            ["후락원과 오카야마성은 표를 따로 사나요?",
             "공통권 800엔을 사면 각각 500엔씩 내는 1,000엔보다 200엔 쌉니다. 후락원 단독은 500엔, 65세 이상 200엔이고 고등학생 이하는 2027년 3월 31일까지 무료입니다. 온라인 판매는 없어 현장에서 삽니다."],
            ["구라시키 카와후네는 얼마인가요?",
             "2026년 10월 1일부터 성인 1,000엔입니다(이전 700엔). 9:30~17:00에 30분 간격으로 20분 운항하고, 3~12월은 둘째 월요일, 1~2월은 토·일·공휴일만 다닙니다. 당일권은 9시부터 안내소에서 선착순으로 팝니다."],
            ["오하라 미술관은 겨울에 몇 시까지 여나요?",
             "12~2월은 9:00~15:00이고 입관 마감이 14:30입니다. 3~11월은 17:00까지(입관 16:30)입니다. 월요일은 휴관이고 공휴일이면 열며, 8월은 무휴입니다. 일반 2,000엔, 18세 미만 500엔입니다."],
            ["오카야마에서 구라시키까지 얼마나 걸리나요?",
             "JR 산요본선 보통열차로 17분, 330엔입니다. 15분에 한 번꼴로 서고, 신칸센은 오카야마역에서 내려 갈아타야 합니다. 신구라시키역은 미관지구에서 멀어 비추천입니다."],
            ["공항에서 오카야마역과 구라시키 중 어디로 가나요?",
             "오카야마역 1,000엔·30분, 구라시키역 1,400엔·35분입니다. 둘 다 예약이 필요 없고, 국제선 도착 시각에 맞춘 임시편도 있습니다. 마지막 날 구라시키에서 바로 공항으로 가면 오카야마역으로 돌아가지 않아도 됩니다."],
        ],
    },
    {
        "slug": "berlin-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "베를린 3박4일 — 박물관섬 24유로·ABC 5유로",
        "h1": "베를린 3박4일, <em>무료 명소</em>부터 채웁니다",
        "seoTitle": "베를린 3박4일 코스·경비 2026 — 박물관섬 24유로·교통 4유로·국회의사당 돔 | 트립픽",
        "dek": "브란덴부르크문·장벽·국회의사당 돔은 무료입니다. 박물관섬 24유로, 베를린대성당 15유로, 2026년 VBB 교통요금으로 3박4일 예산을 잡았습니다.",
        "desc": "베를린 3박4일 정리. VBB AB 4.00유로·공항 ABC 5.00유로, 24시간권 11.20유로, 박물관섬 24유로, 베를린대성당 15유로, 국회의사당 돔 무료 예약과 2인 경비까지 2026-12-11 확인.",
        "keywords": "베를린 3박4일, 베를린 여행 경비, 박물관섬 입장료, 베를린 교통권, BER 공항 기차, 베를린대성당 돔, 국회의사당 돔 예약, 페르가몬 박물관 휴관, 포츠담 당일치기",
        "image": "images/v109/berlin-3n4d-guide.jpg",
        "ogImage": "images/og/v109-berlin-og.jpg",
        "imageAlt": "브란덴부르크문",
        "imageCredit": "사진: Thomas Wolf, www.foto-tw.de / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-sleepmask-slipfit"],
        "related": [
            "prague-3n4d-course-budget-guide", "vienna-3n4d-course-budget-guide",
            "amsterdam-canal-cruise-anne-frank-vangogh-guide", "london-4n5d-course-budget",
            "europe-train-eurail-vs-point", "tourist-tax-accommodation-fee-guide",
        ],
        "ctaTitle": "무료 명소를 축으로",
        "ctaText": "국회의사당 돔·장벽·브란덴부르크문을 먼저 넣고, 유료 박물관은 하루에 두 곳까지만 묶으세요.",
        "fxNote": "2026-12-11 확인 · VBB·BVG·베를린국립박물관·베를린대성당·독일 연방의회 기준 · 1유로 = 1,472원",
        "faq": [
            ["베를린 교통권은 얼마인가요?",
             "2026년 1월 1일부터 시내 단일권(AB) 4.00유로, 공항 포함(ABC) 5.00유로입니다. 24시간권은 AB 11.20유로·ABC 12.90유로이고, BC존은 폐지됐습니다. 2027년 1월 1일부터 ABC 단일권이 5.20유로로 오릅니다."],
            ["공항에서 시내까지 어떻게 가나요?",
             "BER은 C존이라 ABC권 5.00유로가 필요합니다. FEX 공항특급이 중앙역까지 23분, 30분 간격으로 다니고, S9는 알렉산더플라츠까지 40분 걸립니다. AB권으로 타면 무임승차로 60유로 벌금을 물 수 있습니다."],
            ["박물관섬은 언제 쉬나요?",
             "월요일은 섬 전체가 휴관입니다. 통합권 24유로로 신박물관·알테스·보데·구국립미술관·페르가몬 파노라마를 하루에 볼 수 있고, 단관권이 14~16유로라 두 곳만 봐도 통합권이 이득입니다."],
            ["페르가몬 박물관은 볼 수 있나요?",
             "본관은 대규모 보수로 휴관 중이고, 공식 표기는 재개관을 2027년 6월 4일(일부 페이지 7월 4일)로 적어 갈립니다. 대신 페르가몬 파노라마 전시관이 열려 있고 박물관섬 통합권에 포함됩니다."],
            ["국회의사당 돔은 예약 없이 갈 수 있나요?",
             "사전 등록이 필수입니다. 독일 연방의회 방문 서비스에 이름·생년월일을 넣어야 하고, 16세 이상은 여권 원본을 들고 가야 합니다. 무료이고 보통 08:00~24:00(마지막 입장 21:45)에 엽니다."],
        ],
    },
    {
        "slug": "krabi-3n4d-guide",
        "category": "동남아",
        "navTitle": "끄라비 3박4일 — 라이레이 100밧·피피 450밧",
        "h1": "끄라비 3박4일, <em>배 세 번</em>이면 끝납니다",
        "seoTitle": "끄라비 3박4일 코스·경비 2026 — 라이레이 100밧·피피 페리 450밧·공원료 | 트립픽",
        "dek": "공항 셔틀 150밧, 라이레이 롱테일 100밧, 피피 페리 450밧. 표값과 별도인 국립공원 입장료까지 넣어 3박4일 경비를 계산했습니다.",
        "desc": "끄라비 3박4일 정리. 공항 셔틀 150밧, 라이레이 롱테일 100밧, 피피 페리 450밧, 4아일랜드 600밧부터, 공원료 200~400밧, 타이거케이브 무료와 2인 경비까지 2026-12-11 확인.",
        "keywords": "끄라비 3박4일, 끄라비 여행 경비, 아오낭 라이레이 배, 피피섬 페리 요금, 끄라비 4아일랜드 투어, 국립공원 입장료, 타이거케이브 계단, 에메랄드풀 입장료, 끄라비 공항 셔틀",
        "image": "images/v109/krabi-3n4d-guide.jpg",
        "ogImage": "images/og/v109-krabi-og.jpg",
        "imageAlt": "라이레이 해변과 석회암 절벽",
        "imageCredit": "사진: Vyacheslav Argenberg / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-waterproof-sinji", "cp-umbrella-crocodile", "cp-compress-urbantrip"],
        "related": [
            "phuket-3n4d-budget", "bangkok-3n4d-course",
            "thailand-cities-comparison-guide", "thailand-souvenir-list",
            "sea-grab-taxi-scam-guide", "thai-songkran-chiangmai-bangkok-guide",
        ],
        "ctaTitle": "아오낭 3박 + 섬 2회",
        "ctaText": "숙소를 아오낭에 고정하면 투어 픽업·식당·배가 모두 도보권이라, 짐을 들고 배를 두 번 타지 않아도 됩니다.",
        "fxNote": "2026-12-11 확인 · 끄라비공항·태국 국립공원국(DNP) 외국인 요율·현지 선사 시간표 기준 · 1밧 = 39.50원",
        "faq": [
            ["공항에서 아오낭까지 얼마인가요?",
             "공항 셔틀버스가 1인 150밧으로 45~90분 걸립니다. 택시는 1대 500~600밧, 사전 예약 차량은 600밧부터입니다. 2인 이상이면 1인당 250~300밧이라 택시가 짐·시간에서 낫습니다."],
            ["라이레이는 어떻게 가나요?",
             "도로가 없어 배로만 갑니다. 아오낭 해변에서 롱테일보트로 100밧, 10~15분이고 18시 이후에는 150밧입니다. 8명 정도 모이면 출발하며, 오전 8시부터 18시까지 다닙니다."],
            ["섬 투어에 입장료가 포함되나요?",
             "상품마다 다릅니다. 4아일랜드 200밧, 홍 아일랜드 300밧, 피피 400밧을 현금으로 따로 내는 경우가 많습니다. 예약 전에 공원료 포함 여부를 확인하고, 포함이 아니면 현금을 준비하세요."],
            ["피피는 당일치기로 가능한가요?",
             "가능하지만 이동이 왕복 4시간입니다. 끄라비 클롱질랏에서 페리로 1시간 30분~2시간, 450~490밧이고, 톤사이 부두에서 입도료 20밧을 냅니다. 마야베이까지 보려면 스피드보트 투어가 낫습니다."],
            ["우기에는 배가 자주 끊기나요?",
             "5~10월 우기에는 스피드보트가 먼저 결항합니다. 페리는 비교적 꾸준히 다니지만 파도가 높으면 멈춥니다. 환불 규정이 상품마다 다르니 예약 화면의 취소 조건을 확인하세요."],
        ],
    },
    {
        "slug": "belgium-brussels-bruges-ghent-2n3d-guide",
        "category": "유럽·장거리",
        "navTitle": "벨기에 2박3일 — 브뤼셀·브뤼헤 종탑 15유로",
        "h1": "벨기에 2박3일, <em>기차로 1시간</em> 안에 세 도시",
        "seoTitle": "벨기에 2박3일 코스·경비 2026 — 브뤼셀·브뤼헤 종탑 15유로·공항열차 | 트립픽",
        "dek": "브뤼셀 2박으로 브뤼헤·겐트를 당일치기합니다. 공항 열차 11유로대, 시내 2.40유로, 브뤼헤 종탑 15유로로 3일 경비를 계산했습니다.",
        "desc": "벨기에 2박3일 정리. 공항 열차 약 11.60유로·17분, STIB 1회 2.40유로, 아토미움 17유로, 브뤼헤 종탑 15유로, 브뤼헤 기차 16~19유로와 2인 경비까지 2026-12-11 확인.",
        "keywords": "벨기에 2박3일, 브뤼셀 여행, 브뤼헤 당일치기, 겐트 여행, 브뤼셀 공항 기차, 아토미움 입장료, 브뤼헤 종탑 입장료, 브뤼셀 교통권, 벨기에 기차 요금",
        "image": "images/v109/belgium-brussels-bruges-ghent-2n3d-guide.jpg",
        "ogImage": "images/og/v109-belgium-og.jpg",
        "imageAlt": "브뤼헤 마르크트 광장과 종탑",
        "imageCredit": "사진: Zairon / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-luggagescale-homeplanet"],
        "related": [
            "paris-london-5n7d", "amsterdam-canal-cruise-anne-frank-vangogh-guide",
            "london-4n5d-course-budget", "europe-christmas-market-winter-course",
            "europe-train-eurail-vs-point", "tourist-tax-accommodation-fee-guide",
        ],
        "ctaTitle": "브뤼셀 2박 고정",
        "ctaText": "브뤼헤·겐트가 기차로 1시간 안이라, 브뤼셀에 2박을 두고 두 도시를 당일로 다녀오는 편이 짐을 한 번만 드는 방법입니다.",
        "fxNote": "2026-12-11 확인 · SNCB·STIB·아토미움·미니유럽·Musea Brugge 기준 · 1유로 = 1,472원",
        "faq": [
            ["공항에서 브뤼셀 시내까지 얼마인가요?",
             "공항역에서 중앙역까지 17~18분, 편도 약 11.60유로입니다. 공항 추가요금(디아볼로)이 표에 포함된 금액입니다. 버스 12번은 카드 태그 7.90유로·종이표 8.40유로로 EU 지구까지 30분 걸립니다."],
            ["브뤼셀 시내 교통은 얼마인가요?",
             "2026년 2월 1일부터 STIB 1회권이 2.40유로이고 1시간 안에 환승됩니다. 10회권은 약 17유로로 1회당 1.70유로입니다. 브뤼셀 카드는 24시간 41유로에 교통 9유로를 더합니다."],
            ["브뤼헤 종탑은 얼마이고 언제 여나요?",
             "겨울(11월 3일~3월 31일) 성인 15유로, 주말·여름·연말은 16유로입니다. 겨울 운영은 월~금 10:00~18:00, 토 09:00~20:00, 일 09:00~18:00이고 마감 1시간 전까지 입장합니다. 366계단입니다."],
            ["브뤼셀에서 브뤼헤·겐트 기차는 얼마인가요?",
             "브뤼헤는 1시간 안팎에 편도 약 16~19유로, 겐트는 25~30분에 약 10유로입니다. 2025년 10월부터 거리제 요금이라 날짜와 할인에 따라 달라지고, 주말에는 26~64세 성인 30% 할인이 붙습니다."],
            ["아토미움은 예약해야 하나요?",
             "필수는 아니지만 오전 10시 개장 직후가 가장 한산합니다. 성인 17유로, 미니유럽과 묶으면 35유로입니다. 11~15시에는 단체가 몰리고, 12월 일부 기간에는 현장 판매만 하는 경우가 있어 방문 전 공식 안내를 확인하세요."],
        ],
    },
]

BACK = {
    "fukuoka-yufuin-3n4d-course": ["kagoshima-2n3d-sakurajima-ibusuki-guide"],
    "kyushu-rail-pass-yufuin-beppu": ["kagoshima-2n3d-sakurajima-ibusuki-guide"],
    "beppu-onsen-1n2d-course": ["kagoshima-2n3d-sakurajima-ibusuki-guide"],
    "kumamoto-aso-mount-kurokawa-onsen-course": ["kagoshima-2n3d-sakurajima-ibusuki-guide"],
    "japan-rental-car-etc-guide": ["kagoshima-2n3d-sakurajima-ibusuki-guide", "okayama-kurashiki-2n3d-guide"],
    "japan-small-cities-comparison": ["kagoshima-2n3d-sakurajima-ibusuki-guide", "okayama-kurashiki-2n3d-guide"],
    "japan-travel-tips-2026-essentials-guide": ["kagoshima-2n3d-sakurajima-ibusuki-guide",
                                                 "okayama-kurashiki-2n3d-guide"],
    "kyoto-2n3d-course-budget": ["okayama-kurashiki-2n3d-guide"],
    "hiroshima-miyajima-2n3d-guide": ["okayama-kurashiki-2n3d-guide"],
    "japan-shinkansen-jr-pass-guide": ["okayama-kurashiki-2n3d-guide", "kagoshima-2n3d-sakurajima-ibusuki-guide"],
    "osaka-kobe-nara-daytrip-guide": ["okayama-kurashiki-2n3d-guide"],
    "hiroshima-miyajima-daytrip": ["okayama-kurashiki-2n3d-guide"],
    "prague-3n4d-course-budget-guide": ["berlin-3n4d-guide"],
    "vienna-3n4d-course-budget-guide": ["berlin-3n4d-guide"],
    "amsterdam-canal-cruise-anne-frank-vangogh-guide": ["berlin-3n4d-guide",
                                                        "belgium-brussels-bruges-ghent-2n3d-guide"],
    "london-4n5d-course-budget": ["berlin-3n4d-guide", "belgium-brussels-bruges-ghent-2n3d-guide"],
    "paris-london-5n7d": ["belgium-brussels-bruges-ghent-2n3d-guide"],
    "europe-train-eurail-vs-point": ["berlin-3n4d-guide", "belgium-brussels-bruges-ghent-2n3d-guide"],
    "tourist-tax-accommodation-fee-guide": ["berlin-3n4d-guide", "belgium-brussels-bruges-ghent-2n3d-guide"],
    "europe-christmas-market-winter-course": ["berlin-3n4d-guide", "belgium-brussels-bruges-ghent-2n3d-guide"],
    "phuket-3n4d-budget": ["krabi-3n4d-guide"],
    "bangkok-3n4d-course": ["krabi-3n4d-guide"],
    "thailand-cities-comparison-guide": ["krabi-3n4d-guide"],
    "thailand-souvenir-list": ["krabi-3n4d-guide"],
    "sea-grab-taxi-scam-guide": ["krabi-3n4d-guide"],
    "thai-songkran-chiangmai-bangkok-guide": ["krabi-3n4d-guide"],
    "bangkok-pattaya-3n5d-course-budget": ["krabi-3n4d-guide"],
}

EXTRA = {
    "kagoshima-2n3d-sakurajima-ibusuki-guide": {"hub": None, "regions": ["jp"], "tags": ["코스", "온천"], "stayRegions": []},
    "okayama-kurashiki-2n3d-guide": {"hub": None, "regions": ["jp"], "tags": ["코스", "정원"], "stayRegions": []},
    "berlin-3n4d-guide": {"hub": None, "regions": ["long"], "tags": ["코스", "박물관"], "stayRegions": []},
    "krabi-3n4d-guide": {"hub": None, "regions": ["th"], "tags": ["휴양", "섬"], "stayRegions": []},
    "belgium-brussels-bruges-ghent-2n3d-guide": {"hub": None, "regions": ["long"], "tags": ["코스", "기차"], "stayRegions": []},
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v109pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v109pre")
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
    if not (DATA / "guide_extra.json.bak-v109pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v109pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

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
