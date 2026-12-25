#!/usr/bin/env python3
"""v126: 신규 가이드 5편(514→519)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v126_guides.py

주제 선정 근거(기존 514편 전수 대조 — 전용 글 0건):
  · 중국 하이난 싼야 4박5일 — 전용 글 0건(상하이·베이징·구이린 글에서 중국만 다룸)
  · 스페인 발렌시아 3박4일 — 전용 글 0건(바르셀로나·마드리드·안달루시아 글만)
  · 미국 마이애미·키웨스트 4박5일 — 전용 글 0건(뉴욕·올랜도·LA 글만)
  · 피지 나디·데나라우·야사와 5박7일 — 전용 글 0건(시드니·NZ·보라보라 글만)
  · 인도네시아 롬복·길리 4박5일 — 전용 글 0건(발리 글만)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-25"

NEW = [
    {
        "slug": "china-hainan-sanya-4n5d-guide",
        "category": "중국",
        "navTitle": "하이난 싼야 4박5일 — 무비자 30일·우즈저우섬 ¥144",
        "h1": "중국 하이난 싼야 4박5일, <em>야룽완</em>과 우즈저우섬",
        "seoTitle": "하이난 싼야 4박5일 — 무비자 30일·우즈저우섬 ¥144 | 트립픽",
        "dek": "인천에서 직항 4시간 40분, 12월에도 낮 28℃·바다 25℃. 야룽완 리조트 2박과 다둥하이 2박으로 우즈저우섬·남산·톈야하이쟈오를 4박5일에 담는 코스입니다.",
        "desc": "중국 하이난 싼야 4박5일 정리. 무비자 30일, 공항버스 25위안, 택시 약 105위안, 우즈저우섬 144위안, 남산 129위안, 야룽완 삼림공원 158위안, 톈야하이쟈오 무료, 12월 28℃, 2인 경비 183만 원까지 계산했습니다.",
        "keywords": "싼야 여행, 하이난 여행, 싼야 4박5일, 야룽완, 우즈저우섬, 오지주도, 남산 관음상, 톈야하이쟈오, 루후이터우, 야룽완 삼림공원, 싼야 공항버스, 싼야 택시, 하이난 무비자, 중국 무비자, 싼야 호텔, 싼야 경비, 하이난 12월",
        "image": "images/v126/china-hainan-sanya-4n5d-guide.jpg",
        "ogImage": "images/og/v126-sanya-og.jpg",
        "imageAlt": "싼야 야룽완의 백사장과 남중국해",
        "imageCredit": "사진: Gary Todd from Xinzheng, China / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "shanghai-2n3d-3n4d-course", "beijing-3n4d-course",
            "guilin-yangshuo-longji-3n4d-guide", "china-visa-free-alipay-wechat-pay-guide",
            "hongkong-macau-3n4d-course", "travel-insurance-guide",
        ],
        "ctaTitle": "싼야 항공·숙소",
        "ctaText": "인천→싼야 직항은 08:45 출발·14:30 도착으로 매일 운항합니다. 날짜를 정한 뒤 항공과 야룽완·다둥하이 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-25 확인 · 중국 외교부·국가이민관리국·싼야 펑황국제공항·하이난성 요금표·우즈저우섬·CMA · 1위안 = 199.32원",
        "faq": [
            ["중국은 무비자인가요? 하이난 전용 무비자와 뭐가 다른가요?",
             "한국 일반여권은 중국 전역 30일 무비자이고 2026년 12월 1일 발표로 2028년 12월 31일까지 연장됐습니다. 하이난 전용 무비자는 81개국 대상이지만 한국은 전국 무비자라 상하이·광저우로 이어가는 일정도 그대로 할 수 있습니다. 입국신고서는 종이 또는 출발 전 온라인 작성(QR)입니다."],
            ["싼야 공항에서 야룽완·다둥하이까지 얼마인가요?",
             "공항버스 1호선이 다둥하이·야룽완까지 최대 25위안(4,983원)이고 09:00~다음 날 02:00 매시 정각 운행합니다. 택시 미터는 다둥하이 약 61위안, 야룽완 약 105위안, 하이탕만 약 142위안이고 2~3명은 버스, 4명은 택시가 비슷합니다."],
            ["우즈저우섬 입장료와 페리 시간은요?",
             "성인 144위안(입장+왕복 페리, 28,702원)이 성수기 10월~4월 상한이고 비수기 136위안입니다. 페리는 08:30~16:00, 막배 18:30에 15~20분 간격이며 섬 안 전동카트는 60위안 별도입니다. 6~18세·60~69세·대학생은 반값, 1.2m 이하·6세 이하는 무료이고 실물 여권이 필요합니다."],
            ["톈야하이쟈오와 루후이터우는 지금도 유료인가요?",
             "둘 다 무료입니다. 톈야하이쟈오는 입구 QR 또는 여권 창구 등록으로 무료 입장하고 전동차만 25위안이며, 루후이터우 공원은 08:00~22:30 무료에 카트가 28위안입니다. 남산 문화관광구는 성수기 129위안·비수기 108위안, 전동차 30위안입니다."],
            ["12월 싼야 날씨와 수영은 가능한가요?",
             "12월 평년값은 낮 28℃·밤 21℃, 바다 25℃이고 비 오는 날은 4일, 강수량 16mm입니다. 반팔에 얇은 겉옷이면 되고 자외선 지수는 8까지 오릅니다. 바다는 대부분 수영할 수 있지만 추운 겨울에는 21~22℃까지 내려갈 수 있어 아이는 온수 풀이 있는 리조트가 편합니다."],
        ],
    },
    {
        "slug": "spain-valencia-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "스페인 발렌시아 3박4일 — 오세아노그라픽 €39.45·공항 지하철 €4.80",
        "h1": "스페인 발렌시아 3박4일, <em>과학도시</em>와 알부페라",
        "seoTitle": "발렌시아 3박4일 — 과학도시 €39.45·알부페라 보트 €22 | 트립픽",
        "dek": "12월에도 낮 17℃인 지중해 도시. 구시가지 대성당·중앙시장, 과학도시 오세아노그라픽, 알부페라 파에야와 엘 팔마르를 3박4일에 담는 코스입니다.",
        "desc": "스페인 발렌시아 3박4일 정리. 쉥겐 90일, 공항 지하철 €4.80, 오세아노그라픽 €39.45, 과학박물관 €9.90, 대성당 €12, 알부페라 보트·파에야 €39, 12월 17℃, 2인 경비 306만 원까지 계산했습니다.",
        "keywords": "발렌시아 여행, 스페인 발렌시아, 발렌시아 3박4일, 과학도시, 오세아노그라픽, 헤미스페릭, 발렌시아 대성당, 미겔레테, 론하 데 라 세다, 중앙시장, 알부페라, 엘 팔마르, 파에야, 발렌시아 공항 지하철, 투어리스트 카드, 발렌시아 경비",
        "image": "images/v126/spain-valencia-3n4d-guide.jpg",
        "ogImage": "images/og/v126-valencia-og.jpg",
        "imageAlt": "발렌시아 과학도시의 현대 건축과 반사 연못",
        "imageCredit": "사진: Choinowski / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "spain-barcelona-madrid", "spain-andalusia-seville-granada",
            "madrid-toledo-segovia-3n4d-course", "mallorca-palma-soller-3n4d-guide",
            "europe-ees-etias-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "발렌시아 항공·숙소",
        "ctaText": "인천→발렌시아는 직항이 없어 취리히·로마·이스탄불에서 갈아탑니다. 날짜를 정한 뒤 항공과 구시가지·루사파 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-25 확인 · AEMET·Visit València·Metrovalencia·과학도시·발렌시아 대성당·KAYAK · 1유로 = 1,428.57원",
        "faq": [
            ["스페인(발렌시아)은 무비자인가요? EES·ETIAS는?",
             "쉥겐 90/180일 무비자입니다. 2026년 4월 10일부터 EES가 전면 시행 중이라 첫 입국 때 지문 4개와 얼굴을 등록하고, ETIAS는 2026년 12월 현재 아직 운영 전입니다. 여권은 출국일 기준 3개월 이상 남아야 합니다."],
            ["발렌시아 공항에서 시내로 어떻게 가요?",
             "Metrovalencia 3·5호선이 공항에서 15~20분 간격으로 20분 만에 시내(Xàtiva·Colón)까지 갑니다. 편도 €4.80에 재사용 카드 €1.10~2.20이 따로 붙어 첫 탑승은 €5.90~6.90입니다. 발렌시아 투어리스트 카드(24시간 €17)에는 공항 지하철과 시내 교통이 포함됩니다."],
            ["과학도시 입장료와 고르는 법은요?",
             "오세아노그라픽 €39.45(시즌별 €37~), 과학박물관 €9.90, 헤미스페릭 €8.90, 과학박물관+헤미스페릭 €14.10, 오세아노그라픽+과학박물관 €41.60, 전체 콤플렉스 €47.75입니다. 외관과 반사 연못은 무료이고 투어리스트 카드로 10% 할인을 받습니다."],
            ["알부페라와 파에야는 어떻게 가나요?",
             "시내 남쪽 15km로 EMT 24·25번 버스(€2, 35~40분)로 엘 팔마르까지 갑니다. 보트와 파에야 점심이 포함된 투어버스는 €39(4~6시간), 보트만 €22, 조각배는 현지에서 €5~8입니다. 파에야는 점심 요리이고 1인 €18~25입니다."],
            ["발렌시아 12월 날씨와 옷차림은요?",
             "12월 평년값은 낮 17.0℃·밤 8.1℃, 강수량 48mm, 비 오는 날 4.8일, 일조 155시간입니다. 얇은 패딩이나 코트에 목도리면 충분하고 비 올 때를 대비해 접이식 우산을 챙기세요. 해가 짧아 17시 30분 무렵 어두워집니다."],
        ],
    },
    {
        "slug": "usa-miami-key-west-4n5d-guide",
        "category": "미주",
        "navTitle": "미국 마이애미·키웨스트 4박5일 — Metrorail $2.25·에버글레이즈 $35+$100",
        "h1": "미국 마이애미·키웨스트 4박5일, <em>사우스비치</em>와 에버글레이즈",
        "seoTitle": "마이애미·키웨스트 4박5일 — 에버글레이즈 $35+$100 | 트립픽",
        "dek": "12월에도 낮 25.7℃인 플로리다. 사우스비치 아르데코 거리와 윈우드, 에버글레이즈 국립공원, 키웨스트 1박을 4박5일에 담는 코스입니다.",
        "desc": "미국 마이애미·키웨스트 4박5일 정리. ESTA $40.62, MIA Mover 무료, Metrorail $2.25, 에버글레이즈 차 $35+비거주자 $100, 비즈카야 $25, 윈우드 월스 $12, 2인 경비 511만 원까지 계산했습니다.",
        "keywords": "마이애미 여행, 키웨스트 여행, 마이애미 4박5일, 사우스비치, 오션드라이브, 윈우드 월스, 에버글레이즈, 샤크밸리, 비즈카야, PAMM, 프로스트 사이언스, 키웨스트 올드타운, 오버시즈 하이웨이, MIA 공항, Metrorail, ESTA, 마이애미 경비",
        "image": "images/v126/usa-miami-key-west-4n5d-guide.jpg",
        "ogImage": "images/og/v126-miami-og.jpg",
        "imageAlt": "마이애미 사우스비치 오션드라이브의 아르데코 건물",
        "imageCredit": "사진: Infrogmation of New Orleans / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "new-york-4n5d-course-budget", "us-esta-application-guide",
            "cancun-all-inclusive-isla-mujeres-5n7d-guide", "los-angeles-3n4d-course-budget",
            "usa-rental-car-insurance-guide", "newyork-usa-travel-tips-tipping-guide",
        ],
        "ctaTitle": "마이애미 항공·숙소",
        "ctaText": "인천→마이애미는 애틀랜타·댈러스·LA 1회 경유로 16시간대입니다. 날짜를 정한 뒤 항공과 다운타운·사우스비치 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-25 확인 · NPS·Miami-Dade Transit·MIA·비즈카야·윈우드 월스·PAMM·프로스트·NOAA·KAYAK · 1달러 = 1,335.11원",
        "faq": [
            ["미국 입국은 ESTA면 되나요? 요금은요?",
             "한국 여권은 ESTA로 최대 90일 체류합니다. 요금은 $40.62(54,232원)로 2년 유효하고 출발 72시간 전까지 공식 사이트에서 신청하세요. 거절되면 처리비 $10.62가 남고, 수수료를 더 받는 대행 사이트에 주의하세요."],
            ["MIA 공항에서 다운타운·사우스비치까지 얼마인가요?",
             "무료 MIA Mover로 환승센터까지 간 뒤 Metrorail 오렌지선으로 다운타운 15분·브리켈 17분($2.25)입니다. 사우스비치는 150번 버스($2.25, 06:00~23:40, 30분 간격)로 35~55분이고, 1일권은 $5.65입니다. 메트로무버는 무료입니다."],
            ["에버글레이즈 입장료와 비거주자 $100은 어떻게 되나요?",
             "승용차 $35(7일, 카드만)에 2026년 1월 1일부터 미국 비거주자 16세 이상은 1인 $100이 붙습니다. 샤크밸리 트램은 성인 $36, 62세 이상 $27입니다. 비거주자 연간패스($250)나 아메리카 더 뷰티풀 패스($80)를 사면 $100이 면제됩니다."],
            ["비즈카야·윈우드 월스·PAMM 입장료는요?",
             "비즈카야는 $25(화 휴관, 마지막 입장 16:30, 12/26~1/2 $27~35), 윈우드 월스는 $12(10:30~18:30, 스프레이 체험 포함), PAMM은 $18(목요일 17시 이후 무료), 프로스트 사이언스는 $29.95부터입니다."],
            ["키웨스트는 당일치기로 가능한가요?",
             "마이애미에서 159마일(약 256km)·약 4시간이라 당일치기는 왕복 8시간으로 체험이 4시간 안팎으로 줄어듭니다. 1박을 넣어 듀발스트리트·말로리 광장 일몰을 보고 오는 편이 낫고, 12/25~1/1 성수기에는 숙소가 가장 비쌉니다."],
        ],
    },
    {
        "slug": "fiji-nadi-denarau-yasawa-5n7d-guide",
        "category": "유럽·장거리",
        "navTitle": "피지 5박7일 — 무비자 120일·데나라우 택시 FJD 35~45",
        "h1": "피지 5박7일, <em>나디</em>·데나라우·야사와",
        "seoTitle": "피지 5박7일 — 데나라우 택시 FJD 35~45·야사와 페리 | 트립픽",
        "dek": "남태평양의 피지. 나디공항에서 20분 거리 데나라우 리조트 2박과 마마누카·야사와 섬 3박을 묶는 5박7일 코스입니다. 무비자 120일, 페리 시간이 일정의 전부입니다.",
        "desc": "피지 5박7일 정리. 무비자 120일, 나디→데나라우 택시 FJD 35~45, 야사와 플라이어 08:45, 마마누카 왕복 FJD 100~180, 말라말라 FJD 215, 잠자는 거인의 정원 FJD 35, 2인 경비 433만 원까지 계산했습니다.",
        "keywords": "피지 여행, 피지 5박7일, 나디 여행, 데나라우, 마마누카, 야사와, 야사와 플라이어, 피지 무비자, 나디 공항 택시, 피지 페리, 말라말라 비치클럽, 사우스씨 아일랜드, 잠자는 거인의 정원, 피지 물가, 피지 경비, 피지 12월",
        "image": "images/v126/fiji-nadi-denarau-yasawa-5n7d-guide.jpg",
        "ogImage": "images/og/v126-fiji-og.jpg",
        "imageAlt": "피지 야사와 제도 나비티 섬의 백사장과 바다",
        "imageCredit": "사진: Mds08011 / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "newzealand-south-island-queenstown-milford", "sydney-4n5d-course",
            "bora-bora-tahiti-5n7d-guide", "maldives-resort-transfer-budget",
            "goldcoast-brisbane-4n5d-course", "travel-insurance-guide",
        ],
        "ctaTitle": "피지 항공·숙소",
        "ctaText": "인천→나디는 홍콩·도쿄·싱가포르 경유로 20시간 안팎입니다. 날짜를 정한 뒤 항공과 데나라우·나디 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-25 확인 · 피지 이민국·FCCC 택시 요금·South Sea Cruises·Awesome Adventures Fiji·Garden of the Sleeping Giant·WMO · 1FJD = 575.71원",
        "faq": [
            ["피지는 무비자인가요?",
             "한국 일반여권은 무비자 120일 방문자 허가입니다. 여권 6개월 이상, 왕복(또는 제3국행) 항공권, 숙소 주소, 체류 자금을 갖추면 되고 현지 이민국에서 2개월 추가 연장(최대 6개월)이 가능합니다. 사전 비자 신청은 없습니다."],
            ["나디공항에서 데나라우까지 얼마인가요?",
             "미터 택시로 약 20분, FJD 35~45(20,150~25,907원)입니다. 공항 기본요금 FJD 5 + 100m당 FJD 0.15입니다. 우버·그랩은 없고 사전 예약 세단은 FJD 49, 공유 셔틀은 1인 FJD 39, 사우스씨 코치는 FJD 11입니다."],
            ["야사와·마마누카 섬은 어떻게 가나요?",
             "포트 데나라우에서 매일 08:45 야사와 플라이어가 하루 1회 출항해 마마누카 30~60분·야사와 2~5시간입니다. 편도 FJD 100~200(북부 240~260), Bula Pass는 FJD 400부터입니다. 마마누카는 South Sea Cruises가 하루 여러 편 운항하고 왕복 FJD 100~180입니다."],
            ["피지 하루 투어 가격은요?",
             "사우스씨 아일랜드 데이투어가 FJD 285(164,077원), 말라말라 비치클럽은 FJD 215(풀)·185(하프), 쿠아타는 FJD 399입니다. 잠자는 거인의 정원은 FJD 35이고 막 배는 오후에 끊기니 오전 일정으로 잡으세요."],
            ["12월 피지 날씨와 사이클론은요?",
             "12월 나디는 낮 31.4℃·밤 23.0℃, 강수량 210mm, 비 오는 날 11.9일이고 우기 초입·사이클론 시즌(11~4월)입니다. 소나기가 잦지만 물놀이에는 좋고, 사이클론 예보 시 페리·항공이 결항하니 출발 1주일 전부터 기상청(FMS)을 확인하세요."],
        ],
    },
    {
        "slug": "indonesia-lombok-gili-4n5d-guide",
        "category": "동남아",
        "navTitle": "인도네시아 롬복·길리 4박5일 — 공공 보트 Rp25,000·해양공원 Rp100,000",
        "h1": "인도네시아 롬복·길리 4박5일, <em>린자니</em>와 트라왕안",
        "seoTitle": "롬복·길리 4박5일 — 공공 보트 Rp25,000·해양공원 Rp100,000 | 트립픽",
        "dek": "발리 옆에 덜 알려진 휴양지. 셍기기·세나루 폭포 2박과 길리 트라왕안 2박으로 린자니와 거북이 스노클링을 4박5일에 담는 코스입니다.",
        "desc": "인도네시아 롬복·길리 4박5일 정리. 무비자 30일, 공항→방살 택시 Rp280,000~340,000, 방살 공공 보트 Rp25,000~30,000, 길리 해양공원 Rp100,000, 린자니 입산료 Rp250,000, 2인 경비 150만 원까지 계산했습니다.",
        "keywords": "롬복 여행, 길리 여행, 길리 트라왕안, 롬복 4박5일, 린자니산, 세나루 폭포, 세난따이, 티우 켈립, 푸라 바투 볼롱, 셍기기, 방살항, 방살 공공 보트, 길리 해양공원, 스노클링 투어, 인도네시아 무비자, e-VOA, 롬복 공항 택시, 롬복 경비",
        "image": "images/v126/indonesia-lombok-gili-4n5d-guide.jpg",
        "ogImage": "images/og/v126-lombok-og.jpg",
        "imageAlt": "길리 메노 너머로 보이는 롬복섬과 린자니산",
        "imageCredit": "사진: Vyacheslav Argenberg / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "bali-ubud-seminyak-3n4d-course", "bali-driver-nusa-penida-guide",
            "bali-nusa-penida-east-west-tour-guide", "bali-indonesia-travel-tips-essentials-guide",
            "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "롬복·길리 항공·숙소",
        "ctaText": "인천→롬복은 쿠알라룸푸르·자카르타·발리 경유로 13시간 이상입니다. 날짜를 정한 뒤 항공과 셍기기·길리 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-25 확인 · 인도네시아 이민국·TNGR·LOP 공항 택시·방살 코페라시·해양수산부·KAYAK · 1,000루피아 = 72.4원",
        "faq": [
            ["인도네시아는 무비자인가요? e-VOA는요?",
             "한국 여권은 30일 무비자이고 연장은 안 됩니다. 30일을 넘기거나 연장하려면 e-VOA Rp500,000(36,202원)을 받아 30일을 추가할 수 있습니다. 여권은 6개월 이상 유효해야 하고 발리 관광세 Rp150,000은 발리만 해당하며 롬복은 없습니다."],
            ["롬복공항에서 길리 가는 방살항까지 얼마인가요?",
             "LOP 공식 택시 카운터 정액으로 방살까지 Rp280,000~340,000(20,273~24,617원), 75~100분입니다. 셍기기 Rp220,000~260,000, 마타람 Rp180,000~210,000입니다. DAMRI 공항버스는 마타람 Rp25,000·셍기기 Rp40,000으로 20:00까지 다닙니다."],
            ["방살→길리 공공 보트 요금은요?",
             "방살 정문 안 코페라시 매표소에서 표를 사고 트라왕안 Rp25,000~30,000(1,810~2,172원, 30~45분), 메노 Rp20,000~25,000, 아이르 Rp15,000~20,000입니다. 사람이 차면 출발하고 막배는 오후에 끊깁니다. 텔룩나라 쾌속선은 Rp150,000~200,000입니다."],
            ["린자니산 입산료와 폐쇄 시기는요?",
             "2025년 11월부터 셈발룬·세나루·토레안 주요 코스가 1일 Rp250,000(18,101원), 대체 코스는 Rp200,000이고 2026년부터 의무 보험(약 Rp290,000)이 붙습니다. 매년 1월 1일~3월 31일 모든 등반로가 폐쇄되고 예약은 공식 앱 eRinjani로만 합니다."],
            ["길리 해양공원 입장료와 스노클링 투어는요?",
             "해양보호구역 입장료가 1인 1일 Rp100,000(7,240원, SEAPARK 앱)이고 입도료 Rp20,000이 따로입니다. 트라왕안 공유 스노클링 보트는 Rp154,375~325,860(4시간)이고 메노 수중동상·거북이 포인트·아이르 산호정원을 돕니다."],
        ],
    },
]

EXTRA = {
    "china-hainan-sanya-4n5d-guide": {
        "hub": None, "regions": ["cn"], "tags": ["해변", "휴양"], "stayRegions": [],
        "takeaway": "중국 전역 30일 무비자(2028-12-31까지)이고 공항버스 1호선 야룽완 최대 25위안·택시 미터 약 105위안, 우즈저우섬 144위안, 남산 129위안, 삼림공원 158위안, 톈야하이쟈오·루후이터우 무료가 기준입니다. 2인 4박5일 약 183만 원.",
        "facts": [["우즈저우섬", "¥144 · 28,702원"], ["남산", "¥129 · 25,713원"], ["야룽완 삼림공원", "¥158 · 31,493원"]],
    },
    "spain-valencia-3n4d-guide": {
        "hub": None, "regions": ["eu"], "tags": ["도시", "미식"], "stayRegions": [],
        "takeaway": "쉥겐 90일 무비자이고 공항 지하철 €4.80+카드, 오세아노그라픽 €39.45·과학박물관 €9.90·전체 콤플렉스 €47.75, 대성당 €12, 론하 €2, 알부페라 투어버스 €22(보트+파에야 €39), 투어리스트 카드 24시간 €17이 기준입니다. 2인 3박4일 약 306만 원.",
        "facts": [["오세아노그라픽", "€39.45 · 56,357원"], ["공항 지하철", "€4.80 · 6,857원"], ["알부페라 투어버스", "€39 · 55,714원"]],
    },
    "usa-miami-key-west-4n5d-guide": {
        "hub": None, "regions": ["us"], "tags": ["도시", "자연"], "stayRegions": [],
        "takeaway": "ESTA $40.62, MIA Mover 무료+Metrorail $2.25(1일 $5.65), 에버글레이즈 차 $35+비거주자 1인 $100+샤크밸리 트램 $36, 비즈카야 $25·윈우드 월스 $12·PAMM $18·프로스트 $29.95, 키웨스트 159마일·4시간이 기준입니다. 2인 4박5일 약 511만 원.",
        "facts": [["에버글레이즈 차량", "$35 · 46,729원"], ["Metrorail", "$2.25 · 3,004원"], ["비즈카야", "$25 · 33,378원"]],
    },
    "fiji-nadi-denarau-yasawa-5n7d-guide": {
        "hub": None, "regions": ["long"], "tags": ["섬", "휴양"], "stayRegions": [],
        "takeaway": "무비자 120일, 나디공항→데나라우 미터 택시 FJD 35~45(20분), 야사와 플라이어 매일 08:45·편도 FJD 100~200, 마마누카 왕복 FJD 100~180, 말라말라 FJD 215, 사우스씨 FJD 285, 잠자는 거인의 정원 FJD 35가 기준입니다. 2인 5박7일 약 433만 원.",
        "facts": [["나디→데나라우 택시", "FJD 35~45 · 20,150~25,907원"], ["야사와 플라이어", "FJD 100~200"], ["말라말라", "FJD 215 · 123,778원"]],
    },
    "indonesia-lombok-gili-4n5d-guide": {
        "hub": None, "regions": ["id"], "tags": ["섬", "해양"], "stayRegions": [],
        "takeaway": "무비자 30일(e-VOA Rp500,000), LOP→방살 정액 택시 Rp280,000~340,000, 방살 공공 보트 Rp25,000~30,000, 길리 해양공원 1일 Rp100,000, 린자니 1일 Rp250,000(1~3월 폐쇄), 폭포 약 Rp20,000이 기준입니다. 2인 4박5일 약 150만 원.",
        "facts": [["방살 공공 보트", "Rp25,000~30,000 · 1,810~2,172원"], ["길리 해양공원", "Rp100,000 · 7,240원"], ["린자니 1일", "Rp250,000 · 18,101원"]],
    },
}

SA = "china-hainan-sanya-4n5d-guide"
VA = "spain-valencia-3n4d-guide"
MI = "usa-miami-key-west-4n5d-guide"
FJ = "fiji-nadi-denarau-yasawa-5n7d-guide"
LO = "indonesia-lombok-gili-4n5d-guide"

BACK = {
    "shanghai-2n3d-3n4d-course": [SA],
    "beijing-3n4d-course": [SA],
    "guilin-yangshuo-longji-3n4d-guide": [SA],
    "china-visa-free-alipay-wechat-pay-guide": [SA],
    "hongkong-macau-3n4d-course": [SA],
    "travel-insurance-guide": [SA, VA, MI, FJ, LO],
    "spain-barcelona-madrid": [VA],
    "spain-andalusia-seville-granada": [VA],
    "madrid-toledo-segovia-3n4d-course": [VA],
    "mallorca-palma-soller-3n4d-guide": [VA],
    "europe-ees-etias-guide": [VA],
    "new-york-4n5d-course-budget": [MI],
    "us-esta-application-guide": [MI],
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": [MI],
    "los-angeles-3n4d-course-budget": [MI],
    "usa-rental-car-insurance-guide": [MI],
    "newyork-usa-travel-tips-tipping-guide": [MI],
    "newzealand-south-island-queenstown-milford": [FJ],
    "sydney-4n5d-course": [FJ],
    "bora-bora-tahiti-5n7d-guide": [FJ],
    "maldives-resort-transfer-budget": [FJ],
    "goldcoast-brisbane-4n5d-course": [FJ],
    "bali-ubud-seminyak-3n4d-course": [LO],
    "bali-driver-nusa-penida-guide": [LO],
    "bali-nusa-penida-east-west-tour-guide": [LO],
    "bali-indonesia-travel-tips-essentials-guide": [LO],
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide": [LO],
}

# 역링크 삽입으로 related 가 7편이 되면 이전 회차 verify 가 정확히 6편을 기대하는 신규 가이드는 자른다
TRIM6 = {"guilin-yangshuo-longji-3n4d-guide", "los-angeles-3n4d-course-budget",
         "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide", "bora-bora-tahiti-5n7d-guide"}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v126pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v126pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            for x in g["guides"]:
                if x["slug"] == item["slug"]:
                    x.update(item)
                    x["updated"] = DATE
            print("이미 있음(메타 갱신):", item["slug"])
            continue
        rec = dict(item)
        rec["published"] = DATE
        rec["updated"] = DATE
        rec["read"] = 15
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
    for x in g["guides"]:
        if x["slug"] in TRIM6 and len(x["related"]) > 6:
            x["related"] = x["related"][:6]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v126pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v126pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    by = {x["slug"]: x for x in g["guides"]}
    for item in NEW:
        s = item["slug"]
        back = [r for r in by[s]["related"] if s in (by[r].get("related") or [])]
        print(f"  · {s} | related {len(by[s]['related'])} · 양방향 {len(back)} · faq {len(item['faq'])}"
              f" · desc {len(item['desc'])}자 · title {len(item['seoTitle'])}자"
              f" · 검색설명 {'ok' if 120 <= len(item['desc']) <= 155 else 'CHECK'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
