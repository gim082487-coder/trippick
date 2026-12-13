#!/usr/bin/env python3
"""v113: 신규 가이드 5편(449→454)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v113_guides.py

주제(기존 449편에 같은 주제 전용 글 0건 확인):
  · 몰타 발레타·고조·블루라군 3박4일 — 몰타 전용 글 0건(지중해 글은 이탈리아·그리스)
  · 스트라스부르·콜마르 2박3일 — 알자스 전용 글 0건(프랑스 글은 파리·니스)
  · 바르샤바·크라쿠프·아우슈비츠 3박4일 — 폴란드 전용 글 0건
  · 몬트리올·퀘벡시티 4박5일 — 캐나다 글은 밴프·미국 동부 10일뿐
  · 가루이자와 1박2일 — 일본 글 110편 중 가루이자와 0건
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-13"

NEW = [
    {
        "slug": "malta-valletta-gozo-blue-lagoon-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "몰타 3박4일 — 블루라군 15유로",
        "h1": "몰타 3박4일, <em>버스 한 장</em>으로 세 섬",
        "seoTitle": "몰타 3박4일 — 블루라군 15유로·고조 페리 4.65·버스 2유로 | 트립픽",
        "dek": "겨울 버스는 2유로에 2시간 환승, 12회권은 19유로입니다. 공항은 X4가 아니라 TD4 3유로이고, 블루라군은 배 15유로에 무료 입장 패스가 포함됩니다.",
        "desc": "몰타 3박4일 정리. 겨울 버스 2유로·12회권 19, 공항 TD4 3, 고조 페리 왕복 4.65, 블루라군 배 15·입장 패스 무료, 성요한 대성당 15, 지하묘지 35, 숙박세 1박 1.50까지 2026-12-13 공식 확인.",
        "keywords": "몰타 3박4일, 몰타 버스 요금, 몰타 공항 버스 TD4, 고조 페리 요금, 블루라군 가는 법, 코미노 페리 15유로, 성요한 대성당 입장료, 할 살플리에니 지하묘지 예약, 몰타 숙박세",
        "image": "images/v113/malta-valletta-gozo-blue-lagoon-3n4d-guide.jpg",
        "ogImage": "images/og/v113-malta-og.jpg",
        "imageAlt": "코미노 블루라군의 청록 물빛",
        "imageCredit": "사진: Frank Vincentz / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": "rome",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "italy-rome-florence-venice", "rome-vatican-colosseum-booking-guide",
            "italy-travel-tips-zlt-pickpocket-guide", "europe-ees-etias-guide",
            "europe-pickpocket-tax-refund-guide", "travel-adapter-voltage-world-guide",
        ],
        "ctaTitle": "몰타 3박",
        "ctaText": "발레타에 3박을 두고 고조·코미노는 배로 다녀오세요. 공항은 TD4 3유로, 시내는 12회권 19유로면 충분합니다.",
        "fxNote": "2026-12-13 확인 · publictransport.com.mt·gozochannel.com·cominoferries.com·blcomino.com·stjohnscocathedral.com·heritagemalta.mt·mta.com.mt 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["몰타 공항에서 발레타까지 어떻게 가나요?",
             "에어포트 다이렉트 TD4 버스로 3유로, 30분 간격입니다. 2025년 4월 20일 X1~X4 노선이 폐지되어 지금은 TD 노선만 다닙니다. 현금이나 컨택리스 카드로 기사에게 내면 되고, 택시는 25유로 안팎입니다."],
            ["고조는 배로 얼마인가요?",
             "고조 채널 페리 도보 왕복 4.65유로, 25분입니다. 몰타(치르케와)에서 탈 때는 돈을 받지 않고 고조(므자르)에서 돌아올 때 왕복 요금을 냅니다. 11~3월 20시 이후 출항은 야간 요금 4.05유로입니다."],
            ["블루라군은 예약이 필요한가요?",
             "입장 자체는 무료지만 시간제 패스가 필요합니다. blcomino.com에서 08:00~13:00, 13:30~17:30, 18:00~22:00 중 하나를 골라 받고, 코미노 페리스 표(왕복 15유로)를 사면 이 패스가 포함됩니다."],
            ["지하묘지(할 살플리에니)는 어떻게 예약하나요?",
             "헤리티지 몰타 공식 사이트에서 성인 35유로로 예약합니다. 하루 80명, 한 조 10명만 들어가므로 일정이 정해지면 가장 먼저 잡으세요. 매진 시 방문 전날에 한해 50유로짜리 현장 표가 풀립니다."],
            ["3박4일 예산은 얼마인가요?",
             "항공을 빼고 입장·교통만 1인 86유로(약 12만 7천 원)입니다. 여기에 숙박세 1박 1.50유로가 붙고, 숙소 3박과 식비를 더하면 1인 60만~90만 원 선입니다."],
        ],
    },
    {
        "slug": "strasbourg-colmar-alsace-2n3d-guide",
        "category": "유럽·장거리",
        "navTitle": "스트라스부르·콜마르 2박3일 — TGV 19유로",
        "h1": "알자스 2박3일, <em>기차로 두 도시</em>",
        "seoTitle": "스트라스부르·콜마르 2박3일 — TGV 19유로·콜마르 6유로·마켓 일정 | 트립픽",
        "dek": "파리 동역에서 1시간 43분, 19유로부터입니다. 콜마르는 TER 6유로·30분이고, 대성당 천문시계는 크리스마스 마켓 기간에 상연하지 않습니다.",
        "desc": "알자스 2박3일 정리. 파리 TGV 19~82유로·1시간 43분, 콜마르 TER 6·30분, CTS 1.90·24H 4.60, 대성당 플랫폼 10·천문시계 4, 마켓 11/27~12/24 일정까지 2026-12-13 공식 확인.",
        "keywords": "스트라스부르 2박3일, 파리 스트라스부르 TGV 요금, 콜마르 당일치기, 콜마르 기차 6유로, 스트라스부르 트램 요금, 대성당 천문시계 가격, 스트라스부르 크리스마스 마켓 2026, 콜마르 마켓 기간",
        "image": "images/v113/strasbourg-colmar-alsace-2n3d-guide.jpg",
        "ogImage": "images/og/v113-strasbourg-og.jpg",
        "imageAlt": "스트라스부르 쁘띠 프랑스 운하",
        "imageCredit": "사진: Dietmar Rabich / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "paris",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-umbrella-crocodile", "cp-passport-reindeer"],
        "related": [
            "paris-4n5d-budget", "paris-metro-navigo-guide", "paris-london-5n7d",
            "europe-christmas-market-winter-course", "europe-train-eurail-vs-point",
            "europe-ees-etias-guide",
        ],
        "ctaTitle": "알자스 2박",
        "ctaText": "스트라스부르에 2박을 두고 콜마르는 TER로 다녀오세요. 천문시계를 보려면 마켓 기간(11/27~12/24)을 피해야 합니다.",
        "fxNote": "2026-12-13 확인 · sncf-connect.com·ter.sncf.com·cts-strasbourg.eu·cathedrale-strasbourg.fr·noel.strasbourg.eu·noel-colmar.com·musee-unterlinden.com 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["파리에서 스트라스부르까지 얼마나 걸리나요?",
             "TGV INOUI 직행으로 1시간 43분~1시간 46분, 하루 18편입니다. 최저 19유로부터이고 12월 중순에는 29~82유로까지 오릅니다. OUIGO는 16유로부터지만 일부 편은 2시간 44분 걸립니다."],
            ["콜마르는 당일치기가 낫나요?",
             "스트라스부르에서 TER로 30분, 6유로부터라 당일치기가 낫습니다. 2박3일에서 콜마르에 1박을 넣으면 짐 옮기는 시간이 아깝고, 에귀스하임·리크비르까지 보려면 오히려 하루가 모자랍니다."],
            ["대성당 천문시계는 언제 볼 수 있나요?",
             "매일 12시 30분에 자동인형이 움직이고 표는 4유로(6~17세 2유로)입니다. 다만 크리스마스 마켓 기간(2026년 11월 27일~12월 24일)에는 상연이 중단되므로, 시계를 보려면 그 전후에 가야 합니다."],
            ["크리스마스 마켓은 언제 열리나요?",
             "스트라스부르는 2026년 11월 27일 14시에 시작해 12월 24일까지 8개 장소에서 열립니다. 콜마르는 11월 23일~12월 29일 6개 장소이고, 놀이공원과 미식 마켓은 1월 3일까지 이어집니다."],
            ["스트라스부르 트램 요금은요?",
             "1회권이 카드·앱 1.90유로, 컨택리스 2.10유로, 차내 2.50유로입니다(1시간 환승). 24H SOLO 4.60유로, 24H TRIO(최대 3인) 10.20유로, 72H SOLO 10.20유로입니다."],
        ],
    },
    {
        "slug": "poland-krakow-warsaw-auschwitz-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "바르샤바·크라쿠프 3박4일 — 아우슈비츠 무료",
        "h1": "폴란드 3박4일, <em>두 도시와 두 유적</em>",
        "seoTitle": "바르샤바·크라쿠프 3박4일 — EIP 2시간15분·아우슈비츠 150즈워티 | 트립픽",
        "dek": "바르샤바→크라쿠프는 2시간 15분, 99즈워티부터입니다. 아우슈비츠는 무료 패스를 온라인으로만 받고, 12월엔 13시 이후에 가이드 없이 들어갑니다.",
        "desc": "폴란드 3박4일 정리. 바르샤바→크라쿠프 EIP 99~152즈워티·2시간 15분, 아우슈비츠 무료·가이드 150, 비엘리치카 159·800계단, 바벨 95, 크라쿠프 48시간권 40, 즈워티 330.19원까지 2026-12-13 확인.",
        "keywords": "폴란드 3박4일, 바르샤바 크라쿠프 기차 요금, 아우슈비츠 무료 입장 예약, 아우슈비츠 가이드 150즈워티, 비엘리치카 소금광산 가격, 바벨 왕성 입장료, 크라쿠프 교통권 24시간, 즈워티 환율",
        "image": "images/v113/poland-krakow-warsaw-auschwitz-3n4d-guide.jpg",
        "ogImage": "images/og/v113-poland-og.jpg",
        "imageAlt": "비스와강에서 본 바벨 왕성",
        "imageCredit": "사진: Ingo Mehling / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "amsterdam",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-neckpillow-rango", "cp-powerbank-spidy"],
        "related": [
            "europe-ees-etias-guide", "eastern-europe-prague-vienna-budapest",
            "europe-train-eurail-vs-point", "europe-night-train-ryanair-guide",
            "europe-pickpocket-tax-refund-guide", "travel-adapter-voltage-world-guide",
        ],
        "ctaTitle": "폴란드 3박",
        "ctaText": "아우슈비츠 무료 패스가 7일 전에 닫히니 가장 먼저 잡으세요. 바르샤바 1박·크라쿠프 2박이 이동이 가장 짧습니다.",
        "fxNote": "2026-12-13 확인 · intercity.pl·visit.auschwitz.org·bilety.kopalnia.pl·bilety.wawel.krakow.pl·ztp.krakow.pl·muzeumkrakowa.pl 기준 · 1즈워티 = 330.19원(2026-11-20 ECB)",
        "faq": [
            ["아우슈비츠는 무료인가요?",
             "입장은 무료지만 개인화된 패스가 필요하고, 2026년 3월 1일부터 visit.auschwitz.org에서만 발급합니다. 가이드 없이 관람하는 시간은 12월 기준 13시부터 14시 입장까지이고, 그 전에는 교육자 가이드(150즈워티)와 함께 들어가야 합니다."],
            ["바르샤바에서 크라쿠프까지 얼마인가요?",
             "EIP(펜돌리노)로 2시간 15분, 2등석 정가 152즈워티입니다. 30일 전에 사면 99즈워티, 프로모는 29즈워티부터입니다. EIC는 2시간 50분으로 시간만 더 걸리고 값은 비슷합니다."],
            ["비엘리치카 소금광산은 얼마인가요?",
             "영어 관광 코스 성인 159즈워티, 할인 131즈워티, 폴란드어 119즈워티입니다. 3.5km를 걷고 800계단이 있으며 내부는 17~18도입니다. 크라쿠프에서 기차로 23분, 70분 통합권 10즈워티로 갑니다."],
            ["크라쿠프 교통권은 무엇을 사야 하나요?",
             "1회 6즈워티, 24시간 20즈워티(1구역), 48시간 40즈워티, 72시간 55즈워티입니다. 비엘리치카까지 기차로 가려면 70분 통합권 10즈워티를 따로 사야 합니다."],
            ["즈워티는 얼마나 환전해야 하나요?",
             "카드가 대부분 되지만 노점·소도시 버스는 현금만 받습니다. 3박4일에 1인 300~500즈워티(10만~16만 원)면 충분하고, 공항 환전보다 시내 은행·ATM이 유리합니다."],
        ],
    },
    {
        "slug": "quebec-montreal-old-quebec-4n5d-guide",
        "category": "미주",
        "navTitle": "몬트리올·퀘벡시티 4박5일 — 747 11.25달러",
        "h1": "캐나다 동부 4박5일, <em>기차로 두 도시</em>",
        "seoTitle": "몬트리올·퀘벡시티 4박5일 — 747 11.25달러·VIA 47달러·세금 15% | 트립픽",
        "dek": "공항 747은 24시간권 11.25달러, VIA는 3시간 26분에 47달러부터입니다. 몽모랑시 케이블카는 12월 19일~1월 3일에만 운행합니다.",
        "desc": "캐나다 동부 4박5일 정리. 747 11.25달러, VIA 47~96·3시간 26분, RTC 3.85·1일 10.50, 푸니쿨라 7, 몽모랑시 10.42·케이블카 14.95, 세금 14.975%·팁 15%까지 2026-12-13 확인.",
        "keywords": "몬트리올 퀘벡시티 4박5일, 747 공항버스 요금, 몬트리올 퀘벡 기차 VIA 요금, 퀘벡 RTC 교통권, 몽모랑시 폭포 케이블카, 올드 퀘벡 푸니쿨라, 퀘벡 세금 14.975, 캐나다 팁",
        "image": "images/v113/quebec-montreal-old-quebec-4n5d-guide.jpg",
        "ogImage": "images/og/v113-quebec-og.jpg",
        "imageAlt": "해질녘 샤토 프롱트낙",
        "imageCredit": "사진: Wilfredo Rodríguez / Wikimedia Commons, CC0",
        "toolHub": "newyork",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-umbrella-crocodile"],
        "related": [
            "us-east-canada-10d", "canada-banff-rockies-course", "us-esta-application-guide",
            "newyork-usa-travel-tips-tipping-guide", "travel-card-fees-comparison",
            "jet-lag-adjustment-3day-plan-guide",
        ],
        "ctaTitle": "캐나다 동부 4박",
        "ctaText": "몬트리올 2박·퀘벡시티 2박으로 나누고, VIA는 2주 전에 예약하세요. 12월 몽모랑시는 케이블카 운행 기간을 먼저 확인해야 합니다.",
        "fxNote": "2026-12-13 확인 · stm.info·viarail.ca·rtcquebec.ca·sepaq.com·funiculaire.ca·quebec-cite.com 기준 · 1캐나다달러 = 936.29원(2026-11-20 ECB)",
        "faq": [
            ["몬트리올 공항 747 버스 요금은요?",
             "24시간권 11.25달러입니다. 이 표로 24시간 동안 버스·지하철·REM·기차를 모두 탈 수 있고, 일반 1회권 3.75달러로는 747에 탈 수 없습니다. 공항 국제선 도착홀 28번 문에서 사거나 차내에서 정확한 현금으로 냅니다."],
            ["몬트리올에서 퀘벡시티까지 어떻게 가나요?",
             "VIA Rail로 3시간 26분, 하루 4~5편이고 최저 47달러입니다. 2주 전에 예약할수록 싸고 막판에는 두 배가 됩니다. 팔레역이 올드 퀘벡 입구라 도착 후 걸어서 올라갈 수 있습니다."],
            ["12월에 몽모랑시 폭포 케이블카를 탈 수 있나요?",
             "2026년 12월 19일~2027년 1월 3일에만 운행합니다(12월 25일·1월 1일 휴무). 그 전인 11월 2일~12월 18일에는 케이블카가 멈추고 입장료도 받지 않습니다. 이 기간에는 폭포 위 현수교까지 걸어 올라가야 합니다."],
            ["세금과 팁은 얼마나 붙나요?",
             "GST 5%와 QST 9.975%를 합쳐 14.975%가 붙고, 숙박에는 1박당 3.5%가 더 붙습니다. 팁은 세전 금액의 15%가 최소, 보통 18~20%입니다. 표시 가격에 1.35를 곱하면 팁까지 포함한 식당 결제액이 나옵니다."],
            ["올드 퀘벡 푸니쿨라는 얼마인가요?",
             "1회 7달러이고 현금만 받습니다. 117cm 미만 어린이는 무료이며, 9시~21시(성수기 22시) 운행합니다. 내려갈 때는 계단을 걸어도 5분이라 올라올 때만 타는 사람도 많습니다."],
        ],
    },
    {
        "slug": "karuizawa-shinkansen-outlet-1n2d-guide",
        "category": "일본",
        "navTitle": "가루이자와 1박2일 — 신칸센 6,130엔",
        "h1": "가루이자와 1박2일, <em>폭포와 온천</em> 사이",
        "seoTitle": "가루이자와 1박2일 — 신칸센 6,130엔·폭포 버스 720·온천 1,350 | 트립픽",
        "dek": "도쿄에서 1시간 10분, 지정석 6,130엔입니다. 시라이토 폭포는 버스 720엔, 톤보노유는 12월 1,350엔이고 아울렛은 10~19시입니다.",
        "desc": "가루이자와 1박2일 정리. 신칸센 왕복 12,260엔·1시간 10분, 폭포 버스 720·25분, 톤보노유 1,350, 아울렛 10~19시 무료, JR 도쿄 와이드패스 16,000 손익까지 2026-12-13 공식 확인.",
        "keywords": "가루이자와 1박2일, 도쿄 가루이자와 신칸센 요금, JR 도쿄 와이드패스 가루이자와, 시라이토 폭포 버스 720엔, 톤보노유 입욕료, 하르니레 테라스 가는 법, 가루이자와 아울렛 영업시간, 가루이자와 당일치기",
        "image": "images/v113/karuizawa-shinkansen-outlet-1n2d-guide.jpg",
        "ogImage": "images/og/v113-karuizawa-og.jpg",
        "imageAlt": "시라이토 폭포의 물줄기",
        "imageCredit": "사진: Σ64 / Wikimedia Commons, CC BY 4.0",
        "toolHub": "tokyo",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-neckpillow-rango", "cp-powerbank-spidy"],
        "related": [
            "tokyo-3n4d-course-budget", "tokyo-subway-pass-vs-suica-guide",
            "japan-shinkansen-jr-pass-guide", "japan-shinkansen-smart-ex-luggage-guide",
            "japan-winter-clothing", "tokyo-winter-illumination-yearend-guide",
        ],
        "ctaTitle": "가루이자와 1박",
        "ctaText": "가루이자와만 다녀오면 와이드패스(16,000엔)보다 신칸센 왕복(12,260엔)이 쌉니다. 닛코·가와구치코를 붙일 때만 패스를 보세요.",
        "fxNote": "2026-12-13 확인 · jreast.co.jp·ekitan.com·kkkg.co.jp(쿠사카루 교통)·seibubus.co.jp·hoshino-area.jp·karuizawa-psp.jp 기준 · 100엔 = 838원",
        "faq": [
            ["도쿄에서 가루이자와까지 신칸센 요금은요?",
             "지정석 6,130엔, 자유석 5,600엔으로 1시간 3분~1시간 18분입니다. e-티켓으로 사면 지정석이 200엔 할인되고, 왕복 12,260엔입니다."],
            ["JR 도쿄 와이드패스가 이득인가요?",
             "가루이자와 왕복만 하면 12,260엔이라 패스 16,000엔보다 3,740엔 쌉니다. 닛코나 가와구치코, GALA유자와를 3일 안에 함께 다닐 때만 패스가 이득입니다."],
            ["시라이토 폭포는 어떻게 가나요?",
             "가루이자와역 북口 2번 승강장에서 쿠사카루 교통 버스로 25분, 720엔입니다. 유료도로(시라이토 하이랜드웨이)를 지나지만 버스 요금에 포함되어 있고, 차로 가면 승용차 500엔을 냅니다."],
            ["톤보노유 입욕료는 얼마인가요?",
             "12~3월은 성인 1,350엔·어린이 800엔, 4~11월과 연말연시(12/29~1/3)는 1,550엔·1,050엔입니다. 10:00~22:00(마지막 입장 21:15)이고, 역에서 세이부 버스로 18분·500엔입니다."],
            ["당일치기로도 가능한가요?",
             "가능하지만 실제 관광 시간이 6시간 남짓입니다. 신칸센 왕복 12,260엔에 폭포 버스와 아울렛을 넣으면 13,700엔이고, 온천과 야경을 보려면 1박을 넣는 편이 만족도가 높습니다."],
        ],
    },
]

BACK = {
    # 몰타
    "italy-rome-florence-venice": ["malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    "rome-vatican-colosseum-booking-guide": ["malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    "italy-travel-tips-zlt-pickpocket-guide": ["malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    "rome-trevi-pantheon-spanish-steps-guide": ["malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    "venice-dolomites-northern-italy-course": ["malta-valletta-gozo-blue-lagoon-3n4d-guide"],
    # 알자스
    "paris-4n5d-budget": ["strasbourg-colmar-alsace-2n3d-guide"],
    "paris-metro-navigo-guide": ["strasbourg-colmar-alsace-2n3d-guide"],
    "paris-london-5n7d": ["strasbourg-colmar-alsace-2n3d-guide"],
    "paris-france-travel-tips-essentials-guide": ["strasbourg-colmar-alsace-2n3d-guide"],
    "paris-museum-pass-vs-individual-tickets-guide": ["strasbourg-colmar-alsace-2n3d-guide"],
    # 폴란드
    "eastern-europe-prague-vienna-budapest": ["poland-krakow-warsaw-auschwitz-3n4d-guide"],
    "europe-night-train-ryanair-guide": ["poland-krakow-warsaw-auschwitz-3n4d-guide"],
    "europe-shopping-tax-refund": ["poland-krakow-warsaw-auschwitz-3n4d-guide"],
    "europe-christmas-market-winter-course": ["poland-krakow-warsaw-auschwitz-3n4d-guide",
                                               "strasbourg-colmar-alsace-2n3d-guide"],
    # 캐나다
    "us-east-canada-10d": ["quebec-montreal-old-quebec-4n5d-guide"],
    "canada-banff-rockies-course": ["quebec-montreal-old-quebec-4n5d-guide"],
    "us-esta-application-guide": ["quebec-montreal-old-quebec-4n5d-guide"],
    "newyork-usa-travel-tips-tipping-guide": ["quebec-montreal-old-quebec-4n5d-guide"],
    "new-york-4n5d-course-budget": ["quebec-montreal-old-quebec-4n5d-guide"],
    # 가루이자와
    "tokyo-3n4d-course-budget": ["karuizawa-shinkansen-outlet-1n2d-guide"],
    "tokyo-subway-pass-vs-suica-guide": ["karuizawa-shinkansen-outlet-1n2d-guide"],
    "japan-shinkansen-jr-pass-guide": ["karuizawa-shinkansen-outlet-1n2d-guide"],
    "japan-shinkansen-smart-ex-luggage-guide": ["karuizawa-shinkansen-outlet-1n2d-guide"],
    "japan-winter-clothing": ["karuizawa-shinkansen-outlet-1n2d-guide"],
    "tokyo-winter-illumination-yearend-guide": ["karuizawa-shinkansen-outlet-1n2d-guide"],
    "tokyo-kamakura-enoshima-daytrip": ["karuizawa-shinkansen-outlet-1n2d-guide"],
    "tokyo-narita-skyliner-nex-bus-guide": ["karuizawa-shinkansen-outlet-1n2d-guide"],
    # 공통
    "europe-ees-etias-guide": ["malta-valletta-gozo-blue-lagoon-3n4d-guide",
                               "strasbourg-colmar-alsace-2n3d-guide",
                               "poland-krakow-warsaw-auschwitz-3n4d-guide"],
    "europe-pickpocket-tax-refund-guide": ["malta-valletta-gozo-blue-lagoon-3n4d-guide",
                                           "poland-krakow-warsaw-auschwitz-3n4d-guide"],
    "europe-train-eurail-vs-point": ["strasbourg-colmar-alsace-2n3d-guide",
                                     "poland-krakow-warsaw-auschwitz-3n4d-guide"],
    "travel-adapter-voltage-world-guide": ["malta-valletta-gozo-blue-lagoon-3n4d-guide",
                                           "poland-krakow-warsaw-auschwitz-3n4d-guide"],
    "travel-card-fees-comparison": ["quebec-montreal-old-quebec-4n5d-guide"],
    "jet-lag-adjustment-3day-plan-guide": ["quebec-montreal-old-quebec-4n5d-guide"],
}

EXTRA = {
    "malta-valletta-gozo-blue-lagoon-3n4d-guide": {"hub": "rome", "regions": ["long"], "tags": ["일정", "교통"], "stayRegions": []},
    "strasbourg-colmar-alsace-2n3d-guide": {"hub": "paris", "regions": ["long"], "tags": ["일정", "시즌·서류"], "stayRegions": []},
    "poland-krakow-warsaw-auschwitz-3n4d-guide": {"hub": "amsterdam", "regions": ["long"], "tags": ["일정", "교통"], "stayRegions": []},
    "quebec-montreal-old-quebec-4n5d-guide": {"hub": "newyork", "regions": ["long"], "tags": ["일정", "경비"], "stayRegions": []},
    "karuizawa-shinkansen-outlet-1n2d-guide": {"hub": "tokyo", "regions": ["jp"], "tags": ["일정", "온천"], "stayRegions": []},
}

HUB_TOP = {
    "rome": "malta-valletta-gozo-blue-lagoon-3n4d-guide",
    "paris": "strasbourg-colmar-alsace-2n3d-guide",
    "amsterdam": "poland-krakow-warsaw-auschwitz-3n4d-guide",
    "newyork": "quebec-montreal-old-quebec-4n5d-guide",
    "tokyo": "karuizawa-shinkansen-outlet-1n2d-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v113pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v113pre")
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
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v113pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v113pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v113pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v113pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        top = HUB_TOP.get(hub["slug"])
        if not top:
            continue
        guides = [x for x in (hub.get("guides") or []) if x != top]
        hub["guides"] = [top] + guides
        print(f"  허브 {hub['slug']}: {len(hub['guides'])}편")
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
