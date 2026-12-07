#!/usr/bin/env python3
"""v100: 자연유입용 신규 가이드 5편(384→389)을 guides.json·guide_extra.json 에 넣고
기존 글과 양방향으로 잇는다.

    python3 tools/apply_v100_guides.py

주제 선정은 기존 384편의 슬러그·본문 키워드와 전수 대조해 겹치지 않는 것으로 골랐다.
(히로시마 3개 글에 언급만 있고 전용 글 없음 · 청두/루앙프라방 0건 · 주말 해외여행·시차 전용 글 없음)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-07"

NEW = [
    {
        "slug": "hiroshima-miyajima-2n3d-guide",
        "category": "일본",
        "navTitle": "히로시마·미야지마 2박3일 — 페리 200엔",
        "h1": "히로시마·미야지마, <em>2박 3일 교통·입장 7,670엔</em>",
        "seoTitle": "히로시마 미야지마 2박3일 2026 — 페리 200엔·평화기념관 200엔·로프웨이 2,000엔 | 트립픽",
        "dek": "인천에서 매일 직항이 뜨는 히로시마는 시내 하루, 미야지마 하루로 2박 3일이 맞습니다. 공항 리무진 1,500엔, JR 420엔, 페리 200엔+방문세 100엔, 평화기념관 200엔, 로프웨이 2,000엔까지 1인 7,670엔으로 계산했습니다.",
        "desc": "히로시마·미야지마 2박3일 총정리. 인천 직항 1시간45분, 리무진 1,500엔·50분, JR 420엔, 페리 200엔+방문세 100엔, 평화기념관 200엔, 신사 300엔, 로프웨이 2,000엔, 2인 100만~163만원. 2026-12-07 확인.",
        "keywords": "히로시마 여행, 미야지마, 이쓰쿠시마 신사, 히로시마 2박3일, 원폭돔, 평화기념자료관, 미센 로프웨이, 히로시마 공항 리무진, 히로덴, 미야지마 페리",
        "image": "images/v100/hiroshima-miyajima-2n3d-guide.jpg",
        "ogImage": "images/og/v100-hiroshima-og.jpg",
        "imageAlt": "미야지마 이쓰쿠시마 신사 앞 바다의 도리이",
        "imageCredit": "사진: Jakub Hałun / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["jp-esim-usimsa-3d", "cp-passport-reindeer", "cp-powerbank-spidy", "cp-adapter-nemotab"],
        "related": ["japan-shinkansen-jr-pass-guide", "osaka-kobe-nara-daytrip-guide",
                    "kyoto-2n3d-course-budget", "japan-ic-card",
                    "japan-small-cities-comparison", "japan-travel-tips-2026-essentials-guide"],
        "ctaTitle": "히로시마 항공·숙소 비교",
        "ctaText": "인천 직항과 오사카·후쿠오카 경유를 같은 날짜로 놓고, 공항에서 시내까지 50분을 포함해 계산하세요.",
        "fxNote": "2026-12-07 확인 · 히로시마현·JR서일본 · 100엔=820원",
        "faq": [
            ["히로시마는 2박 3일이면 충분한가요?",
             "시내 하루(원폭돔·평화기념공원·자료관), 미야지마 하루(신사·로프웨이), 마지막 날 반나절(히로시마성·슛케이엔)로 2박 3일이 맞습니다. 이와쿠니 긴타이쿄까지 넣으려면 하루를 더하세요."],
            ["인천에서 직항이 있나요?",
             "제주항공이 매일 2왕복 운항합니다. 아침 07:45 출발·09:30 도착 편이 첫날을 가장 길게 쓰고, 대한항공은 2026년 12월 23일부터 매일 1왕복을 넣습니다. 청주에서는 에어로케이가 뜹니다."],
            ["공항에서 시내까지 얼마인가요?",
             "히로시마역 신칸센구치행 리무진이 50분, 1,500엔입니다. 공항 첫차 7:20·막차 21:55이고, 시내에서 공항으로 가는 편은 5:55~19:00입니다. 숙소를 역 근처로 잡으면 짐 보관이 편합니다."],
            ["미야지마는 어떻게 가나요?",
             "히로시마역에서 JR 산요본선으로 미야지마구치까지 25분·420엔, 페리로 10분·200엔입니다. 섬에 들어갈 때 방문세 100엔이 운임에 붙습니다. 노면전차로 가면 60분 걸리지만 1일 승차승선권 1,000엔으로 전차·배·방문세를 한 번에 해결할 수 있습니다."],
            ["로프웨이는 언제 타야 하나요?",
             "상행 마지막이 16:00이라 오전에 신사를 보고 바로 타는 편이 안전합니다. 왕복 2,000엔이고 날씨가 나쁘면 운휴합니다. 11월 일부 주말·공휴일은 사전 예약제였고 12~1월은 지정일이 없습니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "chengdu-3n4d-course-guide",
        "category": "중국",
        "navTitle": "청두 3박4일 — 판다기지 55위안",
        "h1": "청두 3박 4일, <em>판다 55위안·무비자 30일</em>",
        "seoTitle": "청두 3박4일 2026 — 판다기지 55위안·무비자 30일·18호선 10위안·2인 경비 | 트립픽",
        "dek": "인천에서 4시간이면 닿는 청두는 판다기지 55위안, 지하철 18호선 10위안·33분, 시내 지하철 2위안부터입니다. 무비자는 2026년 12월 31일까지라 연말을 넘기는 일정은 출발 전에 다시 확인해야 합니다.",
        "desc": "청두 3박4일 총정리. 무비자 30일(~2026-12-31), 판다기지 55위안·14일 전 예약, 톈푸공항 18호선 10위안·33분, 지하철 3일권 50위안, 낙산대불 당일치기, 2인 58만~113만원. 2026-12-07 확인.",
        "keywords": "청두 여행, 청두 3박4일, 청두 판다기지, 판다기지 예약, 청두 무비자, 중국 무비자 30일, 톈푸공항 지하철, 낙산대불, 청두 훠궈, 청두 경비",
        "image": "images/v100/chengdu-3n4d-course-guide.jpg",
        "ogImage": "images/og/v100-chengdu-og.jpg",
        "imageAlt": "청두 판다 번식연구기지에서 대나무를 먹는 자이언트판다",
        "imageCredit": "사진: Colegota / Wikimedia Commons, CC BY-SA 2.5 es",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-adapter-nemotab", "cp-umbrella-crocodile", "cp-waterproof-sinji"],
        "related": ["china-visa-free-alipay-wechat-pay-guide", "beijing-3n4d-course",
                    "shanghai-2n3d-3n4d-course", "qingdao-2n3d-course",
                    "entry-immigration-guide", "travel-card-fees-comparison"],
        "ctaTitle": "청두 항공·숙소 비교",
        "ctaText": "톈푸 도착 직항과 경유를 같은 날짜로 놓고, 18호선 막차와 야간 도착을 포함해 계산하세요.",
        "fxNote": "2026-12-07 확인 · 판다기지 공식 · 1위안=201원",
        "faq": [
            ["청두는 비자가 필요한가요?",
             "한국 일반여권은 관광 목적으로 최대 30일 무비자입니다. 다만 이 조치는 2026년 12월 31일까지라서, 12월 말에 들어가 1월에 나오는 일정은 2027년 연장 발표를 확인해야 합니다. 입국 다음 날 0시부터 체류일을 셉니다."],
            ["판다기지는 어떻게 예약하나요?",
             "성인 55위안, 학생 27위안이고 60세 이상과 6세 이하(키 1.3m 미만)는 무료입니다. 전원 온라인 실명 예약으로 14일 전부터 살 수 있고 하루 8만 5천 명으로 제한합니다. 입장할 때 예약에 쓴 여권 원본을 확인합니다."],
            ["공항에서 시내까지 얼마나 걸리나요?",
             "톈푸공항에서 지하철 18호선 직행으로 청두남역까지 33분·10위안입니다. 06:00~23:30에 다니고, 23:20에 내리는 야간편은 막차와 겹치므로 24시간 공항버스 1호선(80분·밤 25위안)이나 택시(150~200위안)를 씁니다."],
            ["3박 4일이면 어디까지 가능한가요?",
             "판다기지 반나절, 인민공원·콴자이샹즈 반나절, 낙산대불 당일치기, 무후사·진리 야경이 기본입니다. 구채구나 아미산까지 넣으면 1박을 더해야 합니다."],
            ["2인 경비는 얼마인가요?",
             "항공을 빼고 숙소 3박 29만~41만 원, 입장료 8만~27만 원, 이동 7만~19만 원, 식비 14만~27만 원으로 58만~113만 원입니다. 인천 직항 왕복 35만 원대를 더하면 1인 64만~92만 원 선입니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "luang-prabang-4n5d-guide",
        "category": "동남아",
        "navTitle": "루앙프라방 4박5일 — 꽝시 10만킵",
        "h1": "루앙프라방 4박 5일, <em>비엔티안에서 열차 2시간</em>",
        "seoTitle": "루앙프라방 4박5일 2026 — 꽝시폭포 10만킵·새벽 탁발·비엔티안 열차·무비자 30일 | 트립픽",
        "dek": "루앙프라방은 인천 직항이 없습니다. 비엔티안까지 5시간 15분, 라오스–중국 철도로 2시간을 더 갑니다. 2026년 11월 15일부터 왕궁 20만·꽝시 10만·푸시 6만 킵으로 입장료가 올랐습니다.",
        "desc": "루앙프라방 4박5일. 무비자 30일·LDIF 신고, 비엔티안 직항 5시간15분+열차 2시간, 왕궁 20만·꽝시 10만·푸시 6만킵, 합승 툭툭 6만킵, 새벽 탁발 06:00, 2인 90만~160만원. 2026-12-07 확인.",
        "keywords": "루앙프라방 여행, 라오스 여행, 꽝시 폭포, 푸시산, 왕궁박물관, 새벽 탁발, 비엔티안 열차, 라오스 무비자, LDIF, 라오스 입장료",
        "image": "images/v100/luang-prabang-4n5d-guide.jpg",
        "ogImage": "images/og/v100-luangprabang-og.jpg",
        "imageAlt": "루앙프라방 꽝시 폭포의 옥빛 물웅덩이",
        "imageCredit": "사진: Basile Morin / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-passport-reindeer", "cp-powerbank-spidy", "cp-adapter-nemotab", "cp-washbag-bromi", "cp-waterproof-sinji"],
        "related": ["entry-immigration-guide", "visa-free-stay-duration-guide",
                    "bangkok-3n4d-course", "danang-hoian-3n5d",
                    "southeast-asia-gift-list", "travel-card-fees-comparison"],
        "ctaTitle": "비엔티안·루앙프라방 항공 비교",
        "ctaText": "인천–비엔티안 직항과 하노이·방콕 경유를 같은 날짜로 놓고, 열차 2시간을 포함해 계산하세요.",
        "fxNote": "2026-12-07 확인 · 라오스 이민국·루앙프라방 관광청 · 1,000킵=59원",
        "faq": [
            ["라오스는 무비자인가요?",
             "한국 일반여권은 관광 목적으로 30일까지 무비자입니다. 여권 잔여 유효기간이 6개월 이상이어야 하고, 무비자는 연장되지 않습니다. 30일을 넘기면 출국 때 1일 10달러 과태료를 냅니다."],
            ["LDIF는 무엇인가요?",
             "종이 입국카드를 대신하는 온라인 입출국 신고입니다. 도착 3일 이내와 출발 3일 이내에 immigration.gov.la에서 각각 작성하고 QR을 저장합니다. 무료이고, 결제를 요구하는 사이트는 대행입니다."],
            ["인천에서 어떻게 가나요?",
             "직항은 비엔티안까지 5시간 15분이고, 거기서 라오스–중국 철도로 루앙프라방까지 2시간입니다. 하노이·방콕·치앙마이를 거쳐 루앙프라방공항으로 바로 들어가는 방법도 있습니다."],
            ["입장료가 얼마인가요?",
             "2026년 11월 15일부터 왕궁박물관 20만 킵, 꽝시 폭포 10만 킵, 푸시산 6만 킵, 왓시엥통 6만 킵입니다. 이전에는 각각 6만·6만·3만·3만 킵이었습니다."],
            ["새벽 탁발은 몇 시인가요?",
             "11월~2월 06:00~07:00, 3월~10월 05:30~06:30입니다. 5m 이상 떨어져 조용히 보고, 플래시를 끄고, 승려에게 손대지 않습니다. 어깨와 무릎을 가리는 옷을 입으세요."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "weekend-overseas-trip-guide",
        "category": "준비물·경비",
        "navTitle": "주말 해외여행 — 금요일 밤 출발",
        "h1": "주말 해외여행, <em>금요일 20:55에 뜨는 도시</em>",
        "seoTitle": "주말 해외여행 2026 — 금요일 밤 출발 2박3일·1박2일 도시 5곳 비교 | 트립픽",
        "dek": "연차 없이 다녀오려면 금요일 저녁 출발편과 일요일 늦은 귀국편이 실제로 있어야 합니다. 오사카 20:55, 타이베이 22:55, 홍콩 21:50, 다낭 23:55, 후쿠오카는 1박 2일이 맞습니다.",
        "desc": "주말 해외여행 총정리. 오사카 20:55·타이베이 22:55·홍콩 21:50·다낭 23:55 출발, 공항→시내 5~50분, 2박3일 1인 35만~82만원, 일요일 귀국편과 월요일 출근 계산. 2026-12-07 확인.",
        "keywords": "주말 해외여행, 금요일 밤 출발, 연차 없이 해외여행, 1박2일 해외여행, 2박3일 해외여행, 밤도깨비 여행, 오사카 주말여행, 타이베이 주말여행, 다낭 주말여행, 후쿠오카 1박2일",
        "image": "images/v100/weekend-overseas-trip-guide.jpg",
        "ogImage": "images/og/v100-weekend-og.jpg",
        "imageAlt": "하카타 나카스의 야타이 포장마차",
        "imageCredit": "사진: Nesnad / Wikimedia Commons, CC BY 4.0",
        "toolHub": "fukuoka",
        "tours": [],
        "essentials": ["jp-esim-usimsa-3d", "tw-esim-usimsa-3d", "vn-esim-usimsa-3d", "cp-carrier-botn-20", "cp-neckpillow-rango"],
        "related": ["fukuoka-2n3d-budget-course-guide", "osaka-3d-package",
                    "taipei-3n4d-course-budget", "hongkong-macau-3n4d-course",
                    "airport-arrival-city-transfer-guide", "airline-seat-selection-tips-guide"],
        "ctaTitle": "금요일 밤 항공권 비교",
        "ctaText": "출발일을 금요일로 놓고, 20시 이후 출발편과 일요일 23시 이후 귀국편을 한 화면에서 비교하세요.",
        "fxNote": "2026-12-07 확인 · 항공사 시간표·공항 안내 · 100엔=820원",
        "faq": [
            ["금요일 퇴근 후 바로 갈 수 있는 도시는?",
             "오사카(20:55), 타이베이(22:55·00:30), 홍콩(21:50), 다낭(23:55)입니다. 후쿠오카는 인천발 가장 늦은 편이 18시 40분경이라 퇴근 후에는 어렵고, 토요일 아침 출발 1박 2일에 맞습니다. 시각은 시즌마다 바뀝니다."],
            ["2박 3일과 1박 2일 중 무엇이 나은가요?",
             "금요일 밤 이동을 감당할 수 있으면 2박 3일이 현지 시간이 반나절 더 많습니다. 토요일에 테마파크·투어 예약이 있거나 체력이 걱정되면 1박 2일이 낫습니다."],
            ["월요일 출근에 무리가 없나요?",
             "일요일 21시 이전 출발편이면 자정 전후 인천에 닿습니다. 23시대 출발편은 월요일 01~02시 도착이라 다음 날이 힘듭니다. 월요일 오전 일정이 중요하면 21시 이전 귀국을 고르세요."],
            ["짐은 얼마나 챙기나요?",
             "1박 2일은 배낭 하나, 2박 3일은 20인치 기내 캐리어 하나면 충분합니다. 위탁 수하물을 부치면 공항 도착 시간이 30분 더 필요하고 현지에서 짐 찾는 시간도 붙습니다."],
            ["항공권은 얼마인가요?",
             "2박 3일 기준 오사카·타이베이 왕복 18만~38만 원, 홍콩 25만~45만 원, 다낭 28만~48만 원입니다. 숙소 2박을 더하면 1인 35만~82만 원 선입니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "jet-lag-adjustment-3day-plan-guide",
        "category": "준비물·경비",
        "navTitle": "시차 적응 3일 플랜 — 유럽 8시간",
        "h1": "시차 적응, <em>출발 3일 전부터 30분씩</em>",
        "seoTitle": "시차 적응 방법 2026 — 유럽 8시간·뉴욕 14시간, 출발 3일 플랜과 첫날 24시간 | 트립픽",
        "dek": "몸의 하루 주기는 한 번에 1시간씩만 옮겨갑니다. 파리 8시간은 5~6일, 뉴욕 14시간은 7~10일 걸립니다. 출발 3일 전부터 30분씩 당기고, 도착 후 아침 햇빛 30분과 21시 취침이 핵심입니다.",
        "desc": "시차 적응 3일 플랜. 방콕 -2시간·파리 -8·런던 -9·뉴욕 -14·하와이 -19, 동쪽이 더 힘든 이유, 출발 전 30분씩 조정, 기내 수면, 도착 첫날 24시간, 귀국 후 3일. 2026-12-07.",
        "keywords": "시차 적응, 시차 적응 방법, 유럽 여행 시차, 미국 여행 시차, 뉴욕 시차, 파리 시차, 하와이 시차, 비행기 시차, 멜라토닌, 낮잠",
        "image": "images/v100/jet-lag-adjustment-3day-plan-guide.jpg",
        "ogImage": "images/og/v100-jetlag-og.jpg",
        "imageAlt": "비행기 창밖으로 보이는 일출",
        "imageCredit": "사진: Jyoti Chiring / Wikimedia Commons, CC BY 4.0",
        "toolHub": None,
        "tours": [],
        "essentials": ["cp-sleepmask-slipfit", "cp-neckpillow-rango", "cp-powerbank-spidy", "cp-passport-reindeer"],
        "related": ["europe-ees-etias-guide", "new-york-4n5d-course-budget",
                    "paris-4n5d-budget", "travel-packing-minimalist-checklist-guide",
                    "airline-seat-selection-tips-guide", "travel-medication-rules-guide"],
        "ctaTitle": "장거리 항공권 비교",
        "ctaText": "같은 날짜의 낮 출발·밤 출발을 놓고, 도착 시각과 첫날 밤 수면까지 계산해 고르세요.",
        "fxNote": "2026-12-07 확인 · 표준시차 · 수면 위생 권고",
        "faq": [
            ["시차는 왜 동쪽으로 갈 때 더 힘든가요?",
             "몸의 하루 주기가 24시간보다 조금 길어서 뒤로 미루는 것(서쪽)이 앞으로 당기는 것(동쪽)보다 쉽습니다. 유럽·미주로 갈 때 하루가 짧아지는 방향이라 적응이 더디고, 동남아처럼 1~2시간 차이는 거의 느껴지지 않습니다."],
            ["3박 4일 여행이면 적응해야 하나요?",
             "동쪽으로 3박 이하라면 완전히 맞추기보다 한국 시간을 유지하는 편이 나을 수 있습니다. 적응했다가 다시 돌아오는 비용이 더 크기 때문입니다. 5박 이상이면 하루 1시간씩 당기는 계획을 세우세요."],
            ["도착 첫날 낮잠은 안 되나요?",
             "오후 3시 이전에 20분 이내로만 자면 괜찮습니다. 1~2시간 자면 밤 잠이 밀려 첫날 밤을 새우기 쉽습니다. 3시 이후에는 참고, 밤 21~22시에 자는 것이 좋습니다."],
            ["멜라토닌을 먹어도 되나요?",
             "국내에서는 처방이 필요한 경우가 있고 복용 중인 약과 상호작용이 있습니다. 여행 전에 의사·약사와 상의하고, 임의로 용량을 정하지 마세요. 이 글은 복용을 권하지 않습니다."],
            ["돌아온 뒤 며칠이나 걸리나요?",
             "서쪽에서 돌아오면 2~3일, 동쪽에서 오면 1~2일이면 대체로 돌아옵니다. 귀국 다음 날 중요한 일이 있으면 첫날 밤은 6~7시간만 자고 다음 날 아침 햇빛으로 당기는 편이 낫습니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "hiroshima-miyajima-2n3d-guide": {
        "hub": None, "regions": ["jp"], "tags": ["일정", "교통"],
        "stayRegions": [],
        "takeaway": "인천 직항으로 2박 3일. 공항 리무진 1,500엔, JR 420엔, 페리 200엔+방문세 100엔, 평화기념관 200엔, 신사 300엔, 로프웨이 2,000엔으로 1인 7,670엔입니다.",
        "facts": [["교통·입장", "1인 7,670엔"], ["미야지마", "JR 25분+페리 10분"]],
    },
    "chengdu-3n4d-course-guide": {
        "hub": None, "regions": ["cn"], "tags": ["일정", "입장권"],
        "stayRegions": [],
        "takeaway": "무비자는 2026년 12월 31일까지 30일. 판다기지 55위안은 14일 전부터 실명 예약이고, 톈푸공항에서 18호선으로 33분·10위안입니다.",
        "facts": [["판다기지", "55위안 · 08:00"], ["공항→시내", "10위안 · 33분"]],
    },
    "luang-prabang-4n5d-guide": {
        "hub": None, "regions": ["sea"], "tags": ["일정", "입장권"],
        "stayRegions": [],
        "takeaway": "인천→비엔티안 5시간 15분, 열차 2시간이면 루앙프라방입니다. 11월 15일부터 왕궁 20만·꽝시 10만·푸시 6만 킵이고, 탁발은 06:00~07:00입니다.",
        "facts": [["꽝시 폭포", "10만킵 · 08:00"], ["탁발", "06:00~07:00"]],
    },
    "weekend-overseas-trip-guide": {
        "hub": "fukuoka", "regions": ["jp", "tw", "hk", "vn"], "tags": ["일정", "경비"],
        "stayRegions": [],
        "takeaway": "금요일 20:55 오사카, 22:55 타이베이, 21:50 홍콩, 23:55 다낭. 1박 2일은 후쿠오카가 맞고, 2박 3일은 1인 35만~82만 원입니다.",
        "facts": [["오사카", "20:55 출발"], ["후쿠오카", "1시간 20분"]],
    },
    "jet-lag-adjustment-3day-plan-guide": {
        "hub": None, "regions": ["etc"], "tags": ["준비", "건강"],
        "stayRegions": [],
        "takeaway": "파리 8시간·뉴욕 14시간·하와이 19시간. 출발 3일 전부터 30분씩 당기고, 도착 후 아침 햇빛 30분과 21~22시 취침이 핵심입니다.",
        "facts": [["파리", "-8시간 · 5~6일"], ["뉴욕", "-14시간 · 7~10일"]],
    },
}

BACK = {
    "japan-shinkansen-jr-pass-guide": ["hiroshima-miyajima-2n3d-guide"],
    "osaka-kobe-nara-daytrip-guide": ["hiroshima-miyajima-2n3d-guide"],
    "kyoto-2n3d-course-budget": ["hiroshima-miyajima-2n3d-guide"],
    "japan-small-cities-comparison": ["hiroshima-miyajima-2n3d-guide"],
    "japan-travel-tips-2026-essentials-guide": ["hiroshima-miyajima-2n3d-guide"],
    "china-visa-free-alipay-wechat-pay-guide": ["chengdu-3n4d-course-guide"],
    "beijing-3n4d-course": ["chengdu-3n4d-course-guide"],
    "shanghai-2n3d-3n4d-course": ["chengdu-3n4d-course-guide"],
    "qingdao-2n3d-course": ["chengdu-3n4d-course-guide"],
    "entry-immigration-guide": ["luang-prabang-4n5d-guide", "chengdu-3n4d-course-guide"],
    "visa-free-stay-duration-guide": ["luang-prabang-4n5d-guide"],
    "bangkok-3n4d-course": ["luang-prabang-4n5d-guide"],
    "fukuoka-2n3d-budget-course-guide": ["weekend-overseas-trip-guide"],
    "osaka-3d-package": ["weekend-overseas-trip-guide"],
    "taipei-3n4d-course-budget": ["weekend-overseas-trip-guide"],
    "hongkong-macau-3n4d-course": ["weekend-overseas-trip-guide"],
    "airport-arrival-city-transfer-guide": ["weekend-overseas-trip-guide"],
    "new-york-4n5d-course-budget": ["jet-lag-adjustment-3day-plan-guide"],
    "paris-4n5d-budget": ["jet-lag-adjustment-3day-plan-guide"],
    "airline-seat-selection-tips-guide": ["jet-lag-adjustment-3day-plan-guide"],
    "travel-medication-rules-guide": ["jet-lag-adjustment-3day-plan-guide"],
}

HUB_ADD = {
    "fukuoka": ["weekend-overseas-trip-guide"],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v100pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v100pre")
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
    if not (DATA / "guide_extra.json.bak-v100pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v100pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if HUB_ADD:
        if not (DATA / "city_hubs.json.bak-v100pre").exists():
            shutil.copy2(hp, DATA / "city_hubs.json.bak-v100pre")
        h = json.loads(hp.read_text(encoding="utf-8"))
        for city in h["cities"]:
            add = HUB_ADD.get(city["slug"]) or []
            guides = city.setdefault("guides", [])
            for slug in add:
                if slug in guides:
                    guides.remove(slug)
                guides.insert(0, slug)
        hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    for x in g["guides"][-5:]:
        print("  ·", x["slug"], "| related", len(x["related"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
