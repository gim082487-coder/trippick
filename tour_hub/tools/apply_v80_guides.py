#!/usr/bin/env python3
"""v80: 신규 가이드 3편의 guides.json·guide_extra.json 항목을 추가하고 related 역링크를 건다.

    python3 tools/apply_v80_guides.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

NEW = [
    {
        "slug": "hokkaido-asahikawa-noboribetsu-winter-course",
        "category": "일본",
        "navTitle": "홋카이도 아사히카와·노보리벹·도야 3박4일 겨울",
        "h1": "아사히야마 펭귄 산책은 <em>11시와 14시 30분</em>뿐입니다",
        "seoTitle": "홋카이도 아사히카와·노보리벹·도야 3박4일 겨울 코스 — JR 요금·펭귄 산책·입탕세 | 트립픽",
        "dek": "아사히야마 동물원 펭귄 산책은 적설기 11시·14시 30분 두 번뿐이고, 겨울 문은 15시 30분에 닫습니다. 삿포로–아사히카와 특급 5,440엔, 노보리벹 입탕세 300엔, 홋카이도 숙박세까지 2인 예산으로 계산했습니다.",
        "desc": "삿포로 출발 아사히카와·노보리벹·도야 3박4일 겨울 코스를 2026년 11~12월 공식 안내로 정리했습니다. 동물원 개원 시간과 펭귄 산책, 아사히카와역 버스 670엔, 전 좌석 지정석이 된 특급 요금, 곰목장·지옥계곡·유람선 입장료, 입탕세와 홋카이도 숙박세, 2인 확정 지출까지.",
        "keywords": "아사히야마 동물원 겨울, 펭귄 산책 시간, 홋카이도 3박4일 겨울, 노보리벹 온천 입탕세, 아사히카와 노보리벹 도야, 홋카이도 숙박세, 삿포로 아사히카와 특급 요금, 도야호 유람선 겨울",
        "image": "images/v80/hokkaido-asahikawa-noboribetsu-winter-course.jpg",
        "ogImage": "images/og/v80-hokkaido-og.jpg",
        "imageAlt": "눈 덮인 노보리벹 지옥계곡의 분기공과 증기",
        "imageCredit": "사진: Calistemon / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "sapporo",
        "tours": ["sp_otaru_trip", "sp_biei_trip", "sp_jozankei_trip"],
        "essentials": ["jp-esim-usimsa-3d", "cp-powerbank-spidy", "cp-carrier-botn-20"],
        "related": ["sapporo-hokkaido-3n4d-winter", "sapporo-biei-winter",
                    "sapporo-snow-festival-2027-guide", "japan-shinkansen-jr-pass-guide",
                    "japan-shinkansen-smart-ex-luggage-guide", "hokkaido-3n4d-winter"],
        "ctaTitle": "홋카이도 겨울 날짜로 항공·숙소 비교",
        "ctaText": "출발일과 인원을 넣으면 삿포로 항공·온천 료칸·투어를 같은 기준으로 계산합니다.",
        "fxNote": "엔 기준 · 100엔 = 832.33원(2026-12-01 고시)",
        "faq": [
            ["펭귄 산책은 몇 시에 하나요?",
             "적설기(12월 하순~3월 중순)에 11시와 14시 30분 두 번 합니다. 3월은 11시 한 번만 하고, 시작 날짜는 눈이 쌓여야 정해져 공식 SNS로 공지됩니다. 폭설이나 해빙이면 쉬기도 합니다."],
            ["겨울에 동물원은 몇 시까지 하나요?",
             "2026-11-11~2027-04-07은 10시 30분~15시 30분, 최종 입장은 15시입니다. 12월 30일~1월 1일은 휴원이고, 입장료는 성인 1,000엔·중학생 이하 무료입니다."],
            ["삿포로에서 아사히카와까지 얼마인가요?",
             "특급 카무이·라이락 무할인 지정석이 5,440엔(운임 3,080+특급 2,360)입니다. 2026년 봄부터 전 좌석 지정석이라 자유석은 없고, 에키넷 한정 토쿠다네치 1을 쓰면 2,440~4,340엔까지 내려갑니다."],
            ["노보리벹 온천에 숙박하면 세금이 얼마인가요?",
             "노보리벹시 입탕세가 1인 1박 300엔(12세 미만 면제)이고, 여기에 홋카이도 숙박세가 100~500엔 붙습니다. 시 숙박세는 없어서 도세만 내며, 숙박료 2만 엔 미만이면 도세 100엔입니다."],
            ["노보리벹에서 도야호까지 버스로 바로 가나요?",
             "직행 버스는 없습니다. JR 무로란 본선으로 오샤만베를 거쳐 도야역까지 3,060엔·3시간 안팎이거나, 무로란에서 버스로 갈아타는 방법(편도 1,450엔)이 있습니다. 시간을 아끼려면 도야를 당일치기로 줄이세요."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
    {
        "slug": "kyoto-arashiyama-fushimi-inari-1day-course",
        "category": "일본",
        "navTitle": "교토 아라시야마·후시미이나리·청수사 1일 코스",
        "h1": "아라시야마는 <em>JR 240엔 17분</em>, 순서만 바꾸면 세 곳을 봅니다",
        "seoTitle": "교토 아라시야마·후시미이나리·청수사 1일 동선 — 란덴·토롯코·교통권 비교 | 트립픽",
        "dek": "교토역에서 사가아라시야마까지 JR 240엔·17분. 아침 후시미이나리(무료) → 아라시야마(덴류지 500엔) → 오후 청수사 순서로 짜면 이동이 겹치지 않습니다. 란덴 700엔권·1,100엔권·토롯코 880엔 비교까지.",
        "desc": "교토 아라시야마·후시미이나리·청수사를 하루에 도는 동선을 2026년 12월 공식 안내로 정리했습니다. JR 사가노선 240엔, 란덴 250엔·1일권 700엔, 버스 단독 1일권 폐지와 지하철·버스 1일권 1,100엔, 사가노 토롯코 880엔과 겨울 운휴, 덴류지·오코치 산장 입장료, 2인 예산표.",
        "keywords": "교토 아라시야마 가는 법, 후시미이나리 청수사 하루, 교토 1일 코스, 란덴 1일권 700엔, 사가노 토롯코 예약, 교토 버스 1일권 폐지, 덴류지 입장료, 교토 교통권 비교",
        "image": "images/v80/kyoto-arashiyama-fushimi-inari-1day-course.jpg",
        "ogImage": "images/og/v80-kyoto-og.jpg",
        "imageAlt": "해질녘 아라시야마 대나무숲 길",
        "imageCredit": "사진: Bjørn Christian Tørrissen / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": "osaka",
        "tours": ["os_g", "osaka_kyoto_nara_small", "os_p1"],
        "essentials": ["jp-esim-usimsa-3d", "cp-powerbank-spidy", "cp-luggagescale-homeplanet"],
        "related": ["kyoto-2n3d-course-budget", "kyoto-bustour-vs-diy",
                    "osaka-kyoto-3n4d", "kansai-airport-osaka-kyoto-transfer",
                    "japan-ic-card", "europe-switzerland-italy-rail-luggage-guide"],
        "ctaTitle": "교토 숙소·투어를 같은 기준으로",
        "ctaText": "날짜와 인원을 넣으면 교토 숙소와 아라시야마 버스투어, 간사이공항 이동을 한 번에 비교합니다.",
        "fxNote": "엔 기준 · 100엔 = 832.33원(2026-12-01 고시)",
        "faq": [
            ["교토역에서 아라시야마까지 가장 빠른 방법은?",
             "JR 사가노선 직통이 240엔·11~17분으로 가장 빠릅니다. 사가아라시야마역에서 덴류지까지 도보 13분이고, 버스로 아라시야마텐류지 앞까지 가면 230엔·40분 안팎입니다."],
            ["아라시야마와 청수사를 같은 날 볼 수 있나요?",
             "가능합니다. 다만 오전을 아라시야마에 쓰고 오후에 청수사로 넘어가는 순서가 좋습니다. 청수사는 12월 기준 6시에 열고 18시에 닫으므로, 오후 늦게 도착해도 2시간은 확보됩니다."],
            ["교토 버스 1일권은 아직 있나요?",
             "버스 단독 1일권은 2023년 9월 30일 발매 종료, 2024년 3월 31일 이용 종료입니다. 지금은 지하철·버스 1일권 1,100엔이 남아 있고, 버스 5회 이상 타는 날에만 이득입니다."],
            ["사가노 토롯코는 겨울에도 다니나요?",
             "3월 1일~12월 29일만 운행하고 12월 30일~2월 말은 운휴입니다. 운임은 편도 성인 880엔·어린이 440엔으로 구간과 무관하게 같고, 전 좌석 지정제라 승차일 1개월 전 0시부터 예약합니다."],
            ["아라시야마에서 꼭 돈을 내야 하는 곳은?",
             "대나무숲과 도게쓰교는 무료입니다. 유료는 덴류지 정원 500엔(제당 +300엔), 오코치 산장 1,000엔 정도이니 한 곳만 골라도 충분합니다."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
    {
        "slug": "europe-switzerland-italy-rail-luggage-guide",
        "category": "유럽·장거리",
        "navTitle": "스위스·이탈리아 기차 예약·수하물·짐 보관",
        "h1": "유럽 기차, <em>예약 5프랑</em>과 짐 보관 6시간이 돈을 가릅니다",
        "seoTitle": "스위스 SBB·이탈리아 기차 예약·수하물·역 짐 보관 가이드 | 트립픽",
        "dek": "SBB IC 좌석 예약은 CHF 5, 취리히–밀라노 EuroCity는 3시간 17분에 좌석 예약 포함 CHF 38부터. 이탈로 Smart는 75×53×30cm 제한, 역 코인라커는 6시간 기본 CHF 5~6, 로마 테르미니는 €6~10입니다.",
        "desc": "스위스 SBB와 이탈리아 트레니탈리아·이탈로를 탈 때 필요한 예약 규칙, 수하물 크기, 역 짐 보관 요금을 2026년 12월 1일 공식 안내로 정리했습니다. 레조날레 승차 전 체크인, Bagaglio Facile €20, SBB 여행센터 위탁, 키포인트 보관, 야간열차·소매치기 대응까지.",
        "keywords": "스위스 기차 예약, SBB 좌석 예약 5프랑, 취리히 밀라노 기차, 이탈로 수하물 규정, 트레니탈리아 짐, 유럽 역 코인라커, 로마 테르미니 짐 보관, 유럽 기차 소매치기",
        "image": "images/v80/europe-switzerland-italy-rail-luggage-guide.jpg",
        "ogImage": "images/og/v80-europe-rail-og.jpg",
        "imageAlt": "밀라노 첸트랄레 역에 정차한 트레니탈리아 프레차로사",
        "imageCredit": "사진: Sabas88 / Wikimedia Commons, CC BY-SA 4.0",
        "toolHub": None,
        "tours": ["it_vat_guided", "it_colosseum"],
        "essentials": ["cp-carrier-botn-cl23", "cp-luggagescale-homeplanet", "cp-powerbank-spidy"],
        "related": ["europe-train-eurail-vs-point", "europe-pickpocket-tax-refund-guide",
                    "switzerland-jungfrau-zermatt-pass", "swiss-travel-pass-vs-half-fare-guide",
                    "europe-night-train-ryanair-guide", "europe-ees-etias-guide"],
        "ctaTitle": "취리히·밀라노·로마 항공 한 번에",
        "ctaText": "출발일과 인원을 넣으면 취리히 인·밀라노 아웃 등 구간별 항공과 숙소를 비교합니다.",
        "fxNote": "유로·프랑 기준 · 1유로 = 1,447.18원(2026-12-01 고시)",
        "faq": [
            ["스위스에서 좌석 예약은 꼭 해야 하나요?",
             "스위스 국내 IC·IR은 예약 없이 탑승할 수 있고, 좌석을 지정하고 싶을 때만 1인 CHF 5를 냅니다. 반대로 취리히–밀라노 EuroCity는 좌석 예약이 의무이고 운임에 포함되어 있습니다."],
            ["이탈로 짐은 얼마나 큰 것까지 되나요?",
             "Smart 클래스는 75×53×30cm를 넘는 짐을 들고 탈 수 없습니다. 28인치 캐리어는 이 기준을 넘으니 Prima Business 이상을 끊거나 트레니탈리아를 이용하세요."],
            ["트레니탈리아는 짐 개수 제한이 있나요?",
             "없습니다. 2024년 3월에 도입하려던 수량·크기 제한은 철회되어 지금은 통로와 비상구를 막지 않는 선에서 무료로 실을 수 있습니다. 짐이 너무 많으면 Bagaglio Facile로 첫 가방 €20, 두 번째 €15에 배송할 수 있습니다."],
            ["역 코인라커 요금은 얼마인가요?",
             "스위스 SBB 라커는 6시간이 기본이고, 역 예시 기준 S 사이즈가 비수기 CHF 5·성수기 CHF 6, 6시간마다 CHF 2~3이 붙습니다. 96시간을 넘기면 SBB가 짐을 수거하므로 여행센터에서 찾아야 합니다."],
            ["로마 테르미니에서 짐을 맡기려면?",
             "역내 공식 보관소는 키포인트(키백) 한 곳으로 비아 조리티 40, 24번 승강장 근처 07:00~21:00입니다. 전통 보관 €6/일, 공식 키포인트 €10/일이며 온라인 예약이 필수이고 현금은 받지 않습니다."],
        ],
        "published": "2026-12-01",
        "updated": "2026-12-01",
    },
]

EXTRA = {
    "hokkaido-asahikawa-noboribetsu-winter-course": {
        "hub": "sapporo", "regions": ["jp"], "tags": ["겨울", "온천"],
        "takeaway": "동물원 겨울 문은 15시 30분에 닫고 펭귄 산책은 11시·14시 30분뿐이라, 아사히카와에 전날 밤 도착해 두는 것이 이 코스의 핵심입니다. 노보리벹은 입탕세 300엔 + 홋카이도 숙박세가 붙고, 도야로 가는 직행 버스는 없습니다.",
        "facts": [["펭귄 산책", "11:00 · 14:30(3월은 11:00만)"], ["2인 확정 지출", "63,540~65,540엔"]],
    },
    "kyoto-arashiyama-fushimi-inari-1day-course": {
        "hub": "osaka", "regions": ["jp"], "tags": ["가성비", "일정"],
        "takeaway": "아침 후시미이나리 → JR 240엔으로 아라시야마 → 오후 청수사 순서면 이동이 겹치지 않습니다. 버스 단독 1일권은 폐지됐고, 이 코스는 1,100엔권 없이 470~930엔으로 끝납니다.",
        "facts": [["JR 교토→사가아라시야마", "240엔 · 17분"], ["토롯코", "880엔 · 3/1~12/29"]],
    },
    "europe-switzerland-italy-rail-luggage-guide": {
        "hub": None, "regions": ["eu"], "tags": ["교통패스", "시즌·서류"],
        "takeaway": "스위스 IC 좌석은 CHF 5, 취리히–밀라노 EuroCity는 예약 포함 CHF 38부터입니다. 이탈로 Smart는 75×53×30cm 제한이 있고, 역 보관은 스위스 6시간 기본(CHF 5~6)·이탈리아 하루(€6~10)로 계산이 다릅니다.",
        "facts": [["취리히–밀라노", "3시간 17분 · CHF 38부터"], ["SBB 좌석 예약", "CHF 5"]],
    },
}

BACK = {
    "sapporo-hokkaido-3n4d-winter": "hokkaido-asahikawa-noboribetsu-winter-course",
    "sapporo-biei-winter": "hokkaido-asahikawa-noboribetsu-winter-course",
    "sapporo-snow-festival-2027-guide": "hokkaido-asahikawa-noboribetsu-winter-course",
    "sapporo-winter": "hokkaido-asahikawa-noboribetsu-winter-course",
    "japan-shinkansen-jr-pass-guide": "hokkaido-asahikawa-noboribetsu-winter-course",
    "kyoto-2n3d-course-budget": "kyoto-arashiyama-fushimi-inari-1day-course",
    "kyoto-bustour-vs-diy": "kyoto-arashiyama-fushimi-inari-1day-course",
    "osaka-kyoto-3n4d": "kyoto-arashiyama-fushimi-inari-1day-course",
    "kansai-airport-osaka-kyoto-transfer": "kyoto-arashiyama-fushimi-inari-1day-course",
    "europe-train-eurail-vs-point": "europe-switzerland-italy-rail-luggage-guide",
    "europe-pickpocket-tax-refund-guide": "europe-switzerland-italy-rail-luggage-guide",
    "switzerland-jungfrau-zermatt-pass": "europe-switzerland-italy-rail-luggage-guide",
    "swiss-travel-pass-vs-half-fare-guide": "europe-switzerland-italy-rail-luggage-guide",
    "europe-night-train-ryanair-guide": "europe-switzerland-italy-rail-luggage-guide",
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v80pre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v80pre")
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {x["slug"] for x in NEW}
    for item in NEW:
        if item["slug"] in have:
            print("이미 있음:", item["slug"])
            continue
        item = dict(item)
        item["read"] = 12
        item["related"] = [r for r in item["related"] if r in known]
        g["guides"].append(item)
    for src, dst in BACK.items():
        if src not in known:
            print("  ! 없는 가이드:", src)
            continue
        for x in g["guides"]:
            if x["slug"] == src:
                rel = x.setdefault("related", [])
                if dst not in rel:
                    rel.append(dst)
    for x in g["guides"]:
        rel = [r for r in (x.get("related") or []) if r in known]
        x["related"] = rel
    g["updated"] = "2026-12-01"
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v80pre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v80pre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    e["guides"].update(EXTRA)
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"가이드 {len(g['guides'])}편 · guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
