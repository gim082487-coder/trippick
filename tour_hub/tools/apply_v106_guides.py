#!/usr/bin/env python3
"""v106: 신규 가이드 5편(414→419)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v106_guides.py

주제는 기존 414편의 슬러그·seoTitle·키워드·본문을 전수 대조해 겹치지 않는 것으로 골랐다.
(브리프 예시 5주제 중 ④ 뉴질랜드 오클랜드·퀸스타운은 `newzealand-south-island-queenstown-milford`,
 ⑤ 포르투갈 리스본·포르투는 `lisbon-porto-4n5d-course` 가 이미 전용 글로 다루고 있고,
 ① LA 는 `la-las-vegas-grand-canyon-course`(미서부 6박7일)가 할리우드·유니버설·게티를 이미 담아 중복.
 ② 칸쿤·③ 모로코는 전용 글 0건이라 유지하고, 같은 기준(전용 글 0건·고검색량)으로
 페루(마추픽추 0건)·인도 골든트라이앵글(타지마할 0건)·요르단(페트라 0건)으로 교체했다.)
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
        "slug": "cancun-all-inclusive-isla-mujeres-5n7d-guide",
        "category": "미주",
        "navTitle": "칸쿤 5박7일 — 올인클루시브 1박 $405",
        "h1": "칸쿤 5박 7일, <em>1박 $405</em>에 올인클루시브",
        "seoTitle": "칸쿤 5박7일 2026 — 올인클루시브 1박 $405·이슬라 무헤레스 페리 798페소 | 트립픽",
        "dek": "인천–칸쿤은 직항이 없어 경유 포함 19시간 안팎입니다. 공항에서 호텔존은 ADO 170페소, 치첸이차는 697페소, 이슬라 무헤레스 페리는 왕복 798페소. 올인클루시브 1박 2인 시세 $405까지 2026년 12월 값으로 계산했습니다.",
        "desc": "칸쿤 5박7일 총정리. 직항 없음·경유 포함 평균 19시간, ADO 호텔존 170페소, R1 12~15페소, 치첸이차 697페소, 이슬라 무헤레스 페리 798페소, 올인클루시브 1박 2인 $405, 방문세 293페소, 2인 570만~810만 원. 2026-12-09 확인.",
        "keywords": "칸쿤 여행, 칸쿤 5박7일, 칸쿤 올인클루시브, 이슬라 무헤레스 페리, 치첸이차 입장료, 칸쿤 호텔존, 칸쿤 공항 버스, 툴룸 유적, 칸쿤 물가, 멕시코 무비자, 칸쿤 경비",
        "image": "images/v106/cancun-all-inclusive-isla-mujeres-5n7d-guide.jpg",
        "ogImage": "images/og/v106-cancun-og.jpg",
        "imageAlt": "칸쿤 호텔존 카리브 해변",
        "imageCredit": "사진: Luka Peternel / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-carrier-botn-20"],
        "related": ["guam-4n5d-course", "hawaii-oahu-5n7d-course", "saipan-3n4d-course-budget",
                    "maldives-resort-transfer-budget", "honeymoon-destinations-budget-guide",
                    "us-esta-application-guide"],
        "ctaTitle": "칸쿤 항공·투어",
        "ctaText": "직항이 없어 경유지에서 하루가 갈립니다. 항공을 먼저 확정하고 올인클루시브 5박을 붙이세요.",
        "fxNote": "2026-12-09 확인 · INAH·CULTUR 유카탄·ADO·Ultramar·Visitax / 1페소=66.33원·1달러=1,319원(2026-12-09 00:02 UTC)",
        "faq": [
            ["인천–칸쿤 직항이 있나요?",
             "없습니다. 로스앤젤레스 15시간 41분, 달라스 15시간 42분이 순수 비행시간 최단이고, 환승 대기를 포함하면 평균 19시간 12분(LAX)입니다. 애틀랜타 경유는 비행 16시간 25분에 미국 입국 심사와 재수속이 붙어 18~20시간을 잡아야 합니다."],
            ["공항에서 호텔존까지 얼마인가요?",
             "ADO 버스가 푼타칸쿤까지 170페소(약 1만 1,300원)·45분이고 하루 9편입니다. 시내 ADO 터미널행은 150페소이고, 호텔존 안에서는 R1·R2 버스가 12~15페소(현금)입니다. 2026년 9월 29일부터 새 MOBI 버스는 18페소에 카드로 탑니다."],
            ["치첸이차 입장료와 시간은?",
             "2026년 3월 27일부터 단일권으로 외국인 성인 697페소(약 4만 6,200원)입니다. 08:00에 열고 입장 마감은 15:00~16:00로 안내가 갈리니 15시 전에 도착하세요. 금요일이 아니라면 야간 '쿠쿨칸의 밤'은 1,163페소입니다."],
            ["이슬라 무헤레스 페리는 얼마인가요?",
             "2026년 11월 26일부터 울트라마르 성인 편도 399페소·왕복 798페소(약 5만 3,000원)입니다. 어린이 320/640페소이고 환경정화료 36.56페소가 따로 붙습니다. 푸에르토 후아레스에서 20분, 05:30~23:00 하루 28편입니다."],
            ["올인클루시브는 하루에 얼마를 잡아야 하나요?",
             "2026년 12월 1일 기준 칸쿤 40곳의 1박 2인 중위값이 405달러(약 53만 4,000원)입니다. 12월 5~12일은 503달러로 싸고, 12월 26일~1월 2일은 1,002달러로 74% 비쌉니다. 4성급 얼리 디셈버는 190~210달러 선입니다."],
        ],
    },
    {
        "slug": "morocco-marrakech-fes-sahara-6n8d-guide",
        "category": "유럽·장거리",
        "navTitle": "모로코 6박8일 — 사하라 3일 €70",
        "h1": "모로코 6박 8일, <em>사하라 3일 €70</em>부터",
        "seoTitle": "모로코 6박8일 2026 — 사하라 3일 €70·마라케시–페즈 기차 260디람 | 트립픽",
        "dek": "한국 여권은 90일 무비자, 인천–카사블랑카는 경유 포함 20시간 안팎입니다. 카사블랑카–마라케시 기차 2시간 54분(120~160디람), 마라케시–페즈 7시간 2분(260디람), 사하라 3일 2박 공유 투어 €70. 12월 값으로 6박 8일을 짰습니다.",
        "desc": "모로코 6박8일 총정리. 90일 무비자, 인천–카사블랑카 20시간 30분(경유), ONCF 카사블랑카–마라케시 120~160디람, 마라케시–페즈 260디람, 사하라 3일 €70~120, 마조렐 170디람, 2인 400만~550만 원. 2026-12-09 확인.",
        "keywords": "모로코 여행, 모로코 6박8일, 마라케시 여행, 페즈 메디나, 사하라 사막 투어, 메르주가, 제마엘프나, 마조렐 정원, 셰프샤우엔, ONCF 기차, 모로코 무비자, 모로코 경비",
        "image": "images/v106/morocco-marrakech-fes-sahara-6n8d-guide.jpg",
        "ogImage": "images/og/v106-morocco-og.jpg",
        "imageAlt": "해질녘 마라케시 제마엘프나 광장",
        "imageCredit": "사진: Herokk / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-sleepmask-slipfit"],
        "related": ["egypt-cairo-luxor-tour-guide", "turkey-istanbul-cappadocia-guide",
                    "spain-andalusia-seville-granada", "dubai-stopover-3n4d-guide",
                    "overseas-trip-budget-tiers-guide", "visa-free-stay-duration-guide"],
        "ctaTitle": "카사블랑카 항공·사하라 투어",
        "ctaText": "왕복 20시간이 넘는 노선이라 출발 요일이 일정을 정합니다. 항공 확정 뒤 사하라 투어 날짜를 맞추세요.",
        "fxNote": "2026-12-09 확인 · ONCF·CTM·모로코 문화부 매표·Jardin Majorelle / 1디람=129.62원",
        "faq": [
            ["모로코는 무비자로 갈 수 있나요?",
             "네, 관광 목적 90일 무비자입니다(사증면제협정). 여권은 6개월 이상 남아야 하고, 디람은 반출이 엄격히 통제되니 남은 돈은 공항에서 재환전하세요. 환전증명서도 보관해야 합니다."],
            ["카사블랑카에서 마라케시까지 기차는 얼마인가요?",
             "ONCF 알 아틀라스가 2시간 54분에 닿고 2등석 120~160디람(약 1만 5,500~2만 700원)입니다. 하루 15편 안팎으로 06:36~23:10에 떠납니다. 마라케시–페즈는 7시간 2분·2등 260디람, 1등 350디람입니다."],
            ["사하라 투어는 얼마이고 무엇이 포함되나요?",
             "마라케시 출발 메르주가 3일 2박 공유 상품이 €70(700디람)부터이고, 1인실·개인 텐트 €95, 에어컨 개인 텐트 €120입니다. 미니버스, 다데스 호텔 1박, 사막 캠프 1박, 조식 2회·석식 2회, 낙타 1시간이 포함되고 점심과 팁은 별도입니다."],
            ["마라케시에서 꼭 봐야 할 곳의 입장료는?",
             "마조렐 정원 170디람(온라인 전용·시간 지정), 바히아 궁전·사디안 무덤·엘 바디 100디람, 벤 유세프 마드라사 50디람, 르 자르댕 스크레 100디람입니다. 여섯 곳을 다 보면 1인 620디람 안팎입니다."],
            ["에사우이라와 셰프샤우엔은 어떻게 가나요?",
             "에사우이라행 버스는 3시간·CTM 105디람부터, 셰프샤우엔은 페즈에서 4시간 10분~4시간 50분·145디람부터입니다. 기차는 없고 하루 3~5편이라 2~3일 전에 예약하는 편이 안전합니다."],
        ],
    },
    {
        "slug": "peru-lima-cusco-machu-picchu-5n7d-guide",
        "category": "미주",
        "navTitle": "페루 5박7일 — 마추픽추 152솔",
        "h1": "페루 5박 7일, <em>마추픽추 152솔</em>",
        "seoTitle": "페루 5박7일 2026 — 마추픽추 152솔·기차 $62·쿠스코 관광권 130솔 | 트립픽",
        "dek": "인천–리마는 직항이 없어 21시간 40분(LAX 경유)이 최단입니다. 마추픽추는 152솔에 안데스 보전료 11솔, 올얀타이탐보–아구아스칼리엔테스 기차는 $62부터. 쿠스코 3,399m 고도까지 넣어 5박 7일을 계산했습니다.",
        "desc": "페루 5박7일 총정리. 직항 없음·최단 21시간 40분(LAX), 리마 공항버스 20솔, 마추픽추 152솔+보전료 11솔(2026-11-14~12-31 면제), 기차 $62, 버스 $24, 쿠스코 관광권 130솔, 2인 570만~770만 원. 2026-12-09 확인.",
        "keywords": "페루 여행, 마추픽추 입장료, 쿠스코 여행, 리마 여행, 페루 5박7일, 마추픽추 기차, 올얀타이탐보, 쿠스코 관광권, 페루 무비자, 잉카레일, 페루 경비, 고도병",
        "image": "images/v106/peru-lima-cusco-machu-picchu-5n7d-guide.jpg",
        "ogImage": "images/og/v106-peru-og.jpg",
        "imageAlt": "마추픽추 유적 전경",
        "imageCredit": "사진: Diego Delso / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": ["egypt-cairo-luxor-tour-guide", "new-york-4n5d-course-budget",
                    "jet-lag-adjustment-3day-plan-guide", "overseas-sick-hospital-insurance-claim",
                    "travel-insurance-guide", "solo-travel-safety-photo-tips-guide"],
        "ctaTitle": "리마·쿠스코 항공·마추픽추 입장",
        "ctaText": "마추픽추는 날짜·회로·입장 시각이 지정됩니다. 항공을 먼저 잡고 60일 전에 입장권과 기차를 함께 확정하세요.",
        "fxNote": "2026-12-09 확인 · 페루 문화부(RM 284-2025-MC·tuboleto)·COSITUC·PeruRail·Inca Rail·SERNANP / 1솔=380.08원",
        "faq": [
            ["페루는 무비자로 갈 수 있나요?",
             "네, 관광 목적 90일 무비자입니다(사증면제협정). 여권은 도착일 기준 6개월 이상 남아야 하고, 1년에 최대 183일까지만 체류할 수 있습니다. 입국 도장이 생략되니 이민청 사이트에서 부여된 체류일수를 확인하세요."],
            ["마추픽추 입장료는 얼마인가요?",
             "외국인 성인 일반 회로가 152솔(약 5만 7,800원)이고 안데스 보전료 11솔이 붙습니다. 다만 2026년 11월 14일~12월 31일은 보전료가 면제되고 2027년 1월 1일부터 다시 받습니다. 산악 루트(와이나픽추·마추픽추산)는 별도 상위 요금입니다."],
            ["기차와 버스는 얼마인가요?",
             "올얀타이탐보–아구아스칼리엔테스 기차가 편도 62달러(PeruRail Expedition·Inca Rail Voyager)부터이고 1시간 22분~1시간 45분입니다. 아구아스칼리엔테스에서 유적 입구까지 버스는 편도 12달러·왕복 24달러, 25~30분입니다."],
            ["쿠스코 관광권은 사야 하나요?",
             "성스러운 계곡과 시내 유적을 함께 보면 통합권 130솔(16곳·10일)이 이득입니다. 계곡만 보면 부분권 70솔(2일)로 충분하고, 사크사이우아만 일대만 보면 70솔(1일)입니다. 마추픽추는 어느 관광권에도 포함되지 않습니다."],
            ["고도는 어떻게 대비하나요?",
             "쿠스코 광장이 3,399m입니다. 도착 첫날은 계단을 피하고 물을 자주 마시며, 리마에서 하루 적응한 뒤 쿠스코로 올라가는 순서가 안전합니다. 두통이 심하면 코카차보다 휴식과 산소가 먼저입니다."],
        ],
    },
    {
        "slug": "india-golden-triangle-delhi-agra-jaipur-5n7d-guide",
        "category": "유럽·장거리",
        "navTitle": "인도 골든트라이앵글 5박7일 — 타지마할 1,100루피",
        "h1": "인도 골든트라이앵글 5박 7일, <em>타지마할 1,100루피</em>",
        "seoTitle": "인도 골든트라이앵글 5박7일 2026 — 타지마할 1,100루피·e비자 $25 | 트립픽",
        "dek": "인천–델리 직항은 8시간 45분, 전자비자는 30일 $25입니다. 타지마할 1,100루피에 본묘 200루피, 아그라포트 650루피, 자이푸르 암베르 1,000루피. 델리–아그라 1시간 40분 기차까지 넣어 5박 7일을 계산했습니다.",
        "desc": "인도 골든트라이앵글 5박7일. 인천–델리 직항 8시간 45분, e비자 30일 $25(+3%), 공항철도 64루피, 타지마할 1,100+200루피(금 휴관), 아그라포트 650, 암베르 1,000·하와마할 600루피, 2인 350만~480만 원. 2026-12-09 확인.",
        "keywords": "인도 여행, 골든트라이앵글, 타지마할 입장료, 델리 여행, 아그라 여행, 자이푸르 여행, 인도 전자비자, 암베르 포트, 하와마할, 인도 기차, 인도 경비, 12월 인도",
        "image": "images/v106/india-golden-triangle-delhi-agra-jaipur-5n7d-guide.jpg",
        "ogImage": "images/og/v106-india-og.jpg",
        "imageAlt": "타지마할",
        "imageCredit": "사진: Yann; edited by King of Hearts / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-sleepmask-slipfit"],
        "related": ["egypt-cairo-luxor-tour-guide", "entry-immigration-guide",
                    "overseas-card-dcc-atm-tips-guide", "jet-lag-adjustment-3day-plan-guide",
                    "visa-free-stay-duration-guide", "parents-family-travel-tips-guide"],
        "ctaTitle": "델리 항공·타지마할 투어",
        "ctaText": "타지마할은 금요일 휴관이고 오전이 덜 붐빕니다. 항공과 기차를 먼저 잡고 아그라 날짜를 금요일 피해서 넣으세요.",
        "fxNote": "2026-12-09 확인 · 인도 e비자 공식 요금표(2026-09-08)·타지마할 공식·인도철도·DMRC / 1루피=14.23원",
        "faq": [
            ["인도 전자비자는 얼마인가요?",
             "한국 여권 30일 e-투어리스트 비자가 7월~3월 $25, 4~6월 $10이고 3% 은행 수수료가 붙습니다. 1년 $40, 5년 $200입니다. 도착 4일 전까지, 최대 120일 전에 indianvisaonline.gov.in에서 신청합니다."],
            ["타지마할 입장료와 휴관일은?",
             "외국인 1,100루피(약 1만 5,650원)에 본묘 내부는 200루피를 더 냅니다. 15세 미만은 무료, 온라인 예매는 50루피 할인됩니다. 금요일은 휴관이고 일출 30분 전에 열어 일몰 30분 전에 닫습니다."],
            ["델리에서 아그라까지 어떻게 가나요?",
             "가티만 익스프레스가 하즈라트 니자무딘 08:10→아그라 칸트 09:50, 1시간 40분이고 체어카 770루피·이그제큐티브 1,495루피입니다. 금요일은 운휴입니다. 반데 바라트 22470은 06:00→07:40, 605루피이고 월요일이 없습니다."],
            ["인도 12월 날씨와 주의점은?",
             "델리 아침은 안개로 기차와 항공이 지연되는 때가 있습니다. 출국편이 오전이면 전날 밤 델리로 돌아오는 일정이 안전합니다. 물은 밀봉 생수만 마시고, 길에서 파는 얼음·생과일은 피하세요."],
            ["자이푸르 입장료는 올랐다던데요?",
             "라자스탄 주가 2026년 1월 1일부터 올렸습니다. 암베르 1,000루피, 하와마할·잔타르만타르·알버트홀·나하르가르 각 600루피, 시티팰리스 700루피이고 주 전체 10일 통합권은 5,500루피입니다. 매표소·포털 값이 갈리는 경우가 있어 현장에서 확인하세요."],
        ],
    },
    {
        "slug": "jordan-amman-petra-wadi-rum-5n7d-guide",
        "category": "유럽·장거리",
        "navTitle": "요르단 5박7일 — 요르단패스 70디나르",
        "h1": "요르단 5박 7일, <em>패스 70디나르</em>로 페트라까지",
        "seoTitle": "요르단 5박7일 2026 — 요르단패스 70디나르·페트라 50디나르 | 트립픽",
        "dek": "한국 여권은 도착비자 40디나르이고, 요르단패스를 입국 전에 사면 2박 이상 체류 조건으로 비자료가 면제됩니다. 페트라 1일 50디나르, 와디럼 지프 2시간 35디나르, 페트라 바이 나이트 30디나르. 5박 7일로 계산했습니다.",
        "desc": "요르단 5박7일 총정리. 도착비자 40디나르·요르단패스 70/75/80, 페트라 50·55·60디나르(당일 90), 와디럼 입장 5·지프 35~50디나르, JETT 버스 10~11디나르, 페트라 바이 나이트 30디나르, 2인 430만~560만 원. 2026-12-09 확인.",
        "keywords": "요르단 여행, 요르단패스, 페트라 입장료, 와디럼 지프투어, 암만 여행, 페트라 바이 나이트, 요르단 비자, 사해 여행, JETT 버스, 요르단 경비, 5박7일",
        "image": "images/v106/jordan-amman-petra-wadi-rum-5n7d-guide.jpg",
        "ogImage": "images/og/v106-jordan-og.jpg",
        "imageAlt": "페트라 알카즈네",
        "imageCredit": "사진: Vyacheslav Argenberg / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-sleepmask-slipfit"],
        "related": ["egypt-cairo-luxor-tour-guide", "dubai-stopover-3n4d-guide",
                    "turkey-istanbul-cappadocia-guide", "travel-insurance-guide",
                    "visa-free-stay-duration-guide", "overseas-trip-budget-tiers-guide"],
        "ctaTitle": "암만 항공·페트라 투어",
        "ctaText": "요르단패스는 입국 전에 사야 비자료가 면제됩니다. 항공 확정 후 2박 이상 체류로 날짜를 맞추세요.",
        "fxNote": "2026-12-09 확인 · jordanpass.jo·페트라개발청·JETT·Sariyah·Land Transport Regulatory Commission / 1디나르=1,862원",
        "faq": [
            ["요르단 비자는 어떻게 받나요?",
             "한국 여권은 무비자 대상이 아니라 공항에서 도착비자 40디나르를 받습니다(2026년 2월 8일부터 체류 3개월). 요르단패스를 입국 전에 사면 2박(3일) 이상 체류 조건으로 비자료가 면제되지만, 패스로 받는 체류는 1개월입니다."],
            ["요르단패스는 사는 게 이득인가요?",
             "비자 40디나르+페트라 1일 50디나르가 90디나르인데, 패스 1일권이 70디나르라 20디나르 이득입니다. 2일권 75, 3일권 80디나르이고 와디럼 입장료 5디나르와 40곳 이상이 포함됩니다. 페트라 바이 나이트는 포함되지 않습니다."],
            ["페트라는 며칠이 적당한가요?",
             "하루는 최소이고, 둘째 날 오전을 더 쓰면 수도원까지 오를 수 있습니다. 1일 50, 2일 55, 3일 60디나르로 연속일 기준입니다. 요르단에 숙박하지 않는 당일 방문자는 90디나르입니다."],
            ["와디럼은 얼마인가요?",
             "입장료 5디나르(패스 포함)이고 지프 투어는 2시간 35~50디나르(차량), 반나절 45~65, 종일 65~90디나르입니다. 캠프 1박은 하프보드 25~45디나르부터입니다. 와디무사에서 럼버스 10디나르, 택시 40~60디나르입니다."],
            ["암만 공항에서 시내는 어떻게 나가나요?",
             "사리야 익스프레스 버스가 3.40디나르로 7th Circle이나 북부 버스터미널까지 45~60분입니다. 공항 택시는 중심가 21.5디나르, 북부 지역 26디나르 고정요금입니다. 심야 도착이면 택시가 안전합니다."],
        ],
    },
]

BACK = {
    "guam-4n5d-course": ["cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    "hawaii-oahu-5n7d-course": ["cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    "saipan-3n4d-course-budget": ["cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    "maldives-resort-transfer-budget": ["cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    "honeymoon-destinations-budget-guide": ["cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    "us-esta-application-guide": ["cancun-all-inclusive-isla-mujeres-5n7d-guide"],
    "egypt-cairo-luxor-tour-guide": ["morocco-marrakech-fes-sahara-6n8d-guide",
                                     "peru-lima-cusco-machu-picchu-5n7d-guide",
                                     "india-golden-triangle-delhi-agra-jaipur-5n7d-guide",
                                     "jordan-amman-petra-wadi-rum-5n7d-guide"],
    "turkey-istanbul-cappadocia-guide": ["morocco-marrakech-fes-sahara-6n8d-guide",
                                         "jordan-amman-petra-wadi-rum-5n7d-guide"],
    "spain-andalusia-seville-granada": ["morocco-marrakech-fes-sahara-6n8d-guide"],
    "dubai-stopover-3n4d-guide": ["morocco-marrakech-fes-sahara-6n8d-guide",
                                  "jordan-amman-petra-wadi-rum-5n7d-guide"],
    "overseas-trip-budget-tiers-guide": ["morocco-marrakech-fes-sahara-6n8d-guide",
                                         "jordan-amman-petra-wadi-rum-5n7d-guide"],
    "visa-free-stay-duration-guide": ["morocco-marrakech-fes-sahara-6n8d-guide",
                                      "india-golden-triangle-delhi-agra-jaipur-5n7d-guide",
                                      "jordan-amman-petra-wadi-rum-5n7d-guide"],
    "new-york-4n5d-course-budget": ["peru-lima-cusco-machu-picchu-5n7d-guide"],
    "jet-lag-adjustment-3day-plan-guide": ["peru-lima-cusco-machu-picchu-5n7d-guide",
                                           "india-golden-triangle-delhi-agra-jaipur-5n7d-guide"],
    "overseas-sick-hospital-insurance-claim": ["peru-lima-cusco-machu-picchu-5n7d-guide"],
    "travel-insurance-guide": ["peru-lima-cusco-machu-picchu-5n7d-guide",
                               "jordan-amman-petra-wadi-rum-5n7d-guide"],
    "entry-immigration-guide": ["india-golden-triangle-delhi-agra-jaipur-5n7d-guide"],
    "overseas-card-dcc-atm-tips-guide": ["india-golden-triangle-delhi-agra-jaipur-5n7d-guide"],
    "solo-travel-safety-photo-tips-guide": ["peru-lima-cusco-machu-picchu-5n7d-guide"],
    "parents-family-travel-tips-guide": ["india-golden-triangle-delhi-agra-jaipur-5n7d-guide"],
}

EXTRA = {
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": {"hub": None, "regions": ["long"], "tags": ["올인클루시브", "5박7일"], "stayRegions": []},
    "morocco-marrakech-fes-sahara-6n8d-guide": {"hub": None, "regions": ["long"], "tags": ["사하라", "6박8일"], "stayRegions": []},
    "peru-lima-cusco-machu-picchu-5n7d-guide": {"hub": None, "regions": ["long"], "tags": ["마추픽추", "5박7일"], "stayRegions": []},
    "india-golden-triangle-delhi-agra-jaipur-5n7d-guide": {"hub": None, "regions": ["long"], "tags": ["골든트라이앵글", "5박7일"], "stayRegions": []},
    "jordan-amman-petra-wadi-rum-5n7d-guide": {"hub": None, "regions": ["long"], "tags": ["페트라", "5박7일"], "stayRegions": []},
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v106pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v106pre")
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
    if not (DATA / "guide_extra.json.bak-v106pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v106pre")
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
