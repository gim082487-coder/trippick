#!/usr/bin/env python3
"""v128: 신규 가이드 5편(524→529)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v128_guides.py

주제 선정 근거(기존 524편 전수 대조 — 전용 글 0건, 2026-12-27):
  · 칠레 산티아고·아타카마 6박8일 — 전용 글 0건(아르헨티나·페루·볼리비아·브라질 글만)
  · 도미니카공화국 푼타카나·산토도밍고 5박7일 — 전용 글 0건(쿠바·칸쿤 글만)
  · 코스타리카 산호세·아레날·몬테베르데 6박8일 — 전용 글 0건(멕시코·에콰도르 글만)
  · 그리스 아테네·델포이·메테오라 6박7일 — 전용 글 0건(아테네·산토리니·크레타 글만)
  · 일본 와카야마 고야산·구마노코도·시라하마 3박4일 — 전용 글 0건(오사카·교토·일본 IC 글만)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-27"

CL = "chile-santiago-atacama-6n8d-guide"
DO = "dominican-republic-punta-cana-santo-domingo-5n7d-guide"
CR = "costa-rica-san-jose-arenal-monteverde-6n8d-guide"
GR = "greece-athens-delphi-meteora-6n7d-guide"
JP = "japan-wakayama-koyasan-kumano-3n4d-guide"

NEW = [
    {
        "slug": CL,
        "category": "미주",
        "navTitle": "칠레 산티아고·아타카마 6박8일 — 달의 계곡 37,900페소·별보기 40,000페소",
        "h1": "칠레 6박8일, <em>산티아고</em>와 <em>아타카마 사막</em>",
        "seoTitle": "칠레 산티아고·아타카마 6박8일 — 달의 계곡 37,900페소·2인 662만 | 트립픽",
        "dek": "안데스 너머 남반구의 초여름. 산티아고 3박과 아타카마 3박으로 달의 계곡·엘 타티오 간헐천·별보기까지 6박8일에 담는 코스입니다.",
        "desc": "칠레 산티아고·아타카마 6박8일 정리. 무비자 90일, SCL→CJC 2시간 10분, Centropuerto 2,500페소, 달의 계곡 37,900페소·입장 10,800페소, 엘 타티오 50,000페소, 별보기 40,000페소, 2인 경비 약 662만 원까지 계산했습니다.",
        "keywords": "칠레 여행, 산티아고 여행, 아타카마 사막, 산페드로 데 아타카마, 칠레 6박8일, 발레 데 라 루나, 엘 타티오, 아타카마 별보기, 칠레 무비자, SAG 신고서, Centropuerto, 산티아고 지하철, 칼라마 공항, 쿠로시오, 칠레 환율, 칠레 경비, 칠레 12월",
        "image": f"images/v128/{CL}.jpg",
        "ogImage": "images/og/v128-chile-og.jpg",
        "imageAlt": "아타카마 발레 데 라 루나의 붉은 사암 지형",
        "imageCredit": "사진: Diego Delso / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "argentina-buenos-aires-iguazu-6n8d-guide", "peru-lima-cusco-machu-picchu-5n7d-guide",
            "bolivia-uyuni-salt-flat-5n7d-la-paz-guide", "brazil-rio-iguazu-5n7d-guide",
            "colombia-bogota-cartagena-5n7d-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "칠레 항공·숙소",
        "ctaText": "인천→산티아고는 로스앤젤레스·댈러스·멕시코시티 경유로 21시간 45분대입니다. 날짜를 정한 뒤 항공과 산티아고·산페드로 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-27 09:02 고시 · 외교부·SAG·Metro(2026-02-22)·Centropuerto·Civitatis·DMC · 1달러 = 1,335.11원 · 1페소 = 1.3187원",
        "faq": [
            ["칠레는 무비자인가요? 입국 때 무엇을 준비하나요?",
             "관광 목적 무비자 90일입니다. 여권 유효기간 6개월 이상, 왕복 항공권, 숙소 예약, 그리고 농축산부(SAG) Declaración Jurada 신고서를 기내에서 써야 합니다. 육포·씨앗·흙은 반드시 신고하고, 미국 경유 시 ESTA 40.62달러(54,232원)가 필요합니다."],
            ["산티아고 공항에서 시내까지 얼마인가요?",
             "Centropuerto 버스가 1인 2,500페소(3,297원), 왕복 4,300페소이고 06:00~23:30에 10~15분 간격으로 다닙니다. TurBus Aeropuerto는 2,100페소, 공식 택시는 26,000페소(34,287원)로 30분입니다. 밤에는 공식 택시 창구를 쓰세요."],
            ["아타카마 투어 비용과 예약은요?",
             "발레 데 라 루나 37,900페소+입장 10,800페소, 엘 타티오 50,000페소+입장 15,000페소(만 8세 미만 불가·04:30 출발), 별보기 40,000페소입니다. 대부분 호텔 픽업 포함이고 온라인 사전 예약제라 성수기에는 이틀 전에 매진됩니다."],
            ["산티아고에서 아타카마는 어떻게 가나요?",
             "SCL→CJC 국내선이 2시간 04~11분이고 LATAM·JetSMART·Sky가 하루 120편을 띄웁니다. 왕복 최저 50,783~79,221페소(66,962~104,460원)이고, 칼라마 공항에서 산페드로까지 셔틀이 17,900페소(23,605원)·1시간 30분~2시간입니다."],
            ["12월 날씨와 고산증은요?",
             "산티아고 29.0/12.2℃·강수 3.0mm, 산페드로 27.5/12.8℃·해발 2,400m, 엘 타티오는 4,320m로 새벽 영하까지 내려갑니다. 물을 하루 2L 이상 마시고 둘째 날까지 술·과식을 피하세요. 12월 말에는 고지대 소나기가 올 수 있습니다."],
        ],
    },
    {
        "slug": DO,
        "category": "미주",
        "navTitle": "도미니카공화국 푼타카나·산토도밍고 5박7일 — 사오나섬 59달러·올인 329달러",
        "h1": "도미니카공화국 5박7일, <em>푼타카나</em>와 <em>산토도밍고</em>",
        "seoTitle": "도미니카공화국 푼타카나·산토도밍고 5박7일 — 사오나섬·올인 329달러 | 트립픽",
        "dek": "카리브해 올인클루시브 3박과 500년 구시가지 2박. 사오나섬과 버기 투어까지 5박7일에 담는 코스입니다.",
        "desc": "도미니카공화국 푼타카나·산토도밍고 5박7일 정리. 무비자 30일·e-Ticket, PUJ 택시 20~40달러, 사오나섬 59~70달러, 올인클루시브 1박 2인 329달러, 버기 65~90달러, 12월 28℃·수온 27℃, 2인 경비 633만 원까지 계산했습니다.",
        "keywords": "도미니카공화국 여행, 푼타카나 여행, 산토도밍고 여행, 도미니카 5박7일, 사오나섬 투어, 올인클루시브, 바바로 해변, 조나 콜로니알, 카사 데 콜론, e-Ticket, 도미니카 무비자, Tourist Card, Expreso Punta Cana, 도미니카 환율, 도미니카 경비, 도미니카 12월",
        "image": f"images/v128/{DO}.jpg",
        "ogImage": "images/og/v128-dominican-og.jpg",
        "imageAlt": "푼타카나 바바로 해변의 하얀 모래와 야자수",
        "imageCredit": "사진: Oleg Yunakov / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "cuba-havana-varadero-5n7d-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide",
            "usa-miami-key-west-4n5d-guide", "colombia-bogota-cartagena-5n7d-guide",
            "us-esta-application-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "도미니카공화국 항공·숙소",
        "ctaText": "인천→푼타카나는 애틀랜타 경유로 17시간 20분대입니다. 날짜를 정한 뒤 항공과 바바로 올인클루시브·산토도밍고 호텔을 함께 비교하세요.",
        "fxNote": "2026-12-27 09:02 고시 · 이민국(e-Ticket)·관광청·PUJ/SDQ 공식 택시·Expreso Punta Cana·theallinguide · 1달러 = 1,335.11원 · 1페소 = 21.9974원",
        "faq": [
            ["도미니카공화국은 무비자인가요? e-Ticket은 꼭 필요한가요?",
             "관광 목적 무비자 30일입니다. 관광카드 10달러와 출국세 20달러는 항공권에 포함돼 있고, 무료 e-Ticket(eticket.migracion.gob.do) QR을 입국·출국 때 보여줘야 합니다. 여권은 6개월 이상 유효해야 하며, 미국 경유 시 ESTA 40.62달러(54,232원)가 필요합니다."],
            ["푼타카나 공항에서 바바로까지 택시는 얼마인가요?",
             "공식 택시가 1~4인 정액으로 20~40달러(26,702~53,405원)이고, 추가 인원은 1인 20달러입니다. 공유 셔틀은 1인 10.95달러(14,619원), 프라이빗 셔틀은 29~35달러입니다. 거리는 22km로 20~35분 걸립니다."],
            ["올인클루시브 12월 가격은 얼마인가요?",
             "바바로 평균이 1박 2인 329달러(439,252원)이고 저렴한 리조트는 182~209달러부터입니다. 성탄 주간(12/26~1/2)은 평균 878달러로 59% 오릅니다. 식사·음료·세금·팁이 포함된 가격입니다."],
            ["사오나섬 투어는 얼마이고 무엇이 포함되나요?",
             "푼타카나 픽업 클래식이 1인 59~70달러(78,772~93,458원)로 10~12시간이고, 카타마란+스피드보트, 뷔페, 오픈바, 스노클이 포함됩니다. VIP는 117달러이고, 07시 픽업이라 하루를 통째로 비워 두세요."],
            ["12월 날씨는 어떤가요?",
             "낮 26.6~28.4℃, 밤 24~25℃, 바다 수온 27℃로 건기 초입입니다. 짧은 소나기가 11~12일 내리지만 오래 이어지지 않습니다. 성탄~연말은 리조트 가격이 최고조라 가능하면 12월 5~19일이 가성비가 좋습니다."],
        ],
    },
    {
        "slug": CR,
        "category": "미주",
        "navTitle": "코스타리카 산호세·아레날·몬테베르데 6박8일 — 아레날 16.95달러·발디 52달러",
        "h1": "코스타리카 6박8일, <em>아레날</em>과 <em>몬테베르데</em>",
        "seoTitle": "코스타리카 산호세·아레날·몬테베르데 6박8일 — 2인 622만 원 | 트립픽",
        "dek": "화산 온천과 구름 숲. 산호세 1박, 라 포르투나 2박, 몬테베르데 2박, 산호세 1박으로 6박8일을 채우는 코스입니다.",
        "desc": "코스타리카 산호세·아레날·몬테베르데 6박8일 정리. 무비자 180일, TUASA 810콜론, 아레날 국립공원 16.95달러, 라 포르투나 폭포 20달러, 몬테베르데 29달러, 발디 온천 52달러, jeep-boat-jeep 33달러, 2인 경비 622만 원까지 계산했습니다.",
        "keywords": "코스타리카 여행, 산호세 여행, 아레날 화산, 라 포르투나, 몬테베르데, 구름숲, 코스타리카 6박8일, 아레날 국립공원, 발디 온천, 타바콘, 미스티코 현수교, jeep-boat-jeep, TUASA, SINAC, 포아스 화산, 코스타리카 무비자, 코스타리카 환율, 코스타리카 경비, 코스타리카 12월",
        "image": f"images/v128/{CR}.jpg",
        "ogImage": "images/og/v128-costa-rica-og.jpg",
        "imageAlt": "아레날 화산과 초록 들녘",
        "imageCredit": "사진: Bernard Gagnon / Wikimedia Commons, CC0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "mexico-city-4n5d-teotihuacan-cdmx-guide", "cancun-all-inclusive-isla-mujeres-5n7d-guide",
            "colombia-bogota-cartagena-5n7d-guide", "ecuador-galapagos-quito-6n8d-guide",
            "peru-lima-cusco-machu-picchu-5n7d-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "코스타리카 항공·숙소",
        "ctaText": "인천→산호세는 로스앤젤레스·샌프란시스코·댈러스 경유로 17시간대입니다. 날짜를 정한 뒤 항공과 라 포르투나·몬테베르데 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-27 09:02 고시 · 이민국·TUASA·Mibus·SINAC·Trans Monteverde·WMO · 1달러 = 1,335.11원 · 1콜론 = 3.0146원",
        "faq": [
            ["코스타리카는 무비자인가요? 얼마나 머물 수 있나요?",
             "한국 여권은 Group 1으로 무비자 최대 180일입니다. 실제 체류 기간은 입국심사관이 왕복 항공권과 자금(월 100달러 이상) 증명을 보고 정합니다. 디지털 입국카드는 없고, 출국세 29달러는 대부분 항공권에 포함됩니다."],
            ["SJO 공항에서 산호세 시내까지 얼마인가요?",
             "TUASA 200번 버스가 810콜론(2,442원)·약 35분이고 3:00~22:00에 6~10분 간격입니다. 오렌지 공항택시는 1km당 750콜론으로 19km 기준 약 14,250콜론, 정체 시간은 시간당 3,810콜론이 붙습니다."],
            ["아레날·라 포르투나 입장료는 얼마인가요?",
             "아레날 국립공원 16.95달러(입구 카드만), 라 포르투나 폭포 20달러, 미스티코 현수교 32달러+13% 세금, 발디 온천 52달러, 타바콘 115달러입니다. 국립공원은 온라인 예매가 없고 도착 순서대로 입장합니다."],
            ["몬테베르데 구름숲은 어떻게 예약하나요?",
             "입장 29달러(아동 16)이고 온라인 시간제 예약만 받습니다. 26명씩 슬롯이 나뉘고 07:30~16:00이며 15분 전에 방문자센터에서 버스를 탑니다. 2025년 12월 8일부터 일일권은 없습니다."],
            ["12월 날씨는 어떤가요?",
             "라 포르투나는 비 오는 날 확률이 월초 18%에서 월말 6%로 떨어지고 낮 26~28℃·밤 20℃입니다. 산호세는 28/18℃, 몬테베르데는 20.5/14.6℃라 긴팔과 방수 재킷이 필요합니다."],
        ],
    },
    {
        "slug": GR,
        "category": "유럽·장거리",
        "navTitle": "그리스 아테네·델포이·메테오라 6박7일 — 아크로폴리스 30유로·메테오라 버스 36.30유로",
        "h1": "그리스 6박7일, <em>아테네</em>와 <em>메테오라</em>",
        "seoTitle": "그리스 아테네·델포이·메테오라 6박7일 — 아크로폴리스 30유로 | 트립픽",
        "dek": "고대 아고라와 바위 꼭대기 수도원. 아테네 4박과 메테오라 2박으로 델포이까지 6박7일에 담는 코스입니다.",
        "desc": "그리스 아테네·델포이·메테오라 6박7일 정리. 솅겐 무비자 90일, 아크로폴리스 30유로, 메트로 9유로, 델포이 버스 18.10유로, 메테오라 버스 36.30유로, 수도원 5유로, 12월 14.4℃, 2인 경비 475만 원까지 계산했습니다.",
        "keywords": "그리스 여행, 아테네 여행, 메테오라 여행, 델포이, 그리스 6박7일, 아크로폴리스 입장료, 아크로폴리스 박물관, 아테네 지하철, 아테네 공항 택시, KTEL 버스, 메테오라 수도원, 메테오라 휴무일, 그리스 무비자, EES, 그리스 환율, 그리스 경비, 그리스 12월",
        "image": f"images/v128/{GR}.jpg",
        "ogImage": "images/og/v128-greece-og.jpg",
        "imageAlt": "안개 낀 메테오라 루사누 수도원과 바위 봉우리",
        "imageCredit": "사진: Nikolaos Dresos / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "athens-santorini-5n7d-guide", "greece-crete-rhodes-5n7d-guide",
            "europe-ees-etias-guide", "italy-rome-florence-venice",
            "spain-valencia-3n4d-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "그리스 항공·숙소",
        "ctaText": "인천→아테네는 이스탄불·베이징·도하 경유로 16~18시간대입니다. 날짜를 정한 뒤 항공과 아테네·칼람바카 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-27 09:02 고시 · 그리스 외무부·OASA(2026-12)·ATH 정액택시(2026-09-18)·KTEL·메테오라 운영표 · 1유로 = 1,430.62원",
        "faq": [
            ["그리스는 무비자인가요? EES·ETIAS는요?",
             "솅겐 무비자 90일(180일 중)입니다. 2025년 10월부터 EES가 단계 도입돼 첫 입국 때 얼굴·지문을 등록합니다. ETIAS는 별도 시행 예정이니 출국 전 EU 공식 페이지에서 확인하세요. 여권은 출국일 기준 3개월 이상 유효해야 합니다."],
            ["아테네 공항에서 시내까지 어떻게 가나요?",
             "메트로 3호선이 9유로(12,876원)·약 40분으로 Syntagma까지 가고 06:10~23:34에 36분 간격입니다. X95 버스는 5.50유로·24시간, 정액 택시는 05:00~24:00 50유로·00:00~05:00 65유로입니다."],
            ["아크로폴리스 입장료와 시간은요?",
             "연중 30유로(할인 15유로)이고 겨울(11/1~3/31) 08:00~17:00, 마지막 입장 16:30입니다. 시간제 예약제라 온라인으로 아침 첫 타임을 잡으세요. 12월 25~26일 휴무, 11~3월 첫·셋째 일요일은 무료입니다. 박물관 20유로는 별도입니다."],
            ["메테오라에 기차로 갈 수 있나요?",
             "2026년에는 직통 기차가 운행하지 않습니다. 아테네 Kato Patisia에서 KTEL 버스가 06:30(월~토)·편도 36.30유로(51,931원)·약 4시간 30분~5시간 30분이고, 귀경은 칼람바카 17:45입니다. 기차+버스 환승 조합은 30.90유로입니다."],
            ["메테오라 수도원 입장료와 휴무는요?",
             "수도원마다 각 5유로(현금)입니다. 겨울에는 그레이트 메테오론 화·수·목(2월 전체), 바를람 목·금, 루사누 수, 홀리 트리니티 목, 성 니콜라스 금, 성 스테판 월 휴무이고 토·일은 6곳 모두 엽니다. 어깨·무릎은 가려야 합니다."],
        ],
    },
    {
        "slug": JP,
        "category": "일본",
        "navTitle": "일본 와카야마 고야산·시라하마 3박4일 — 콘고부지 1,000엔·슈쿠보 36,000엔",
        "h1": "일본 와카야마 3박4일, <em>고야산</em>과 <em>시라하마</em>",
        "seoTitle": "일본 와카야마 고야산·시라하마 3박4일 — 슈쿠보 36,000엔 | 트립픽",
        "dek": "간사이공항에서 40분. 와카야마시 1박, 고야산 사찰 숙소 1박, 시라하마 온천 1박으로 구마노코도 입구까지 3박4일에 담는 코스입니다.",
        "desc": "와카야마 고야산·구마노코도·시라하마 3박4일 정리. 무비자 90일, KIX 리무진 1,400엔, 고야산 티켓 3,980엔, 콘고부지 1,000엔, 슈쿠보 2인 36,000엔, 시라하마 온천 17,650엔, 사키노유 500엔, 2인 경비 177만 원까지 계산했습니다.",
        "keywords": "와카야마 여행, 고야산 여행, 고야산 슈쿠보, 시라하마 온천, 구마노코도, 나치 폭포, 와카야마성, 구로시오 시장, 간사이공항 와카야마, 고야산 세계유산 티켓, 콘고부지, 오쿠노인, 사키노유, 아드벤처월드, 와카야마 라멘, 와카야마 경비, 와카야마 12월",
        "image": f"images/v128/{JP}.jpg",
        "ogImage": "images/og/v128-wakayama-og.jpg",
        "imageAlt": "고야산 오쿠노인 삼나무 숲의 묘비 길",
        "imageCredit": "사진: Josep M. Gracia / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "osaka-kyoto-3n4d", "kyoto-2n3d-course-budget",
            "japan-ic-card", "japan-shinkansen-jr-pass-guide",
            "japan-ryokan-onsen-etiquette-budget", "travel-insurance-guide",
        ],
        "ctaTitle": "와카야마 항공·숙소",
        "ctaText": "인천→간사이공항은 직항 1시간 45분입니다. 날짜를 정한 뒤 항공과 고야산 슈쿠보·시라하마 온천 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-27 09:02 고시 · 와카야마 버스·KATE·난카이(2026-04-01)·금강봉사·JR 서일본·다나베시 구마노 관광국 · 100엔 = 825.48원",
        "faq": [
            ["일본 와카야마는 무비자인가요? 준비물은요?",
             "무비자 90일입니다. Visit Japan Web에서 입국·세관 QR을 만들고, ICOCA·Suica 같은 IC 카드를 준비하세요. 100엔 = 825.48원(2026-12-27)이고, 고야산 사찰·시장·버스는 현금이 편한 곳이 있습니다."],
            ["간사이공항에서 와카야마까지 얼마인가요?",
             "리무진 버스가 1,400엔(11,557원)·약 40분이고 하루 7편(09:00~22:50), 왕복권은 2,600엔입니다. JR은 880엔·50분, 난카이는 920엔·40분, 택시는 약 17,210엔입니다."],
            ["고야산 당일치기 비용은 얼마인가요?",
             "난바발 고야산 세계유산 디지털 티켓이 3,980엔(특급 포함 4,910엔)이고 왕복 전철·케이블카·버스 2일권·할인쿠폰이 포함됩니다. 콘고부지 1,000엔, 공통 내배권 2,500엔이고, 1박 슈쿠보는 2인 2식 36,000~42,000엔입니다."],
            ["고야산 사찰 숙소(슈쿠보)는 어떻게 예약하나요?",
             "고야산에는 51개 사찰이 숙박을 받고, 사이젠인·에코인 등 예약 사이트와 협회 공식 사이트에서 2~3개월 전에 잡습니다. 12월 28일~1월 3일은 청정심원이 휴무이고 12/26~1/4에는 레이호칸·도쿠가와 가영대가 휴관하며 곤도·곤폰다이토는 무료입니다."],
            ["12월 고야산 날씨와 복장은요?",
             "고야산은 낮 6.3℃·밤 -1.6℃·강수 89.3mm로 눈·결빙이 가능합니다. 와카야마시 13/7℃, 시라하마 14/8℃입니다. 다운재킷·핫팩·아이젠을 챙기고, 고야산 남쪽 산길은 3월 25일까지 야간 통제합니다."],
        ],
    },
]

EXTRA = {
    CL: {
        "hub": None, "regions": ["long"], "tags": ["일정", "자연", "경비"], "stayRegions": [],
        "takeaway": "무비자 90일·SAG 신고서, Centropuerto 2,500페소·공식 택시 26,000페소, SCL→CJC 2시간 10분·왕복 50,783페소~, 달의 계곡 37,900페소(입장 10,800 별도), 엘 타티오 50,000페소(입장 15,000 별도), 별보기 40,000페소. 2인 6박8일 약 662만 원.",
        "facts": [["달의 계곡", "37,900페소 + 입장 10,800"], ["SCL 공항버스", "2,500페소 · 3,297원"], ["2인 경비", "약 662만 원 · 항공 포함"]],
    },
    DO: {
        "hub": None, "regions": ["long"], "tags": ["일정", "해변", "경비"], "stayRegions": [],
        "takeaway": "무비자 30일·관광카드 10달러 항공권 포함·e-Ticket 무료, PUJ 택시 20~40달러·공유 셔틀 10.95달러, 바바로→산토도밍고 Expreso Punta Cana 11달러, 사오나섬 59~70달러, 올인클루시브 1박 2인 329달러(성탄 878). 2인 5박7일 약 633만 원.",
        "facts": [["사오나섬", "59~70달러"], ["올인 1박(2인)", "329달러 · 439,252원"], ["2인 경비", "약 633만 원 · 항공 포함"]],
    },
    CR: {
        "hub": None, "regions": ["long"], "tags": ["일정", "자연", "액티비티"], "stayRegions": [],
        "takeaway": "무비자 최대 180일(Group 1), TUASA 810콜론·오렌지 택시 750콜론/km, 아레날 국립공원 16.95달러, 라 포르투나 폭포 20달러, 미스티코 32달러+세금, 발디 온천 52달러, 몬테베르데 구름숲 29달러(시간제), jeep-boat-jeep 33달러. 2인 6박8일 약 622만 원.",
        "facts": [["아레날 입장", "16.95달러 · 22,630원"], ["구름숲", "29달러 · 38,718원"], ["2인 경비", "약 622만 원 · 항공 포함"]],
    },
    GR: {
        "hub": None, "regions": ["eu"], "tags": ["일정", "고대유적", "경비"], "stayRegions": [],
        "takeaway": "솅겐 무비자 90일·EES, 아테네 메트로 9유로·X95 5.50유로·택시 정액 50유로, 아크로폴리스 30유로, 박물관 20유로, 델포이 버스 18.10유로, 메테오라 버스 36.30유로(2026 직통 기차 중단), 수도원 각 5유로. 2인 6박7일 약 475만 원.",
        "facts": [["아크로폴리스", "30유로 · 42,918원"], ["메테오라 버스", "36.30유로 · 51,931원"], ["2인 경비", "약 475만 원 · 항공 포함"]],
    },
    JP: {
        "hub": None, "regions": ["jp"], "tags": ["일정", "온천", "자연"], "stayRegions": [],
        "takeaway": "무비자 90일, KIX 리무진 1,400엔·40분, 난카이 920엔, 고야산 세계유산 디지털 티켓 3,980엔, 콘고부지 1,000엔, 슈쿠보 2인 2식 36,000~42,000엔, 시라하마 2식 1인 17,650엔, 사키노유 500엔, 나치 폭포 500엔. 2인 3박4일 약 177만 원.",
        "facts": [["고야산 티켓", "3,980엔 · 32,854원"], ["슈쿠보 2인", "36,000엔 · 297,173원"], ["2인 경비", "약 177만 원 · 항공 포함"]],
    },
}

BACK = {
    # 칠레
    "argentina-buenos-aires-iguazu-6n8d-guide": [CL],
    "peru-lima-cusco-machu-picchu-5n7d-guide": [CL, CR],
    "bolivia-uyuni-salt-flat-5n7d-la-paz-guide": [CL],
    "brazil-rio-iguazu-5n7d-guide": [CL],
    "colombia-bogota-cartagena-5n7d-guide": [CL, DO, CR],
    # 도미니카공화국
    "cuba-havana-varadero-5n7d-guide": [DO],
    "cancun-all-inclusive-isla-mujeres-5n7d-guide": [DO, CR],
    "usa-miami-key-west-4n5d-guide": [DO],
    "us-esta-application-guide": [DO],
    # 코스타리카
    "mexico-city-4n5d-teotihuacan-cdmx-guide": [CR],
    "ecuador-galapagos-quito-6n8d-guide": [CR],
    # 그리스
    "athens-santorini-5n7d-guide": [GR],
    "greece-crete-rhodes-5n7d-guide": [GR],
    "europe-ees-etias-guide": [GR],
    "italy-rome-florence-venice": [GR],
    "spain-valencia-3n4d-guide": [GR],
    # 일본
    "osaka-kyoto-3n4d": [JP],
    "kyoto-2n3d-course-budget": [JP],
    "japan-ic-card": [JP],
    "japan-shinkansen-jr-pass-guide": [JP],
    "japan-ryokan-onsen-etiquette-budget": [JP],
    # 공용
    "travel-insurance-guide": [CL, DO, CR, GR, JP],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v128pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v128pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if len(item["desc"]) > 155:
            raise SystemExit(f"desc too long {item['slug']}: {len(item['desc'])}")
        if len(item["seoTitle"]) > 70:
            raise SystemExit(f"seoTitle too long {item['slug']}: {len(item['seoTitle'])}")
        if len(item["faq"]) != 5:
            raise SystemExit(f"faq != 5 {item['slug']}")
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

    by = {x["slug"]: x for x in g["guides"]}
    for src, dsts in BACK.items():
        if src not in by:
            raise SystemExit("없는 가이드: " + src)
        x = by[src]
        rel = x.setdefault("related", [])
        prev_len = len(rel)
        for dst in dsts:
            if dst in rel:
                rel.remove(dst)
            rel.insert(0, dst)
        if prev_len == 6 and len(rel) > 6:
            x["related"] = rel[:6]
    # v123 브라질 역링크(5) 유지 — 콜롬비아 6편 안에 브라질을 남기고 페루를 뺀다
    by["colombia-bogota-cartagena-5n7d-guide"]["related"] = [
        CR, DO, CL, "brazil-rio-iguazu-5n7d-guide", "cuba-havana-varadero-5n7d-guide",
        "argentina-buenos-aires-iguazu-6n8d-guide",
    ]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v128pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v128pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"guides {len(g['guides'])}편 · extra {len(e['guides'])}편")
    for s in (CL, DO, CR, GR, JP):
        x = by[s]
        back = [r for r in x["related"] if s in (by[r].get("related") or [])]
        print(s, "related", len(x["related"]), "back", len(back), "desc", len(x["desc"]), "seo", len(x["seoTitle"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
