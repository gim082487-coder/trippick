#!/usr/bin/env python3
"""v129: 42호 푸꾸옥 백로그 정비 — 그랜드월드 케이블카 850,000동·무비자 45일, 혼똠 표기 통일,
/phuquoc 허브 foodFallback·giftFallback·3숫자 팁·공항 이동, guide_extra regions, courses.json,
운행 시간·사파리 마감·2일 콤보·공항→즈엉동 시간 통일.

    python3 tools/v129_phuquoc_fix.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
DATE = "2026-12-28"

GW = "phu-quoc-grand-world-kiss-of-the-sea-guide"
HT = "vietnam-phu-quoc-hon-thom-safari-guide"
C3 = "phu-quoc-3n4d-4n5d-course"
C4 = "vietnam-4cities-comparison-guide"


def rep(text: str, old: str, new: str, n: int | None = None) -> str:
    c = text.count(old)
    if c == 0:
        raise SystemExit(f"찾지 못함: {old[:80]!r}")
    if n is not None and c != n:
        raise SystemExit(f"개수 불일치({c} != {n}): {old[:80]!r}")
    return text.replace(old, new)


def backup(name: str) -> None:
    if not (DATA / f"{name}.bak-v129pre").exists():
        shutil.copy2(DATA / name, DATA / f"{name}.bak-v129pre")


def walk_replace(obj, old, new):
    if isinstance(obj, str):
        return obj.replace(old, new)
    if isinstance(obj, list):
        return [walk_replace(x, old, new) for x in obj]
    if isinstance(obj, dict):
        return {k: walk_replace(v, old, new) for k, v in obj.items()}
    return obj


def fix_grand_world() -> None:
    p = GUIDES / f"{GW}.html"
    s = p.read_text(encoding="utf-8")
    s = rep(s, "<p>혼톰 케이블카는 세계에서 긴 케이블카 중 하나로, 7,899m를 15분에 걸쳐 갑니다. 왕복 650,000동 안팎이고, 섬의 워터파크와 연결됩니다. 바람이 강하면 운행이 멈춥니다.</p>",
            "<p>혼똠 케이블카는 세계에서 긴 케이블카 중 하나로, 7,899m를 15분에 걸쳐 갑니다. 왕복 <b>850,000동</b>(43,775원 · 2026-01-01 적용)이고, 아쿠아토피아 워터파크와 엑조티카 마을이 포함됩니다. 운행은 <b>09:00~11:30, 13:30~17:00</b> 두 구간이고, 바람이 강하면 멈춥니다.</p>")
    s = rep(s, "<p>푸꾸옥은 비자 없이 30일까지 체류할 수 있습니다. 입국 시 여권 유효기간 6개월을 확인하세요. 한국에서 직항이 5시간 안팎입니다.</p>",
            "<p>한국 여권은 베트남 전역 <b>무비자 45일</b>입니다. 푸꾸옥만 따로 적용되는 30일 무비자 특례가 있어 “푸꾸옥 30일”로 설명하는 자료가 많지만, 한국 여권은 전역 45일이 기준이니 혼동하지 마세요. 입국 시 여권 유효기간 6개월을 확인하세요. 한국에서 직항이 5시간 안팎입니다.</p>")
    s = rep(s, "요금은 그랜드월드·선셋타운 공식 안내와 2026년 12월 판매 중인 공연 상품 가격을 12월 3일에 확인했습니다. 공연은 날씨에 따라 취소되므로, 도착 후 당일 운영 여부를 확인하세요.",
            "요금은 그랜드월드·선셋타운 공식 안내와 2026년 12월 판매 중인 공연 상품 가격을 12월 3일에 확인했고, 케이블카 850,000동·운행 시간·무비자 45일은 2026년 12월 28일에 다시 확인했습니다. 공연은 날씨에 따라 취소되므로, 도착 후 당일 운영 여부를 확인하세요.")
    s = rep(s, "<p>푸꾸옥 공항에서 그랜드월드까지 50분, 선셋타운까지 30분입니다. 택시 300,000~400,000동, 셔틀버스 100,000동 안팎입니다. 그랜드월드와 선셋타운은 서로 1시간 거리입니다.</p>",
            "<p>푸꾸옥 공항에서 그랜드월드까지 50분, 선셋타운까지 30분입니다. 택시 300,000~400,000동, 유료 셔틀 100,000동 안팎이고, 그랜드월드와 선셋타운은 서로 1시간 거리입니다.</p>\n\n<p><b>무료 빈버스(VinBus)와 유료 셔틀은 다릅니다.</b> 공항↔그랜드월드를 잇는 빈버스 17·19번은 2026년 1월 1일부터 일반 승객은 구간 내 20,000동·전 구간 50,000동이고, <b>빈원더스·빈펄 사파리 입장권 QR 소지자와 빈펄 지정 숙소 투숙객은 무료</b>입니다. 단지 안 V1~V5 순환 셔틀은 전원 무료입니다. 유료 셔틀(100,000동 안팎)은 여행사·호텔이 따로 운영하는 차량입니다.</p>")
    s = rep(s, "        <tr><td>공항→그랜드월드</td><td class=\"num\">350,000</td><td class=\"num\">100,000</td><td>50분</td></tr>",
            "        <tr><td>공항→그랜드월드</td><td class=\"num\">350,000</td><td class=\"num\">100,000</td><td>50분</td></tr>\n        <tr><td>공항→그랜드월드(빈버스 17·19번)</td><td class=\"num\">—</td><td class=\"num\">20,000~50,000</td><td>60~70분</td></tr>")
    s = rep(s, "<p>그랜드월드 안에는 무료 셔틀버스가 있습니다. 리조트와 주요 명소를 잇고, 15분 간격입니다. 지도는 입구 안내소에서 받으세요.</p>",
            "<p>그랜드월드 단지 안에는 무료 순환 셔틀(V1~V5)이 리조트와 주요 명소를 잇습니다. 지도는 입구 안내소에서 받으세요.</p>")
    s = s.replace("혼톰", "혼똠").replace("650,000", "850,000")
    assert "혼톰" not in s and "650,000" not in s
    p.write_text(s, encoding="utf-8")


def fix_hon_thom() -> None:
    p = GUIDES / f"{HT}.html"
    s = p.read_text(encoding="utf-8")
    s = rep(s, "2일권(2,040,000동)은 곰 박물관까지 붙습니다.", "2일권(1,700,000동)은 곰 박물관과 식음료 바우처가 붙습니다.")
    s = rep(s, "<tr><td>2일 콤보+곰박물관</td><td class=\"num\">2,040,000동</td><td class=\"num\">105,468</td><td>2일 무제한</td></tr>",
            "<tr><td>2일 콤보+곰박물관</td><td class=\"num\">1,700,000동</td><td class=\"num\">87,890</td><td>연속 2일 · F&amp;B 바우처</td></tr>")
    s = rep(s, "사파리는 09:00~16:00으로 가장 짧습니다.", "사파리는 09:00~16:00으로 가장 짧고 <b>15:00 이후 입장이 막힙니다</b>(사파리 버스 구역도 15:00 입장 마감).")
    s = rep(s, "<tr><td>빈펄 사파리</td><td>09:00~16:00</td><td>14:00까지 도착 권장</td><td>사파리 버스 15시 전후 종료</td></tr>",
            "<tr><td>빈펄 사파리</td><td>09:00~16:00</td><td>15:00 (마감 1시간 전)</td><td>사파리 버스 15:00 입장 마감 · 14:00까지 도착 권장</td></tr>")
    s = rep(s, "<tr><td>공항→즈엉동?</td><td>그랩·택시 15~20분</td><td>10만~20만 동</td></tr>",
            "<tr><td>공항→즈엉동?</td><td>그랩·택시 15~25분</td><td>12만~22만 동</td></tr>")
    s = rep(s, "<tr><td>즈엉동 시내</td><td>15~20분</td><td class=\"num\">10만~15만 동</td><td class=\"num\">15만~20만 동</td></tr>",
            "<tr><td>즈엉동 시내</td><td>15~25분</td><td class=\"num\">12만~20만 동</td><td class=\"num\">18만~22만 동</td></tr>")
    s = rep(s, "그랩이 가장 예측 가능하고, 빈버스(17·19번)는 1회 <b>50,000동</b>입니다. 북부 빈펄 권역은 40km·1시간이라 예약 차량이 안전합니다.",
            "그랩이 가장 예측 가능하고, 빈버스(17·19번)는 1회 <b>50,000동</b>(2026-01-01부터 유료 · 빈원더스·빈펄 사파리 입장권 QR·빈펄 지정 숙소 투숙객은 무료)입니다. 공항버스 11번은 50,000동·05:40~17:10입니다. 북부 빈펄 권역은 40km·1시간이라 예약 차량이 안전합니다.")
    s = rep(s, "공항 이동 요금은 푸꾸옥국제공항 안내와 현지 교통 안내를 참고했고, 동화는 2026년 11월 30일 고시(100동 = 5.17원)로 환산했습니다.",
            "공항 이동 요금은 푸꾸옥국제공항 안내와 현지 교통 안내를 참고했고, 동화는 2026년 11월 30일 고시(100동 = 5.17원)로 환산했습니다. 케이블카 운행 시간·2일 콤보(1,700,000동)·사파리 입장 마감·공항 이동 시간은 2026년 12월 28일에 다시 확인했습니다.")
    s = s.replace("혼똔", "혼똠")
    assert "혼똔" not in s and "2,040,000" not in s and "15~20분" not in s
    p.write_text(s, encoding="utf-8")


def fix_course3n4d() -> None:
    p = GUIDES / f"{C3}.html"
    s = p.read_text(encoding="utf-8")
    s = rep(s, "환율은 <b>100동 = 5.21원</b>(트립픽 2026-11-25 고시)입니다.</p>",
            "환율은 <b>100동 = 5.21원</b>(트립픽 2026-11-25 고시)입니다. 케이블카 운행 시간·공항 이동·빈버스 운임은 2026년 12월 28일에 다시 확인했습니다.</p>")
    s = rep(s, "<p>푸꾸옥 국제공항(PQC)은 섬 중앙 즈엉동 바로 옆이라, 시내 숙소는 차로 10~15분입니다. 문제는 남부와 북부입니다. <b>북부 그랜드월드 방면은 빈원더스 공식 안내대로 공항↔그랜드월드 무료 빈버스(VinBus)</b>가 있어 숙소가 그 단지 안이면 교통비가 0원입니다. 남부 선셋타운과 즈엉동 시내는 그랩·택시를 쓰거나 숙소 픽업을 요청해야 합니다.</p>",
            "<p>푸꾸옥 국제공항(PQC)은 섬 중앙 즈엉동 바로 옆이라, 시내 숙소는 차로 <b>15~25분</b>(약 10km)입니다. 공항→즈엉동은 그랩 12만~20만 동·택시 18만~22만 동이고, 공항버스 11번은 50,000동·05:40~17:10입니다. 문제는 남부와 북부입니다. <b>공항↔그랜드월드는 빈버스(VinBus) 17·19번</b>이 다니지만 2026년 1월 1일부터 일반 승객은 구간 내 20,000동·전 구간 50,000동이고, 빈원더스·빈펄 사파리 입장권 QR 소지자와 빈펄 지정 숙소 투숙객만 무료입니다(단지 내 V1~V5 순환 셔틀은 전원 무료). 남부 선셋타운과 즈엉동 시내는 그랩·택시를 쓰거나 숙소 픽업을 요청해야 합니다.</p>")
    s = rep(s, "<div class=\"tb-h\"><b>공항 → 숙소 이동</b><span>빈원더스 공식 안내·현지 운행 기준 2026-11 확인</span></div>",
            "<div class=\"tb-h\"><b>공항 → 숙소 이동</b><span>빈원더스 공식 안내·현지 운행 기준 2026-12-28 확인</span></div>")
    s = rep(s, "        <tr><td><b>빈버스(VinBus)</b></td><td>공항 ↔ 그랜드월드(북부)</td><td><b>무료</b></td><td>북부 리조트·사파리 일정이 중심일 때</td></tr>",
            "        <tr><td><b>빈버스(VinBus 17·19번)</b></td><td>공항 ↔ 그랜드월드(북부)</td><td><b>20,000~50,000동</b> (입장권 QR·빈펄 숙소 무료)</td><td>북부 리조트·사파리 일정이 중심일 때</td></tr>")
    s = rep(s, "        <tr><td>그랩·택시</td><td>즈엉동 시내 10~15분 / 선셋타운 30~40분</td><td>거리·시간대 따라 다름(앱 표시가)</td><td>남부·시내 숙소, 짐이 많을 때</td></tr>",
            "        <tr><td>그랩·택시</td><td>즈엉동 시내 15~25분 / 선셋타운 30~40분</td><td>그랩 12만~20만 동 · 택시 18만~22만 동(즈엉동)</td><td>남부·시내 숙소, 짐이 많을 때</td></tr>")
    s = rep(s, "운행은 2026년 1월 1일부터 <b>09:30~11:30, 13:30~14:00, 15:30~17:30</b> 네 구간입니다. 오전 첫 구간을 타면 오후 내내 워터파크를 쓸 수 있고, 마지막 구간은 노을과 겹칩니다.",
            "운행은 2026년 11월 선월드 공지 기준 <b>09:00~11:30, 13:30~17:00</b> 두 구간입니다(아쿠아토피아 09:45~16:45, 엑조티카 09:30~16:45). 오전 구간을 타면 오후 4시 무렵까지 워터파크를 쓰고 내려올 수 있습니다.")
    s = rep(s, "<tr><td>2일</td><td>선셋타운 이동 → 케이블카 09:30 구간</td>", "<tr><td>2일</td><td>선셋타운 이동 → 케이블카 09:00 구간</td>")
    s = rep(s, "<tr><td>5일</td><td>공항(빈버스 무료)</td><td>—</td></tr>", "<tr><td>5일</td><td>공항(빈버스 17번 50,000동)</td><td>—</td></tr>")
    s = rep(s, "사파리는 오전 9시에 열고 <b>오후 3시 이후 입장이 막힙니다</b>.", "사파리는 09:00~16:00이고 <b>15:00 이후 입장이 막힙니다</b>(사파리 버스 구역도 15:00 입장 마감).")
    s = rep(s, "공항 이동이 무료(빈버스)인지, 그랩을 타는지도 2인 왕복 3만~6만 원 차이를 만듭니다.", "공항 이동이 빈버스(1인 20,000~50,000동)인지, 그랩(즈엉동 12만~20만 동)인지도 큰 차이를 만듭니다.")
    s = rep(s, "케이블카는 운행 구간이 네 번뿐이라 연말·설 연휴에는 09:30 구간이 먼저 마감됩니다.", "케이블카는 하루 두 구간만 운행하니 연말·설 연휴에는 09:00 구간이 먼저 마감됩니다.")
    assert "09:30~11:30" not in s and "09:30 구간" not in s and "10~15분" not in s and "빈버스 무료" not in s
    p.write_text(s, encoding="utf-8")


def fix_4cities() -> None:
    p = GUIDES / f"{C4}.html"
    s = p.read_text(encoding="utf-8")
    s = rep(s, "<td>깜라인 38km·49분</td><td>10~15분</td></tr>", "<td>깜라인 38km·49분</td><td>15~25분</td></tr>")
    s = rep(s, "<tr><td>푸꾸옥</td><td>푸꾸옥(PQC)</td><td>택시·빈버스</td><td>즈엉동 10~15분</td><td>10~15분</td></tr>",
            "<tr><td>푸꾸옥</td><td>푸꾸옥(PQC)</td><td>택시·빈버스</td><td>즈엉동 15~25분</td><td>15~25분</td></tr>")
    s = rep(s, "<tr><td>푸꾸옥</td><td>공항↔그랜드월드 빈버스</td><td>무료</td><td>0원</td></tr>",
            "<tr><td>푸꾸옥</td><td>공항↔그랜드월드 빈버스 17·19번</td><td>20,000~50,000동</td><td>1,030~2,575원</td></tr>")
    p.write_text(s, encoding="utf-8")


def fix_guides_json() -> None:
    backup("guides.json")
    gp = DATA / "guides.json"
    g = json.loads(gp.read_text(encoding="utf-8"))
    by = {x["slug"]: x for x in g["guides"]}

    gw = by[GW]
    gw["desc"] = gw["desc"].replace("2026-12-03 확인값", "2026-12-28 확인값")
    gw["fxNote"] = "1동 = 0.0515원(2026-12-28 고시)"
    gw["updated"] = DATE
    for i, (q, a) in enumerate(gw["faq"]):
        if "공항에서" in q:
            gw["faq"][i][1] = ("그랜드월드까지 차로 50분, 선셋타운까지 30분입니다. 택시 300,000~400,000동, 유료 셔틀 100,000동 안팎이고, "
                               "공항↔그랜드월드 빈버스 17·19번은 일반 20,000~50,000동(빈원더스·사파리 입장권 QR·빈펄 숙소 투숙객은 무료)입니다.")
    by[GW] = walk_replace(gw, "혼톰", "혼똠")

    ht = by[HT]
    ht = walk_replace(ht, "혼똔", "혼똠")
    ht["updated"] = DATE
    by[HT] = ht

    c3 = by[C3]
    c3 = walk_replace(c3, "혼똔", "혼똠")
    c3["desc"] = c3["desc"].replace("공항 무료 빈버스", "공항 빈버스 17·19번(일반 20,000~50,000동·입장권 QR 무료)")
    c3["updated"] = DATE
    for i, (q, a) in enumerate(c3["faq"]):
        if "케이블카는 몇 시" in q:
            c3["faq"][i][1] = ("2026년 11월 선월드 공지 기준 운행이 09:00~11:30, 13:30~17:00 두 구간입니다(아쿠아토피아 09:45~16:45, 엑조티카 09:30~16:45). "
                               "오전 구간을 타면 오후 4시 무렵까지 워터파크를 쓰고 내려올 수 있어, 연말·설 연휴에는 09:00 구간이 먼저 마감됩니다.")
        if "무료 빈버스" in a:
            c3["faq"][i][1] = a.replace("공항에서 무료 빈버스로 이동합니다.",
                                        "공항에서 빈버스 17·19번으로 이동합니다(일반 20,000~50,000동, 입장권 QR·빈펄 숙소 투숙객은 무료).")
    by[C3] = c3

    c4 = by[C4]
    c4["desc"] = c4["desc"].replace("푸꾸옥 10~15분", "푸꾸옥 15~25분")
    c4["updated"] = DATE
    by[C4] = c4

    g["guides"] = list(by.values())
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def fix_guide_extra() -> None:
    backup("guide_extra.json")
    ep = DATA / "guide_extra.json"
    e = json.loads(ep.read_text(encoding="utf-8"))
    ex = e["guides"]
    gw = ex[GW]
    gw["regions"] = ["vn"]
    gw["takeaway"] = ("그랜드월드 무료, 혼똠 케이블카 왕복 850,000동(43,775원)·09:00~11:30/13:30~17:00, 키스오브더씨 3만 7천 원~, "
                      "심포니 2만 6천 원~. 12월 일몰 17:45, 공연 20:00. 무비자 45일.")
    facts = [f for f in gw.get("facts", []) if f[0] != "혼똠 케이블카"]
    facts.insert(1, ["혼똠 케이블카", "850,000동 · 43,775원"])
    gw["facts"] = facts
    ex[GW] = gw

    ht = walk_replace(ex[HT], "혼똔", "혼똠")
    ht["takeaway"] = ht["takeaway"].replace("09~11:30·13:30~17시", "09:00~11:30·13:30~17:00")
    if not any(f[0] == "2일 콤보" for f in ht.get("facts", [])):
        ht.setdefault("facts", []).append(["2일 콤보", "1,700,000동"])
    ex[HT] = ht

    c3 = ex[C3]
    c3["takeaway"] = ("3박4일은 남부 케이블카(850,000동, 아쿠아토피아 포함)나 북부 사파리·빈원더스 중 하나만, 4박5일은 양쪽을 도는 구성이 이동을 덜 씁니다. "
                      "공항↔그랜드월드는 빈버스 17·19번(일반 20,000~50,000동, 입장권 QR·빈펄 숙소 무료)이 다닙니다.")
    if not any(f[0] == "빈버스 17·19번" for f in c3.get("facts", [])):
        c3.setdefault("facts", []).append(["빈버스 17·19번", "20,000~50,000동 · 입장권 QR 무료"])
    ex[C3] = c3
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def fix_city_hub() -> None:
    backup("city_hubs.json")
    hp = DATA / "city_hubs.json"
    h = json.loads(hp.read_text(encoding="utf-8"))
    hub = [x for x in h["cities"] if x["slug"] == "phuquoc"][0]
    hub["updated"] = DATE
    hub["metaDesc"] = ("푸꾸옥 여행 숙소·케이블카·사파리 총정리. 숙소 5곳 1박 7만 983원~59만 2,363원(2인), 공항→즈엉동 15~25분, "
                       "혼똠 케이블카 850,000동, 빈펄 사파리 950,000동, 빈원더스+사파리 1일 콤보 1,500,000동, 2일 콤보 1,700,000동. 2026년 12월 28일 확인.")
    hub["intro"] = ("푸꾸옥은 즈엉동 시내와 롱비치 리조트, 남쪽 즈엉바오(선셋타운) 세 구역으로 나뉩니다. 공항에서 즈엉동까지는 약 10km·차로 15~25분"
                    "(그랩 12만~20만 동·택시 18만~22만 동·공항버스 11번 50,000동)이고, 그랜드월드 방면은 빈버스 17·19번이 일반 승객 20,000~50,000동, "
                    "빈원더스·빈펄 사파리 입장권 QR 소지자와 빈펄 지정 숙소 투숙객은 무료입니다. 숙소는 1박·2인 기준 시 스타 리조트 7만 983원부터 "
                    "세일링클럽 2베드룸 빌라 59만 2,363원까지입니다. 혼똠 케이블카 850,000동, 빈펄 사파리 950,000동, 빈원더스+사파리 1일 콤보 "
                    "1,500,000동이라 3박4일에는 하나만 고르는 편이 낫습니다. 12월 강수량이 60mm로 연중 가장 건조합니다.")
    hub["foodFallback"] = ("푸꾸옥 먹거리 실확인 값(2026-12-28 · 100동=5.15원): ① 분꾸어이(푸꾸옥식 쌀국수) 35,000~85,000동(1,800~4,400원, 끼엔싸이 등) "
                           "② 야시장 해산물 구이 한 접시 100,000~300,000동(5,150~15,450원) — 오징어·새우·가리비, 2026년 4월 강변 노점 철거로 규모가 줄어 17:00~24:00 운영(가게 대부분 17:30부터) "
                           "③ 가리비 구이 1개 10,000~15,000동·굴 구이 1개 20,000~30,000동·왕새우 100g 250,000~400,000동 "
                           "④ 빈산 씨푸드(즈엉동, 야시장 도보 4분) 맛조개 마늘버터 볶음 145,000동·그루퍼 간장 찜 280,000동·해물 라면 185,000동 "
                           "⑤ 게살 볶음밥 80,000~150,000동·반짱느엉 25,000~60,000동·고이까짝(청어 회 무침) 150,000~300,000동 "
                           "⑥ 라코이 해산물(즈엉동, 10:00~23:00) 타이거새우 1kg 850,000동·꽃게 1kg 890,000동. 해산물은 1kg·100g 단위와 조리비 포함 여부를 주문 전에 확인하세요.")
    hub["giftFallback"] = ("푸꾸옥 선물·기념품 실확인 값(2026-12 · ZOZOLUCK 즈엉동점 07:30~23:00 가격): ① 푸꾸옥 피시소스(느억맘) 카이호안 43N 215ml 68,000동·520ml 226,000동, "
                           "90ml 6병 세트 392,000동(위탁 수하물) ② 푸꾸옥 후추 흑후추 그라인더 50g 65,000동·적후추 그라인더 70,000동·백후추 200g 119,000동 "
                           "③ 심 와인 500ml 145,000~169,000동·750ml 249,000동·심 젤리 100g 39,000동·심 시럽 250ml 90,000동 "
                           "④ 말린 망고 100g 29,000동·500g 140,000동 ⑤ 해피너츠 캐슈넛 250g 193,000동·쭝응우옌 레전드 연유 커피 9포 118,000동 "
                           "⑥ 푸꾸옥 풍경 냉장고 자석 48,000동·수제 입체 카드 85,000~99,000동. 피시소스는 베트남항공 기준 1인 3L까지 위탁 수하물이며 플라스틱 병을 고르세요.")
    tips = []
    for t in hub.get("tips", []):
        if t["k"] == "공항 → 즈엉동":
            t["v"] = "약 10km · 차로 15~25분 · 그랩 12만~20만 동 · 택시 18만~22만 동 · 공항버스 11번 50,000동"
        elif t["k"] == "케이블카·사파리":
            t["v"] = "혼똠 케이블카 850,000동(09:00~11:30·13:30~17:00) · 빈펄 사파리 950,000동(09:00~16:00·15:00 입장 마감)"
        tips.append(t)
    keys = [t["k"] for t in tips]
    add = [
        {"k": "푸꾸옥 3숫자",
         "v": "혼똠 케이블카 왕복 850,000동(43,775원) · 빈펄 사파리 950,000동(48,925원) · 빈원더스+사파리 1일 콤보 1,500,000동(77,250원) — 2026-12-28 환율 100동=5.15원"},
        {"k": "공항 ↔ 그랜드월드",
         "v": "빈버스 17·19번 일반 20,000~50,000동(2026-01-01부터 유료) · 빈원더스·사파리 입장권 QR·빈펄 지정 숙소 투숙객은 무료 · 단지 내 V1~V5 순환 셔틀 무료 · 유료 셔틀 100,000동 안팎"},
    ]
    for a in add:
        if a["k"] not in keys:
            tips.insert(1 if a["k"] == "푸꾸옥 3숫자" else 2, a)
    hub["tips"] = tips
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def fix_courses() -> None:
    backup("courses.json")
    cp = DATA / "courses.json"
    c = json.loads(cp.read_text(encoding="utf-8"))
    rec = [x for x in c["courses"] if x.get("id") == "phu_quoc"][0]
    why = rec["why"]
    for i, w in enumerate(why):
        if "빈버스가 무료" in w:
            why[i] = "공항↔그랜드월드(북부)는 빈버스 17·19번이 다니고, 2026년 1월부터 일반 승객은 20,000~50,000동(빈원더스·사파리 입장권 QR·빈펄 숙소 투숙객은 무료)입니다."
    rec["days"][0]["memo"] = rec["days"][0]["memo"].replace("10~15분", "15~25분")
    rec["days"][1]["memo"] = rec["days"][1]["memo"].replace("09:30 구간", "09:00 구간")
    rec["days"][3]["memo"] = "출국 3시간 전 공항. 북부 숙소면 빈버스 17번(50,000동·입장권 QR 무료) 시간을 확인하세요."
    cp.write_text(json.dumps(c, ensure_ascii=False) + "\n", encoding="utf-8")


def fix_misc() -> None:
    tp = DATA / "tripcom.json"
    backup("tripcom.json")
    s = tp.read_text(encoding="utf-8")
    if "혼똔" in s:
        tp.write_text(s.replace("혼똔", "혼똠"), encoding="utf-8")
    pc = DATA / "photo_credits.json"
    if pc.exists():
        backup("photo_credits.json")
        d = json.loads(pc.read_text(encoding="utf-8"))
        d = walk_replace(d, "혼똔", "혼똠")
        pc.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> int:
    fix_grand_world()
    fix_hon_thom()
    fix_course3n4d()
    fix_4cities()
    fix_guides_json()
    fix_guide_extra()
    fix_city_hub()
    fix_courses()
    fix_misc()
    print("v129 Phu Quoc fix done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
