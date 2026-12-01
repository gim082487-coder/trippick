#!/usr/bin/env python3
"""v81: 신규 가이드 8편의 guides.json·guide_extra.json 항목을 추가하고 related 역링크를 건다.

    python3 tools/apply_v81_guides.py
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
        "slug": "sendai-zao-snow-monster-ginzan-onsen-course",
        "category": "일본",
        "navTitle": "센다이·자오 수빙·긴잔 온천 3박4일",
        "h1": "센다이에서 야마가타로 가는 <em>신칸센은 없습니다</em>",
        "seoTitle": "센다이·자오 수빙·긴잔 온천 3박4일 — 로프웨이 4,600엔·셔틀 예약·센잔선 1,230엔 | 트립픽",
        "dek": "자오 로프웨이 지조산 정상역 왕복은 4,600엔, 긴잔 온천은 12/19~3/7 마이카 규제로 셔틀 예약제(왕복 700~1,200엔). 센다이↔야마가타는 신칸센이 아니라 센잔선 1,230엔·1시간 21분입니다.",
        "desc": "자오 로프웨이 정상역 왕복 4,600엔, 긴잔 온천은 12/19~3/7 셔틀 예약제(왕복 700~1,200엔). 센다이↔야마가타는 센잔선 1,230엔·1시간 21분입니다.",
        "keywords": "자오 수빙, 자오 로프웨이 요금, 긴잔 온천 셔틀, 긴잔 온천 마이카 규제, 센다이 야마가타 이동, 센잔선 요금, 마쓰시마 유람선, 도호쿠 겨울 여행",
        "image": "images/v81/sendai-zao-snow-monster-ginzan-onsen-course.jpg",
        "ogImage": "images/og/v81-zao-og.jpg",
        "imageAlt": "눈과 서리가 붙어 만들어진 자오의 수빙 지대",
        "imageCredit": "사진: Suz-b / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["jp-esim-usimsa-3d", "cp-powerbank-spidy", "cp-carrier-botn-20"],
        "related": ["tokyo-winter-illumination-yearend-guide", "winter-travel-destinations",
                    "japan-shinkansen-jr-pass-guide", "japan-shinkansen-smart-ex-luggage-guide",
                    "japan-winter-clothing", "japan-ic-card"],
        "ctaTitle": "도호쿠 겨울 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 센다이 인·도쿄 아웃 항공과 자오·긴잔 온천 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 832.33원(2026-12-01 고시)",
        "faq": [
            ["센다이에서 야마가타로 신칸센을 탈 수 있나요?",
             "없습니다. 센다이↔야마가타 직통은 JR 센잔선뿐이고 1,230엔(IC 1,221엔)·1시간 21분~1시간 39분입니다. 고속버스는 1,100엔·67분이지만 적설 시 지연이 잦습니다."],
            ["자오 수빙 로프웨이는 얼마인가요?",
             "지조산 정상역(1,661m)까지 왕복이 어른 4,600엔, 어린이 2,300엔입니다. 중간 주헤이코겐역까지만 가면 왕복 2,300엔이지만 그 역 주변은 수빙 지대가 아닙니다."],
            ["긴잔 온천에 차로 들어갈 수 있나요?",
             "2026-12-19~2027-03-07은 마이카 규제입니다. 오타이쇼로만칸에 주차하고 셔틀(약 10분)로 갈아타야 하며, 셔틀은 예약제이고 전날 17:00까지 사전 구매하면 300엔 할인됩니다."],
            ["긴잔 셔틀 요금은 얼마인가요?",
             "왕복 기준으로 9:00~10:59 출발 1,300엔, 11:00~13:59 1,000엔, 14:00~18:00 1,500엔입니다. 사전 예약·구매 시 각각 300엔 할인되어 700~1,200엔이 됩니다."],
            ["기차로 긴잔에 가면 셔틀을 안 타도 되나요?",
             "네. 오이시다역에서 하나가사 버스로 1,000엔·약 30분이면 긴잔 온천에 도착합니다. 현금만 받고 예약은 필요 없으며, 12/31~1/3은 막차가 운휴합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "matsuyama-dogo-onsen-shimanami-course",
        "category": "일본",
        "navTitle": "마쓰야마 도고온천·시마나미 2박3일",
        "h1": "도고온천은 <em>700엔과 2,000엔</em>이 다른 건물이 아닙니다",
        "seoTitle": "마쓰야마 도고온천 본관 요금·시마나미 자전거 2박3일 — 신노유 700엔·무료 셔틀 | 트립픽",
        "dek": "도고온천 본관은 2024년 전관 재개관, 1층 신노유 700엔부터 3층 개실 2,500엔까지. 시내전차 250엔, 시마나미 렌터사이클 1일 3,000엔(전동 4,000엔), 마쓰야마공항 국제선 무료 셔틀까지.",
        "desc": "도고온천 본관 1층 700엔·2층석 1,300엔·영노유 2층석 2,000엔, 시내전차 250엔. 시마나미 렌터사이클 1일 3,000엔(전동 4,000엔), 마쓰야마공항 국제선 무료 셔틀까지.",
        "keywords": "도고온천 본관 요금, 도고온천 신노유, 마쓰야마 여행, 시마나미 해도 자전거, 시마나미 렌터사이클 요금, 마쓰야마 공항 무료 셔틀, 이요철도 1일권, 도고온천 별관",
        "image": "images/v81/matsuyama-dogo-onsen-shimanami-course.jpg",
        "ogImage": "images/og/v81-dogo-og.jpg",
        "imageAlt": "마쓰야마 도고온천 본관의 목조 삼층 건물",
        "imageCredit": "사진: z tanuki / Wikimedia Commons, CC BY 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["jp-esim-usimsa-3d", "cp-powerbank-spidy", "cp-adapter-nemotab"],
        "related": ["takamatsu-naoshima-art-island-course", "beppu-onsen-1n2d-course",
                    "japan-ryokan-onsen-etiquette-budget", "kumamoto-aso-mount-kurokawa-onsen-course",
                    "kobe-arima-onsen-rokkosan-course", "japan-ic-card"],
        "ctaTitle": "시코쿠 온천 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 마쓰야마 항공과 도고온천 료칸, 시마나미 주변 숙소를 함께 비교합니다.",
        "fxNote": "엔 기준 · 100엔 = 832.33원(2026-12-01 고시)",
        "faq": [
            ["도고온천 본관은 지금 들어갈 수 있나요?",
             "들어갈 수 있습니다. 2024년 7월 11일 전관 영업을 재개했고 보수공사는 2024년 12월 20일 끝났습니다. 1층은 6:00~23:00(22:30)입니다."],
            ["본관 700엔과 2,000엔은 무엇이 다른가요?",
             "같은 건물에서 쉬는 방이 다릅니다. 700엔은 1층 신노유 입욕만, 1,300엔은 2층석+차·과자·유카타, 2,000엔은 영노유 2층석+타월+유신전 관람까지 포함됩니다."],
            ["도고온천은 예약이 필요한가요?",
             "1층~3층 개실은 예약 없이 당일 줄로 들어갑니다. 3층 대절실(비쇼·시라사기)만 예약제로, 전날 22시까지 온라인, 당일은 전화로 받습니다."],
            ["마쓰야마공항에서 도고온천까지 무료로 갈 수 있나요?",
             "국제선 이용객 대상 무료 셔틀이 운영됩니다. 탑승 시 여권을 보여 주면 되고, 조건과 운행 시간은 공항 안내소에서 확인해야 합니다. 일반 리무진은 1,200엔·약 43분입니다."],
            ["시마나미 자전거는 얼마이고 어디서 빌리나요?",
             "일반차 1일 3,000엔, 전동 어시스트 4,000엔, E-bike 8,000엔입니다. 오노미치역 앞·이마바리 이토야마·이마바리역 앞은 8:00~19:00(12~2월 18:00), 섬내 거점은 9:00~17:00입니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "kobe-himeji-kinosaki-onsen-course",
        "category": "일본",
        "navTitle": "고베·히메지성·기노사키 온천 2박3일",
        "h1": "히메지성은 <em>2,500엔</em>, 기노사키 외탕은 6곳입니다",
        "seoTitle": "고베·히메지·기노사키 온천 2박3일 — 히메지성 2,500엔·유메파 1,500엔 | 트립픽",
        "dek": "히메지성 입장료는 2026년 3월 1일부터 2,500엔(18세 미만 무료). 기노사키 외탕은 사토노유 휴업으로 6곳, 1곳 800엔·1일권 1,500엔. 고베→히메지는 신쾌속 960엔·41분입니다.",
        "desc": "고베·히메지성·기노사키 온천 2박 3일과 1박 2일 압축안을 2026년 공식 안내로 정리했습니다. 히메지성 인상 요금과 휴성일, 대천수 1시간 1,000명 제한, 외탕 6곳 특징과 유메파 손익, 기노사키 로프웨이 운임·시간, 고베 반나절 동선, 2인 확정 지출.",
        "keywords": "히메지성 입장료 2026, 기노사키 온천 유메파, 기노사키 외탕 6곳, 고베 히메지 당일치기, 기노사키 로프웨이, 고베 1박2일, 히메지성 시라사기 티켓",
        "image": "images/v81/kobe-himeji-kinosaki-onsen-course.jpg",
        "ogImage": "images/og/v81-kinosaki-og.jpg",
        "imageAlt": "기노사키 온천의 강변과 온천 거리",
        "imageCredit": "사진: 663highland / Wikimedia Commons, CC BY 2.5",
        "toolHub": "osaka",
        "tours": ["os_p2", "os_g"],
        "essentials": ["jp-esim-usimsa-3d", "cp-powerbank-spidy", "cp-carrier-botn-20"],
        "related": ["kobe-arima-onsen-rokkosan-course", "osaka-kobe-nara-daytrip-guide",
                    "kyoto-2n3d-course-budget", "kansai-airport-osaka-kyoto-transfer",
                    "beppu-onsen-1n2d-course", "japan-ic-card"],
        "ctaTitle": "간사이 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 간사이·고베 항공과 고베 호텔, 기노사키 료칸을 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 832.33원(2026-12-01 고시)",
        "faq": [
            ["히메지성 입장료가 얼마인가요?",
             "2026년 3월 1일부터 일반(18세 이상) 2,500엔, 히메지 시민 1,000엔입니다. 18세 미만은 무료이고, 고코엔 공통권은 2,600엔입니다."],
            ["히메지성에서 줄을 덜 서려면?",
             "9시 개성과 동시에 들어가면 오전에 천수각을 나올 수 있습니다. 대천수는 1시간 1,000명으로 제한되고, 시라사기 티켓은 입성 줄을 줄여 주지만 내부 우선 관람을 보장하지 않습니다."],
            ["기노사키 외탕은 몇 곳인가요?",
             "7곳 중 사토노유가 2024년 4월 1일부터 장기 휴업이라 실제로는 6곳입니다. 고노유·만다라유·야나기유·이치노유·고지유·지조유입니다."],
            ["유메파는 사는 게 이득인가요?",
             "2곳 이상이면 이득입니다. 1곳 800엔이라 2곳이면 1,600엔인데 유메파는 1,500엔, 3곳이면 2,400엔 대비 900엔 쌉니다. 숙소에 외탕권이 포함됐는지 먼저 확인하세요."],
            ["기노사키 로프웨이는 언제 쉬나요?",
             "매월 제2·4 목요일이 휴무이고 공휴일이면 영업합니다. 12/29~1/5는 영업하며, 11/1~1/31은 겨울 시간표로 막차가 앞당겨집니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "okinawa-winter-whale-watching-course",
        "category": "일본",
        "navTitle": "오키나와 겨울 고래·야에다케 벚꽃 3박4일",
        "h1": "오키나와 겨울은 바다가 아니라 <em>고래와 벚꽃</em>입니다",
        "seoTitle": "오키나와 겨울 3박4일 — 혹등고래 투어 5,500엔·야에다케 벚꽃 1/16~31 | 트립픽",
        "dek": "나하 고래 투어는 2026-12-19~2027-04-04, 어른 5,500~6,500엔·3시간. 야에다케 벚꽃 축제는 2027-01-16~31 무료, 무료 셔틀 11왕복. 츄라우미는 2,180엔에 18:30까지.",
        "desc": "오키나와 겨울 3박 4일을 2026년 12월 공식 안내로 정리했습니다. 출항지별 고래 투어 요금과 환불 조건, 예약·픽업 규칙, 야에다케 벚꽃 축제와 무료 셔틀 시간표, 츄라우미 수족관 요금·부분개원, 렌터카 필요성, 2인 확정 지출.",
        "keywords": "오키나와 고래 투어, 오키나와 겨울 여행, 야에다케 벚꽃 축제 2027, 모토부 벚꽃, 츄라우미 수족관 요금, 오키나와 렌터카, 혹등고래 시즌, 오키나와 비수기",
        "image": "images/v81/okinawa-winter-whale-watching-course.jpg",
        "ogImage": "images/og/v81-whale-og.jpg",
        "imageAlt": "수면 위로 뛰어오르는 혹등고래",
        "imageCredit": "사진: Giles Laurent / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "okinawa",
        "tours": ["v74_okinawa_north_bus", "v74_okinawa_monorail"],
        "essentials": ["jp-esim-usimsa-3d", "cp-waterproof-sinji", "cp-powerbank-spidy"],
        "related": ["okinawa-3n4d-course", "okinawa-churaumi-northern-course",
                    "okinawa-rental-car-bus-guide", "japan-winter-clothing",
                    "japan-ic-card", "danang-december-january-weather-guide"],
        "ctaTitle": "오키나와 겨울 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 나하 항공과 북부 리조트, 고래 투어를 한 번에 비교합니다.",
        "fxNote": "엔 기준 · 100엔 = 832.33원(2026-12-01 고시)",
        "faq": [
            ["오키나와 고래 투어는 언제부터 언제까지인가요?",
             "나하 출항은 2026년 12월 19일~2027년 4월 4일 매일 운영합니다. 자마미는 1/8~3/28, 도카시키는 1/23~3/7, 북谷은 12/26~3/31입니다."],
            ["고래 투어 요금과 소요 시간은?",
             "나하 출항이 어른 5,500~6,500엔·약 3시간으로 가장 저렴합니다. 오전 9시·오후 13시 30분 출항이고 30분 전까지 집합합니다."],
            ["고래를 못 보면 환불되나요?",
             "업체별로 다릅니다. 나하 업체는 2027년 2월 1일~3월 15일 미발견 시 전액 환불, 그 외 기간은 다음 시즌 재도전권을 줍니다. 블로우를 봤거나 여러 명이 확인하면 대상이 아닙니다."],
            ["야에다케 벚꽃 축제는 언제인가요?",
             "2027년 1월 16일~31일이고 입장·주차가 무료입니다. 축제 기간에는 관광협회 앞과 8대를 잇는 무료 셔틀이 하루 11왕복 다니며, 13시대 운행은 없습니다."],
            ["오키나와 겨울에 렌터카가 꼭 필요한가요?",
             "모노레일은 나하 시내만 다니므로 고래 투어항과 북부 명소는 렌터카가 사실상 필수입니다. 3박 4일이면 2일치만 빌려도 충분합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "thai-songkran-chiangmai-bangkok-guide",
        "category": "동남아",
        "navTitle": "태국 송끄란 방콕·치앙마이 가이드",
        "h1": "송끄란은 <em>4월 13~15일</em>, 물놀이는 밤 10시에 끝납니다",
        "seoTitle": "태국 송끄란 2027 — 4월 13~15일 방콕·치앙마이 준비물·교통·주의사항 | 트립픽",
        "dek": "2027년 송끄란은 4월 13~15일 사흘. 한국은 무비자 90일 유지, TDAC는 도착 3일 전 필수. 방콕 물놀이는 22시 종료, 고압 물총·분가루·술은 금지입니다.",
        "desc": "태국 송끄란 2027을 2026년 12월 공식 자료로 정리했습니다. 확정된 공휴일과 입국 규정(TDAC·무비자 90일), 방콕 실롬·카오산 운영 시간, 치앙마이 의식과 해자 물놀이, 금지 규칙과 성추행 처벌, 준비물 가격, 교통 요금, 숙소 위치 판단.",
        "keywords": "태국 송끄란 2027, 송크란 날짜, 방콕 물축제, 치앙마이 송끄란, 태국 무비자 90일, TDAC, 송끄란 준비물, 카오산 물놀이",
        "image": "images/v81/thai-songkran-chiangmai-bangkok-guide.jpg",
        "ogImage": "images/og/v81-songkran-og.jpg",
        "imageAlt": "방콕 실롬 거리의 송끄란 물놀이 인파",
        "imageCredit": "사진: Chainwit. / Wikimedia Commons, CC BY 4.0",
        "toolHub": "bangkok",
        "tours": ["bangkok_floating_market", "bk_p1"],
        "essentials": ["th-esim-trip-46275998", "cp-waterproof-sinji", "cp-powerbank-spidy"],
        "related": ["bangkok-3n4d-course", "chiang-mai-3n4d-course",
                    "thailand-cities-comparison-guide", "bangkok-ayutthaya-floating-market-guide",
                    "chiangmai-chiangrai-white-temple-tour", "visa-free-stay-duration-guide"],
        "ctaTitle": "송끄란 날짜로 항공·숙소 비교",
        "ctaText": "4월 13~15일을 넣으면 방콕·치앙마이 항공과 물놀이 존 밖 숙소를 함께 비교합니다.",
        "fxNote": "바트 기준 · 환율은 상단 환율 계산기에서 확인",
        "faq": [
            ["2027년 송끄란은 언제인가요?",
             "2027년 4월 13일(화)~15일(목) 사흘입니다. 태국 중앙은행의 2027년 금융기관 휴일 공고에 따른 것이고, 사흘 모두 평일이라 대체휴일은 없습니다."],
            ["한국인도 태국 무비자가 90일인가요?",
             "네. 2026년 9월 15일부터 대부분 국가는 30일로 줄었지만, 한국은 한-태 사증면제협정에 따라 90일이 유지됩니다. TDAC는 도착 3일 이내 무료로 제출해야 합니다."],
            ["물놀이는 몇 시까지 할 수 있나요?",
             "방콕 기준 밤 10시까지입니다. 2026년 카오산은 12:00~24:00 차량 통제였고, 실롬은 10:00~21:00 운영에 물놀이는 12:00~20:00였습니다."],
            ["고압 물총이나 분가루는 괜찮나요?",
             "안 됩니다. 고압 물총·분가루·술·노출 심한 옷은 금지이고, 다른 사람을 다치게 하면 벌금·징역 대상입니다. 성추행은 형법 제278조로 10년 이하 징역 또는 20만 밧 이하 벌금입니다."],
            ["치앙마이는 방콕과 무엇이 다른가요?",
             "치앙마이는 사원 의식과 해자 물놀이가 함께 있습니다. 4월 13일 아침 왓 프라싱에서 프라풋타싱 불상 행렬이 있고, 타패문과 해자 둘레가 물놀이 중심입니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "vietnam-sapa-fansipan-sleeper-train-guide",
        "category": "동남아",
        "navTitle": "베트남 사파·판시판 야간열차 2박3일",
        "h1": "사파에 기차역은 없습니다 — <em>라오까이에서 1시간</em> 더",
        "seoTitle": "사파 판시판 케이블카 850,000동·하노이 야간열차 SP15 2박3일 | 트립픽",
        "dek": "판시판 케이블카 성인 왕복 850,000동, 정상 입장료 10,000동 별도. 하노이 야간열차는 2026년 10월부터 SP15·SP3·SP7, 4인 침대 440,000동부터. 사파까지는 라오까이에서 차로 1시간.",
        "desc": "하노이에서 사파·판시판 2박 3일을 2026년 12월 공식 자료로 정리했습니다. 2026년 10월 개편된 야간열차 시간표와 등급별 요금, 민간 객차 비교, 라오까이~사파 교통, 판시판 케이블카·모노레일·푸니쿨라 요금과 콤보, 운행 시간과 점검, 2인 확정 지출.",
        "keywords": "사파 가는 법, 판시판 케이블카 요금, 하노이 야간열차 SP15, 라오까이 사파 버스, 판시판 콤보 티켓, 사파 2박3일, 베트남 기차 침대, 판시판 운해",
        "image": "images/v81/vietnam-sapa-fansipan-sleeper-train-guide.jpg",
        "ogImage": "images/og/v81-fansipan-og.jpg",
        "imageAlt": "사파 계단식 논 위로 이어지는 판시판 케이블카",
        "imageCredit": "사진: Vivu Vietnam / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["vn-esim-usimsa-3d", "cp-neckpillow-rango", "cp-powerbank-spidy"],
        "related": ["hanoi-halong-3n4d-course", "vietnam-grab-payment-card-scam-guide",
                    "vietnam-4cities-comparison-guide", "vietnam-esim",
                    "southeast-asia-rental-car-license-guide", "vietnam-souvenir-list"],
        "ctaTitle": "하노이 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 하노이 항공과 사파 숙소, 판시판 입장권을 함께 비교합니다.",
        "fxNote": "동 기준 · 환율은 상단 환율 계산기에서 확인",
        "faq": [
            ["하노이에서 사파까지 기차로 바로 가나요?",
             "아닙니다. 야간열차는 라오까이에서 끝나고, 사파까지 35km를 버스·미니버스로 50분~1시간 더 가야 합니다. 1번 버스 50,000동, 합승 미니버스 40,000~100,000동입니다."],
            ["2026년 열차 시간표가 바뀌었나요?",
             "네. 2026년 10월 10일부터 SP15(21:45)·SP3(22:00)·SP7(22:40)이 하노이를 출발합니다. 옛 글의 SP1(21:35)·SP2는 지금 시간표에 없습니다."],
            ["판시판 케이블카 요금은 얼마인가요?",
             "성인 왕복 850,000동, 어린이(1~1.4m) 550,000동, 1m 미만 무료입니다. 주말·공휴일에는 성인에 46,000동이 현장에서 추가됩니다."],
            ["콤보를 사는 게 이득인가요?",
             "셋 다 탈 거면 콤보가 맞습니다. 케이블카+므엉호아+푸니쿨라 왕복 콤보가 1,370,000동으로, 개별 합계와 같습니다. 600계단을 걸을 수 있으면 상행 콤보 1,220,000동으로 충분합니다."],
            ["판시판은 언제 오르는 게 좋나요?",
             "첫 케이블카(07:30~08:00)를 노리세요. 운해가 이른 아침에 잘 보이고, 정상은 오후에 구름이 덮이는 날이 많습니다. 정기 점검과 강풍·안개에는 운행이 멈춥니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "japan-ski-niseko-hakuba-gala-yuzawa-guide",
        "category": "일본",
        "navTitle": "일본 스키장 4곳 비교 — 니세코·하쿠바·갈라·루스츠",
        "h1": "리프트 1일권이 <em>8,000엔과 16,700엔</em>으로 갈립니다",
        "seoTitle": "일본 스키장 비교 2026-27 — 니세코·하쿠바·갈라·루스츠 리프트 값 | 트립픽",
        "dek": "2026-27 리프트 1일권은 갈라유자와 8,000엔, 하쿠바八方 9,800엔, 니세코 올마운틴 13,500엔, 루스츠 16,700엔. 도쿄→갈라유자와는 신칸센 71분, 렌탈 세트 6,500엔입니다.",
        "desc": "2026-27 일본 스키장 4곳을 공식 요금표로 비교했습니다. 니세코 기간별 1일권과 H/H권, 하쿠바八方·밸리 공통권, 갈라유자와 리프트·렌탈·남쪽 에어리어 휴업, 루스츠 요금, 도쿄 당일치기 비용, 2인 2일 예산까지.",
        "keywords": "일본 스키장 비교, 니세코 리프트권, 하쿠바八方尾根 리프트, 갈라유자와 리프트 8000엔, 루스츠 리프트권, 일본 스키 렌탈 비용, 도쿄 스키 당일치기, 2026-27 스키 시즌",
        "image": "images/v81/japan-ski-niseko-hakuba-gala-yuzawa-guide.jpg",
        "ogImage": "images/og/v81-ski-og.jpg",
        "imageAlt": "설면이 펼쳐진 니세코 스키장 슬로프",
        "imageCredit": "사진: Excellent moniteur de ski / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": ["sp_p1"],
        "essentials": ["jp-esim-usimsa-3d", "cp-powerbank-spidy", "cp-carrier-botn-20"],
        "related": ["sapporo-hokkaido-3n4d-winter", "japan-shinkansen-jr-pass-guide",
                    "japan-rental-car-etc-guide", "japan-winter-clothing",
                    "hakone-kawaguchiko-fuji-onsen-course", "sapporo-snow-festival-2027-guide"],
        "ctaTitle": "스키 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 삿포로·도쿄 항공과 니세코·하쿠바 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 832.33원(2026-12-01 고시)",
        "faq": [
            ["2026-27 리프트 1일권이 가장 싼 곳은?",
             "도쿄에서 갈 수 있는 갈라유자와가 정가 8,000엔·웹 7,500엔으로 가장 쌉니다. 하쿠바八方 9,800엔, 니세코 올마운틴 13,500엔, 루스츠 16,700엔 순입니다."],
            ["니세코는 언제 가면 싼가요?",
             "얼리(11/28~12/11)와 스프링(3/23~4/4)이 올마운틴 8,300엔(온라인)으로, 피크 12,800엔보다 4,500엔 쌉니다. 다만 12월 초는 눈이 부족할 수 있습니다."],
            ["갈라유자와는 도쿄에서 얼마나 걸리나요?",
             "도쿄역에서 상에쓰 신칸센으로 최속 71분이고, 역과 스키센터가 직결입니다. 신칸센이 서지 않는 편이면 에치고유자와역에서 무료 셔틀(약 10분)을 이용합니다."],
            ["렌탈은 얼마인가요?",
             "갈라유자와 기준 스키 3종 6,500엔, 스노보드 2종 6,500엔, 웨어 상하 5,500엔, 고글 1,800엔, 헬멧 2,300엔입니다. 장비 없이 하루 2만 엔이면 해결됩니다."],
            ["초보자는 어디가 좋나요?",
             "도쿄 출발이면 갈라유자와(역 직결·렌탈 완비), 홋카이도면 루스츠가 초보 코스가 넓습니다. 하쿠바는 고류·하쿠바47이 완만하고,八方은 중급 이상에게 맞습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "airplane-seat-upgrade-mileage-lounge-guide",
        "category": "준비물·경비",
        "navTitle": "항공 좌석·마일리지·라운지 총정리",
        "h1": "레그룸은 <em>3만 원과 15만 원</em>, 라운지는 실적이 조건입니다",
        "seoTitle": "항공권 좌석·마일리지·라운지 총정리 — 레그룸 30,000원·출발 48시간·PP vs 더라운지 | 트립픽",
        "dek": "대한항공·아시아나 엑스트라 레그룸은 단거리 30,000원·장거리 150,000원, 좌석 지정은 출발 48시간 전까지. 마일리지는 2026년 9월 통합 승인, 라운지는 실적 채워야 연 2회 무료입니다.",
        "desc": "항공권 좌석과 마일리지, 공항 라운지를 2026년 공식 안내로 정리했습니다. 유료 좌석 3구간 요금과 무료 조건, 비상구 제한, 취소·환불 규칙, 아시아나 마일리지 공제표와 성수기 50% 추가, 대한항공-아시아나 통합 내용, 라운지 카드별 실적·횟수·동반 조건.",
        "keywords": "대한항공 엑스트라 레그룸 요금, 아시아나 유료 좌석, 비상구 좌석 조건, 스카이패스 마일리지 사용, 아시아나 마일리지 차트, 대한항공 아시아나 마일리지 통합, 공항 라운지 무료 카드, 프라이오리티패스 더라운지",
        "image": "images/v81/airplane-seat-upgrade-mileage-lounge-guide.jpg",
        "ogImage": "images/og/v81-lounge-og.jpg",
        "imageAlt": "공항 라운지의 좌석과 창가 전망",
        "imageCredit": "사진: Randy Breese / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-neckpillow-rango", "cp-carrier-botn-20", "cp-luggagescale-homeplanet"],
        "related": ["airport-lounge-card-guide", "incheon-airport-smartpass-lounge",
                    "korea-tax-free-overseas-card-dcc-guide", "incheon-airport-fast-track-t1-t2-guide",
                    "japan-shinkansen-smart-ex-luggage-guide", "travel-card-fees-comparison"],
        "ctaTitle": "좌석 살 날짜로 항공권 비교",
        "ctaText": "출발일과 인원을 넣으면 노선별 항공권과 좌석 등급, 경유 여부를 같은 기준으로 계산합니다.",
        "fxNote": "원·달러 기준 · 환율은 상단 환율 계산기에서 확인",
        "faq": [
            ["엑스트라 레그룸은 얼마인가요?",
             "한국 출발 1인 편도 기준으로 단거리(일본·중국·동북아) 30,000원, 중거리(동남아·서남아) 60,000원, 장거리(미주·유럽·대양주) 150,000원입니다."],
            ["좌석은 언제까지 지정할 수 있나요?",
             "국제선 일반석은 항공권 구매 후부터 출발 48시간 전까지입니다. 그 이후에는 공항 카운터에서만 바꿀 수 있고, 산 좌석은 48시간이 지나면 환불되지 않습니다."],
            ["비상구 좌석은 누구나 앉을 수 있나요?",
             "아닙니다. 만 15세 미만, 한국어·영어 의사소통이 어려운 승객, 임산부, 유소아 동반, 팔·다리 민첩성이 부족한 승객은 배정되지 않습니다. 현장에서 바뀌면 레그룸 요금은 환불되지 않습니다."],
            ["마일리지로 언제든 좌석 승급이 되나요?",
             "한 단계 위로만 가능하고, 할인율 50%를 넘는 특가 항공권·마일리지 항공권·단체 운임은 대상이 아닙니다. 성수기 탑승은 공제가 50% 추가됩니다."],
            ["라운지는 카드만 있으면 무료인가요?",
             "전월 실적을 채워야 하고, 대개 본인 연 2회입니다. 동반자는 무료가 아니어서 우리 EVERY MILE은 2회가 차감되고, 신한 PP는 동반 1인 US$27이 청구됩니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "sendai-zao-snow-monster-ginzan-onsen-course": {
        "hub": None, "regions": ["jp"], "tags": ["겨울", "온천"],
        "takeaway": "센다이↔야마가타는 신칸센이 없어 센잔선 1,230엔으로 1시간 21분 걸립니다. 자오 로프웨이는 정상역 왕복 4,600엔, 긴잔은 12/19~3/7 셔틀 예약제(왕복 700~1,200엔)라 11시대 출발이 가장 쌉니다.",
        "facts": [["자오 로프웨이 왕복", "4,600엔"], ["긴잔 셔틀(사전)", "700~1,200엔"]],
    },
    "matsuyama-dogo-onsen-shimanami-course": {
        "hub": None, "regions": ["jp"], "tags": ["온천", "가성비"],
        "takeaway": "도고온천 본관은 1층 700엔, 2층석 1,300엔, 영노유 2층석 2,000엔으로 방이 값을 가릅니다. 시내전차는 250엔 균일, 시마나미 자전거는 1일 3,000엔(전동 4,000엔)입니다.",
        "facts": [["도고온천 신노유", "700엔 / 2층석 1,300엔"], ["시마나미 자전거", "3,000엔/일"]],
    },
    "kobe-himeji-kinosaki-onsen-course": {
        "hub": "osaka", "regions": ["jp"], "tags": ["온천", "일정"],
        "takeaway": "히메지성은 2026-03-01부터 2,500엔(18세 미만 무료)이며 오전 9시 입성이 대기가 가장 짧습니다. 기노사키 외탕은 6곳뿐이고 2곳 이상이면 유메파 1,500엔이 이득입니다.",
        "facts": [["히메지성", "2,500엔"], ["유메파", "1,500엔"]],
    },
    "okinawa-winter-whale-watching-course": {
        "hub": "okinawa", "regions": ["jp"], "tags": ["시즌", "가성비"],
        "takeaway": "나하 고래 투어는 12/19~4/4, 5,500~6,500엔·3시간. 야에다케 벚꽃은 2027-01-16~31 무료에 무료 셔틀 11왕복, 츄라우미는 2,180엔입니다.",
        "facts": [["고래 투어", "5,500~6,500엔"], ["야에다케 축제", "2027-01-16~31"]],
    },
    "thai-songkran-chiangmai-bangkok-guide": {
        "hub": "bangkok", "regions": ["sea"], "tags": ["시즌·서류", "축제"],
        "takeaway": "2027 송끄란은 4/13~15, 한국은 무비자 90일 유지에 TDAC 필수. 방콕 물놀이는 22시 종료, 고압 물총·분가루·술은 금지입니다.",
        "facts": [["송끄란", "2027-04-13~15"], ["무비자", "90일(한국)"]],
    },
    "vietnam-sapa-fansipan-sleeper-train-guide": {
        "hub": None, "regions": ["sea"], "tags": ["교통", "일정"],
        "takeaway": "판시판 케이블카는 850,000동, 콤보(케이블카+열차+푸니쿨라) 1,370,000동. 하노이 야간열차는 SP15·SP3·SP7로 바뀌었고 4인 침대 440,000동부터입니다.",
        "facts": [["판시판 케이블카", "850,000동"], ["4인 침대", "440,000동부터"]],
    },
    "japan-ski-niseko-hakuba-gala-yuzawa-guide": {
        "hub": None, "regions": ["jp"], "tags": ["겨울", "가성비"],
        "takeaway": "2026-27 1일권은 갈라 8,000엔, 하쿠바八方 9,800엔, 니세코 13,500엔, 루스츠 16,700엔. 니세코는 얼리·스프링 8,300엔으로 피크의 3분의 2 값입니다.",
        "facts": [["갈라유자와", "8,000엔"], ["루스츠", "16,700엔"]],
    },
    "airplane-seat-upgrade-mileage-lounge-guide": {
        "hub": None, "regions": [], "tags": ["항공", "경비"],
        "takeaway": "레그룸은 단거리 30,000원·장거리 150,000원, 좌석 지정 마감은 출발 48시간 전. 라운지는 전월 실적을 채워야 연 2회 무료이고 동반자는 별도입니다.",
        "facts": [["레그룸(단거리)", "30,000원"], ["좌석 지정 마감", "출발 48시간 전"]],
    },
}

BACK = {
    "tokyo-winter-illumination-yearend-guide": "sendai-zao-snow-monster-ginzan-onsen-course",
    "winter-travel-destinations": "sendai-zao-snow-monster-ginzan-onsen-course",
    "japan-winter-clothing": "sendai-zao-snow-monster-ginzan-onsen-course",
    "sapporo-hokkaido-3n4d-winter": "japan-ski-niseko-hakuba-gala-yuzawa-guide",
    "sapporo-snow-festival-2027-guide": "japan-ski-niseko-hakuba-gala-yuzawa-guide",
    "japan-shinkansen-jr-pass-guide": "japan-ski-niseko-hakuba-gala-yuzawa-guide",
    "hakone-kawaguchiko-fuji-onsen-course": "japan-ski-niseko-hakuba-gala-yuzawa-guide",
    "kobe-arima-onsen-rokkosan-course": "kobe-himeji-kinosaki-onsen-course",
    "osaka-kobe-nara-daytrip-guide": "kobe-himeji-kinosaki-onsen-course",
    "japan-ryokan-onsen-etiquette-budget": "matsuyama-dogo-onsen-shimanami-course",
    "beppu-onsen-1n2d-course": "matsuyama-dogo-onsen-shimanami-course",
    "takamatsu-naoshima-art-island-course": "matsuyama-dogo-onsen-shimanami-course",
    "okinawa-3n4d-course": "okinawa-winter-whale-watching-course",
    "okinawa-churaumi-northern-course": "okinawa-winter-whale-watching-course",
    "okinawa-rental-car-bus-guide": "okinawa-winter-whale-watching-course",
    "bangkok-3n4d-course": "thai-songkran-chiangmai-bangkok-guide",
    "chiang-mai-3n4d-course": "thai-songkran-chiangmai-bangkok-guide",
    "thailand-cities-comparison-guide": "thai-songkran-chiangmai-bangkok-guide",
    "hanoi-halong-3n4d-course": "vietnam-sapa-fansipan-sleeper-train-guide",
    "vietnam-4cities-comparison-guide": "vietnam-sapa-fansipan-sleeper-train-guide",
    "airport-lounge-card-guide": "airplane-seat-upgrade-mileage-lounge-guide",
    "incheon-airport-smartpass-lounge": "airplane-seat-upgrade-mileage-lounge-guide",
    "korea-tax-free-overseas-card-dcc-guide": "airplane-seat-upgrade-mileage-lounge-guide",
    "japan-shinkansen-smart-ex-luggage-guide": "sendai-zao-snow-monster-ginzan-onsen-course",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v81pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v81pre")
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
    if not (DATA / "guide_extra.json.bak-v81pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v81pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
