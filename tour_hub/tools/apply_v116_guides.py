#!/usr/bin/env python3
"""v116: 신규 가이드 5편(464→469)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v116_guides.py

주제(기존 464편 슬러그·제목·키워드 대조):
  · 베네치아 1박2일 — 바포레토/도시입장료 전용 글 0건(로마·피렌체·베네치아·돌로미티 일정 글과 역할 분리)
  · 도하 스톱오버 — 'doha/qatar' 0건(두바이·아부다비와 별개)
  · 알마티 — 'almaty/kazakh' 0건(우즈베키스탄·조지아와 별개)
  · 후지산 등산 — 'fuji' 4편은 관광·전망 글, 등산 규제·예약 전용 글 0건
  · 캐나다 eTA — 'canada' 5편은 일정 글, 서류 전용 글 0건(ESTA·UK ETA·NZeTA 글과 같은 계열)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-16"

NEW = [
    {
        "slug": "venice-1n2d-vaporetto-city-access-fee-guide",
        "category": "유럽·장거리",
        "navTitle": "베네치아 1박2일 — 바포레토 35유로·입장료",
        "h1": "베네치아 1박2일, <em>배값</em>부터 계산하고 들어갑니다",
        "seoTitle": "베네치아 1박2일 — 바포레토 35유로·도시입장료 5/10유로 | 트립픽",
        "dek": "바포레토는 75분 9.50유로, 48시간 35유로입니다. 1박2일이면 48시간권 한 장이면 되고, 도시입장료는 2026년 7월 26일로 끝나 지금은 없습니다.",
        "desc": "베네치아 1박2일 교통·입장료 정리. 바포레토 9.50·25·35·45·65유로, 알릴라구나 18/32유로, 도시입장료 2026 종료·2027 공고, 두칼레 30~35·성당 10·종탑 15·곤돌라 90유로까지 공식 확인.",
        "keywords": "베네치아 1박2일, 베네치아 바포레토 요금, 베네치아 48시간권, 베네치아 도시입장료, 베네치아 입장료 2027, 알릴라구나 공항, 무라노 부라노 배편, 베네치아 두칼레 입장료, 산마르코 성당 예약, 베네치아 곤돌라 가격",
        "image": "images/v116/venice-1n2d-vaporetto-city-access-fee-guide.jpg",
        "ogImage": "images/og/v116-venice-og.jpg",
        "imageAlt": "베네치아 대운하와 곤돌라",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "rome",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-powerbank-spidy"],
        "related": [
            "italy-rome-florence-venice", "venice-dolomites-northern-italy-course",
            "italy-florence-uffizi-duomo-ticket-guide", "italy-travel-tips-zlt-pickpocket-guide",
            "roma-pass-vs-omnia-card-colosseum-vatican-guide", "milan-como-verona-course-guide",
        ],
        "ctaTitle": "베네치아 숙소·투어",
        "ctaText": "1박2일이라면 본섬 숙소가 시간을 아껴 줍니다. 곤돌라·섬 투어는 날짜 지정 상품이 많으니 도착일을 먼저 정하세요.",
        "fxNote": "2026-12-16 확인 · ACTV·Alilaguna·베네치아시·MUVE·산마르코 대성당 공식 요금 · 1유로 = 1,472.04원",
        "faq": [
            ["바포레토 1박2일은 무슨 권종이 좋은가요?",
             "48시간권 35유로가 표준입니다. 단일권 9.50유로로 4번 이상 타면 이미 48시간권이 이득이고, 무라노·부라노까지 다녀오면 대개 5~6회 탑니다. 공항 구간은 별도라 알릴라구나(편도 18유로)로 붙이는 편이 낫습니다."],
            ["공항에서 본섬까지 가장 싼 방법은?",
             "ACTV 공항버스 5번(10유로)으로 로마 광장까지 20분 간 뒤 바포레토로 갈아타는 조합입니다. 짐이 많으면 알릴라구나 편도 18유로, 4인 이상이면 수상택시 100~130유로를 나누는 편이 편합니다."],
            ["베네치아 입장료는 지금도 내나요?",
             "아니요. 2026년 시험 운영은 4월 3일~7월 26일 60일간이었고 7월 27일부터 징수가 끝났습니다. 2027년 날짜와 요금은 12월 31일까지 공고될 예정이고, 적용되면 4일 전까지 5유로, 3일 전부터 10유로입니다."],
            ["성당·두칼레는 예약해야 하나요?",
             "산마르코 성당은 온라인 예약이 사실상 필수입니다. 예약자는 현장 줄과 다른 입구를 쓰고, 여름 대기는 30~60분입니다. 두칼레는 30일 전 온라인 구매 시 35유로가 30유로로 내려갑니다."],
            ["곤돌라는 1인당인가요?",
             "배 한 척 기준입니다. 주간(09:00~19:00) 30분 90유로, 야간(19:00~04:00) 35분 110유로이고 최대 5인까지 탑니다. 2인이면 1인당 45유로, 5인이면 18유로입니다."],
        ],
    },
    {
        "slug": "doha-stopover-1n2d-qatar-guide",
        "category": "준비물·경비",
        "navTitle": "도하 스톱오버 — 1박 14달러·메트로 2리얄",
        "h1": "도하 스톱오버 1박, <em>14달러</em>로 두 번째 여행",
        "seoTitle": "도하 스톱오버 — 1박 14달러·메트로 2리얄·90일 무비자 | 트립픽",
        "dek": "카타르항공 스톱오버는 환승 12~96시간이면 4성 1박 14달러부터입니다. 한국 여권은 90일 무비자이고, 공항에서 시내는 메트로 2리얄이면 됩니다.",
        "desc": "도하 스톱오버 정리. 4성 14·5성 24·비치 31·럭셔리 83달러(1박), 환승 12~96시간·최대 4박, 90일 무비자 조건, 메트로 2리얄·택시 40~60리얄, 박물관 25~50리얄까지 확인.",
        "keywords": "도하 스톱오버, 카타르항공 스톱오버, 도하 1박2일, 도하 무비자, 도하 메트로 요금, 하마드 공항 시내, 도하 국립박물관 입장료, 수크 와키프, 카타르 환승 관광, 도하 사막투어",
        "image": "images/v116/doha-stopover-1n2d-qatar-guide.jpg",
        "ogImage": "images/og/v116-doha-og.jpg",
        "imageAlt": "도하 코르니시와 스카이라인",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-neckpillow-rango", "cp-passport-reindeer"],
        "related": [
            "dubai-stopover-3n4d-guide", "abu-dhabi-1n2d-daytrip-louvre-guide",
            "flight-layover-transit-tips-guide", "entry-immigration-guide",
            "travel-insurance-guide", "turkey-istanbul-cappadocia-guide",
        ],
        "ctaTitle": "도하 숙소·투어",
        "ctaText": "스톱오버를 쓰면 호텔이 항공권에 붙습니다. 사막투어·도우 보트는 환승 시간에 맞춰 반일 상품으로 고르세요.",
        "fxNote": "2026-12-16 확인 · 카타르항공 스톱오버·카타르 내무부·Qatar Rail·QM 공식 기준 · 1리얄 = 368.32원",
        "faq": [
            ["스톱오버는 무료인가요?",
             "아니요, 유료 호텔 패키지입니다. 4성 1박 14달러, 5성 24달러, 해변 31달러, 럭셔리 83달러(1인·2인 1실)이고 2인이면 두 배입니다. 별도로 장거리 환승객에게 주는 무료 호텔 제도가 있지만 조건이 다릅니다."],
            ["환승 시간이 얼마나 되어야 하나요?",
             "최소 12시간, 최대 96시간입니다. 1박이면 12~24시간이면 충분하고, 최대 4박까지 예약할 수 있습니다. 항공권 1장당 가는편·오는편 각 1회, 총 2회까지 넣을 수 있습니다."],
            ["한국 여권으로 비자가 필요한가요?",
             "90일 무비자입니다. 여권 3개월 이상 유효, 왕복·온워드 항공권, 숙소 예약(또는 주소), 카타르 보건부 등록 보건보험이 조건입니다. 보험이 없으면 공항에서 월 50리얄에 가입할 수 있습니다."],
            ["공항에서 시내까지 얼마인가요?",
             "메트로 레드라인이 공항 T1과 연결돼 있고 거리와 무관하게 2리얄(737원)입니다. Msheireb까지 15~20분이고, 카드는 10리얄입니다. 택시는 기본 25리얄에 시내 40~60리얄입니다."],
            ["1박이면 어디를 보면 되나요?",
             "수크 와키프(무료)와 박물관 한 곳이면 충분합니다. 국립박물관은 화요일, 이슬람미술관은 수요일이 휴관이라 요일을 확인해야 합니다. 16세 이하는 무료이고 성인은 25~50리얄입니다."],
        ],
    },
    {
        "slug": "almaty-kazakhstan-3n4d-guide",
        "category": "일정·경비",
        "navTitle": "알마티 3박4일 — 심불락 12,000텡게·무비자 30일",
        "h1": "알마티 3박4일, <em>30분</em>이면 3,200m 설산",
        "seoTitle": "알마티 3박4일 — 심불락 12,000텡게·무비자 30일 | 트립픽",
        "dek": "인천에서 7시간, 무비자 30일. 심불락 곤돌라 왕복 12,000텡게, 시내버스 120텡게, 차린·콜사이 당일투어 18,990텡게입니다. 2027년 7월부터는 QazETA가 의무화됩니다.",
        "desc": "알마티 3박4일 정리. 무비자 30일·QazETA 2027-07-01, KC910 11:40→14:50 7시간10분, 버스·지하철 120텡게, 심불락 12,000텡게, 차린 투어 18,990텡게, 2인 64만 원까지 확인.",
        "keywords": "알마티 3박4일, 카자흐스탄 무비자, QazETA, 알마티 항공편, 심불락 케이블카 가격, 메데우, 차린 캐년 투어, 콜사이 카인디, 알마티 지하철, 코크토베 케이블카",
        "image": "images/v116/almaty-kazakhstan-3n4d-guide.jpg",
        "ogImage": "images/og/v116-almaty-og.jpg",
        "imageAlt": "알마티 외이란 산맥과 심불락",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-neckpillow-rango"],
        "related": [
            "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide", "georgia-tbilisi-kazbegi-4n5d-guide",
            "mongolia-ulaanbaatar-terelj-gobi-4n5d-course", "visa-free-stay-duration-guide",
            "overseas-card-dcc-atm-tips-guide", "winter-travel-destinations",
        ],
        "ctaTitle": "알마티 숙소·투어",
        "ctaText": "차린·콜사이 투어는 새벽 5시 출발이라 전날 숙소 위치가 중요합니다. 중심가에 묶으면 픽업이 쉽습니다.",
        "fxNote": "2026-12-16 확인 · 총영사관·QazETA·알마티 지하철·심불락·코크토베 공식 요금 · 1텡게 = 2.87원",
        "faq": [
            ["카자흐스탄 비자가 필요한가요?",
             "한국 여권은 30일 무비자입니다(180일 중 통산 60일). 2027년 6월 30일까지는 QazETA 없이도 입국할 수 있고, 2027년 7월 1일부터는 무료 QazETA를 입국 72시간 전까지 받아야 합니다."],
            ["인천에서 얼마나 걸리나요?",
             "에어아스타나 KC910·아시아나 OZ6961이 11:40에 출발해 14:50 도착, 7시간 10분입니다. 매일 운항하고 알마티는 한국보다 4시간 느립니다."],
            ["심불락은 차로 갈 수 있나요?",
             "지금은 곤돌라로만 갈 수 있습니다. 메데우~심불락 도로가 2026년 10월부터 2028년 3월까지 차량·도보 통행이 금지됐습니다. 시내에서 메데우까지 버스·택시로 간 뒤 곤돌라를 타세요."],
            ["차린 캐년 투어는 얼마인가요?",
             "대형버스 공동투어가 18,990텡게(54,425원)입니다. 버스·가이드·입장료·카인디 UAZ가 포함되고 점심(5,000텡게 안팎), 승마(8,000텡게), 보트(10,000텡게)는 별도입니다."],
            ["12월에 가도 괜찮나요?",
             "낮 -1~-5도, 밤 -8~-12도라 방한이 필수입니다. 대신 스키 시즌(11월 중순 개장)이라 심불락 리프트가 모두 돌고, 차린·콜사이 투어는 연중 운영합니다."],
        ],
    },
    {
        "slug": "fuji-yoshida-trail-2027-reservation-guide",
        "category": "일본",
        "navTitle": "후지산 등산 — 통행료 4,000엔·게이트 14시",
        "h1": "후지산 등산, <em>4,000엔</em>과 게이트 시간이 전부입니다",
        "seoTitle": "후지산 등산 2027 준비 — 통행료 4,000엔·게이트 14시 | 트립픽",
        "dek": "요시다 루트는 시즌 7/1~9/10, 통행료 4,000엔, 게이트 14:00~03:00 폐쇄, 하루 4,000명입니다. 5합목에서 방한복·상하 우비·등산화를 검사합니다.",
        "desc": "후지산 등산 규제 정리. 요시다 4,000엔·4,000명·게이트 14시, 시즈오카 3루트 4,000엔·FUJI NAVI, 5합목 버스 2,000/3,400엔, 산장 12,000~17,000엔, 2인 39만 원까지 확인.",
        "keywords": "후지산 등산, 후지산 요시다 루트, 후지산 통행료 4000엔, 후지산 예약, 후지산 게이트, 후지산 산장 예약, 후지산 5합목 버스, 시즈오카 FUJI NAVI, 후지산 장비, 후지산 일출",
        "image": "images/v116/fuji-yoshida-trail-2027-reservation-guide.jpg",
        "ogImage": "images/og/v116-fuji-og.jpg",
        "imageAlt": "후지산 요시다 루트와 정상",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": "tokyo",
        "tours": [],
        "essentials": ["cp-powerbank-spidy", "cp-adapter-nemotab", "cp-neckpillow-rango"],
        "related": [
            "hakone-kawaguchiko-fuji-onsen-course", "shizuoka-fuji-view-2n3d-guide",
            "yamanashi-fujiq-highland-ticket-guide", "tokyo-fuji-tour",
            "travel-insurance-guide", "japan-travel-tips-2026-essentials-guide",
        ],
        "ctaTitle": "후지산·가와구치코 숙소",
        "ctaText": "산장은 4~5월에 마감되고, 5합목 버스 왕복권은 사용일과 다음 날 2일 유효입니다. 1박 일정으로 잡으세요.",
        "fxNote": "2026-12-16 확인 · 후지 등산 공식 사이트·야마나시현·시즈오카현·후지큐 버스·산장 요금표 · 100엔 = 838원",
        "faq": [
            ["후지산 등산 비용은 얼마인가요?",
             "요시다 루트 기준 통행료 4,000엔(33,534원)이 1인 1회 붙습니다. 여기에 5합목 버스 왕복 3,400엔, 산장 1박 2식 12,000~17,000엔, 식수·화장실 5,000엔을 더하면 2인 39만 원 안팎입니다."],
            ["통행 예약을 꼭 해야 하나요?",
             "의무는 아니지만 사실상 필요합니다. 하루 4,000명에 도달하면 예약자만 통과하고, 예약자는 전용 창구에서 QR로 입장하며 목찰도 받습니다. 당일 예약도 가능하지만 사전 결제가 필요합니다."],
            ["시즈오카 루트도 돈을 내나요?",
             "네, 2026년부터 4개 루트 모두 4,000엔입니다. 시즈오카 3개 루트는 추가로 e러닝 이수와 밤 시간대(14:00~03:00) 산장 숙박이 조건이고, 신청은 FUJI NAVI 앱에서 합니다."],
            ["장비가 없으면 못 올라가나요?",
             "5합목 게이트에서 방한복, 상하 분리형 우비, 등산화를 확인하고 없으면 통행이 막힙니다. 판초형 우비와 운동화는 안 됩니다. ATM은 5합목에 없으니 현금을 준비하세요."],
            ["2027 년에도 같은 규칙인가요?",
             "2026년은 전년과 큰 변경 없이 시즌 7월 1일~9월 10일로 운영됐습니다. 2027년 세부 일정·예약 개시일은 현 공지 기준으로 4월 전후 발표가 예상되니, 출발 전 공식 사이트를 확인하세요."],
        ],
    },
    {
        "slug": "canada-eta-application-guide",
        "category": "준비물·경비",
        "navTitle": "캐나다 eTA — 7달러·5년·비행기만",
        "h1": "캐나다 eTA, <em>7달러</em>를 70달러에 사지 않는 법",
        "seoTitle": "캐나다 eTA 신청 — 7캐나다달러·5년 유효·항공만 | 트립픽",
        "dek": "한국 여권은 비행기로 캐나다에 갈 때 eTA가 필요합니다. 값은 7캐나다달러, 유효기간 5년, 승인은 대개 몇 분입니다. 육로·크루즈는 면제입니다.",
        "desc": "캐나다 eTA 정리. CAD 7·최대 5년·1회 6개월, 항공만 해당(육로·크루즈 면제), 미국 영주권자 면제, 여권 교체 시 재신청, 1인 1건 신청, 공식 사이트 구별법까지 확인.",
        "keywords": "캐나다 eTA, 캐나다 전자여행허가, eTA 신청 방법, 캐나다 eTA 비용, 캐나다 입국 서류, 캐나다 eTA 유효기간, 캐나다 비자 면제, eTA 대행, 캐나다 경유 eTA, 캐나다 여행 준비",
        "image": "images/v116/canada-eta-application-guide.jpg",
        "ogImage": "images/og/v116-canada-og.jpg",
        "imageAlt": "밴쿠버 스카이라인과 항공기",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-neckpillow-rango"],
        "related": [
            "us-esta-application-guide", "uk-eta-application-guide", "oceania-eta-nzeta",
            "vancouver-victoria-4n5d-course-guide", "canada-banff-rockies-course",
            "quebec-montreal-old-quebec-4n5d-guide",
        ],
        "ctaTitle": "캐나다 항공·숙소",
        "ctaText": "eTA 승인 뒤에 항공권을 결제하세요. 여권을 갱신하면 eTA도 새로 받아야 하니 순서가 중요합니다.",
        "fxNote": "2026-12-16 확인 · 캐나다 이민난민시민권부(IRCC) 공식 안내·수수료표 · 1CAD = 936.29원",
        "faq": [
            ["캐나다 eTA는 얼마인가요?",
             "7캐나다달러(6,554원)이고 환불되지 않습니다. Visa·Mastercard·Amex·JCB·UnionPay, Visa Debit·Debit Mastercard, 선불카드로 결제할 수 있고 카드 명의는 상관없습니다."],
            ["육로로 가도 eTA가 필요한가요?",
             "아니요. eTA는 항공편으로 캐나다에 입국하거나 캐나다 공항을 경유할 때만 필요합니다. 차·버스·기차·배(크루즈 포함)로 들어오면 면제입니다."],
            ["유효기간은 얼마나 되나요?",
             "최대 5년 또는 여권 만료일 중 이른 날까지입니다. 방문 시 체류는 보통 최대 6개월이고 횟수 제한은 없습니다. 여권을 바꾸면 새 eTA를 받아야 합니다."],
            ["가족이 한 번에 신청할 수 있나요?",
             "안 됩니다. eTA는 1인 1건이라 4인 가족이면 4건을 각각 신청하고 7달러씩 냅니다. 미성년 자녀는 부모가 대신 작성할 수 있습니다."],
            ["신청은 얼마나 걸리나요?",
             "대개 몇 분 안에 승인 메일이 옵니다. 다만 추가서류 제출을 요청받으면 72시간 안내 후 수일~수주 걸릴 수 있으니 출발 2~3주 전에 신청하세요."],
        ],
    },
]

EXTRA = {
    "venice-1n2d-vaporetto-city-access-fee-guide": {
        "hub": "rome", "regions": ["long"], "tags": ["교통패스", "일정"], "stayRegions": [],
        "takeaway": "바포레토는 75분 9.50유로, 48시간 35유로입니다. 1박2일은 48시간권 한 장이면 되고, 도시입장료는 2026년 7월 26일로 끝나 지금은 없습니다.",
        "facts": [["48시간권", "35유로 · 1박2일 표준"], ["도시입장료", "2026 종료 · 2027 공고 대기"]],
    },
    "doha-stopover-1n2d-qatar-guide": {
        "hub": None, "regions": ["long"], "tags": ["가성비", "시즌·서류"], "stayRegions": [],
        "takeaway": "카타르항공 스톱오버는 환승 12~96시간이면 4성 1박 14달러부터입니다. 한국 여권은 90일 무비자이고, 공항에서 시내는 메트로 2리얄입니다.",
        "facts": [["스톱오버 1박", "14달러 · 4성"], ["메트로", "2리얄 · 거리 무관"]],
    },
    "almaty-kazakhstan-3n4d-guide": {
        "hub": None, "regions": ["etc"], "tags": ["중앙아시아", "3박4일"], "stayRegions": [],
        "takeaway": "알마티는 무비자 30일이고 인천에서 7시간 10분 직항입니다. 심불락 곤돌라 왕복 12,000텡게, 차린·콜사이 투어 18,990텡게로 2인 64만 원 안팎입니다.",
        "facts": [["심불락 왕복", "12,000텡게 · 34,386원"], ["차린 투어", "18,990텡게 · 54,425원"]],
    },
    "fuji-yoshida-trail-2027-reservation-guide": {
        "hub": "tokyo", "regions": ["jp"], "tags": ["등산", "시즌·서류"], "stayRegions": [],
        "takeaway": "요시다 루트는 시즌 7월 1일~9월 10일, 통행료 4,000엔, 게이트 14:00~03:00 폐쇄, 하루 4,000명입니다. 5합목에서 장비를 검사합니다.",
        "facts": [["통행료", "4,000엔 · 1인 1회"], ["게이트", "14:00~03:00 폐쇄"]],
    },
    "canada-eta-application-guide": {
        "hub": None, "regions": ["long"], "tags": ["시즌·서류", "준비"], "stayRegions": [],
        "takeaway": "캐나다 eTA는 7캐나다달러로 최대 5년 유효하고, 비행기 입국·경유에만 필요합니다. 여권을 바꾸면 다시 받아야 합니다.",
        "facts": [["수수료", "CAD 7 · 6,554원"], ["유효", "최대 5년 · 1회 6개월"]],
    },
}

BACK = {
    "italy-rome-florence-venice": ["venice-1n2d-vaporetto-city-access-fee-guide"],
    "venice-dolomites-northern-italy-course": ["venice-1n2d-vaporetto-city-access-fee-guide"],
    "italy-florence-uffizi-duomo-ticket-guide": ["venice-1n2d-vaporetto-city-access-fee-guide"],
    "italy-travel-tips-zlt-pickpocket-guide": ["venice-1n2d-vaporetto-city-access-fee-guide"],
    "roma-pass-vs-omnia-card-colosseum-vatican-guide": ["venice-1n2d-vaporetto-city-access-fee-guide"],
    "milan-como-verona-course-guide": ["venice-1n2d-vaporetto-city-access-fee-guide"],
    "dubai-stopover-3n4d-guide": ["doha-stopover-1n2d-qatar-guide"],
    "abu-dhabi-1n2d-daytrip-louvre-guide": ["doha-stopover-1n2d-qatar-guide"],
    "flight-layover-transit-tips-guide": ["doha-stopover-1n2d-qatar-guide"],
    "entry-immigration-guide": ["doha-stopover-1n2d-qatar-guide", "canada-eta-application-guide"],
    "travel-insurance-guide": ["doha-stopover-1n2d-qatar-guide", "fuji-yoshida-trail-2027-reservation-guide"],
    "turkey-istanbul-cappadocia-guide": ["doha-stopover-1n2d-qatar-guide"],
    "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide": ["almaty-kazakhstan-3n4d-guide"],
    "georgia-tbilisi-kazbegi-4n5d-guide": ["almaty-kazakhstan-3n4d-guide"],
    "mongolia-ulaanbaatar-terelj-gobi-4n5d-course": ["almaty-kazakhstan-3n4d-guide"],
    "visa-free-stay-duration-guide": ["almaty-kazakhstan-3n4d-guide"],
    "overseas-card-dcc-atm-tips-guide": ["almaty-kazakhstan-3n4d-guide"],
    "winter-travel-destinations": ["almaty-kazakhstan-3n4d-guide"],
    "hakone-kawaguchiko-fuji-onsen-course": ["fuji-yoshida-trail-2027-reservation-guide"],
    "shizuoka-fuji-view-2n3d-guide": ["fuji-yoshida-trail-2027-reservation-guide"],
    "yamanashi-fujiq-highland-ticket-guide": ["fuji-yoshida-trail-2027-reservation-guide"],
    "tokyo-fuji-tour": ["fuji-yoshida-trail-2027-reservation-guide"],
    "japan-travel-tips-2026-essentials-guide": ["fuji-yoshida-trail-2027-reservation-guide"],
    "us-esta-application-guide": ["canada-eta-application-guide"],
    "uk-eta-application-guide": ["canada-eta-application-guide"],
    "oceania-eta-nzeta": ["canada-eta-application-guide"],
    "vancouver-victoria-4n5d-course-guide": ["canada-eta-application-guide"],
    "canada-banff-rockies-course": ["canada-eta-application-guide"],
    "quebec-montreal-old-quebec-4n5d-guide": ["canada-eta-application-guide"],
}

HUB_TOP = {
    "rome": "venice-1n2d-vaporetto-city-access-fee-guide",
    "tokyo": "fuji-yoshida-trail-2027-reservation-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v116pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v116pre")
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
            if len(rel) > 8:
                del rel[8:]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v116pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v116pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v116pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v116pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        top = HUB_TOP.get(hub["slug"])
        if not top:
            continue
        guides = [x for x in (hub.get("guides") or []) if x != top]
        hub["guides"] = [top] + guides
        print(f"  허브 {hub['slug']}: {len(hub['guides'])}편")
    for slug, item in EXTRA.items():
        hub_slug = item.get("hub")
        if not hub_slug:
            continue
        for hub in h["cities"]:
            if hub["slug"] != hub_slug:
                continue
            guides = [x for x in (hub.get("guides") or []) if x != slug]
            hub["guides"] = [slug] + guides
            print(f"  허브 {hub_slug} + {slug} → {len(hub['guides'])}편")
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
