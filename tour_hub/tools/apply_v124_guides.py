#!/usr/bin/env python3
"""v124: 신규 가이드 5편(504→509)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v124_guides.py

주제 선정 근거(기존 504편 전수 대조 — 전용 글 0건):
  · 이탈리아 나폴리·아말피·포지타노·카프리 4박5일 — 전용 글 0건(로마 가이드에서 언급만)
  · 스페인 테네리페 5박7일 — 전용 글 0건(카나리아 제도 언급만)
  · 중국 구이린·양숴·룽지 4박5일 — 전용 글 0건
  · 캐나다 토론토·나이아가라 4박5일 — 전용 글 0건(밴쿠버·퀘벡·밴프 글에서 언급만)
  · 모리셔스 5박7일 — 전용 글 0건
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-23"

NEW = [
    {
        "slug": "naples-amalfi-positano-capri-4n5d-guide",
        "category": "유럽·장거리",
        "navTitle": "이탈리아 나폴리·아말피·카프리 4박5일 — 폼페이 €20·Alibus €5",
        "h1": "이탈리아 나폴리·아말피·카프리 4박5일, <em>폼페이</em>와 카프리 섬",
        "seoTitle": "나폴리·아말피·카프리 4박5일 — 폼페이 €20·페리 €17.40 | 트립픽",
        "dek": "나폴리 2박 + 소렌토 2박으로 폼페이·베수비오, 아말피 해안 버스, 카프리 섬을 4박5일에 묶는 코스입니다. 2026-12-23 공식 요금 기준으로 교통·입장료·2인 경비를 계산했습니다.",
        "desc": "이탈리아 나폴리·아말피·카프리 4박5일 정리. 쉥겐 90일, Alibus €5, 폼페이 €20~25·베수비오 €11.68, SITA €2.50, 카프리 페리 €17.40·입도세 €2.50, 2인 경비 387만 원까지 계산했습니다.",
        "keywords": "나폴리 여행, 아말피 해안 여행, 포지타노, 카프리 여행, 나폴리 4박5일, 폼페이 입장료, 폼페이 Express, 베수비오 분화구 예약, Circumvesuviana 요금, 소렌토 여행, SITA 버스 요금, 카프리 페리, 청색 동굴, 몬테 솔라로, 나폴리 경비",
        "image": "images/v124/naples-amalfi-positano-capri-4n5d-guide.jpg",
        "ogImage": "images/og/v124-naples-og.jpg",
        "imageAlt": "포지타노 해안 절벽 마을의 알록달록한 집들",
        "imageCredit": "사진: Diego Delso / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "italy-rome-florence-venice", "rome-vatican-colosseum-booking-guide",
            "italy-travel-tips-zlt-pickpocket-guide", "rome-south-italy-daytrip-guide",
            "europe-ees-etias-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "나폴리·소렌토 항공·숙소",
        "ctaText": "인천→나폴리는 직항이 없어 이스탄불·암스테르담·파리에서 갈아탑니다. 날짜를 정한 뒤 항공과 나폴리·소렌토 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-23 확인 · EU 집행위·이탈리아 관광청·UnicoCampania·폼페이 고고학공원·베수비오 국립공원·Caremar·NLG·SITA·KAYAK · 1유로 = 1,432.66원",
        "faq": [
            ["나폴리·아말피 여행은 비자가 필요한가요?",
             "한국 일반여권은 쉥겐 90/180일 무비자입니다. 2026년 4월 10일부터 EES가 전면 시행 중이라 첫 입국 때 지문 4개와 얼굴 사진을 등록합니다. ETIAS는 2026년 12월 현재 아직 운영 전이고 신청을 받지 않습니다."],
            ["공항에서 나폴리 시내·소렌토로 어떻게 가나요?",
             "Alibus가 남부 공항(NAP)에서 Piazza Garibaldi(15분)와 몰로베베렐로(35분)까지 운행하며 1회 €5입니다. 소렌토까지는 공항 버스(Curreri)가 1시간 30분, 택시 고정요금은 €125입니다."],
            ["폼페이 입장료와 예약은?",
             "2026년 기준 Pompeii Express €20, Plus(비밀의 빌라·디오메데스 빌라·빌라 레지나 셔틀 포함) €25, Plus 3일 €30입니다. 실명제이고 일일 20,000명 상한이라 공식 vivaticket에서 미리 예약하고 여권을 지참하세요."],
            ["베수비오 화산은 어떻게 오르나요?",
             "분화구 입장 €10에 온라인 예매 수수료를 더해 €11.68이고, 현장 매표소는 없습니다. vesuviopark.vivaticket.it에서 30일 전부터 10분 단위로 50명씩 판매하며, 이름·여권 확인이 있고 악천후 시 닫힙니다."],
            ["겨울에 아말피 해안과 카프리는 갈 수 있나요?",
             "SITA 버스는 연중 운행하며 포지타노·아말피 구간 €2.50, 하루권 €10입니다. 다만 11월 16일부터 SS163 Tordigliano 낙석으로 5070번이 아제롤라 우회로 운행하고, NLG 나폴리→아말피·포지타노는 11~3월 주말만 운항합니다. 카프리 청색 동굴은 09:00~14:00만 엽니다."],
        ],
    },
    {
        "slug": "tenerife-costa-adeje-teide-5n7d-guide",
        "category": "유럽·장거리",
        "navTitle": "스페인 테네리페 5박7일 — 테이데 케이블카 €43·12월 22℃",
        "h1": "스페인 테네리페 5박7일, <em>테이데</em>와 코스타 아데헤",
        "seoTitle": "테네리페 5박7일 — 테이데 케이블카 €43·시암파크 €44 | 트립픽",
        "dek": "12월에도 낮 22℃·바다 20.9℃인 카나리아의 테네리페. 남부 코스타 아데헤 4박과 북부 1박으로 테이데 화산·시암 파크·로로 파르케·고래 관찰을 5박7일에 담습니다.",
        "desc": "스페인 테네리페 5박7일 정리. 쉥겐 90일, TITSA 40번 €3.70, 테이데 케이블카 €43·정상 허가 €15, 시암·로로 파르케 €44(트윈 €78), 12월 22.8℃, 2인 경비 527만 원까지 계산했습니다.",
        "keywords": "테네리페 여행, 테네리페 5박7일, 카나리아 제도 겨울 여행, 코스타 아데헤, 테이데 국립공원, 테이데 케이블카, 테이데 정상 허가, 시암 파크, 로로 파르케, 고래 관찰, TITSA 40번, Ten+ 카드, 테네리페 경비",
        "image": "images/v124/tenerife-costa-adeje-teide-5n7d-guide.jpg",
        "ogImage": "images/og/v124-tenerife-og.jpg",
        "imageAlt": "테이데 화산과 테이데 국립공원의 카냐다스 풍경",
        "imageCredit": "사진: Kawon Kez Sel / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "spain-barcelona-madrid", "spain-andalusia-seville-granada",
            "barcelona-gaudi-montserrat-3n4d-guide", "europe-ees-etias-guide",
            "travel-insurance-guide", "travel-card-fees-comparison",
        ],
        "ctaTitle": "테네리페 항공·숙소",
        "ctaText": "인천→테네리페 남부(TFS)는 직항이 없어 취리히·뮌헨·로마·마드리드에서 갈아탑니다. 날짜를 정한 뒤 항공과 코스타 아데헤·푸에르토 데 라 크루스 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-23 확인 · EU 집행위·스페인 관광청·Volcano Teide·Tenerife ON·TITSA·시암 파크·로로 파르케·AEMET·KAYAK · 1유로 = 1,432.66원",
        "faq": [
            ["테네리페는 무비자로 갈 수 있나요?",
             "스페인(쉥겐) 90/180일 무비자이고, 2026-04-10부터 EES가 전면 시행 중입니다. ETIAS는 2026년 12월 현재 아직 운영 전입니다. 여권은 출국일 기준 3개월 이상, 10년 이내 발급이어야 합니다."],
            ["공항에서 코스타 아데헤까지 어떻게 가나요?",
             "남부 공항(TFS)에서 TITSA 40번 버스가 코스타 아데헤까지 40분, 요금 €3.70입니다. Ten+ 카드로 내면 €2.90이고, 야간에는 711번이 22:25~04:50 안팎으로 운행합니다. 111번은 터미널에 들어오지 않습니다."],
            ["테이데 케이블카와 정상 등반은 어떻게 예약하나요?",
             "케이블카는 비거주 성인 왕복 €43(3~13세 €21.50)으로 온라인 시간 지정제입니다. 3,718m 정상은 별도로 Tenerife ON에서 텔레스포로 브라보 허가(비거주 성인 €15)를 받아야 하며 매주 월요일 07:00에 28일 앞까지 50명씩 열립니다."],
            ["시암 파크와 로로 파르케를 둘 다 가려면?",
             "시암 파크는 남부, 로로 파르케는 북부라 하루에 둘 다는 어렵습니다. 각각 성인 €44이지만 트윈 티켓은 €78로 €10 싸고 첫 방문 후 15일 안에 쓰면 됩니다. 12월 시암 파크는 10:00~17:00, 로로 파르케는 09:30~17:30입니다."],
            ["12월 테네리페 날씨와 옷차림은?",
             "남부 공항 기준 낮 22.8℃·밤 16.5℃, 바다 20.9℃, 비 오는 날 3.5일입니다. 북부는 낮 17~21℃로 구름과 비가 더 많습니다. 테이데 정상부는 해변보다 20℃ 가까이 낮고 바람이 강해 방풍 재킷·긴 바지·장갑이 필요합니다."],
        ],
    },
    {
        "slug": "guilin-yangshuo-longji-3n4d-guide",
        "category": "중국",
        "navTitle": "중국 구이린·양숴·룽지 4박5일 — 리강 유람선 215위안·룽지 80위안",
        "h1": "중국 구이린·양숴·룽지 4박5일, <em>리강</em> 유람선과 다랑논",
        "seoTitle": "구이린·양숴·룽지 4박5일 — 리강 215위안·무비자 30일 | 트립픽",
        "dek": "한국 여권은 2028년 12월 31일까지 30일 무비자입니다. 구이린 1박 + 양숴 2박 + 룽지 다랑논 1박으로 리강 유람선·위룽강 뗏목·인상 류싼제를 4박5일에 담습니다.",
        "desc": "중국 구이린·양숴·룽지 4박5일 정리. 2028-12-31까지 무비자 30일, 리강 3성 유람선 215위안, 위룽강 뗏목 320위안, 룽지 80위안·케이블카 100위안, 은자암 65위안, 2인 경비 200만 원까지 계산했습니다.",
        "keywords": "구이린 여행, 양숴 여행, 룽지 다랑논, 구이린 4박5일, 중국 무비자 2028, 리강 유람선, 리강 3성 215위안, 위룽강 뗏목, 인상 류싼제, 은자암, 상공산, 싱핑, 구이린 공항버스, 양숴 고속열차, 구이린 경비",
        "image": "images/v124/guilin-yangshuo-longji-3n4d-guide.jpg",
        "ogImage": "images/og/v124-guilin-og.jpg",
        "imageAlt": "양숴 리강과 카르스트 봉우리를 달리는 유람선",
        "imageCredit": "사진: Luka Peternel / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "xiamen-gulangyu-2n3d-guide", "hangzhou-2n3d-westlake-highspeed-rail-guide",
            "china-visa-free-alipay-wechat-pay-guide", "beijing-3n4d-course",
            "chengdu-3n4d-course-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "구이린 항공·숙소",
        "ctaText": "인천→구이린은 시즌별 직항과 산둥항공 경유가 있습니다. 날짜를 정한 뒤 항공과 구이린·양숴 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-23 확인 · 주한 중국대사관·중국철도 12306·리강 풍경구·위룽강·룽지 다랑논·인상 류싼제·KAYAK·Trip.com · 1위안 = 198.93원",
        "faq": [
            ["중국은 지금도 무비자인가요?",
             "네. 중국 외교부는 2026년 12월 1일 한국을 포함한 49개국에 대한 일방 무비자를 2028년 12월 31일까지 연장했습니다. 관광 목적이면 최장 30일 무비자이고, 귀국 항공권과 숙소 정보를 준비하세요."],
            ["리강 유람선은 어떻게 예약하나요?",
             "3성 모판산→양숴 215위안(입장 54+선박 161), 4성 주장→양숴 360위안(뷔페 중식 포함)입니다. 실명제이고 여권으로 공식 위챗 미니프로그램에서 최소 하루 전에 예약하며, 출항 40분 전 선착장에서 종이 티켓을 받습니다."],
            ["위룽강 뗏목은 얼마고 언제 예약하나요?",
             "진룽교→주셴 2인 뗏목 320위안(90분), 수이어디→궁눙교 200위안(50분)입니다. 다음 날 표가 매일 20:00에 공식 위챗 미니프로그램에서 열리며 인기 선착장은 곧 마감됩니다. 1m 미만·70세 이상·임산부는 탑승이 제한됩니다."],
            ["구이린에서 양숴·룽지로 어떻게 가나요?",
             "구이린북역→양숴 고속열차가 26~34위안에 22~25분이지만 양숴역에서 서가까지 셔틀 20위안이 더 듭니다. 직행버스는 구이린 남버스터미널에서 25위안·1시간 30분으로 시내까지 들어갑니다. 룽지는 구이린 북쪽 2~2.5시간이라 전세차가 편합니다."],
            ["12월에 구이린·룽지는 어떤가요?",
             "낮 14.9℃·밤 8.0℃로 건조하지만 리강 수위가 낮아 유람선 구간이 줄거나 운항이 중단될 수 있습니다. 룽지 논은 비어 갈색이고 케이블카가 얼음으로 멈출 수 있어, 9~10월 황금 논을 기대한다면 시기를 바꾸세요."],
        ],
    },
    {
        "slug": "toronto-niagara-falls-4n5d-guide",
        "category": "미주",
        "navTitle": "캐나다 토론토·나이아가라 4박5일 — CN 타워 CA$47·GO 2일 CA$40",
        "h1": "캐나다 토론토·나이아가라 4박5일, <em>CN 타워</em>와 겨울 빛 축제",
        "seoTitle": "토론토·나이아가라 4박5일 — eTA CA$7·CN 타워 CA$47 | 트립픽",
        "dek": "인천~토론토 매일 직항 13시간. 토론토 3박 + 나이아가라 1박으로 CN 타워·리플리 수족관·ROM과 폭포 겨울 빛 축제·불꽃놀이를 4박5일에 담습니다.",
        "desc": "캐나다 토론토·나이아가라 4박5일 정리. eTA CA$7, UP Express CA$9.25, CN 타워 CA$47·CityPASS CA$134.96, GO+WEGO 2일 CA$40, Wonder Pass CA$70, 2인 경비 609만 원까지 계산했습니다.",
        "keywords": "토론토 여행, 나이아가라 폭포, 토론토 4박5일, 캐나다 eTA, UP Express 요금, CN 타워 입장료, Toronto CityPASS, 리플리 수족관, ROM, AGO, GO Transit 나이아가라, WEGO, Winter Festival of Lights, Wonder Pass, 토론토 경비",
        "image": "images/v124/toronto-niagara-falls-4n5d-guide.jpg",
        "ogImage": "images/og/v124-toronto-og.jpg",
        "imageAlt": "토론토 스카이라인과 CN 타워",
        "imageCredit": "사진: Jchmrt / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "new-york-4n5d-course-budget", "quebec-montreal-old-quebec-4n5d-guide",
            "vancouver-victoria-4n5d-course-guide", "canada-eta-application-guide",
            "canada-banff-rockies-course", "us-esta-application-guide",
        ],
        "ctaTitle": "토론토·나이아가라 항공·숙소",
        "ctaText": "인천→토론토는 대한항공·에어캐나다 직항이 매일 있습니다. 날짜를 정한 뒤 항공과 토론토 다운타운·나이아가라 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-23 확인 · 캐나다 IRCC·UP Express·TTC·GO Transit·WEGO·Niagara Parks·CN Tower·Toronto CityPASS·Environment Canada·KAYAK · 1캐나다달러 = 931.97원",
        "faq": [
            ["캐나다 eTA는 얼마고 어떻게 신청하나요?",
             "비행기로 캐나다에 입국하는 한국 여권 소지자는 eTA가 필수이고 수수료는 CA$7입니다. 공식 사이트 canada.ca에서 온라인 신청하며 최대 5년 또는 여권 만료일까지 유효합니다. 대행 사이트는 수수료를 크게 붙이니 주의하세요."],
            ["피어슨 공항에서 토론토 시내까지 어떻게 가나요?",
             "UP Express가 피어슨 공항과 유니언역을 28분(15분 간격)에 잇습니다. 컨택트리스·PRESTO 카드로 태그하면 CA$9.25, 매표기 구매는 CA$12.35이고 12세 이하 무료입니다. TTC는 별도 요금입니다."],
            ["CN 타워와 CityPASS 중 무엇이 이득인가요?",
             "CN 타워 단독은 성인 CA$47+HST입니다. Toronto CityPASS는 CA$134.96+HST로 CN 타워·리플리 수족관과 선택 3곳(ROM·AGO·카사 로마·동물원·시티크루즈)을 포함합니다. 4곳 이상 보면 이득이고, 3곳만 보면 개별권이 쌀 수 있습니다."],
            ["나이아가라 폭포는 차 없이 갈 수 있나요?",
             "네. 유니언역에서 GO 열차로 나이아가라 폴스역까지 2시간 30분~3시간이고, GO+WEGO 2일 패키지는 평일 CA$40·주말 CA$35로 왕복 열차·WEGO 2일·인클라인 레일이 포함됩니다. 주말에는 직통 열차가 있습니다."],
            ["겨울 나이아가라에서 놓치면 아쉬운 것은?",
             "2026년 11월 14일~2027년 1월 10일 무료 겨울 빛 축제(17:00~24:00)와 12월 18일~1월 2일 매일 20:00 불꽃놀이입니다. Wonder Pass CA$70(+HST)로 Journey Behind the Falls·발전소 터널·나비 보호센터·테이크스 플라이트를 묶어 볼 수 있습니다."],
        ],
    },
    {
        "slug": "mauritius-port-louis-le-morne-5n7d-guide",
        "category": "일정·경비",
        "navTitle": "모리셔스 5박7일 — 무비자 90일·샴아렐 800루피·르몬 해변",
        "h1": "모리셔스 5박7일, <em>르몬 브라방</em>과 샴아렐·일레오세르프",
        "seoTitle": "모리셔스 5박7일 — 무비자 90일·샴아렐 800루피·경비 | 트립픽",
        "dek": "한국 일반여권 무비자 90일의 인도양 휴양지. 서부 필리크앙플락 3박 + 동부 2박으로 샴아렐 칠색대지·카젤라·르몬 브라방·일레오세르프·블루베이를 5박7일에 담습니다.",
        "desc": "모리셔스 5박7일 정리. 무비자 90일, 공항 택시 2,500~3,500루피, 샴아렐 800루피, 카젤라 1,600루피, 일레오세르프 1,350~1,950루피, 12월 30℃, 2인 경비 547만 원까지 계산했습니다.",
        "keywords": "모리셔스 여행, 모리셔스 5박7일, 모리셔스 무비자, 르몬 브라방, 샴아렐 칠색대지, 일레오세르프, 일레오세르프 가는법, 블루베이 스노클링, 카젤라 사파리, 포트루이스, 아프라바시 가트, 팜플무스 식물원, 모리셔스 환율, 모리셔스 경비",
        "image": "images/v124/mauritius-port-louis-le-morne-5n7d-guide.jpg",
        "ogImage": "images/og/v124-mauritius-og.jpg",
        "imageAlt": "르몬 브라방 산을 배경으로 한 모리셔스 르몬 해변",
        "imageCredit": "사진: \"dronepicr\" / Wikimedia Commons, CC BY 2.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "seychelles-mahe-praslin-ladigue-5n7d-guide", "maldives-resort-transfer-budget",
            "honeymoon-destinations-budget-guide", "cape-town-south-africa-5n7d-table-mountain-guide",
            "tanzania-serengeti-ngorongoro-6n8d-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "모리셔스 항공·숙소",
        "ctaText": "인천→모리셔스는 직항이 없어 쿠알라룸푸르·뉴델리·두바이·아디스아바바에서 갈아탑니다. 날짜를 정한 뒤 항공과 필리크앙플락·벨마르 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-23 확인 · 외교부 해외안전여행·모리셔스 관광청·공항 공식 택시·NLTA·Metro Express·Geopark·Casela·Blue Penny Museum·KAYAK · 1루피 = 28.07원 · 1유로 = 1,432.66원",
        "faq": [
            ["모리셔스는 무비자인가요?",
             "한국 일반여권은 상호주의 무비자로 90일까지 체류할 수 있고 별도 eTA는 없습니다. 귀국 항공권과 숙소 예약, 체류 자금을 요구할 수 있으니 준비하세요. 2026-12-22 외교부 해외안전여행 여행경보 목록에는 해당하지 않습니다."],
            ["공항에서 해변까지 택시가 얼마인가요?",
             "공식 택시는 차량당 편도로 필리크앙플락 Rs 3,000, 포트루이스 Rs 2,500, 그랑바이·벨마르·르몬 Rs 3,500입니다. 23:00~05:00은 10~20% 할증, 카드 결제는 10% 추가됩니다."],
            ["대중교통만으로 해변과 공항을 오갈 수 있나요?",
             "어렵습니다. 공항버스 198번은 터미널에 들어오지 않아 A10 도로변까지 약 1.27km를 걸어야 하고, 그랑바이·필리크앙플락·르몬으로 직행 버스가 없습니다. Metro Express는 공항과 해변을 연결하지 않습니다."],
            ["르몬 브라방은 지금도 오를 수 있나요?",
             "2026년 10월 3일부터 2구간(정상 십자가 방향)이 낙석 위험으로 폐쇄됐고, 1구간(전망대, 편도 2.5km·470m)만 무료로 개방합니다. 입구는 07:00~16:00이고 14:30까지 출발해야 합니다."],
            ["12월 모리셔스 날씨는 어떤가요?",
             "여름·우기 시작으로 낮 30~31℃, 바다 27℃입니다. 서부는 12월 비 오는 날 7일·115.6mm로 동부(13일·202mm)보다 덜 습합니다. 사이클론 시즌(11~5월)이라 환불 가능한 숙소와 여행자보험을 준비하세요."],
        ],
    },
]

EXTRA = {
    "naples-amalfi-positano-capri-4n5d-guide": {
        "hub": None, "regions": ["long"], "tags": ["고대유적", "일정"], "stayRegions": [],
        "takeaway": "이탈리아 남부는 쉥겐 90일 무비자이고, 공항 Alibus €5, 폼페이 €20~25, 베수비오 €11.68, 소렌토→포지타노 SITA €2.50, 카프리 페리 €17.40+입도세 €2.50이 기준입니다.",
        "facts": [["폼페이 Plus", "€25 · 35,817원"], ["Alibus", "€5 · 15~35분"]],
    },
    "tenerife-costa-adeje-teide-5n7d-guide": {
        "hub": None, "regions": ["long"], "tags": ["해변", "자연"], "stayRegions": [],
        "takeaway": "테네리페는 쉥겐 90일 무비자이고, 남부 공항 40번 버스 €3.70(Ten+ €2.90), 테이데 케이블카 왕복 €43·정상 허가 €15, 시암·로로 파르케 €44(트윈 €78)가 기준입니다.",
        "facts": [["테이데 케이블카", "€43 · 61,604원"], ["시암+로로 트윈", "€78 · 111,747원"]],
    },
    "guilin-yangshuo-longji-3n4d-guide": {
        "hub": None, "regions": ["cn"], "tags": ["자연", "일정"], "stayRegions": [],
        "takeaway": "중국은 2028-12-31까지 30일 무비자이고, 리강 3성 유람선 215위안·4성 360위안, 위룽강 뗏목 200~320위안, 룽지 입장 80위안·케이블카 100위안이 기준입니다.",
        "facts": [["리강 3성", "215위안 · 42,769원"], ["룽지 입장", "80위안 · 15,914원"]],
    },
    "toronto-niagara-falls-4n5d-guide": {
        "hub": None, "regions": ["long"], "tags": ["일정", "도시"], "stayRegions": [],
        "takeaway": "캐나다 입국은 eTA CA$7이 필요하고, UP Express CA$9.25, CN 타워 CA$47, Toronto CityPASS CA$134.96+HST, GO+WEGO 2일 CA$40, Wonder Pass CA$70+HST가 기준입니다.",
        "facts": [["CN 타워", "CA$47 · 43,802원"], ["GO+WEGO 2일", "CA$40 · 37,279원"]],
    },
    "mauritius-port-louis-le-morne-5n7d-guide": {
        "hub": None, "regions": ["long"], "tags": ["휴양", "해변"], "stayRegions": [],
        "takeaway": "모리셔스는 무비자 90일이고, 공항 택시 2,500~3,500루피, 샴아렐 800루피, 카젤라 1,600루피, 일레오세르프 패키지 1,350~1,950루피, 르몬 2구간은 폐쇄 중입니다.",
        "facts": [["샴아렐 칠색대지", "Rs 800 · 22,452원"], ["일레오세르프", "Rs 1,350~1,950"]],
    },
}

NA = "naples-amalfi-positano-capri-4n5d-guide"
TE = "tenerife-costa-adeje-teide-5n7d-guide"
GU = "guilin-yangshuo-longji-3n4d-guide"
TO = "toronto-niagara-falls-4n5d-guide"
MA = "mauritius-port-louis-le-morne-5n7d-guide"

BACK = {
    "italy-rome-florence-venice": [NA],
    "rome-vatican-colosseum-booking-guide": [NA],
    "italy-travel-tips-zlt-pickpocket-guide": [NA],
    "rome-south-italy-daytrip-guide": [NA],
    "europe-ees-etias-guide": [NA, TE],
    "travel-insurance-guide": [NA, TE, GU, TO, MA],
    "spain-barcelona-madrid": [TE],
    "spain-andalusia-seville-granada": [TE],
    "barcelona-gaudi-montserrat-3n4d-guide": [TE],
    "travel-card-fees-comparison": [TE, TO, MA],
    "xiamen-gulangyu-2n3d-guide": [GU],
    "hangzhou-2n3d-westlake-highspeed-rail-guide": [GU],
    "china-visa-free-alipay-wechat-pay-guide": [GU],
    "beijing-3n4d-course": [GU],
    "chengdu-3n4d-course-guide": [GU],
    "new-york-4n5d-course-budget": [TO],
    "quebec-montreal-old-quebec-4n5d-guide": [TO],
    "vancouver-victoria-4n5d-course-guide": [TO],
    "canada-eta-application-guide": [TO],
    "canada-banff-rockies-course": [TO],
    "us-esta-application-guide": [TO],
    "seychelles-mahe-praslin-ladigue-5n7d-guide": [MA],
    "maldives-resort-transfer-budget": [MA],
    "honeymoon-destinations-budget-guide": [MA],
    "cape-town-south-africa-5n7d-table-mountain-guide": [MA],
    "tanzania-serengeti-ngorongoro-6n8d-guide": [MA],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v124pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v124pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            for x in g["guides"]:
                if x["slug"] == item["slug"]:
                    x.update(item)
                    x["published"] = DATE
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
    # v123 신규 5편은 verify_v123 이 related 정확히 6편을 기대하므로 역링크가 7편이 되면 뒤에서 자른다
    TRIM6 = {"azerbaijan-baku-3n4d-guide", "armenia-yerevan-3n4d-guide",
             "colombia-bogota-cartagena-5n7d-guide", "seychelles-mahe-praslin-ladigue-5n7d-guide",
             "brazil-rio-iguazu-5n7d-guide", "canada-eta-application-guide",
             "hangzhou-2n3d-westlake-highspeed-rail-guide", "cape-town-south-africa-5n7d-table-mountain-guide",
             "xiamen-gulangyu-2n3d-guide", "tanzania-serengeti-ngorongoro-6n8d-guide",
             "quebec-montreal-old-quebec-4n5d-guide"}
    for x in g["guides"]:
        if x["slug"] in TRIM6 and len(x["related"]) > 6:
            x["related"] = x["related"][:6]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v124pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v124pre")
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
