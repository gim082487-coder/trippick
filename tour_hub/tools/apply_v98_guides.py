#!/usr/bin/env python3
"""v98: 고단가(High-CPC) 여행금융·보험·통신·항공 가이드 5편을 guides.json·guide_extra.json 에 넣고
기존 글에 역링크를 건다. (도시 허브가 없는 '준비물·경비' 글이므로 /prep 그룹에만 붙는다.)

    python3 tools/apply_v98_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-07"

NEW = [
    {
        "slug": "airline-ticket-cancellation-refund-fee-guide",
        "category": "준비물·경비",
        "navTitle": "항공권 취소·환불 — 91일 전 0원",
        "h1": "항공권 취소, <em>특가는 91일 전에도 6만 원</em>",
        "seoTitle": "항공권 취소수수료 2026 — 대한항공·제주항공 환불 위약금·노쇼·24시간 무료취소 | 트립픽",
        "dek": "대한항공 국내선은 편도 3,000~7,000원, 제주항공 국제선 특가는 91일 전에도 60,000원입니다. 24시간 무료 취소 조건과 노쇼 10만 원, 공항이용료 환급, 미주 노선 DOT 규정까지 정리했습니다.",
        "desc": "항공권 취소·환불 수수료 총정리. 대한항공 국내선 3,000/5,000/7,000원, 국제선 91일 전 무료, 제주항공 BASIC 60,000원, 게이트 노쇼 20만 원, 24시간 무료 취소, 공항이용료 전액 환급. 2026-12-07 확인.",
        "keywords": "항공권 취소수수료, 대한항공 환불 위약금, 제주항공 취소수수료, 항공권 24시간 무료취소, 노쇼 위약금, 공항이용료 환불, 유류할증료 환급, 항공권 환불 규정",
        "image": "images/v98/airline-ticket-cancellation-refund-fee-guide.jpg",
        "ogImage": "images/og/v98-refund-og.jpg",
        "imageAlt": "인천공항 출국장 체크인 카운터",
        "imageCredit": "사진: Kanchi1979 / Wikimedia Commons, CC BY 2.5",
        "toolHub": None,
        "tours": ["v73_fuk_airport_bus", "v74_hongkong_airport_express", "v74_nagoya_airport"],
        "essentials": ["cp-luggagescale-homeplanet", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": ["flight-delay-card-lost-emergency", "flight-cheap-booking-baggage",
                    "lcc-baggage-fee-saving-tips-guide", "travel-insurance-guide",
                    "hotel-booking-timing-refund-tips"],
        "ctaTitle": "항공권 날짜로 최저가 비교",
        "ctaText": "취소 규정을 확인한 뒤 같은 노선의 다른 날짜 가격과 비교해 보세요.",
        "fxNote": "2026-12-07 확인 · 1인·구간 기준",
        "faq": [
            ["항공권을 가장 싸게 취소하는 방법은?",
             "최초 예약 후 24시간 이내에 자사 홈페이지·앱에서 취소하는 것입니다. 대한항공과 제주항공 모두 24시간 안에 전체 미사용 항공권을 취소하면 수수료와 위약금을 면제합니다. 단, 여행사에서 산 항공권은 구매처 규정이 우선이고, 국제선 게이트 노쇼 위약금은 따로 붙습니다."],
            ["대한항공 국내선 취소 수수료는 얼마인가요?",
             "편도 기준으로 프레스티지 C와 정상 운임 Y는 3,000원, 할인 운임 B·M·S·H·E는 5,000원, 특가 운임 K·L·U·W·V·Q·T는 7,000원입니다. 왕복을 모두 취소하면 두 구간에 각각 적용됩니다."],
            ["제주항공 특가 항공권을 3개월 전에 취소하면?",
             "국제선 BASIC 운임은 출발 91일 이전에도 60,000원이 부과됩니다. 국내선 BASIC은 출발 61일 전 3,000원부터 시작해 당일 이후 15,000원까지 올라갑니다. 일정이 불확실하다면 STANDARD 이상을 고르는 편이 안전합니다."],
            ["취소하지 않고 그냥 안 타면 어떻게 되나요?",
             "예약부도(노쇼) 위약금이 환불 위약금과 별도로 붙습니다. 대한항공은 국제선 일반석 100,000원, 프리미엄석 200,000원, 프레스티지석 300,000원이고, 제주항공은 게이트 노쇼 200,000원입니다. 못 탈 것 같으면 출발 전에 예약부터 취소하세요."],
            ["결항되면 수수료 없이 환불되나요?",
             "항공사가 결항이나 지연을 공식 발표한 뒤에는 수수료 없이 전액 환불됩니다. 다만 발표 전에 본인이 먼저 취소하면 일반 위약금이 적용됩니다. 미주 출발·도착편은 미국 교통부 규정으로 결항·6시간 이상 지연 등에서 수수료를 면제하고 카드 결제는 영업일 7일 이내 환불합니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "credit-card-travel-insurance-benefit-guide",
        "category": "준비물·경비",
        "navTitle": "카드 무료 여행자보험 — 결제 조건",
        "h1": "카드 여행자보험, <em>그 카드로 항공권을 사야 붙습니다</em>",
        "seoTitle": "카드 여행자보험 조건 2026 — 항공권 결제·90일·상해 1억·청구 방법 | 트립픽",
        "dek": "카드에 딸린 여행자보험은 대상 카드로 왕복 항공권 전액을 결제해야 붙습니다. KB국민카드는 상해 후유장애 1억·질병 의료실비 1,000만, 보장은 출국일부터 최장 90일. 빠지는 담보와 청구 서류까지 정리했습니다.",
        "desc": "카드 무료 여행자보험 총정리. 항공권 전액 결제 조건, KB국민 1억·1,000만·90일, 현대·롯데·NH 조건, 빠지는 담보(상해사망·질병의료비), 현대해상 청구 1660-3701. 2026-12-07 확인.",
        "keywords": "카드 여행자보험, 무료 여행자보험, 카드 해외여행보험 조건, 항공권 결제 보험, KB국민카드 여행자보험, 카드 보험 청구, 여행자보험 90일, 카드 부가서비스 보험",
        "image": "images/v98/credit-card-travel-insurance-benefit-guide.jpg",
        "ogImage": "images/og/v98-cardins-og.jpg",
        "imageAlt": "인천공항 1터미널 출국장",
        "imageCredit": "사진: Arne Müseler / Wikimedia Commons, CC BY-SA 3.0 de",
        "toolHub": None,
        "tours": ["v73_fuk_airport_bus", "v74_hongkong_airport_express"],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-adapter-nemotab"],
        "related": ["travel-insurance-guide", "long-stay-working-holiday-travel-insurance-guide",
                    "overseas-sick-hospital-insurance-claim", "airport-lounge-card-guide",
                    "passport-phone-lost-emergency"],
        "ctaTitle": "항공권을 그 카드로 결제하고 비교",
        "ctaText": "노선과 날짜를 넣으면 항공권 최저가를 카드 결제 기준으로 비교합니다.",
        "fxNote": "2026-12-07 확인 · 카드사 공식 안내",
        "faq": [
            ["카드 여행자보험은 자동으로 가입되나요?",
             "대부분 자동입니다. 다만 '대상 카드로 왕복 항공권 요금 전액(패키지는 50% 이상)을 결제'라는 조건을 채워야 적용됩니다. KB국민카드 기업카드는 별도 신청 없이 자동 가입되고, 보장은 해외출장을 목적으로 거주지를 출발한 날부터 최장 90일입니다."],
            ["항공권을 다른 카드로 결제하면 보험이 안 되나요?",
             "네, 확인한 카드사 공식 안내는 거의 모두 '그 카드로 결제'를 조건으로 둡니다. 마일리지로 항공요금을 내고 세금만 카드로 낸 경우도 제외하는 카드가 있습니다. 결제 전에 상품설명서의 결제 조건을 확인하세요."],
            ["카드 보험으로 해외 병원비도 받을 수 있나요?",
             "카드에 따라 다릅니다. KB국민카드 기업카드는 상해·질병 의료실비 각 1,000만 원이 있고, 질병의료비가 아예 없는 카드도 많습니다. 실손형은 실제로 낸 치료비까지만 지급되므로 유료 보험과 겹쳐도 두 번 받지는 못합니다."],
            ["청구는 카드사에 하나요?",
             "아니요, 제휴 보험사에 직접 합니다. KB국민카드는 현대해상(1660-3701)으로 카드 승인 내역과 진단서·영수증을 갖춰 신청합니다. 청구 기한은 상법상 3년이고, 보험기간 종료 후 180일까지 치료를 보상하는 약관도 있습니다."],
            ["90일이 넘는 여행은 어떻게 하나요?",
             "카드 보험은 출국일부터 최장 90일까지만 보장합니다. 91일째부터는 장기체류보험으로 넘어가야 하며, 3개월 초과~1년 상품을 따로 가입해야 합니다. 6개월 체류라면 출국 전에 1년짜리 장기체류보험을 한 번에 드는 편이 공백이 없습니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "roaming-plan-vs-esim-family-guide",
        "category": "준비물·경비",
        "navTitle": "가족 로밍 vs eSIM — 4인 5일",
        "h1": "가족 데이터, <em>4인 5일 1만 1,800원과 19만 8,000원</em>",
        "seoTitle": "가족 로밍 vs eSIM 2026 — KT 함께 쓰는 로밍 33,000원·4인 5일 총액 비교 | 트립픽",
        "dek": "4인 5일이면 개별 로밍 19만 8,000원, KT 함께 쓰는 로밍 5GB 3만 3,000원, eSIM 4장 1만 1,800원입니다. KT 하루종일 로밍 3단계와 SKT OnePass, 데이터 사용량 기준까지 계산했습니다.",
        "desc": "가족 해외 데이터 비교. KT 함께 쓰는 로밍 5GB 33,000원(1~5인·30일), 하루종일 베이직 11,000원, SKT OnePass 9,900원, eSIM 1일 590원, 4인 5일 총액 11,800~198,000원. 2026-12-07 확인.",
        "keywords": "가족 로밍, 함께 쓰는 로밍, KT 로밍 요금제, SKT T로밍, eSIM 가족, 해외 데이터 비교, 로밍 무제한, 4인 여행 데이터",
        "image": "images/v98/roaming-plan-vs-esim-family-guide.jpg",
        "ogImage": "images/og/v98-roaming-og.jpg",
        "imageAlt": "나노 유심과 유심 트레이",
        "imageCredit": "사진: BwDraco / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": ["v74_okinawa_monorail", "v73_fuk_airport_bus"],
        "essentials": ["jp-esim-lingsim-1d", "vn-esim-usimsa-1d", "th-esim-usimsa-1d", "cp-powerbank-spidy"],
        "related": ["esim-roaming-insurance-guide", "japan-esim", "vietnam-esim",
                    "overseas-roaming-esim-install-troubleshooting", "travel-card-fees-comparison"],
        "ctaTitle": "여행지 날짜로 eSIM·항공 비교",
        "ctaText": "인원과 기간을 넣으면 eSIM·로밍·항공·숙소를 같은 기준으로 계산합니다.",
        "fxNote": "2026-12-07 확인 · 부가세 포함",
        "faq": [
            ["4인 가족 5일이면 무엇이 가장 싼가요?",
             "eSIM 500MB/일 상품을 4장 사면 11,800원으로 가장 쌉니다. KT 함께 쓰는 로밍 5GB는 33,000원, 개별 로밍(SKT OnePass 9,900원×5일×4명)은 198,000원입니다. 다만 eSIM은 한국 번호 통화가 어려운 상품이 많습니다."],
            ["KT 함께 쓰는 로밍은 몇 명까지 되나요?",
             "1~5인이 30일 동안 나눠 쓸 수 있고, 160개국에서 됩니다. 5GB 33,000원, 10GB 44,000원, 20GB 66,000원, 40GB 77,000원이고 1GB 충전은 6,600원입니다. 같은 통신사 회선끼리만 묶을 수 있습니다."],
            ["만 34세 이하면 더 싼 상품이 있나요?",
             "KT의 'Y 함께 쓰는 로밍'이 있습니다. 6GB 19,800원, 11GB 26,400원, 21GB 39,600원, 41GB 46,200원으로 일반 상품보다 데이터가 많습니다. 가족 중 34세 이하가 대표 회선이 될 수 있다면 이쪽이 유리합니다."],
            ["eSIM과 로밍을 같이 쓰면 요금이 두 번 나오나요?",
             "설정에 따라 그럴 수 있습니다. 데이터 회선을 eSIM으로 지정하고 통신사 데이터 로밍은 꺼 두어야 합니다. 반대로 eSIM을 켜려면 통신사 로밍 차단을 풀어야 하는 경우가 있어, 출국 전에 두 설정을 함께 확인해야 합니다."],
            ["하루 500MB로 지도와 메신저가 되나요?",
             "지도·메신저·사진 전송은 하루 300~400MB면 충분합니다. 유튜브 30분이 300~500MB, 태블릿 영상 1시간이 700MB~1GB라 영상을 보는 사람은 그 회선만 무제한으로 올리는 편이 낫습니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "long-stay-working-holiday-travel-insurance-guide",
        "category": "준비물·경비",
        "navTitle": "장기체류·워홀 보험 — 90일 이후",
        "h1": "90일이 지나면, <em>여행자보험은 끝납니다</em>",
        "seoTitle": "장기체류·워킹홀리데이 보험 2026 — 3개월 초과~1년·워홀 가입 조건 | 트립픽",
        "dek": "여행자보험은 보통 90일까지, 장기체류보험은 3개월 초과~1년입니다. DB손해보험은 워홀 가입이 안 되고 메리츠는 됩니다. 건강보험 3개월 면제와 실손 중지·환급, 청구 3년까지 정리했습니다.",
        "desc": "장기체류·워홀·유학 보험 정리. 여행자보험 90일 한도, 장기체류보험 3개월~1년, DB 워홀 불가·메리츠 가능, 건강보험 3개월 면제, 실손 중지·환급, 청구 3년·종료 후 180일. 2026-12-07 확인.",
        "keywords": "장기체류보험, 워킹홀리데이 보험, 유학생 보험, 해외장기체류보험 1년, 여행자보험 90일, 실손보험 중지, 건강보험료 면제, 워홀 보험 가입",
        "image": "images/v98/long-stay-working-holiday-travel-insurance-guide.jpg",
        "ogImage": "images/og/v98-longstay-og.jpg",
        "imageAlt": "장기체류자가 쓰는 호스텔 객실",
        "imageCredit": "사진: ManoBV16 / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": ["v73_fuk_airport_bus", "v74_hongkong_airport_express"],
        "essentials": ["cp-passport-reindeer", "cp-backpack-swisston", "cp-adapter-nemotab"],
        "related": ["travel-insurance-guide", "credit-card-travel-insurance-benefit-guide",
                    "passport-application-guide", "visa-free-stay-duration-guide",
                    "parents-family-travel-tips-guide"],
        "ctaTitle": "출국 날짜로 항공·숙소 비교",
        "ctaText": "장기 출국 항공권과 첫 1~2주 숙소를 같은 기준으로 비교합니다.",
        "fxNote": "2026-12-07 확인 · 상품별 약관",
        "faq": [
            ["여행자보험은 최대 며칠까지 가입되나요?",
             "보통 90일입니다. 카드에 딸린 무료 보험도 출국일부터 최장 90일입니다. 3개월을 넘겨 머무르면 해외장기체류보험으로 넘어가야 하며, 이 상품은 3개월 초과부터 1년까지 가입됩니다."],
            ["워킹홀리데이는 어떤 보험에 가입하나요?",
             "상품마다 다릅니다. DB손해보험 해외유학·장기체류보험은 워킹홀리데이 목적 가입을 받지 않고, 메리츠 해외장기체류보험은 워홀·유학·연수·해외취업 목적을 받습니다. 가입 전에 워홀 목적 가입 가능 여부와 업무 중 상해 보장을 확인하세요."],
            ["3개월 넘게 나가면 건강보험료를 안 내도 되나요?",
             "3개월 이상 국외 체류가 확인되면 그 기간 보험료를 면제합니다. 업무 목적이면 1개월부터 면제됩니다. 다만 국외 체류 중에는 건강보험 급여가 적용되지 않아, 해외 병원비는 여행자보험·장기체류보험으로 받아야 합니다."],
            ["국내 실손보험은 어떻게 되나요?",
             "연속 3개월 이상 해외 체류가 서류로 확인되면 보험료 납입과 보장을 멈추고, 낸 보험료를 돌려받을 수 있습니다. 출입국사실증명서와 통장 사본이 필요하고, 중지 기간에는 실손 보장도 없습니다."],
            ["귀국 후 언제까지 보험금을 청구할 수 있나요?",
             "상법상 3년입니다. 보험기간이 끝난 뒤에도 치료가 이어지면 종료일부터 180일까지 보상하는 약관도 있습니다. 진단서·영수증·사고 증명과 함께 체류 목적을 확인하는 비자·재학증명·근로계약서를 준비하면 됩니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "overseas-card-payment-exchange-rate-guide",
        "category": "준비물·경비",
        "navTitle": "해외 결제 환율 — 수수료 1.18%",
        "h1": "해외 결제 100만 원, <em>1만 1,800원이 붙습니다</em>",
        "seoTitle": "해외 카드 결제 수수료·환율 2026 — 비자 1%·서비스 0.18%·취소 환차손 | 트립픽",
        "dek": "일반 신용카드로 100만 원을 결제하면 브랜드 1%와 서비스 0.18%로 1만 1,800원이 붙습니다. 환율은 결제일이 아니라 접수일 기준, 취소하면 환차손 보상 신청, 아멕스는 1만 5,800원입니다.",
        "desc": "해외 결제 환율·수수료 정리. 비자·마스터 1~1.1%+0.18%, 아멕스 1.4%, 100만 원당 11,800~15,800원, 접수일 환율, 취소 환차손 보상 1544-7000, DCC 차단, 트래블카드 0원. 2026-12-07 확인.",
        "keywords": "해외 결제 수수료, 카드 환율 적용 시점, 국제브랜드 수수료, 해외서비스 수수료, 환차손 보상, DCC 원화결제, 트래블카드 수수료, 해외 ATM 수수료",
        "image": "images/v98/overseas-card-payment-exchange-rate-guide.jpg",
        "ogImage": "images/og/v98-fx-og.jpg",
        "imageAlt": "공항 환전소와 ATM",
        "imageCredit": "사진: Silver Dovelet / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": ["v73_fuk_airport_bus", "v74_hongkong_airport_express", "v74_london_pass"],
        "essentials": ["cp-passport-reindeer", "cp-compress-urbantrip", "cp-powerbank-spidy"],
        "related": ["currency-payment-fees", "travel-card-fees-comparison",
                    "overseas-card-dcc-atm-tips-guide", "korea-tax-free-overseas-card-dcc-guide",
                    "travel-card-packing-guide"],
        "ctaTitle": "항공·숙소를 카드로 결제하고 비교",
        "ctaText": "노선과 숙소를 넣으면 결제 수수료까지 포함한 총액을 계산합니다.",
        "fxNote": "2026-12-07 확인 · 신한카드 해외이용 안내",
        "faq": [
            ["해외 결제 수수료는 얼마인가요?",
             "국제브랜드 수수료와 카드사 해외서비스 수수료로 나뉩니다. 신한카드 기준 비자·마스터 1~1.1%, 아멕스 1.4%, JCB·UPI 0~1%이고, 해외서비스 수수료는 신용 0.18%·체크 0.20%입니다. 100만 원 결제 시 11,800~15,800원입니다."],
            ["환율은 결제한 날 기준인가요?",
             "아니요, 카드사가 매출을 접수한 날의 전신환매도율이 적용됩니다. 보통 결제 후 1~3일 뒤이고, 가맹점이 늦게 보내면 더 밀립니다. 이용일 환율로 고정하려면 카드사의 해외 이용 환율선택 서비스를 신청하면 됩니다."],
            ["결제를 취소하면 환율 차이가 손해인가요?",
             "원거래의 적용환율로 돌려받는 것이 원칙이라 손해가 없습니다. 다만 승인번호·가맹점명 등이 달라 원거래를 확인할 수 없으면 취소 접수일 환율이 적용돼 환차손이 생길 수 있습니다. 이때 카드사에 환차손 보상을 신청할 수 있습니다."],
            ["원화로 결제하라는 말은 왜 나오나요?",
             "해외원화결제(DCC)입니다. 가맹점이 자체 환율을 적용해 원화로 청구하고 추가 수수료가 붙습니다. 현지 통화로 결제하는 편이 총액이 낮으므로, 카드사 앱에서 원화결제 차단을 켜 두세요."],
            ["트래블카드는 정말 수수료가 0원인가요?",
             "신한 SOL트래블은 해외 가맹점 이용 시 국제브랜드 수수료(1%)와 해외서비스 수수료(체크 0.2%)를 면제하고, 해외 현금 인출 시 건당 3달러도 면제합니다. 다만 충전 방식이라 잔액을 미리 채워야 하고, 통화별 환율 우대는 카드마다 다릅니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "airline-ticket-cancellation-refund-fee-guide": {
        "hub": None, "regions": ["etc"], "tags": ["예약", "시즌·서류"],
        "takeaway": "대한항공 국내선은 편도 3,000~7,000원, 국제선은 91일 전 무료입니다. 제주항공 국제선 BASIC은 91일 전에도 60,000원이고, 24시간 내 취소와 결항 확정 뒤 취소만 면제됩니다.",
        "facts": [["제주 국제선 BASIC", "60,000원"], ["24시간 내 취소", "0원"]],
    },
    "credit-card-travel-insurance-benefit-guide": {
        "hub": None, "regions": ["etc"], "tags": ["시즌·서류", "가성비"],
        "takeaway": "카드 보험은 그 카드로 왕복 항공권 전액(패키지 50% 이상)을 결제해야 붙고, 보장은 출국일부터 최장 90일입니다. KB국민 기업카드는 상해 후유장애 1억·의료실비 각 1,000만 원입니다.",
        "facts": [["보장 기간", "최장 90일"], ["KB 상해 후유장애", "1억 원"]],
    },
    "roaming-plan-vs-esim-family-guide": {
        "hub": None, "regions": ["etc"], "tags": ["가성비", "통신"],
        "takeaway": "4인 5일이면 eSIM 4장 11,800원, KT 함께 쓰는 로밍 5GB 33,000원, 개별 로밍 198,000원입니다. 함께 쓰는 로밍은 1~5인·30일이고 40GB가 77,000원입니다.",
        "facts": [["함께 쓰는 로밍 5GB", "33,000원"], ["eSIM 1일", "590원"]],
    },
    "long-stay-working-holiday-travel-insurance-guide": {
        "hub": None, "regions": ["etc"], "tags": ["시즌·서류", "장기체류"],
        "takeaway": "여행자보험은 90일, 장기체류보험은 3개월 초과~1년입니다. DB손해보험은 워홀 목적을 받지 않고 메리츠는 받습니다. 3개월 이상 체류하면 건강보험료가 면제됩니다.",
        "facts": [["장기체류보험", "3개월~1년"], ["건강보험 면제", "3개월"]],
    },
    "overseas-card-payment-exchange-rate-guide": {
        "hub": None, "regions": ["etc"], "tags": ["가성비", "시즌·서류"],
        "takeaway": "100만 원 결제 시 일반 신용카드는 브랜드 1%+서비스 0.18%로 11,800원, 아멕스는 15,800원이 붙습니다. 환율은 접수일 기준이고, 취소 시 원거래 환율이 원칙입니다.",
        "facts": [["비자 100만 원", "11,800원"], ["아멕스 100만 원", "15,800원"]],
    },
}

# 기존 글에 새 글 역링크(앞쪽에 넣어 관련 글로 노출)
BACK = {
    "flight-delay-card-lost-emergency": ["airline-ticket-cancellation-refund-fee-guide"],
    "travel-insurance-guide": ["credit-card-travel-insurance-benefit-guide",
                               "long-stay-working-holiday-travel-insurance-guide"],
    "esim-roaming-insurance-guide": ["roaming-plan-vs-esim-family-guide"],
    "currency-payment-fees": ["overseas-card-payment-exchange-rate-guide"],
    "travel-card-fees-comparison": ["overseas-card-payment-exchange-rate-guide"],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v98pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v98pre")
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
        item["related"] = [r for r in item["related"] if r in known]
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
    if not (DATA / "guide_extra.json.bak-v98pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v98pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    for x in g["guides"][-5:]:
        print("  ·", x["slug"], "| related", len(x["related"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
