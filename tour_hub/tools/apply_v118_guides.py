#!/usr/bin/env python3
"""v118: 신규 가이드 5편(474→479)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v118_guides.py

주제 선정 근거(기존 474편 슬러그·제목·키워드·본문 전수 대조 — 전용 글 0건):
  · 요코하마 1박2일 — 'yokohama' 0건(도쿄 근교 가마쿠라·하코네와 별개 도시)
  · 대마도(쓰시마) 1박2일 — 'tsushima/대마도/쓰시마' 전용 글 0건(부산 출발 국경의 섬)
  · 동남아·대만 입국신고서 8종 — 'TDAC/eTravel/MDAC/SGAC/TWAC' 전용 글 0건(문서마다 언급만 있음)
  · 올랜도 5박7일 — 'orlando/올랜도' 0건(LA·샌프란시스코와 별개 테마파크 도시)
  · 항저우 2박3일 — 'hangzhou/항저우' 0건(상하이와 별개 도시·2028-12-31 무비자 연장 반영)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-18"

NEW = [
    {
        "slug": "yokohama-1n2d-minatomirai-daytrip-guide",
        "category": "일본",
        "navTitle": "요코하마 1박2일 — 도쿄역 530엔·에어캐빈 1,000엔",
        "h1": "요코하마 1박2일, <em>도쿄</em>에서 25분인데 바다는 다른 나라",
        "seoTitle": "요코하마 1박2일 — 도쿄역 530엔·에어캐빈 1,000엔·컵누들 500엔 | 트립픽",
        "dek": "도쿄역에서 JR 530엔·25분이면 요코하마입니다. 미나토미라이선 1일권 460엔, 에어캐빈 1,000엔, 컵누들 박물관 500엔이고 랜드마크 스카이 가든은 2028년까지 닫혀 있습니다.",
        "desc": "요코하마 1박2일 정리. 도쿄역 JR 530엔·시부야 도큐 310엔, 미나토미라이선 1일권 460엔, 에어캐빈 1,000엔, 컵누들 500엔·라멘박물관 450엔·산케이엔 900엔, 스카이 가든 휴관까지 2026년 값으로 계산.",
        "keywords": "요코하마 여행, 요코하마 1박2일, 요코하마 당일치기, 도쿄 근교 여행, 미나토미라이, 요코하마 에어캐빈, 컵누들 박물관, 요코하마 차이나타운, 신요코하마 라멘박물관, 요코하마 가는 법",
        "image": "images/v118/yokohama-1n2d-minatomirai-daytrip-guide.jpg",
        "ogImage": "images/og/v118-yokohama-og.jpg",
        "imageAlt": "요코하마 미나토미라이 스카이라인과 항구",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-neckpillow-rango"],
        "related": [
            "tokyo-kamakura-enoshima-daytrip", "tokyo-3n4d-course-budget",
            "tokyo-subway-ticket", "tokyo-subway-pass-vs-suica-guide",
            "japan-ic-card", "tokyo-travel-tips-mistake-prevention-guide",
        ],
        "ctaTitle": "요코하마 숙소·도쿄 항공",
        "ctaText": "요코하마 1박2일은 숙소 위치가 이동 시간을 가릅니다. 요코하마역·미나토미라이 주변으로 잡고 도쿄 항공권과 함께 비교하세요.",
        "fxNote": "2026-12-18 확인 · JR동일본(2026-03-14 개정)·도큐·미나토미라이선·요코하마시 공식 요금 · 100엔 = 832.22원",
        "faq": [
            ["도쿄에서 요코하마는 당일치기로 충분한가요?",
             "미나토미라이·차이나타운·야마시타 공원만 보면 하루로 충분합니다. 컵누들 박물관·산케이엔·신요코하마 라멘박물관까지 넣으려면 1박2일이 편합니다."],
            ["도쿄에서 가장 싸고 빠른 방법은?",
             "시부야역에서 도큐 도요코선 310엔·27~30분, 시나가와역에서 게이큐 320엔·17분입니다. 도쿄역에서는 JR 도카이도선 530엔·25분입니다."],
            ["랜드마크 타워 전망대는 볼 수 없나요?",
             "69층 스카이 가든은 2025년 12월 31일로 휴관해 2028년 이후 재개 예정입니다. 대신 마린타워(데이 1,000엔·주말 1,200엔, 나이트 1,200~1,400엔)와 에어캐빈·코스모클록21을 쓰세요."],
            ["컵누들 박물관 예약과 요금은?",
             "입장 500엔(고등학생 이하 무료), 마이컵누들 팩토리 500엔, 치킨라멘 팩토리 1,200엔(초등 600엔, 예약제)입니다. 10:00~18:00(입장 17:00), 화요일 휴관(공휴일이면 다음 날)입니다."],
            ["교통 패스는 무엇이 이득인가요?",
             "미나토미라이선 1일권 460엔이 요코하마역↔미나토미라이 왕복보다 60엔 비싸지만 2~3번 타면 이득입니다. 시부야에서 오면 도큐 미나토미라이 패스 920엔이 따로 사는 것보다 115엔 쌉니다."],
        ],
    },
    {
        "slug": "tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
        "category": "일본",
        "navTitle": "대마도 1박2일 — 부산항 1시간 20분·편도 90,000원",
        "h1": "대마도 1박2일, <em>부산</em>에서 1시간 20분이면 국경의 섬",
        "seoTitle": "대마도 1박2일 — 부산 배편 90,000원·출국세 3,000엔·버스 1,040엔 | 트립픽",
        "dek": "부산항에서 히타카츠까지 세 선사가 1시간 10분~1시간 30분에 닿습니다. 편도 90,000원부터, 일본 출국세 3,000엔과 버스 1일권 1,040엔까지 2026년 값으로 정리했습니다.",
        "desc": "대마도 1박2일 정리. 부산항에서 히타카츠·이즈하라 3개 선사 편도 90,000~120,000원·일본 출국세 3,000엔, 버스 1일권 1,040엔, 렌터카 국제면허, 한국전망대·만관교 2인 경비를 2026년 값으로 계산.",
        "keywords": "대마도 여행, 대마도 1박2일, 대마도 배편, 부산 대마도 배, 히타카츠, 이즈하라, 쓰시마 여행, 대마도 렌터카, 대마도 버스, 대마도 여권",
        "image": "images/v118/tsushima-1n2d-ferry-hitakatsu-izuhara-guide.jpg",
        "ogImage": "images/og/v118-tsushima-og.jpg",
        "imageAlt": "대마도 바다에 서 있는 도리이",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-powerbank-spidy"],
        "related": [
            "busan-fukuoka-ferry-new-camellia-guide", "busan-haeundae-gwangalli-2d",
            "japan-visit-japan-web-qr-code-entry-guide", "japan-rental-car-etc-guide",
            "international-driving-permit-guide", "visa-free-stay-duration-guide",
        ],
        "ctaTitle": "대마도 배편·숙소",
        "ctaText": "돌아오는 배가 먼저 찹니다. 왕복 배편과 히타카츠 숙소를 함께 보고 날짜를 정하세요.",
        "fxNote": "2026-12-18 확인 · 쓰시마 부산사무소·대아고속해운·팬스타·스타라인·국세청 · 100엔 = 832.22원",
        "faq": [
            ["대마도 가는데 여권이 필요한가요?",
             "필요합니다. 쓰시마 부산사무소 안내대로 여권이 필요하고 비자는 필요 없습니다. 관광 목적 단기 체류는 90일까지입니다."],
            ["배편은 얼마이고 얼마나 걸리나요?",
             "히타카츠는 편도 90,000원부터(대아·팬스타 주중), 스타라인 100,000원이고 1시간 10분~1시간 30분 걸립니다. 이즈하라행은 110,000원부터 2시간 20분 안팎입니다."],
            ["왕복 총액은 얼마인가요?",
             "히타카츠 평일 왕복 기준 유류할증료·터미널 이용료·일본 출국세 3,000엔을 더해 1인 242,128~250,128원입니다."],
            ["차 없이 다닐 수 있나요?",
             "가능합니다. 버스 1일 프리패스 1,040엔으로 전 노선을 타고, 이즈하라↔히타카츠 종단 버스는 3,380엔·하루 5편입니다. 다만 배차가 드물어 시간을 확인하세요."],
            ["렌터카에 무엇이 필요한가요?",
             "1949년 제네바 협약 국제운전면허증, 여권, 한국 운전면허증 세 가지입니다. 영문 운전면허증은 일본에서 인정되지 않습니다."],
        ],
    },
    {
        "slug": "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
        "category": "준비물·경비",
        "navTitle": "동남아·대만 입국신고서 8종 — 전부 무료, 3~7일 전",
        "h1": "동남아·대만 입국신고서 8종, <em>전부 무료</em>인데 시점이 다릅니다",
        "seoTitle": "동남아·대만 입국신고서 8종 — TDAC·eTravel·MDAC·SGAC·TWAC 무료 정리 | 트립픽",
        "dek": "태국 TDAC·필리핀 eTravel·싱가포르 SGAC는 도착 3일 전, 말레이시아 MDAC는 제출일 포함 3일, 대만 TWAC·캄보디아 e-Arrival은 7일 전부터입니다. 8종의 공식 주소와 무료 여부, 2027년 변경을 정리했습니다.",
        "desc": "동남아·대만 입국신고서 8종 정리. 태국 TDAC·필리핀 eTravel·싱가포르 SGAC·말레이시아 MDAC·대만 TWAC·캄보디아 e-Arrival·인도네시아 All Indonesia·베트남 PAI의 공식 주소와 무료·제출 시점을 비교.",
        "keywords": "태국 TDAC, 필리핀 eTravel, 말레이시아 MDAC, 싱가포르 SGAC, 대만 TWAC, 캄보디아 e-Arrival, 인도네시아 All Indonesia, 베트남 PAI, 동남아 입국신고서, 입국카드",
        "image": "images/v118/southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide.jpg",
        "ogImage": "images/og/v118-arrivalcard-og.jpg",
        "imageAlt": "수완나품 공항 터미널",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab", "cp-powerbank-spidy"],
        "related": [
            "entry-immigration-guide", "visa-free-stay-duration-guide",
            "japan-visit-japan-web-qr-code-entry-guide",
            "bangkok-airport-suvarnabhumi-vs-donmueang-transfer-guide",
            "taiwan-transport-thsr-guide", "southeast-asia-injection-guide",
        ],
        "ctaTitle": "동남아 항공·숙소",
        "ctaText": "입국신고서는 무료지만 시점이 나라마다 다릅니다. 도착 3~7일 전에 맞춰 항공과 숙소를 확정하세요.",
        "fxNote": "2026-12-18 확인 · 태국 이민국·필리핀 eTravel·싱가포르 ICA·말레이시아 이민국·대만 이민서·인도네시아·베트남 공안부 공식 안내",
        "faq": [
            ["입국신고서는 모두 무료인가요?",
             "네. 태국 TDAC, 필리핀 eTravel, 싱가포르 SGAC, 말레이시아 MDAC, 대만 TWAC, 캄보디아 e-Arrival, 인도네시아 All Indonesia, 베트남 PAI 모두 무료입니다. 수수료를 요구하면 가짜 사이트입니다."],
            ["언제 제출해야 하나요?",
             "태국·필리핀·싱가포르는 도착 3일 전, 말레이시아는 제출일 포함 3일, 대만·캄보디아는 7일 전부터, 인도네시아는 3일 전부터, 베트남은 도착 3일 전~도착일입니다."],
            ["비자 없이 갈 수 있나요?",
             "한국 일반여권은 태국·말레이시아·싱가포르·대만 90일, 베트남 45일, 필리핀 30일이 무비자입니다. 인도네시아는 도착비자 30일(500,000루피아), 캄보디아는 비자 30일(30달러)이 필요합니다."],
            ["말레이시아 MDAC는 2027년에 바뀌나요?",
             "2027년 1월 1일부터 MyNIISe 2.0 앱이나 NIISe 포털로 접수하며 건강신고가 추가됩니다. 외교·관용 여권과 영주권·장기체류 허가자는 건강신고만 냅니다."],
            ["대만 TWAC는 언제부터 낼 수 있나요?",
             "도착일을 포함한 7일 전부터입니다. 2026년 7월 3일에서 7일로 늘어났고, 1인이 최대 10명까지 대신 제출할 수 있습니다."],
        ],
    },
    {
        "slug": "orlando-5n7d-disney-universal-epic-guide",
        "category": "미주",
        "navTitle": "올랜도 5박7일 — 디즈니 119~229달러·에픽 134.99달러",
        "h1": "올랜도 5박7일, <em>날짜</em>를 바꾸면 티켓이 30만 원 싸집니다",
        "seoTitle": "올랜도 5박7일 — 디즈니 119~229달러·에픽 유니버스 134.99달러 | 트립픽",
        "dek": "디즈니 월드 1일권은 날짜·파크별 119~229달러, 유니버설 에픽 유니버스는 134.99달러부터입니다. 스페셜 3일 297달러, 주차 35달러, Mears Connect 17.60달러까지 2026년 값으로 계산했습니다.",
        "desc": "올랜도 5박7일 정리. 디즈니 1일 119~229달러·파크호퍼, 유니버설 스페셜 3일 297달러·에픽 134.99달러, 주차 35달러, Mears Connect 17.60달러, ESTA 40.62달러까지 2026년 값 계산.",
        "keywords": "올랜도 여행, 올랜도 5박7일, 디즈니월드 티켓 가격, 유니버설 올랜도, 에픽 유니버스, 디즈니 파크호퍼, 올랜도 공항 픽업, Mears Connect, 올랜도 렌터카, 미국 테마파크 경비",
        "image": "images/v118/orlando-5n7d-disney-universal-epic-guide.jpg",
        "ogImage": "images/og/v118-orlando-og.jpg",
        "imageAlt": "월트 디즈니 월드 신데렐라 성",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-powerbank-spidy"],
        "related": [
            "los-angeles-3n4d-course-budget", "san-francisco-3n4d-course-budget",
            "usa-rental-car-insurance-guide", "us-esta-application-guide",
            "new-york-4n5d-course-budget", "cancun-all-inclusive-isla-mujeres-5n7d-guide",
        ],
        "ctaTitle": "올랜도 티켓·숙소",
        "ctaText": "디즈니는 날짜에 따라 1일권이 두 배 가까이 차이 납니다. 날짜를 정한 뒤 티켓과 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-18 확인 · 디즈니·유니버설 공식 티켓 달력·MCO·Mears Connect · 1달러 = 1,342.28원",
        "faq": [
            ["디즈니 1일권은 얼마인가요?",
             "파크·날짜별로 119~229달러입니다. 매직 킹덤 139~229, EPCOT 129~229, 할리우드 스튜디오 139~214, 애니멀 킹덤 119~189달러이고 세금 6.5% 별도입니다."],
            ["에픽 유니버스는 어떻게 넣나요?",
             "에픽 유니버스는 별도 부지라 1일 파크투파크로는 갈 수 없습니다. 1일권 134.99달러부터, 스페셜 3일권 297달러(에픽·스튜디오·아일랜드 1일씩)가 가장 저렴합니다."],
            ["공항에서 디즈니까지 어떻게 가나요?",
             "Mears Connect 스탠더드 성인 편도 17.60달러(왕복 33.60달러, 유류할증 6% 별도), 우버 40~53달러 + 공항 픽업 7달러입니다. 3명 이상이면 우버 XL이 유리합니다."],
            ["인천에서 직항이 있나요?",
             "없습니다. 애틀랜타 경유가 가장 빠르며 평균 17시간 24분~18시간입니다. 왕복 항공권은 1인 133만~193만 원대입니다."],
            ["차 없이 다닐 수 있나요?",
             "디즈니 리조트 숙박객은 무료 셔틀·모노레일·스카이라이너·보트로, 유니버설 호텔 숙박객은 무료 셔틀로 파크를 오갑니다. 리조트 밖과 왕복은 우버나 렌터카가 필요합니다."],
        ],
    },
    {
        "slug": "hangzhou-2n3d-westlake-highspeed-rail-guide",
        "category": "중국",
        "navTitle": "항저우 2박3일 — 서호 무료·영은사 무료 예약·고속철 48위안",
        "h1": "항저우 2박3일, <em>서호</em>도 영은사도 이제 무료입니다",
        "seoTitle": "항저우 2박3일 — 상하이 고속철 48위안·서호 무료·영은사 예약제 | 트립픽",
        "dek": "서호 입장은 무료이고 영은사도 2025년 12월부터 무료(실명 예약제)입니다. 상하이 홍차오→항저우동 고속철은 2등석 48~87위안·45분부터, 인천 직항은 2시간 15분입니다.",
        "desc": "항저우 2박3일 정리. 서호 무료·뇌봉탑 40위안, 영은사 무료 7일 전 예약, 상하이 고속철 48~87위안, 지하철 1일권 15위안, 공항 19호선 29분, 우전 150위안까지 2026년 공식 값으로 2인 경비 계산.",
        "keywords": "항저우 여행, 항저우 2박3일, 항저우 고속철, 상하이 항저우, 서호 여행, 영은사 예약, 뇌봉탑 입장료, 항저우 공항 지하철, 우전 가는 법, 중국 무비자",
        "image": "images/v118/hangzhou-2n3d-westlake-highspeed-rail-guide.jpg",
        "ogImage": "images/og/v118-hangzhou-og.jpg",
        "imageAlt": "서호와 뇌봉탑",
        "imageCredit": "사진: Wikimedia Commons",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-passport-reindeer", "cp-powerbank-spidy"],
        "related": [
            "shanghai-2n3d-3n4d-course", "china-visa-free-alipay-wechat-pay-guide",
            "beijing-3n4d-course", "chengdu-3n4d-course-guide",
            "xian-terracotta-3n4d-guide", "qingdao-2n3d-course",
        ],
        "ctaTitle": "항저우 항공·숙소",
        "ctaText": "상하이와 묶으면 고속철 45분이면 닿습니다. 항공권과 호빈 숙소를 날짜별로 비교하세요.",
        "fxNote": "2026-12-18 확인 · 중국철도 12306·항저우 지하철·서호 풍경구·영은사 예약 안내 · 1위안 = 201.57원",
        "faq": [
            ["한국에서 항저우는 무비자로 가나요?",
             "네. 한국 일반여권은 2026년 12월 1일 발표로 2028년 12월 31일까지 30일 무비자입니다. 관광·친지 방문·경유가 대상입니다."],
            ["영은사는 예약이 필요한가요?",
             "필요합니다. 2025년 12월 1일부터 무료이고, 알리페이·위챗 미니프로그램 '杭州灵隐飞来峰'에서 7일 전 08:00부터 전날까지 실명 예약합니다. 당일 예약과 현장 접수는 없습니다."],
            ["상하이에서 고속철로 얼마인가요?",
             "상하이 홍차오→항저우동은 45분~1시간 27분, 2등석 48~87위안입니다. 탄력 요금제라 열차·시간대별로 다르고, 표는 15일 전부터 12306에서 여권으로 삽니다."],
            ["뇌봉탑과 서호 배는 얼마인가요?",
             "서호 산책은 무료이고, 뇌봉탑 성인 40위안, 삼담인월 유람선은 55~70위안(섬 입장 포함)입니다. 뇌봉탑은 11~3월 17:30에 닫습니다."],
            ["공항에서 시내까지 어떻게 가나요?",
             "지하철 19호선으로 항저우동역까지 29분·7~9위안, 서호북 환승으로 용상교까지 40~45분입니다. 심야에는 23:30부터 우린먼행 야간버스 20위안이 있습니다."],
        ],
    },
]

EXTRA = {
    "yokohama-1n2d-minatomirai-daytrip-guide": {
        "hub": None, "regions": ["jp"], "tags": ["일정", "교통패스"], "stayRegions": [],
        "takeaway": "도쿄역에서 JR 530엔·25분이면 요코하마입니다. 스카이 가든은 2028년까지 휴관이라 마린타워·에어캐빈으로 전망을 대신하고, 컵누들 500엔·산케이엔 900엔·미나토미라이 1일권 460엔이 기본값입니다.",
        "facts": [["도쿄역→요코하마", "JR 530엔 · 25분"], ["미나토미라이 1일권", "460엔 · 3,828원"]],
    },
    "tsushima-1n2d-ferry-hitakatsu-izuhara-guide": {
        "hub": None, "regions": ["jp"], "tags": ["교통패스", "가성비"], "stayRegions": [],
        "takeaway": "부산→히타카츠는 3개 선사가 1시간 10분~1시간 30분에 닿고 편도 90,000원부터입니다. 출국세 3,000엔과 유류할증료를 더하면 왕복 1인 24만~25만 원, 버스 1일권은 1,040엔입니다.",
        "facts": [["부산→히타카츠", "편도 90,000원 · 1시간 10분"], ["버스 1일권", "1,040엔 · 8,655원"]],
    },
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide": {
        "hub": None, "regions": ["etc"], "tags": ["시즌·서류", "eSIM"], "stayRegions": [],
        "takeaway": "동남아·대만 입국신고서 8종은 모두 무료이고 시점이 다릅니다. 태국·필리핀·싱가포르는 도착 3일 전, 말레이시아는 제출일 포함 3일, 대만·캄보디아는 7일 전부터입니다.",
        "facts": [["가짜 사이트 주의", "8종 모두 무료 · 공식 도메인만"], ["말레이시아 2027", "1월 1일 MyNIISe 2.0 전환"]],
    },
    "orlando-5n7d-disney-universal-epic-guide": {
        "hub": None, "regions": ["etc"], "tags": ["테마파크", "경비"], "stayRegions": [],
        "takeaway": "디즈니 1일권은 날짜·파크별 119~229달러이고, 유니버설 스페셜 3일권 297달러가 에픽 유니버스를 포함한 가장 싼 조합입니다. 공항→디즈니는 Mears Connect 17.60달러, 주차는 35달러입니다.",
        "facts": [["디즈니 1일", "119~229달러 · 날짜별"], ["유니버설 스페셜 3일", "297달러 · 398,658원"]],
    },
    "hangzhou-2n3d-westlake-highspeed-rail-guide": {
        "hub": None, "regions": ["cn"], "tags": ["일정", "가성비"], "stayRegions": [],
        "takeaway": "서호 입장은 무료이고 영은사는 2025년 12월부터 무료지만 7일 전 실명 예약이 필요합니다. 상하이 홍차오→항저우동 고속철은 45분·2등석 48~87위안이고 무비자는 2028-12-31까지입니다.",
        "facts": [["영은사", "무료 · 7일 전 예약"], ["홍차오→항저우동", "45분 · 48~87위안"]],
    },
}

BACK = {
    # 요코하마
    "tokyo-kamakura-enoshima-daytrip": ["yokohama-1n2d-minatomirai-daytrip-guide"],
    "tokyo-3n4d-course-budget": ["yokohama-1n2d-minatomirai-daytrip-guide"],
    "tokyo-subway-ticket": ["yokohama-1n2d-minatomirai-daytrip-guide"],
    "tokyo-subway-pass-vs-suica-guide": ["yokohama-1n2d-minatomirai-daytrip-guide"],
    "japan-ic-card": ["yokohama-1n2d-minatomirai-daytrip-guide"],
    "tokyo-travel-tips-mistake-prevention-guide": ["yokohama-1n2d-minatomirai-daytrip-guide"],
    # 대마도
    "busan-fukuoka-ferry-new-camellia-guide": ["tsushima-1n2d-ferry-hitakatsu-izuhara-guide"],
    "busan-haeundae-gwangalli-2d": ["tsushima-1n2d-ferry-hitakatsu-izuhara-guide"],
    "japan-visit-japan-web-qr-code-entry-guide": ["tsushima-1n2d-ferry-hitakatsu-izuhara-guide",
                                                 "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    "japan-rental-car-etc-guide": ["tsushima-1n2d-ferry-hitakatsu-izuhara-guide"],
    "international-driving-permit-guide": ["tsushima-1n2d-ferry-hitakatsu-izuhara-guide"],
    "visa-free-stay-duration-guide": ["southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
                                      "tsushima-1n2d-ferry-hitakatsu-izuhara-guide"],
    # 입국신고서
    "entry-immigration-guide": ["southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    "bangkok-airport-suvarnabhumi-vs-donmueang-transfer-guide": ["southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    "taiwan-transport-thsr-guide": ["southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    "southeast-asia-injection-guide": ["southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"],
    # 올랜도
    "los-angeles-3n4d-course-budget": ["orlando-5n7d-disney-universal-epic-guide"],
    "san-francisco-3n4d-course-budget": ["orlando-5n7d-disney-universal-epic-guide"],
    "usa-rental-car-insurance-guide": ["orlando-5n7d-disney-universal-epic-guide"],
    "us-esta-application-guide": ["orlando-5n7d-disney-universal-epic-guide"],
    "new-york-4n5d-course-budget": ["orlando-5n7d-disney-universal-epic-guide"],
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": ["orlando-5n7d-disney-universal-epic-guide"],
    # 항저우
    "shanghai-2n3d-3n4d-course": ["hangzhou-2n3d-westlake-highspeed-rail-guide"],
    "china-visa-free-alipay-wechat-pay-guide": ["hangzhou-2n3d-westlake-highspeed-rail-guide"],
    "beijing-3n4d-course": ["hangzhou-2n3d-westlake-highspeed-rail-guide"],
    "chengdu-3n4d-course-guide": ["hangzhou-2n3d-westlake-highspeed-rail-guide"],
    "xian-terracotta-3n4d-guide": ["hangzhou-2n3d-westlake-highspeed-rail-guide"],
    "qingdao-2n3d-course": ["hangzhou-2n3d-westlake-highspeed-rail-guide"],
}

# 도시 허브 최상단 (도쿄=요코하마, 상하이=항저우)
HUB_TOP = {
    "tokyo": "yokohama-1n2d-minatomirai-daytrip-guide",
    "shanghai": "hangzhou-2n3d-westlake-highspeed-rail-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v118pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v118pre")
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
            orig_n = len(rel)
            for dst in dsts:
                if dst in rel:
                    rel.remove(dst)
                rel.insert(0, dst)
            # 기존 길이가 6이면 6을 유지(신규 편이 관련 6편을 유지하도록), 길면 최대 8
            # v117 신규 5편은 verify_v117 이 related 6편을 기대하므로 6으로 유지
            KEEP6 = {"germany-munich-neuschwanstein-romantic-road-guide", "los-angeles-3n4d-course-budget",
                     "tromso-aurora-norway-3n4d-guide", "kenya-masai-mara-safari-6n8d-guide",
                     "san-francisco-3n4d-course-budget"}
            cap = 6 if src in KEEP6 else max(6, min(orig_n, 8))
            if len(rel) > cap:
                del rel[cap:]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v118pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v118pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v118pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v118pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        top = HUB_TOP.get(hub["slug"])
        if top:
            guides = [x for x in (hub.get("guides") or []) if x != top]
            hub["guides"] = [top] + guides
        # 2026-12-01 중국 무비자 30일 연장(2028-12-31까지) 반영
        if hub["slug"] == "shanghai":
            for key in ("metaDesc", "keywords"):
                s = hub.get(key) or ""
                if "2026-12-31까지" in s:
                    hub[key] = s.replace("2026-12-31까지", "2028-12-31까지")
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
