#!/usr/bin/env python3
"""v101: 신규 가이드 5편(389→394)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v101_guides.py

주제는 기존 389편의 슬러그·제목·본문 키워드와 전수 대조해 겹치지 않는 것으로 골랐다.
(호치민 전용 글 0건 · 시안/병마용 0건 · 닛코 0건 · 군산 0건 · 인도장/인터넷면세점 0건)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-08"

NEW = [
    {
        "slug": "ho-chi-minh-3n4d-course-guide",
        "category": "동남아",
        "navTitle": "호치민 3박4일 — 꾸찌 135,000동",
        "h1": "호치민 3박 4일, <em>꾸찌 135,000동·통일궁 80,000동</em>",
        "seoTitle": "호치민 3박4일 2026 — 꾸찌터널 135,000동·통일궁 80,000동·메트로 40,000동·109번 버스 | 트립픽",
        "dek": "떤선녓 공항에서 109번 8,000~15,000동, 그랩 120,000~250,000동. 메트로 1호선 1일권 40,000동, 통일궁 80,000동, 전쟁증적박물관 60,000동, 꾸찌 135,000동. 현지 지출만 1인 5만~15만 원으로 계산했습니다.",
        "desc": "호치민 3박4일 총정리. 109번 T3만·8,000~15,000동, 그랩 120,000~250,000동+공항 수수료, 메트로 1일권 40,000동·3일권 90,000동, 통일궁 80,000동, 박물관 60,000동, 꾸찌 135,000동, 쌀국수 45,000동. 2026-12-08 확인.",
        "keywords": "호치민 여행, 호치민 3박4일, 호찌민 여행, 꾸찌터널, 통일궁 입장료, 전쟁증적박물관, 호치민 메트로, 109번 버스, 떤선녓 공항, 호치민 경비",
        "image": "images/v101/ho-chi-minh-3n4d-course-guide.jpg",
        "ogImage": "images/og/v101-hcmc-og.jpg",
        "imageAlt": "호치민 벤탄시장 정문과 분수대",
        "imageCredit": "사진: Diego Delso / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-powerbank-spidy", "cp-adapter-nemotab", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": ["danang-hoian-3n5d", "vietnam-esim", "vietnam-souvenir-list",
                    "bangkok-airport", "entry-immigration-guide", "nhatrang-3n4d-food-resort"],
        "ctaTitle": "호치민 항공·숙소 비교",
        "ctaText": "인천 직항과 경유를 같은 날짜로 놓고, 공항에서 1군까지 109번과 그랩 값을 함께 계산하세요.",
        "fxNote": "2026-12-08 확인 · 100동=5.2원 · 메트로 승인 요금표",
        "faq": [
            ["공항에서 시내까지 가장 싼 방법은?",
             "109번 버스 8,000~15,000동입니다. 다만 2025년 4월 28일부터 T3만 정차하므로, 국제선 T2에 내렸다면 무료 셔틀로 T3까지 간 뒤 갈아타야 합니다. 짐이 많으면 그랩 120,000~250,000동이 결과적으로 편합니다."],
            ["꾸찌 터널 입장료는 얼마인가요?",
             "외국인은 관람 35,000동과 안내 100,000동을 합쳐 135,000동입니다(2026-02-01 적용). 저가 투어는 이 입장료가 빠져 있는 경우가 있으니 예약 전에 확인하세요."],
            ["통일궁과 전쟁증적박물관은 하루에 다 볼 수 있나요?",
             "걸어서 10~15분이라 같은 오전에 묶입니다. 통일궁 80,000동(본관+전시), 박물관 60,000동이고, 통일궁은 07:00~18:00, 박물관은 07:30~17:30(입장 17:00)입니다."],
            ["메트로는 언제 사는 게 이득인가요?",
             "1회 7,000~20,000동, 1일권 40,000동, 3일권 90,000동입니다. 3박 4일이면 3일권이 계산이 맞지만, 꾸찌 날은 메트로를 안 타므로 1일권 두 장(80,000동)이 더 쌀 수도 있습니다."],
            ["3박 4일 현지 지출은 얼마인가요?",
             "항공·숙소를 빼고 이동·입장료·식비가 1인 5만 1,220~14만 7,680원입니다. 버스 왕복+1일권+직접 버스로 꾸찌+현지식이 가장 싸고, 그랩 왕복+꾸찌 투어+유명집 식사가 가장 비쌉니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "xian-terracotta-3n4d-guide",
        "category": "중국",
        "navTitle": "시안 병마용 3박4일 — 120위안",
        "h1": "시안 3박 4일, <em>병마용 120위안·성벽 54위안</em>",
        "seoTitle": "시안 병마용 3박4일 2026 — 입장 120위안·성벽 54위안·14호선 7위안·무비자 30일 | 트립픽",
        "dek": "병마용 120위안에 7일 전 실명 예약, 하루 65,000명 한도. 겨울에는 마지막 입장이 16:30입니다. 성벽 54위안·자전거 45위안, 공항 14호선 7위안, 지하철 2위안부터. 무비자는 2026년 12월 31일까지입니다.",
        "desc": "시안 3박4일 총정리. 병마용 120위안·7일 전 예약·65,000명, 12월 마지막 입장 16:30, 성벽 54위안·자전거 45위안, 14호선 7위안·막차 22:24, 지하철 2위안, 무비자 30일(~2026-12-31). 2026-12-08 확인.",
        "keywords": "시안 여행, 병마용, 진시황제릉, 시안 3박4일, 시안 성벽, 병마용 예약, 시안 무비자, 시안 지하철, 셴양공항 14호선, 중국 무비자 30일",
        "image": "images/v101/xian-terracotta-3n4d-guide.jpg",
        "ogImage": "images/og/v101-xian-og.jpg",
        "imageAlt": "시안 병마용 1호갱의 진형",
        "imageCredit": "사진: CEphoto, Uwe Aranas / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-adapter-nemotab", "cp-umbrella-crocodile"],
        "related": ["chengdu-3n4d-course-guide", "beijing-3n4d-course",
                    "china-visa-free-alipay-wechat-pay-guide", "shanghai-2n3d-3n4d-course",
                    "entry-immigration-guide", "travel-card-fees-comparison"],
        "ctaTitle": "시안 항공·숙소 비교",
        "ctaText": "인천 직항과 경유를 같은 날짜로 놓고, 공항 14호선 막차와 호텔 위치를 함께 계산하세요.",
        "fxNote": "2026-12-08 확인 · 1위안=201원 · 박물원·성벽 공식",
        "faq": [
            ["병마용 입장권은 얼마이고 어떻게 예약하나요?",
             "성인 120위안(연중 동일)이고, 공식 사이트(bmy.com.cn)나 위챗 미니프로그램에서 여권 정보로 7일 전부터 예약합니다. 하루 65,000명이 차면 판매를 멈추고, 입구에서 여권 원본을 스캔합니다."],
            ["겨울에는 몇 시까지 들어갈 수 있나요?",
             "11월 16일~3월 15일은 08:30~18:00, 마지막 입장이 16:30입니다. 갱을 본 뒤 리산원에 1시간 30분이 더 필요하므로 13시 이후 입장은 빠듯합니다."],
            ["성벽은 현장에서 표를 살 수 있나요?",
             "매표 창구가 없습니다. 공식 미니프로그램이나 공인 여행 플랫폼에서 최대 7일 전 실명으로 예약해야 합니다. 입장 54위안, 자전거 1인용 45위안(보증금 100~200위안)입니다."],
            ["공항에서 시내까지 얼마인가요?",
             "지하철 14호선 7위안, 30~35분입니다. 시내행 막차가 공항(T5) 22:24라 밤 도착이면 공항버스 25위안이나 디디 110~150위안을 씁니다."],
            ["무비자는 언제까지인가요?",
             "한국 일반여권은 2026년 12월 31일까지 30일 무비자입니다. 2027년 이후 출국 일정은 연장 발표를 출발 전에 확인해야 합니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "nikko-kinugawa-1n2d-guide",
        "category": "일본",
        "navTitle": "닛코 1박2일 — 패스 3,000엔",
        "h1": "닛코 1박 2일, <em>패스 3,000엔과 8,000엔</em>",
        "seoTitle": "닛코 1박2일 2026 — 닛코패스 3,000엔·도쇼구 1,600엔·스페시아 X 1,940엔 | 트립픽",
        "dek": "닛코 패스는 세계유산 3,000엔(2일)·전 지역 8,000엔(4일). 도쇼구 1,600엔, 12월엔 16:00에 닫습니다. 스페시아 X 1호 07:50, 특급권 1,940엔, 본전 계산과 1박 2일 시간표까지.",
        "desc": "닛코 1박2일 총정리. 패스 3,000/8,000엔, 특급권 1,650~2,520엔+운임 1,400엔, 도쇼구 1,600엔, 린노지 400엔, 주젠지 유람선 포함 여부, 당일치는 3,000엔·1박은 8,000엔. 2026-12-08 확인.",
        "keywords": "닛코 여행, 닛코 패스, 도쇼구, 닛코 1박2일, 스페시아 X, 주젠지, 게곤 폭포, 유모토 온천, 기누가와, 도쿄 근교",
        "image": "images/v101/nikko-kinugawa-1n2d-guide.jpg",
        "ogImage": "images/og/v101-nikko-og.jpg",
        "imageAlt": "닛코 도쇼구 요메이몬 앞",
        "imageCredit": "사진: Jpatokal / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango", "cp-adapter-nemotab"],
        "related": ["tokyo-3n4d-course-budget", "tokyo-subway-ticket", "japan-ic-card",
                    "tokyo-kamakura-enoshima-daytrip", "japan-ryokan-onsen-etiquette-budget",
                    "japan-travel-apps-qr-checklist-guide"],
        "ctaTitle": "도쿄·닛코 항공·숙소 비교",
        "ctaText": "도쿄 도착일과 닛코 1박을 같은 날짜로 놓고, 특급 시간과 숙소 위치를 함께 계산하세요.",
        "fxNote": "2026-12-08 확인 · 100엔=819원 · 도부철도 공식",
        "faq": [
            ["닛코 패스는 어떤 걸 사야 하나요?",
             "도쇼구·린노지만 보는 당일치기는 세계유산 지역 패스 3,000엔(2일), 주젠지 호수·게곤 폭포·유모토·기누가와까지 1박 이상이면 전 지역 패스 8,000엔(4일)입니다."],
            ["패스에 특급권이 포함되나요?",
             "아닙니다. 패스는 승차권이고 특급권은 별도입니다. 스페시아 X 스탠다드 1,940엔, 게곤·리버티 1,650엔(통상기)에 운임 1,400엔이 붙는 구조입니다."],
            ["도쇼구는 몇 시에 닫나요?",
             "11~3월은 09:00~16:00이고 접수는 15:30까지입니다. 입장료 1,600엔, 보물관 세트 2,400엔이고 오디오 가이드(500엔)는 한국어가 없습니다."],
            ["당일치기면 패스가 이득인가요?",
             "도쇼구만 보는 당일치기는 개별 3,500엔, 패스 3,000엔으로 500엔 이득입니다. 주젠지까지 당일로 가면 세계유산 패스 3,000엔+주젠지온센 버스 프리패스 2,300엔 조합이 개별 5,300엔과 같습니다."],
            ["아케치다이라 로프웨이는 탈 수 있나요?",
             "2026년 1월 16일부터 2027년 8월 31일까지 운휴입니다. 이 구간을 넣은 일정은 지금 짤 수 없으니, 주젠지 호수와 게곤 폭포 쪽으로 바꾸세요."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "gunsan-seonyudo-1n2d-guide",
        "category": "국내",
        "navTitle": "군산·선유도 1박2일 — 유람선 22,000원",
        "h1": "군산·선유도 1박 2일, <em>통합권 3,000원·유람선 22,000원</em>",
        "seoTitle": "군산 선유도 1박2일 2026 — 근대역사박물관 3,000원·유람선 22,000원·99번 버스 | 트립픽",
        "dek": "용산에서 직통 KTX가 없어 새마을 21,600원(3시간 7분)이나 무궁화 14,500원입니다. 박물관 통합권 3,000원, 선유도 유람선 22,000원, 이성당 단팥빵 2,000원, 12월 해넘이 17:19까지.",
        "desc": "군산 선유도 1박2일 총정리. 새마을 21,600원·3시간 7분, 시내버스 1,550원, 박물관 통합권 3,000원(월요일 휴관), 유람선 22,000원, 99번 버스 06:10~20:10, 이성당 단팥빵 2,000원. 2026-12-08 확인.",
        "keywords": "군산 여행, 군산 1박2일, 선유도, 고군산군도, 군산근대역사박물관, 이성당, 경암동 철길마을, 군산 유람선, 장자도, 군산 가볼만한곳",
        "image": "images/v101/gunsan-seonyudo-1n2d-guide.jpg",
        "ogImage": "images/og/v101-gunsan-og.jpg",
        "imageAlt": "군산 내항의 옛 철길",
        "imageCredit": "사진: Trainholic / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-powerbank-spidy", "cp-umbrella-crocodile", "cp-washbag-bromi", "cp-neckpillow-rango"],
        "related": ["jeonju-hanok-food-2d", "incheon-yeongjongdo-2d", "seoul-seongsu-bukchon-1d",
                    "daebudo-daytrip-1n2d-course", "gangwon-gangneung-winter-sea-2d",
                    "busan-haeundae-gwangalli-2d"],
        "ctaTitle": "군산 숙소·렌터카 비교",
        "ctaText": "원도심 숙소와 선유도 쪽 숙소를 같은 날짜로 놓고, 섬까지 이동 시간을 함께 계산하세요.",
        "fxNote": "2026-12-08 확인 · 군산시·박물관 공식",
        "faq": [
            ["서울에서 군산까지 KTX로 갈 수 있나요?",
             "직통 KTX는 없습니다. 용산에서 새마을호 21,600원(3시간 7~26분)이나 무궁화호 14,500원(3시간 22~35분), 또는 고속버스(약 2시간 30분)를 씁니다."],
            ["근대역사박물관 입장료와 휴관일은?",
             "단독 2,000원, 통합권 3,000원(박물관+미술관+건축관+위봉함)입니다. 11~2월은 09:00~17:00(입장 16:30)이고 매주 월요일과 1월 1일 휴관입니다."],
            ["선유도는 차 없이 갈 수 있나요?",
             "군산대 정문에서 99번 버스가 신시도·무녀도·선유도·장자도에 섭니다. 매시 10분, 첫차 06:10·막차 20:10이라 한 대 놓치면 일정이 밀립니다."],
            ["유람선은 얼마이고 몇 시에 출항하나요?",
             "대인 22,000원·소인 11,000원, 1시간 10분 코스입니다. 09:40·11:00·13:20·14:00·16:00 출항이지만 부정기선이라 당일 상황에 따라 코스가 바뀝니다."],
            ["1박2일 1인 지출은 얼마인가요?",
             "숙소·식비를 빼고 열차 왕복 29,000~43,200원, 시내버스 3,100~6,200원, 통합권 3,000원, 유람선 22,000원으로 5만 7,100~7만 4,200원입니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "dutyfree-pickup-counter-guide",
        "category": "준비물·경비",
        "navTitle": "인터넷면세점 인도장 — 출국 3시간 전",
        "h1": "인터넷면세점 인도장, <em>출국 3시간 전과 10일</em>",
        "seoTitle": "인터넷면세점 인도장 수령 2026 — 주문 마감 3시간 전·미수령 10일·터미널별 위치 | 트립픽",
        "dek": "면세품은 집으로 오지 않습니다. 출국 3시간 전까지 주문하고, 출국 1~2시간 전 인도장에서 받습니다. T1 43번·탑승동 119번·T2 267~273/227~230번, 새벽 출발 마감과 미수령 10일까지.",
        "desc": "인터넷면세점 인도장 총정리. 주문 60~90일 전~출국 3시간 전, 인도장 T1 43번·탑승동 119번·T2 267~273/227~230번, 롯데 04:30·T2 05:00, 미수령 롯데 15일·신라 10일, 면세 800달러. 2026-12-08 확인.",
        "keywords": "인터넷면세점, 면세점 인도장, 인도장 수령, 출국 3시간 전, 롯데면세점 인도장, 신라면세점 인도장, 면세점 주문 마감, 인천공항 면세점, 미수령 취소, 면세 한도",
        "image": "images/v101/dutyfree-pickup-counter-guide.jpg",
        "ogImage": "images/og/v101-dutyfree-og.jpg",
        "imageAlt": "인천공항 탑승동 면세점 구역",
        "imageCredit": "사진: Kanchi1979 / Wikimedia Commons, CC BY 2.5",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-powerbank-spidy", "cp-adapter-nemotab", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": ["airport-checkin-customs-guide", "korea-customs-duty-free-limit-guide",
                    "japan-shopping-gift-list", "travel-card-packing-guide",
                    "incheon-airport-smartpass-lounge", "luggage-size-weight-airline-guide"],
        "ctaTitle": "출국 항공권 비교",
        "ctaText": "출발 시각이 면세점 주문 마감을 정합니다. 새벽·오후 출발을 같은 날짜로 놓고 비교하세요.",
        "fxNote": "2026-12-08 확인 · 롯데·신라 안내 · 인천공항공사",
        "faq": [
            ["면세점 물건은 언제까지 주문할 수 있나요?",
             "구매는 출국 60일 전(신라 FAQ)~90일 전(대형 면세점 안내)부터, 주문 마감은 출국 3시간 전입니다. 인도장이 붐비면 5시간 전으로 당겨질 수 있습니다."],
            ["인도장은 어디에 있고 몇 시에 여나요?",
             "출국심사 후 면세구역 안입니다. T1은 4층 43번 게이트 부근, 탑승동은 119번 게이트 부근, T2는 동편 267~273번·서편 227~230번입니다. 롯데 창구는 T1·탑승동 04:30, T2 05:00에 엽니다."],
            ["인도장에서 못 받고 출국하면 어떻게 되나요?",
             "롯데는 원 출국일부터 15일, 신라는 10일이 지나면 자동으로 구매가 취소됩니다. 다음 출국 때 받거나 취소를 신청할 수 있고, 입국 시 수령과 택배는 안 됩니다."],
            ["출국일이 바뀌면 어떻게 하나요?",
             "출국 최소 3일 전까지 주문내역에서 직접 변경해야 하고 최대 3회까지 됩니다. 출국지(공항·항만)가 바뀌면 변경이 아니라 취소 후 재구매입니다."],
            ["면세 한도는 얼마인가요?",
             "입국 기준 1인 800달러입니다. 술은 2025년 3월부터 병수 제한이 폐지되어 2리터·400달러 이하이면 병 수와 상관없습니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "ho-chi-minh-3n4d-course-guide": {
        "hub": None, "regions": ["vn"], "tags": ["동선", "경비"], "stayRegions": [],
        "takeaway": "공항 109번 8,000~15,000동, 메트로 1일권 40,000동, 통일궁 80,000동, 박물관 60,000동, 꾸찌 135,000동. 현지 지출 1인 5만~15만 원.",
        "facts": [["109번", "8,000~15,000동 · T3만"], ["꾸찌", "135,000동"], ["꾸찌", "135,000동"]],
    },
    "xian-terracotta-3n4d-guide": {
        "hub": None, "regions": ["cn"], "tags": ["예약", "경비"], "stayRegions": [],
        "takeaway": "병마용 120위안(7일 전 여권 예약), 성벽 54위안, 공항 14호선 7위안. 12월 마지막 입장 16:30, 무비자는 2026-12-31까지.",
        "facts": [["병마용", "120위안 · 16:30 마감"], ["성벽", "54위안"]],
    },
    "nikko-kinugawa-1n2d-guide": {
        "hub": None, "regions": ["jp"], "tags": ["패스", "온천"], "stayRegions": [],
        "takeaway": "당일치는 세계유산 패스 3,000엔, 1박은 전 지역 패스 8,000엔. 도쇼구 1,600엔, 12월 16:00 폐문, 특급권 별도.",
        "facts": [["패스", "3,000 / 8,000엔"], ["도쇼구", "1,600엔"]],
    },
    "gunsan-seonyudo-1n2d-guide": {
        "hub": None, "regions": ["kr"], "tags": ["근대", "섬"], "stayRegions": [],
        "takeaway": "새마을 21,600원·3시간 7분, 박물관 통합권 3,000원, 유람선 22,000원, 99번 버스 06:10~20:10. 월요일 휴관.",
        "facts": [["통합권", "3,000원"], ["유람선", "22,000원"]],
    },
    "dutyfree-pickup-counter-guide": {
        "hub": None, "regions": ["etc"], "tags": ["면세", "공항"], "stayRegions": [],
        "takeaway": "출국 3시간 전까지 주문, 출국 1~2시간 전 인도장 수령. 미수령은 롯데 15일·신라 10일, 면세 한도 800달러.",
        "facts": [["주문 마감", "출국 3시간 전"], ["미수령", "롯데 15일"]],
    },
}

BACK = {
    "danang-hoian-3n5d": ["ho-chi-minh-3n4d-course-guide"],
    "nhatrang-3n4d-food-resort": ["ho-chi-minh-3n4d-course-guide"],
    "vietnam-souvenir-list": ["ho-chi-minh-3n4d-course-guide"],
    "vietnam-esim": ["ho-chi-minh-3n4d-course-guide"],
    "chengdu-3n4d-course-guide": ["xian-terracotta-3n4d-guide"],
    "beijing-3n4d-course": ["xian-terracotta-3n4d-guide"],
    "china-visa-free-alipay-wechat-pay-guide": ["xian-terracotta-3n4d-guide"],
    "shanghai-2n3d-3n4d-course": ["xian-terracotta-3n4d-guide"],
    "tokyo-3n4d-course-budget": ["nikko-kinugawa-1n2d-guide"],
    "tokyo-kamakura-enoshima-daytrip": ["nikko-kinugawa-1n2d-guide"],
    "japan-ic-card": ["nikko-kinugawa-1n2d-guide"],
    "tokyo-subway-pass-vs-suica-guide": ["nikko-kinugawa-1n2d-guide"],
    "jeonju-hanok-food-2d": ["gunsan-seonyudo-1n2d-guide"],
    "incheon-yeongjongdo-2d": ["gunsan-seonyudo-1n2d-guide"],
    "daebudo-daytrip-1n2d-course": ["gunsan-seonyudo-1n2d-guide"],
    "airport-checkin-customs-guide": ["dutyfree-pickup-counter-guide"],
    "korea-customs-duty-free-limit-guide": ["dutyfree-pickup-counter-guide"],
    "incheon-airport-smartpass-lounge": ["dutyfree-pickup-counter-guide"],
    "luggage-size-weight-airline-guide": ["dutyfree-pickup-counter-guide"],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v101pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v101pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        g["guides"].append(dict(item))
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
    if not (DATA / "guide_extra.json.bak-v101pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v101pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    for x in g["guides"][-5:]:
        print("  ·", x["slug"], "| related", len(x["related"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
