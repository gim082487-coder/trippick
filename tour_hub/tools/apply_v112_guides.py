#!/usr/bin/env python3
"""v112: 신규 가이드 5편(444→449)을 guides.json·guide_extra.json 에 넣고 기존 글과 양방향으로 잇는다.

    python3 tools/apply_v112_guides.py

주제(기존 444편에 같은 주제 전용 글 0건 확인):
  · 니스·모나코·에즈 3박4일 — 남프랑스 전용 글은 파리 중심
  · 뉴질랜드 북섬 4박5일 — 기존 뉴질랜드 글은 남섬(퀸스타운·밀포드)뿐
  · 시카고 3박4일 — 미주 글은 뉴욕·LA·밴쿠버뿐
  · 더블린·모허 절벽 3박4일 — 아일랜드 전용 글 0건
  · 헬싱키·탈린 2박3일 — 핀란드·에스토니아 전용 글 0건(북유럽 글은 코펜하겐·스톡홀름)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-12"

NEW = [
    {
        "slug": "nice-monaco-eze-cotedazur-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "니스·모나코·에즈 3박4일 — 기차 6.10",
        "h1": "남프랑스 3박4일, <em>기차로 모나코</em>까지",
        "seoTitle": "니스·모나코·에즈 3박4일 — 기차 6.10·에즈 정원 10유로·교통패스 | 트립픽",
        "dek": "니스 1회 1.70유로, 모나코 기차 6.10유로, 에즈 정원 10유로입니다. 해양박물관은 온라인 20.50유로, 카지노 관람은 20유로이고 왕궁은 겨울에 닫습니다.",
        "desc": "니스·모나코·에즈 3박4일 정리. 트램 1.70·공항 왕복 10, 모나코 기차 6.10(20분), 에즈 정원 10, 해양박물관 20.50, 카지노 20, 1인 현지 예산까지 2026-12-12 확인.",
        "keywords": "니스 3박4일, 니스 모나코 기차 요금, 에즈 마을 가는 법, 에즈 엑조틱 가든 입장료, 모나코 해양박물관 가격, 모나코 카지노 입장료, 남프랑스 교통패스, Lignes d'Azur 1일권",
        "image": "images/v112/nice-monaco-eze-cotedazur-3n4d-guide.jpg",
        "ogImage": "images/og/v112-nice-og.jpg",
        "imageAlt": "에즈 마을과 지중해 해안",
        "imageCredit": "사진: Spike / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "paris",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-powerbank-spidy", "cp-passport-reindeer"],
        "related": [
            "paris-metro-navigo-guide", "paris-4n5d-budget", "europe-ees-etias-guide",
            "europe-pickpocket-tax-refund-guide", "rome-vatican-colosseum-booking-guide",
            "europe-train-eurail-vs-point",
        ],
        "ctaTitle": "남프랑스 3박",
        "ctaText": "니스에 3박을 두고 모나코는 기차로, 에즈는 82번 버스로 다녀오세요. 공항은 아에로 왕복권 10유로를 따로 챙깁니다.",
        "fxNote": "2026-12-12 확인 · Lignes d'Azur·TER Sud PACA(ZOU!)·jardinexotique-eze.fr·musee.oceano.org·montecarlosbm.com 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["니스 공항에서 시내까지 얼마인가요?",
             "트램 L2로 편도 1.70유로, 25~30분입니다. 다만 공항 자판기에서는 1회권을 팔지 않고 공항 전용 왕복권(10유로)만 팝니다. 시내에서 카드를 사서 충전해 두면 편도 1.70유로로 공항까지 갈 수 있습니다."],
            ["모나코는 기차와 버스 중 무엇이 낫나요?",
             "기차가 6.10유로·20분으로 버스(2.50유로·약 50분)보다 두 배 이상 빠릅니다. 하루에 여러 번 오가거나 2인 이상이면 ZOU! 말랭 카드(연 20유로)로 4.30유로까지 내려갑니다. 버스는 해안 도로 풍경을 보려는 경우에만 권합니다."],
            ["에즈 마을은 어떻게 가나요?",
             "니스 바우반에서 82번 버스로 30분, 요금은 1.70유로입니다. 하루 8회(일요일 13회)로 배차가 뜸하니 내릴 때 돌아오는 시간을 확인하세요. 마지막 차가 19시대라 오후 늦게 올라가면 발이 묶입니다."],
            ["모나코 왕궁은 12월에 볼 수 있나요?",
             "내부 관람은 안 됩니다. 왕궁은 2026년 10월 15일부터 겨울 휴관이고 보통 3월 말에 다시 엽니다. 대신 매일 11시 55분 위병 교대식은 광장에서 무료로 볼 수 있고, 해양박물관은 연중 운영합니다."],
            ["에즈 정원과 모나코 해양박물관 요금은요?",
             "에즈 엑조틱 가든은 성인 10유로(2026년 인상), 12~17세·학생 6유로, 12세 미만 무료이고 겨울에는 16:30에 닫습니다. 모나코 해양박물관은 온라인 20.50유로, 현장 22.50유로이며 수족관 공사 중이라 일부 구역이 닫혀 있습니다."],
        ],
    },
    {
        "slug": "newzealand-north-island-auckland-rotorua-guide",
        "category": "유럽·장거리",
        "navTitle": "뉴질랜드 북섬 4박5일 — 홉비튼 130",
        "h1": "북섬 4박5일, <em>홉비튼과 간헐천</em>을 한 줄로",
        "seoTitle": "뉴질랜드 북섬 4박5일 — 홉비튼 130·와이토모 85·NZeTA 117 | 트립픽",
        "dek": "NZeTA는 117뉴질랜드달러, 홉비튼 130, 와이토모 85, 티푸이아 105입니다. 오클랜드 공항은 SkyBus가 없어져 AirportLink 6.50달러로 들어옵니다.",
        "desc": "뉴질랜드 북섬 4박5일 정리. NZeTA 117, 홉비튼 130, 와이토모 85, 티푸이아 105, 와이오타푸 49, 인터시티 25~60, 공항 6.50, 1인 예산까지 2026-12-12 확인.",
        "keywords": "뉴질랜드 북섬 4박5일, 홉비튼 입장료 130, 와이토모 글로우웜 가격, NZeTA 비용 117, 로토루아 티푸이아 요금, 와이오타푸 입장료, 오클랜드 공항 버스 6.50, 인터시티 오클랜드 로토루아",
        "image": "images/v112/newzealand-north-island-auckland-rotorua-guide.jpg",
        "ogImage": "images/og/v112-nz-og.jpg",
        "imageAlt": "홉비튼 영화 세트의 호빗 굴",
        "imageCredit": "사진: lumoplank / Wikimedia Commons, CC0",
        "toolHub": "sydney",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-neckpillow-rango", "cp-powerbank-spidy"],
        "related": [
            "newzealand-south-island-queenstown-milford", "melbourne-sydney-6n7d-guide",
            "jet-lag-adjustment-3day-plan-guide", "overseas-rental-car-deposit-insurance-guide",
            "sydney-australia-travel-tips-essentials-guide", "international-driving-permit-guide",
        ],
        "ctaTitle": "북섬 4박",
        "ctaText": "홉비튼과 와이토모는 시간 지정 예약이 필수입니다. 오클랜드 2박·로토루아 2박으로 나누고, 2일차에 두 곳을 한 번에 지나세요.",
        "fxNote": "2026-12-12 확인 · immigration.govt.nz·hobbitontours.com·waitomo.com·tepuia.com·skylineauckland·AT 기준 · 1뉴질랜드달러 = 734원",
        "faq": [
            ["NZeTA는 얼마이고 어떻게 신청하나요?",
             "앱으로 신청하면 17뉴질랜드달러에 방문자보전세(IVL) 100달러가 붙어 총 117달러, 홈페이지로 하면 123달러입니다. 2년 유효하고 한 번 방문에 최대 3개월 체류할 수 있습니다. 거절되면 환불되지 않습니다."],
            ["오클랜드 공항에서 시내까지 어떻게 가나요?",
             "AirportLink 버스로 푸히누이 역에 간 뒤 기차로 갈아타면 3존 요금 6.50달러입니다. 버스는 04:30~00:40에 10분 간격입니다. 짐이 많으면 스카이시티까지 직행하는 SkyDrive 코치(22달러)를 타세요. 예전 SkyBus는 운행이 끝났습니다."],
            ["홉비튼과 와이토모를 하루에 다 볼 수 있나요?",
             "렌터카나 당일 투어가 있으면 가능합니다. 홉비튼 2시간 30분, 마타마타에서 와이토모까지 1시간 30분이라 오전 9~10시 홉비튼, 오후 3~4시 와이토모로 잡으면 로토루아에 저녁 6시 전후 도착합니다. 대중교통만으로는 어렵습니다."],
            ["로토루아에서 꼭 봐야 할 곳은요?",
             "티푸이아 테라 투어(성인 105달러, 90분)와 와이오타푸(성인 49달러)입니다. 와이오타푸의 레이디 녹스 간헐천은 매일 10:15에 터지고 본 공원에서 차로 5분 떨어진 별도 주차장에서 봅니다."],
            ["4박5일 현지 예산은 얼마인가요?",
             "항공을 빼고 입장·교통만 1인 582뉴질랜드달러(약 43만 원)입니다. 숙소 4박과 식비를 더하면 130만~170만 원입니다. 12월 말~1월 초는 뉴질랜드 여름 방학이라 숙소와 투어가 가장 비쌉니다."],
        ],
    },
    {
        "slug": "chicago-3n4d-architecture-citypass-guide",
        "category": "미주",
        "navTitle": "시카고 3박4일 — 시티패스 144달러",
        "h1": "시카고 3박4일, <em>패스 144달러</em>의 손익",
        "seoTitle": "시카고 3박4일 — 시티패스 144·스카이덱 32·건축 크루즈 39 | 트립픽",
        "dek": "시티패스는 144달러로 5곳, 개별로 사면 190달러가 넘습니다. 오헤어 블루라인은 5달러이고 1일권 5달러를 사면 할증이 사라집니다.",
        "desc": "시카고 3박4일 정리. 시티패스 144(5곳·9일), 스카이덱 32, 아트인스티튜트 32, 필드 30, 건축 크루즈 39, 블루라인 5, 1인 예산까지 2026-12-12 확인.",
        "keywords": "시카고 3박4일, 시카고 시티패스 가격 144, 스카이덱 입장료 32, 시카고 건축 크루즈 39, 아트인스티튜트 32, 오헤어 블루라인 5달러, CTA 1일권, 시카고 여행 경비",
        "image": "images/v112/chicago-3n4d-architecture-citypass-guide.jpg",
        "ogImage": "images/og/v112-chicago-og.jpg",
        "imageAlt": "시카고강 건축 크루즈",
        "imageCredit": "사진: Roy Luck / Wikimedia Commons, CC BY 2.0",
        "toolHub": "newyork",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-umbrella-crocodile", "cp-passport-reindeer"],
        "related": [
            "new-york-4n5d-course-budget", "newyork-summit-edge-top-of-the-rock-guide",
            "us-b1b2-visa-interview-guide", "us-esta-application-guide",
            "la-las-vegas-grand-canyon-course", "travel-card-fees-comparison",
        ],
        "ctaTitle": "시카고 3박",
        "ctaText": "전망대·미술관·박물관을 3곳 이상 볼 계획이면 시티패스가 정가보다 40달러 이상 쌉니다. 예약이 필요한 곳이 많으니 사자마자 날짜를 잡으세요.",
        "fxNote": "2026-12-12 확인 · transitchicago.com·citypass.com·theskydeck.com·artic.edu·fieldmuseum.org·shorelinesightseeing.com 기준 · 1달러 = 1,335.11원",
        "faq": [
            ["시티패스를 사는 게 이득인가요?",
             "5곳을 다 볼 계획이면 확실히 이득입니다. 시티패스 144달러에 비해 개별 정가 합계는 190달러를 넘습니다. 3곳만 본다면 C3(109달러)가 맞고, 건축 크루즈와 산책만 한다면 패스 없이 1일 교통권 5달러로 충분합니다."],
            ["오헤어에서 시내까지 얼마인가요?",
             "블루라인으로 5달러(오헤어 승차 할증), 40~45분이고 24시간 운행합니다. 1일권 5달러를 사면 할증이 적용되지 않아 그날 여러 번 탈 계획이면 이득입니다. 택시는 평균 50달러 안팎입니다."],
            ["건축 크루즈는 12월에도 운항하나요?",
             "운항합니다. 다만 11월 1일~4월 15일에는 60분 클래식 코스(성인 39달러)만 운행하고, 75분 시그니처(46달러)는 봄~가을에만 있습니다. 겨울에는 실내 좌석이 인기라 일찍 타는 편이 좋습니다."],
            ["전망대는 스카이덱과 360시카고 중 어디가 낫나요?",
             "스카이덱이 412m로 더 높고 유리 발코니(더 레지)가 있으며 32달러부터입니다. 360시카고는 94층 314m에서 호수를 정면으로 보지만 59달러로 더 비쌉니다. 시티패스에는 둘 다 포함되지만 둘 중 하나만 고를 수 있습니다."],
            ["12월 시카고는 얼마나 추운가요?",
             "낮에도 영하 가까이 떨어지는 날이 많고 미시간호 바람 때문에 체감이 더 춥습니다. 패딩·장갑·모자를 준비하고, 해가 16시 30분 전후로 지므로 전망대는 16시에 올라가 낮과 야경을 함께 보세요."],
        ],
    },
    {
        "slug": "ireland-dublin-cliffs-of-moher-3n4d-guide",
        "category": "유럽·장거리",
        "navTitle": "더블린·모허 절벽 3박4일 — 투어 75",
        "h1": "더블린 3박4일, <em>절벽은 투어로</em>",
        "seoTitle": "더블린·모허 절벽 3박4일 — 켈스의 서 21.50·절벽 투어 75 | 트립픽",
        "dek": "켈스의 서 21.50유로, 기네스 24유로, 모허 절벽 투어 75유로입니다. 절벽은 대중교통 당일치기가 어려워 코치 투어가 사실상 유일합니다.",
        "desc": "더블린·모허 절벽 3박4일 정리. 켈스의 서 21.50, 기네스 24, 절벽 투어 75, 온라인 8·게이트 15, 리프 8·18·24, 공항버스 9, 1인 예산까지 2026-12-12 확인.",
        "keywords": "더블린 3박4일, 모허 절벽 투어 가격 75, 켈스의 서 입장료 21.50, 기네스 스토어하우스 24, 더블린 공항버스 9유로, 리프 방문자 카드, 모허 절벽 온라인 예약, 아일랜드 여행 경비",
        "image": "images/v112/ireland-dublin-cliffs-of-moher-3n4d-guide.jpg",
        "ogImage": "images/og/v112-ireland-og.jpg",
        "imageAlt": "모허 절벽과 대서양",
        "imageCredit": "사진: Berthold Werner / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "london",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-umbrella-crocodile", "cp-passport-reindeer"],
        "related": [
            "london-4n5d-course-budget", "uk-eta-application-guide",
            "edinburgh-scotland-highlands-3n4d-guide", "europe-ees-etias-guide",
            "europe-christmas-market-winter-course", "europe-pickpocket-tax-refund-guide",
        ],
        "ctaTitle": "더블린 3박",
        "ctaText": "절벽 투어는 둘째 날에 넣으세요. 하루가 통째로 비기 때문에 첫날이나 마지막 날에 두면 비행 시간과 부딪힙니다.",
        "fxNote": "2026-12-12 확인 · cliffsofmoher.ie·visittrinity.ie·guinness-storehouse.com·leapcard.ie·dublinexpress.ie·wildrovertours.com 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["모허 절벽은 대중교통으로 갈 수 있나요?",
             "당일치기는 사실상 어렵습니다. 더블린에서 버스를 두세 번 갈아타야 하고 4시간 이상 걸립니다. 성인 75유로 코치 투어가 절벽 입장료를 포함해 가장 현실적이고, 절벽에서 90분~2시간을 줍니다."],
            ["절벽 입장료는 온라인과 현장이 다른가요?",
             "다릅니다. 현장 게이트는 성인 15유로, 온라인 예약은 시간대에 따라 8유로부터입니다. 온라인권은 2시간 관람 기준이고 주차·전시관·오브라이언 탑이 포함됩니다. 오전 8~11시와 16시 이후가 비수기 요금입니다."],
            ["켈스의 서는 예약해야 하나요?",
             "시간 지정 입장이라 예약을 강력히 권합니다. 성인 21.50유로부터이고 날짜·시간별로 가격이 달라집니다. 90분 코스로 켈스의 서 원본과 롱룸 도서관을 봅니다. 화요일이나 마감 시간은 공식 사이트에서 확인하세요."],
            ["기네스 스토어하우스는 얼마인가요?",
             "성인 24유로부터이고 한산한 오전 시간대는 21유로대까지 내려갑니다. 현장 구매는 2유로 비쌉니다. 90분 코스로 7층 전시를 보고 그래비티 바에서 맥주 한 잔을 받습니다. 4세 이하는 무료입니다."],
            ["더블린 시내 교통은 어떻게 사나요?",
             "리프 방문자 카드가 24시간 8유로, 72시간 18유로, 168시간 24유로이고 버스·루아스·DART를 무제한으로 탑니다. 하루 2회 정도만 타면 일반 리프 카드(90분 2유로, 하루 6유로 상한)가 낫습니다."],
        ],
    },
    {
        "slug": "helsinki-tallinn-ferry-2n3d-guide",
        "category": "유럽·장거리",
        "navTitle": "헬싱키·탈린 2박3일 — 페리 22유로",
        "h1": "헬싱키·탈린 2박3일, <em>배로 두 나라</em>",
        "seoTitle": "헬싱키·탈린 2박3일 — 페리 22·HSL 4.50·탈린 카드 43 | 트립픽",
        "dek": "헬싱키 공항은 ABC 4.50유로, 페리는 왕복 22유로부터입니다. 에케뢰 09:00~18:30이면 탈린에서 7시간 15분을 쓸 수 있습니다.",
        "desc": "헬싱키·탈린 2박3일 정리. HSL AB 3.30·공항 4.50, 페리 편도 15·당일왕복 12~22, 탈린 카드 43, 바다비행기항구 22, 1인 예산까지 2026-12-12 확인.",
        "keywords": "헬싱키 탈린 2박3일, 헬싱키 탈린 페리 가격, 에케뢰 라인 시간표, HSL 공항 기차 4.50, 탈린 카드 43유로, 헬싱키 대성당 입장료, 바다비행기 항구 22, 핀란드 에스토니아 여행",
        "image": "images/v112/helsinki-tallinn-ferry-2n3d-guide.jpg",
        "ogImage": "images/og/v112-helsinki-og.jpg",
        "imageAlt": "헬싱키 상원광장과 대성당",
        "imageCredit": "사진: JIP / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "amsterdam",
        "tours": [],
        "essentials": ["cp-adapter-nemotab", "cp-neckpillow-rango", "cp-powerbank-spidy"],
        "related": [
            "nordic-copenhagen-stockholm-6n8d-guide", "europe-christmas-market-winter-course",
            "europe-ees-etias-guide", "europe-train-eurail-vs-point",
            "nordic-iceland-aurora-ringroad", "jet-lag-adjustment-3day-plan-guide",
        ],
        "ctaTitle": "헬싱키·탈린 2박",
        "ctaText": "헬싱키 1박·탈린 1박으로 나누고, 둘째 날 09:00 에케뢰 페리를 타면 탈린에서 7시간 15분이 남습니다. 마지막 날 비행기는 20시 이후로 잡으세요.",
        "fxNote": "2026-12-12 확인 · hsl.fi·eckeroline.fi·tallink.com·vikingline.com·visittallinn.ee·helsingintuomiokirkko.fi 기준 · 1유로 = 1,472.04원",
        "faq": [
            ["헬싱키에서 탈린까지 배로 얼마나 걸리나요?",
             "탈링크 2시간, 에케뢰 2시간 15분, 바이킹 2시간 30분입니다. 탈링크는 07:30·10:30에 출발해 탈린에서 최대 13시간을 쓸 수 있고, 에케뢰는 09:00 출발·18:30 귀항으로 7시간 15분입니다."],
            ["페리 요금은 얼마인가요?",
             "도보 승객 편도 15~41유로이고, 같은 날 왕복하면 할인이 붙습니다. 에케뢰 당일 왕복은 특가 12유로부터(보통 22유로), 탈링크는 당일 왕복 최대 40% 할인입니다. 날짜·시간대별로 달라집니다."],
            ["페리 탈 때 여권이 필요한가요?",
             "필요합니다. 핀란드와 에스토니아 모두 솅겐 협정국이라 입국 심사는 없지만, 선사가 승선 시 여권이나 EU 신분증을 확인합니다. 운전면허는 안 됩니다. 어린이도 각자 여권이 있어야 합니다."],
            ["헬싱키 공항에서 시내까지 얼마인가요?",
             "환승철도 I·P로 30분, ABC 존 4.50유로(앱·카드) 또는 4.80유로(컨택리스)입니다. 시내만 다니면 AB 1회권 3.30유로, 1일권 10.60유로면 충분합니다."],
            ["탈린 카드는 사는 게 좋나요?",
             "24시간 43유로(온라인)입니다. 바다비행기 항구(22유로)와 쿠무(16유로) 두 곳만 보면 본전 근처이고, 세 곳 이상이거나 트램을 여러 번 타면 이득입니다. 구시가지 산책만 할 계획이면 사지 않는 편이 쌉니다."],
        ],
    },
]

BACK = {
    # 니스·모나코·에즈
    "paris-metro-navigo-guide": ["nice-monaco-eze-cotedazur-3n4d-guide"],
    "paris-4n5d-budget": ["nice-monaco-eze-cotedazur-3n4d-guide"],
    "paris-france-travel-tips-essentials-guide": ["nice-monaco-eze-cotedazur-3n4d-guide"],
    "paris-london-5n7d": ["nice-monaco-eze-cotedazur-3n4d-guide", "ireland-dublin-cliffs-of-moher-3n4d-guide"],
    "paris-museum-pass-vs-individual-tickets-guide": ["nice-monaco-eze-cotedazur-3n4d-guide"],
    "rome-vatican-colosseum-booking-guide": ["nice-monaco-eze-cotedazur-3n4d-guide"],
    "italy-rome-florence-venice": ["nice-monaco-eze-cotedazur-3n4d-guide"],
    "europe-pickpocket-tax-refund-guide": ["nice-monaco-eze-cotedazur-3n4d-guide", "ireland-dublin-cliffs-of-moher-3n4d-guide"],
    # 뉴질랜드
    "newzealand-south-island-queenstown-milford": ["newzealand-north-island-auckland-rotorua-guide"],
    "oceania-eta-nzeta": ["newzealand-north-island-auckland-rotorua-guide"],
    "melbourne-sydney-6n7d-guide": ["newzealand-north-island-auckland-rotorua-guide"],
    "sydney-4n5d-course": ["newzealand-north-island-auckland-rotorua-guide"],
    "sydney-australia-travel-tips-essentials-guide": ["newzealand-north-island-auckland-rotorua-guide"],
    "international-driving-permit-guide": ["newzealand-north-island-auckland-rotorua-guide"],
    "overseas-rental-car-deposit-insurance-guide": ["newzealand-north-island-auckland-rotorua-guide"],
    # 시카고
    "new-york-4n5d-course-budget": ["chicago-3n4d-architecture-citypass-guide"],
    "newyork-summit-edge-top-of-the-rock-guide": ["chicago-3n4d-architecture-citypass-guide"],
    "newyork-usa-travel-tips-tipping-guide": ["chicago-3n4d-architecture-citypass-guide"],
    "us-b1b2-visa-interview-guide": ["chicago-3n4d-architecture-citypass-guide"],
    "us-esta-application-guide": ["chicago-3n4d-architecture-citypass-guide"],
    "la-las-vegas-grand-canyon-course": ["chicago-3n4d-architecture-citypass-guide"],
    "usa-sanfrancisco-yosemite-monterey-course": ["chicago-3n4d-architecture-citypass-guide"],
    "travel-card-fees-comparison": ["chicago-3n4d-architecture-citypass-guide"],
    # 아일랜드
    "uk-eta-application-guide": ["ireland-dublin-cliffs-of-moher-3n4d-guide"],
    "london-4n5d-course-budget": ["ireland-dublin-cliffs-of-moher-3n4d-guide"],
    "edinburgh-scotland-highlands-3n4d-guide": ["ireland-dublin-cliffs-of-moher-3n4d-guide"],
    "london-oyster-vs-contactless-card-guide": ["ireland-dublin-cliffs-of-moher-3n4d-guide"],
    "europe-christmas-market-winter-course": ["ireland-dublin-cliffs-of-moher-3n4d-guide", "helsinki-tallinn-ferry-2n3d-guide"],
    # 헬싱키·탈린
    "nordic-copenhagen-stockholm-6n8d-guide": ["helsinki-tallinn-ferry-2n3d-guide"],
    "nordic-iceland-aurora-ringroad": ["helsinki-tallinn-ferry-2n3d-guide"],
    "rovaniemi-aurora-santa-3n4d-guide": ["helsinki-tallinn-ferry-2n3d-guide"],
    "europe-train-eurail-vs-point": ["helsinki-tallinn-ferry-2n3d-guide", "nice-monaco-eze-cotedazur-3n4d-guide"],
    "europe-ees-etias-guide": ["ireland-dublin-cliffs-of-moher-3n4d-guide", "helsinki-tallinn-ferry-2n3d-guide"],
}

EXTRA = {
    "nice-monaco-eze-cotedazur-3n4d-guide": {"hub": "paris", "regions": ["long"], "tags": ["일정", "교통"], "stayRegions": []},
    "newzealand-north-island-auckland-rotorua-guide": {"hub": "sydney", "regions": ["etc"], "tags": ["일정", "자연"], "stayRegions": []},
    "chicago-3n4d-architecture-citypass-guide": {"hub": "newyork", "regions": ["long"], "tags": ["패스", "일정"], "stayRegions": []},
    "ireland-dublin-cliffs-of-moher-3n4d-guide": {"hub": "london", "regions": ["long"], "tags": ["일정", "투어"], "stayRegions": []},
    "helsinki-tallinn-ferry-2n3d-guide": {"hub": "amsterdam", "regions": ["long"], "tags": ["페리", "일정"], "stayRegions": []},
}

HUB_TOP = {
    "paris": "nice-monaco-eze-cotedazur-3n4d-guide",
    "sydney": "newzealand-north-island-auckland-rotorua-guide",
    "newyork": "chicago-3n4d-architecture-citypass-guide",
    "london": "ireland-dublin-cliffs-of-moher-3n4d-guide",
    "amsterdam": "helsinki-tallinn-ferry-2n3d-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v112pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v112pre")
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
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v112pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v112pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v112pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v112pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        top = HUB_TOP.get(hub["slug"])
        if not top:
            continue
        guides = [x for x in (hub.get("guides") or []) if x != top]
        hub["guides"] = [top] + guides
        print(f"  허브 {hub['slug']}: {len(hub['guides'])}편")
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
