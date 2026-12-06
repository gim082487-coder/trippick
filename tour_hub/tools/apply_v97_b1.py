#!/usr/bin/env python3
"""v97 배치1: 가이드 5편을 guides.json·guide_extra.json·city_hubs.json에 넣고 related 역링크를 건다.

    python3 tools/apply_v97_b1.py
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
        "slug": "fukuoka-dazaifu-yanagawa-nishitetsu-pass-guide",
        "category": "일본",
        "navTitle": "다자이후·야나가와 — 패스 3,620엔",
        "h1": "다자이후·야나가와, <em>패스 한 장으로</em>",
        "seoTitle": "다자이후·야나가와 관광 패스 — 3,620엔·뱃놀이 2,200엔·텐진 480엔 (2026) | 트립픽",
        "dek": "텐진에서 다자이후 480엔, 야나가와 960엔입니다. 패스는 왕복과 뱃놀이를 묶어 3,620엔, 따로 살 때보다 500엔 쌉니다. 겨울 고타쓰 배와 2월 물빼기까지.",
        "desc": "다자이후·야나가와 관광 패스 총정리. 디지털 3,620엔·종이 3,730엔, 뱃놀이 2,200엔 60분, 텐진–다자이후 480엔·야나가와 960엔, 보물전 500엔, 우메가에모찌 150엔, 12월 고타쓰 배. 2026-12-06 확인.",
        "keywords": "다자이후 야나가와 패스, 니시테츠 관광 패스, 야나가와 뱃놀이, 다자이후 천만궁, 우메가에모찌, 후쿠오카 근교 당일치기, 고타쓰 배, 텐진 다자이후",
        "image": "images/v97/fukuoka-dazaifu-yanagawa-nishitetsu-pass-guide.jpg",
        "ogImage": "images/og/v97-dazaifu-og.jpg",
        "imageAlt": "다자이후 천만궁 로몬",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "fukuoka",
        "tours": ["v78_fukuoka_dazaifu_yufuin", "fk_g", "v73_jr_kyushu_pass"],
        "essentials": ["jp-esim-trip-37658069", "cp-powerbank-spidy", "cp-adapter-nemotab"],
        "related": ["fukuoka-yufuin-3n4d-course", "fukuoka-2n3d-budget-course-guide",
                    "fukuoka-yufuin", "fukuoka-travel-tips-local-guide",
                    "fukuoka-mojiko-shimonoseki-daytrip", "osaka-vs-fukuoka-comparison"],
        "ctaTitle": "후쿠오카 날짜로 항공·숙소 비교",
        "ctaText": "텐진 숙소와 다자이후·유후인 투어를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 821원(2026-12-06 고시)",
        "faq": [
            ["패스와 따로 사는 값은 얼마나 차이 나나요?",
             "텐진에서 야나가와를 왕복하고 뱃놀이를 타면 전철 1,920엔에 배 2,200엔으로 4,120엔입니다. 패스는 디지털 3,620엔이라 500엔 쌉니다. 다자이후까지 들르면 차이는 980엔으로 벌어집니다. 반대로 배를 타지 않으면 패스가 1,700엔 비싸니 사면 안 됩니다."],
            ["뱃놀이는 어디서 타나요?",
             "패스로는 야나가와 마쓰즈키(松月) 승선장 배만 탈 수 있습니다. 다른 회사 배는 요금이 2,000엔 선이지만 패스가 통하지 않습니다. 접수는 15:00에 끝나고, 배는 10:10부터 15:40까지 30분 간격으로 나갑니다."],
            ["12월에도 배를 타나요?",
             "탑니다. 12월 1일부터 2월 말까지는 고타쓰를 놓은 배로 운항하고, 비나 눈이 오면 의자 배로 바뀝니다. 2월 중순에는 성 아래 물을 빼는 기간이 약 10일 있어 코스가 40분으로 줄고 요금이 1,700엔으로 내려갑니다."],
            ["보물전은 언제 문을 닫나요?",
             "월요일 휴관이고, 공휴일과 대체휴일에는 엽니다. 관람은 9:00~16:30, 마지막 입장은 16:00입니다. 2026년 12월 20일부터 2027년 5월 9일까지는 특별전이 열려 관람 시간이 더 걸립니다."],
            ["다자이후에서 야나가와로 어떻게 가나요?",
             "전철로는 다자이후에서 니시테츠 후쓰카이치로 나가 갈아타고 야나가와까지 40분 안팎입니다. 버스는 다자이후역 앞에서 야나가와 방면으로 한 번에 가지만, 패스에는 전철 구간만 들어 있어 버스 요금은 따로 냅니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "danang-marble-mountains-hoian-basket-boat-guide",
        "category": "동남아",
        "navTitle": "오행산·바구니배 — 표 세 장",
        "h1": "오행산과 바구니배, <em>표가 따로입니다</em>",
        "seoTitle": "다낭 오행산 입장료 40,000동·엘리베이터 15,000동 + 호이안 바구니배 90,000동 (2026) | 트립픽",
        "dek": "오행산은 입장 40,000동, 엘리베이터 편도 15,000동, 암푸 동굴 20,000동이 각각입니다. 바구니배 정상가는 1인 90,000~100,000동, 15만 동을 부르면 호객입니다.",
        "desc": "다낭 오행산·호이안 바구니배 총정리. 수이선 40,000동·암푸 20,000동·엘리베이터 15,000동, 바구니배 90,000~100,000동 60분, 그랩 350,000동, 2인 49,686원, 12월 우기 주의. 2026-12-06 확인.",
        "keywords": "다낭 오행산 입장료, 마블마운틴 엘리베이터, 응우한선, 호이안 바구니배 가격, 깜탄 코코넛배, 호이안 올드타운 입장료, 다낭 가볼만한곳, 호이안 야경",
        "image": "images/v97/danang-marble-mountains-hoian-basket-boat-guide.jpg",
        "ogImage": "images/og/v97-marble-og.jpg",
        "imageAlt": "다낭 오행산의 사찰과 동굴",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "danang",
        "tours": ["danang_marble_hoian", "dn_p2", "dn_p3"],
        "essentials": ["vn-esim-usimsa-3d", "cp-waterproof-sinji", "cp-powerbank-spidy"],
        "related": ["danang-hoi-an-basket-boat-han-market-guide", "danang-hoian-3n5d",
                    "danang-hoian-rainy", "danang-food-route",
                    "da-nang-hoian-grab-vs-charter-car-price-guide",
                    "vietnam-danang-bana-hills-cablecar-guide"],
        "ctaTitle": "다낭 날짜로 항공·숙소 비교",
        "ctaText": "미케비치 숙소와 오행산·호이안 투어를 같은 기준으로 계산합니다.",
        "fxNote": "1동 = 0.0507원(2026-12-06 고시)",
        "faq": [
            ["오행산 입장료는 얼마인가요?",
             "수이선(주봉) 성인 40,000동, 학생 10,000동, 6세 미만 무료입니다. 산 아래 암푸 동굴은 별도 20,000동이고, 엘리베이터는 편도 15,000동·왕복 30,000동으로 입장료와 따로입니다."],
            ["엘리베이터를 타야 하나요?",
             "엘리베이터는 정상까지가 아니라 입구의 가파른 계단 156개를 건너뛰어 중턱까지만 올려 줍니다. 무릎이 안 좋거나 아이를 안고 간다면 왕복표를 사고, 아니면 올라갈 때만 타고 내려올 때는 계단으로 내려오면 동굴을 더 볼 수 있습니다."],
            ["바구니배 정상가는 얼마인가요?",
             "1인 90,000~100,000동에 야자수 숲 입장료 30,000동이 포함되는 경우가 많습니다. 두 명이 한 배를 타면 배 한 척에 150,000~200,000동을 받기도 합니다. 마을 입구에서 1인 150,000~400,000동을 부르면 호객이니 공식 선착장 게시가를 확인하세요."],
            ["바구니배는 몇 시까지 타나요?",
             "07:00부터 18:00까지 운영하고 마지막 배는 17:00 전후입니다. 물 위에서 45~60분 걸리고, 회전 쇼는 보는 것까지 기본, 직접 타는 것은 유료입니다."],
            ["12월에 가도 괜찮나요?",
             "12월은 우기에 가까워 소나기가 잦습니다. 오행산 계단과 동굴 바닥이 미끄러우니 미끄럼 적은 신발을 신고, 사찰 구역이라 어깨와 무릎을 가리는 옷이 좋습니다. 바구니배는 비가 와도 대개 운행합니다."],
        ],
        "read": 10,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "paris-versailles-palace-ticket-rer-c-guide",
        "category": "유럽·장거리",
        "navTitle": "베르사유 — 패스포트·RER C",
        "h1": "베르사유, <em>35유로와 2.55유로</em>",
        "seoTitle": "베르사유 궁전 패스포트 35유로·RER C 2.55유로·분수쇼 요일 (2026) | 트립픽",
        "dek": "패스포트는 성수기 35유로·비수기 25유로, RER C는 2.55유로입니다. 궁전 시간 지정은 9~15시, 분수쇼는 주말과 5~6월 화요일, 2027년 일정은 미발표.",
        "desc": "베르사유 궁전 티켓 총정리. 패스포트 35/25유로·EU 32/22유로, 시간 지정 30분 단위, RER C 2.55유로·40분, 분수쇼 15유로와 2026년 요일, 2인 114,570원, 월요일 휴관. 2026-12-06 확인.",
        "keywords": "베르사유 궁전 입장권, 베르사유 패스포트, 베르사유 RER C, 베르사유 분수쇼, 그랑드 오 뮤지컬, 베르사유 티아농, 파리 근교 당일치기, 베르사유 예약",
        "image": "images/v97/paris-versailles-palace-ticket-rer-c-guide.jpg",
        "ogImage": "images/og/v97-versailles-og.jpg",
        "imageAlt": "베르사유 정원의 라토나 분수",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "paris",
        "tours": ["fr_louvre", "fr_seine_cruise", "fr_montsm"],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-umbrella-crocodile"],
        "related": ["paris-metro-navigo-guide", "paris-4n5d-budget",
                    "paris-museum-pass-vs-individual-tickets-guide",
                    "paris-louvre-orsay-museum-reservation-guide",
                    "paris-eiffel-tower-summit-reservation-guide",
                    "paris-mont-saint-michel-giverny"],
        "ctaTitle": "파리 날짜로 항공·숙소 비교",
        "ctaText": "RER C 역 근처 숙소와 파리 투어를 같은 기준으로 계산합니다.",
        "fxNote": "유로 기준 · 1유로 = 1,428.57원(2026-12-06 고시)",
        "faq": [
            ["패스포트에 무엇이 들어가나요?",
             "궁전 시간 지정 입장, 티아농 별궁(그랑·프티 티아농과 왕비의 마을), 특별전, 정원과 공원, 코치 갤러리입니다. 분수쇼·음악 정원이 열리는 날에도 정원에 한 번 들어갈 수 있습니다."],
            ["얼마인가요?",
             "성수기(4~10월) 일반 35유로, EU 거주·국민 32유로, 비수기(11~3월) 일반 25유로, EU 22유로입니다. 18세 미만과 EU 거주 26세 미만은 궁전·티아농이 무료이고, 10유로 환산권으로 분수쇼 정원과 우선 입장을 이용할 수 있습니다."],
            ["예약은 꼭 해야 하나요?",
             "궁전은 시간 지정 예약이 필요합니다. 9시부터 15시까지 매시 정각에 시작하는 30분 구간 중 하나를 고르고, 그 시간에만 입장합니다. 티아농과 정원은 시간 지정이 없습니다. 파리 뮤지엄 패스 소지자도 무료 패스포트에 시간을 지정해야 합니다."],
            ["분수쇼는 언제 하나요?",
             "2026년에는 4월 4일~11월 1일 주말과 5월 5일~6월 30일 화요일에 그랑드 오 뮤지컬이, 4월 1일~10월 30일 화~금에 음악 정원이 열렸습니다. 야간 분수쇼는 6월 6일~9월 19일 토요일과 7월 14일이었습니다. 2027년 일정은 아직 발표되지 않았습니다."],
            ["RER C로 얼마나 걸리나요?",
             "파리 시내에서 베르사유 샤토 리브 고슈 역까지 35~40분이고, 2026년 단일 요금은 2.55유로입니다. 역에서 궁전까지 도보 5~10분입니다. 하루에 여러 번 탈 계획이 아니면 왕복 5.10유로면 충분합니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "nhatrang-vinwonders-cable-car-ticket-guide",
        "category": "동남아",
        "navTitle": "빈원더스 — 티켓·케이블카",
        "h1": "빈원더스, <em>1,050,000동에 케이블카까지</em>",
        "seoTitle": "나트랑 빈원더스 입장권 1,050,000동·케이블카 08:30~22:00·16시권 700,000동 (2026) | 트립픽",
        "dek": "성인 일반권 1,050,000동에 혼째섬 왕복 케이블카가 포함됩니다. 16시 이후권은 700,000동, 2일권 1,350,000동. 케이블카는 08:30~22:00, 막차 21:45입니다.",
        "desc": "빈원더스 나트랑 티켓 총정리. 일반권 1,050,000동·16시권 700,000동·2일권 1,350,000동·3일권 1,600,000동, 케이블카 08:30~22:00, 워터파크 130cm·100kg·50세, 짚라인 제외. 2026-12-06 확인.",
        "keywords": "나트랑 빈원더스 입장권, 빈원더스 가격, 혼째섬 케이블카, 빈펄 케이블카 시간, 나트랑 워터파크, 빈원더스 16시권, 나트랑 가볼만한곳, 빈원더스 할인",
        "image": "images/v97/nhatrang-vinwonders-cable-car-ticket-guide.jpg",
        "ogImage": "images/og/v97-vinwonders-og.jpg",
        "imageAlt": "나트랑 혼째섬으로 이어지는 빈펄 케이블카",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "nhatrang",
        "tours": ["nt_g", "na_p1", "na_p2"],
        "essentials": ["vn-esim-usimsa-3d", "cp-waterproof-sinji", "cp-powerbank-spidy"],
        "related": ["nha-trang-vinwonders-mud-spa-course-guide", "nhatrang-3n4d-food-resort",
                    "nhatrang-dalat-tour-vs-free", "danang-vs-nhatrang-comparison",
                    "vietnam-4cities-comparison-guide"],
        "ctaTitle": "나트랑 날짜로 항공·숙소 비교",
        "ctaText": "케이블카 역 근처 숙소와 나트랑 투어를 같은 기준으로 계산합니다.",
        "fxNote": "1동 = 0.0507원(2026-12-06 고시)",
        "faq": [
            ["입장권 가격은 얼마인가요?",
             "140cm 이상 일반권 1,050,000동, 100~140cm와 60세 이상은 800,000동, 100cm 미만은 무료입니다. 16시 이후권은 700,000동·550,000동, 2일권 1,350,000동·1,050,000동, 3일권 1,600,000동·1,200,000동입니다. 세금 포함이고 환불은 되지 않습니다."],
            ["케이블카는 표에 포함되나요?",
             "네. 일반권과 16시 이후권, 2일권 모두 혼째섬 왕복 케이블카가 포함됩니다. 짚라인은 포함되지 않습니다. 바람이 강해 케이블카가 멈추면 스피드보트로 대체하며, 추가 요금은 없습니다."],
            ["케이블카는 몇 시까지 다니나요?",
             "08:30에 첫 차가 나가고 22:00에 운행을 마칩니다. 마지막 탑승은 21:45입니다. 공원은 09:00에 열고 20:00에 닫으므로, 폐장 뒤에도 케이블카로 돌아올 수 있습니다."],
            ["워터파크는 아이도 탈 수 있나요?",
             "스릴 슬라이드는 키 130cm 초과, 몸무게 100kg 미만, 나이 50세 미만이어야 탑니다. 아이가 130cm가 안 되면 어린이 풀과 낮은 슬라이드만 이용할 수 있습니다. 수영복과 수건은 직접 챙기세요."],
            ["16시 이후권이 이득인가요?",
             "쇼와 야경이 목적이면 이득입니다. 16시에 들어가면 20시 폐장까지 4시간이라, 워터파크를 제대로 즐기기는 어렵습니다. 워터파크와 놀이기구를 모두 하려면 일반권이 맞습니다."],
        ],
        "read": 10,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "jeju-udo-ferry-electric-car-rental-guide",
        "category": "국내",
        "navTitle": "우도 — 배시간·전기차·반입",
        "h1": "우도, <em>차는 못 싣고 배는 17시</em>",
        "seoTitle": "제주 우도 배편 11,000원·막배 17:00·렌터카 반입 제한·전기차 30,000원 (2026) | 트립픽",
        "dek": "성산항 첫 배 08:00, 우도 막배는 12~2월 17:00입니다. 성인 왕복 11,000원에 도립공원 입장 포함. 일반 렌터카 반입은 2029년 7월까지 제한, 전기차는 30,000~40,000원.",
        "desc": "제주 우도 배편·차량 반입 총정리. 성산항 08:00~우도 17:00, 성인 왕복 11,000원, 렌터카 반입 제한 2026-08~2029-07, 전기차 40,000원·조기 30,000원, 순환버스 1,000원·막차 16:00. 2026-12-06 확인.",
        "keywords": "우도 배편, 성산항 우도 시간표, 우도 도항선 요금, 우도 렌터카 반입, 우도 전기차 대여, 우도 순환버스, 우도 당일치기, 제주 우도 가는법",
        "image": "images/v97/jeju-udo-ferry-electric-car-rental-guide.jpg",
        "ogImage": "images/og/v97-udo-og.jpg",
        "imageAlt": "우도 서빈백사의 산호 모래 해변",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "jeju",
        "tours": ["jeju_east_unesco", "jeju_tourpass", "jeju_p3"],
        "essentials": ["cp-carrier-botn-20", "cp-powerbank-spidy", "cp-umbrella-crocodile"],
        "related": ["jeju-3n4d-course-budget", "jeju-east-west-rental-car-course",
                    "jeju-travel-tips-local-saving-guide", "jeju-winter-camellia-tangerine-guide",
                    "jeju-winter-hallasan-oreum-3n4d-guide", "jeju-3n4d"],
        "ctaTitle": "제주 날짜로 항공·렌터카 비교",
        "ctaText": "성산 근처 숙소와 제주 렌터카를 같은 기준으로 계산합니다.",
        "fxNote": "2026-12-06 확인 · 우도 도항선·차량 제한",
        "faq": [
            ["우도 배는 예약이 되나요?",
             "온라인 좌석 예약이 없습니다. 성산포항 종합여객터미널에서 승선신고서를 쓰고 신분증을 보여 준 뒤 현장에서 표를 삽니다. 첫 배는 08:00이고 성수기에는 30분 간격으로 나갑니다."],
            ["막배는 몇 시인가요?",
             "우도에서 성산으로 나오는 막배는 1·2·11·12월 17:00, 3·10월 17:30, 4·9월 18:00, 5~8월 18:30입니다. 성산에서 우도로 들어가는 막배는 20분가량 더 늦습니다."],
            ["요금은 얼마인가요?",
             "성인 왕복 11,000원에 우도해양도립공원 입장료가 포함됩니다. 들어갈 때 6,000원, 나올 때 5,000원이고, 중·고등학생 10,800원, 초등학생 3,800원, 2~7세 3,300원입니다."],
            ["렌터카를 배에 실을 수 있나요?",
             "제주에서 빌린 일반 렌터카는 원칙적으로 안 됩니다. 우도면 외부 차량 제한이 2026년 8월 1일부터 2029년 7월 31일까지 연장됐습니다. 전기·수소 제1종 저공해 렌터카, 교통약자 동반, 우도 숙박객, 16인승 전세버스만 예외이고, 예외도 배 자리가 있어야 합니다."],
            ["섬 안에서는 어떻게 움직이나요?",
             "2인승 전기차가 종일 40,000원, 조기 예약 할인이 남아 있으면 30,000원입니다. 2종 보통 이상 면허가 필요하고 만 21~65세 조건을 두는 업체가 많습니다. 운전이 부담스러우면 순환버스가 카드 950원·현금 1,000원이고, 12월 막차는 16:00입니다."],
        ],
        "read": 10,
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "fukuoka-dazaifu-yanagawa-nishitetsu-pass-guide": {
        "hub": "fukuoka", "regions": ["jp"], "tags": ["근교", "교통패스", "당일치기"],
        "takeaway": "텐진–다자이후 480엔·야나가와 960엔, 뱃놀이 2,200엔. 관광 패스 3,620엔이면 왕복+배가 묶여 500엔 절약, 15시 전 접수.",
        "facts": [["패스", "3,620엔"], ["뱃놀이", "60분"]],
    },
    "danang-marble-mountains-hoian-basket-boat-guide": {
        "hub": "danang", "regions": ["vn"], "tags": ["입장료", "액티비티", "당일치기"],
        "takeaway": "오행산 수이선 40,000동+엘리베이터 15,000동, 암푸 20,000동. 바구니배는 1인 90,000~100,000동이 정상가, 15만 동 호객은 피하세요.",
        "facts": [["오행산", "40,000동"], ["바구니배", "90,000동"]],
    },
    "paris-versailles-palace-ticket-rer-c-guide": {
        "hub": "paris", "regions": ["fr"], "tags": ["궁전", "티켓", "교통"],
        "takeaway": "패스포트 성수기 35유로·비수기 25유로, RER C 2.55유로. 궁전은 9~15시 30분 단위 시간 지정, 월요일 휴관.",
        "facts": [["패스포트", "35/25유로"], ["RER C", "2.55유로"]],
    },
    "nhatrang-vinwonders-cable-car-ticket-guide": {
        "hub": "nhatrang", "regions": ["vn"], "tags": ["테마파크", "티켓", "액티비티"],
        "takeaway": "일반권 1,050,000동에 왕복 케이블카 포함, 16시권 700,000동. 케이블카 08:30~22:00·막차 21:45, 워터파크는 130cm·100kg·50세 제한.",
        "facts": [["일반권", "1,050,000동"], ["케이블카", "08:30~22:00"]],
    },
    "jeju-udo-ferry-electric-car-rental-guide": {
        "hub": "jeju", "regions": ["kr"], "tags": ["섬", "교통", "국내"],
        "takeaway": "성산항 08:00~우도 17:00, 성인 왕복 11,000원. 일반 렌터카 반입은 2029년 7월까지 제한, 섬 안 전기차는 30,000~40,000원.",
        "facts": [["왕복", "11,000원"], ["막배", "17:00"]],
    },
}

HUBS = {
    "fukuoka": ["fukuoka-dazaifu-yanagawa-nishitetsu-pass-guide"],
    "danang": ["danang-marble-mountains-hoian-basket-boat-guide"],
    "paris": ["paris-versailles-palace-ticket-rer-c-guide"],
    "nhatrang": ["nhatrang-vinwonders-cable-car-ticket-guide"],
    "jeju": ["jeju-udo-ferry-electric-car-rental-guide"],
}

BACK = {}
for item in NEW:
    for target in item["related"]:
        BACK.setdefault(target, []).append(item["slug"])


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v97pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v97pre")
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
    if not (DATA / "guide_extra.json.bak-v97pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v97pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v97pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v97pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        add = HUBS.get(hub["slug"]) or []
        for slug in add:
            if slug not in hub.setdefault("guides", []):
                hub["guides"].append(slug)
                hub["updated"] = DATE
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
