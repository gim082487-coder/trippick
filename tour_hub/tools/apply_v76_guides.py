#!/usr/bin/env python3
"""v76: 신규 가이드 4편의 guides.json·guide_extra.json 항목을 추가하고 related 역링크를 건다.

    python3 tools/apply_v76_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

NEW = [
    {
        "slug": "swiss-travel-pass-vs-half-fare-guide",
        "category": "유럽·장거리",
        "navTitle": "스위스 패스 — 트래블 패스 vs 하프 페어 카드",
        "h1": "스위스는 <em>융프라우</em>를 가면 하프 페어 카드가 이깁니다",
        "seoTitle": "스위스 트래블 패스 vs 하프 페어 카드 | 2026 가격·손익 | 트립픽",
        "dek": "트래블 패스 3일 254·4일 309·6일 399프랑, 하프 페어 카드 150프랑. 융프라우는 25% vs 50%로 갈립니다. 4박5일·6박7일 일정을 프랑 단위로 계산했습니다.",
        "desc": "2026 스위스 트래블 패스(254·309·399·439·499프랑)와 하프 페어 카드 150프랑 비교. 융프라우 25%/50%, 고르너그라트·쉴트호른·골든패스, 일정별 손익 분기표.",
        "keywords": "스위스 트래블 패스 가격, 스위스 하프 페어 카드 150프랑, 융프라우요흐 할인, 고르너그라트 66프랑, 쉴트호른 45.70, 골든패스 예약 20프랑, 사버 데이 패스 52프랑, 스위스 패스 손익",
        "image": "images/v76/swiss-travel-pass-vs-half-fare-guide.jpg",
        "ogImage": "images/og/v76-swiss-og.jpg",
        "imageAlt": "융프라우요흐 스핑크스 전망대와 아레트 빙하",
        "imageCredit": "사진: Roy Egloff / Wikimedia Commons, CC BY-SA 4.0",
        "tours": [],
        "essentials": ["cp-carrier-sm0320", "cp-adapter-philips-70w"],
        "related": ["switzerland-jungfrau-zermatt-pass", "europe-train-eurail-vs-point",
                    "europe-ees-etias-guide", "munich-neuschwanstein-salzburg-course",
                    "travel-insurance-guide"],
        "ctaTitle": "스위스 4박5일, 내 일정으로 다시 계산",
        "ctaText": "출발일과 인원을 넣으면 인터라켄·체르마트 숙소와 항공을 같은 기준으로 비교합니다.",
        "fxNote": "프랑 기준 · 결제 시점 환율 확인",
        "faq": [
            ["융프라우를 가면 어떤 패스가 싼가요?",
             "하프 페어 카드입니다. 융프라우요흐 왕복은 인터라켄 출발 기준 하프 페어 112.20프랑, 트래블 패스 151.20프랑(비수기)으로 39프랑 차이가 납니다. 4박5일 일정 전체로는 465.70 vs 511.20프랑이라 하프 페어 카드가 45.50프랑 쌉니다."],
            ["하프 페어 카드는 얼마인가요?",
             "2026년 1개월 150프랑입니다. 2025년까지는 120프랑이었으므로, 120프랑으로 계산한 옛 글은 손익 분기(전액 300프랑)를 60프랑 낮게 잡은 것입니다."],
            ["트래블 패스가 이기는 경우는요?",
             "융프라우를 빼고 장거리를 많이 타는 일정입니다. 4일권 309프랑이 하프 페어 카드보다 싸지려면 철도 전액 요금이 318프랑을 넘어야 합니다. 리기(84프랑)·스탄저호른·스토스가 무료라는 점도 트래블 패스 쪽입니다."],
            ["8일권과 6일권 중 무엇이 낫나요?",
             "8일 439프랑은 6일 399프랑보다 40프랑 비쌉니다. 7일째에 인터라켄–취리히(76프랑) 같은 이동이 하나만 있어도 8일권이 이득입니다."],
            ["골든패스와 좌석 예약은 패스에 포함되나요?",
             "골든패스 탑승은 트래블 패스에 포함됩니다. 다만 1·2등석 예약 20프랑, 프레스티지 49프랑은 두 패스 모두 별도이고, 융프라우는 5월 1일~10월 31일 좌석 예약 10프랑이 의무입니다."],
        ],
        "published": "2026-11-30",
        "updated": "2026-11-30",
    },
    {
        "slug": "kobe-arima-onsen-rokkosan-course",
        "category": "일본",
        "navTitle": "고베·아리마온천 1박2일 — 720엔·온천 800엔",
        "h1": "고베·아리마는 <em>1박2일</em>이 맞습니다 — 산노미야에서 30분",
        "seoTitle": "고베·아리마온천 1박2일 코스 | 720엔·온천 800엔·롯코산 | 트립픽",
        "dek": "산노미야에서 아리마까지 720엔·30분. 킨노유 800엔·긴노유 700엔(2관권 1,200엔), 롯코-아리마 로프웨이 1,400엔, 누노비키 2,500엔. 고베 숙소 5곳과 2인 경비.",
        "desc": "고베·아리마온천 1박2일. 지하철+고베전철 720엔, 킨노유 800·긴노유 700엔(2관권 1,200), 롯코-아리마 로프웨이 1,400엔, 고베 숙소 5곳, 2인 경비 22만~35만원.",
        "keywords": "고베 아리마온천, 아리마温泉 당일치기, 킨노유 800엔, 긴노유 700엔, 롯코-아리마 로프웨이 1,400엔, 고베 1박2일, 누노비키 로프웨이, 마야 뷰라인, 고베 숙소",
        "image": "images/v76/kobe-arima-onsen-rokkosan-course.jpg",
        "ogImage": "images/og/v76-kobe-arima-og.jpg",
        "imageAlt": "아리마온천 유모토 거리와 온천천",
        "imageCredit": "사진: Wpcpey / Wikimedia Commons, CC BY-SA 4.0",
        "tours": ["os_p2", "os_p1", "osaka_kyoto_nara_small"],
        "essentials": ["jp-esim-usimsa-1d", "cp-adapter-philips-70w"],
        "related": ["osaka-kobe-nara-daytrip-guide", "osaka-kyoto-3n4d",
                    "beppu-onsen-1n2d-course", "japan-ryokan-onsen-etiquette-budget",
                    "japan-ic-card"],
        "ctaTitle": "고베 1박2일 경비를 미리 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 오사카·고베 숙소와 간사이공항 이동을 같은 기준으로 보여줍니다.",
        "fxNote": "엔 기준 · 100엔 = 836.88원",
        "faq": [
            ["아리마온천은 당일치기로 되나요?",
             "됩니다. 산노미야에서 720엔·30분이라 오전에 가서 외탕 두 곳을 돌고 오후에 돌아올 수 있습니다. 다만 킨노유는 08:00~22:00, 긴노유는 09:00~21:00이라 낮 시간대가 가장 붐빕니다."],
            ["온천 두 곳 다 들어가려면 얼마인가요?",
             "2관권이 1,200엔입니다. 주말·공휴일에 따로 사면 1,500엔이라 300엔 싸고, 평일에는 각각 650·550엔으로 합계가 같습니다."],
            ["화요일에 가면 문을 닫나요?",
             "킨노유는 제2·4 화요일, 긴노유는 제1·3 화요일에 쉽니다. 그래서 화요일에도 한 곳은 열려 있고, 제5 화요일은 둘 다 엽니다."],
            ["오사카에서 버스로 갈 수 있나요?",
             "2026년 11월 현재 아리마 익스프레스 오사카 노선은 전 편 운휴입니다. 오사카에서는 한큐로 산노미야(330엔·28분)까지 간 뒤 지하철+고베전철로 갈아타세요."],
            ["롯코산 야경은 어디서 보나요?",
             "야경은 마야 뷰라인(왕복 1,560엔·로프웨이 막차 20:50)이 대표적입니다. 아리마와 함께 움직이려면 롯코-아리마 로프웨이(편도 1,400엔·12분)로 산을 넘는 편이 동선이 짧습니다."],
        ],
        "published": "2026-11-30",
        "updated": "2026-11-30",
    },
    {
        "slug": "milan-como-verona-course-guide",
        "category": "유럽·장거리",
        "navTitle": "밀라노·꼬모·베로나 3박4일 — 최후의 만찬 15유로",
        "h1": "밀라노 3박4일은 <em>최후의 만찬</em> 예약일이 결정합니다",
        "seoTitle": "밀라노·꼬모·베로나 3박4일 | 최후의 만찬·두오모 테라스·말펜사 | 트립픽",
        "dek": "말펜사 익스프레스 15유로, 두오모 테라스 16·18유로, 최후의 만찬 15유로(15분·40명), 꼬모 배 12/17유로, 베로나 고속 1시간 13분. 2인 경비표까지.",
        "desc": "밀라노·꼬모·베로나 3박4일. 말펜사 익스프레스 15유로(카도르나 37분), 두오모 테라스 계단 16·리프트 18유로, 최후의 만찬 15유로 예약법, 꼬모 유람선 12유로, 베로나 아레나 12유로.",
        "keywords": "밀라노 3박4일, 최후의 만찬 예약, 두오모 테라스 16유로, 말펜사 익스프레스 15유로, 꼬모 호수 배 요금, 벨라지오 바렌나, 베로나 당일치기, 밀라노에서 베로나 기차",
        "image": "images/v76/milan-como-verona-course-guide.jpg",
        "ogImage": "images/og/v76-milan-og.jpg",
        "imageAlt": "밀라노 두오모 테라스 위 첨탑과 시내",
        "imageCredit": "사진: Guilhem Vellut / Wikimedia Commons, CC BY 2.0",
        "tours": ["it_p3", "it9_classic", "it_vat_guided"],
        "essentials": ["cp-adapter-philips-70w", "cp-powerbank-anker-maggo"],
        "related": ["italy-rome-florence-venice", "rome-vatican-colosseum-booking-guide",
                    "europe-train-eurail-vs-point", "europe-pickpocket-tax-refund-guide",
                    "europe-shopping-tax-refund"],
        "ctaTitle": "밀라노 3박4일 경비를 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 밀라노 숙소와 인천–밀라노 항공을 같은 기준으로 비교합니다.",
        "fxNote": "유로 기준 · 1유로 = 1,459.85원",
        "faq": [
            ["최후의 만찬은 어떻게 예약하나요?",
             "공식 사이트(cenacolovinciano.org)에서만 예약합니다. 분기마다 3개월 앞까지 일괄 공개되고(2026년 9~12월분은 6월 23일 공개), 놓친 표는 매주 수요일 12:00에 다음 주분이 풀립니다. 15유로·15분·40명입니다."],
            ["두오모 테라스는 계단과 엘리베이터 중 무엇이 낫나요?",
             "계단 16유로, 엘리베이터 18유로입니다. 엘리베이터는 첫 테라스까지만 올라가고 위와 내려오는 길은 계단이라, 251계단을 감당할 수 있으면 2유로 아끼는 계단권이 무난합니다."],
            ["꼬모 호수는 하루로 충분한가요?",
             "충분합니다. 꼬모–벨라지오 완행 12유로(2시간)·쾌속 17유로(41~66분)이고, 벨라지오–바렌나 5.50유로입니다. 꼬모→벨라지오→바렌나→밀라노(기차) 동선이면 2인 60유로 선입니다."],
            ["베로나 당일치기는 기차로 되나요?",
             "됩니다. 밀라노 첸트랄레–베로나 고속 1시간 13분(12.90~25.90유로), 지역열차 1시간 52분(12.75유로)입니다. 아레나는 월요일 휴관이고 12유로입니다."],
            ["밀라노 공항에서 시내까지 얼마인가요?",
             "말펜사 익스프레스 편도 15유로, 당일 왕복 25유로입니다. 카도르나 37분·첸트랄레 51분이고 30분 간격으로 다닙니다."],
        ],
        "published": "2026-11-30",
        "updated": "2026-11-30",
    },
    {
        "slug": "bangkok-ayutthaya-floating-market-guide",
        "category": "동남아",
        "navTitle": "방콕 근교 — 아유타야 80바트·수상시장 투어",
        "h1": "아유타야는 <em>기차 44바트</em>, 수상시장은 <em>투어</em>가 쌉니다",
        "seoTitle": "방콕 아유타야·담넌싸두억·매끌렁 | 입장 80바트·기차 44바트 | 트립픽",
        "dek": "아유타야 사원 입장료 80바트(7곳 통합권 300바트), 기차 44바트·1시간 17분. 매끌렁 기차 8번, 담넌싸두억 배 300~500바트. 투어와 개별 이동을 2인 기준으로 비교했습니다.",
        "desc": "방콕 근교. 아유타야 사원 80바트·통합권 300바트, 기차 44바트(쾌속 135), 매끌렁 기차 시각 8번, 담넌싸두억 미니밴 80~100바트·배 300~500바트, 투어 28,043원 비교.",
        "keywords": "방콕 아유타야 당일치기, 아유타야 입장료 80바트, 왓 마하탓, 담넌싸두억 수상시장, 매끌렁 기찻길 시장 기차 시간, 방콕 근교 투어, 아유타야 기차 44바트",
        "image": "images/v76/bangkok-ayutthaya-floating-market-guide.jpg",
        "ogImage": "images/og/v76-ayutthaya-og.jpg",
        "imageAlt": "아유타야 왓 마하탓 나무뿌리에 감긴 불두",
        "imageCredit": "사진: No(0)GoodNamesLeft / Wikimedia Commons, CC BY-SA 4.0",
        "tours": ["bangkok_floating_market", "bk_p1", "bk_p2"],
        "essentials": ["th-esim-usimsa-1d", "cp-waterproof-sinji"],
        "related": ["bangkok-3n4d-course", "bangkok-3n4d-budget", "bangkok-airport",
                    "thailand-cities-comparison-guide", "bangkok-pattaya-3n5d-course-budget"],
        "ctaTitle": "방콕 근교 2인 경비를 계산하면?",
        "ctaText": "출발일과 인원을 넣으면 방콕 숙소와 투어, 항공을 같은 기준으로 비교합니다.",
        "fxNote": "1바트 = 39.32원 · 2026-11-30",
        "faq": [
            ["아유타야 입장료는 얼마인가요?",
             "2026년 예술국 고시로 외국인 사원당 80바트입니다. 7곳 통합권이 300바트라 4곳 이상 볼 때 이득이고, 왓 야이차이몽콘(20바트)은 통합권에 없습니다."],
            ["기차로 가면 얼마나 걸리나요?",
             "끄룽텝 아피왓 중앙역에서 쾌속 135가 44바트(3등석)·1시간 17분, 특급 7이 261바트(2등석 냉방)·53분입니다. 후아람퐁 완행은 15~20바트에 1시간 30분 이상 걸립니다."],
            ["매끌렁 기차는 몇 시에 지나가나요?",
             "하루 8번입니다. 매끌렁 도착 08:30·11:10·14:30·17:40, 매끌렁 출발 06:20·09:00·11:30·15:30입니다. 15:30 이후에는 매끌렁에서 나가는 기차가 없습니다."],
            ["담넌싸두억은 입장료가 있다던데요?",
             "입장료는 없습니다. 수로변을 걸으면 무료로 볼 수 있고, 배만 선택 사항입니다. 손노 배 300~500바트(배 기준 40분), 롱테일 600~1,000바트가 기준선입니다."],
            ["투어와 개별 이동 중 무엇이 싼가요?",
             "담넌싸두억·매끌렁은 투어(2인 56,086원)가 개별(1,800~2,000바트)과 비슷하거나 쌉니다. 아유타야는 기차+통합권+자전거가 2인 916바트(약 36,000원)로 투어보다 쌉니다."],
        ],
        "published": "2026-11-30",
        "updated": "2026-11-30",
    },
]

EXTRA = {
    "swiss-travel-pass-vs-half-fare-guide": {
        "regions": ["eu"],
        "tags": ["스위스", "패스", "융프라우"],
        "stayRegions": [],
        "takeaway": "융프라우를 가는 4~6일 일정은 하프 페어 카드(150프랑)가 트래블 패스보다 22~55프랑 쌉니다. 트래블 패스 4일권이 이기려면 철도 전액 요금이 318프랑을 넘어야 합니다.",
        "facts": [["트래블 패스 4일", "309프랑"], ["하프 페어 카드", "150프랑"],
                  ["융프라우 비수기", "112.20 vs 151.20"], ["고르너그라트", "132/102프랑"],
                  ["사버 데이 패스", "52프랑부터"]],
    },
    "kobe-arima-onsen-rokkosan-course": {
        "regions": ["jp"],
        "hub": "osaka",
        "tags": ["고베", "온천", "야경"],
        "stayRegions": ["kobe"],
        "takeaway": "아리마온천은 산노미야에서 720엔·30분입니다. 킨노유 800엔·긴노유 700엔(2관권 1,200엔)이고, 화요일에는 한 곳만 열립니다. 1박2일 2인 경비는 22만~35만 원입니다.",
        "facts": [["산노미야–아리마", "720엔"], ["킨노유", "800엔"], ["긴노유", "700엔"],
                  ["2관권", "1,200엔"], ["롯코-아리마 로프웨이", "1,400엔"]],
    },
    "milan-como-verona-course-guide": {
        "regions": ["eu"],
        "tags": ["밀라노", "꼬모", "베로나"],
        "stayRegions": [],
        "takeaway": "최후의 만찬은 15유로·15분·40명 예약제로 분기에 한 번 표가 열립니다. 두오모 테라스는 계단 16유로, 꼬모 배는 완행 12유로, 베로나는 고속 1시간 13분·12.90유로부터입니다.",
        "facts": [["말펜사 익스프레스", "15유로"], ["두오모 테라스", "16/18유로"],
                  ["최후의 만찬", "15유로"], ["꼬모–벨라지오", "12/17유로"],
                  ["베로나 고속", "1시간 13분"]],
    },
    "bangkok-ayutthaya-floating-market-guide": {
        "regions": ["th"],
        "hub": "bangkok",
        "tags": ["아유타야", "수상시장", "근교"],
        "stayRegions": ["bangkok"],
        "takeaway": "아유타야는 사원 80바트·통합권 300바트, 기차 44바트·1시간 17분으로 2인 916바트면 다닙니다. 담넌싸두억·매끌렁은 투어(2인 56,086원)가 개별과 비슷하거나 쌉니다.",
        "facts": [["아유타야 입장", "80바트"], ["통합권", "300바트"], ["기차", "44바트"],
                  ["매끌렁 기차", "하루 8번"], ["수상시장 투어", "28,043원"]],
    },
}

BACK = {
    "switzerland-jungfrau-zermatt-pass": "swiss-travel-pass-vs-half-fare-guide",
    "osaka-kobe-nara-daytrip-guide": "kobe-arima-onsen-rokkosan-course",
    "italy-rome-florence-venice": "milan-como-verona-course-guide",
    "bangkok-3n4d-course": "bangkok-ayutthaya-floating-market-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    shutil.copy2(gp, DATA / "guides.json.bak-v76pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        item = dict(item)
        item["read"] = 12
        g["guides"].append(item)
    for src, dst in BACK.items():
        for x in g["guides"]:
            if x["slug"] == src:
                rel = x.setdefault("related", [])
                if dst not in rel:
                    rel.append(dst)
    g["updated"] = "2026-11-30"
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    shutil.copy2(ep, DATA / "guide_extra.json.bak-v76pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
