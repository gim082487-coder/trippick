#!/usr/bin/env python3
"""v127: 나고야 백로그 정비(40호 쇼츠 백로그 15건 중 핵심 5항목).

    python3 tools/v127_nagoya_fix.py

 1. nagoya-3n4d-course-budget — 요금 개정(2026-12-01)·환율(825.58원)·기준일 갱신
 2. nagoya-legoland-nabana-no-sato-guide — 지브리파크 권종 정정·나고야성 1,000엔 통일·나바나 연말 구간
 3. /nagoya 허브 — foodFallback·giftFallback 실값, '나고야 3숫자' 팁, 스탠더드 vs 프리미엄, updated
 4. guide_extra 나고야 facts 보강
 5. TNA5223128 쿠폰(~12/31) 만료일 명시 유지
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
G = ROOT / "content" / "guides"
DATE = "2026-12-26"


def sub(text: str, old: str, new: str, count: int = -1) -> str:
    if old not in text:
        raise SystemExit(f"찾지 못함: {old[:70]!r}")
    return text.replace(old, new) if count < 0 else text.replace(old, new, count)


def fix_3n4d(html: str) -> str:
    html = sub(html,
               "값은 2026년 11월 27일에 확인했습니다. 명철·나고야시 교통국·지브리파크·기후버스·JR 서일본의 공식 요금표를 썼고, 환율은 <b>100엔 = 844.26원</b>입니다. 숙소 값은 트립닷컴 2026-11-27 조회·세금 포함 1박 최저가입니다.",
               "값은 2026년 12월 26일에 다시 확인했습니다. 명철·나고야시 교통국·지브리파크·기후버스·노히버스·JR 서일본의 공식 요금표를 썼고, 환율은 <b>100엔 = 825.58원</b>(2026-12-26 09:02 고시)입니다. 숙소 값은 트립닷컴 2026-11-27 조회·세금 포함 1박 최저가입니다.")
    html = sub(html, "2026-11 확인 · 100엔 844.26원", "2026-12-26 확인 · 100엔 825.58원")
    html = sub(html, "2026-11 확인", "2026-12-26 확인")
    # 지브리파크 가는 법 — 메이테츠 직행버스 1,500엔(2026-12-01 개정)
    html = sub(html,
               "<tr><td>가는 법</td><td>지하철 히가시야마선 후지가오카 → 리니모 → 아이치 기념공원역</td></tr>",
               "<tr><td>가는 법</td><td>지하철 히가시야마선 후지가오카 → 리니모 → 아이치 기념공원역(710엔·45~50분) · 메이테츠 직행버스 1,500엔(2026-12-01 개정)·40분·예약 불가</td></tr>")
    # 농히버스 2,900엔 개정
    html = sub(html,
               "<tr><td>시라카와고 → 다카야마</td><td>농히버스</td><td>2,800엔</td><td>약 50분</td><td>일부 예약제</td></tr>",
               "<tr><td>시라카와고 → 다카야마</td><td>농히버스</td><td>2,900엔(2026-12-01 개정)</td><td>약 50분</td><td>일부 예약제</td></tr>")
    html = sub(html, "다카야마는 3,600엔(웹 구매 3,300엔)·약 2시간 45분입니다.</p>",
               "다카야마는 3,600엔(웹 구매 3,300엔)·약 2시간 45분입니다. 시라카와고↔다카야마 농히버스는 2026년 12월 1일부터 2,900엔입니다.</p>")
    # 히다 소요시간 2시간 15~30분
    html = sub(html,
               "<tr><td>다카야마 → 나고야</td><td>JR 특급 히다</td><td>6,140엔(지정석)</td><td>2시간 30분</td><td>JR 네트 예약</td></tr>",
               "<tr><td>다카야마 → 나고야</td><td>JR 특급 히다</td><td>6,140엔(지정석)</td><td>2시간 15~30분</td><td>JR 네트 예약</td></tr>")
    # 환율 844.26 → 825.58 기준 원화 환산 일괄
    krw = {
        "1만 131~1만 6,885원": "9,907~1만 6,512원",
        "2만 5,328~4만 1,792원": "2만 4,767~4만 866원",
        "1만 131~1만 5,197원": "9,907~1만 4,860원",
        "3,377~5,910원": "3,302~5,779원", "3,377~5,066원": "3,302~4,953원",
        "1,773~2,871원": "1,734~2,807원",
        "1만 2,073원": "1만 1,806원", "8,274원": "8,091원", "1만 6,885원": "1만 6,512원",
        "12만 6,639원": "12만 3,837원", "6,416원": "6,274원", "7,345원": "7,182원",
        "5,234원": "5,119원", "58만 205원": "57만 4,233원",
        "58만 원": "57만 원", "4만 8,291원": "4만 7,223원", "2만 5,665원": "2만 5,098원",
        "5만 7,579원": "5만 6,304원", "12만 1,573원": "11만 8,884원", "3만 7,142원": "3만 6,326원",
    }
    for old, new in krw.items():
        html = sub(html, old, new)
    return html


def fix_legoland(html: str) -> str:
    html = sub(html,
               "<tr><td>지브리 파크</td><td class=\"num\">3,300~4,500엔</td><td>초등+</td><td>예약제</td></tr>",
               "<tr><td>지브리 파크</td><td class=\"num\">3,300~7,800엔</td><td>초등+</td><td>스탠더드 3,300/3,800엔 · 프리미엄 7,300/7,800엔 · 예약제</td></tr>")
    html = sub(html, "<tr><td>2일차</td><td>10:00</td><td>나고야성</td><td class=\"num\">500엔</td></tr>",
               "<tr><td>2일차</td><td>10:00</td><td>나고야성</td><td class=\"num\">1,000엔</td></tr>")
    html = sub(html, "<tr><td>나고야성</td><td class=\"num\">500엔</td><td>2시간</td></tr>",
               "<tr><td>나고야성</td><td class=\"num\">1,000엔</td><td>2시간</td></tr>")
    html = sub(html, "나고야성 500엔, 아츠타 신궁 무료, 오스 상점가 무료입니다.",
               "나고야성 1,000엔(2026년 10월 1일 인상), 아츠타 신궁 무료, 오스 상점가 무료입니다.")
    html = sub(html, "12월 23~25일은 날짜 지정 5,500엔입니다.</p>",
               "12월 23~25일은 날짜 지정 5,500엔이고, 12월 26일~2월 28일은 다시 편의점 3,000엔·현장 3,200엔 구간입니다.</p>")
    html = sub(html, "2026년 12월 3일에 확인했습니다. 레고랜드는 날짜마다 등급이 달라 같은 1일권이 3,100엔 차이 납니다.</p>",
               "2026년 12월 3일에 확인했습니다. 레고랜드는 날짜마다 등급이 달라 같은 1일권이 3,100엔 차이 납니다. 나고야성 입장료(2026년 10월 1일 인상)·지브리파크 권종·나바나 12월 26일~2월 28일 구간은 2026년 12월 26일에 다시 확인했습니다.</p>")
    html = sub(html, "<b>나고야 시내</b><span>2026-12-03</span>", "<b>나고야 시내</b><span>2026-12-26</span>")
    html = sub(html, "<b>나바나 입장료</b><span>2026-12-03 · 엔</span>", "<b>나바나 입장료</b><span>2026-12-26 · 엔</span>")
    return html


FOOD = ("나고야메시 실확인 가격(2026-12-26 · 1엔=8.2558원): ① 히쓰마부시 3,000~4,950엔(아츠타호라이켄 4,950엔·40,866원) "
        "② 미소카쓰 1,200~2,000엔(야바톤 본점) ③ 기시멘 400~700엔 ④ 데바사키 4개 400~600엔(세카이노야마짱·후라이보) "
        "⑤ 미소니코미 우동 1,200~1,800엔(야마모토야). 점심 히쓰마부시·저녁 미소카쓰로 나누면 2인 하루 1만 엔 안쪽입니다.")
GIFT = ("나고야 기념품 실확인 가격(2026-12-26 · 세금 포함 · 1엔=8.2558원): ① 유카리 새우 센베이 8매 691엔(5,705원)·12매 1,080엔·황금 캔 10매 918엔 "
        "② 원조 샤치모나카 6개입 980~1,080엔(약 8,091원) ③ 아카후쿠 8개입 900엔(7,430원) ④ 오구라 토스트 랑그드샤 10매 1,240엔(10,237원) "
        "⑤ 카에루 만주 6개입 945엔·3개 486엔 ⑥ 미소니코미 우동 2식 1,542엔·히쓰마부시 도시락 4,650엔. 나고야역 PLUSTA·메이테츠 백화점에서 팝니다.")


def main() -> int:
    # 1) HTML 2편
    p = G / "nagoya-3n4d-course-budget.html"
    if not (G / "nagoya-3n4d-course-budget.html.bak-v127pre").exists():
        shutil.copy2(p, G / "nagoya-3n4d-course-budget.html.bak-v127pre")
    p.write_text(fix_3n4d(p.read_text(encoding="utf-8")), encoding="utf-8")

    p2 = G / "nagoya-legoland-nabana-no-sato-guide.html"
    if not (G / "nagoya-legoland-nabana-no-sato-guide.html.bak-v127pre").exists():
        shutil.copy2(p2, G / "nagoya-legoland-nabana-no-sato-guide.html.bak-v127pre")
    p2.write_text(fix_legoland(p2.read_text(encoding="utf-8")), encoding="utf-8")

    # 2) guides.json
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v127nagoyapre").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v127nagoyapre")
    gd = json.loads(gp.read_text(encoding="utf-8"))
    by = {x["slug"]: x for x in gd["guides"]}

    x = by["nagoya-3n4d-course-budget"]
    x["updated"] = DATE
    x["fxNote"] = "100엔 825.58원 · 2026-12-26 고시 기준"
    x["desc"] = ("나고야 3박4일(2026-12). 뮤스카이 1,430엔·28~34분, 지하철 24시간 760엔, 지브리파크 스탠더드 3,300/3,800엔, "
                 "나고야성 1,000엔, 시라카와고 3,600~4,700엔, 다카야마 3,600엔, 2인 57만 원.")

    x = by["nagoya-legoland-nabana-no-sato-guide"]
    x["updated"] = DATE
    x["fxNote"] = "엔 기준 · 100엔 = 825.58원(2026-12-26 09:02 고시)"
    x["desc"] = ("나고야 레고랜드와 나바나노사토 일루미네이션을 1박2일로 도는 코스. 레고랜드 4,900~8,000엔, 나바나 3,000엔"
                 "(12/23~25 5,500엔·12/26~2/28 3,000엔), 나고야성 1,000엔, 12월 26일 확인값.")
    gp.write_text(json.dumps(gd, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 3) guide_extra.json
    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v127nagoyapre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v127nagoyapre")
    ex = json.loads(ep.read_text(encoding="utf-8"))["guides"]

    ex["nagoya-3n4d-course-budget"]["takeaway"] = (
        "나고야 3박4일은 지브리파크(스탠더드 3,300/3,800엔·프리미엄 7,300/7,800엔)와 시라카와고 당일치기(왕복 3,600~4,700엔)를 넣고, "
        "센트레아는 뮤스카이 1,430엔으로 들어오면 2인 현지 경비 57만 원(100엔 825.58원)입니다.")
    ex["nagoya-3n4d-course-budget"]["facts"] = [
        ["지브리파크", "스탠더드 3,300/3,800엔 · 프리미엄 7,300/7,800엔"],
        ["센트레아→나고야", "뮤스카이 1,430엔 · 28분"],
        ["시라카와고 버스", "2,900엔(다카야마→시라카와고 · 2026-12-01 개정)"],
    ]
    gh = ex["nagoya-ghibli-shirakawago-takayama-course"]
    gh["facts"] = [[k, ("2,900엔(다카야마→시라카와고 · 2026-12-01 개정)" if k == "시라카와고 버스" else v)] for k, v in gh["facts"]]
    lg = ex["nagoya-legoland-nabana-no-sato-guide"]
    lg["takeaway"] = ("레고랜드 성인 4,900~8,000엔·아이 3,700~5,400엔, 나바나 3,000엔(12/23~25 5,500엔·12/26~2/28 3,000엔), "
                      "나고야성 1,000엔(2026-10-01 인상). 1박2일로 나눠야 합니다.")
    lg["facts"] = [["레고랜드", "4,900엔~"], ["나바나", "3,000엔"], ["나고야성", "1,000엔"]]
    ep.write_text(json.dumps(json.loads(ep.read_text(encoding="utf-8")) | {"guides": ex}, ensure_ascii=False, indent=1) + "\n",
                  encoding="utf-8")

    # 4) city_hubs.json — /nagoya
    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v127nagoyapre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v127nagoyapre")
    hd = json.loads(hp.read_text(encoding="utf-8"))
    hub = [c for c in hd["cities"] if c["slug"] == "nagoya"][0]
    hub["foodFallback"] = FOOD
    hub["giftFallback"] = GIFT
    hub["metaDesc"] = ("나고야 여행 숙소·지브리파크·시라카와고 총정리. 숙소 5곳 1박 6만 6,144원~21만 7,056원(2인), 뮤스카이 1,430엔·28~34분, "
                       "지브리파크 스탠더드 3,300/3,800엔·프리미엄 7,300/7,800엔, 시라카와고 3,600~4,700엔. 2026년 12월 26일 확인.")
    tips = [t for t in hub.get("tips") or [] if t.get("k") not in ("나고야 3숫자", "지브리파크 스탠더드 vs 프리미엄")]
    out_tips = [
        {"k": "나고야 3숫자", "v": "뮤스카이 1,430엔 · 지브리파크 3,300엔 · 시라카와고 3,600엔"},
    ]
    for t in tips:
        if t["k"] == "클룩 겨울 투어 5%":
            out_tips.append({"k": t["k"], "v": "삿포로·나고야 겨울 투어 5% 코드 TNA5223128 — 만료 ~12/31 · 2026-12-25 클룩 제휴 뉴스레터"})
        elif t["k"] == "지브리파크":
            out_tips.append({"k": "지브리파크", "v": "스탠더드 3,300엔(평일)·3,800엔(주말) · 프리미엄 7,300/7,800엔 · 2개월 전 10일 예약"})
            out_tips.append({"k": "지브리파크 스탠더드 vs 프리미엄", "v": "스탠더드 3,300/3,800엔은 대창고·모노노케 마을·마녀의 골짜기, 프리미엄 7,300/7,800엔은 5개 구역+건물 내부 5채(오키노 저택·하울 성·마녀의 집 등)"})
        elif t["k"] == "시라카와고":
            out_tips.append({"k": "시라카와고", "v": "당일버스 왕복 3,600~4,700엔 · 다카야마 3,600엔 · 다카야마→시라카와고 농히버스 2,900엔(2026-12-01 개정)"})
        elif t["k"] == "공항 → 나고야역":
            out_tips.append(t)
            out_tips.append({"k": "공항 → 지브리파크", "v": "메이테츠 직행버스 1,500엔(2026-12-01 개정)·40분 · 지하철+리니모 710엔·45~50분"})
        else:
            out_tips.append(t)
    hub["tips"] = out_tips
    hub["updated"] = DATE
    hp.write_text(json.dumps(hd, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("nagoya fix 완료 · tips", len(out_tips))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
