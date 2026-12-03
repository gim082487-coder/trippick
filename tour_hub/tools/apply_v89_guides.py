#!/usr/bin/env python3
"""v89: 신규 가이드 4편의 guides.json·guide_extra.json 항목 추가, related 역링크,
그리고 목적지-상품 불일치(v84 백로그) 5편의 대표 투어 매핑 교정.

    python3 tools/apply_v89_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-03"
FX_JPY = "엔 기준 · 100엔 = 824.24원(2026-12-03 고시)"
FX_TWD = "1대만달러 = 40.2398원(2026-12-03 고시)"

NEW = [
    {
        "slug": "fukuoka-2n3d-budget-course-guide",
        "category": "일본",
        "navTitle": "후쿠오카 2박 3일 — 항공 빼고 33만 7천",
        "h1": "후쿠오카 2박 3일, <em>항공 빼고 33만 7,637원</em>", 
        "seoTitle": "후쿠오카 2박3일 경비·코스 총정리 (2026) — 항공 제외 1인 337,637원 | 트립픽",
        "dek": "숙소 2박 173,117원, 유후인 버스투어 56,050원, 교통 9,561원, 식비 98,909원. 항공을 빼면 1인 337,637원이고, 산큐패스는 이 일정에서 89,348원 손해입니다.",
        "desc": "후쿠오카 2박 3일 실제 경비를 항목별로 계산했습니다. 하카타·텐진 숙소 4곳, 공항 260엔, 유후인 투어와 직접 이동 비교, 산큐패스 손익, 12월 식비와 료칸 추가 비용까지 2026-12-03 값으로.",
        "keywords": "후쿠오카 2박3일 경비, 후쿠오카 여행 비용, 후쿠오카 2박3일 코스, 하카타 숙소 추천, 유후인 버스투어 가격, 산큐패스 손해, 후쿠오카 12월 여행, 후쿠오카 식비, 후쿠오카 공항 지하철 260엔",
        "image": "images/v89/fukuoka-2n3d-budget-course-guide.jpg",
        "ogImage": "images/og/v89-fukuoka-og.jpg",
        "imageAlt": "해 질 무렵의 캐널시티 하카타와 운하",
        "imageCredit": "사진: そらみみ / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "fukuoka",
        "tours": ["fk_g", "v78_fukuoka_dazaifu_yufuin", "v73_fuk_airport_bus"],
        "essentials": ["jp-esim-usimsa-3d", "cp-powerbank-spidy", "cp-adapter-nemotab"],
        "related": ["fukuoka-yufuin-3n4d-course", "fukuoka-travel-tips-local-guide",
                    "fukuoka-hakata-tenjin-shopping-guide", "fukuoka-mojiko-shimonoseki-daytrip",
                    "fukuoka-yufuin-no-mori-vs-bus-reservation-guide", "osaka-vs-fukuoka-comparison",
                    "japan-winter-clothing"],
        "ctaTitle": "내 날짜로 후쿠오카 경비 다시 계산",
        "ctaText": "출발일과 인원을 넣으면 인천–후쿠오카 항공과 하카타·텐진 숙소를 같은 기준으로 계산합니다.",
        "fxNote": FX_JPY,
        "faq": [
            ["2박 3일에 얼마 드나요?",
             "항공을 빼면 1인 337,637원입니다. 숙소 2박 173,117원, 유후인 버스투어 56,050원, 공항·시내 교통 9,561원, 3일 식비 98,909원을 더한 값이고, 항공을 넣으면 52만~62만 원대가 됩니다."],
            ["하카타와 텐진 중 어디에 묵나요?",
             "공항과 유후인 버스터미널이 모두 하카타에 있어 2박 3일에는 하카타가 이동을 두 번 줄여 줍니다. 텐진은 지하상가·백화점과 붙어 저녁 시간이 편하고, 같은 날짜 1박 2인 기준 173,117원과 306,767원으로 차이가 납니다."],
            ["산큐패스를 사야 하나요?",
             "이 일정에서는 사면 손해입니다. 실제 교통비가 1,160엔(9,561원)인데 패스는 12,000엔(98,909원)이라 89,348원이 그냥 사라집니다. 하카타↔유후인을 왕복 두 번 하거나 규슈를 넓게 돌 때만 이득입니다."],
            ["유후인은 투어와 직접 가는 것 중 뭐가 낫나요?",
             "2박 3일이면 투어가 낫습니다. 고속버스 왕복이 53,576원이라 투어(56,050원)와 2,500원 차이인데, 투어는 다자이후와 유후다케까지 붙습니다. 다만 유후인 자유 시간이 1시간 30분 안팎으로 짧습니다."],
            ["료칸 1박을 넣으면 얼마나 더 드나요?",
             "12월 평균 2인 1박 2식 63,800엔 기준으로 1인 262,933원이 붙고, 하카타 1박을 빼면 순증 176,374원입니다. 입욕세 250엔은 별도이고, 주말·연말에는 평일보다 2만 엔 이상 오릅니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "tokyo-narita-skyliner-nex-bus-guide",
        "category": "일본",
        "navTitle": "나리타 → 도쿄 — 스카이라이너 vs N'EX vs 버스",
        "h1": "나리타에서 도쿄, <em>2,580엔과 1,500엔</em> 사이",
        "seoTitle": "나리타공항 도쿄 이동 — 스카이라이너·N'EX·리무진·저가버스 | 트립픽",
        "dek": "우에노·닛포리면 스카이라이너 2,580엔, 도쿄역·신주쿠면 N'EX 3,140~3,330엔, 돈이 먼저면 TYO-NRT 1,500엔. 2인 왕복 차이는 최대 8만 5천 원입니다.",
        "desc": "나리타공항에서 도쿄 시내로 가는 네 가지 방법을 목적지별 총액으로 비교했습니다. 스카이라이너 온라인 판매 중단(11/12~18)과 11/19 재개, N'EX 외국인 왕복권 5,200엔, 리무진·저가버스 노선과 정액 택시까지 2026-12-03 확인값.",
        "keywords": "나리타공항 도쿄 이동, 스카이라이너 요금 2580엔, 나리타 익스프레스 3140엔, 리무진버스 3100엔, TYO-NRT 1500엔, 스카이라이너 티켓리스 중단, 나리타공항 우에노 가는 법, NEX 왕복권 5200엔",
        "image": "images/v89/tokyo-narita-skyliner-nex-bus-guide.jpg",
        "ogImage": "images/og/v89-narita-og.jpg",
        "imageAlt": "나리타공항에 정차한 게이세이 스카이라이너 AE 계열 전동차",
        "imageCredit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "tokyo",
        "tours": ["tk_g", "v78_tokyo_fuji_hakone_owakudani"],
        "essentials": ["tokyo-skyliner", "tokyo-metro-pass", "jp-esim-trip-37658069"],
        "related": ["narita-haneda-transfer", "tokyo-3n4d-course-budget",
                    "tokyo-subway-pass-vs-suica-guide", "tokyo-newyear-yearend-hours-guide",
                    "tokyo-package-4d-vs-3d", "japan-ic-card", "travel-card-fees-comparison"],
        "ctaTitle": "도착일 기준으로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 나리타·하네다 항공과 우에노·신주쿠 숙소를 같은 기준으로 계산합니다.",
        "fxNote": FX_JPY,
        "faq": [
            ["스카이라이너 온라인 표는 지금 살 수 있나요?",
             "살 수 있습니다. 티켓리스·e-티켓·여행사 구매가 2026-11-12부터 18일까지 중단됐다가 11월 19일 04:30에 재개됐습니다. 재개 직후에는 접속이 몰릴 수 있어 출발 전날까지 결제를 끝내 두는 편이 안전합니다."],
            ["우에노와 신주쿠 중 어디로 들어가야 하나요?",
             "숙소가 우에노·닛포리·아사쿠사면 스카이라이너(2,580엔)가 36~41분으로 가장 빠릅니다. 신주쿠·시부야·도쿄역이면 N'EX가 환승 없이 3,140~3,330엔이고, 신주쿠는 리무진버스(3,600엔)보다 싸고 빠릅니다."],
            ["가장 싼 방법은 무엇인가요?",
             "TYO-NRT 저가버스 1,500엔입니다. 도쿄역까지 최단 65분이고 예약 없이 자유석으로 탑니다. 다만 조조·심야편은 3,000엔으로 두 배이고, 짐은 1개·세 변 합 158cm까지입니다."],
            ["2인 왕복으로 얼마나 차이 나나요?",
             "우에노 기준 게이세이 본선 34,948원과 스카이라이너 85,062원으로 5만 원 차이입니다. 도쿄역은 TYO-NRT 49,455원과 N'EX 103,524원까지 벌어져, 2인 왕복 최대 차이가 8만 5천 원입니다."],
            ["N'EX 왕복권이 따로 있다던데요?",
             "외국 여권 소지자는 N'EX 도쿄 왕복권 5,200엔(42,860원)을 쓸 수 있습니다. 일반 왕복 6,280엔보다 1,080엔 싸고, 14일 안에 사용해야 하며 일본 국적자는 살 수 없습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "tokyo-disneysea-fantasy-springs-dpa-guide",
        "category": "일본",
        "navTitle": "판타지 스프링스 — 스탠바이패스 없음·DPA",
        "h1": "판타지 스프링스, <em>스탠바이패스는 없습니다</em>",
        "seoTitle": "판타지 스프링스 입장·DPA 총정리 2026 — 스탠바이패스 폐지 | 트립픽",
        "dek": "구역 입장 제한은 2025년 1월, 어트랙션 스탠바이 패스는 2025년 4월 1일 폐지됐습니다. 지금은 일반 줄이나 DPA(프로즌 2,500엔·피터팬·라푼젤 2,000엔) 두 가지뿐입니다.",
        "desc": "판타지 스프링스 입장 방식이 세 번 바뀐 과정과 현재 규정을 정리했습니다. 어트랙션 4종의 DPA 가격·키 제한, 12월 날짜별 1일권, 2인 예산 3안, 당일 시간표와 먹거리·숙소까지 2026-12-03 확인값.",
        "keywords": "도쿄 디즈니씨 판타지 스프링스, 판타지 스프링스 스탠바이패스 폐지, 디즈니 프리미어 액세스 가격, 프로즌 저니 2500엔, 피터팬 102cm, 디즈니씨 12월 입장권, 판타지 스프링스 입장 제한, 디즈니씨 DPA 매진",
        "image": "images/v89/tokyo-disneysea-fantasy-springs-dpa-guide.jpg",
        "ogImage": "images/og/v89-disney-og.jpg",
        "imageAlt": "도쿄 디즈니씨 판타지 스프링스 전경과 프로즌 킹덤",
        "imageCredit": "사진: Fred Cherrygarden / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "tokyo",
        "tours": ["tk_p2", "tk_g"],
        "essentials": ["jp-esim-usimsa-3d-tokyo", "cp-powerbank-spidy", "cp-adapter-nemotab"],
        "related": ["tokyo-disney-parks", "tokyo-3n4d-course-budget",
                    "tokyo-winter-illumination-yearend-guide", "tokyo-newyear-yearend-hours-guide",
                    "tokyo-subway-pass-vs-suica-guide", "osaka-usj-winter-super-nintendo-guide"],
        "ctaTitle": "디즈니 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 도쿄 항공과 마이하마 숙소를 같은 기준으로 계산합니다.",
        "fxNote": FX_JPY,
        "faq": [
            ["판타지 스프링스에 들어가려면 패스가 필요한가요?",
             "필요 없습니다. 구역 입장 제한은 2025년 1월에 풀렸고, 지금은 디즈니씨 표만 있으면 다른 테마 포트처럼 걸어서 들어갑니다. 혼잡이 극에 달하면 당일 운영이 바뀔 수 있으니 방문 전날 앱 공지를 확인하세요."],
            ["스탠바이 패스는 언제 없어졌나요?",
             "어트랙션 스탠바이 패스는 2025년 4월 1일 폐지됐습니다. 그전에는 앱에서 패스를 받아야 탔지만, 지금은 일반 대기줄에 서거나 DPA를 사는 두 가지뿐입니다."],
            ["DPA는 얼마이고 어떻게 사나요?",
             "프로즌 저니 2,500엔(20,606원), 라푼젤·피터팬 2,000엔(16,485원)입니다. 파크 입장 후 공식 앱에서만 살 수 있고, 1인 1회·어트랙션별이며 60분이 지나거나 이용 시간이 되면 다음 DPA를 살 수 있습니다."],
            ["아이 키 제한이 있나요?",
             "피터팬의 네버랜드 어드벤처만 102cm 이상입니다. 프로즌 저니·라푼젤·팅커벨은 제한이 없고, 프로즌 저니는 어린이를 무릎에 앉히고 탈 수 있습니다. 102cm 미만이면 DPA를 사도 피터팬은 탈 수 없습니다."],
            ["2인이 하루 얼마 드나요?",
             "12월 초 평일 기준 1일권 2장 21,800엔 + DPA 2종 9,000엔 + 리조트라인 1,200엔 = 32,000엔(263,757원)입니다. 12월 25일은 입장권만 24,800엔(204,412원)이라 날짜를 3주 당기면 24,727원이 남습니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "taipei-yehliu-shifen-jiufen-bus-vs-taxi-guide",
        "category": "대만·괌",
        "navTitle": "예스진지 — 버스 vs 택시 vs 단독차량",
        "h1": "예스진지, <em>버스 47,322원 vs 차량 35만 원</em>",
        "seoTitle": "타이베이 예류·스펀·지우펀 교통 비교 2026 — 버스 47,322원 vs 택시·단독차량 | 트립픽",
        "dek": "2인이면 대중교통 47,322원, 4인이면 개별 택시 1인 33,067원이 가장 쌉니다. 세 곳을 하루에 돌려면 차량이 필요한데 국내 상품 35만 원과 현지 업체 152,911원이 두 배 차이입니다.",
        "desc": "예스진지를 버스·기차, 버스투어, 택시, 단독차량 네 방법으로 비교했습니다. 구간별 버스 요금과 택시 미터 계산, 현지 업체 8시간 요금, 실제 판매 상품 가격, 하루 동선과 주말 통제까지 2026-12-03 값.",
        "keywords": "예스진지 투어 가격, 타이베이 예류 지우펀 버스, 지우펀 1062 94NT, 예류지질공원 입장료 120NT, 타이베이 택시 요금 85NT, 타이베이 단독차량 8시간, 예스진지 대중교통 동선",
        "image": "images/v89/taipei-yehliu-shifen-jiufen-bus-vs-taxi-guide.jpg",
        "ogImage": "images/og/v89-taipei-og.jpg",
        "imageAlt": "예류지질공원의 버섯바위 여왕머리와 관람객",
        "imageCredit": "사진: 姜 明雄 / Wikimedia Commons, CC0",
        "toolHub": "taipei",
        "tours": ["tw_g", "v78_taipei_yehliu_jiufen", "v78_taipei_yehliu_geopark"],
        "essentials": ["tw-esim-usimsa-3d", "cp-umbrella-crocodile", "cp-powerbank-spidy"],
        "related": ["taipei-yehliu", "taipei-jiufen-shifen-pingxi-guide",
                    "taipei-3n4d-course-budget", "taiwan-taipei-airport-mrt-vs-kuokuang-bus-guide",
                    "taipei-food-route", "taiwan-transport-thsr-guide"],
        "ctaTitle": "타이베이 날짜로 투어·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 인천–타이베이 항공과 시먼·타이베이역 숙소를 같은 기준으로 계산합니다.",
        "fxNote": FX_TWD,
        "faq": [
            ["2인이면 어떤 방법이 가장 싼가요?",
             "버스·기차로 잇는 대중교통이 47,322원입니다. 1815 예류 198NT, 예류 입장 240NT, 이동 60NT, 핑시선 1일권 160NT, 천등 300NT, 856 30NT, 1062 188NT를 2인 기준으로 더한 값입니다."],
            ["4인이면 택시가 더 싼가요?",
             "네. 타이베이→예류→지우펀→타이베이 3구간을 미터로 계산하면 3,287NT(132,268원)이고, 차 1대에 4명이 타면 1인 33,067원입니다. 1인 35,000원짜리 버스투어보다 쌉니다. 다만 외곽에서 빈 차를 잡는 대기가 붙습니다."],
            ["국내 단독차량 35만 원과 현지 업체 차이가 왜 큰가요?",
             "현지 업체 8시간 요금은 4인승 3,800NT(152,911원)·9인승 5,000NT(201,199원)입니다. 국내 상품은 한국어 기사·예약 확정·문제 발생 시 창구가 붙어 두 배가 넘습니다. 초과는 시간당 400~500NT, 야간은 1,000NT 추가입니다."],
            ["세 곳을 버스로 하루에 다 돌 수 있나요?",
             "돌 수는 있지만 이동에만 5시간 20분이 걸립니다. 차량이면 2시간 45분이라 2시간 35분이 남습니다. 예류는 08:00에 문을 열고 스펀폭포 마지막 입장이 16:30이라, 대중교통은 두 곳이 현실적입니다."],
            ["현장에서 얼마를 준비해야 하나요?",
             "1인 800NT 안팎입니다. 예류 입장 120NT, 스펀 천등 1색 150NT, 진과스 황금박물관 80NT가 대표적이고, 주말 차량 통제 때 셔틀 15NT가 3회 붙습니다. 이지카드로 결제되지 않는 항목이 있어 현금이 필요합니다."],
        ],
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "fukuoka-2n3d-budget-course-guide": {
        "hub": "fukuoka", "regions": [], "tags": ["2박3일", "경비"],
        "takeaway": "항공을 빼면 1인 337,637원. 숙소는 하카타 2박 173,117원, 2일째는 유후인 버스투어 56,050원, 산큐패스는 89,348원 손해입니다.",
        "facts": [["항공 제외 1인", "337,637원"], ["숙소 2박 1인", "173,117원"]],
    },
    "tokyo-narita-skyliner-nex-bus-guide": {
        "hub": "tokyo", "regions": [], "tags": ["공항", "교통"],
        "takeaway": "우에노·닛포리는 스카이라이너 2,580엔, 도쿄역·신주쿠는 N'EX 3,140~3,330엔, 최저가는 TYO-NRT 1,500엔입니다.",
        "facts": [["스카이라이너", "2,580엔"], ["TYO-NRT", "1,500엔"]],
    },
    "tokyo-disneysea-fantasy-springs-dpa-guide": {
        "hub": "tokyo", "regions": [], "tags": ["테마파크", "DPA"],
        "takeaway": "판타지 스프링스는 입장 제한이 없고, 대기는 DPA(프로즌 2,500엔·피터팬·라푼젤 2,000엔)로만 줄입니다.",
        "facts": [["프로즌 저니 DPA", "2,500엔"], ["2인 하루", "263,757원"]],
    },
    "taipei-yehliu-shifen-jiufen-bus-vs-taxi-guide": {
        "hub": "taipei", "regions": [], "tags": ["교통", "비교"],
        "takeaway": "2인 대중교통 47,322원, 4인 개별 택시 1인 33,067원. 세 곳을 하루에 돌려면 차량이고, 국내 상품과 현지 업체가 두 배 차이입니다.",
        "facts": [["2인 대중교통", "47,322원"], ["현지 8시간", "3,800NT"]],
    },
}

# v85 이후 남아 있던 목적지-상품 불일치(v84 백로그) 교정.
# 상품 카탈로그에 해당 목적지 상품이 없어, 다른 도시 상품을 '대표'로 붙여 두던 케이스만 손댄다.
MISMATCH = {
    # 몰디브 글에 두바이 요트·사막 사파리
    "maldives-resort-transfer-budget": [],
    # 노르웨이 피오르드 글에 레이캬비크 오로라·블루라군
    "norway-fjords-flam-bergen-oslo-course": [],
    # 밴프·로키 글에 미동부+캐나다 패키지
    "canada-banff-rockies-course": [],
    # 팔라완 엘니도 글에 세부 보홀·오슬롭(다른 섬)
    "palawan-el-nido-coron-course": [],
    # 푸꾸옥 혼똔사파리 글에 세부 상품·베트남 골프
    "vietnam-phu-quoc-hon-thom-safari-guide": [],
    # 미동부+캐나다 패키지 글에 미서부 9일 상품
    "us-east-canada-10d": ["use_ca10_ke", "use_ca10_oz"],
}
DESTLESS = list(MISMATCH)

BACK = {}
for item in NEW:
    for target in item["related"]:
        BACK.setdefault(target, []).append(item["slug"])


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v89pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v89pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            for x in g["guides"]:
                if x["slug"] == item["slug"] and x.get("seoTitle") != item["seoTitle"]:
                    x["seoTitle"] = item["seoTitle"]
                    print("  · seoTitle 갱신(60자 제한):", item["slug"])
            continue
        item = dict(item)
        item["read"] = 12
        item["related"] = [r for r in item["related"] if r in known]
        g["guides"].append(item)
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

    fixed = 0
    promote = [("japan-ic-card", "aomori-hakodate-tohoku-winter-course"),
               ("travel-card-fees-comparison", "usa-sanfrancisco-yosemite-monterey-course"),
               ("japan-ic-card", "tokyo-subway-pass-vs-suica-guide"),
               ("travel-card-fees-comparison", "london-oyster-vs-contactless-card-guide")]
    for x in g["guides"]:
        # v89: 새 역링크를 related 앞쪽에 넣으면서 v82·v83 역링크가 6번째로 밀린 2편만 보정
        for src, target in promote:
            if x["slug"] != src:
                continue
            rel = x.get("related") or []
            if target in rel and rel.index(target) >= 5:
                rel.remove(target)
                rel.insert(3, target)
                print(f"  · 역링크 위치 보정 {src}: {target} → 3")
        if x["slug"] in MISMATCH:
            before = list(x.get("tours") or [])
            x["tours"] = list(MISMATCH[x["slug"]])
            if "toolHub" not in x:
                x["toolHub"] = None
            fixed += 1
            print(f"  · 상품 교정 {x['slug']}: {before} → {x['tours']}")
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v89pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v89pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편 · 상품 교정 {fixed}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
