#!/usr/bin/env python3
"""v120: 신규 가이드 5편(484→489)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v120_guides.py

주제 선정 근거(기존 484편 슬러그·제목·키워드·본문 전수 대조 — 전용 글 0건):
  · 볼리비아 우유니 5박7일 — '볼리비아/우유니/라파스' 전용 글 0건(2025-12-02 무비자 시행 반영)
  · 중국 샤먼·구랑위 2박3일 — '샤먼/구랑위/푸젠' 전용 글 0건(무비자 2028-12-31 연장·샹안 공항 이전 반영)
  · 부탄 6박7일 — '부탄/파로/팀푸/푸나카/탁상' 전용 글 0건(SDF·5% GST·가이드 의무 반영)
  · 프렌치폴리네시아 보라보라 5박7일 — '보라보라/타히티/파페에테' 전용 글 0건(나리타 노선 재개 반영)
  · 탄자니아 사파리 6박8일 — '탄자니아/세렝게티/응고롱고로' 전용 글 0건(입국 전용보험 의무화 반영)
  (브리프 예시 중 아테네·산토리니, 크로아티아, 이집트, 하와이, 카파도키아, 수하물 비교는 이미 전용 글이 있어 제외)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-19"

NEW = [
    {
        "slug": "bolivia-uyuni-salt-flat-5n7d-la-paz-guide",
        "category": "미주",
        "navTitle": "볼리비아 우유니 5박7일 — 무비자 90일·투어 79달러",
        "h1": "볼리비아 우유니 5박7일, <em>무비자</em>로 라파스·소금사막",
        "seoTitle": "볼리비아 우유니 5박7일 — 무비자 90일·투어 79달러·라파스 고도 | 트립픽",
        "dek": "볼리비아는 2025년 12월 2일부터 한국 여권 관광 90일 무비자입니다. 인천→라파스 최단 29시간, 라파스→우유니 비행 1시간(12만 원대), 1일 투어 59~79달러, 2박3일 239달러에 입장료 186볼리비아노가 별도입니다.",
        "desc": "볼리비아 우유니 5박7일 정리. 2025년 12월부터 무비자 90일, SIGEMIG 사전등록, 인천→라파스 최단 29시간, 라파스→우유니 1시간, 2박3일 투어 239달러, 입장료 186볼리비아노, 2인 경비 673만 원까지.",
        "keywords": "볼리비아 여행, 우유니 소금사막, 볼리비아 무비자, 라파스 여행, 우유니 투어 가격, 우유니 1일 투어, 우유니 2박3일, 인카와시 섬, 아바로아 보호구역, 엘알토 공항 고도, 볼리비아 항공, 우유니 경비, 볼리비아 환율",
        "image": "images/v120/bolivia-uyuni-salt-flat-5n7d-la-paz-guide.jpg",
        "ogImage": "images/og/v120-uyuni-og.jpg",
        "imageAlt": "우유니 소금사막의 거울 반영",
        "imageCredit": "사진: Christopher Crouzet / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "peru-lima-cusco-machu-picchu-5n7d-guide", "mexico-city-4n5d-teotihuacan-cdmx-guide",
            "cape-town-south-africa-5n7d-table-mountain-guide", "kenya-masai-mara-safari-6n8d-guide",
            "travel-insurance-guide", "visa-free-stay-duration-guide",
        ],
        "ctaTitle": "볼리비아 항공·숙소",
        "ctaText": "인천→라파스는 직항이 없어 2회 이상 경유합니다. 날짜를 정한 뒤 항공과 우유니·라파스 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-19 확인 · 볼리비아 이민청(SIGEMIG)·대통령령 5497호·볼리비아항공(BoA)·노마데스·익스플로어우유니 · 1볼리비아노 = 114.22원 · 1달러 = 1,344.09원",
        "faq": [
            ["볼리비아는 비자가 필요한가요?",
             "한국 일반여권은 2025년 12월 2일부터 관광 목적 90일 무비자입니다. 1년에 90일까지이고 수수료는 없으며, 출발 전 migracion.gob.bo에서 SIGEMIG 사전등록을 해 QR을 저장해야 합니다."],
            ["우유니 투어 요금에 입장료가 포함되나요?",
             "포함되지 않습니다. 1일 투어는 인카와시 섬 30볼리비아노, 2박3일은 아바로아 보호구역 150볼리비아노와 폴케스 온천 6볼리비아노가 더해 합계 186볼리비아노(약 21,200원)를 현장에서 현금으로 냅니다."],
            ["거울 사진은 언제 찍을 수 있나요?",
             "우기인 12~4월에 소금사막에 얕은 물이 고일 때만 반영이 나옵니다. 5~10월은 건기로 육각형 소금판과 별·은하수 촬영에 유리합니다."],
            ["라파스에서 우유니까지 어떻게 가나요?",
             "볼리비아항공이 라파스 07:50 → 우유니 08:50 직항을 하루 1편 운항하며 편도 124,500~162,900원입니다. 버스는 13시간, 기차는 7시간 걸립니다."],
            ["고도는 얼마나 높고 어떤 준비가 필요한가요?",
             "엘알토 공항이 4,061m, 라파스 3,600m, 우유니 3,656m입니다. 도착 첫날은 걷는 시간을 줄이고 물을 2L 이상 마시며, 산소캔은 라파스 약국에서 30~50볼리비아노에 살 수 있습니다."],
        ],
    },
    {
        "slug": "xiamen-gulangyu-2n3d-guide",
        "category": "중국",
        "navTitle": "샤먼·구랑위 2박3일 — 무비자 2028년·페리 35위안",
        "h1": "샤먼·구랑위 2박3일, <em>무비자</em>로 3시간 25분",
        "seoTitle": "샤먼·구랑위 2박3일 — 무비자 30일·페리 35위안·샹안 공항 이전 | 트립픽",
        "dek": "중국 무비자 30일이 2028년 12월 31일까지 연장됐습니다. 인천→샤먼 직항은 3시간 25분, 구랑위 페리는 왕복 35위안으로 15일 전 오전 9시에 열리고, 2027년 1월 21일부터 가오치 공항이 샹안으로 옮겨갑니다.",
        "desc": "샤먼·구랑위 2박3일 정리. 2028년까지 30일 무비자, 인천 직항 3시간 25분, 페리 왕복 35위안(15일 전 예매), 통합권 90위안, 2027-01-21 샹안 공항 이전, 2인 경비 109만 원까지.",
        "keywords": "샤먼 여행, 구랑위 여행, 샤먼 2박3일, 중국 무비자 연장, 구랑위 페리 예매, 구랑위 입장료, 일광암, 숙장화원, 샤먼대학 예약, 난푸퉈사, 샤먼 공항, 샹안 공항, 샤먼 경비",
        "image": "images/v120/xiamen-gulangyu-2n3d-guide.jpg",
        "ogImage": "images/og/v120-xiamen-og.jpg",
        "imageAlt": "중산로에서 본 구랑위 섬",
        "imageCredit": "사진: Slyronit / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "shanghai-2n3d-3n4d-course", "hangzhou-2n3d-westlake-highspeed-rail-guide",
            "beijing-3n4d-course", "taipei-3n4d-course-budget",
            "china-visa-free-alipay-wechat-pay-guide", "weekend-overseas-trip-guide",
        ],
        "ctaTitle": "샤먼 항공·숙소",
        "ctaText": "인천→샤먼 직항은 하루 두 편뿐입니다. 날짜를 정한 뒤 항공과 중산로·구랑위 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-19 확인 · 주중국 대한민국 대사관 무비자 공지(2026-12-01)·샤먼 페리·구랑위 관리위원회·샤먼공항공사 이전 공고(2026-12-12) · 1위안 = 199.72원",
        "faq": [
            ["중국 무비자는 언제까지인가요?",
             "2026년 12월 1일 중국 외교부가 한국을 포함한 49개국 일반여권 소지자의 무비자 정책을 2028년 12월 31일까지 연장한다고 발표했습니다. 관광·비즈니스·친지 방문·경유 목적으로 최대 30일입니다."],
            ["구랑위 페리는 어떻게 예매하나요?",
             "위챗·알리페이의 「屿见厦门」 미니프로그램에서 출발 15일 전 오전 9시(중국 시간)에 열립니다. 여권 실명으로 1인 1일 1장이며 왕복 35위안, 승선할 때 여권 원본을 확인합니다."],
            ["구랑위 입장료는 얼마인가요?",
             "섬 입장은 무료이고 유료 명소만 돈을 받습니다. 일광암 50위안, 숙장화원 30위안, 호월원 10위안이고 5곳 통합권이 90위안입니다. 두 곳 이상 보면 통합권이 이득입니다."],
            ["샤먼 공항이 이전한다는데 언제인가요?",
             "2027년 1월 21일 0시에 샹안 국제공항이 문을 열고 가오치 공항은 같은 날 폐쇄됩니다. 그 이후 출발이라면 항공권의 도착 공항을 확인하고 첫날 일정을 1시간 이상 여유 있게 잡으세요."],
            ["샤먼대학은 예약 없이 들어갈 수 있나요?",
             "2026년 1월 20일부터 온라인 신청 후 무작위 추첨으로 바뀌었습니다. 위챗 공식계정 「厦门大学访客预约系统」에서 3일 전부터 접수하며, 떨어지면 입장할 수 없습니다."],
        ],
    },
    {
        "slug": "bhutan-6n7d-paro-thimphu-punakha-guide",
        "category": "일정·경비",
        "navTitle": "부탄 6박7일 — SDF 1박 100달러·비자 40달러",
        "h1": "부탄 6박7일, <em>SDF 1박 100달러</em>와 파로·팀푸·푸나카",
        "seoTitle": "부탄 6박7일 — SDF 100달러·비자 40달러·5% GST·탁상 사원 | 트립픽",
        "dek": "부탄은 1박당 100달러의 지속가능개발요금(SDF)과 비자 40달러를 함께 냅니다. 2026년부터 관광 서비스에 5% GST가 붙고 공인 가이드 동행이 의무입니다. 탁상 사원 1,000눌트룸, 인천→방콕→파로 18시간.",
        "desc": "부탄 6박7일 정리. SDF 1박 100달러·비자 40달러, 2026년부터 5% GST, 가이드 동행 의무, 탁상 사원 1,000눌트룸, 인천→방콕→파로 18시간, 2인 경비 870만 원까지.",
        "keywords": "부탄 여행, 부탄 6박7일, 부탄 SDF, 부탄 비자, 부탄 가이드 의무, 탁상 사원, 호랑이 둥지, 파로 여행, 팀푸, 푸나카 종, 부탄 GST, 드루크에어, 부탄 경비",
        "image": "images/v120/bhutan-6n7d-paro-thimphu-punakha-guide.jpg",
        "ogImage": "images/og/v120-bhutan-og.jpg",
        "imageAlt": "파로 탁상 사원(호랑이 둥지)",
        "imageCredit": "사진: Gerd Eichmann / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-backpack-swisston"],
        "related": [
            "nepal-6n8d-kathmandu-pokhara-annapurna-guide", "sri-lanka-5n7d-colombo-kandy-ella-galle-guide",
            "india-golden-triangle-delhi-agra-jaipur-5n7d-guide", "fuji-yoshida-trail-2027-reservation-guide",
            "travel-insurance-guide", "visa-free-stay-duration-guide",
        ],
        "ctaTitle": "부탄 항공·숙소",
        "ctaText": "파로행은 방콕 경유뿐이고 주 4~5편입니다. 날짜를 정한 뒤 항공과 팀푸·푸나카·파로 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-19 확인 · 부탄 관광청(bhutan.travel)·문화관광부 유적 입장료 고시·드루크에어·부탄항공 · 1달러 = 1,344.09원 · 1눌트룸 = 인도 루피 1:1",
        "faq": [
            ["부탄 여행 비용은 왜 이렇게 비싼가요?",
             "1박당 100달러의 지속가능개발요금(SDF)이 정부에 따로 납부되기 때문입니다. 6박이면 1인 600달러이고, 여기에 비자 40달러와 가이드·차량·숙소가 더해집니다."],
            ["SDF는 얼마이고 언제까지 유지되나요?",
             "성인 1박 100달러(6~11세 50달러, 6세 미만 면제)이고, 부탄 관광청이 2026년 11월 1일 50% 감면을 2029년 12월 31일까지 연장한다고 발표했습니다. 다만 일부 여행사 요금표에는 2027년 8월 31일까지만 적혀 있어 청구서 단가를 확인해야 합니다."],
            ["혼자 가도 가이드가 꼭 필요한가요?",
             "네. 2026년 4월 8일 문화관광부 공지로 공인 가이드 상시 동행이 의무화됐습니다. 파로·팀푸 밖으로 나가거나 유적에 들어갈 때 가이드 없이는 입장할 수 없습니다."],
            ["탁상 사원(호랑이 둥지) 입장료와 시간은?",
             "입장료는 1,000눌트룸이고 6~17세는 500눌트룸입니다. 왕복 4~5시간 트레킹이며 3,120m까지 오릅니다. 아침 7시에 출발해 11시 전 도착하는 일정이 일반적입니다."],
            ["부탄에 5% GST가 붙었나요?",
             "2026년 1월 1일부터 관광 서비스(호텔·가이드·차량·식사)에 5% GST가 적용됩니다. SDF와 비자 수수료, 국제선 항공권은 면제입니다. 견적서에 GST 포함 여부를 확인하세요."],
        ],
    },
    {
        "slug": "bora-bora-tahiti-5n7d-guide",
        "category": "일정·경비",
        "navTitle": "보라보라 5박7일 — 나리타 경유·왕복 18,946 XPF",
        "h1": "보라보라 5박7일, <em>나리타 경유</em>로 타히티와 석호",
        "seoTitle": "보라보라·타히티 5박7일 — 무비자 90일·나리타 경유·오버워터 값 | 트립픽",
        "dek": "보라보라는 한국 여권 무비자 90일이고, 도쿄 나리타에서 에어타히티누이 10시간 40분, 파페에테에서 국내선 50분을 더 갑니다. 국내선 왕복 18,946 XPF, 오버워터 1박 925달러, 숙박 세금 16.6%가 기준입니다.",
        "desc": "보라보라·타히티 5박7일 정리. 무비자 90일·여권 3개월, 나리타 경유 10시간 40분, 타히티→보라보라 50분 18,946 XPF, 오버워터 1박 925달러, 세금 16.6%, 2인 1,152만 원까지.",
        "keywords": "보라보라 여행, 타히티 여행, 보라보라 5박7일, 보라보라 무비자, 에어타히티누이, 나리타 파페에테, 파페에테 보라보라 항공, 오버워터 방갈로 가격, 보라보라 세금, 마티라 해변, 오테마누산, 보라보라 경비",
        "image": "images/v120/bora-bora-tahiti-5n7d-guide.jpg",
        "ogImage": "images/og/v120-borabora-og.jpg",
        "imageAlt": "보라보라 오테마누산과 석호",
        "imageCredit": "사진: rachel_thecat / Wikimedia Commons, CC BY-SA 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-waterproof-sinji"],
        "related": [
            "maldives-resort-transfer-budget", "honeymoon-destinations-budget-guide",
            "hawaii-oahu-5n7d-course", "newzealand-south-island-queenstown-milford",
            "sydney-4n5d-course", "overseas-card-dcc-atm-tips-guide",
        ],
        "ctaTitle": "타히티 항공·숙소",
        "ctaText": "나리타→파페에테는 월·목·금 출발뿐입니다. 요일을 먼저 정한 뒤 항공과 보라보라 리조트를 함께 비교하세요.",
        "fxNote": "2026-12-19 확인 · 프랑스령 폴리네시아 고등판무관 입국 규정·에어타히티누이·에어타히티 요금표(2026-09) · 1,000 XPF = 12,058원 · 1달러 = 1,344.09원",
        "faq": [
            ["보라보라는 비자가 필요한가요?",
             "한국 여권은 무비자로 6개월 중 90일까지 체류할 수 있습니다. 여권은 출국일 기준 3개월 이상 유효하고 빈 페이지가 2쪽 있어야 하며, 귀국 항공권과 숙소 예약을 확인합니다."],
            ["한국에서 보라보라까지 얼마나 걸리나요?",
             "인천→나리타 2시간 15분, 나리타→파페에테 10시간 40분, 파페에테→보라보라 50분입니다. 최적 연결로 인천 출발 약 15시간 만에 파페에테에 도착합니다."],
            ["타히티에서 보라보라 항공권은 얼마인가요?",
             "에어타히티 왕복이 18,946 XPF(세금 6,246 XPF 포함, 약 22만 8천 원)부터이고 유연 운임은 40,246 XPF입니다. 공항에서 바이타페까지 나베트는 항공권에 포함됩니다."],
            ["오버워터 방갈로 1박 요금은?",
             "2026년 12월 조사에서 2인 기준 최저 925달러(르 모아나), 중간값 1,401달러, 최고 7,947달러(콘래드)입니다. 객실 요금에 16.6% 세금과 1인 1박 200 XPF 체류세가 별도로 붙습니다."],
            ["언제 가는 게 좋은가요?",
             "11~3월은 우기로 가장 저렴하고, 4~6월과 9~11월은 날씨와 가격의 균형이 좋습니다. 7~8월과 연말연시는 최고 성수기로 방갈로가 6~12개월 전에 마감됩니다."],
        ],
    },
    {
        "slug": "tanzania-serengeti-ngorongoro-6n8d-guide",
        "category": "일정·경비",
        "navTitle": "탄자니아 사파리 6박8일 — 세렝게티 82.60달러",
        "h1": "탄자니아 사파리 6박8일, <em>세렝게티</em>와 응고롱고로 분화구",
        "seoTitle": "탄자니아 사파리 6박8일 — 세렝게티 82.60달러·입국보험 44달러 | 트립픽",
        "dek": "탄자니아는 e-비자 50달러에 2026년 10월부터 입국 전용보험 44달러가 의무입니다. 세렝게티 1인 1박 82.60달러, 응고롱고로 70.80달러에 분화구 차량료 295달러가 붙고, 6박8일 2인은 1,140만 원 안팎입니다.",
        "desc": "탄자니아 사파리 6박8일 정리. e-비자 50달러·입국보험 44달러 의무, 세렝게티 82.60달러·분화구 차량 295달러, 세렝게티 3박 동선, 카타르 경유 22시간, 2인 경비는 항공 포함 1,139만 원까지 계산했습니다.",
        "keywords": "탄자니아 여행, 탄자니아 사파리, 세렝게티 사파리, 응고롱고로 분화구, 탄자니아 비자, 탄자니아 입국보험, 세렝게티 입장료, 응고롱고로 입장료, 마라강 대이동, 킬리만자로 공항, 아루샤 사파리, 탄자니아 경비",
        "image": "images/v120/tanzania-serengeti-ngorongoro-6n8d-guide.jpg",
        "ogImage": "images/og/v120-tanzania-og.jpg",
        "imageAlt": "세렝게티 코가텐데의 누 대이동",
        "imageCredit": "사진: Reginald Victor Runyoro / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "kenya-masai-mara-safari-6n8d-guide", "cape-town-south-africa-5n7d-table-mountain-guide",
            "morocco-marrakech-fes-sahara-6n8d-guide", "egypt-cairo-luxor-tour-guide",
            "travel-insurance-guide", "visa-free-stay-duration-guide",
        ],
        "ctaTitle": "탄자니아 항공·숙소",
        "ctaText": "인천→킬리만자로는 도하·아디스 경유로 16~22시간입니다. 날짜를 정한 뒤 항공과 사파리 상품을 함께 비교하세요.",
        "fxNote": "2026-12-19 확인 · 탄자니아 이민국·재무부 인바운드보험 고시(GN 256/2026)·TANAPA·NCAA · 1달러 = 1,344.09원 · 1실링 = 0.4888원",
        "faq": [
            ["탄자니아 비자는 얼마인가요?",
             "관광 단일 비자가 50달러이고 90일 체류가 가능합니다. visa.immigration.go.tz에서 e-비자로 신청하면 처리에 10일쯤 걸리고, 공항 도착비자도 50달러로 받을 수 있습니다."],
            ["입국 전용보험이 정말 의무인가요?",
             "2026년 10월 1일부터 본토와 잔지바르 모두 의무입니다. 정부가 지정한 NIC(본토) 또는 ZIC(잔지바르)에서만 가입할 수 있고 44달러, 최대 92일을 보장합니다. 다른 여행자보험은 인정되지 않으며 없으면 입국이 거절될 수 있습니다."],
            ["세렝게티와 응고롱고로 입장료는?",
             "세렝게티는 성수기 82.60달러, 비수기(3/15~5/15) 70.80달러(1인 24시간, VAT 포함)입니다. 응고롱고로 보전지역은 70.80달러이고, 분화구로 내려가려면 차량 1대당 295달러를 더 냅니다."],
            ["대이동은 언제 볼 수 있나요?",
             "마라강 건너기는 7~10월 세렝게티 북부(코가텐데)에서 가장 기대할 수 있습니다. 다만 자연 현상이라 보장되지 않고, 2월에는 응고롱고로 초원의 출산 장면을 볼 수 있습니다."],
            ["사파리 팁은 얼마나 준비하나요?",
             "가이드 하루 10~15달러, 차량·기사 하루 5~10달러, 롯지 스태프 1회 5~10달러가 관행입니다. 7일이면 1인 120~200달러를 달러 소액권으로 준비하세요."],
        ],
    },
]

EXTRA = {
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide": {
        "hub": None, "regions": ["etc"], "tags": ["자연", "장거리"], "stayRegions": [],
        "takeaway": "한국 여권은 2025년 12월부터 볼리비아 무비자 90일입니다. 인천→라파스 최단 29시간, 우유니 투어 1일 59~79달러·2박3일 239달러에 입장료 186볼리비아노가 별도입니다.",
        "facts": [["무비자", "90일 · SIGEMIG QR"], ["우유니 2박3일", "239달러 · 입장료 186Bs"]],
    },
    "xiamen-gulangyu-2n3d-guide": {
        "hub": None, "regions": ["cn"], "tags": ["주말", "가성비"], "stayRegions": [],
        "takeaway": "중국 무비자는 2028-12-31까지 30일입니다. 인천→샤먼 3시간 25분, 구랑위 페리 왕복 35위안(15일 전 09시 예매), 통합권 90위안, 2027-01-21 샹안 공항 이전입니다.",
        "facts": [["무비자", "30일 · 2028-12-31까지"], ["구랑위 페리", "왕복 35위안"]],
    },
    "bhutan-6n7d-paro-thimphu-punakha-guide": {
        "hub": None, "regions": ["etc"], "tags": ["고대유적", "트레킹"], "stayRegions": [],
        "takeaway": "부탄은 SDF 1박 100달러와 비자 40달러를 함께 냅니다. 2026년부터 관광 서비스 5% GST, 공인 가이드 동행 의무이고, 탁상 사원 입장료는 1,000눌트룸입니다.",
        "facts": [["SDF", "1박 100달러 · 6박 600달러"], ["탁상 사원", "1,000눌트룸 · 왕복 4~5시간"]],
    },
    "bora-bora-tahiti-5n7d-guide": {
        "hub": None, "regions": ["etc"], "tags": ["휴양", "허니문"], "stayRegions": [],
        "takeaway": "보라보라는 무비자 90일이고 나리타 경유 10시간 40분 + 국내선 50분입니다. 국내선 왕복 18,946 XPF, 오버워터 1박 925달러부터이며 숙박 세금이 16.6% 붙습니다.",
        "facts": [["무비자", "90일 · 여권 3개월"], ["국내선 왕복", "18,946 XPF~"]],
    },
    "tanzania-serengeti-ngorongoro-6n8d-guide": {
        "hub": None, "regions": ["etc"], "tags": ["사파리", "경비"], "stayRegions": [],
        "takeaway": "탄자니아는 e-비자 50달러에 입국 전용보험 44달러(2026-10-01~)가 의무입니다. 세렝게티 82.60달러·응고롱고로 70.80달러, 분화구 차량료 295달러가 별도입니다.",
        "facts": [["세렝게티", "82.60달러 · 1인 24시간"], ["입국보험", "44달러 · 의무"]],
    },
}

BACK = {
    # 볼리비아 우유니
    "peru-lima-cusco-machu-picchu-5n7d-guide": ["bolivia-uyuni-salt-flat-5n7d-la-paz-guide"],
    "mexico-city-4n5d-teotihuacan-cdmx-guide": ["bolivia-uyuni-salt-flat-5n7d-la-paz-guide"],
    "kenya-masai-mara-safari-6n8d-guide": [
        "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "tanzania-serengeti-ngorongoro-6n8d-guide"],
    "cape-town-south-africa-5n7d-table-mountain-guide": [
        "tanzania-serengeti-ngorongoro-6n8d-guide", "bolivia-uyuni-salt-flat-5n7d-la-paz-guide"],
    # 샤먼
    "shanghai-2n3d-3n4d-course": ["xiamen-gulangyu-2n3d-guide"],
    "hangzhou-2n3d-westlake-highspeed-rail-guide": ["xiamen-gulangyu-2n3d-guide"],
    "beijing-3n4d-course": ["xiamen-gulangyu-2n3d-guide"],
    "taipei-3n4d-course-budget": ["xiamen-gulangyu-2n3d-guide"],
    "china-visa-free-alipay-wechat-pay-guide": ["xiamen-gulangyu-2n3d-guide"],
    "weekend-overseas-trip-guide": ["xiamen-gulangyu-2n3d-guide"],
    # 부탄
    "nepal-6n8d-kathmandu-pokhara-annapurna-guide": ["bhutan-6n7d-paro-thimphu-punakha-guide"],
    "sri-lanka-5n7d-colombo-kandy-ella-galle-guide": ["bhutan-6n7d-paro-thimphu-punakha-guide"],
    "india-golden-triangle-delhi-agra-jaipur-5n7d-guide": ["bhutan-6n7d-paro-thimphu-punakha-guide"],
    "fuji-yoshida-trail-2027-reservation-guide": ["bhutan-6n7d-paro-thimphu-punakha-guide"],
    # 보라보라
    "maldives-resort-transfer-budget": ["bora-bora-tahiti-5n7d-guide"],
    "honeymoon-destinations-budget-guide": ["bora-bora-tahiti-5n7d-guide"],
    "hawaii-oahu-5n7d-course": ["bora-bora-tahiti-5n7d-guide"],
    "newzealand-south-island-queenstown-milford": ["bora-bora-tahiti-5n7d-guide"],
    "sydney-4n5d-course": ["bora-bora-tahiti-5n7d-guide"],
    "overseas-card-dcc-atm-tips-guide": [
        "bora-bora-tahiti-5n7d-guide", "bolivia-uyuni-salt-flat-5n7d-la-paz-guide"],
    # 탄자니아
    "morocco-marrakech-fes-sahara-6n8d-guide": ["tanzania-serengeti-ngorongoro-6n8d-guide"],
    "egypt-cairo-luxor-tour-guide": ["tanzania-serengeti-ngorongoro-6n8d-guide"],
    # 공통 서류·보험
    "travel-insurance-guide": [
        "tanzania-serengeti-ngorongoro-6n8d-guide", "bhutan-6n7d-paro-thimphu-punakha-guide",
        "bolivia-uyuni-salt-flat-5n7d-la-paz-guide"],
    "visa-free-stay-duration-guide": [
        "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "xiamen-gulangyu-2n3d-guide",
        "bhutan-6n7d-paro-thimphu-punakha-guide", "tanzania-serengeti-ngorongoro-6n8d-guide"],
}

# v117~v119 신규 15편은 related 6·양방향 회귀 검증 대상이라 건드리지 않는다.
KEEP6 = {
    "germany-munich-neuschwanstein-romantic-road-guide", "los-angeles-3n4d-course-budget",
    "tromso-aurora-norway-3n4d-guide", "kenya-masai-mara-safari-6n8d-guide",
    "san-francisco-3n4d-course-budget", "yokohama-1n2d-minatomirai-daytrip-guide",
    "tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
    "orlando-5n7d-disney-universal-epic-guide", "hangzhou-2n3d-westlake-highspeed-rail-guide",
    "sri-lanka-5n7d-colombo-kandy-ella-galle-guide", "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
    "mexico-city-4n5d-teotihuacan-cdmx-guide", "turkey-pamukkale-ephesus-izmir-guide",
    "cape-town-south-africa-5n7d-table-mountain-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v120pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v120pre")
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
        rec["read"] = 13
        g["guides"].append(rec)
    for src, dsts in BACK.items():
        if src not in known:
            print("  ! 없는 가이드:", src)
            continue
        for x in g["guides"]:
            if x["slug"] != src:
                continue
            rel = x.setdefault("related", [])
            orig_n = len(rel)
            for dst in dsts:
                if dst in rel:
                    rel.remove(dst)
                rel.insert(0, dst)
            cap = 6 if src in KEEP6 else max(orig_n, 7)
            if len(rel) > cap:
                del rel[cap:]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v120pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v120pre")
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
