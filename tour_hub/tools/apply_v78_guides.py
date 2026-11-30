#!/usr/bin/env python3
"""v78: 신규 가이드 6편의 guides.json·guide_extra.json 항목을 추가하고 related 역링크를 건다.

    python3 tools/apply_v78_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

NEW = [
    {
        "slug": "europe-christmas-market-winter-course",
        "category": "유럽",
        "navTitle": "유럽 크리스마스 마켓 TOP 5 일정·물가",
        "h1": "스트라스부르는 <em>12월 24일</em>에, 프라하는 <em>1월 6일</em>까지",
        "seoTitle": "유럽 크리스마스 마켓 5곳 일정·물가·예산 | 트립픽",
        "dek": "스트라스부르 11/27~12/24·콜마르 11/23~12/29·빈 11/13~12/26·뉘른베르크 11/27~12/24·프라하 11/28~1/6. 뱅쇼 4~5유로, 잔 보증금 1유로, TER 6유로.",
        "desc": "유럽 크리스마스 마켓 5개 도시 기간·영업시간 비교, 스트라스부르 8개 시장, 콜마르 6개 시장, 빈 글뤼바인 가격과 머그 보증금, 3박5일·5박7일 일정과 2인 예산.",
        "keywords": "유럽 크리스마스 마켓, 스트라스부르 크리스마스 마켓 2026, 콜마르 마켓 날짜, 빈 크리스마스 마켓 글뤼바인 가격, 뉘른베르크 크리스마스 마켓 기간, 프라하 크리스마스 마켓 1월, 알자스 3박5일",
        "image": "images/v78/europe-christmas-market-winter-course.jpg",
        "ogImage": "images/og/v78-xmas-og.jpg",
        "imageAlt": "스트라스부르 크리스마스 마켓 야경",
        "imageCredit": "사진: HarshLight / Wikimedia Commons, CC BY 2.0",
        "tours": ["v78_prague_sights_cruise", "v78_prague_castle", "v78_prague_vltava_lunch"],
        "essentials": ["cp-adapter-nemotab"],
        "related": ["eastern-europe-prague-vienna-budapest", "europe-train-eurail-vs-point",
                    "europe-shopping-tax-refund", "europe-pickpocket-tax-refund-guide",
                    "europe-ees-etias-guide"],
        "ctaTitle": "크리스마스 마켓 일정을 내 날짜로",
        "ctaText": "출발일과 도시를 넣으면 스트라스부르·빈·프라하 숙소와 항공을 같은 기준으로 비교합니다.",
        "fxNote": "유로 기준 · 1유로 = 1,459.85원",
        "faq": [
            ["크리스마스 마켓은 언제까지 하나요?",
             "도시마다 다릅니다. 스트라스부르와 뉘른베르크는 12월 24일에 끝나고, 빈은 12월 26일, 콜마르는 12월 29일, 프라하는 2027년 1월 6일까지입니다."],
            ["12월 25일에 갈 수 있는 마켓이 있나요?",
             "콜마르는 25·26일 10시~20시, 프라하는 25·26일 12시~22시에 엽니다. 스트라스부르·빈·뉘른베르크는 25일에 문을 열지 않습니다."],
            ["뱅쇼 한 잔에 얼마인가요?",
             "스트라스부르는 25cl 4유로·33cl 5유로가 흔하고, 잔 보증금 1유로가 따로 붙습니다. 빈은 4.80~6.50유로에 머그 보증금 2~5유로입니다."],
            ["알자스 안에서 어떻게 움직이나요?",
             "스트라스부르~콜마르는 TER 직행이 26~31분, 6~17유로이고 하루 42편입니다. 시내는 트램과 도보로 충분합니다."],
            ["2인 예산은 얼마로 잡아야 하나요?",
             "알자스 3박5일은 항공 제외 110만~160만 원, 중부유럽 5박7일은 190만~250만 원 정도입니다. 숙소 등급에 따라 차이가 가장 큽니다."],
        ],
        "published": "2026-11-30",
        "updated": "2026-11-30",
    },
    {
        "slug": "sapporo-snow-festival-2027-guide",
        "category": "일본",
        "navTitle": "삿포로 눈축제 2027 날짜·회장·예산",
        "h1": "2027년은 <em>2월 4~11일</em>, 쓰도무는 <em>16시</em>에 닫습니다",
        "seoTitle": "삿포로 눈축제 2027 날짜·회장·숙소·예산 | 트립픽",
        "dek": "2027 삿포로 눈축제는 2월 4~11일 8일간, 세 회장 모두 무료. 대설상은 4·5·7·8·10정목, 쓰도무 10~16시, 공항 1,230엔.",
        "desc": "2027 삿포로 눈축제 개최 요강과 오도리 정목별 대설상 배치, 쓰도무·스스키노 운영 시간, 신치토세공항 1,230엔, 2박3일·3박4일 일정과 2인 예산.",
        "keywords": "삿포로 눈축제 2027, 삿포로 눈축제 날짜, 오도리 회장 대설상, 쓰도무 회장 시간, 스스키노 얼음 조각, 삿포로 눈축제 숙소, 신치토세공항 1230엔",
        "image": "images/v78/sapporo-snow-festival-2027-guide.jpg",
        "ogImage": "images/og/v78-sapporo-og.jpg",
        "imageAlt": "삿포로 눈축제 대설상",
        "imageCredit": "사진: Ryan Delcore / U.S. Navy / Wikimedia Commons, 퍼블릭 도메인",
        "tours": ["sp_biei_trip", "sp_jozankei_trip", "sp_otaru_trip"],
        "essentials": ["jp-esim-usimsa-3d", "cp-adapter-philips-70w"],
        "related": ["sapporo-winter", "sapporo-biei-winter", "sapporo-hokkaido-3n4d-winter",
                    "japan-ryokan-onsen-etiquette-budget", "japan-shinkansen-jr-pass-guide"],
        "ctaTitle": "눈축제 날짜로 숙소부터",
        "ctaText": "2월 4~11일은 삿포로 호텔이 1년 전부터 차는 구간입니다. 날짜를 넣고 오도리 도보권부터 비교하세요.",
        "fxNote": "엔 기준 · 100엔 = 836.88원",
        "faq": [
            ["2027 삿포로 눈축제는 언제인가요?",
             "2027년 2월 4일(목)부터 2월 11일(목·공휴일)까지 8일간입니다. 제77회이고 오도리·쓰도무·스스키노 세 회장에서 열립니다."],
            ["입장료가 있나요?",
             "세 회장 모두 무료입니다. 쓰도무의 일부 체험과 음식, 기념품만 별도입니다."],
            ["하루에 세 회장을 다 볼 수 있나요?",
             "가능하지만 순서가 중요합니다. 쓰도무가 16시에 닫으므로 낮에 쓰도무, 해질 무렵 오도리, 저녁에 스스키노 순서로 도세요."],
            ["공항에서 삿포로까지 얼마인가요?",
             "JR 쾌속 에어포트 자유석 1,230엔, 33~37분입니다. 2025년 4월 1일 운임 개정으로 1,150엔에서 올랐습니다."],
            ["호텔은 언제 예약해야 하나요?",
             "축제 기간은 2~3개월 전에 도보권이 먼저 막힙니다. 날짜가 정해지면 숙소를 먼저 잡고 항공을 맞추는 편이 안전합니다."],
        ],
        "published": "2026-11-30",
        "updated": "2026-11-30",
    },
    {
        "slug": "tokyo-newyear-yearend-hours-guide",
        "category": "일본",
        "navTitle": "도쿄 연말연시 영업시간 총정리",
        "h1": "1월 1일은 <em>백화점이 닫고</em>, 신사는 <em>밤을 새웁니다</em>",
        "seoTitle": "도쿄 연말연시 영업시간·디즈니·초詣 총정리 | 트립픽",
        "dek": "이세탄 12/31 17시·1/1 휴무·1/2 10~18시, 디즈니 1/1~3 11,900엔, 메이지신궁 철야, 스카이라이너 2,580엔.",
        "desc": "도쿄 12월 31일~1월 3일 백화점 영업시간과 초매 일정, 도쿄디즈니랜드 운영 시간·1일권 가격, 메이지신궁·나리타산 초詣 시간, 나리타공항 교통과 2인 예산.",
        "keywords": "도쿄 연말연시 영업시간, 이세탄 신주쿠 1월 1일, 도쿄 백화점 초매 2027, 도쿄디즈니랜드 1월 1일, 메이지신궁 초詣 시간, 나리타산 초詣, 스카이라이너 2580엔",
        "image": "images/v78/tokyo-newyear-yearend-hours-guide.jpg",
        "ogImage": "images/og/v78-tokyo-og.jpg",
        "imageAlt": "메이지신궁 남산도 도리이",
        "imageCredit": "사진: Asanagi / Wikimedia Commons, CC0",
        "tours": ["v78_tokyo_fuji_hakone_owakudani", "v78_tokyo_fuji_hakone_9", "v73_kamakura_enoden"],
        "essentials": ["tokyo-skyliner", "jp-esim-usimsa-1d", "cp-adapter-philips-70w"],
        "related": ["tokyo-winter-illumination-yearend-guide", "tokyo-disney-parks",
                    "tokyo-subway-ticket", "tokyo-3n4d-course-budget", "tokyo-fuji-tour"],
        "ctaTitle": "도쿄 연말 숙소를 지금 비교",
        "ctaText": "12월 31일~1월 2일은 도쿄 호텔이 연중 최고가입니다. 날짜를 넣고 역 도보권부터 확인하세요.",
        "fxNote": "엔 기준 · 100엔 = 836.88원",
        "faq": [
            ["1월 1일에 문 여는 백화점이 있나요?",
             "도쿄 주요 백화점은 1월 1일이 휴무입니다. 이세탄 신주쿠는 1월 2일, 신주쿠 다카시마야·도부 이케부쿠로는 1월 3일에 초매를 시작합니다."],
            ["12월 31일에는 몇 시까지 쇼핑할 수 있나요?",
             "이세탄 신주쿠와 미츠코시 니혼바시는 17시, 신주쿠 다카시마야는 18시에 닫습니다. 식품관은 9시 전후에 먼저 엽니다."],
            ["도쿄디즈니랜드 1월 1일 입장권은 얼마인가요?",
             "1월 1~3일 1일권이 11,900엔으로 가장 비쌉니다. 1월 6~8일은 8,900엔까지 내려갑니다. 운영 시간은 9:00~21:00입니다."],
            ["메이지신궁은 밤에 갈 수 있나요?",
             "직전 시즌 공식 안내 기준으로 12월 31일은 6:40부터 자정까지 철야参拜가 가능하고, 1월 1일은 0시~18:30입니다. 2027년 시간은 12월 중순 발표됩니다."],
            ["나리타공항에서 시내까지 얼마인가요?",
             "스카이라이너가 2,580엔(IC 2,567엔), 닛포리~공항 제2빌딩 36분입니다. 리무진 버스는 1,300엔대부터입니다."],
        ],
        "published": "2026-11-30",
        "updated": "2026-11-30",
    },
    {
        "slug": "osaka-namba-umeda-shopping-taxfree",
        "category": "일본",
        "navTitle": "오사카 난바·우메다 면세 쇼핑",
        "h1": "11월 1일부터 <em>공항에서 돌려받습니다</em>",
        "seoTitle": "오사카 면세 리팬드 방식·난바 우메다 쇼핑 | 트립픽",
        "dek": "2026년 11월 1일부터 세금 포함 결제 후 출국 세관 확인 뒤 환급. 세전 5,000엔부터, 소모품 50만 엔 상한 폐지. 다이마루 5% 쿠폰.",
        "desc": "일본 면세 리팬드 방식 변경점과 환급 계산, 간사이공항 세관 확인 절차, 다이마루 우메다 면세카운터 10~20시·수수료 2.3%·5% 쿠폰, 난바·우메다 상권 비교와 쇼핑 예산.",
        "keywords": "오사카 면세 2026, 일본 리팬드 방식, 면세 5000엔, 간사이공항 세관 확인, 다이마루 우메다 5% 쿠폰, 난바 돈키호테 면세, 우메다 백화점 면세 카운터",
        "image": "images/v78/osaka-namba-umeda-shopping-taxfree.jpg",
        "ogImage": "images/og/v78-osaka-tax-og.jpg",
        "imageAlt": "오사카 도톤보리 야경",
        "imageCredit": "사진: Martin Falbisoner / Wikimedia Commons, CC BY-SA 4.0",
        "tours": ["os_g", "osaka_kyoto_nara_small", "v78_nagoya_takayama_ticket"],
        "essentials": ["osaka-amazing-pass", "osaka-nankai-rapit", "jp-esim-usimsa-1d"],
        "related": ["japan-donki-tax-free-guide", "osaka-food-route", "osaka-amazing-pass",
                    "kansai-airport-osaka-kyoto-transfer", "europe-shopping-tax-refund"],
        "ctaTitle": "오사카 쇼핑 동선을 내 일정으로",
        "ctaText": "난바·우메다 숙소와 간사이공항 교통을 같은 기준으로 비교합니다.",
        "fxNote": "엔 기준 · 100엔 = 836.88원",
        "faq": [
            ["2026년 11월부터 무엇이 바뀌었나요?",
             "매장에서 세금 포함 가격으로 결제하고, 출국일에 공항 세관 확인을 받은 뒤 세금 상당액을 돌려받는 리팬드 방식으로 바뀌었습니다."],
            ["얼마부터 면세가 되나요?",
             "같은 점포에서 하루 세전 5,000엔 이상입니다. 일반품목·소모품 구분이 폐지돼 합산 기준도 하나입니다."],
            ["소모품 50만 엔 상한이 없어졌다는데 사실인가요?",
             "맞습니다. 상한과 특수 포장 의무가 폐지됐습니다. 다만 일본 안에서 먹거나 쓰면 환급을 받을 수 없습니다."],
            ["환급은 언제, 어떻게 받나요?",
             "출국일에 세관 확인을 받은 뒤 구매한 매장이나 위탁 환급사에서 받습니다. 간사이공항은 출국심사 후 현금 카운터(7:00~24:00)도 있습니다."],
            ["백화점 5% 쿠폰과 면세를 같이 쓸 수 있나요?",
             "가능합니다. 쿠폰으로 먼저 결제하고, 당일 3층 면세카운터에서 환급 정보를 등록하면 됩니다. 다이마루 우메다 수수료는 최대 2.3%입니다."],
        ],
        "published": "2026-11-30",
        "updated": "2026-11-30",
    },
    {
        "slug": "paris-disneyland-ticket-transfer-guide",
        "category": "유럽",
        "navTitle": "파리 디즈니랜드 티켓·RER·예산",
        "h1": "1일권은 <em>52~150유로</em>, RER A는 <em>2.55유로</em>",
        "seoTitle": "파리 디즈니랜드 티켓·RER A·대기줄·예산 | 트립픽",
        "dek": "날짜별 1일 1파크 52~150유로, 12/31 새벽 1시까지, RER A 2.55유로, 프리미어 액세스 5~23유로. 2인 예산과 1일 동선.",
        "desc": "파리 디즈니랜드 날짜지정·본플랑·리베르테 티켓 비교, 월별·요일별 가격, 운영 시간과 12월 31일, RER A 2.55유로와 공항 이동, 프리미어 액세스 가격, 2인 예산.",
        "keywords": "파리 디즈니랜드 티켓 가격, 디즈니랜드 파리 1일권, 파리 디즈니 RER A 요금, 마른라발레 셰시, 디즈니 프리미어 액세스 가격, 파리 디즈니 12월 31일, 파리 3박4일 예산",
        "image": "images/v78/paris-disneyland-ticket-transfer-guide.jpg",
        "ogImage": "images/og/v78-disney-og.jpg",
        "imageAlt": "월트 디즈니 스튜디오 파크(현 디즈니 어드벤처 월드) 입구",
        "imageCredit": "사진: Wikimedia Commons, CC0",
        "tours": ["fr_louvre", "fr_seine_cruise", "v73_msm_daytour"],
        "essentials": ["cp-adapter-nemotab"],
        "related": ["paris-4n5d-budget", "paris-metro-navigo-guide", "paris-london-5n7d",
                    "europe-train-eurail-vs-point", "europe-shopping-tax-refund"],
        "ctaTitle": "파리 숙소·티켓을 한 번에",
        "ctaText": "셰시 도보권과 파리 시내 숙소를 같은 기준으로 놓고, 디즈니 날짜에 맞춰 비교합니다.",
        "fxNote": "유로 기준 · 1유로 = 1,459.85원",
        "faq": [
            ["파리 디즈니랜드 1일권은 얼마인가요?",
             "날짜지정 1일 1파크 성인 기준 52~150유로입니다. 1월 평일이 가장 싸고 12월 말이 가장 비쌉니다."],
            ["현장에서 표를 살 수 있나요?",
             "기본적으로 온라인 사전 구매입니다. 현장 매표는 예외적인 경우만 운영합니다."],
            ["RER A로 얼마나 걸리나요?",
             "샤틀레–레알에서 마른라발레–셰시까지 40분 안팎이고, 2026년 1월부터 전 구간 2.55유로입니다."],
            ["12월 31일은 몇 시까지 하나요?",
             "두 파크 모두 9:00에 열어 새벽 1시까지 운영합니다. 1월 1일은 9:30~22:00입니다."],
            ["프리미어 액세스는 꼭 사야 하나요?",
             "주말·방학이면 인기 어트랙션이 60~100분입니다. 1회권 5~23유로로 비싼 두 개만 쓰는 편이 효율적입니다. 얼티밋은 110~230유로입니다."],
        ],
        "published": "2026-11-30",
        "updated": "2026-11-30",
    },
    {
        "slug": "vietnam-phu-quoc-hon-thom-safari-guide",
        "category": "동남아",
        "navTitle": "푸꾸옥 혼똔섬·빈원더스·사파리 3박4일",
        "h1": "혼똔 케이블카 <em>850,000동</em>, 콤보가 <em>50만 동</em> 쌉니다",
        "seoTitle": "푸꾸옥 혼똔섬·빈원더스·사파리 예산 | 트립픽",
        "dek": "혼똔 케이블카 850,000동, 빈원더스 1,050,000동, 사파리 950,000동. 1일 콤보 1,500,000동, 3박4일 일정과 2인 62만~85만 원.",
        "desc": "푸꾸옥 혼똔섬 케이블카·빈원더스·사파리 공식 요금과 운영 시간, 케이블카 점심 운행 중단, 공항 이동 요금, 3박4일 일정과 2인 예산, 건기·우기 시기.",
        "keywords": "푸꾸옥 혼똔섬 케이블카 가격, 푸꾸옥 빈원더스 입장권, 빈펄 사파리 요금, 푸꾸옥 3박4일, 푸꾸옥 콤보 티켓, 푸꾸옥 야시장, 푸꾸옥 그랩 요금",
        "image": "images/v78/vietnam-phu-quoc-hon-thom-safari-guide.jpg",
        "ogImage": "images/og/v78-phuquoc-og.jpg",
        "imageAlt": "푸꾸옥 혼똔 케이블카",
        "imageCredit": "사진: Vivu Vietnam / Wikimedia Commons, CC BY-SA 4.0",
        "tours": ["pqc_golf36", "v74_cebu_bohol_ferry"],
        "essentials": ["vn-esim-usimsa-1d", "cp-adapter-philips-70w"],
        "related": ["phu-quoc-3n4d-4n5d-course", "vietnam-4cities-comparison-guide",
                    "vietnam-esim", "vietnam-souvenir-list", "danang-3n5d-course"],
        "ctaTitle": "푸꾸옥 일정을 내 날짜로",
        "ctaText": "3박4일 날짜를 넣으면 롱비치·즈엉동 숙소와 푸꾸옥 직항을 같은 기준으로 비교합니다.",
        "fxNote": "동 기준 · 100동 = 5.17원",
        "faq": [
            ["혼똔 케이블카 요금은 얼마인가요?",
             "성인 850,000동(약 4만 4천 원), 1~1.4m 700,000동, 1m 미만 무료입니다. 왕복과 아쿠아토피아·엑조티카 입장이 포함됩니다."],
            ["케이블카는 하루 종일 운행하나요?",
             "09:00~11:30, 13:30~17:00 두 구간입니다. 점심시간에는 운행하지 않습니다."],
            ["빈원더스와 사파리를 하루에 다 볼 수 있나요?",
             "가능합니다. 사파리가 16시에 닫으므로 사파리를 먼저 보고 오후에 빈원더스로 이동하세요. 1일 콤보가 1,500,000동입니다."],
            ["공항에서 숙소까지 얼마인가요?",
             "즈엉동까지 그랩 10만~15만 동, 택시 15만~20만 동입니다. 북부 빈펄 권역은 40분~1시간, 35만~45만 동입니다."],
            ["언제 가는 게 좋나요?",
             "건기는 11월~3월이고 1~3월이 가장 안정적입니다. 우기(5~10월)는 값이 내려가지만 케이블카가 멈추는 날이 있습니다."],
        ],
        "published": "2026-11-30",
        "updated": "2026-11-30",
    },
]

EXTRA = {
    "europe-christmas-market-winter-course": {
        "regions": ["eu"],
        "tags": ["크리스마스마켓", "알자스", "빈", "프라하"],
        "stayRegions": [],
        "takeaway": "스트라스부르 11/27~12/24, 콜마르 11/23~12/29, 빈 11/13~12/26, 뉘른베르크 11/27~12/24, 프라하 11/28~1/6입니다. 뱅쇼 4~5유로에 잔 보증금 1유로, 빈 글뤼바인 5.50유로에 머그 5유로입니다.",
        "facts": [["스트라스부르", "12/24까지"], ["프라하", "1/6까지"],
                  ["뱅쇼", "4~5유로"], ["빈 글뤼바인", "5.50유로"],
                  ["TER 콜마르", "6유로~"]],
    },
    "sapporo-snow-festival-2027-guide": {
        "regions": ["jp"],
        "hub": "sapporo",
        "tags": ["삿포로", "눈축제", "겨울"],
        "stayRegions": ["sapporo"],
        "takeaway": "2027 삿포로 눈축제는 2월 4~11일 8일간, 세 회장 모두 무료입니다. 쓰도무는 10~16시, 스스키노 조명은 23시까지이고, 공항에서 삿포로까지 JR 1,230엔입니다.",
        "facts": [["회기", "2/4~2/11"], ["입장료", "무료"],
                  ["쓰도무", "10~16시"], ["공항→삿포로", "1,230엔"],
                  ["대설상", "5기"]],
    },
    "tokyo-newyear-yearend-hours-guide": {
        "regions": ["jp"],
        "hub": "tokyo",
        "tags": ["도쿄", "연말연시", "초매"],
        "stayRegions": ["tokyo"],
        "takeaway": "도쿄 백화점은 12/31 17~18시 마감, 1/1 휴무입니다. 이세탄은 1/2, 다카시마야·도부는 1/3 초매이고, 디즈니 1/1~3 1일권은 11,900엔입니다.",
        "facts": [["이세탄 12/31", "17시"], ["1/1", "백화점 휴무"],
                  ["디즈니 1/1", "11,900엔"], ["스카이라이너", "2,580엔"],
                  ["메이지신궁", "철야"]],
    },
    "osaka-namba-umeda-shopping-taxfree": {
        "regions": ["jp"],
        "hub": "osaka",
        "tags": ["오사카", "면세", "쇼핑"],
        "stayRegions": ["osaka"],
        "takeaway": "2026년 11월 1일부터 리팬드 방식입니다. 같은 점포 하루 세전 5,000엔부터, 소모품 상한 폐지, 다이마루 우메다 면세카운터 10~20시·수수료 최대 2.3%입니다.",
        "facts": [["시행일", "2026-11-01"], ["최저 금액", "5,000엔"],
                  ["소모품 상한", "폐지"], ["다이마루 수수료", "2.3%"],
                  ["면세카운터", "10~20시"]],
    },
    "paris-disneyland-ticket-transfer-guide": {
        "regions": ["eu"],
        "hub": "paris",
        "tags": ["파리", "디즈니랜드", "RER"],
        "stayRegions": ["paris"],
        "takeaway": "1일 1파크 날짜지정권은 52~150유로이고, RER A 마른라발레–셰시는 2.55유로입니다. 12/31은 새벽 1시까지, 프리미어 액세스 1회는 5~23유로입니다.",
        "facts": [["1일권", "52~150유로"], ["RER A", "2.55유로"],
                  ["12/31", "01:00까지"], ["프리미어", "5~23유로"],
                  ["얼티밋", "110~230유로"]],
    },
    "vietnam-phu-quoc-hon-thom-safari-guide": {
        "regions": ["vn"],
        "hub": "phuquoc",
        "tags": ["푸꾸옥", "혼똔섬", "사파리"],
        "stayRegions": [],
        "takeaway": "혼똔 케이블카 850,000동, 빈원더스 1,050,000동, 사파리 950,000동입니다. 1일 콤보는 1,500,000동이고, 케이블카는 09~11:30·13:30~17시에만 운행합니다.",
        "facts": [["혼똔 케이블카", "850,000동"], ["빈원더스", "1,050,000동"],
                  ["사파리", "950,000동"], ["1일 콤보", "1,500,000동"],
                  ["케이블카", "점심 중단"]],
    },
}

BACK = {
    "eastern-europe-prague-vienna-budapest": "europe-christmas-market-winter-course",
    "europe-train-eurail-vs-point": "europe-christmas-market-winter-course",
    "europe-shopping-tax-refund": "europe-christmas-market-winter-course",
    "europe-ees-etias-guide": "europe-christmas-market-winter-course",
    "europe-pickpocket-tax-refund-guide": "europe-christmas-market-winter-course",
    "sapporo-winter": "sapporo-snow-festival-2027-guide",
    "sapporo-biei-winter": "sapporo-snow-festival-2027-guide",
    "sapporo-hokkaido-3n4d-winter": "sapporo-snow-festival-2027-guide",
    "japan-ryokan-onsen-etiquette-budget": "sapporo-snow-festival-2027-guide",
    "japan-shinkansen-jr-pass-guide": "sapporo-snow-festival-2027-guide",
    "tokyo-winter-illumination-yearend-guide": "tokyo-newyear-yearend-hours-guide",
    "tokyo-disney-parks": "tokyo-newyear-yearend-hours-guide",
    "tokyo-subway-ticket": "tokyo-newyear-yearend-hours-guide",
    "tokyo-3n4d-course-budget": "tokyo-newyear-yearend-hours-guide",
    "tokyo-fuji-tour": "tokyo-newyear-yearend-hours-guide",
    "japan-donki-tax-free-guide": "osaka-namba-umeda-shopping-taxfree",
    "osaka-food-route": "osaka-namba-umeda-shopping-taxfree",
    "osaka-amazing-pass": "osaka-namba-umeda-shopping-taxfree",
    "kansai-airport-osaka-kyoto-transfer": "osaka-namba-umeda-shopping-taxfree",
    "osaka-kyoto-3n4d": "osaka-namba-umeda-shopping-taxfree",
    "paris-4n5d-budget": "paris-disneyland-ticket-transfer-guide",
    "paris-metro-navigo-guide": "paris-disneyland-ticket-transfer-guide",
    "paris-london-5n7d": "paris-disneyland-ticket-transfer-guide",
    "phu-quoc-3n4d-4n5d-course": "vietnam-phu-quoc-hon-thom-safari-guide",
    "vietnam-4cities-comparison-guide": "vietnam-phu-quoc-hon-thom-safari-guide",
    "vietnam-esim": "vietnam-phu-quoc-hon-thom-safari-guide",
    "vietnam-souvenir-list": "vietnam-phu-quoc-hon-thom-safari-guide",
    "danang-3n5d-course": "vietnam-phu-quoc-hon-thom-safari-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v78pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v78pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        item = dict(item)
        item["read"] = 12
        g["guides"].append(item)
    for src, dst in BACK.items():
        if src not in known:
            print("  ! 없는 가이드:", src)
            continue
        for x in g["guides"]:
            if x["slug"] == src:
                rel = x.setdefault("related", [])
                if dst not in rel:
                    rel.append(dst)
    for x in g["guides"]:
        rel = [r for r in (x.get("related") or []) if r in known]
        x["related"] = rel
    g["updated"] = "2026-11-30"
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v78pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v78pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
