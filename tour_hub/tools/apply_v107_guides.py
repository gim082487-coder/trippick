#!/usr/bin/env python3
"""v107: 신규 가이드 5편(419→424)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v107_guides.py

주제는 기존 419편의 슬러그·seoTitle·키워드·본문을 전수 대조해 겹치지 않는 고단가(보험·법률·비자·숙박·세금)
주제로 골랐다. 브리프의 후보 5선은 모두 기존 전용 글이 있어 교체했다.
(① 비즈니스석 마일리지 → `airplane-seat-upgrade-mileage-lounge-guide`,
 ② 결항·지연 보상 → `flight-delay-card-lost-emergency`·`airline-ticket-cancellation-refund-fee-guide`,
 ③ 워홀·장기체류 보험 → `long-stay-working-holiday-travel-insurance-guide`,
 ④ 면세 한도·자진신고 → `korea-customs-duty-free-limit-guide`,
 ⑤ ATM·DCC → `overseas-card-dcc-atm-tips-guide`·`overseas-card-payment-exchange-rate-guide`)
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
        "slug": "overseas-accident-liability-police-report-guide",
        "category": "준비물·경비",
        "navTitle": "해외 사고·배상책임 — 경찰 신고와 청구",
        "h1": "해외에서 사고, <em>경찰 신고서</em>가 없으면 보험도 없다",
        "seoTitle": "해외 사고 대처 2026 — 경찰 신고·배상책임 보험·영사 조력 범위 | 트립픽",
        "dek": "호텔 파손부터 도보 교통사고까지, 현지에서 먼저 받아야 하는 서류와 여행자보험 배상책임의 보장·제외 범위를 정리했습니다.",
        "desc": "해외 사고 대처 총정리. 10개국 경찰·구급 번호, 경찰 신고서 6항목, 여행자보험 배상책임 보장·제외(가족·렌터카·업무), 영사 조력 범위, 청구 서류와 예상 비용. 2026-12-09 확인.",
        "keywords": "해외 사고, 여행자보험 배상책임, 경찰 신고서, 영사안전콜센터, 해외 교통사고, 호텔 파손 배상, 휴대품 도난 보험, 해외 구금 영사 조력, 배상책임 보장 제외",
        "image": "images/v107/overseas-accident-liability-police-report-guide.jpg",
        "ogImage": "images/og/v107-accident-og.jpg",
        "imageAlt": "도쿄의 경찰 파출소(고반)",
        "imageCredit": "사진: Haydn Blackey / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-carrier-botn-20"],
        "related": ["flight-delay-card-lost-emergency", "passport-phone-lost-emergency",
                    "travel-insurance-guide", "overseas-sick-hospital-insurance-claim",
                    "overseas-rental-car-deposit-insurance-guide", "solo-travel-safety-photo-tips-guide"],
        "ctaTitle": "사고 대비는 보험과 서류로",
        "ctaText": "여행자보험 증권의 배상책임 한도와 긴급지원 번호를 출국 전에 확인하세요.",
        "fxNote": "2026-12-09 확인 · 외교부 해외안전여행·영사안전콜센터·손해보험사 약관 안내 기준",
        "faq": [
            ["여행자보험이 있는데 경찰 신고를 안 하면 어떻게 되나요?",
             "휴대품 도난과 배상책임은 사고 증명이 없으면 청구가 반려됩니다. 신고서 원본을 당일 받지 못해도 접수번호와 담당자 연락처를 남겨 두면 보험사가 사고 사실을 확인해 접수를 열어 줍니다."],
            ["호텔이 파손 보상금을 현금으로 요구합니다.",
             "손해내역서와 수리 견적서를 먼저 요청하세요. 금액 근거가 없으면 지급하지 말고 경찰 신고 후 보험사에 위임하는 편이 안전합니다. 카드 보증금(디파짓)으로 처리하면 정산 영수증이 남아 나중에 다투기 쉽습니다."],
            ["렌터카 사고도 배상책임 보험으로 보상되나요?",
             "아닙니다. 차량·선박·항공기를 운행하다 생긴 손해는 여행자보험 배상책임에서 제외됩니다. 렌터카의 CDW(차량손해면책)와 대인·대물 담보로 처리해야 하며, 인수할 때 차량 네 모서리를 영상으로 남겨 두세요."],
            ["영사관이 병원비나 벌금을 대신 내주나요?",
             "아닙니다. 공관은 병원·통역 안내, 가족 통보, 변호사 명단 제공까지 돕고 비용 대납은 하지 않습니다. 치료비는 보험사 해외 긴급지원센터에 먼저 연락해 지급 절차를 확인하세요."],
            ["해외에서 구금되면 가족에게 어떻게 알리나요?",
             "경찰에 'I want to notify the Korean Embassy'라고 요청하세요. 가족은 영사안전콜센터 02-3210-0404(해외 +82-2-3210-0404)로 확인할 수 있고, 공관은 접견과 변호사 명단 제공을 지원합니다."],
        ],
    },
    {
        "slug": "working-holiday-visa-countries-application-guide",
        "category": "준비물·경비",
        "navTitle": "워킹홀리데이 12개국 — 나이·쿼터·비용",
        "h1": "워킹홀리데이, <em>나이와 쿼터</em>가 먼저입니다",
        "seoTitle": "워킹홀리데이 12개국 2026 — 나이·쿼터·비자 수수료·자금 증빙 | 트립픽",
        "dek": "호주 AU$840, 캐나다 CAD 287.75, 영국 £340+IHS. 나라별 나이 상한과 쿼터, 신청 방식, 첫 달 비용을 한 표로 비교했습니다.",
        "desc": "워킹홀리데이 12개국 비교. 호주 18~35세 AU$840, 캐나다 10,239명 CAD 287.75, 일본 18~25세 무료, 영국 £340+IHS. 신청 방식·자금 증빙·세금·첫 달 비용 2026-12-09 확인.",
        "keywords": "워킹홀리데이, 워홀 국가 비교, 워홀 나이, 호주 워킹홀리데이 비용, 캐나다 IEC 추첨, 일본 워홀 18~25세, 영국 YMS, 워홀 자금 증빙, 워홀 보험",
        "image": "images/v107/working-holiday-visa-countries-application-guide.jpg",
        "ogImage": "images/og/v107-workingholiday-og.jpg",
        "imageAlt": "시드니 오페라하우스와 하버브리지",
        "imageCredit": "사진: DXR / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-carrier-28-swissmil", "cp-adapter-nemotab", "cp-luggagescale-homeplanet"],
        "related": ["long-stay-working-holiday-travel-insurance-guide", "passport-application-guide",
                    "visa-free-stay-duration-guide", "travel-card-fees-comparison",
                    "overseas-trip-budget-tiers-guide", "first-overseas-trip-preparation-guide"],
        "ctaTitle": "워홀 항공·숙소 먼저 잡기",
        "ctaText": "추첨·접수 일정이 정해지면 항공과 첫 2주 숙소를 먼저 확보하세요.",
        "fxNote": "2026-12-09 확인 · 외교부 워킹홀리데이 인포센터·각국 이민국 안내 기준",
        "faq": [
            ["나이 기준은 신청일인가요, 입국일인가요?",
             "대부분 신청 시점 나이로 심사합니다. 캐나다는 초청(ITA)을 받은 시점 기준이라 풀 등록만 하고 기다리다 나이가 넘어가면 자격이 사라질 수 있습니다. 생일 전에 접수하세요."],
            ["일본은 26세면 지원할 수 없나요?",
             "원칙은 만 18~25세이고, 부득이한 사정이 인정될 때만 만 30세까지 접수됩니다. 26세 이상은 사유서를 준비해야 하며 통과 여부는 접수 때 결정됩니다."],
            ["캐나다 2027 시즌은 언제 열리나요?",
             "2026 시즌은 2025년 12월 22일 풀이 열려 2026년 10월 19일 마감됐습니다. 2027 시즌도 2026년 12월에 열릴 가능성이 높고, 2026년 배정은 10,239명이었습니다."],
            ["자금 증빙은 얼마를 보여줘야 하나요?",
             "호주 AU$5,000, 캐나다 CAD 2,500, 영국 £2,530, 일본 약 280만 원입니다. 항공권과 첫 달 숙소 보증금은 별도로 준비해야 합니다."],
            ["워홀 중에 한국 건강보험은 어떻게 되나요?",
             "3개월 이상 출국하면 건강보험료 면제를 신청할 수 있고, 실손보험도 정지·환급 제도가 있습니다. 90일을 넘기면 여행자보험이 아닌 장기체류보험으로 갈아타야 하니 출국 전에 확인하세요."],
        ],
    },
    {
        "slug": "hotel-loyalty-points-free-night-guide",
        "category": "숙소·예약",
        "navTitle": "호텔 포인트 무료숙박 — 5체인 계산",
        "h1": "포인트로 5박 예약하면 <em>1박이 공짜</em>입니다",
        "seoTitle": "호텔 멤버십 5체인 2026 — 5박째 무료·포인트 가치 계산 | 트립픽",
        "dek": "힐튼·메리어트·IHG·하얏트·아코르의 연박 무료 규칙과 2026년 등급 기준, 포인트 환산까지 실제 예약 화면처럼 계산했습니다.",
        "desc": "호텔 멤버십 5체인 비교. 메리어트 5박=4박(전 등급), 힐튼 5박째 무료(실버+), IHG 4박째는 미국 카드 전용, 힐튼 2026 등급 기준(10·25·50박), 포인트 환산 2026-12-09 확인.",
        "keywords": "호텔 멤버십 비교, 힐튼 아너스 등급, 메리어트 본보이 5박 무료, IHG 4박째 무료, 하얏트 포인트, 아코르 ALL 포인트, 호텔 포인트 가치, 무료숙박 예약",
        "image": "images/v107/hotel-loyalty-points-free-night-guide.jpg",
        "ogImage": "images/og/v107-hotelpoints-og.jpg",
        "imageAlt": "호텔 로비 전경",
        "imageCredit": "사진: Basile Morin / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-neckpillow-rango", "cp-adapter-nemotab", "cp-sleepmask-slipfit"],
        "related": ["hotel-booking-timing-refund-tips", "airbnb-vs-hotel-checklist-tips-guide",
                    "hotel-checkin-upgrade-tips-guide", "credit-card-travel-insurance-benefit-guide",
                    "overseas-card-payment-exchange-rate-guide", "tourist-tax-accommodation-fee-guide"],
        "ctaTitle": "포인트 vs 현금, 같이 비교",
        "ctaText": "공식 앱 포인트가와 최저가를 나란히 놓고 5박 총액으로 판단하세요.",
        "fxNote": "2026-12-09 확인 · 각 체인 공식 약관·FAQ와 국내 커뮤니티 환산 시세 기준",
        "faq": [
            ["힐튼 5박째 무료는 아무나 받나요?",
             "실버 이상 등급이 포인트 100%로 스탠다드 객실을 5박 이상 연속 예약할 때 적용됩니다. 최대 20박까지 4박이 무료이고, 5박 미만으로 줄이면 혜택이 사라집니다."],
            ["메리어트 5박 무료는 등급이 필요한가요?",
             "아닙니다. 모든 회원이 같은 호텔에서 포인트로 5박을 한 예약으로 잡으면 포인트가 가장 적게 드는 1박이 무료가 됩니다. 무료숙박권과 섞으면 적용되지 않습니다."],
            ["IHG 4박째 무료를 한국에서 쓸 수 있나요?",
             "미국 체이스가 발급한 IHG 카드 소지자 전용이라 한국 발급 카드로는 받을 수 없습니다. 대신 포인트 구매 프로모션을 활용하는 편이 현실적입니다."],
            ["포인트 1점은 얼마짜리인가요?",
             "아코르는 2,000포인트=40유로로 고정(1포인트 약 26원)입니다. 메리어트·힐튼·IHG는 동적이라 커뮤니티 시세로 메리어트 약 8원, 힐튼 약 5~6원 수준으로 계산합니다."],
            ["트립닷컴 같은 OTA 예약도 포인트가 쌓이나요?",
             "쌓이지 않습니다. 포인트·등급·조식·업그레이드는 체인 공식 채널(홈페이지·앱·전화·호텔 직접) 예약에만 적용됩니다. 가격 차이와 혜택을 함께 계산해야 합니다."],
        ],
    },
    {
        "slug": "us-b1b2-visa-interview-guide",
        "category": "준비물·경비",
        "navTitle": "미국 B1/B2 비자 — 인터뷰·185달러",
        "h1": "ESTA로 안 되면 <em>B1/B2 인터뷰</em>입니다",
        "seoTitle": "미국 B1/B2 비자 2026 — 185달러·인터뷰 면제 조건·서울 절차 | 트립픽",
        "dek": "ESTA 40.62달러와 B1/B2 185달러의 차이, 2025년 10월부터 좁아진 인터뷰 면제 조건, 서울 대사관 준비물과 거절 사유를 정리했습니다.",
        "desc": "미국 B1/B2 비자 총정리. MRV 185달러, ESTA 40.62달러, 인터뷰 면제는 만료 12개월 내 갱신만, DS-160·서울 대사관 준비물, 214(b) 거절 대응. 2026-12-09 확인.",
        "keywords": "미국 비자, B1 B2 비자, 미국 비자 인터뷰, 미국 비자 수수료 185달러, ESTA 40.62달러, 인터뷰 면제, DS-160, 주한미국대사관, 214b 거절",
        "image": "images/v107/us-b1b2-visa-interview-guide.jpg",
        "ogImage": "images/og/v107-usvisa-og.jpg",
        "imageAlt": "주한 미국대사관(서울)",
        "imageCredit": "사진: Jjw / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-carrier-botn-cl23", "cp-powerbank-anker-maggo"],
        "related": ["us-esta-application-guide", "entry-immigration-guide",
                    "visa-free-stay-duration-guide", "passport-six-month-validity-country-guide",
                    "airport-checkin-customs-guide", "new-york-4n5d-course-budget"],
        "ctaTitle": "비자 나온 뒤 항공 확정",
        "ctaText": "인터뷰 결과 전에는 항공권을 결제하지 말고, 날짜만 비교해 두세요.",
        "fxNote": "2026-12-09 확인 · 국무부 수수료표·주한미국대사관·CBP 고시 기준",
        "faq": [
            ["ESTA로 90일을 넘겨 머물 수 있나요?",
             "안 됩니다. ESTA는 관광·단기 출장 90일 이하만 가능하고, 그 이상은 B1/B2 비자가 필요합니다. 비자로 입국하면 심사관이 최대 6개월까지 체류를 허용할 수 있습니다."],
            ["인터뷰 면제는 어떤 경우에 되나요?",
             "2025년 10월 1일부터 만료 12개월 이내 B1/B2 갱신, 발급 당시 18세 이상, 거절 이력 없음 등 좁은 조건만 남았습니다. F·J 비자와 14세 미만·79세 초과는 대면 인터뷰입니다."],
            ["수수료는 얼마이고 환불되나요?",
             "B/F/J는 185달러, H/L은 205달러, E는 315달러, K는 265달러입니다. ESTA는 40.62달러(거절 시 10.62달러)이고, 비자 수수료는 거절돼도 환불되지 않습니다."],
            ["비자 무결성 수수료 250달러도 내야 하나요?",
             "법은 2025년에 통과했지만 2026년 10월 말 기준 징수 공고가 없습니다. 결제 직전에 주한미국대사관 수수료 안내에서 다시 확인하세요."],
            ["비자가 나오기 전에 항공권을 사도 되나요?",
             "권하지 않습니다. 처리 기간은 보통 3영업일이지만 성수기에는 인터뷰 대기가 1~4주로 늘어납니다. 비자를 받은 뒤 항공·숙소를 확정하는 순서가 안전합니다."],
        ],
    },
    {
        "slug": "tourist-tax-accommodation-fee-guide",
        "category": "숙소·예약",
        "navTitle": "숙박세·관광세 — 일본·유럽 도시별",
        "h1": "체크인 때 더 내는 돈, <em>숙박세</em>입니다",
        "seoTitle": "숙박세·관광세 2026 — 일본 8도시·유럽 9도시 요율 계산 | 트립픽",
        "dek": "교토 최대 1만 엔, 삿포로 300~1,000엔, 파리 4성 8.45유로. 1인 1박 기준으로 계산하는 도시별 숙박세와 2027년 변경까지 정리했습니다.",
        "desc": "숙박세·관광세 총정리. 교토 200~10,000엔, 오사카 200~500엔, 삿포로 300~1,000엔, 도쿄 2027년 3%, 파리 8.45유로, 발리 15만 루피아, 4박 2인 계산 2026-12-09 확인.",
        "keywords": "숙박세, 관광세, 일본 숙박세, 교토 숙박세, 오사카 숙박세, 삿포로 숙박세, 도쿄 숙박세 2027, 파리 관광세, 로마 관광세, 발리 관광세, 태국 입국세",
        "image": "images/v107/tourist-tax-accommodation-fee-guide.jpg",
        "ogImage": "images/og/v107-tourtax-og.jpg",
        "imageAlt": "밤의 교토 기온 거리",
        "imageCredit": "사진: Kanchi1979 / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-washbag-bromi", "cp-passport-reindeer", "cp-carrier-natgeo-28"],
        "related": ["hotel-loyalty-points-free-night-guide", "kyoto-2n3d-course-budget",
                    "paris-4n5d-budget", "korea-customs-duty-free-limit-guide",
                    "hotel-booking-timing-refund-tips", "japan-travel-tips-2026-essentials-guide"],
        "ctaTitle": "세금 포함 총액으로 비교",
        "ctaText": "예약 화면에서 '세금·수수료 포함'을 켜고 도시별 세금까지 더해 판단하세요.",
        "fxNote": "2026-12-09 확인 · 도쿄도·오사카부·교토시·삿포로시·후쿠오카시·파리시·로마시·카탈루냐 세무청 고시 기준",
        "faq": [
            ["숙박세는 예약 총액에 포함돼 있나요?",
             "도시와 숙소에 따라 다릅니다. 일본은 체크인·체크아웃 때 숙소에서 따로 받는 경우가 많고, 유럽 정액형도 현장 결제가 일반적입니다. 예약 화면의 '세금 포함' 표시와 별도로 숙소 안내를 확인하세요."],
            ["교토 숙박세가 왜 이렇게 비싼가요?",
             "2026년 3월 1일부터 5단계로 인상되면서 면세 구간이 없어졌습니다. 6,000엔 미만 200엔, 2만 엔 미만 400엔, 5만 엔 미만 1,000엔, 10만 엔 미만 4,000엔, 10만 엔 이상 1만 엔입니다."],
            ["도쿄 숙박세는 2027년에 어떻게 바뀌나요?",
             "2027년 4월 1일부터 13,000엔 미만은 면세, 13,000엔 이상은 객실료의 3%가 됩니다. 간이숙소와 민박도 과세 대상에 포함됩니다."],
            ["발리 관광세는 얼마이고 어디서 내나요?",
             "외국인 1인당 150,000루피아(약 1만 3,000원)를 1회 냅니다. 공식 Love Bali 사이트에서 결제하면 QR 바우처가 나오고, 공항 카운터에서도 낼 수 있습니다(현금 불가)."],
            ["태국 입국세는 지금 내야 하나요?",
             "2026년 12월 기준으로 징수하지 않습니다. 450바트안이 논의 중이고, 관보 게시 후 180일이 지나야 시작되므로 당장은 예산에 넣지 않아도 됩니다."],
        ],
    },
]

BACK = {
    "flight-delay-card-lost-emergency": ["overseas-accident-liability-police-report-guide"],
    "passport-phone-lost-emergency": ["overseas-accident-liability-police-report-guide"],
    "travel-insurance-guide": ["overseas-accident-liability-police-report-guide"],
    "overseas-sick-hospital-insurance-claim": ["overseas-accident-liability-police-report-guide"],
    "overseas-rental-car-deposit-insurance-guide": ["overseas-accident-liability-police-report-guide"],
    "long-stay-working-holiday-travel-insurance-guide": ["working-holiday-visa-countries-application-guide"],
    "passport-application-guide": ["working-holiday-visa-countries-application-guide"],
    "first-overseas-trip-preparation-guide": ["working-holiday-visa-countries-application-guide"],
    "overseas-trip-budget-tiers-guide": ["working-holiday-visa-countries-application-guide"],
    "travel-card-fees-comparison": ["working-holiday-visa-countries-application-guide"],
    "hotel-booking-timing-refund-tips": ["tourist-tax-accommodation-fee-guide",
                                         "hotel-loyalty-points-free-night-guide"],
    "airbnb-vs-hotel-checklist-tips-guide": ["hotel-loyalty-points-free-night-guide"],
    "hotel-checkin-upgrade-tips-guide": ["hotel-loyalty-points-free-night-guide"],
    "credit-card-travel-insurance-benefit-guide": ["hotel-loyalty-points-free-night-guide"],
    "us-esta-application-guide": ["us-b1b2-visa-interview-guide"],
    "entry-immigration-guide": ["us-b1b2-visa-interview-guide"],
    "passport-six-month-validity-country-guide": ["us-b1b2-visa-interview-guide"],
    "new-york-4n5d-course-budget": ["us-b1b2-visa-interview-guide"],
    "airport-checkin-customs-guide": ["us-b1b2-visa-interview-guide"],
    "kyoto-2n3d-course-budget": ["tourist-tax-accommodation-fee-guide"],
    "paris-4n5d-budget": ["tourist-tax-accommodation-fee-guide"],
    "korea-customs-duty-free-limit-guide": ["tourist-tax-accommodation-fee-guide"],
    "japan-travel-tips-2026-essentials-guide": ["tourist-tax-accommodation-fee-guide"],
}

EXTRA = {
    "overseas-accident-liability-police-report-guide": {"hub": None, "regions": [], "tags": ["여행 안전", "배상책임"], "stayRegions": []},
    "working-holiday-visa-countries-application-guide": {"hub": None, "regions": [], "tags": ["워킹홀리데이", "장기체류"], "stayRegions": []},
    "hotel-loyalty-points-free-night-guide": {"hub": None, "regions": [], "tags": ["호텔 포인트", "무료숙박"], "stayRegions": []},
    "us-b1b2-visa-interview-guide": {"hub": None, "regions": [], "tags": ["미국 비자", "인터뷰"], "stayRegions": []},
    "tourist-tax-accommodation-fee-guide": {"hub": None, "regions": [], "tags": ["숙박세", "관광세"], "stayRegions": []},
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v107pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v107pre")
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
    if not (DATA / "guide_extra.json.bak-v107pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v107pre")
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
