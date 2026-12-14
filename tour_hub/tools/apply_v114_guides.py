#!/usr/bin/env python3
"""v114: 신규 가이드 5편(454→459)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v114_guides.py

주제(기존 454편 슬러그·제목·키워드 대조):
  · 도쿄 해리포터 스튜디오 예매·동선 — 런던 스튜디오 글만 있고 도쿄 전용 글 0건
  · 시즈오카·후지산 조망 2박3일 — 시즈오카 전용 글 0건(하코네·가와구치코 글과 별개)
  · 할슈타트·잘츠카머구트 — 오스트리아 전용 글 0건(빈·부다페스트 글은 헝가리 중심)
  · 아오모리 오이라세·스카유 — 아오모리 글은 하코다테 묶음 1편뿐
  · 사그라다 파밀리아 예매·종탑 — 기존 바르셀로나 글은 '하루 코스' 중심, 예매·탑 비교 전용 글 0건
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-14"

NEW = [
    {
        "slug": "tokyo-harry-potter-studio-booking-guide",
        "category": "일본",
        "navTitle": "도쿄 해리포터 스튜디오 — 6,600엔 예매",
        "h1": "도쿄 해리포터 스튜디오, <em>예매가 절반</em>",
        "seoTitle": "도쿄 해리포터 스튜디오 예매 — 6,600~7,300엔·버터비어 1,280 | 트립픽",
        "dek": "성인 6,600~7,300엔, 주말·연말은 7,300엔입니다. 관람 3~4시간, 버터비어 1,280엔, 디지털 가이드 1,480엔이고 환불은 안 됩니다.",
        "desc": "도쿄 해리포터 스튜디오 예매 정리. 성인 6,600~7,300엔·12월 날짜별 가격, 도시마엔역 도보 2분, 관람 4시간, 버터비어 1,280·디지털 가이드 1,480, 변경 1,500엔까지 2026-12-14 확인.",
        "keywords": "도쿄 해리포터 스튜디오, 스튜디오 도쿄 예매, 해리포터 스튜디오 티켓 가격, 도시마엔 역, 버터비어 가격, 디지털 가이드 1,480엔, 스튜디오 도쿄 휴관일, 도쿄 해리포터 예약",
        "image": "images/v114/tokyo-harry-potter-studio-booking-guide.jpg",
        "ogImage": "images/og/v114-tokyo-hp-og.jpg",
        "imageAlt": "도쿄 해리포터 스튜디오 입구",
        "imageCredit": "사진: Asanagi / Wikimedia Commons, CC0",
        "toolHub": "tokyo",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-neckpillow-rango", "cp-powerbank-spidy"],
        "related": [
            "london-harry-potter-studio-booking-guide", "tokyo-3n4d-course-budget",
            "tokyo-subway-pass-vs-suica-guide", "japan-shinkansen-jr-pass-guide",
            "tokyo-winter-illumination-yearend-guide", "tokyo-kamakura-enoshima-daytrip",
        ],
        "ctaTitle": "도쿄 스튜디오",
        "ctaText": "티켓은 공식 사이트에서 날짜·시간 지정으로 먼저 잡으세요. 평일 오전이 6,600엔으로 가장 싸고, 관람은 3~4시간을 잡아야 합니다.",
        "fxNote": "2026-12-14 확인 · wbstudiotour.jp 공식 요금표·운영 캘린더·액세스 안내 기준 · 100엔 = 838원",
        "faq": [
            ["도쿄 해리포터 스튜디오 티켓은 얼마인가요?",
             "성인(18세 이상) 6,600~7,300엔, 중고생(12~17세) 5,500~6,000엔, 어린이(4~11세) 4,000~4,400엔입니다. 2026년 7월 1일 입장분부터 적용된 가격이고, 주말과 연말은 7,300엔, 평일은 6,600엔입니다."],
            ["현장에서 표를 살 수 있나요?",
             "현장 매표소가 있지만 원하는 날짜·시간이 남아 있다는 보장이 없어 사전 예약이 권장됩니다. 공식 사이트·앱·편의점에서 미리 사는 편이 안전하고, 비공인 재판매 사이트에서 산 표는 입장이 거절될 수 있습니다."],
            ["환불이나 날짜 변경이 되나요?",
             "환불은 되지 않습니다. 날짜·시간 변경은 원래 예약 시각 전에 방문자 서비스에 연락해 1회당 1,500엔을 내면 됩니다. 노쇼는 전액 손실입니다."],
            ["관람 시간은 얼마나 걸리나요?",
             "평균 4시간입니다. 사진을 적게 찍고 빠르게 보면 3시간, 사진과 식사를 넣으면 4시간 30분까지 봅니다. 예약 시간 1시간 전(첫 타임 30분 전)부터 입장 구역에 들어갈 수 있습니다."],
            ["도시마엔 역에서 어떻게 가나요?",
             "세이부 도시마선 도시마엔 역에서 도보 2분입니다. 이케부쿠로에서 직통 13~17분, 신주쿠에서는 도에이 오에도선으로 20분입니다. 두 역은 이름만 같고 개찰구가 따로 있습니다."],
        ],
    },
    {
        "slug": "shizuoka-fuji-view-2n3d-guide",
        "category": "일본",
        "navTitle": "시즈오카·후지산 2박3일 — 패스 6,500엔",
        "h1": "시즈오카 2박3일, <em>바다에서 보는 후지산</em>",
        "seoTitle": "시즈오카·후지산 2박3일 — 주유패스 6,500엔·공항버스 1,200 | 트립픽",
        "dek": "공항버스 1,200엔·50분, 주유 패스 미니 6,500엔으로 3일 교통을 덮습니다. 니혼다이라 로프웨이는 12월 1~21일 운휴입니다.",
        "desc": "시즈오카·후지산 2박3일 정리. 공항버스 1,200엔·50분, 주유패스 미니 6,500엔(연속 3일), 로프웨이 1,250엔·12월 1~21일 운휴, 세계유산센터 500엔, 미호노마쓰바라 무료까지 2026-12-14 공식 확인.",
        "keywords": "시즈오카 2박3일, 후지산 보이는 곳, 시즈오카 공항버스 1,200엔, 후지산 시즈오카 에리어 주유패스 미니, 니혼다이라 로프웨이 요금, 구능산 도쇼구 입장료, 미호노마쓰바라 가는 법, 후지산 세계유산센터 관람료",
        "image": "images/v114/shizuoka-fuji-view-2n3d-guide.jpg",
        "ogImage": "images/og/v114-shizuoka-og.jpg",
        "imageAlt": "니혼다이라에서 본 후지산과 시미즈 항구",
        "imageCredit": "사진: Alpsdake / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "tokyo",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-umbrella-crocodile", "cp-passport-reindeer"],
        "related": [
            "hakone-kawaguchiko-fuji-onsen-course", "tokyo-fuji-tour",
            "yamanashi-fujiq-highland-ticket-guide", "tokyo-3n4d-course-budget",
            "japan-shinkansen-jr-pass-guide", "japan-winter-clothing",
        ],
        "ctaTitle": "시즈오카 2박",
        "ctaText": "3일 교통은 주유 패스 미니 6,500엔으로 묶고, 후지산 뷰는 오전에 몰아 넣으세요. 12월 21일까지는 로프웨이가 멈춥니다.",
        "fxNote": "2026-12-14 확인 · mtfuji-shizuokaairport.jp·touristpass.jp·ropeway.shizutetsu.co.jp·kunozan-toshogu.or.jp·nihondaira-yume-terrace.jp·mtfuji-whc.jp 기준 · 100엔 = 838원",
        "faq": [
            ["시즈오카 공항에서 시내까지 얼마인가요?",
             "시즈테츠 저스트라인 버스로 성인 1,200엔, 시즈오카역까지 약 50분입니다. 예약은 필요 없고 좌석 정원제이며, 교통계 IC와 카드 터치 결제가 됩니다."],
            ["주유 패스 미니는 얼마이고 무엇이 포함되나요?",
             "성인 6,500엔(어린이 3,250엔), 연속 3일입니다. JR 재래선 자유석(아타미~도요하시, 누마즈~마쓰다, 후지~시모베온천)과 이즈하코네 철도, 지정 버스, 시미즈~도이 페리가 포함되고 신칸센은 제외됩니다."],
            ["니혼다이라 로프웨이는 언제 운휴하나요?",
             "2026년 12월 1일~21일 설비 갱신 공사로 운휴합니다. 이 기간 구능산 도쇼구는 표참도 1,159계단으로 오르거나 일정에서 빼는 편이 낫습니다. 운임은 왕복 1,250엔, 편도 700엔입니다."],
            ["후지산은 언제 가장 잘 보이나요?",
             "12월은 공기가 맑아 후지산이 잘 보이는 달입니다. 다만 해가 16시 40분 전후로 지므로 오전 9~11시에 미호노마쓰바라와 니혼다이라를 넣어야 합니다. 오후에는 산 쪽이 역광입니다."],
            ["미호노마쓰바라는 입장료가 있나요?",
             "무료입니다. 주차장도 무료이고, 시미즈역에서 버스로 25분 안팎입니다. 세계유산 후지산의 구성 자산으로, 소나무 숲 너머로 후지산이 보입니다."],
        ],
    },
    {
        "slug": "hallstatt-salzkammergut-daytrip-guide",
        "category": "유럽·장거리",
        "navTitle": "할슈타트 당일치기 — 소금광산 49유로",
        "h1": "할슈타트, <em>버스·기차·배</em>로 들어가기",
        "seoTitle": "할슈타트 당일치기 — 소금광산 49유로·페리 4유로·버스 150 | 트립픽",
        "dek": "잘츠부르크에서 150번 버스 12.80유로와 기차·페리 4유로로 2시간. 소금광산 콤보 49유로, 겨울 마지막 투어는 14:50입니다.",
        "desc": "할슈타트 당일치기 정리. 잘츠부르크 150번 버스 12.80유로·기차·페리 4유로(현금), 소금광산+푸니쿨라 49유로, 겨울 마지막 투어 14:50·1/7~29 휴관, 다흐슈타인 12/19부터 47.60유로까지 2026-12-14 확인.",
        "keywords": "할슈타트 당일치기, 잘츠부르크 할슈타트 가는 법, 150번 버스 요금, 할슈타트 페리 4유로, 잘츠벨텐 소금광산 가격, 할슈타트 겨울 운영시간, 다흐슈타인 크리펜슈타인 요금, 5핑거스 가는 법",
        "image": "images/v114/hallstatt-salzkammergut-daytrip-guide.jpg",
        "ogImage": "images/og/v114-hallstatt-og.jpg",
        "imageAlt": "할슈타트 호수와 마을",
        "imageCredit": "사진: Gopavasanth / Wikimedia Commons, CC BY 4.0",
        "toolHub": "switzerland",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-umbrella-crocodile", "cp-powerbank-spidy"],
        "related": [
            "europe-christmas-market-winter-course", "eastern-europe-prague-vienna-budapest",
            "europe-train-eurail-vs-point", "europe-ees-etias-guide",
            "travel-adapter-voltage-world-guide", "europe-pickpocket-tax-refund-guide",
        ],
        "ctaTitle": "할슈타트",
        "ctaText": "소금광산 마지막 투어가 14:50이니 오전에 도착하세요. 페리는 현금만 받고, 12월 19일 전에는 다흐슈타인 케이블카가 쉽니다.",
        "fxNote": "2026-12-14 확인 · salzburg-verkehr.at·oebb.at·hallstattschifffahrt.at·salzwelten.at·dachstein-salzkammergut.com 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["잘츠부르크에서 할슈타트까지 얼마나 걸리나요?",
             "150번 버스로 바트이슐까지 1시간 8~26분, 기차로 할슈타트역까지 40분, 페리로 7분입니다. 총 1시간 54분~2시간 14분이고, 기차만 타면 2시간 16~41분입니다."],
            ["교통비는 얼마인가요?",
             "미라벨플라츠에서 바트이슐까지 12.80유로, 할슈타트 란까지 직통 16.70유로입니다. 기차는 잘츠부르크~할슈타트역 스파르 9.90유로부터, 페리는 편도 4유로·왕복 8유로이고 배 안에서 현금으로 냅니다."],
            ["소금광산은 얼마이고 언제까지 들어가나요?",
             "광산+푸니쿨라 콤보가 성인 49유로, 어린이 23유로입니다. 겨울(11/2~1/6) 마지막 투어가 14:50이고, 12월 24·31일은 휴무, 2027년 1월 7~29일은 정비로 닫습니다."],
            ["5핑거스는 12월에 갈 수 있나요?",
             "다흐슈타인 크리펜슈타인 케이블카 겨울 시즌이 2026년 12월 19일에 시작합니다. 그 전에는 운휴라 갈 수 없고, 시즌 중에는 파노라마 티켓 성인 47.60유로(온라인)·50.70유로(현장)입니다."],
            ["당일치기와 1박 중 어느 쪽이 낫나요?",
             "교통과 입장만 보면 1인 107.60유로로 당일치기가 가능합니다. 다만 17시 이후 마을이 조용해지고 아침 풍경이 좋아 1박을 넣으면 만족도가 높습니다. 12월에는 문 닫는 숙소가 많아 일찍 예약해야 합니다."],
        ],
    },
    {
        "slug": "aomori-oirase-gorge-sukayu-onsen-guide",
        "category": "일본",
        "navTitle": "아오모리·오이라세 겨울 — 스카유 1,500엔",
        "h1": "아오모리 2박3일, <em>눈의 계류와 온천</em>",
        "seoTitle": "아오모리·오이라세 겨울 2박3일 — 스카유 1,500·빙폭 3,300 | 트립픽",
        "dek": "인천–아오모리 주 5회, 공항버스 860엔. 겨울 스카유행은 핫코다호 3왕복 1,570엔이고 오이라세 빙폭은 12월 25일부터입니다.",
        "desc": "아오모리·오이라세 겨울 2박3일 정리. 인천–아오모리 주 5회·2시간 35분, 공항버스 860엔, 핫코다호 1,570엔·예약 300엔, 스카유 1,500엔, 빙폭 투어 3,300엔까지 2026-12-14 공식 확인.",
        "keywords": "아오모리 겨울 여행, 오이라세 계류 겨울, 스카유 온천 입욕료, 히바 천인풍로, 핫코다 로프웨이 수빙, 핫코다호 예약, 오이라세 빙폭 투어, 인천 아오모리 항공편",
        "image": "images/v114/aomori-oirase-gorge-sukayu-onsen-guide.jpg",
        "ogImage": "images/og/v114-aomori-og.jpg",
        "imageAlt": "눈 덮인 스카유 온천",
        "imageCredit": "사진: Nogiuchi / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": "sapporo",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-neckpillow-rango", "cp-powerbank-spidy"],
        "related": [
            "aomori-hakodate-tohoku-winter-course", "japan-winter-clothing",
            "japan-ryokan-onsen-etiquette-budget", "japan-rental-car-etc-guide",
            "sendai-zao-snow-monster-ginzan-onsen-course", "japan-shinkansen-jr-pass-guide",
        ],
        "ctaTitle": "아오모리 겨울",
        "ctaText": "스카유행은 1일 3왕복이라 가는 편을 정할 때 오는 편도 함께 정하세요. 오이라세 빙폭은 12월 25일부터 열립니다.",
        "fxNote": "2026-12-14 확인 · jrbustohoku.co.jp·hakkoda-ropeway.jp·sukayu.jp·nebuta.jp·towada.travel·대한항공 스케줄 기준 · 100엔 = 838원",
        "faq": [
            ["인천에서 아오모리 직항이 있나요?",
             "대한항공 KE2193이 인천 10:05 출발, 아오모리 12:40 도착으로 주 5회(화·목·금·토·일) 운항합니다. 비행시간은 2시간 35분입니다."],
            ["겨울에 오이라세 계류에 갈 수 있나요?",
             "일반 버스는 11월 12일부터 운휴합니다. 하치노헤발 '겨울 오이라세호'가 12월 25일~2월 28일 특정일에만 다니고, 가이드 동행 빙폭 투어(성인 3,300~4,400엔)를 예약하면 들어갈 수 있습니다."],
            ["스카유 온천은 얼마인가요?",
             "2026년 12월 1일부터 성인 1,500엔(초등 500엔, 미취학 무료)이고 타월 대여가 포함됩니다. 9:00~16:00, 접수는 15:30까지이며 자판기에서 현금으로 표를 삽니다."],
            ["아오모리역에서 스카유까지 어떻게 가나요?",
             "JR버스 핫코다호로 1시간 15분 안팎, 1,570엔입니다. 1일 3왕복(08:10·09:20·10:50)이고 아오모리역·신아오모리역에서 타려면 예약(1석 300엔)이 필요합니다."],
            ["핫코다 로프웨이는 얼마인가요?",
             "성인 왕복 2,500엔, 편도 1,550엔입니다. 11월 중순~2월은 마지막 하행이 15:40이고, 풍속 25m/s 이상이면 운휴합니다. 로프웨이앞에서 스카유까지 버스로 200엔입니다."],
        ],
    },
    {
        "slug": "barcelona-sagrada-familia-tickets-towers-guide",
        "category": "유럽·장거리",
        "navTitle": "사그라다 파밀리아 — 종탑 36유로 비교",
        "h1": "사그라다 파밀리아, <em>종탑까지</em> 예매하기",
        "seoTitle": "사그라다 파밀리아 예매 — 종탑 36유로·나티비다드 vs 파시온 | 트립픽",
        "dek": "기본 26유로, 종탑 포함 36유로, 가이드+종탑 40유로입니다. 탑은 예약할 때 고르고, 올라갈 때 엘리베이터·내려올 때 계단입니다.",
        "desc": "사그라다 파밀리아 예매·종탑 정리. 기본 26유로·종탑 36유로·가이드+종탑 40유로, 나티비다드 vs 파시온 비교, 6세 미만 불가, 12월 9~18시 운영, 한국어 오디오 앱 가이드까지 2026-12-14 공식 확인.",
        "keywords": "사그라다 파밀리아 예매, 사그라다 파밀리아 종탑, 나티비다드 탑 파시온 탑, 사그라다 입장료 26유로, 사그라다 파밀리아 오디오 가이드 한국어, 사그라다 파밀리아 운영시간, 사그라다 파밀리아 메트로",
        "image": "images/v114/barcelona-sagrada-familia-tickets-towers-guide.jpg",
        "ogImage": "images/og/v114-sagrada-og.jpg",
        "imageAlt": "사그라다 파밀리아 나티비다드 탑",
        "imageCredit": "사진: Ank Kumar / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "barcelona",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "barcelona-gaudi-montserrat-3n4d-guide", "barcelona-sagrada-familia-park-guell-guide",
            "spain-barcelona-madrid", "spain-travel-tips-siesta-dining-guide",
            "europe-ees-etias-guide", "europe-pickpocket-tax-refund-guide",
        ],
        "ctaTitle": "사그라다 종탑",
        "ctaText": "처음이라면 나티비다드 탑을 권합니다. 탑이 매진이면 다른 탑으로 잡으세요. 6세 미만은 오를 수 없고, 비·강풍에는 닫힙니다.",
        "fxNote": "2026-12-14 확인 · sagradafamilia.org 공식 티켓·요금표·운영시간·약관·공식 앱 안내 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["사그라다 파밀리아 티켓 가격은 얼마인가요?",
             "기본 26유로, 가이드 투어 30유로, 종탑 포함 36유로, 가이드+종탑 40유로입니다. 30세 미만·학생은 24/34/38유로, 은퇴자는 21/28/32유로, 11세 미만과 장애인은 무료입니다."],
            ["종탑은 어느 쪽을 골라야 하나요?",
             "나티비다드 탑은 동쪽 바다 쪽, 파시온 탑은 시내 중심을 봅니다. 가격과 방식은 같고, 처음이라면 가우디가 직접 지켜본 나티비다드를 권합니다. 탑은 예약할 때 정해집니다."],
            ["종탑에 아이와 함께 오를 수 있나요?",
             "6세 미만은 불가능하고 16세 미만은 보호자 동반이 필요합니다. 휠체어·유모차는 탈 수 없고, 가방은 오르기 전 사물함에 맡깁니다. 비나 강풍에는 탑이 닫히고 환불되지 않습니다."],
            ["예약은 어디서 하나요?",
             "공식 사이트와 공식 앱에서만 판매합니다. \"티켓은 온라인에서만 구매할 수 있습니다\"고 공식 안내에 적혀 있고, 재판매 사이트는 40유로 안팎으로 더 비쌉니다."],
            ["한국어 오디오 가이드가 있나요?",
             "공식 앱에서 오디오 가이드를 내려받을 수 있고 한국어를 포함한 19개 언어를 지원합니다. 티켓을 앱에 연결하면 입장과 가이드를 함께 쓸 수 있습니다."],
        ],
    },
]

EXTRA = {
    "tokyo-harry-potter-studio-booking-guide": {"hub": "tokyo", "regions": ["jp"], "tags": ["예약", "일정"], "stayRegions": []},
    "shizuoka-fuji-view-2n3d-guide": {"hub": "tokyo", "regions": ["jp"], "tags": ["일정", "교통패스"], "stayRegions": []},
    "hallstatt-salzkammergut-daytrip-guide": {"hub": "switzerland", "regions": ["long"], "tags": ["일정", "겨울"], "stayRegions": []},
    "aomori-oirase-gorge-sukayu-onsen-guide": {"hub": "sapporo", "regions": ["jp"], "tags": ["온천", "겨울"], "stayRegions": []},
    "barcelona-sagrada-familia-tickets-towers-guide": {"hub": "barcelona", "regions": ["long"], "tags": ["예약", "건축"], "stayRegions": []},
}

HUB_TOP = {
    "tokyo": "tokyo-harry-potter-studio-booking-guide",
    "barcelona": "barcelona-sagrada-familia-tickets-towers-guide",
}

BACK = {
    "london-harry-potter-studio-booking-guide": ["tokyo-harry-potter-studio-booking-guide"],
    "tokyo-3n4d-course-budget": ["tokyo-harry-potter-studio-booking-guide", "shizuoka-fuji-view-2n3d-guide"],
    "tokyo-subway-pass-vs-suica-guide": ["tokyo-harry-potter-studio-booking-guide"],
    "japan-shinkansen-jr-pass-guide": ["tokyo-harry-potter-studio-booking-guide",
                                        "shizuoka-fuji-view-2n3d-guide",
                                        "aomori-oirase-gorge-sukayu-onsen-guide"],
    "tokyo-winter-illumination-yearend-guide": ["tokyo-harry-potter-studio-booking-guide"],
    "tokyo-kamakura-enoshima-daytrip": ["tokyo-harry-potter-studio-booking-guide"],
    "hakone-kawaguchiko-fuji-onsen-course": ["shizuoka-fuji-view-2n3d-guide"],
    "yamanashi-fujiq-highland-ticket-guide": ["shizuoka-fuji-view-2n3d-guide"],
    "tokyo-fuji-tour": ["shizuoka-fuji-view-2n3d-guide"],
    "japan-winter-clothing": ["shizuoka-fuji-view-2n3d-guide", "aomori-oirase-gorge-sukayu-onsen-guide"],
    "europe-christmas-market-winter-course": ["hallstatt-salzkammergut-daytrip-guide"],
    "eastern-europe-prague-vienna-budapest": ["hallstatt-salzkammergut-daytrip-guide"],
    "europe-train-eurail-vs-point": ["hallstatt-salzkammergut-daytrip-guide"],
    "europe-ees-etias-guide": ["hallstatt-salzkammergut-daytrip-guide",
                               "barcelona-sagrada-familia-tickets-towers-guide"],
    "travel-adapter-voltage-world-guide": ["hallstatt-salzkammergut-daytrip-guide"],
    "europe-pickpocket-tax-refund-guide": ["hallstatt-salzkammergut-daytrip-guide",
                                           "barcelona-sagrada-familia-tickets-towers-guide"],
    "aomori-hakodate-tohoku-winter-course": ["aomori-oirase-gorge-sukayu-onsen-guide"],
    "japan-ryokan-onsen-etiquette-budget": ["aomori-oirase-gorge-sukayu-onsen-guide"],
    "japan-rental-car-etc-guide": ["aomori-oirase-gorge-sukayu-onsen-guide"],
    "sendai-zao-snow-monster-ginzan-onsen-course": ["aomori-oirase-gorge-sukayu-onsen-guide"],
    "barcelona-gaudi-montserrat-3n4d-guide": ["barcelona-sagrada-familia-tickets-towers-guide"],
    "barcelona-sagrada-familia-park-guell-guide": ["barcelona-sagrada-familia-tickets-towers-guide"],
    "spain-barcelona-madrid": ["barcelona-sagrada-familia-tickets-towers-guide"],
    "spain-travel-tips-siesta-dining-guide": ["barcelona-sagrada-familia-tickets-towers-guide"],    "tokyo-2n3d-weekend-course-budget": ["tokyo-harry-potter-studio-booking-guide"],
    "japan-travel-tips-2026-essentials-guide": ["tokyo-harry-potter-studio-booking-guide"],
    "japan-mobile-suica-pasmo-icoca-guide": ["shizuoka-fuji-view-2n3d-guide"],
    "japan-ic-card": ["shizuoka-fuji-view-2n3d-guide"],
    "switzerland-travel-tips-saving-guide": ["hallstatt-salzkammergut-daytrip-guide"],
    "swiss-travel-pass-vs-half-fare-guide": ["hallstatt-salzkammergut-daytrip-guide"],
    "spain-portugal-9-vs-11": ["barcelona-sagrada-familia-tickets-towers-guide"],
    "spain-andalusia-seville-granada": ["barcelona-sagrada-familia-tickets-towers-guide"],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v114pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v114pre")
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
    if not (DATA / "guide_extra.json.bak-v114pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v114pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v114pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v114pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        top = HUB_TOP.get(hub["slug"])
        if not top:
            continue
        guides = [x for x in (hub.get("guides") or []) if x != top]
        hub["guides"] = [top] + guides
        print(f"  허브 {hub['slug']}: {len(hub['guides'])}편")
    # 신규 5편은 각자 소속 허브 목록에도 넣는다(허브 페이지에서 실제로 노출되도록)
    for slug, item in EXTRA.items():
        hub_slug = item.get("hub")
        for hub in h["cities"]:
            if hub["slug"] != hub_slug:
                continue
            guides = [x for x in (hub.get("guides") or []) if x != slug]
            hub["guides"] = guides + [slug]
            print(f"  허브 {hub_slug} + {slug} → {len(hub['guides'])}편")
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
