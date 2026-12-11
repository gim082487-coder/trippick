#!/usr/bin/env python3
"""v110: 신규 가이드 5편(434→439)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v110_guides.py

주제는 교통패스·카드 전용 글로, 기존 434편에 같은 주제의 단독 글이 0건인 곳이다.
  · 대만 이지카드 vs 아이패스 — 기존 대만 교통 글은 THSR·공항 MRT 중심
  · 방콕 BTS·MRT·래빗 — 기존 글은 공항 이동·투어 중심
  · 교토 지하철·버스 1일권 — 기존 글은 코스·버스투어 비교 중심
  · 후쿠오카 지하철 1일권·터치 — 기존 글은 유후인·다자이후 중심
  · 오사카 엔조이 에코 카드 — 기존 글은 주유패스·사철 패스 중심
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
        "slug": "taiwan-easycard-vs-ipass-comparison-guide",
        "category": "대만·괌",
        "navTitle": "이지카드 vs 아이패스 — 카드값 100·환불 20",
        "h1": "이지카드와 아이패스, <em>어느 쪽이 유리한가</em>",
        "seoTitle": "대만 이지카드 vs 아이패스 2026 — 카드값 NT$100·환불 20·공항 MRT 160 | 트립픽",
        "dek": "두 카드 모두 카드값 NT$100, 잔액 환불 수수료 NT$20입니다. 갈리는 것은 가오슝·타이중 혜택과 마오콩 곤돌라, 그리고 공항 MRT 160과 상시 할인 5·10·15%입니다.",
        "desc": "대만 이지카드·아이패스 비교. 카드값 NT$100(환불 불가)·잔액 환불 NT$20, 타이베이 MRT 20~65·상시 할인 5·10·15%(2026-01-03), 공항 MRT 160, 가오슝 20~60, THSR 자유석 불가까지 2026-12-11 확인.",
        "keywords": "대만 이지카드 아이패스 차이, 이지카드 가격, 아이패스 카드값, 이지카드 환불 수수료, 타이베이 MRT 상시 할인, 공항 MRT 160, 가오슝 MRT 요금, 타이중 버스 10km, 고속철도 자유석 카드",
        "image": "images/v110/taiwan-easycard-vs-ipass-comparison-guide.jpg",
        "ogImage": "images/og/v110-taiwan-og.jpg",
        "imageAlt": "아이패스 카드 뒷면",
        "imageCredit": "사진: Solomon203 / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "taipei",
        "tours": ["tw_g", "v78_taipei_yehliu_jiufen"],
        "essentials": ["tw-esim-lingsim-1d", "cp-adapter-nemotab", "cp-passport-reindeer"],
        "related": [
            "taiwan-transport-thsr-guide", "taipei-3n4d-course-budget",
            "taiwan-taipei-airport-mrt-vs-kuokuang-bus-guide", "kaohsiung-tainan-3n4d-course",
            "taiwan-taichung-sunmoonlake-2n3d-guide", "taipei-taiwan-travel-tips-essentials-guide",
        ],
        "ctaTitle": "타이베이 3박 기준",
        "ctaText": "카드값 100대만달러는 어느 쪽이든 같으니, 가오슝·타이중을 넣을지로 카드를 고르면 됩니다.",
        "fxNote": "2026-12-11 확인 · 이지카드·아이패스·타이베이 첩운공사·타오위안 첩운·THSR 기준 · 1대만달러 = 40.4875원",
        "faq": [
            ["이지카드와 아이패스 중 뭐가 더 유리한가요?",
             "타이베이 3박4일만 하면 요금은 똑같습니다. 둘 다 카드값 NT$100, MRT·버스·편의점 결제가 같습니다. 가오슝·타이중을 넣으면 아이패스가 충전·환불 창구를 찾기 쉽고, 마오콩 케이블카를 탈 계획이면 이지카드만 태그됩니다."],
            ["카드값 NT$100은 돌려받을 수 있나요?",
             "돌려받지 못합니다. 2026년 기준 일반 카드는 보증금이 아니라 카드값이고, 환불되는 것은 충전 잔액에서 수수료 NT$20을 뺀 금액입니다. 5회 이상 사용하고 3개월이 지나면 수수료가 면제되지만 카드값은 그대로 남습니다."],
            ["타이베이 MRT 20% 환급 제도가 아직 있나요?",
             "없습니다. 2026년 1월 3일부터 상시 할인이 개편되어 전월 11~20회 5%, 21~40회 10%, 41회 이상 15%입니다. 예전 20~30% 구간은 폐지됐고, 신용카드·애플페이 탑승은 집계에서 빠집니다."],
            ["공항 MRT는 얼마이고 몇 분 걸리나요?",
             "타이베이역–1·2터미널 모두 NT$160입니다. 직행은 2터미널 39분, 일반은 52분이고, 2025년 1월 2일부터 NT$150에서 160으로 올랐습니다. 1일권은 NT$320, 공항 왕복+시내 72시간권은 NT$600입니다."],
            ["고속철도 자유석을 카드로 탈 수 있나요?",
             "일반 이지카드·아이패스로는 탈 수 없습니다. 자동충전이 연결된 제휴 신용카드만 개찰구에 태그됩니다. 일반 카드는 표를 사야 하고, 타이베이–가오슝 자유석은 NT$1,445입니다."],
        ],
    },
    {
        "slug": "bangkok-bts-mrt-rabbit-card-fare-touch-guide",
        "category": "동남아",
        "navTitle": "BTS 래빗 vs MRT 터치 — 17~65밧",
        "h1": "방콕은 <em>카드가 두 개</em>입니다",
        "seoTitle": "방콕 BTS·MRT·래빗카드 2026 — 요금 17~65밧·터치 결제·환승 정리 | 트립픽",
        "dek": "BTS는 래빗카드 발급 120밧·1일권 150밧, MRT는 해외 신용카드 터치입니다. 블루 17~44밧, 공항철도 45밧이고 BTS↔MRT 환승 할인은 없습니다.",
        "desc": "방콕 BTS·MRT·래빗카드 정리. BTS 17~47밧(확장 65), 래빗 발급 120·1일권 150, MRT 블루 17~44·퍼플 14~42, 공항철도 15~45, EMV 터치 조건과 2027 공통요금까지 2026-12-11 확인.",
        "keywords": "방콕 BTS 요금, 래빗카드 가격, BTS 1일권 150밧, 방콕 MRT 요금, MRT 신용카드 터치, 공항철도 ARL 요금, BTS MRT 환승, 방콕 교통카드",
        "image": "images/v110/bangkok-bts-mrt-rabbit-card-fare-touch-guide.jpg",
        "ogImage": "images/og/v110-bangkok-og.jpg",
        "imageAlt": "방콕 BTS 승강장과 열차",
        "imageCredit": "사진: Vyacheslav Argenberg / Wikimedia Commons, CC BY 4.0",
        "toolHub": "bangkok",
        "tours": ["bangkok_floating_market", "bk_p1"],
        "essentials": ["th-esim-usimsa-1d", "cp-waterproof-sinji", "cp-umbrella-crocodile"],
        "related": [
            "bangkok-3n4d-course", "bangkok-airport-suvarnabhumi-vs-donmueang-transfer-guide",
            "bangkok-icon-siam-jodd-fairs-nightmarket-guide", "bangkok-thailand-travel-tips-scam-guide",
            "sea-grab-taxi-scam-guide", "thailand-cities-comparison-guide",
        ],
        "ctaTitle": "BTS 아속·나나 고정",
        "ctaText": "BTS 역 도보권에 잡으면 래빗카드 한 장으로 시내 이동이 끝나고, MRT는 카드 터치로 하루 한 번만 쓰면 됩니다.",
        "fxNote": "2026-12-11 확인 · BTS·BEM/MRTA·AERA1·태국 교통부 기준 · 1밧 = 39.5007원",
        "faq": [
            ["래빗카드로 MRT도 탈 수 있나요?",
             "안 됩니다. 래빗카드는 BTS 전용이고, MRT 블루·퍼플은 EMV 컨택리스 신용카드나 토큰으로 탑승합니다. 공항철도(ARL)도 래빗카드가 안 됩니다."],
            ["BTS 개찰구에서 신용카드 터치가 되나요?",
             "2026년 12월 현재 일반 신용카드로는 안 됩니다. BTS가 2027년 1월 1일 공통요금 시행에 맞춰 개찰구 326대 중 270대에 EMV 리더를 설치 중이고, 2026년 12월 15일부터 래빗 EMV 카드를 팝니다. 현재는 래빗카드·1일권·편도권만 됩니다."],
            ["BTS 1일권은 얼마이고 언제 이득인가요?",
             "150밧이고 그린라인에서만, 발권 당일 하루 무제한입니다. 환불은 안 됩니다. 편도 평균 30밧이면 4~5회부터 본전이고, 2~3회만 타면 래빗카드가 낫습니다."],
            ["MRT 요금은 얼마인가요?",
             "블루라인 17~44밧(2026년 7월 3일 조정), 퍼플라인 14~42밧, 핑크·옐로 모노레일 15~45밧입니다. 블루와 퍼플을 갈아타면 합산 최대 73밧입니다."],
            ["공항철도는 어떻게 결제하나요?",
             "수완나품–파야타이 45밧, 막까산 35밧이고 15~45밧 구간제입니다. 2025년 11월 8일부터 실물 신용카드 터치가 되고, 애플페이 같은 휴대폰 결제와 래빗카드는 안 됩니다."],
        ],
    },
    {
        "slug": "kyoto-subway-bus-1day-pass-fare-ic-guide",
        "category": "일본",
        "navTitle": "교토 1일권 — 1,100엔·버스 700엔 폐지",
        "h1": "교토 1일권, <em>700엔짜리는 없습니다</em>",
        "seoTitle": "교토 지하철·버스 1일권 1,100엔 — 버스 1일권 폐지·IC 비교 2026 | 트립픽",
        "dek": "버스 전용 1일권 700엔은 2023년 9월에 판매가 끝났습니다. 통합 1일권 1,100엔, 지하철 800엔, 버스 230엔으로 본전 5회를 계산했습니다.",
        "desc": "교토 교통 정리. 버스 1일권 700엔 폐지(2023-09-30), 지하철·버스 1일권 1,100·어린이 550, 지하철 1일권 800, 버스 230, 지하철 220~360, 이코카·스이카와 신용카드 불가까지 2026-12-11 확인.",
        "keywords": "교토 버스 1일권 폐지, 교토 지하철 버스 1일권 1100엔, 교토 지하철 1일권 800엔, 교토 시내버스 230엔, 교토 교통카드, 이코카 교토, 교토 버스 타는 법",
        "image": "images/v110/kyoto-subway-bus-1day-pass-fare-ic-guide.jpg",
        "ogImage": "images/og/v110-kyoto-og.jpg",
        "imageAlt": "교토 시내버스",
        "imageCredit": "사진: ドルフィン大佐 / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "kyoto",
        "tours": ["os_g", "osaka_kyoto_nara_small"],
        "essentials": ["jp-esim-usimsa-1d", "cp-adapter-nemotab", "cp-compress-urbantrip"],
        "related": [
            "kyoto-2n3d-course-budget", "kyoto-bustour-vs-diy",
            "kansai-airport-osaka-kyoto-transfer", "kyoto-kiyomizudera-fushimi-inari-course-guide",
            "kyoto-kinkakuji-ryoanji-nijo-course-guide", "japan-ic-card",
        ],
        "ctaTitle": "교토역·가라스마선 고정",
        "ctaText": "지하철역 도보권에 잡으면 버스 5회를 채우지 않아도 되어, 1일권 없이 이코카로 끝나는 날이 많아집니다.",
        "fxNote": "2026-12-11 확인 · 교토시 교통국 기준 · 100엔 = 838원",
        "faq": [
            ["교토 버스 1일권 700엔은 아직 있나요?",
             "없습니다. 2023년 9월 30일 판매가 끝났고, 이미 산 표도 2024년 3월 31일까지였습니다. 지금은 지하철·버스 1일권 1,100엔과 지하철 1일권 800엔만 있습니다."],
            ["지하철·버스 1일권은 얼마이고 하루 종일인가요?",
             "어른 1,100엔, 어린이 550엔입니다. 24시간권이 아니라 그날 하루이고, 개찰기에 처음 넣은 날짜가 인쇄됩니다. 시영 지하철·시버스와 교토버스·게이한버스·서일본JR버스 일부 구간까지 됩니다."],
            ["지하철 1일권 800엔은 언제 이득인가요?",
             "지하철만 4회 이상 탈 때입니다. 1구간 220엔이면 4회 880엔이라 이득이고, 3회 660엔이면 손해입니다. 버스를 한 번이라도 섞으면 통합권 1,100엔이 낫습니다."],
            ["교토 버스 요금과 결제 방식은?",
             "균일 구간 어른 230엔, 어린이 120엔입니다. 뒷문으로 타고 앞문에서 내리며 하차할 때 냅니다. 이코카·스이카는 승차·하차 양쪽에 태그하고, 신용카드·직불카드는 교토 버스·지하철에서 쓸 수 없습니다."],
            ["한국에서 가져온 스이카로 교토를 다닐 수 있나요?",
             "됩니다. 스이카·이코카·PASMO와 모바일 스이카 모두 교토 버스·지하철에서 태그됩니다. 할인은 없으니 하루 5회 이상 타는 날만 1일권으로 바꾸면 됩니다."],
        ],
    },
    {
        "slug": "fukuoka-subway-1day-pass-touch-fare-guide",
        "category": "일본",
        "navTitle": "후쿠오카 1일권 640엔 vs 카드 터치",
        "h1": "후쿠오카는 <em>카드 터치가 1일권</em>입니다",
        "seoTitle": "후쿠오카 지하철 1일권 640엔·카드 터치 상한 2026 — 공항 260엔 | 트립픽",
        "dek": "지하철 1일권은 640엔, 신용카드 터치는 하루 640엔 상한이 자동 적용됩니다. 공항–하카타 260엔·5분, 210~380엔 구간 요금까지 정리했습니다.",
        "desc": "후쿠오카 지하철 정리. 1일권 640·어린이 320, 신용카드 터치 1일 상한 640·월 12,570, 요금 210~380, 공항–하카타 260·5분, 공항철도 셔틀 10분, 가족권 800·1,000까지 2026-12-11 확인.",
        "keywords": "후쿠오카 지하철 1일권 640엔, 후쿠오카 신용카드 터치, 후쿠오카 공항 지하철, 하카타 텐진 210엔, 후쿠오카 교통카드, 하야카켄, 후쿠오카 가족권",
        "image": "images/v110/fukuoka-subway-1day-pass-touch-fare-guide.jpg",
        "ogImage": "images/og/v110-fukuoka-og.jpg",
        "imageAlt": "후쿠오카 지하철 1000계 열차",
        "imageCredit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "fukuoka",
        "tours": ["fk_g", "v73_fuk_airport_bus"],
        "essentials": ["jp-esim-usimsa-3d", "cp-passport-reindeer", "cp-luggagescale-homeplanet"],
        "related": [
            "fukuoka-2n3d-budget-course-guide", "fukuoka-travel-tips-local-guide",
            "fukuoka-dazaifu-yanagawa-nishitetsu-pass-guide", "fukuoka-yufuin-3n4d-course",
            "fukuoka-hakata-tenjin-shopping-taxfree-guide", "japan-ic-card",
        ],
        "ctaTitle": "하카타역 도보권",
        "ctaText": "공항–하카타가 5분이라, 하카타역에 잡으면 도착 첫날부터 지하철 1회로 숙소에 닿습니다.",
        "fxNote": "2026-12-11 확인 · 후쿠오카시 교통국 기준 · 100엔 = 838원",
        "faq": [
            ["후쿠오카 지하철 1일권을 꼭 사야 하나요?",
             "필수는 아닙니다. 신용카드 터치에 하루 640엔 상한이 자동 적용돼 1일권과 같은 값이 됩니다. 하루 3회 이상 타면 상한이 걸리고, 2회만 타면 정가만 나갑니다."],
            ["카드 터치 상한은 어떻게 적용되나요?",
             "같은 카드 번호와 같은 매체(실물 카드 또는 같은 폰)로 탄 경우에만 하루 640엔, 어린이·장애인 320엔이 상한입니다. 한 달 상한은 12,570엔이고, JR 지쿠히선은 적용되지 않습니다."],
            ["공항에서 하카타·텐진까지 얼마인가요?",
             "국제선 터미널에서 무료 셔틀로 국내선까지 10분 이동한 뒤 지하철을 탑니다. 공항–하카타 260엔·5분, 공항–텐진 260엔·11분입니다."],
            ["어떤 카드가 터치되나요?",
             "Visa·Mastercard·JCB·American Express·Diners Club·Discover·UnionPay 컨택리스 카드(신용·체크·선불)와 폰·워치가 됩니다. 일부 해외 체크·선불카드는 거절될 수 있으니 컨택리스 마크를 확인하세요."],
            ["가족권은 어떤 게 있나요?",
             "창구에서만 파는 패밀리페어권 800엔(어른 1+초등생 1)과 파미치카 1,000엔(어른 2까지+어린이)이 있습니다. 주말·공휴일·방학에는 초등학생 100엔 패스도 있습니다."],
        ],
    },
    {
        "slug": "osaka-metro-enjoy-eco-card-1day-pass-guide",
        "category": "일본",
        "navTitle": "오사카 엔조이 에코 — 평일 820·주말 620",
        "h1": "오사카 1일권, <em>주말엔 620엔</em>입니다",
        "seoTitle": "오사카 엔조이 에코 카드 820/620엔 — 본전·주유패스 비교 2026 | 트립픽",
        "dek": "엔조이 에코 카드는 평일 820엔·주말 620엔, 1구간 190엔이라 주말 4회면 본전입니다. 주유패스 3,500엔과 입장 3곳으로 비교했습니다.",
        "desc": "오사카 메트로 1일권 정리. 엔조이 에코 평일 820·주말 620·어린이 310, 요금 190~390, 유메시마 제외, 주유패스 3,500·2일 5,000, 시설 3곳 4,700엔 비교까지 2026-12-11 확인.",
        "keywords": "오사카 엔조이 에코 카드, 오사카 메트로 1일권 820엔, 주말 620엔, 오사카 주유패스 3500엔, 오사카 메트로 요금 190엔, 유메시마 제외, 오사카 1일권 본전",
        "image": "images/v110/osaka-metro-enjoy-eco-card-1day-pass-guide.jpg",
        "ogImage": "images/og/v110-osaka-og.jpg",
        "imageAlt": "오사카 메트로 미도스지선 열차",
        "imageCredit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "osaka",
        "tours": ["os_g", "osaka_kyoto_nara_small"],
        "essentials": ["osaka-amazing-pass", "jp-esim-lingsim-1d", "cp-powerbank-spidy"],
        "related": [
            "osaka-kyoto-3n4d", "osaka-kansai-airport-haruka-vs-rapit-guide",
            "osaka-kobe-nara-daytrip-guide", "osaka-hankyu-hanshin-pass-vs-icoca-guide",
            "osaka-travel-tips-mistake-prevention-guide", "osaka-amazing-pass",
        ],
        "ctaTitle": "우메다·난바 기준",
        "ctaText": "1구간 190엔짜리 이동이 많으면 카드가 손해라, 유료 시설 3곳을 도는 날에만 엔조이 에코나 주유패스를 꺼내세요.",
        "fxNote": "2026-12-11 확인 · Osaka Metro·스룻토KANSAI 기준 · 100엔 = 838원",
        "faq": [
            ["엔조이 에코 카드는 얼마인가요?",
             "평일 820엔, 토·일·공휴일 620엔, 어린이 310엔입니다. 메트로 전 노선(유메시마 제외)과 시티버스가 하루 무제한이고, 약 20곳에서 제시 할인이 됩니다."],
            ["주말 620엔은 어떻게 정해지나요?",
             "달력 기준입니다. 운행 다이어가 휴일이어도 평일이면 820엔짜리로 사야 합니다. 연말연시에는 적용일이 바뀔 수 있으니 구매 전에 Osaka Metro 공지를 확인하세요."],
            ["유메시마역도 탈 수 있나요?",
             "안 됩니다. 엔조이 에코 카드는 유메시마역을 제외한 메트로 전 노선과 시티버스만 됩니다. 유메시마는 ICOCA나 편도권으로 따로 타야 합니다."],
            ["주유패스와 무엇이 다른가요?",
             "주유패스 1일은 3,500엔이고 메트로·버스·시내 사철에 약 40곳 무료 입장이 붙습니다. 어린이 요금이 없고 QR로만 팔며, 3:00~다음 날 2:59가 하루입니다. 유료 시설 3곳이면 주유패스가 쌉니다."],
            ["교토·고베에 갈 때도 쓸 수 있나요?",
             "안 됩니다. 한큐·한신·게이한·난카이·긴테츠 직통 구간과 JR은 범위 밖입니다. 교토·고베 당일치기는 한큐·한신 패스나 JR 패스를 따로 사야 합니다."],
        ],
    },
]

BACK = {
    "taiwan-transport-thsr-guide": ["taiwan-easycard-vs-ipass-comparison-guide"],
    "taipei-3n4d-course-budget": ["taiwan-easycard-vs-ipass-comparison-guide"],
    "taiwan-taipei-airport-mrt-vs-kuokuang-bus-guide": ["taiwan-easycard-vs-ipass-comparison-guide"],
    "kaohsiung-tainan-3n4d-course": ["taiwan-easycard-vs-ipass-comparison-guide"],
    "taiwan-taichung-sunmoonlake-2n3d-guide": ["taiwan-easycard-vs-ipass-comparison-guide"],
    "taipei-taiwan-travel-tips-essentials-guide": ["taiwan-easycard-vs-ipass-comparison-guide"],
    "taipei-jiufen-shifen-pingxi-guide": ["taiwan-easycard-vs-ipass-comparison-guide"],
    "taiwan-lucky-land-5000-ntd-guide": ["taiwan-easycard-vs-ipass-comparison-guide"],
    "bangkok-3n4d-course": ["bangkok-bts-mrt-rabbit-card-fare-touch-guide"],
    "bangkok-airport-suvarnabhumi-vs-donmueang-transfer-guide": ["bangkok-bts-mrt-rabbit-card-fare-touch-guide"],
    "bangkok-icon-siam-jodd-fairs-nightmarket-guide": ["bangkok-bts-mrt-rabbit-card-fare-touch-guide"],
    "bangkok-thailand-travel-tips-scam-guide": ["bangkok-bts-mrt-rabbit-card-fare-touch-guide"],
    "sea-grab-taxi-scam-guide": ["bangkok-bts-mrt-rabbit-card-fare-touch-guide"],
    "thailand-cities-comparison-guide": ["bangkok-bts-mrt-rabbit-card-fare-touch-guide"],
    "bangkok-pattaya-3n5d-course-budget": ["bangkok-bts-mrt-rabbit-card-fare-touch-guide"],
    "bangkok-chatuchak-weekend-market-shopping-guide": ["bangkok-bts-mrt-rabbit-card-fare-touch-guide"],
    "kyoto-2n3d-course-budget": ["kyoto-subway-bus-1day-pass-fare-ic-guide"],
    "kyoto-bustour-vs-diy": ["kyoto-subway-bus-1day-pass-fare-ic-guide"],
    "kansai-airport-osaka-kyoto-transfer": ["kyoto-subway-bus-1day-pass-fare-ic-guide"],
    "kyoto-kiyomizudera-fushimi-inari-course-guide": ["kyoto-subway-bus-1day-pass-fare-ic-guide"],
    "kyoto-kinkakuji-ryoanji-nijo-course-guide": ["kyoto-subway-bus-1day-pass-fare-ic-guide"],
    "kyoto-travel-tips-crowd-avoidance-guide": ["kyoto-subway-bus-1day-pass-fare-ic-guide"],
    "osaka-kyoto-3n4d": ["kyoto-subway-bus-1day-pass-fare-ic-guide", "osaka-metro-enjoy-eco-card-1day-pass-guide"],
    "fukuoka-2n3d-budget-course-guide": ["fukuoka-subway-1day-pass-touch-fare-guide"],
    "fukuoka-travel-tips-local-guide": ["fukuoka-subway-1day-pass-touch-fare-guide"],
    "fukuoka-dazaifu-yanagawa-nishitetsu-pass-guide": ["fukuoka-subway-1day-pass-touch-fare-guide"],
    "fukuoka-yufuin-3n4d-course": ["fukuoka-subway-1day-pass-touch-fare-guide"],
    "fukuoka-hakata-tenjin-shopping-taxfree-guide": ["fukuoka-subway-1day-pass-touch-fare-guide"],
    "fukuoka-mojiko-shimonoseki-daytrip": ["fukuoka-subway-1day-pass-touch-fare-guide"],
    "osaka-kansai-airport-haruka-vs-rapit-guide": ["osaka-metro-enjoy-eco-card-1day-pass-guide"],
    "osaka-kobe-nara-daytrip-guide": ["osaka-metro-enjoy-eco-card-1day-pass-guide"],
    "osaka-hankyu-hanshin-pass-vs-icoca-guide": ["osaka-metro-enjoy-eco-card-1day-pass-guide"],
    "osaka-travel-tips-mistake-prevention-guide": ["osaka-metro-enjoy-eco-card-1day-pass-guide"],
    "osaka-amazing-pass": ["osaka-metro-enjoy-eco-card-1day-pass-guide"],
    "osaka-umeda-sky-hepfive-nightview-guide": ["osaka-metro-enjoy-eco-card-1day-pass-guide"],
    "osaka-dotonbori-shinsekai-night-food-guide": ["osaka-metro-enjoy-eco-card-1day-pass-guide"],
}

EXTRA = {
    "taiwan-easycard-vs-ipass-comparison-guide": {"hub": "taipei", "regions": ["tw"], "tags": ["교통", "패스"], "stayRegions": []},
    "bangkok-bts-mrt-rabbit-card-fare-touch-guide": {"hub": "bangkok", "regions": ["th"], "tags": ["교통", "패스"], "stayRegions": []},
    "kyoto-subway-bus-1day-pass-fare-ic-guide": {"hub": "kyoto", "regions": ["jp"], "tags": ["교통", "패스"], "stayRegions": []},
    "fukuoka-subway-1day-pass-touch-fare-guide": {"hub": "fukuoka", "regions": ["jp"], "tags": ["교통", "패스"], "stayRegions": []},
    "osaka-metro-enjoy-eco-card-1day-pass-guide": {"hub": "osaka", "regions": ["jp"], "tags": ["교통", "패스"], "stayRegions": []},
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v110pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v110pre")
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
    if not (DATA / "guide_extra.json.bak-v110pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v110pre")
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
