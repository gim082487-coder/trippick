#!/usr/bin/env python3
"""v97 배치2: 가이드 5편을 guides.json·guide_extra.json·city_hubs.json에 넣고 related 역링크를 건다.

    python3 tools/apply_v97_b2.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-06"

NEW = [
    {
        "slug": "cebu-oslob-whaleshark-kawasan-canyoneering-guide",
        "category": "동남아",
        "navTitle": "오슬롭 고래상어+가와산 — 새벽 4시",
        "h1": "오슬롭 고래상어, <em>새벽 4시에 나섭니다</em>",
        "seoTitle": "세부 오슬롭 고래상어 1,500페소·새벽 4시 + 가와산 캐녀닝 147,757원 (2026) | 트립픽",
        "dek": "고래상어 스노클링은 1,500페소, 관람만 1,000페소입니다. 픽업은 04:00~05:00, 물속 30분. 선크림 금지·3m 거리 규정과 투말로그 폭포 휴장까지.",
        "desc": "세부 오슬롭·가와산 총정리. 고래상어 관람 1,000·스노클링 1,500페소, 픽업 04:00, JMC 2020-01 규정(몸통 3m·꼬리 4m·선크림 금지), 투말로그 2026-10-28 휴장, 캐녀닝 3~4시간. 2026-12-06 확인.",
        "keywords": "세부 오슬롭 고래상어, 오슬롭 입장료, 고래상어 투어 새벽, 가와산 캐녀닝, 투말로그 폭포, 오슬롭 선크림, 세부 남부 투어, 오슬롭 스노클링",
        "image": "images/v97/cebu-oslob-whaleshark-kawasan-canyoneering-guide.jpg",
        "ogImage": "images/og/v97-oslob-og.jpg",
        "imageAlt": "오슬롭 앞바다의 고래상어",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "cebu",
        "tours": ["v74_cebu_oslob_whale", "v78_cebu_oslob_sumilon", "v78_cebu_joiner_oslob"],
        "essentials": ["cp-waterproof-sinji", "cp-powerbank-spidy", "cp-carrier-botn-20"],
        "related": ["cebu-3n4d-course", "cebu-bohol-ferry-transfer-guide",
                    "cebu-bohol-island-hopping-3n4d-budget", "bohol-3n4d-course",
                    "southeast-asia-injection-guide", "visa-free-stay-duration-guide"],
        "ctaTitle": "세부 날짜로 항공·숙소 비교",
        "ctaText": "막탄 숙소와 오슬롭·가와산 투어를 같은 기준으로 계산합니다.",
        "fxNote": "1페소 = 20.56원(2026-12-06 고시)",
        "faq": [
            ["고래상어는 몇 시에 볼 수 있나요?",
             "탄아완 앞바다 관람은 오전 6시부터 정오까지입니다. 막탄에서 3시간~3시간 반 걸려 조인·캐녀닝 투어는 04:00, 프라이빗 투어는 05:00에 픽업합니다. 성수기·우기에는 03:00까지 당겨지는 날도 있습니다."],
            ["입장료는 얼마인가요?",
             "외국인 기준 보트에서 보기만 하면 1,000페소, 물에 들어가 스노클링하면 1,500페소입니다. 구명조끼와 스포터 안내, 30분 관람이 포함되고, 마스크·스노클 대여와 환경료는 별도일 수 있습니다."],
            ["선크림을 바르면 안 되나요?",
             "나노 입자나 벤조페논-2가 든 선크림은 금지됩니다. 투어에 따라 어떤 자외선 차단제도 바르지 말라고 안내합니다. 래시가드와 모자로 가리고, 화장은 물에 들어가기 전에 지우세요."],
            ["투말로그 폭포는 지금 갈 수 있나요?",
             "2026년 10월 28일부터 엘니뇨 영향으로 휴장 중이고 재개 일정은 나오지 않았습니다. 폭포를 포함한 프라이빗 투어는 그동안 오슬롭 헤리티지 공원으로 대체합니다. 예약 전에 상품 공지를 확인하세요."],
            ["가와산 캐녀닝은 수영을 못 해도 되나요?",
             "구명조끼를 입고 헬멧을 쓰기 때문에 수영을 못 해도 코스를 끝낼 수 있습니다. 다만 물을 무서워하면 힘들고, 점프는 1~9m까지 전부 선택입니다. 우기에는 수위가 올라 당일 중단될 수 있습니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "guam-dolphin-watching-underwater-world-guide",
        "category": "대만·괌",
        "navTitle": "괌 돌핀·수족관 — 휴관 주의",
        "h1": "괌 돌핀크루즈, <em>수족관은 2027년에</em>",
        "seoTitle": "괌 돌핀크루즈 $66·사랑의 절벽 $3 — 언더워터월드 2027년 재개장 (2026) | 트립픽",
        "dek": "언더워터월드는 2025년 10월부터 휴관, 재개장은 2027년 봄입니다. 대신 피시아이 수중전망대+돌핀크루즈가 성인 $66, 사랑의 절벽은 $3입니다.",
        "desc": "괌 돌핀크루즈·수중전망대·사랑의 절벽 정리. 언더워터월드 휴관(2027 봄 재개), 피시아이 성인 $66·청소년 $54·어린이 $33, 사랑의 절벽 $3·09:00~19:00, 2인 $138. 2026-12-06 확인.",
        "keywords": "괌 돌핀크루즈, 괌 수족관, 언더워터월드 휴관, 피시아이 마린파크, 괌 사랑의 절벽, 투 러버스 포인트, 괌 가볼만한곳, 괌 액티비티 가격",
        "image": "images/v97/guam-dolphin-watching-underwater-world-guide.jpg",
        "ogImage": "images/og/v97-guam-og.jpg",
        "imageAlt": "투몬 베이와 사랑의 절벽",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "guam",
        "tours": ["gu_p1", "gu_p2", "gu_p3"],
        "essentials": ["gu-esim-trip-101949204", "cp-waterproof-sinji", "cp-powerbank-spidy"],
        "related": ["guam-4n5d-course", "guam-resorts", "guam-vs-saipan-comparison",
                    "guam-saipan-rental-car-license-guide",
                    "hawaii-guam-travel-tips-resort-fee-guide"],
        "ctaTitle": "괌 날짜로 항공·숙소 비교",
        "ctaText": "투몬 숙소와 돌핀크루즈·전망대 투어를 같은 기준으로 계산합니다.",
        "fxNote": "1달러 = 1,319원(2026-12-06 고시)",
        "faq": [
            ["언더워터월드는 지금 문을 열었나요?",
             "아니요. 2025년 3월 '아쿠아리움 오브 괌'으로 이름을 바꾸고, 그해 10월부터 500만 달러 규모 개보수로 휴관했습니다. 재개장은 2027년 봄으로 연기됐습니다."],
            ["수족관 대신 어디로 가야 하나요?",
             "피티 베이의 피시아이 마린파크로 가면 됩니다. 300m 다리를 건너 수심 6m 전망대에 내려가 산호와 물고기를 보고, 같은 표로 돌핀크루즈를 탑니다."],
            ["돌핀크루즈 요금은 얼마인가요?",
             "성인 $66, 청소년(12~20세) $54, 어린이(4~11세) $33, 3세 이하 무료입니다. 호텔 픽업은 성인 $15, 어린이 $10이 더 붙고, 전체 소요는 2시간 20분입니다."],
            ["돌고래를 꼭 볼 수 있나요?",
             "야생 스피너돌고래라 만날 수 있다는 보장이 없고, 못 봐도 환불되지 않습니다. 바다가 거칠면 크루즈가 취소되거나 일정이 바뀔 수 있습니다."],
            ["사랑의 절벽 입장료와 시간은?",
             "입장료 $3이고 09:00~19:00 운영합니다. 해발 400피트 절벽 전망대에서 투몬 베이를 보고, 15~30분이면 충분합니다. 주차는 무료입니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "okinawa-kerama-snorkeling-ferry-tokashiki-guide",
        "category": "일본",
        "navTitle": "오키나와 케라마 — 도카시키 페리",
        "h1": "케라마, <em>배 시간이 하루를 정합니다</em>",
        "seoTitle": "도카시키 페리 4,180엔·아하렌 버스 400엔·구명조끼 필수 (2026) | 트립픽",
        "dek": "나하 토마리항에서 페리 2,200엔·70분, 고속선 3,300엔·40분입니다. 12월 우도 막배는 15:30, 아하렌 해변 버스는 400엔. 12월은 감시원이 없습니다.",
        "desc": "오키나와 케라마 도카시키 당일치기. 페리 2,200/4,180엔·고속선 3,300/6,270엔(2026-10-01 인상), 아하렌 버스 400엔, 구명조끼 필수, 12월 막배 15:30·감시원 없음. 2026-12-06 확인.",
        "keywords": "도카시키 페리, 케라마 제도 당일치기, 아하렌 해변, 마린라이너 도카시키, 나하 토마리항, 오키나와 스노클링, 도카시키 시간표, 케라마 블루",
        "image": "images/v97/okinawa-kerama-snorkeling-ferry-tokashiki-guide.jpg",
        "ogImage": "images/og/v97-tokashiki-og.jpg",
        "imageAlt": "도카시키섬 아하렌 해변",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "okinawa",
        "tours": ["v74_okinawa_north_bus", "v74_okinawa_monorail", "v74_okinawa_north_group"],
        "essentials": ["jp-esim-trip-37658069", "cp-waterproof-sinji", "cp-powerbank-spidy"],
        "related": ["okinawa-3n4d-course", "okinawa-churaumi-northern-course",
                    "okinawa-rental-car-bus-guide", "okinawa-travel-tips-weather-driving-guide",
                    "okinawa-winter-whale-watching-course",
                    "okinawa-kokusai-street-senagajima-guide"],
        "ctaTitle": "오키나와 날짜로 항공·숙소 비교",
        "ctaText": "나하 숙소와 오키나와 액티비티를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 821원(2026-12-06 고시)",
        "faq": [
            ["페리와 고속선 중 무엇이 낫나요?",
             "당일치기라면 고속선입니다. 09:00에 나가 09:40에 도착해 16:00 배로 돌아오면 섬에서 6시간 20분을 씁니다. 페리는 10:00에 나가 11:10에 도착해 15:30에 돌아오므로 4시간 20분뿐입니다."],
            ["요금은 얼마인가요?",
             "2026년 10월 1일 인상 후 페리 어른 편도 2,200엔·왕복 4,180엔, 고속선 편도 3,300엔·왕복 6,270엔입니다. 고등학생 이상은 환경협력세 100엔이 별도입니다."],
            ["12월에도 배가 다니나요?",
             "페리는 다니지만 고속선은 2026년 11월 16일~12월 11일 정비로 전부 쉬었습니다. 12월 페리 막배는 15:30이고, 풍랑이 심하면 결항하거나 조기 막배합니다."],
            ["아하렌 해변까지 어떻게 가나요?",
             "항구에서 4.5km입니다. 마을버스가 15분 걸리고 어른 400엔, 어린이 200엔이며 내릴 때 현금으로 냅니다. 택시는 1,500엔 안팎, 도보는 1시간입니다."],
            ["스노클링할 때 무엇을 지켜야 하나요?",
             "감시 구역 안에서는 구명조끼를 반드시 입어야 합니다. 산호를 밟거나 거북을 쫓지 말고, 먹이를 주지 마세요. 12월은 감시원이 없으니 혼자 입수하지 말고 현지 렌탈숍 안내를 따르세요."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "chiangmai-doi-inthanon-national-park-tour-guide",
        "category": "동남아",
        "navTitle": "도이인타논 — 300바트·일출",
        "h1": "도이인타논, <em>2,565m에서 맞는 06:44</em>",
        "seoTitle": "치앙마이 도이인타논 입장료 300바트·일출 06:44·꺼우매빤 200바트 (2026) | 트립픽",
        "dek": "외국인 성인 300바트, 차량 30바트, 왕실 파고다 100바트입니다. 12월 일출은 06:44, 꺼우매빤은 11월~5월만 열고 가이드 200바트가 붙습니다.",
        "desc": "치앙마이 도이인타논 총정리. 외국인 300바트·어린이 150·차 30·파고다 100바트, 일출 06:44·일몰 17:48, 꺼우매빤 11/1~5/31·가이드 200바트, 정상 0~5도, 2인 입장 1,030바트. 2026-12-06 확인.",
        "keywords": "도이인타논 입장료, 치앙마이 도이인타논 투어, 꺼우매빤 트레킹, 왕실 파고다, 도이인타논 일출, 치앙마이 근교, 도이인타논 300바트, 태국 국립공원",
        "image": "images/v97/chiangmai-doi-inthanon-national-park-tour-guide.jpg",
        "ogImage": "images/og/v97-inthanon-og.jpg",
        "imageAlt": "도이인타논의 쌍둥이 왕실 파고다",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "chiangmai",
        "tours": ["v74_chiangmai_intanon", "v74_chiangmai_chiangrai", "v74_chiangmai_elephant"],
        "essentials": ["th-esim-usimsa-3d", "cp-powerbank-spidy", "cp-umbrella-crocodile"],
        "related": ["chiangmai-bangkok-cool-season-guide", "chiangmai-chiangrai-white-temple-tour",
                    "chiangmai-nimman-sunday-market-cafe-guide",
                    "thai-songkran-chiangmai-bangkok-guide", "thailand-cities-comparison-guide"],
        "ctaTitle": "치앙마이 날짜로 항공·숙소 비교",
        "ctaText": "올드시티 숙소와 도이인타논 투어를 같은 기준으로 계산합니다.",
        "fxNote": "1밧 = 38.79원(2026-12-06 고시)",
        "faq": [
            ["입장료는 얼마인가요?",
             "외국인 성인 300바트, 어린이(3~14세) 150바트입니다. 승용차 1대 30바트, 오토바이 20바트가 따로 붙고, 왕실 파고다는 1인 100바트, 농업연구소는 20바트를 더 받습니다."],
            ["일출은 몇 시인가요?",
             "2026년 12월 6일 도이인타논 일출은 06:44, 일몰은 17:48입니다. 공원 입구가 05:30에 열므로, 04:30에 치앙마이를 출발하면 06:20 전후 정상에 도착합니다."],
            ["꺼우매빤은 언제 열리나요?",
             "11월 1일부터 5월 31일까지만 열고, 6~10월 우기에는 닫습니다. 혼몽족 가이드가 의무이고 그룹당 200바트(최대 10명)를 냅니다. 42km 지점에서 등록합니다."],
            ["12월에는 얼마나 추운가요?",
             "정상 새벽은 0~5도까지 내려가고, 시내보다 10~15도 낮습니다. 1월에는 서리가 내리는 날도 있습니다. 해가 뜨면 15도 안팎이지만, 안개가 끼면 종일 춥습니다."],
            ["투어와 자유여행 중 무엇이 낫나요?",
             "일출을 보려면 새벽 출발이 필요해 투어가 편합니다. 1인 50,269원부터 있고 입장료·차량·가이드가 포함된 상품이 많습니다. 운전에 자신이 있으면 렌터카가 2인 6만~9만 원으로 쌉니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "singapore-sentosa-skyline-luge-cable-car-guide",
        "category": "동남아",
        "navTitle": "센토사 — 루지·케이블카·쇼",
        "h1": "센토사, <em>루지 31달러와 쇼 19.80달러</em>",
        "seoTitle": "센토사 스카이라인 루지 3회 S$31·스카이패스 S$32.90·윙스 오브 타임 (2026) | 트립픽",
        "dek": "루지 3회는 시간대별 S$31·36·42, 두 노선 스카이패스는 S$32.90, 윙스 오브 타임은 19:40·20:40에 S$19.80입니다. 루지와 케이블카는 다른 시설입니다.",
        "desc": "센토사 루지·케이블카·윙스 오브 타임 총정리. 루지 2/3/4회 28~45달러, 스카이패스 35/32.90, 윙스 22/19.80, 운영 08:45~22:00, 2인 170,459원, 12월 비 주의. 2026-12-06 확인.",
        "keywords": "센토사 루지 가격, 스카이라인 루지, 싱가포르 케이블카 스카이패스, 윙스 오브 타임 예약, 센토사 익스프레스, 임바이아 루카우드, 센토사 야경, 싱가포르 가볼만한곳",
        "image": "images/v97/singapore-sentosa-skyline-luge-cable-car-guide.jpg",
        "ogImage": "images/og/v97-sentosa-og.jpg",
        "imageAlt": "센토사 스카이라인 루지",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "singapore",
        "tours": ["sg_uss", "sg_gardens", "singapore_halfday"],
        "essentials": ["sg-esim-trip-46011732", "sg-attractions-pass", "cp-powerbank-spidy"],
        "related": ["singapore-sentosa-universal-studios-guide", "singapore-3n4d-course-budget",
                    "singapore-ez-link-vs-tourist-pass-vs-contactless-guide",
                    "singapore-gardens-by-the-bay-mbs-skypark-guide",
                    "singapore-travel-tips-etiquette-fine-guide",
                    "singapore-changi-jewel-rain-vortex-guide"],
        "ctaTitle": "싱가포르 날짜로 항공·숙소 비교",
        "ctaText": "하버프론트 숙소와 센토사 입장권을 같은 기준으로 계산합니다.",
        "fxNote": "싱가포르달러 기준 · 1달러 = 1,018.33원(2026-12-06 고시)",
        "faq": [
            ["루지 가격은 얼마인가요?",
             "2회 S$28~39, 3회 S$31~42, 4회 S$34~45입니다. 시간대에 따라 스마트세이버(10:00~12:00)·에센셜·피크로 나뉘고, 스마트세이버는 날짜·시간 변경이 안 됩니다."],
            ["케이블카와 루지는 같은 건가요?",
             "아닙니다. 루지는 카트와 스카이라이드(체어리프트)이고, 케이블카는 마운트페이버·센토사 두 노선을 오가는 별도 시설입니다. 표도 판매처도 다릅니다."],
            ["스카이패스는 얼마인가요?",
             "성인 정가 S$35, 온라인 S$32.90입니다. 마운트페이버 라인만 왕복하면 S$33, 센토사 라인만이면 S$17입니다. 08:45~22:00 운행하고 마지막 탑승은 21:30입니다."],
            ["윙스 오브 타임은 몇 시인가요?",
             "19:40과 20:40 두 회차이고 약 20분입니다. 표준석 정가 S$22, 온라인 S$19.80(19:40)·S$18.70(20:40)이고, 2026년 10월 1일부터 회차 예약이 필요합니다."],
            ["비가 오면 어떻게 되나요?",
             "루지는 트랙이 미끄러워 일시 중단될 수 있고, 케이블카는 강풍에 멈춥니다. 윙스 오브 타임은 비가 와도 진행되며, 표는 환불·교환이 되지 않습니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "cebu-oslob-whaleshark-kawasan-canyoneering-guide": {
        "hub": "cebu", "regions": ["ph"], "tags": ["액티비티", "해양", "당일치기"],
        "takeaway": "고래상어 스노클링 1,500페소·관람 1,000페소, 픽업 04:00~05:00. 물속 30분, 몸통 3m·선크림 금지. 투말로그 폭포는 2026-10-28부터 휴장.",
        "facts": [["스노클링", "1,500페소"], ["픽업", "04:00"]],
    },
    "guam-dolphin-watching-underwater-world-guide": {
        "hub": "guam", "regions": ["gu"], "tags": ["해양", "액티비티", "가족"],
        "takeaway": "언더워터월드는 2027년 봄 재개장. 그전에는 피시아이 수중전망대+돌핀크루즈 성인 $66, 사랑의 절벽 $3이 답입니다.",
        "facts": [["피시아이", "$66"], ["사랑의 절벽", "$3"]],
    },
    "okinawa-kerama-snorkeling-ferry-tokashiki-guide": {
        "hub": "okinawa", "regions": ["jp"], "tags": ["섬", "스노클링", "교통"],
        "takeaway": "토마리항에서 페리 4,180엔·70분, 고속선 6,270엔·40분. 12월 막배 15:30, 아하렌 버스 400엔, 감시 구역은 구명조끼 필수.",
        "facts": [["페리 왕복", "4,180엔"], ["아하렌 버스", "400엔"]],
    },
    "chiangmai-doi-inthanon-national-park-tour-guide": {
        "hub": "chiangmai", "regions": ["th"], "tags": ["국립공원", "트레킹", "일출"],
        "takeaway": "외국인 300바트+차 30바트+파고다 100바트. 12월 일출 06:44, 꺼우매빤은 11~5월만 열고 가이드 200바트.",
        "facts": [["입장", "300바트"], ["일출", "06:44"]],
    },
    "singapore-sentosa-skyline-luge-cable-car-guide": {
        "hub": "singapore", "regions": ["sg"], "tags": ["테마파크", "야경", "티켓"],
        "takeaway": "루지 3회 S$31~42, 스카이패스 S$32.90, 윙스 오브 타임 S$19.80. 2인 17만~19만 원, 쇼는 회차 예약 필수.",
        "facts": [["루지 3회", "S$31"], ["윙스", "S$19.80"]],
    },
}

HUBS = {
    "cebu": ["cebu-oslob-whaleshark-kawasan-canyoneering-guide"],
    "guam": ["guam-dolphin-watching-underwater-world-guide"],
    "okinawa": ["okinawa-kerama-snorkeling-ferry-tokashiki-guide"],
    "chiangmai": ["chiangmai-doi-inthanon-national-park-tour-guide"],
    "singapore": ["singapore-sentosa-skyline-luge-cable-car-guide"],
}

BACK = {}
for item in NEW:
    for target in item["related"]:
        BACK.setdefault(target, []).append(item["slug"])


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v97b2pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v97b2pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        before = {x["slug"] for x in g["guides"]}
        item = dict(item)
        g["guides"].append(item)
        item["related"] = [r for r in item["related"] if r in before]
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
                rel.insert(1 if rel else 0, dst)
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v97b2pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v97b2pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v97b2pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v97b2pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        for slug in HUBS.get(hub["slug"]) or []:
            if slug not in hub.setdefault("guides", []):
                hub["guides"].append(slug)
                hub["updated"] = DATE
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
