#!/usr/bin/env python3
"""v130: 신규 가이드 5편(534→539)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v130_guides.py

주제 선정 근거(기존 534편 전수 대조 — 전용 글 0건, 2026-12-29):
  · 중국 구채구·황룡 — 전용 글 0건(청두·충칭·윈난·시안·구이린·장가계 글만)
  · 프랑스 프로방스(아비뇽·아를·엑스·마르세유) — 전용 글 0건(파리·니스·모나코·스트라스부르 글만)
  · 캄보디아 프놈펜·캄폿·켑 — 전용 글 0건(시엠립 앙코르와트 글만)
  · 호주 울룰루·레드센터 — 전용 글 0건(시드니·멜버른·퍼스·케언즈·골드코스트·태즈메이니아 글만)
  · 세르비아 베오그라드·노비사드 — 전용 글 0건(몬테네그로·크로아티아·슬로베니아·알바니아 글만)
※ 브리프 예시 5곳( 욕야카르타·몰타·슬로베니아·우즈베키스탄·씨엠립 )은 모두 전용 글이 있어 교체했다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-29"

JZ = "china-jiuzhaigou-huanglong-4n5d-guide"
PR = "france-provence-avignon-arles-aix-marseille-4n5d-guide"
PN = "cambodia-phnom-penh-kampot-kep-3n4d-guide"
UL = "australia-uluru-red-centre-4n5d-guide"
BG = "serbia-belgrade-novi-sad-3n4d-guide"

NEW = [
    {
        "slug": JZ,
        "category": "중국",
        "navTitle": "중국 구채구·황룡 4박5일 — 비수기 160위안·고속철 1시간 39분",
        "h1": "중국 구채구·황룡 4박5일, <em>오화해</em>와 <em>황룡 오색지</em>",
        "seoTitle": "구채구 4박5일 — 비수기 160위안·청두 고속철 1시간 39분 | 트립픽",
        "dek": "겨울 구채구는 비수기 요금 160위안에 얼음 폭포와 설경. 청두 고속철과 황룡까지 4박5일에 담는 코스입니다.",
        "desc": "구채구 4박5일 정리. 무비자 30일, 청두동→황룡구채역 고속철 1시간 39분·2등석 141위안, 역 셔틀 51위안, 구채구 비수기 160위안, 황룡 60위안, 해발 2,977m 고산 대비, 2인 경비 약 163만 원.",
        "keywords": "구채구 여행, 지우자이거우, 주자이거우, 중국 구채구, 구채구 4박5일, 구채구 입장료, 구채구 비수기, 구채구 겨울, 황룡 풍경구, 황룡 입장료, 오화해, 장해, 진주탄 폭포, 청두 고속철, 황룡구채역, 황룡주자이역, 청두 판다기지, 청두 훠궈, 구채구 가는 법, 구채구 고산병, 청두 12월 날씨, 구채구 경비",
        "image": f"images/v130/{JZ}.jpg",
        "ogImage": "images/og/v130-jiuzhaigou-og.jpg",
        "imageAlt": "에메랄드빛 오화해와 단풍 든 숲, 쓰촨 구채구",
        "imageCredit": "사진: Chensiyuan / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "chengdu-3n4d-course-guide", "china-chongqing-3n4d-guide",
            "china-yunnan-lijiang-dali-4n5d-guide", "china-visa-free-alipay-wechat-pay-guide",
            "xian-terracotta-3n4d-guide", "guilin-yangshuo-longji-3n4d-guide",
        ],
        "ctaTitle": "구채구 항공·숙소",
        "ctaText": "인천→청두는 직항 4시간. 날짜를 정한 뒤 항공과 청두·장자진 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-29 09:02 고시 · 구채구 관리국·아바관광·12306·인천국제공항·트립닷컴 2026-12-29 · 1위안 = 199.68원 · 1달러 = 1,338.69원",
        "faq": [
            ["중국 구채구는 무비자인가요?",
             "한국 일반여권은 무비자 30일이고 2028년 12월 31일까지 연장됐습니다. 관광·비즈니스·친지·경유가 대상이고 귀국 항공권과 숙소 주소를 준비하세요. 호텔은 주숙등기를 자동 처리합니다."],
            ["인천에서 구채구까지 어떻게 가나요?",
             "직항이 없어 청두를 거칩니다. 인천→청두 톈푸 직항 3시간 55분~4시간 5분(CA402 14:55→18:00 매일, 3U3974 14:30→17:30 화·목·토, KE173 20:15→23:20 월·수·금·일) 뒤 청두동역→황룡구채역 고속철 최단 1시간 39분·2등석 141위안, 역에서 직통버스 51~60위안·약 2시간입니다."],
            ["구채구 겨울 입장료와 운영 시간은요?",
             "비수기(11월 16일~3월 31일)는 입장권 80위안+관광차 80위안=160위안이고 성수기 280위안입니다. 입장 08:30~14:00, 폐장 18:00, 하루 23,000명으로 실명 예약이 필수입니다."],
            ["황룡은 겨울에도 열고 케이블카는 타나요?",
             "황룡은 12월 16일~5월 31일 비수기 입장권 60위안이고 2026년 11월 21일부터 09:00에 엽니다. 케이블카는 별도이고 상행 매표 16:00·승차 16:30, 하행 17:30까지이며 날씨에 따라 운휴할 수 있습니다."],
            ["구채구 고산병은 괜찮나요?",
             "구채구 입구는 해발 2,000m, 장해 3,060m, 황룡 3,100~3,500m, 황룡구채역 2,977m입니다. 천천히 걷고 물을 자주 마시며 첫날은 무리하지 마세요. 심장·호흡기 질환이 있으면 출발 전 의사와 상담하세요."],
        ],
    },
    {
        "slug": PR,
        "category": "유럽·장거리",
        "navTitle": "프로방스 4박5일 — 아비뇽 교황청 16유로·아를 11유로·2인 435만 원",
        "h1": "프로방스 4박5일, <em>아비뇽</em>과 <em>아를·마르세유</em>",
        "seoTitle": "프로방스 4박5일 — 아비뇽 교황청 16유로·아를 원형경기장 11유로 | 트립픽",
        "dek": "겨울 프로방스는 비수기 요금과 한적한 유적. 아비뇽 2박, 아를·폰 뒤 가르, 엑스·마르세유로 4박5일을 채우는 코스입니다.",
        "desc": "프로방스 4박5일 정리. 셍겐 무비자 90일, TGV 파리→아비뇽 2시간 40분, 교황청 16유로, 아를 원형경기장 11유로, 폰 뒤 가르 무료, 뮈셈 11유로, 2인 경비 약 435만 원. 아비뇽·아를·엑스·마르세유 코스.",
        "keywords": "프로방스 여행, 남프랑스, 프로방스 4박5일, 아비뇽 여행, 교황청, 생베네제 다리, 아를 여행, 아를 원형경기장, 폰 뒤 가르, 님 여행, 엑상프로방스, 마르세유 여행, 뮈셈, 노트르담 드 라 가르드, 카리에르 데 뤼미에르, TGV 아비뇽, 프랑스 겨울 여행, 프로방스 12월 날씨, 프로방스 경비",
        "image": f"images/v130/{PR}.jpg",
        "ogImage": "images/og/v130-provence-og.jpg",
        "imageAlt": "론강 위에 3층 아치를 걸친 로마 시대 폰 뒤 가르 수로교",
        "imageCredit": "사진: Krzysztof Golik / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "nice-monaco-eze-cotedazur-3n4d-guide", "paris-4n5d-budget",
            "europe-train-eurail-vs-point", "europe-ees-etias-guide",
            "spain-barcelona-madrid", "travel-insurance-guide",
        ],
        "ctaTitle": "프로방스 항공·숙소",
        "ctaText": "인천→파리 직항 14시간 안팎. 날짜를 정한 뒤 항공과 아비뇽·마르세유 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-29 09:02 고시 · Météo-France·SNCF·Avignon Tourisme·Pont du Gard·Mucem · 1유로 = 1,430.62원",
        "faq": [
            ["프랑스 프로방스는 비자인가요?",
             "프랑스를 포함한 셍겐은 무비자 90일(180일 중)입니다. 2026년 4월 10일부터 EES가 전면 시행돼 첫 입국 때 지문·얼굴을 등록하고, ETIAS는 2026년 12월 현재 아직 시행 전입니다."],
            ["인천에서 아비뇽까지 비행시간과 기차는요?",
             "인천→파리 CDG 직항은 14시간 안팎(KE901 11:20→18:30, AF267 12:25→19:25)입니다. 파리 Gare de Lyon→아비뇽 TGV는 2시간 35~40분·최저 16유로(조기 예매)이고 아비뇽 TGV→센터역 셔틀 Virgule은 4~6분·4유로입니다."],
            ["아비뇽 교황청과 생베네제 다리 요금은요?",
             "교황청 16유로, 생베네제 다리 6유로, 교황청·정원·다리 통합 19.50유로입니다. 12월은 10:00~17:00이고 12월 19일~1월 3일은 18:00까지 엽니다."],
            ["아를과 폰 뒤 가르는 어떻게 가나요?",
             "아비뇽→아를 TER는 16~22분·10.60유로입니다. 폰 뒤 가르는 유적이 무료이고 차량 주차만 9유로이며 11~2월에는 디스커버리 공간이 휴관하고 2월 말까지 겨울 할인 가이드 투어만 운영합니다."],
            ["12월 프로방스 날씨는요?",
             "아비뇽 낮 10.9℃·밤 2.7℃, 아를 11.9/4.0℃, 엑스 12.2/2.4℃, 마르세유 13.9/6.4℃(Météo-France 1991~2020)이고 비 온 날은 5~6일입니다. 미스트랄 바람이 불면 체감이 크게 내려갑니다."],
        ],
    },
    {
        "slug": PN,
        "category": "동남아",
        "navTitle": "캄보디아 프놈펜·캄폿·켑 3박4일 — e비자 36달러·왕궁 10달러",
        "h1": "프놈펜·캄폿·켑 3박4일, <em>왕궁</em>과 <em>켑 게시장</em>",
        "seoTitle": "프놈펜·캄폿·켑 3박4일 — e비자 36달러·왕궁 10달러·캄폿 기차 | 트립픽",
        "dek": "e비자와 e-Arrival Card를 준비하고, 프놈펜 2박, 후추 농장 캄폿 1박, 켑 게시장까지 3박4일 코스입니다.",
        "desc": "프놈펜·캄폿·켑 3박4일 정리. e비자 36달러, 인천 직항 5시간 50분·왕복 591,344원, 테코 공항버스 1,500리엘, 왕궁 10달러, 뚜얼슬렝 5달러, 킬링필드 6달러, 2인 경비 203만 원. 캄폿 후추농장·켑 게시장.",
        "keywords": "프놈펜 여행, 캄보디아 여행, 프놈펜 3박4일, 캄폿 여행, 켑 여행, 프놈펜 왕궁, 은탑, 뚜얼슬렝, 킬링필드, 쩌응엑, 캄보디아 e비자, e-Arrival, 테코 국제공항, KTI 공항버스, 캄폿 후추농장, 라 플랑타시옹, 켑 게시장, 라빗섬, 꼬 뜬새이, 프놈펜 12월 날씨, 캄보디아 경비",
        "image": f"images/v130/{PN}.jpg",
        "ogImage": "images/og/v130-phnompenh-og.jpg",
        "imageAlt": "황금 지붕이 빛나는 프놈펜 왕궁의 찬차야 파빌리온",
        "imageCredit": "사진: Marcin Konsek / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "siem-reap-angkor-wat-3n4d-guide", "ho-chi-minh-3n4d-course-guide",
            "bangkok-3n4d-course", "hanoi-halong-3n4d-course",
            "luang-prabang-4n5d-guide", "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide",
        ],
        "ctaTitle": "프놈펜 항공·숙소",
        "ctaText": "인천→프놈펜은 직항 5시간 50분. 날짜를 정한 뒤 항공과 프놈펜·캄폿 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-29 09:02 고시 · 캄보디아 이민국·테코공항·Phnom Penh City Bus·Royal Railway · 1달러 = 1,338.69원 · 1,500리엘 = 0.37달러",
        "faq": [
            ["캄보디아 비자와 e-Arrival Card는요?",
             "e비자는 36달러(30달러+수수료 6달러·30일), 도착비자는 30달러입니다. 2025년 1월부터 항공 입국자는 e-Arrival Card를 도착 7일 전까지 arrival.gov.kh에서 무료로 제출해야 합니다."],
            ["인천에서 프놈펜 직항과 공항 이름은요?",
             "직항은 5시간 50분~6시간이고 KE689 18:50→22:40 매일, KE691 19:55→23:45 매일, 스카이 앙코르 ZA216 11:20→15:20(월·수·금·토)입니다. 2025년 9월 9일 테코 국제공항(KTI)이 개항해 구 공항은 폐쇄됐습니다."],
            ["테코 공항에서 시내까지 어떻게 가나요?",
             "Airport Express Bus가 1,500리엘(0.37달러)이고 05:30~23:30(운영사별 20:30 종료 표기 차이), 50분~1.5시간(러시아워 2~2.5시간)입니다. 택시·그랩은 10~20달러·45~75분입니다."],
            ["왕궁·뚜얼슬렝·킬링필드 요금은요?",
             "왕궁·은탑 10달러(08:00~11:00, 14:00~17:00), 국립박물관 10달러, 뚜얼슬렝 5달러(오디오 5달러), 킬링필드 6달러(오디오 포함), 왓 프놈 1달러입니다."],
            ["프놈펜에서 캄폿·켑은 어떻게 가나요?",
             "Royal Railway 기차가 07:00→캄폿 10:51·10달러(1등석 17달러)로 하루 1편이고, 버스·밴은 3~4시간·5~13달러(Giant Ibis 08:00·13:30 12달러)입니다. 캄폿→켑은 툭툭 30~40분·10~15달러, 켑→라빗섬 보트는 왕복 7~10달러입니다."],
        ],
    },
    {
        "slug": UL,
        "category": "유럽·장거리",
        "navTitle": "호주 울룰루·레드센터 4박5일 — 공원 3일권 38호주달러·2인 403만 원",
        "h1": "호주 울룰루·레드센터 4박5일, <em>울룰루</em>와 <em>카타추타·킹스캐니언</em>",
        "seoTitle": "울룰루 4박5일 — 공원 3일권 38호주달러·ETA 20호주달러 | 트립픽",
        "dek": "한여름 레드센터. 울룰루 일출·일몰과 카타추타, 킹스캐니언을 4박5일로 도는 코스와 렌터카·투어 비용입니다.",
        "desc": "울룰루 4박5일 정리. ETA 20호주달러, 인천→시드니 10시간 20분·왕복 607,200원, 시드니→울룰루 3시간·왕복 210,500원, 공원 3일권 38호주달러, 필드 오브 라이트 50호주달러, 2인 403만 원.",
        "keywords": "울룰루 여행, 호주 울룰루, 레드센터, 울룰루 4박5일, 울룰루 카타추타, 카타추타 국립공원, 킹스캐니언, 왈파협곡, 유랄라, 에어즈락 리조트, 필드 오브 라이트, 사운즈 오브 실런스, 울룰루 일출, 울룰루 일몰, 호주 ETA, 울룰루 공원 입장권, 울룰루 렌터카, 울룰루 12월 날씨, 울룰루 경비",
        "image": f"images/v130/{UL}.jpg",
        "ogImage": "images/og/v130-uluru-og.jpg",
        "imageAlt": "일몰에 붉게 물든 울루루 거대 바위",
        "imageCredit": "사진: Brett Stanley / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "sydney-4n5d-course", "melbourne-sydney-6n7d-guide",
            "australia-tasmania-hobart-cradle-4n5d-guide", "australia-perth-fremantle-rottnest-4n5d-guide",
            "cairns-great-barrier-reef-kuranda-3n4d-guide", "newzealand-south-island-queenstown-milford",
        ],
        "ctaTitle": "울룰루 항공·숙소",
        "ctaText": "인천→울룰루는 시드니·멜버른 경유. 날짜를 정한 뒤 항공과 유랄라 리조트 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-29 09:02 고시 · 호주 내무부 ETA·Parks Australia·Ayers Rock Resort·BOM·트립닷컴 2026-12-29 · 1호주달러 = 871.08원",
        "faq": [
            ["호주 울룰루는 비자가 필요한가요?",
             "한국 여권은 출발 전 호주 ETA(서브클래스 601)를 Australian ETA 앱에서 받아야 하고 수수료는 20호주달러(17,422원)입니다. 승인 후 12개월 복수 입국·1회 3개월이며 출발 최소 4주 전 신청을 권합니다."],
            ["인천에서 울룰루까지 어떻게 가나요?",
             "직항이 없습니다. 인천→시드니 직항 10시간 20분·왕복 607,200원~(콴타스)이고, 시드니→에어즈락(AYQ)은 젯스타·콴타스 직항 3시간~3시간 20분·왕복 210,500원~(트립닷컴 2026-12-29)입니다. 멜버른 경유는 2시간 40분입니다."],
            ["울룰루 국립공원 입장권은 얼마인가요?",
             "성인 3일권이 38호주달러(33,101원), 연간권 50호주달러, 18세 미만은 무료입니다. Parks Australia 온라인 QR로 입장하고 울루루 등반은 2019년 10월 26일부터 영구 금지입니다."],
            ["공항과 리조트, 울룰루까지 이동은요?",
             "에어즈락 공항(AYQ)은 유랄라 리조트에서 10분·10km이고 리조트 호텔 투숙객은 무료 셔틀을 탑니다. 택시·우버는 없고 렌터카는 1일 121~150호주달러로 예약 필수입니다. 유랄라→울룰루 20분, 카타추타 45분, 킹스캐니언 3시간 30분입니다."],
            ["12월 울룰루 날씨는요?",
             "유랄라 평균 최고 36.5℃·최저 20.8℃, 강수 45.5mm·비 온 날 5일, 일출 05:50·일몰 19:32입니다. 36℃ 이상이면 발리 스 오브 더 윈즈 산책로가 오전 11시에 카루 전망대 너머로 닫힙니다."],
        ],
    },
    {
        "slug": BG,
        "category": "유럽·장거리",
        "navTitle": "세르비아 베오그라드·노비사드 3박4일 — 무비자 90일·시내버스 무료",
        "h1": "베오그라드·노비사드 3박4일, <em>칼레메그단</em>과 <em>페트로바라딘</em>",
        "seoTitle": "베오그라드 3박4일 — 무비자 90일·시내교통 무료·노비사드 38분 | 트립픽",
        "dek": "무비자 90일에 시내버스·트램까지 무료인 발칸의 수도. 베오그라드 2박과 노비사드 1박으로 3박4일에 담는 코스입니다.",
        "desc": "베오그라드·노비사드 3박4일 정리. 무비자 90일, 뮌헨 경유 16시간 32분·왕복 774,634원, 공항버스 72번 무료, 시내버스·트램 무료, 테슬라 박물관 800디나르, 노비사드 38분·679디나르, 2인 경비 230만 원.",
        "keywords": "세르비아 여행, 베오그라드 여행, 노비사드 여행, 베오그라드 3박4일, 칼레메그단, 베오그라드 요새, 크네즈 미하일로바, 성 사바 대성당, 니콜라 테슬라 박물관, 스카다를리야, 제문, 가르도시탑, 페트로바라딘 요새, 세르비아 무비자, 베오그라드 공항버스, 베오그라드 대중교통 무료, 노비사드 기차, 세르비아 12월 날씨, 세르비아 경비",
        "image": f"images/v130/{BG}.jpg",
        "ogImage": "images/og/v130-belgrade-og.jpg",
        "imageAlt": "해 질 무렵 사바강과 다뉴브강이 만나는 벨그라데 야경",
        "imageCredit": "사진: Jorge Franganillo / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer", "cp-umbrella-crocodile"],
        "related": [
            "montenegro-kotor-budva-durmitor-4n5d-guide", "dubrovnik-split-plitvice-croatia-course",
            "slovenia-ljubljana-bled-postojna-2n3d-guide", "budapest-3n4d-course-nightview-guide",
            "albania-tirana-berat-saranda-ksamil-4n5d-guide", "travel-insurance-guide",
        ],
        "ctaTitle": "베오그라드 항공·숙소",
        "ctaText": "인천→베오그라드는 뮌헨·이스탄불 경유. 날짜를 정한 뒤 항공과 베오그라드·노비사드 숙소를 함께 비교하세요.",
        "fxNote": "2026-12-29 09:02 고시 · 세르비아 내무부·Srbija Voz·베오그라드시 교통국·니콜라 테슬라 박물관·KAYAK 2026-12-24 · 1디나르 = 12.16원 · 1유로 = 1,430.62원",
        "faq": [
            ["세르비아는 무비자인가요?",
             "한국 여권은 관광 목적으로 무비자 90일입니다. 여권 유효기간 6개월 이상을 권장하고 귀국 항공권과 숙소 증명을 요청받을 수 있습니다."],
            ["인천에서 베오그라드까지 비행시간은요?",
             "직항이 없고 뮌헨·이스탄불 등에서 1회 경유합니다. 가장 빠른 연결은 뮌헨 경유 16시간 32분이고, 2026년 12월 24일 KAYAK 왕복 최저가는 774,634원(루프트한자)입니다."],
            ["베오그라드 공항에서 시내까지 요금은요?",
             "72·600·607번 시내버스가 무료(30~40분)이고 A1 미니버스는 400디나르·30분(현금)입니다. 공항 택시는 고정가 바우처로 구시가지 3,500디나르, 뉴베오그라드 2,700디나르입니다."],
            ["베오그라드 대중교통과 명소 입장료는요?",
             "2025년 1월 1일부터 시내버스·트램·트롤리버스·BG 보즈가 무료입니다. 칼레메그단 요새·성 사바 대성당·제문·크네즈 미하일로바는 무료이고, 국립박물관 300디나르(일요일 무료), 니콜라 테슬라 박물관 800디나르(영어 투어·현금)입니다."],
            ["노비사드는 어떻게 가나요?",
             "베오그라드 센타르(프로코프)에서 Soko 열차로 페트로바라딘 38분·노비사드 TPS 47분, 679디나르(온라인 645)이고 05:54~21:54 두 시간 간격 9편입니다. 페트로바라딘역에서 구도심까지 시내버스 3번을 탑니다."],
        ],
    },
]

EXTRA = {
    JZ: {
        "hub": None, "regions": ["cn"], "tags": ["일정", "자연", "경비"], "stayRegions": [],
        "takeaway": "무비자 30일, 청두동→황룡구채역 1시간 39분·141위안, 구채구 비수기 160위안(성수기 280), 황룡 60위안(12/16~5/31), 역 셔틀 51~60위안·2시간, 해발 2,977m. 2인 4박5일 약 163만 원.",
        "facts": [["구채구 비수기", "160위안 · 31,949원"], ["황룡 비수기", "60위안 · 11,981원"], ["2인 경비", "약 163만 원 · 항공 포함"]],
    },
    PR: {
        "hub": None, "regions": ["eu"], "tags": ["일정", "고대도시", "경비"], "stayRegions": [],
        "takeaway": "셍겐 무비자 90일, TGV 파리→아비뇽 2시간 40분·16유로~, 교황청 16유로, 아를 원형경기장 11유로, 폰 뒤 가르 무료, 뮈셈 11유로. 2인 4박5일 약 435만 원.",
        "facts": [["교황청+다리", "19.50유로 · 27,897원"], ["아를 원형경기장", "11유로 · 15,737원"], ["2인 경비", "약 435만 원 · 항공 포함"]],
    },
    PN: {
        "hub": None, "regions": ["sea"], "tags": ["일정", "역사", "경비"], "stayRegions": [],
        "takeaway": "e비자 36달러·e-Arrival Card 7일 전, 인천 직항 5시간 50분·왕복 591,344원, 공항버스 1,500리엘·택시 10~20달러, 왕궁 10달러, 뚜얼슬렝 5달러, 킬링필드 6달러, 캄폿 기차 07:00·10달러. 2인 3박4일 약 203만 원.",
        "facts": [["왕궁·은탑", "10달러 · 13,387원"], ["캄폿 기차", "10달러 · 13,387원"], ["2인 경비", "약 203만 원 · 항공 포함"]],
    },
    UL: {
        "hub": None, "regions": ["long"], "tags": ["일정", "자연", "경비"], "stayRegions": [],
        "takeaway": "ETA 20호주달러, 인천→시드니 10시간 20분·왕복 607,200원, 시드니→에어즈락 3시간·210,500원, 공원 3일권 38호주달러, 필드 오브 라이트 50호주달러, 사운즈 오브 실런스 295호주달러. 2인 4박5일 약 403만 원.",
        "facts": [["공원 3일권", "38호주달러 · 33,101원"], ["사운즈 오브 실런스", "295호주달러 · 256,969원"], ["2인 경비", "약 403만 원 · 항공 포함"]],
    },
    BG: {
        "hub": None, "regions": ["eu"], "tags": ["일정", "고대도시", "경비"], "stayRegions": [],
        "takeaway": "무비자 90일, 뮌헨 경유 16시간 32분·왕복 774,634원, 공항버스 72번 무료, 시내교통 무료, 테슬라 박물관 800디나르, 노비사드 Soko 38분·679디나르. 2인 3박4일 약 230만 원.",
        "facts": [["노비사드 기차", "679디나르 · 8,257원"], ["테슬라 박물관", "800디나르 · 9,728원"], ["2인 경비", "약 230만 원 · 항공 포함"]],
    },
}

BACK = {
    # 구채구
    "chengdu-3n4d-course-guide": [JZ],
    "china-chongqing-3n4d-guide": [JZ],
    "china-yunnan-lijiang-dali-4n5d-guide": [JZ],
    "china-visa-free-alipay-wechat-pay-guide": [JZ],
    "xian-terracotta-3n4d-guide": [JZ],
    "guilin-yangshuo-longji-3n4d-guide": [JZ],
    # 프로방스
    "nice-monaco-eze-cotedazur-3n4d-guide": [PR],
    "paris-4n5d-budget": [PR],
    "europe-train-eurail-vs-point": [PR],
    "europe-ees-etias-guide": [PR],
    "spain-barcelona-madrid": [PR],
    # 프놈펜
    "siem-reap-angkor-wat-3n4d-guide": [PN],
    "ho-chi-minh-3n4d-course-guide": [PN],
    "bangkok-3n4d-course": [PN],
    "hanoi-halong-3n4d-course": [PN],
    "luang-prabang-4n5d-guide": [PN],
    "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide": [PN],
    # 울룰루
    "sydney-4n5d-course": [UL],
    "melbourne-sydney-6n7d-guide": [UL],
    "australia-tasmania-hobart-cradle-4n5d-guide": [UL],
    "australia-perth-fremantle-rottnest-4n5d-guide": [UL],
    "cairns-great-barrier-reef-kuranda-3n4d-guide": [UL],
    "newzealand-south-island-queenstown-milford": [UL],
    # 베오그라드
    "montenegro-kotor-budva-durmitor-4n5d-guide": [BG],
    "dubrovnik-split-plitvice-croatia-course": [BG],
    "slovenia-ljubljana-bled-postojna-2n3d-guide": [BG],
    "budapest-3n4d-course-nightview-guide": [BG],
    "albania-tirana-berat-saranda-ksamil-4n5d-guide": [BG],
    # 공용
    "travel-insurance-guide": [PR, BG],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v130pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v130pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if len(item["desc"]) > 155:
            raise SystemExit(f"desc too long {item['slug']}: {len(item['desc'])}")
        if len(item["desc"]) < 120:
            raise SystemExit(f"desc too short {item['slug']}: {len(item['desc'])}")
        if len(item["seoTitle"]) > 70:
            raise SystemExit(f"seoTitle too long {item['slug']}: {len(item['seoTitle'])}")
        if len(item["faq"]) != 5:
            raise SystemExit(f"faq != 5 {item['slug']}")
        if item["slug"] in have:
            raise SystemExit(f"이미 있음: {item['slug']}")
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
        if prev_len <= 6 and len(rel) > 6:
            x["related"] = rel[:6]
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v130pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v130pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"guides {len(g['guides'])}편 · extra {len(e['guides'])}편")
    for s in (JZ, PR, PN, UL, BG):
        x = by[s]
        back = [r for r in x["related"] if s in (by[r].get("related") or [])]
        print(s, "related", len(x["related"]), "back", len(back), "desc", len(x["desc"]), "seo", len(x["seoTitle"]),
              "nav", len(x["navTitle"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
