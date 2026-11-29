#!/usr/bin/env python3
"""v73: 신규 가이드 8편 메타데이터 + guide_extra + 기존 가이드 역링크(related) + 숙소 지역 연결.

    python3 tools/apply_v73_guides.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
G = ROOT / "content" / "guides"
TODAY = "2026-11-29"

NEW = [
    {
        "slug": "lisbon-porto-4n5d-course",
        "category": "유럽·장거리",
        "navTitle": "리스본·포르투 4박5일 — 리스보아카드 51유로 vs 개별권",
        "h1": "리스본·포르투, <em>카드와 기차</em>가 예산을 정한다",
        "seoTitle": "리스본·포르투 4박5일 — 카드·기차·2인 예산 | 트립픽",
        "dek": "리스보아카드 48시간 51유로, 리스본–포르투 인터시다데스 28.05유로, 페나 궁전 20유로. 2026년 11월 CP 운임표와 공식 요금으로 2인 4박5일 현장 지출 482,430원을 계산했습니다.",
        "desc": "리스본·포르투 4박5일. 리스보아카드 24/48/72시간 31·51·62유로, CP 알파펜둘라 35.70 vs 인터시다데스 28.05유로, 신트라 열차 2.30유로, 페나 궁전 20유로, 2인 현장 지출 482,430원.",
        "keywords": "리스본 여행, 포르투 4박5일, 리스보아카드 가격, 리스본 포르투 기차, 신트라 당일치기, 페나 궁전 입장료, 포르투 와인 셀러, 리스본 2인 예산",
        "image": "images/v73/lisbon-porto-4n5d-course.jpg",
        "ogImage": "images/og/v73-lisbon-og.jpg",
        "imageAlt": "리스본 알파마의 28번 트램과 좁은 골목",
        "imageCredit": "사진: Wikimedia Commons (Sonse, CC BY 2.0)",
        "tours": ["v73_lisboa_card", "v73_sintra_regaleira", "v73_sintra_cabo"],
        "essentials": ["cp-adapter-nemotab", "cp-waterproof-sinji"],
        "related": ["spain-portugal-9-vs-11", "spain-barcelona-madrid", "europe-train-eurail-vs-point",
                    "paris-4n5d-budget", "hotel-booking-timing-refund-tips"],
        "ctaTitle": "내 날짜로 리스본·포르투 경비를 다시 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 항공·숙소·카드·기차를 같은 기준으로 계산해 3안으로 보여줍니다.",
        "fxNote": "1유로 1,464.13원 · 2026-11-29 기준",
        "faq": [
            ["리스보아카드는 언제 사야 이득인가요?",
             "신트라와 벨렝을 하루씩 쓰고 시내 트램·메트로를 3회 이상 타면 48시간 카드(51유로)가 이득입니다. 신트라를 가지 않고 시내만 걸으면 24시간 카드도 손해입니다."],
            ["리스본에서 포르투는 어떤 기차가 싼가요?",
             "인터시다데스가 28.05유로로 알파펜둘라 35.70유로보다 7.65유로 쌉니다. 3시간 15분으로 20분 더 걸리지만, 미리 사면 프로모로 10.50유로까지 내려갑니다."],
            ["신트라 페나 궁전은 예약해야 하나요?",
             "날짜·시간 지정제라 온라인 예약이 사실상 필수입니다. 09:30 첫 슬롯을 잡으면 10시 이후 인파를 피할 수 있고, 시간에 늦으면 입장이 거절됩니다."],
            ["2인 4박5일 현장 지출은 얼마인가요?",
             "카드 48시간·기차·페나 궁전·셔틀·레루·클레리고스·포트 시음까지 329.50유로로 482,430원입니다. 페나 셔틀을 빼면 447,291원입니다."],
            ["포르투 와인 셀러는 어디가 좋나요?",
             "카렘 20~23유로, 샌드만·페레이라 23유로, 테일러스 25유로입니다. 카렘은 박물관형, 테일러스는 오디오 가이드형이라 취향에 따라 고르면 됩니다."],
        ],
        "extra": {"regions": ["long"], "tags": ["교통패스", "가성비"],
                  "takeaway": "리스본·포르투 4박5일은 리스보아카드 48시간(51유로)으로 신트라·벨렝을 처리하고, 인터시다데스 28.05유로로 포르투를 잇는 구성이 가장 쌉니다. 2인 현장 지출은 482,430원입니다.",
                  "facts": [["카드 48시간", "51유로"], ["기차", "인터시다데스 28.05유로"], ["2인 지출", "482,430원"]]},
    },
    {
        "slug": "munich-neuschwanstein-salzburg-course",
        "category": "유럽·장거리",
        "navTitle": "뮌헨·노이슈반슈타인·잘츠부르크 3박4일 — 바이에른 티켓 44유로",
        "h1": "뮌헨 3박4일, <em>바이에른 티켓</em> 한 장으로 성과 잘츠부르크를",
        "seoTitle": "뮌헨·노이슈반슈타인·잘츠부르크 3박4일 | 트립픽",
        "dek": "바이에른 티켓 2인 44유로, 노이슈반슈타인 21유로+예약 2.50유로, 잘츠부르크 카드 35유로. 2026년 11월 DB·티켓센터 공식 요금으로 2인 3박4일 지출 314,788원을 계산했습니다.",
        "desc": "뮌헨 3박4일. 바이에른 티켓 34·44·74유로(1·2·5인), 노이슈반슈타인 21유로+2.50유로, 셔틀 3.50·5유로, 잘츠부르크 카드 35·38유로, 2인 지출 314,788원.",
        "keywords": "뮌헨 여행, 노이슈반슈타인 입장료, 바이에른 티켓 가격, 잘츠부르크 당일치기, 뮌헨 3박4일, 마리엔브뤼케 셔틀, 호엔잘츠부르크 요금",
        "image": "images/v73/munich-neuschwanstein-salzburg-course.jpg",
        "ogImage": "images/og/v73-neuschwanstein-og.jpg",
        "imageAlt": "마리엔브뤼케에서 본 노이슈반슈타인 성",
        "imageCredit": "사진: Wikimedia Commons (Ximonic, Simo Räsänen, CC BY-SA 3.0)",
        "tours": ["v73_neuschwanstein_linderhof", "v73_neuschwanstein_only", "v73_munich_airport_bus"],
        "essentials": ["cp-neckpillow-rango", "cp-powerbank-spidy"],
        "related": ["switzerland-jungfrau-zermatt-pass", "europe-train-eurail-vs-point",
                    "eastern-europe-prague-vienna-budapest", "paris-4n5d-budget", "europe-ees-etias-guide"],
        "ctaTitle": "내 날짜로 뮌헨·잘츠부르크 경비를 다시 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 항공·숙소·기차 패스를 같은 기준으로 계산해 3안으로 보여줍니다.",
        "fxNote": "1유로 1,464.13원 · 2026-11-29 기준",
        "faq": [
            ["바이에른 티켓으로 잘츠부르크까지 갈 수 있나요?",
             "잘츠부르크 중앙역까지 유효합니다. 다만 잘츠부르크 시내버스는 포함되지 않고, ICE·IC 장거리 열차에는 쓸 수 없어 메리디안 같은 지역열차를 타야 합니다."],
            ["노이슈반슈타인 입장료는 얼마인가요?",
             "성인 21유로에 온라인 예약 수수료 2.50유로가 붙어 23.50유로입니다. 18세 미만은 무료지만 무료권에도 수수료가 붙고, 경로·학생은 20유로입니다."],
            ["성까지 셔틀버스 요금은?",
             "편도 3.50유로, 왕복 5유로입니다. 카드 결제가 안 되고 눈·얼음이 있으면 운행하지 않습니다. 마리엔브뤼케 정류장에서 다리까지 5분, 성 입구까지 내리막 15분입니다."],
            ["잘츠부르크 카드가 이득인가요?",
             "요새 올인클루시브가 19.20유로라 카드 24시간(11~3월 35유로)에 모차르트 생가·대성당을 더하면 이득입니다. 요새만 보면 카드 없이 19.20유로가 낫습니다."],
            ["2인 3박4일 현장 지출은?",
             "바이에른 티켓 2일(88유로), 성 입장 2인(47유로), 셔틀 왕복(10유로), 잘츠부르크 카드 2인(70유로)으로 215유로, 314,788원입니다."],
        ],
        "extra": {"regions": ["long"], "tags": ["교통패스", "시즌·서류"],
                  "takeaway": "바이에른 티켓 2인 44유로로 퓌센과 잘츠부르크를 각각 하루씩 다녀오고, 성 입장은 21유로+2.50유로, 잘츠부르크 카드는 35유로(11~3월)입니다. 2인 지출 314,788원.",
                  "facts": [["바이에른 티켓 2인", "44유로"], ["성 입장", "21+2.50유로"], ["2인 지출", "314,788원"]]},
    },
    {
        "slug": "sapporo-otaru-biei-summer-course",
        "category": "일본",
        "navTitle": "삿포로·오타루·비에이 여름·가을 — 팜도미타 무료, 버스투어 49,000원",
        "h1": "삿포로에서 비에이까지, <em>버스인가 차인가</em>",
        "seoTitle": "삿포로·오타루·비에이 여름가을 코스 | 트립픽",
        "dek": "고속버스 2,700엔, JR 4,230엔, 렌터카 1일 6,400엔, 버스투어 46,400원부터. 라벤더 시즌과 청의호수 주차 500엔까지 2026년 요금으로 2인 지출 181,820원을 계산했습니다.",
        "desc": "삿포로·비에이 여름가을. 고속버스 2,700엔, 렌터카 6,400엔, 팜도미타 무료, 사계채 500엔, 청의호수 주차 500엔, 버스투어 46,400원부터, 2인 181,820원.",
        "keywords": "삿포로 비에이, 후라노 라벤더 시즌, 비에이 버스투어 가격, 청의호수 주차, 팜도미타 입장료, 오타루 당일치기, 삿포로 렌터카",
        "image": "images/v73/sapporo-otaru-biei-summer-course.jpg",
        "ogImage": "images/og/v73-biei-og.jpg",
        "imageAlt": "후라노 팜도미타의 보랏빛 라벤더 밭",
        "imageCredit": "사진: Wikimedia Commons (Douglas Perkins, CC BY 4.0)",
        "toolHub": "sapporo",
        "tours": [],
        "essentials": ["cp-luggagescale-homeplanet", "cp-umbrella-crocodile"],
        "related": ["sapporo-winter", "sapporo-hokkaido-3n4d-winter", "sapporo-biei-winter",
                    "japan-rental-car-etc-guide", "japan-mobile-suica-pasmo-icoca-guide"],
        "ctaTitle": "내 날짜로 삿포로·비에이 경비를 다시 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 항공·숙소·렌터카·투어를 같은 기준으로 계산해 3안으로 보여줍니다.",
        "fxNote": "100엔 837.88원 · 2026-11-29 기준",
        "faq": [
            ["라벤더는 언제가 절정인가요?",
             "팜도미타 기준 6월 말~7월 중순입니다. 7월 5~15일이 가장 안전하고, 8월부터는 밭이 초록으로 돌아가 대신 사계채의 여름꽃이 대신합니다."],
            ["차 없이 비에이를 도는 방법은?",
             "삿포로 출발 버스투어가 가장 간단합니다. 1인 46,400~59,900원이고 07:10 출발해 17:30 스스키노에 하차합니다. 점심은 비에이역 자유식으로 따로 잡아야 합니다."],
            ["청의호수는 무료인가요?",
             "입장은 무료지만 주차비 500엔이 붙습니다. 오전 9시 이전에 도착해야 수면 반사가 잘 보이고 주차 대기도 짧습니다."],
            ["렌터카와 버스 중 어느 쪽이 싼가요?",
             "2인이면 렌터카 1일 6,400엔이 고속버스 2장(5,400엔)보다 1,000엔 비쌉니다. 다만 청의호수·흰수염폭포·팜도미타를 시간에 맞춰 돌 수 있어 실질 이득이 큽니다."],
            ["2인 3박4일 현장 지출은?",
             "고속버스 왕복 10,800엔, 오타루 왕복 3,000엔, 렌터카 6,400엔, 주차 500엔, 사계채 1,000엔으로 21,700엔, 181,820원입니다."],
        ],
        "extra": {"regions": ["jp"], "tags": ["가성비", "숙소"],
                  "takeaway": "비에이는 고속버스 2,700엔 또는 렌터카 6,400엔으로 하루에 돌고, 팜도미타는 무료·사계채는 7~9월 500엔·청의호수 주차는 500엔입니다. 2인 지출 181,820원.",
                  "facts": [["고속버스", "2,700엔"], ["팜도미타", "무료"], ["2인 지출", "181,820원"]]},
    },
    {
        "slug": "goldcoast-brisbane-4n5d-course",
        "category": "유럽·장거리",
        "navTitle": "골드코스트·브리즈번 4박5일 — 교통 50센트, 무비월드 129호주달러",
        "h1": "골드코스트, <em>교통은 50센트</em>지만 파크는 129달러",
        "seoTitle": "골드코스트·브리즈번 4박5일 — 교통·테마파크 | 트립픽",
        "dek": "퀸즐랜드 트랜스링크는 전 노선 50센트, 에어트레인 23.30호주달러, 무비월드 129·론파인 63·커럼빈 70호주달러. 2026년 11월 공식 요금으로 2인 지출 566,400원을 계산했습니다.",
        "desc": "골드코스트 4박5일. 트랜스링크 50센트, 에어트레인 23.30호주달러, 무비월드 129·시월드 99·론파인 63·커럼빈 70호주달러, 7일 패스 199호주달러, 2인 566,400원.",
        "keywords": "골드코스트 여행, 브리즈번 50센트 교통, 무비월드 입장권 가격, 론파인 코알라, 커럼빈 야생동물원, 골드코스트 4박5일, 테마파크 패스",
        "image": "images/v73/goldcoast-brisbane-4n5d-course.jpg",
        "ogImage": "images/og/v73-goldcoast-og.jpg",
        "imageAlt": "골드코스트 서퍼스 파라다이스 해변과 스카이라인",
        "imageCredit": "사진: Wikimedia Commons (Jack Bain, CC BY 4.0)",
        "tours": ["v73_bne_airtrain", "v73_lonepine_cruise", "v73_goldcoast_aquabus"],
        "essentials": ["cp-waterproof-sinji", "cp-umbrella-crocodile"],
        "related": ["sydney-4n5d-course", "melbourne-sydney-6n7d-guide", "oceania-eta-nzeta",
                    "travel-insurance-guide", "usa-rental-car-insurance-guide"],
        "ctaTitle": "내 날짜로 골드코스트 경비를 다시 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 항공·숙소·파크 티켓을 같은 기준으로 계산해 3안으로 보여줍니다.",
        "fxNote": "1호주달러 888.89원 · 2026-11-29 기준",
        "faq": [
            ["골드코스트 교통비는 얼마인가요?",
             "트랜스링크 버스·기차·페리·트램이 모두 1회 50센트입니다. 공항 열차(에어트레인)만 별도로 23.30호주달러부터 받습니다."],
            ["테마파크는 단일권과 패스 중 무엇이 싼가요?",
             "무비월드와 시월드를 각각 사면 228호주달러, 7일 멀티패스가 199호주달러입니다. 두 곳 이상 가면 패스가 이기고, 한 곳만 가면 단일권이 맞습니다."],
            ["론파인과 커럼빈 중 어디가 좋나요?",
             "론파인은 63호주달러로 캥거루 먹이 주기가 무료이고, 커럼빈은 70호주달러로 미니열차와 조류쇼가 있습니다. 둘 다 3~4시간이면 충분합니다."],
            ["공항에서 서퍼스 파라다이스까지?",
             "777번 버스와 트램으로 갈아타면 50센트 한 번으로 1시간 10분입니다. 짐이 많으면 에어트레인(23.30호주달러~)이나 픽업 차량(90~130호주달러)을 씁니다."],
            ["2인 4박5일 현장 지출은?",
             "교통 20호주달러, 에어트레인 93.20, 무비월드 258, 론파인 126, 커럼빈 140으로 637.20호주달러, 566,400원입니다. 7일 패스로 바꾸면 353,778원까지 내려갑니다."],
        ],
        "extra": {"regions": ["long"], "tags": ["가성비", "패키지"],
                  "takeaway": "퀸즐랜드 교통은 50센트 균일 요금이라 이동비가 거의 없고, 테마파크는 7일 멀티패스 199호주달러가 단일권 2장보다 쌉니다. 2인 지출 566,400원.",
                  "facts": [["교통", "1회 50센트"], ["무비월드", "129호주달러"], ["2인 지출", "566,400원"]]},
    },
    {
        "slug": "tokyo-kamakura-enoshima-daytrip",
        "category": "일본",
        "navTitle": "도쿄 근교 가마쿠라·에노시마 당일치기 — 오다큐 프리패스 1,640엔",
        "h1": "가마쿠라·에노시마, <em>프리패스 한 장</em>이면 끝난다",
        "seoTitle": "도쿄 근교 가마쿠라·에노시마 당일치기 | 트립픽",
        "dek": "오다큐 프리패스 1,640엔, 에노덴 1일권 800엔, 대불 300·하세데라 400·시캔들 세트 1,100엔. 2026년 11월 공식 요금으로 2인 하루 지출 66,025원을 계산했습니다.",
        "desc": "가마쿠라·에노시마 당일치기. 오다큐 프리패스 1,640엔, 에노덴 800엔, 대불 300엔, 하세데라 400엔, 시캔들 세트 1,100엔, 이와야 500엔, 2인 66,025원.",
        "keywords": "가마쿠라 당일치기, 에노시마 프리패스, 오다큐 프리패스 가격, 에노덴 1일권, 가마쿠라 대불 입장료, 하세데라 요금, 시캔들 입장료",
        "image": "images/v73/tokyo-kamakura-enoshima-daytrip.jpg",
        "ogImage": "images/og/v73-kamakura-og.jpg",
        "imageAlt": "가마쿠라 고토쿠인 대불",
        "imageCredit": "사진: Wikimedia Commons (Jean-Pierre Dalbéra, CC BY 2.0)",
        "toolHub": "tokyo",
        "tours": ["v73_kamakura_enoden"],
        "essentials": ["cp-neckpillow-rango", "cp-powerbank-spidy"],
        "related": ["tokyo-3n4d-course-budget", "tokyo-subway-ticket", "tokyo-fuji-tour",
                    "tokyo-disney-parks", "osaka-kobe-nara-daytrip-guide"],
        "ctaTitle": "내 날짜로 도쿄 근교 경비를 다시 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 항공·숙소·교통패스를 같은 기준으로 계산해 3안으로 보여줍니다.",
        "fxNote": "100엔 837.88원 · 2026-11-29 기준",
        "faq": [
            ["오다큐 프리패스와 에노덴 1일권을 둘 다 사야 하나요?",
             "아닙니다. 프리패스에 에노덴 전 구간 무제한이 포함돼 있어 1일권(800엔)을 따로 살 필요가 없습니다."],
            ["프리패스가 개별권보다 얼마나 싼가요?",
             "JR 신주쿠–가마쿠라 왕복 1,880엔에 에노덴 1일권 800엔을 더하면 2,680엔입니다. 프리패스는 1,640엔으로 1,040엔 쌉니다."],
            ["가마쿠라 대불과 하세데라 요금은?",
             "고토쿠인 300엔(대불 내부 +50엔), 하세데라 400엔, 엔가쿠지 500엔입니다. 세 곳을 다 돌면 1,200엔이고, 하치만구와 고마치도리는 무료입니다."],
            ["에노시마 시캔들은 얼마인가요?",
             "시캔들 단품 800엔, 에스카 500엔, 이와야 500엔입니다. 에스카+시캔들 세트가 1,100엔, 4개 시설 1day 패스가 1,550엔입니다."],
            ["2인 하루 지출은?",
             "프리패스 3,280엔, 대불 600엔, 하세데라 800엔, 시캔들 세트 2,200엔, 이와야 1,000엔으로 7,880엔, 66,025원입니다(식사 제외)."],
        ],
        "extra": {"regions": ["jp"], "tags": ["교통패스", "가성비"],
                  "takeaway": "신주쿠발 오다큐 프리패스 1,640엔이 신주쿠–후지사와 왕복과 에노덴 무제한을 모두 덮습니다. 대불 300·하세데라 400·시캔들 세트 1,100엔, 2인 66,025원.",
                  "facts": [["프리패스", "1,640엔"], ["에노덴 1일", "800엔"], ["2인 지출", "66,025원"]]},
    },
    {
        "slug": "fukuoka-mojiko-shimonoseki-daytrip",
        "category": "일본",
        "navTitle": "후쿠오카 근교 모지코·시모노세키 당일치기 — 연락선 400엔",
        "h1": "모지코와 시모노세키, <em>배 5분</em>으로 건너는 하루",
        "seoTitle": "후쿠오카 근교 모지코·시모노세키 당일치기 | 트립픽",
        "dek": "하카타–고쿠라 2,110엔, 고쿠라–모지코 340엔, 간몬 연락선 400엔, 도보 터널 무료. 가라토 시장 영업시간과 해향관 2,500엔까지 2인 하루 지출 93,172원을 계산했습니다.",
        "desc": "모지코·시모노세키 당일치기. 소닉 2,110엔, 모지코 340엔, 연락선 400엔, 간몬 터널 무료, 가라토 시장 5:00~15:00, 해향관 2,500엔, 2인 93,172원.",
        "keywords": "모지코 시모노세키, 가라토 시장 영업시간, 간몬 터널 도보, 간몬 연락선 요금, 해향관 입장료, 후쿠오카 당일치기, 모지코 레트로",
        "image": "images/v73/fukuoka-mojiko-shimonoseki-daytrip.jpg",
        "ogImage": "images/og/v73-mojiko-og.jpg",
        "imageAlt": "미모스소가와 공원에서 본 간몬교와 모지코 레트로",
        "imageCredit": "사진: Wikimedia Commons (そらみみ, CC BY-SA 4.0)",
        "toolHub": "fukuoka",
        "tours": ["v73_karato_mojiko", "v73_jr_kyushu_pass", "v73_fuk_airport_bus"],
        "essentials": ["cp-powerbank-spidy", "cp-adapter-nemotab"],
        "related": ["fukuoka-yufuin", "fukuoka-yufuin-3n4d-course", "fukuoka-hakata-tenjin-shopping-guide",
                    "kyushu-rail-pass-yufuin-beppu", "osaka-vs-fukuoka-comparison"],
        "ctaTitle": "내 날짜로 후쿠오카 근교 경비를 다시 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 항공·숙소·교통패스를 같은 기준으로 계산해 3안으로 보여줍니다.",
        "fxNote": "100엔 837.88원 · 2026-11-29 기준",
        "faq": [
            ["모지코에서 시모노세키는 어떻게 건너나요?",
             "간몬 연락선이 400엔·5분으로 가장 짧고, 도보 터널은 무료로 780m·15분입니다. JR로는 모지–시모노세키 230엔·6분입니다."],
            ["가라토 시장은 언제 여나요?",
             "평일·토요일 5:00~15:00, 일요일·공휴일 8:00~15:00이고 수요일은 부정기 휴무입니다. 노점 ‘활기찬 바칸가이’는 금·토 10:00~15:00, 일·공휴일 8:00부터입니다."],
            ["가라토 시장은 언제 가야 하나요?",
             "점심은 12시 전에 잡으세요. 15시에 대부분 가게가 정리하고, 노점은 금·토·일·공휴일에만 열립니다."],
            ["해향관 입장료는?",
             "2025년 8월 리뉴얼 후 성인 2,500엔, 초·중학생 1,200엔입니다. 9:30~17:30 운영이고 2인 5,000엔은 이 일정에서 가장 큰 지출입니다."],
            ["2인 하루 교통비는?",
             "특급 왕복 8,440엔, 모지코 680엔, 연락선 800엔, 버스 520엔, 시모노세키–고쿠라 680엔으로 11,120엔, 93,172원입니다."],
        ],
        "extra": {"regions": ["jp"], "tags": ["맛집", "가성비"],
                  "takeaway": "하카타→고쿠라 2,110엔, 모지코 340엔, 연락선 400엔, 시모노세키 340엔으로 도는 하루 코스입니다. 가라토 시장은 15시에 닫고 수요일은 부정기 휴무, 2인 교통비 93,172원.",
                  "facts": [["연락선", "400엔·5분"], ["가라토 시장", "~15:00"], ["2인 지출", "93,172원"]]},
    },
    {
        "slug": "paris-mont-saint-michel-giverny",
        "category": "유럽·장거리",
        "navTitle": "파리 근교 몽생미셸·지베르니 — TGV+버스 vs 코치투어",
        "h1": "몽생미셸과 지베르니, <em>같은 날은 안 됩니다</em>",
        "seoTitle": "파리 근교 몽생미셸·지베르니 — 교통·요금 | 트립픽",
        "dek": "TGV 파리–렌 10유로부터, 케올리스 버스 왕복 25유로, 수도원 13~16유로, 모네 정원 13유로. 2026년 11월 SNCF·수도원 공식 요금으로 2인 지출 357,247원을 계산했습니다.",
        "desc": "파리 근교 몽생미셸·지베르니. TGV 10유로부터, 케올리스 왕복 25유로, 수도원 13~16유로, 코치투어 89유로, 모네 정원 13유로, 셔틀 10유로, 2인 357,247원.",
        "keywords": "몽생미셸 당일치기, 파리 몽생미셸 기차, 케올리스 버스 요금, 지베르니 모네 정원, 파리 근교 여행, 수도원 입장료, 몽생미셸 코치투어",
        "image": "images/v73/paris-mont-saint-michel-giverny.jpg",
        "ogImage": "images/og/v73-msm-og.jpg",
        "imageAlt": "해질녘 몽생미셸과 바다",
        "imageCredit": "사진: Wikimedia Commons (Giladtop, CC BY-SA 4.0)",
        "toolHub": "paris",
        "tours": ["v73_msm_daytour"],
        "essentials": ["cp-sleepmask-slipfit", "cp-adapter-nemotab"],
        "related": ["paris-4n5d-budget", "paris-metro-navigo-guide", "paris-london-5n7d",
                    "europe-train-eurail-vs-point", "europe-pickpocket-tax-refund-guide"],
        "ctaTitle": "내 날짜로 파리 근교 경비를 다시 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 항공·숙소·근교 교통을 같은 기준으로 계산해 3안으로 보여줍니다.",
        "fxNote": "1유로 1,464.13원 · 2026-11-29 기준",
        "faq": [
            ["몽생미셸을 자력으로 가려면 어떻게 하나요?",
             "몽파르나스에서 TGV로 렌까지 1시간 25분 갔다가, 렌 버스터미널에서 케올리스 아모르 버스로 1시간 15분 더 갑니다. 버스 왕복은 25유로이고 차내 판매는 없습니다."],
            ["수도원 입장료는 얼마인가요?",
             "10~3월 13유로, 4~9월 16유로입니다. 18세 미만은 무료이고, Nomad 기차표를 5일 안에 쓰면 11.50~13유로로 내려갑니다."],
            ["코치 투어가 나은가요?",
             "TGV를 미리 싸게 끊으면 자력이 2인 158유로, 코치 투어가 178유로입니다. 다만 왕복 14시간이라 몽 체류는 4시간 안팎입니다."],
            ["지베르니는 어떻게 가나요?",
             "생라자르에서 베르농지베르니까지 46분~1시간 10분이고 10유로부터입니다. 역에서 셔틀(편도 5유로)로 15~20분, 모네 정원 입장은 13유로입니다."],
            ["두 곳을 하루에 볼 수 있나요?",
             "사실상 불가능합니다. 몽생미셸만 왕복 8~10시간이라, 3박 이상이면 하루씩 나누는 것이 맞습니다."],
        ],
        "extra": {"regions": ["long"], "tags": ["교통패스", "가성비"],
                  "takeaway": "몽생미셸은 TGV(10유로~)+케올리스 버스(왕복 25유로)+수도원(13~16유로)로 2인 231,332원, 지베르니는 열차+셔틀+정원 13유로로 2인 125,915원입니다.",
                  "facts": [["TGV", "10유로부터"], ["수도원", "13~16유로"], ["2인 합계", "357,247원"]]},
    },
    {
        "slug": "international-driving-permit-guide",
        "category": "준비물·경비",
        "navTitle": "국제운전면허증·영문운전면허증 — 9,000원, 유효기간 1년",
        "h1": "국제운전면허증, <em>9,000원이지만</em> 안 통하는 나라가 있다",
        "seoTitle": "국제운전면허증·영문운전면허증 발급 총정리 | 트립픽",
        "dek": "발급 9,000원·유효기간 1년·제네바 협약 서식. 영문면허와 인정 국가가 다르고, 발리에서는 한국 국제면허가 통하지 않습니다. 2026년 공단·도로교통법 기준으로 정리했습니다.",
        "desc": "국제운전면허증 발급 9,000원·유효기간 1년·준비물 3종. 영문운전면허증 10,000~15,000원, 인정 67개국 107개 지역, 발리 미인정, 베트남·대만 협정 인정.",
        "keywords": "국제운전면허증 발급, 국제면허 수수료 9000원, 영문운전면허증 차이, 국제면허 유효기간, 해외 렌터카 서류, 발리 운전면허, 베트남 국제면허",
        "image": "images/v73/international-driving-permit-guide.jpg",
        "ogImage": "images/og/v73-idp-og.jpg",
        "imageAlt": "대한민국 국제운전면허증 표지",
        "imageCredit": "사진: Wikimedia Commons (IRTC1015 스캔, Public domain)",
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-adapter-nemotab"],
        "related": ["japan-rental-car-etc-guide", "usa-rental-car-insurance-guide",
                    "southeast-asia-rental-car-license-guide", "travel-adapter-voltage-world-guide",
                    "passport-application-guide"],
        "ctaTitle": "해외 렌터카 경비를 미리 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 항공·숙소·렌터카·보험을 같은 기준으로 계산해 3안으로 보여줍니다.",
        "fxNote": "2026-11-29 기준 · 도로교통법 시행규칙 별표 36",
        "faq": [
            ["국제운전면허증 수수료와 유효기간은?",
             "9,000원이고 유효기간은 발급일로부터 1년입니다. 출국일이 아니라 발급일부터 세므로, 너무 일찍 받으면 여행 중에 만료될 수 있습니다."],
            ["국제면허와 영문면허 중 무엇을 받아야 하나요?",
             "일본·태국·프랑스는 국제면허 목록에만, 스위스는 영문면허 목록에만 있습니다. 방문국이 어느 목록에 있는지 공단 안내로 확인하고 고르세요."],
            ["발리에서 한국 국제면허로 운전할 수 있나요?",
             "할 수 없습니다. 주인도네시아 대사관 발리 분관이 ‘발리는 국제 운전면허로 운전할 수 없음’을 안내하고 있어, 현지 면허를 따로 취득해야 합니다."],
            ["현지에서 무엇을 들고 다녀야 하나요?",
             "국제면허증·한국 운전면허증·여권 세 가지입니다. 하나라도 없으면 무면허로 처벌될 수 있고, 이름 철자가 여권과 다르면 면허 효력이 인정되지 않습니다."],
            ["온라인으로도 발급되나요?",
             "공단 안전운전 통합민원에서 신청할 수 있지만 하루 450~500건으로 제한되고 처리에 14일가량 걸리며 등기우편료가 따로 붙습니다. 출국이 임박하면 시험장·공항 센터가 안전합니다."],
        ],
        "extra": {"regions": ["etc"], "tags": ["시즌·서류"],
                  "takeaway": "국제운전면허증은 9,000원·유효기간 1년·제네바 협약 서식입니다. 영문면허(67개국 107개 지역)와 인정 국가가 다르고, 발리는 미인정, 베트남·대만은 협정으로 인정합니다.",
                  "facts": [["수수료", "9,000원"], ["유효기간", "1년"], ["지참", "IDP+면허+여권"]]},
    },
]

# 신규 가이드 → 기존 가이드 역링크(related 양방향 + 본문 문장)
BACK = {
    "lisbon-porto-4n5d-course": ["spain-portugal-9-vs-11", "spain-barcelona-madrid", "europe-train-eurail-vs-point"],
    "munich-neuschwanstein-salzburg-course": ["switzerland-jungfrau-zermatt-pass", "eastern-europe-prague-vienna-budapest"],
    "sapporo-otaru-biei-summer-course": ["sapporo-winter", "sapporo-hokkaido-3n4d-winter", "sapporo-biei-winter"],
    "goldcoast-brisbane-4n5d-course": ["sydney-4n5d-course", "melbourne-sydney-6n7d-guide", "oceania-eta-nzeta"],
    "tokyo-kamakura-enoshima-daytrip": ["tokyo-3n4d-course-budget", "tokyo-subway-ticket", "tokyo-fuji-tour"],
    "fukuoka-mojiko-shimonoseki-daytrip": ["fukuoka-yufuin", "fukuoka-yufuin-3n4d-course"],
    "paris-mont-saint-michel-giverny": ["paris-4n5d-budget", "paris-metro-navigo-guide", "paris-london-5n7d"],
    "international-driving-permit-guide": ["japan-rental-car-etc-guide", "usa-rental-car-insurance-guide",
                                           "southeast-asia-rental-car-license-guide"],
}
LABEL = {
    "lisbon-porto-4n5d-course": "리스본·포르투 4박5일",
    "munich-neuschwanstein-salzburg-course": "뮌헨·노이슈반슈타인·잘츠부르크 3박4일",
    "sapporo-otaru-biei-summer-course": "삿포로·오타루·비에이 여름 코스",
    "goldcoast-brisbane-4n5d-course": "골드코스트·브리즈번 4박5일",
    "tokyo-kamakura-enoshima-daytrip": "가마쿠라·에노시마 당일치기",
    "fukuoka-mojiko-shimonoseki-daytrip": "모지코·시모노세키 당일치기",
    "paris-mont-saint-michel-giverny": "몽생미셸·지베르니 근교",
    "international-driving-permit-guide": "국제운전면허증 발급 정리",
}


def main() -> int:
    gp = D / "guides.json"
    doc = json.loads(gp.read_text(encoding="utf-8"))
    have = {g["slug"] for g in doc["guides"]}
    for g in NEW:
        if g["slug"] in have:
            continue
        row = {k: v for k, v in g.items() if k not in ("extra",)}
        row["published"] = TODAY
        row["updated"] = TODAY
        row["read"] = 12
        doc["guides"].append(row)
    # 기존 가이드 related 에 신규 slug 추가
    by = {g["slug"]: g for g in doc["guides"]}
    for new_slug, olds in BACK.items():
        for old in olds:
            if old in by:
                rel = by[old].setdefault("related", [])
                if new_slug not in rel:
                    rel.append(new_slug)
    gp.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = D / "guide_extra.json"
    ex = json.loads(ep.read_text(encoding="utf-8"))
    for g in NEW:
        e = dict(g["extra"])
        ex["guides"][g["slug"]] = {"hub": "", "regions": e["regions"], "tags": e["tags"],
                                   "stayRegions": [], "takeaway": e["takeaway"], "facts": e["facts"]}
    # 숙소 지역 연결(교토·두바이)
    if "kyoto-2n3d-course-budget" in ex["guides"]:
        ex["guides"]["kyoto-2n3d-course-budget"]["stayRegions"] = ["kyoto"]
    if "dubai-stopover-3n4d-guide" in ex["guides"]:
        ex["guides"]["dubai-stopover-3n4d-guide"]["stayRegions"] = ["dubai"]
    ep.write_text(json.dumps(ex, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 기존 가이드 본문에 역링크 문장 추가(<!-- @FAQ --> 앞)
    for new_slug, olds in BACK.items():
        for old in olds:
            p = G / f"{old}.html"
            if not p.exists():
                continue
            body = p.read_text(encoding="utf-8")
            if f"{new_slug}.html" in body:
                continue
            add = f'<p><a href="{new_slug}.html">{LABEL[new_slug]}</a>도 같은 기준으로 계산해 정리했습니다.</p>\n\n'
            if "<!-- @FAQ -->" in body:
                body = body.replace("<!-- @FAQ -->", add + "<!-- @FAQ -->", 1)
            else:
                body = body + "\n" + add
            p.write_text(body, encoding="utf-8")
    print(f"[v73] guides {len(doc['guides'])} · extra {len(ex['guides'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
