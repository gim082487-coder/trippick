#!/usr/bin/env python3
"""v103: 신규 가이드 5편(399→404)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v103_guides.py

주제는 기존 399편의 슬러그·제목·키워드·본문을 전수 대조해 겹치지 않는 것으로 골랐다.
(하얼빈·빙등 0건 · 부산/인천 출발 크루즈 전용 글 0건 · 부모님 효도여행 여행지·예산 비교 0건 ·
 2027 벚꽃 개화 시기 0건 · 첫 해외여행 준비 타임라인 0건. 브리프의 유니버설 스튜디오 싱가포르는
 `singapore-sentosa-universal-studios-guide` 가 이미 있어 제외, 호텔 체크인·디파짓은
 `hotel-checkin-upgrade-tips-guide`, 경유·MCT는 `flight-layover-transit-tips-guide` 가 이미 다룸)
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
        "slug": "harbin-ice-festival-3n4d-guide",
        "category": "중국",
        "navTitle": "하얼빈 빙등제 3박4일 — 328위안",
        "h1": "하얼빈 빙등제 3박 4일, <em>빙설대세계 328위안</em>",
        "seoTitle": "하얼빈 빙등제 2026 — 빙설대세계 328위안·인천 직항 2시간 25분·2인 180만 원 | 트립픽",
        "dek": "2026~27 시즌 빙설대세계 성인 입장권은 328위안(12월 4일 발표), 예매는 12월 24일 이후 입장분만 열렸습니다. 개장일은 아직 미발표. 인천 직항 2시간 25분, 1월 평균 -18.4도, 2인 3박 4일 180만~208만 원으로 계산했습니다.",
        "desc": "하얼빈 빙등제 3박4일 총정리. 빙설대세계 328위안(약 64,784원), 12/24 이후 입장분 예매, 지난 시즌 12/17~2/21, 태양도 설박람회 12/27~3/3, 1월 평균 -18.4도, 인천 직항 2시간 25분, 2인 180만~208만 원. 2026-12-08 확인.",
        "keywords": "하얼빈 여행, 하얼빈 빙등제, 빙설대세계, 하얼빈 3박4일, 하얼빈 입장권, 태양도 설조각, 하얼빈 겨울, 중국 무비자, 하얼빈 항공, 방한 준비물",
        "image": "images/v103/harbin-ice-festival-3n4d-guide.jpg",
        "ogImage": "images/og/v103-harbin-og.jpg",
        "imageAlt": "하얼빈 빙설대세계의 얼음 건축물과 조명",
        "imageCredit": "사진: Tracy Hunter / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": ["china-visa-free-alipay-wechat-pay-guide", "beijing-3n4d-course",
                    "sapporo-winter", "winter-travel-destinations",
                    "packing-powerbank-liquid", "first-overseas-trip-preparation-guide"],
        "ctaTitle": "하얼빈 항공·숙소 비교",
        "ctaText": "12월 24일 이후 입장 날짜를 먼저 정하고, 그 주의 항공과 중앙대가 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-08 확인 · 1위안=197.51원 · 빙설대세계 공식 발표·기상청 평년값",
        "faq": [
            ["2026~27 빙설대세계 입장권은 얼마인가요?",
             "성인 표준 입장권이 328위안(약 64,784원)입니다. 2026년 12월 4일 주최 측이 발표했고 지난 시즌과 같은 값입니다. 예매는 12월 6일 09시에 열렸고, 예매 기간에는 12월 24일 이후 사용 날짜만 판매합니다. 아이스쇼는 30위안부터 별도입니다."],
            ["개장일은 언제인가요?",
             "2026년 12월 5일 기준 공식 발표가 없습니다. 주최 측은 12월 중순 개장 예정이라고만 밝혔습니다. 지난 시즌은 12월 17일 10시에 열어 2월 21일에 조기 폐장했고, 그 전 시즌은 12월 21일~2월 26일이었습니다. 국제빙설제 개막식은 3년 연속 1월 5일에 열렸습니다."],
            ["인천에서 얼마나 걸리나요?",
             "직항 평균 2시간 25분이고 하루 3~6편이 뜹니다. 제주항공 7C8905가 08:25, 아시아나 OZ339·대한항공 KE5521이 12:20, 중국남방 CZ684가 13:40, CZ692가 20:45입니다. 12월 왕복은 30만~47만 원대입니다."],
            ["얼마나 추운가요? 무엇을 입어야 하나요?",
             "1월 평균 -18.4도, 평균 최저 -24도이고 한파 때는 -26~-31도까지 내려갑니다. 보온 내의+플리스+엉덩이를 덮는 롱패딩, 방한 부츠(반 사이즈 크게), 귀 덮는 모자와 벙어리장갑이 기본입니다. 실내는 20도 이상이라 겹쳐 입고 외투만 벗어야 합니다."],
            ["중국 무비자는 언제까지인가요?",
             "2026년 12월 1일 중국 외교부가 한국을 포함한 49개국 일반여권의 30일 무비자를 2028년 12월 31일까지 연장한다고 발표했습니다. 관광·비즈니스·친지 방문·경유가 대상이고, 체류일은 입국 다음 날부터 셉니다."],
        ],
    },
    {
        "slug": "busan-incheon-departure-cruise-guide",
        "category": "일정·경비",
        "navTitle": "부산·인천 출발 크루즈 — 178만 원과 숨은 비용",
        "h1": "부산·인천 출발 크루즈, <em>표시가 178만 원</em>에 붙는 돈",
        "seoTitle": "부산·인천 출발 크루즈 2026 — 코스타 세레나 5박6일 178만 원·숨은 비용 총정리 | 트립픽",
        "dek": "부산 왕복 5박 6일은 표시가 178만 원에 선내팁 $80·일본 출국세 $25가 붙습니다. 인천 편도 9박은 293만 7,000원에 서비스차지 $180과 도쿄발 항공이 더해져 1인 330만~343만 원. 두 구조의 총액과 승선 서류를 정리했습니다.",
        "desc": "부산·인천 출발 크루즈 총정리. 코스타 세레나 5박6일 내측 178만~208만 원, 선내팁 성인 $80·소아 $40, 일본 출국세 약 $25, 기항지 관광 18~28만 원, 인천 NCL 제이드 9박 293만 7,000원+서비스차지 $180, 인천항 2026 모항 12항차. 2026-12-08 확인.",
        "keywords": "부산 출발 크루즈, 인천 출발 크루즈, 코스타 세레나, 크루즈 여행 비용, 크루즈 선내팁, 5박6일 크루즈, 노르웨지안 제이드, 크루즈 준비물, 크루즈 승선 서류, 부산항 크루즈",
        "image": "images/v103/busan-incheon-departure-cruise-guide.jpg",
        "ogImage": "images/og/v103-cruise-og.jpg",
        "imageAlt": "항구에 정박한 코스타 세레나 크루즈선",
        "imageCredit": "사진: 高雄市政府海洋局 / Wikimedia Commons, Attribution",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-gan65w-homeplanet", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-luggagescale-homeplanet"],
        "related": ["busan-haeundae-gwangalli-2d", "fukuoka-2n3d-budget-course-guide",
                    "dutyfree-pickup-counter-guide", "travel-insurance-guide",
                    "flight-layover-transit-tips-guide", "parents-overseas-trip-destinations-budget-guide"],
        "ctaTitle": "크루즈 항차·선실 비교",
        "ctaText": "출항일과 선실 등급을 같은 날짜로 놓고, 선내팁·출국세·귀국 항공까지 더한 총액으로 비교하세요.",
        "fxNote": "2026-12-08 확인 · 1달러=1,312.34원 · 여행사 공개 요금·선사 안내",
        "faq": [
            ["부산 출발 5박 6일 크루즈 총액은 얼마인가요?",
             "내측 선실 표시가 178만 원에 선내 서비스 팁 $80(104,987원)과 일본 출국세 $25(32,808원)가 붙어 1인 191만 원대입니다. 기항지 관광 2곳(18만~28만 원)을 넣으면 1인 226만~276만 원, 2인 451만~552만 원입니다."],
            ["표시가에 포함된 것은 무엇인가요?",
             "객실 요금, 항만세, 전 일정 선내 식사(뷔페·정찬), 공연과 선내 프로그램, 인솔자 동행, 여행자보험이 포함됩니다. 상품에 따라 무제한 음료 패키지(맥주·소다·생수)가 더해집니다. 유료 시설(스파·면세점)과 기항지 관광은 별도입니다."],
            ["인천 출발은 왜 더 비싼가요?",
             "편도라 도쿄에서 내려 항공으로 돌아와야 하기 때문입니다. 9박 표시가 293만 7,000원에 서비스 차지 $180(236,220원), 도쿄→인천 편도 항공 6만~19만 원, 인천항 주차 분담이 더해져 1인 330만~343만 원입니다."],
            ["승선할 때 여권 유효기간은 얼마나 남아야 하나요?",
             "하선일 기준 6개월 이상입니다. 긴급여권은 승선이 거부될 수 있습니다. 온라인 체크인은 출발 45일 전부터 열리고, 해외 결제 가능한 신용카드를 승선카드에 등록해야 합니다. 체크카드는 보증금·환불 처리에서 오류가 나기 쉽습니다."],
            ["멀미가 걱정됩니다. 어떤 배가 덜 흔들리나요?",
             "11만 톤급 코스타 세레나는 소형 선박보다 흔들림이 적습니다. 스코폴라민 패치는 처방이 필요하고 출발 4시간 전에 붙이는 방식입니다. 선실은 배의 중앙·낮은 층이 덜 흔들립니다."],
        ],
    },
    {
        "slug": "parents-overseas-trip-destinations-budget-guide",
        "category": "일정·경비",
        "navTitle": "부모님 해외여행 5곳 — 2인 54만~127만 원",
        "h1": "부모님 모시고 갈 해외여행 5곳, <em>2인 3박 54만~127만 원</em>",
        "seoTitle": "부모님 해외여행 추천 5곳 2026 — 비행시간·3박 숙소·2인 예산 비교 | 트립픽",
        "dek": "후쿠오카 1시간 20분·110만 원, 오사카 1시간 40분·54만 원, 오키나와 2시간 15분·93만 원, 타이베이 2시간 30분·127만 원, 다낭 4시간 30분·90만 원. 비행시간과 공항 이동, 70세 이상 공항 혜택까지 비교했습니다.",
        "desc": "부모님 해외여행 5곳 비교. 후쿠오카 3박 숙소 519,351원·2인 총액 110만 원, 오사카 137,247원·54만 원, 오키나와 199,200원·93만 원, 타이베이 499,164원·127만 원, 다낭 229,359원·90만 원. 70세 이상 교통약자우대·보험 가입 연령 정리. 2026-12-08 확인.",
        "keywords": "부모님 해외여행, 효도여행, 부모님 여행 추천, 부모님 모시고 여행, 70세 이상 여행, 고령자 여행자보험, 부모님 후쿠오카, 부모님 다낭, 부모님 오키나와, 효도여행 예산",
        "image": "images/v103/parents-overseas-trip-destinations-budget-guide.jpg",
        "ogImage": "images/og/v103-parents-og.jpg",
        "imageAlt": "후쿠오카 하카타의 거리 풍경",
        "imageCredit": "사진: Hirho / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-neckpillow-rango", "cp-carrier-botn-20", "cp-luggagescale-homeplanet"],
        "related": ["parents-family-travel-tips-guide", "fukuoka-2n3d-budget-course-guide",
                    "okinawa-3n4d-course", "danang-hoian-3n5d",
                    "taipei-3n4d-course-budget", "travel-insurance-guide"],
        "ctaTitle": "목적지 2곳으로 좁혀 비교",
        "ctaText": "비행시간이 비슷한 두 곳을 골라 같은 날짜의 항공·3박 숙소 총액을 나란히 놓아 보세요.",
        "fxNote": "2026-12-08 확인 · 숙소 2026-11-19~20 1박 2인 세금 포함 · 항공 1월 최저 기록",
        "faq": [
            ["부모님과 가기 가장 편한 곳은 어디인가요?",
             "후쿠오카입니다. 인천에서 1시간 20분(김해 55분)이고 공항에서 하카타역까지 지하철 5분입니다. 짐을 끌고 이동하는 시간이 20분 안쪽이라 비행과 이동을 힘들어하시는 부모님께 가장 안전합니다."],
            ["2인 3박 예산은 목적지별로 얼마인가요?",
             "항공·숙소·공항 이동 기준으로 오사카 약 54만 원, 다낭 약 90만 원, 오키나와 약 93만 원, 후쿠오카 약 110만 원, 타이베이 약 127만 원입니다. 식사·입장료는 3박 4일 2인 24만~45만 원이 더해집니다."],
            ["70세 이상이 공항에서 받을 수 있는 혜택은 무엇인가요?",
             "인천공항 교통약자우대출구를 쓸 수 있습니다(70세 이상·보행상 장애인·7세 미만·임산부, 동반 3인까지). 항공사 체크인 카운터에서 확인받아 카드를 받으면 전용 출국장으로 갑니다. 휠체어 무료 대여와 전동차 이동은 헬프데스크 1577-2600으로 신청합니다."],
            ["80세 부모님도 여행자보험에 가입할 수 있나요?",
             "상품이 크게 줄지만 가입은 가능합니다. 카카오페이손보는 79세까지, 라이나손보는 온라인 70세까지(초과는 콜센터), 삼성화재는 80세 이상을 인천공항 데스크에서 받습니다. 투어세이프는 71~90세 실버 플랜이 있고 80세 이상은 최대 1개월만 가입됩니다."],
            ["며칠이 적당한가요?",
             "3박 4일이 적당합니다. 하루에 두 곳(오전 1·오후 1)만 넣고 16시 30분에는 숙소로 돌아오는 일정이 체력 부담이 가장 적습니다. 오키나와·다낭처럼 이동이 긴 곳은 4박 5일로 늘리는 편이 낫습니다."],
        ],
    },
    {
        "slug": "japan-cherry-blossom-2027-forecast-guide",
        "category": "계절·월별",
        "navTitle": "2027 벚꽃 — 도쿄 3월 24일·삿포로 5월 1일",
        "h1": "2027 일본 벚꽃, <em>도쿄 3월 24일·삿포로 5월 1일</em>",
        "seoTitle": "2027 일본 벚꽃 개화 시기 — 도쿄 3월 24일·오사카 3월 27일·예보 발표 전 평년값 | 트립픽",
        "dek": "2027년 벚꽃 예보는 2026년 11월 24일 기준 아직 없습니다. 기상청 평년값은 후쿠오카 3월 22일, 도쿄 3월 24일, 교토 3월 26일, 오사카 3월 27일, 삿포로 5월 1일. 2026년 실제 기록과 30년 변동 폭, 예약 시점을 정리했습니다.",
        "desc": "2027 일본 벚꽃 개화 시기 총정리. 평년 개화 도쿄 3/24·만개 3/31, 후쿠오카 3/22, 교토 3/26, 오사카 3/27, 삿포로 5/1, 2026 실제 도쿄 3/19, 예보 발표 12월 중순~1월 말, 3박 2인 도쿄 112만·오사카 54만 원. 2026-12-08 확인.",
        "keywords": "2027 벚꽃, 일본 벚꽃 개화 시기, 벚꽃 예보, 도쿄 벚꽃, 오사카 벚꽃, 교토 벚꽃, 벚꽃 여행 예약, 벚꽃 명소, 후쿠오카 벚꽃, 삿포로 벚꽃",
        "image": "images/v103/japan-cherry-blossom-2027-forecast-guide.jpg",
        "ogImage": "images/og/v103-sakura-og.jpg",
        "imageAlt": "치도리가후치 해자의 벚꽃과 보트",
        "imageCredit": "사진: Kirin7739 / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-umbrella-crocodile", "cp-adapter-nemotab", "cp-powerbank-spidy", "cp-neckpillow-rango"],
        "related": ["spring-travel-destinations", "tokyo-3n4d-course-budget",
                    "osaka-kyoto-3n4d", "kyoto-2n3d-course-budget",
                    "japan-travel-tips-2026-essentials-guide", "tokyo-shibuya-sky-reservation-sunset-guide"],
        "ctaTitle": "벚꽃 시즌 항공·숙소",
        "ctaText": "취소 가능한 숙소를 먼저 잡고, 예보가 나온 뒤 날짜를 조정하는 순서가 안전합니다.",
        "fxNote": "2026-12-08 확인 · 기상청 1991~2020 평년값 · 숙소 2026-11 조회",
        "faq": [
            ["2027년 벚꽃 예보는 나왔나요?",
             "2026년 11월 24일 기준으로 일본기상(주)·웨더뉴스·일본기상협회 모두 2027년 예보를 내지 않았습니다. 지난 시즌 첫 예보는 각각 2025년 12월 18일, 2026년 1월 8일, 2026년 1월 29일이었습니다. 일본 기상청은 2010년부터 개화 예보를 하지 않고 관측만 합니다."],
            ["도쿄 벚꽃은 언제 피나요?",
             "평년(1991~2020) 개화는 3월 24일, 만개는 3월 31일입니다. 2026년에는 3월 19일에 피어 5일 빨랐고 3월 28일에 만개했습니다. 30년 기록에서 가장 빠른 해는 3월 14일, 가장 늦은 해는 3월 31일로 17일 차이가 났습니다."],
            ["3월 말에 가면 어디가 좋나요?",
             "평년 만개 기준으로 후쿠오카와 도쿄가 3월 31일, 교토·오사카가 4월 4일입니다. 4월 둘째 주는 센다이·가나자와, 4월 넷째 주는 아오모리·하코다테, 5월 첫째 주는 삿포로가 맞습니다."],
            ["예약은 언제 해야 하나요?",
             "숙소를 12월에 취소 가능 조건으로 먼저 잡고, 1월에 항공을 발권합니다. 투어와 철도권은 예보가 안정되는 2월 이후에 확정하세요. 3월 말 도쿄·교토 숙소는 평시의 1.5~2배까지 오릅니다."],
            ["벚꽃 여행 3박 4일 비용은 얼마인가요?",
             "2인 기준 숙소와 항공을 합쳐 도쿄 약 112만 원, 후쿠오카 약 110만 원, 삿포로 약 86만 원, 오사카 약 54만 원입니다. 벚꽃 성수기에는 숙소가 더 오르므로 이 값을 하한선으로 보세요."],
        ],
    },
    {
        "slug": "first-overseas-trip-preparation-guide",
        "category": "준비물·경비",
        "navTitle": "첫 해외여행 — 8주 준비 달력",
        "h1": "첫 해외여행, <em>출발 8주 전</em>부터 만드는 달력",
        "seoTitle": "첫 해외여행 준비 2026 — 여권 52,000원·공항 3시간·면세 800달러 총정리 | 트립픽",
        "dek": "여권 10년 58면 52,000원에 근무일 8일, 인천공항은 출발 3시간 전, 체크인은 60분 전 마감. 액체 100ml·보조배터리 2개·면세 800달러까지, 첫 여행에서 틀리는 것만 모았습니다.",
        "desc": "첫 해외여행 준비 총정리. 여권 52,000원·온라인 8일, 인천공항 3시간 전·체크인 60분 전 마감, 액체 100ml·보조배터리 2개 160Wh, 면세 800달러·주류 2L, eSIM 4일 2,360원 vs 로밍 39,600원, 3박4일 59만~155만 원. 2026-12-08 확인.",
        "keywords": "첫 해외여행, 해외여행 준비물, 여권 발급 비용, 공항 3시간, 보조배터리 기내, 면세 한도 800달러, 해외 eSIM, 여행자보험, 첫 여행 체크리스트, 해외여행 예산",
        "image": "images/v103/first-overseas-trip-preparation-guide.jpg",
        "ogImage": "images/og/v103-first-og.jpg",
        "imageAlt": "인천국제공항 출국장",
        "imageCredit": "사진: Jnpet / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-carrier-botn-20", "cp-compress-urbantrip"],
        "related": ["passport-application-guide", "airport-checkin-customs-guide",
                    "entry-immigration-guide", "esim-roaming-insurance-guide",
                    "packing-powerbank-liquid", "travel-card-packing-guide"],
        "ctaTitle": "첫 여행 항공·숙소",
        "ctaText": "출발일을 3일 단위로 바꿔 항공 최저가를 잡고, 공항에서 한 번에 오는 역의 숙소를 고르세요.",
        "fxNote": "2026-12-08 확인 · 외교부·인천공항공사·관세청·국토교통부 기준",
        "faq": [
            ["여권은 언제 만들어야 하나요?",
             "출발 8주 전입니다. 성인 10년 복수여권 58면이 52,000원, 26면이 49,000원이고 2026년 3월 1일부터 이 값입니다. 온라인 재발급은 접수부터 수령까지 근무일 8일이 걸리고, 생애 첫 여권은 주민센터·시도청에 직접 가야 합니다."],
            ["공항에는 몇 시간 전에 가야 하나요?",
             "인천공항은 출발 3시간 전, 지방 공항은 2시간 전이 기준입니다. 대한항공 국제선 체크인은 60분 전, 아시아나는 50분 전에 닫히고 탑승은 30분 전에 시작해 10분 전에 마감됩니다."],
            ["보조배터리는 어떻게 가져가나요?",
             "기내에만 들고 탈 수 있습니다. 1인 2개, 각 160Wh(약 43,000mAh) 이하이고 위탁수하물은 어떤 용량도 안 됩니다. 2026년 4월 20일부터 기내에서 충전·사용도 금지라 몸에 소지하거나 좌석 앞 주머니에 넣어야 합니다."],
            ["면세 한도는 얼마인가요?",
             "1인 800달러입니다. 술은 2리터·400달러 이하이면 병 수 제한이 없고, 향수 100ml·담배 200개가 기준입니다. 자진신고하면 산출세액의 30%(최대 15만 원)를 감면받습니다."],
            ["해외 통신은 무엇이 가장 싼가요?",
             "4일 기준 eSIM 500MB/일 4장이 2,360원으로 가장 쌉니다. 무제한 eSIM은 20,130원, 유심 12,000~15,000원, 포켓와이파이 8,000~12,000원, 통신사 로밍은 39,600원입니다. eSIM은 출발 1~2일 전 집 와이파이에서 설치하세요."],
        ],
    },
]

BACK = {
    "china-visa-free-alipay-wechat-pay-guide": ["harbin-ice-festival-3n4d-guide", "first-overseas-trip-preparation-guide"],
    "beijing-3n4d-course": ["harbin-ice-festival-3n4d-guide"],
    "shanghai-2n3d-3n4d-course": ["harbin-ice-festival-3n4d-guide"],
    "sapporo-winter": ["harbin-ice-festival-3n4d-guide"],
    "winter-travel-destinations": ["harbin-ice-festival-3n4d-guide"],
    "packing-powerbank-liquid": ["harbin-ice-festival-3n4d-guide", "first-overseas-trip-preparation-guide"],
    "busan-haeundae-gwangalli-2d": ["busan-incheon-departure-cruise-guide"],
    "fukuoka-2n3d-budget-course-guide": ["busan-incheon-departure-cruise-guide"],
    "dutyfree-pickup-counter-guide": ["busan-incheon-departure-cruise-guide"],
    "travel-insurance-guide": ["busan-incheon-departure-cruise-guide", "parents-overseas-trip-destinations-budget-guide"],
    "flight-layover-transit-tips-guide": ["busan-incheon-departure-cruise-guide"],
    "parents-family-travel-tips-guide": ["parents-overseas-trip-destinations-budget-guide"],
    "okinawa-3n4d-course": ["parents-overseas-trip-destinations-budget-guide"],
    "danang-hoian-3n5d": ["parents-overseas-trip-destinations-budget-guide"],
    "taipei-3n4d-course-budget": ["parents-overseas-trip-destinations-budget-guide"],
    "spring-travel-destinations": ["japan-cherry-blossom-2027-forecast-guide"],
    "tokyo-3n4d-course-budget": ["japan-cherry-blossom-2027-forecast-guide"],
    "osaka-kyoto-3n4d": ["japan-cherry-blossom-2027-forecast-guide"],
    "kyoto-2n3d-course-budget": ["japan-cherry-blossom-2027-forecast-guide"],
    "japan-travel-tips-2026-essentials-guide": ["japan-cherry-blossom-2027-forecast-guide"],
    "passport-application-guide": ["first-overseas-trip-preparation-guide"],
    "airport-checkin-customs-guide": ["first-overseas-trip-preparation-guide"],
    "entry-immigration-guide": ["first-overseas-trip-preparation-guide"],
    "esim-roaming-insurance-guide": ["first-overseas-trip-preparation-guide"],
    "travel-card-packing-guide": ["first-overseas-trip-preparation-guide"],
    "visa-free-stay-duration-guide": ["harbin-ice-festival-3n4d-guide"],
}

EXTRA = {
    "harbin-ice-festival-3n4d-guide": {"hub": None, "regions": ["cn"], "tags": ["겨울", "동선"], "stayRegions": []},
    "busan-incheon-departure-cruise-guide": {"hub": None, "regions": ["kr"], "tags": ["크루즈", "경비"], "stayRegions": []},
    "parents-overseas-trip-destinations-budget-guide": {"hub": None, "regions": ["jp", "vn", "tw"], "tags": ["효도", "경비"], "stayRegions": []},
    "japan-cherry-blossom-2027-forecast-guide": {"hub": None, "regions": ["jp"], "tags": ["벚꽃", "시즌"], "stayRegions": ["tokyo", "osaka"]},
    "first-overseas-trip-preparation-guide": {"hub": None, "regions": ["etc"], "tags": ["준비", "항공"], "stayRegions": []},
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v103pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v103pre")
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
    if not (DATA / "guide_extra.json.bak-v103pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v103pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 부산 허브에 크루즈 글을 넣는다(허브 → 글 내부 링크)
    hp = DATA / "city_hubs.json"
    data = json.loads(hp.read_text(encoding="utf-8"))
    for hub in data["cities"]:
        if hub["slug"] == "busan":
            lst = hub.setdefault("guides", [])
            if "busan-incheon-departure-cruise-guide" not in lst:
                lst.insert(0, "busan-incheon-departure-cruise-guide")
    hp.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    by = {x["slug"]: x for x in g["guides"]}
    for item in NEW:
        s = item["slug"]
        back = [r for r in by[s]["related"] if s in (by[r].get("related") or [])]
        print(f"  · {s} | related {len(by[s]['related'])} · 양방향 {len(back)} · faq {len(item['faq'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
