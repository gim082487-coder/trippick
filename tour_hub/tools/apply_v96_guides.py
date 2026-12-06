#!/usr/bin/env python3
"""v96: 신규 가이드 4편의 guides.json·guide_extra.json 항목을 추가하고 related 역링크를 건다.

    python3 tools/apply_v96_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATE = "2026-12-06"

NEW = [
    {
        "slug": "korea-newyear-sunrise-spots-guide",
        "category": "국내",
        "navTitle": "2027 새해 해돋이 — 일출 시각·주차",
        "h1": "2027년 1월 1일, <em>해는 07:31부터</em>",
        "seoTitle": "2027 새해 해돋이 — 간절곶 07:31·호미곶 07:32·정동진 07:39 일출 시각과 주차 | 트립픽",
        "dek": "독도 07:26, 간절곶 07:31, 해운대·호미곶 07:32, 성산 07:36, 정동진 07:39입니다. 간절곶 통제·셔틀, 정동진 기차, KTX 요금까지 정리했습니다.",
        "desc": "2027년 1월 1일 새해 해돋이 명소 5곳. 간절곶 07:31·호미곶 07:32·정동진 07:39·해운대·성산일출봉 일출 시각, 간절곶 임시주차·셔틀, KTX 요금 48,400원, 성산 입장료 5,000원.",
        "keywords": "2027 해돋이, 새해 일출 시각, 간절곶 해맞이, 호미곶 해돋이, 정동진 일출, 해운대 일출, 성산일출봉 일출, 간절곶 주차, 해맞이 KTX",
        "image": "images/v96/korea-newyear-sunrise-spots-guide.jpg",
        "ogImage": "images/og/v96-sunrise-og.jpg",
        "imageAlt": "울산 진하해수욕장의 겨울 일출",
        "imageCredit": "사진: Jh Jung / Wikimedia Commons, CC BY 3.0",
        "toolHub": None,
        "tours": ["gangwon_bustour", "busan_rivercruise", "jeju_east_unesco"],
        "essentials": ["cp-powerbank-spidy", "cp-neckpillow-rango", "cp-carrier-botn-20"],
        "related": ["gangwon-bustour", "gangwon-gangneung-winter-sea-2d", "busan-haeundae-gwangalli-2d",
                    "jeju-winter-hallasan-oreum-3n4d-guide", "jeju-winter-camellia-tangerine-guide",
                    "winter-travel-destinations"],
        "ctaTitle": "새해 숙소·투어 비교",
        "ctaText": "부산·제주 숙소와 동해안 투어를 같은 기준으로 비교합니다.",
        "fxNote": "2026-12-06 확인 · 2027-01-01 일출",
        "faq": [
            ["2027년 1월 1일 일출 시각은 몇 시인가요?",
             "해발 0m·수평선 기준으로 독도 07:26, 울산 간절곶 07:31, 부산 해운대와 포항 호미곶 07:32, 제주 성산일출봉 07:36, 강릉 정동진 07:39, 서울 07:46입니다. 한국천문연구원 공식 발표는 12월 하순에 나오므로 출발 전에 다시 확인하세요."],
            ["차 없이 가기 가장 쉬운 곳은 어디인가요?",
             "강릉 정동진입니다. KTX-이음이 정동진역에 서고, 역에서 해변까지 도보 10분입니다. 서울역 출발 27,600원, 2시간 안팎입니다."],
            ["간절곶 새해 주차는 어떻게 하나요?",
             "지난해에는 12월 31일 18시부터 행사장 진입이 통제됐고, 임시주차장 5곳에 세운 뒤 새벽 4~7시 셔틀을 이용했습니다. 2027년 통제 구역과 셔틀 계획은 12월 중순 이후 울산시·울주군 공지로 확정됩니다."],
            ["성산일출봉은 1월 1일에 문을 여나요?",
             "겨울철 관람시간은 06:00~18:00이고 매표는 17:00까지입니다. 정기 휴무는 매월 첫째 월요일인데 2027년 1월 1일은 금요일이라 해당하지 않습니다. 다만 새해 해맞이 행사로 입장 방식이 달라질 수 있어 064-783-0959로 확인하세요."],
            ["KTX 요금은 얼마인가요?",
             "2026년 9월 1일 통합 이후 일반실 기준 서울–울산 42,100~48,400원, 서울–포항 48,500~48,800원, 서울–부산 54,400원, 서울–강릉(KTX-이음) 27,600원입니다."],
        ],
        "read": 11,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "tokyo-sanrio-puroland-ticket-guide",
        "category": "일본",
        "navTitle": "산리오 퓨로랜드 — 티켓·예약",
        "h1": "산리오 퓨로랜드, <em>예약과 티켓 둘 다</em>",
        "seoTitle": "산리오 퓨로랜드 티켓 — 3,900~6,900엔·방문예약·다마센터 30분 | 트립픽",
        "dek": "2026년 8월부터 성인 데이 패스포트가 3,900~6,900엔입니다. 예약만으로는 입장할 수 없고, e패스포트가 예약까지 한 번에 됩니다.",
        "desc": "산리오 퓨로랜드 티켓 총정리. 날짜별 데이·애프터눈 패스포트 요금, 방문 예약 필수 규정, 구매처 6곳 비교, 신주쿠 30분·타마센터 도보 5분, 주차 1,800엔까지.",
        "keywords": "산리오 퓨로랜드, 산리오 퓨로랜드 티켓, 퓨로랜드 가격, 애프터눈 패스포트, 퓨로랜드 예약, 다마센터, 도쿄 산리오, 퓨로랜드 주차",
        "image": "images/v96/tokyo-sanrio-puroland-ticket-guide.jpg",
        "ogImage": "images/og/v96-puroland-og.jpg",
        "imageAlt": "산리오 퓨로랜드 입구",
        "imageCredit": "사진: Kakidai / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "tokyo",
        "tours": ["tk_g", "tokyo_kamakura_enoshima", "v78_tokyo_fuji_hakone_owakudani"],
        "essentials": ["jp-esim-trip-37658069", "cp-powerbank-spidy", "cp-carrier-botn-20"],
        "related": ["tokyo-disney-parks", "tokyo-travel-tips-mistake-prevention-guide",
                    "tokyo-teamlab-planets-vs-borderless-guide",
                    "tokyo-shibuya-sky-reservation-sunset-guide", "japan-ic-card",
                    "tokyo-3n4d-course-budget"],
        "ctaTitle": "도쿄 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 도쿄 항공과 다마·신주쿠 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 821원(2026-12-06 고시)",
        "faq": [
            ["입장권 가격은 얼마인가요?",
             "날짜별 변동 가격입니다. 2026년 8월 1일 이후 성인 데이 패스포트 3,900~6,900엔, 소인·시니어 2,800~5,800엔이고, 14시 입장 애프터눈은 성인 2,800~4,600엔, 소인·시니어 2,500~4,300엔입니다. 방문일 요금은 공식 캘린더에서 확인하세요."],
            ["방문 예약만 하면 입장할 수 있나요?",
             "아닙니다. 패스포트 티켓과 방문 예약이 모두 필요합니다. 예약 없이 오면 입장을 거절하고, 티켓을 이미 산 경우에도 환불되지 않습니다."],
            ["애프터눈 패스포트는 몇 시부터인가요?",
             "14시부터 입장입니다. 폐장이 17시인 날에는 3시간만 이용할 수 있어, 첫 방문이라면 데이 패스포트가 안전합니다."],
            ["신주쿠에서 어떻게 가나요?",
             "게이오선 특급으로 약 30분, 게이오 타마센터역에서 도보 5분입니다. 입구는 건물 3층이고, 오다큐선은 신유리가오카에서 12분, 다마 모노레일은 다치카와에서 23분입니다."],
            ["차로 가면 주차는 어디에 하나요?",
             "지하 주차장은 1일 1,800엔·약 80대인데 낮 12시에 입고가 끝납니다. 오후에는 제휴 주차장(동1·중앙1·중앙3)을 쓰고, 1시간 300엔이며 5시간을 넘기면 3층에서 15시간권 1,500엔을 사는 게 쌉니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "busan-fukuoka-ferry-new-camellia-guide",
        "category": "일본",
        "navTitle": "부산–후쿠오카 배 — 뉴카멜리아",
        "h1": "부산–하카타, <em>밤배 한 척</em>",
        "seoTitle": "부산 후쿠오카 페리 — 뉴카멜리아 2등 15만원·22:30 출항 | 트립픽",
        "dek": "퀸비틀은 없어졌고 지금은 뉴카멜리아만 다닙니다. 2등 일반 150,000원, 부산 세금 21,000원, 하카타 4,900엔. 왕복 총액과 연말 임시편까지.",
        "desc": "부산–후쿠오카 뉴카멜리아 페리 총정리. 22:30 출항·07:30 하선 시간표, 선실별 요금, 부산 21,000원·하카타 4,900엔 세금, 왕복 36만 원 계산, 연말 임시편과 수하물.",
        "keywords": "부산 후쿠오카 페리, 뉴카멜리아 요금, 부산 하카타 배, 카멜리아라인, 고려훼리 예약, 부산항 국제여객터미널, 하카타항 버스 88번, 퀸비틀 종료",
        "image": "images/v96/busan-fukuoka-ferry-new-camellia-guide.jpg",
        "ogImage": "images/og/v96-ferry-og.jpg",
        "imageAlt": "하카타항에 정박한 뉴카멜리아호",
        "imageCredit": "사진: ぱちょぴ（pacyopi） / Wikimedia Commons, CC BY-SA 3.0",
        "toolHub": "fukuoka",
        "tours": ["fk_g", "v73_fuk_airport_bus", "v73_jr_kyushu_pass"],
        "essentials": ["cp-sleepmask-slipfit", "cp-neckpillow-rango", "jp-esim-trip-37658069"],
        "related": ["fukuoka-2n3d-budget-course-guide", "fukuoka-travel-tips-local-guide",
                    "fukuoka-yufuin", "osaka-vs-fukuoka-comparison",
                    "hongkong-macau-ferry-turbojet-cotai-guide",
                    "airport-arrival-city-transfer-guide", "busan-haeundae-gwangalli-2d"],
        "ctaTitle": "부산·후쿠오카 날짜로 비교",
        "ctaText": "가는 날 배, 오는 날 항공처럼 섞어 예약할 때 같은 기준으로 값을 봅니다.",
        "fxNote": "엔 기준 · 100엔 = 821원(2026-12-06 고시)",
        "faq": [
            ["부산–후쿠오카 배는 지금도 있나요?",
             "있습니다. 다만 고속선 퀸비틀은 2024년 8월 운항을 멈추고 그해 12월 사업 철수했으며, 2026년 현재는 뉴카멜리아(카페리)만 부산–하카타를 오갑니다."],
            ["요금은 얼마인가요?",
             "2026년 10월 1일 예약분부터 2등 일반 성인 편도 150,000원입니다. 여기에 부산 출발 세금 21,000원(유류 14,000·출국납부금 1,000·터미널 6,000)이 붙습니다. 일본에서 살 때는 15,000엔에 4,900엔이 붙습니다."],
            ["체크인은 몇 시까지인가요?",
             "부산 출발은 16:30~18:30(승선 마감 20:00), 하카타 출발은 10:30~11:30(승선 마감 12:10)입니다. 출항 시각이 아니라 체크인 마감을 기준으로 움직이세요."],
            ["연말에도 다니나요?",
             "2026년 정기편은 12월 28일 하카타 출발편으로 끝나고, 12월 29일~2027년 1월 3일은 임시편만 다닙니다. 이 가운데 1월 3일을 뺀 임시편은 위탁 수하물을 받지 않습니다."],
            ["예약은 언제부터 할 수 있나요?",
             "승선일 6개월 전 같은 날부터입니다. 여권 영문명·생년월일·성별·국적·여권번호가 필요하고, 2027년 4월 10~30일 승선분은 선박 정기 검사 일정 때문에 접수가 보류돼 있습니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
    {
        "slug": "yamanashi-fujiq-highland-ticket-guide",
        "category": "일본",
        "navTitle": "후지큐 하이랜드 — 입장 무료·패스",
        "h1": "후지큐 하이랜드, <em>입장료 0원</em>",
        "seoTitle": "후지큐 하이랜드 티켓 — 입장 무료·원데이 6,000~7,900엔 | 트립픽",
        "dek": "입장은 무료이고 대형 코스터가 1회 2,000엔입니다. 코스터 3개면 원데이패스가 본전, 신주쿠에서 세트권 7,500엔이면 2,600엔 아낍니다.",
        "desc": "후지큐 하이랜드 티켓 총정리. 입장 무료·원데이패스 6,000~7,900엔·애프터눈·선셋나이트, 4대 코스터 개별 2,000엔, 신주쿠 편도 2,508엔, 세트권 7,500엔 계산까지.",
        "keywords": "후지큐 하이랜드, 후지큐 입장료, 후지큐 원데이패스, 후지야마 코스터, 타카비샤, 후지큐 세트권, 후지큐 교통, 신주쿠 후지큐",
        "image": "images/v96/yamanashi-fujiq-highland-ticket-guide.jpg",
        "ogImage": "images/og/v96-fujiq-og.jpg",
        "imageAlt": "후지산을 배경으로 한 후지큐 하이랜드 코스터",
        "imageCredit": "사진: Cesar I. Martins / Wikimedia Commons, CC BY 2.0",
        "toolHub": "tokyo",
        "tours": ["tk_g", "v78_tokyo_fuji_hakone_owakudani", "tokyo_kamakura_enoshima"],
        "essentials": ["jp-esim-trip-37658069", "cp-powerbank-spidy", "cp-neckpillow-rango"],
        "related": ["tokyo-fuji-tour", "hakone-kawaguchiko-fuji-onsen-course",
                    "tokyo-3n4d-course-budget", "tokyo-travel-tips-mistake-prevention-guide",
                    "japan-ic-card", "tokyo-shibuya-sky-reservation-sunset-guide"],
        "ctaTitle": "도쿄 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 도쿄 항공과 후지산 기슭 숙소를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 821원(2026-12-06 고시)",
        "faq": [
            ["입장료가 정말 무료인가요?",
             "네. 무료 입장권을 창구나 온라인에서 받으면 되고, 어트랙션을 탈 때 승차권을 삽니다. 대형 코스터는 1회 2,000엔입니다."],
            ["원데이패스는 얼마인가요?",
             "날짜별로 성인 6,000~7,900엔, 중·고생 5,500~7,400엔, 초등 4,400~5,100엔입니다. 13시부터인 애프터눈은 4,100~6,000엔입니다."],
            ["코스터만 몇 개 탈 건데 개별이 나을까요?",
             "대형 코스터 4개는 개별로 8,000엔입니다. 원데이패스 최저가가 6,000엔이라 3개만 타도 원데이가 이득이고, 7,900엔인 날에는 4개를 타야 본전입니다."],
            ["신주쿠에서 어떻게 가나요?",
             "JR 주오선으로 오츠키까지 간 뒤 후지큐코선으로 갈아타고, 후지큐 하이랜드역에서 내리면 바로입니다. 편도 IC 2,508엔, 약 2시간입니다."],
            ["밤에만 갈 수 있나요?",
             "19시 이후까지 영업하는 날에 한해 16시부터 선셋★나이트 패스를 현장에서 팝니다. 성인 3,700/4,000엔이고, 당일 판매만 합니다."],
        ],
        "read": 12,
        "published": DATE,
        "updated": DATE,
    },
]

EXTRA = {
    "korea-newyear-sunrise-spots-guide": {
        "hub": None, "regions": ["kr"], "tags": ["해돋이", "겨울", "국내"],
        "takeaway": "2027-01-01 일출은 간절곶 07:31·호미곶·해운대 07:32·성산 07:36·정동진 07:39. 차 없이는 정동진, 가장 이른 해는 간절곶.",
        "facts": [["간절곶", "07:31"], ["정동진", "07:39"]],
    },
    "tokyo-sanrio-puroland-ticket-guide": {
        "hub": "tokyo", "regions": ["jp"], "tags": ["테마파크", "예약"],
        "takeaway": "데이 패스포트 성인 3,900~6,900엔, 애프터눈 14시부터 2,800~4,600엔. 예약과 티켓이 모두 필요합니다.",
        "facts": [["데이", "3,900~6,900엔"], ["신주쿠", "약 30분"]],
    },
    "busan-fukuoka-ferry-new-camellia-guide": {
        "hub": "fukuoka", "regions": ["jp", "kr"], "tags": ["페리", "교통", "경비"],
        "takeaway": "뉴카멜리아 2등 일반 150,000원+부산 세금 21,000원, 22:30 출항 07:30 하선. 왕복 36만 원대, 숙박을 배에서 해결.",
        "facts": [["2등 일반", "150,000원"], ["체크인 마감", "18:30"]],
    },
    "yamanashi-fujiq-highland-ticket-guide": {
        "hub": "tokyo", "regions": ["jp"], "tags": ["테마파크", "티켓"],
        "takeaway": "입장 무료, 대형 코스터 1회 2,000엔. 3개 이상 타면 원데이패스(6,000~7,900엔), 신주쿠 세트권 7,500엔이면 2,600엔 절약.",
        "facts": [["입장", "0원"], ["원데이", "6,000~7,900엔"]],
    },
}

BACK = {}
for item in NEW:
    for target in item["related"]:
        BACK.setdefault(target, []).append(item["slug"])


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v96pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v96pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        before = {x["slug"] for x in g["guides"]}
        item = dict(item)
        g["guides"].append(item)
        # 신규 글의 related를 실제 존재하는 슬러그로만 남긴다.
        item["related"] = [r for r in item["related"] if r in before]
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
                rel.insert(1 if rel else 0, dst)
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known]
    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v96pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v96pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
