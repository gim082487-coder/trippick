#!/usr/bin/env python3
"""v121 백로그 — 상하이 34호 쇼츠에서 발굴한 불일치 정리.

    python3 tools/v121_shanghai_fix.py

1) 중국 무비자 만료일 2026-12-31 → 2028-12-31 (city_hubs 상하이, guide_extra 5편, courses 베이징)
2) 위안화 환율을 fx.json 2026-12-20 고시 1위안 = 199.72원으로 통일
   (상하이 2박3일·3박4일 / 중국 무비자·알리페이 / 항저우 2박3일) 및 원화 셀 재계산
3) 자기부상열차 40위안 할인 조건 정정 — 공식 smtdc.com 요금표 기준
   · 매표 창구에서 당일 항공권 제시(1인 1매 한도) → 40위안
   · 실물 상하이 교통카드 태그 → 40위안
   · 해외 비접촉 카드·알리페이/위챗 QR 태그 → 50위안 정가(할인 불가)
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"


def edit(path: Path, pairs: list[tuple[str, str]], must: bool = True) -> int:
    s = path.read_text(encoding="utf-8")
    n = 0
    for old, new in pairs:
        c = s.count(old)
        if c == 0 and must:
            print(f"  ! 없음 {path.name}: {old[:70]}")
        n += c
        s = s.replace(old, new)
    path.write_text(s, encoding="utf-8")
    return n


def main() -> int:
    # ---------- 1) JSON 데이터 ----------
    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v121shpre").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v121shpre")
    e = json.loads(ep.read_text(encoding="utf-8"))
    ge = e["guides"]

    ge["shanghai-2n3d-3n4d-course"]["takeaway"] = (
        "2028년 12월 31일까지 30일 무비자입니다. 공항은 지하철 7위안, "
        "2인 현지 경비는 2박3일 56만·3박4일 73만 원입니다.")
    ge["shanghai-2n3d-3n4d-course"]["facts"][0][1] = "30일 · 2028-12-31까지"

    ge["beijing-3n4d-course"]["takeaway"] = (
        "자금성은 겨울 40위안이고 7일 전 20:00(한국 21:00)에 표가 열립니다. "
        "무비자는 2028-12-31까지 30일이고, 공항철도는 25위안 정액입니다.")

    ge["china-visa-free-alipay-wechat-pay-guide"]["takeaway"] = (
        "중국은 2028년 12월 31일까지 30일 무비자이고, 결제는 알리페이·위챗페이에 해외 카드를 붙여 합니다. "
        "200위안 이하는 수수료가 없고 넘으면 3%이므로, 큰 결제는 카드나 현금이 낫습니다.")
    ge["china-visa-free-alipay-wechat-pay-guide"]["facts"][0][1] = "30일 · ~2028-12-31"

    ge["chengdu-3n4d-course-guide"]["takeaway"] = (
        "무비자는 2028년 12월 31일까지 30일. 판다기지 55위안은 14일 전부터 실명 예약이고, "
        "톈푸공항에서 18호선으로 33분·10위안입니다.")

    ge["xian-terracotta-3n4d-guide"]["takeaway"] = (
        "병마용 120위안(7일 전 여권 예약), 성벽 54위안, 공항 14호선 7위안. "
        "12월 마지막 입장 16:30, 무비자는 2028-12-31까지.")
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("guide_extra 5편 정정")

    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v121shpre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v121shpre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    for hub in h["cities"]:
        if hub["slug"] != "shanghai":
            continue
        hub["intro"] = hub["intro"].replace(
            "한국 여권은 2026년 12월 31일까지 30일 무비자이고, 푸둥공항에서 인민광장까지 지하철 7위안·자기부상 50위안입니다.",
            "한국 여권은 2028년 12월 31일까지 30일 무비자이고, 푸둥공항에서 인민광장까지 지하철 7위안·자기부상 50위안(당일 항공권·상하이 교통카드 40위안)입니다.")
        for tip in hub.get("tips") or []:
            if tip["k"] == "무비자":
                tip["v"] = "한국 일반여권 30일 무비자(2028-12-31까지). 여권 유효기간 6개월 이상 권장"
            if tip["k"] == "공항 → 인민광장":
                tip["v"] = "지하철 7위안, 자기부상 50위안(당일 항공권·상하이 교통카드 40위안, 용양로 환승). 푸동공항에서 시내까지 50~70분"
        hub["updated"] = "2026-12-20"
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("city_hubs 상하이 정정")

    cp = DATA / "courses.json"
    if not (DATA / "courses.json.bak-v121shpre").exists():
        shutil.copy2(cp, DATA / "courses.json.bak-v121shpre")
    c = json.loads(cp.read_text(encoding="utf-8"))
    s = json.dumps(c, ensure_ascii=False)
    s = s.replace("무비자 30일은 2026-12-31까지라 연말 일정은 시한을 확인해야 합니다.",
                  "무비자 30일은 2028-12-31까지입니다.")
    cp.write_text(s + "\n", encoding="utf-8")
    print("courses 베이징 정정")

    # ---------- 2) 상하이 2박3일·3박4일 ----------
    sh = GUIDES / "shanghai-2n3d-3n4d-course.html"
    n = edit(sh, [
        ("환율은 <b>1위안 = 200.97원</b>입니다.",
         "환율은 <b>1위안 = 199.72원</b>입니다."),
        ("3박4일 2인 현지 경비는 <b>74만 원</b>입니다. 2박3일은 57만 원으로 17만 원 차이입니다.",
         "3박4일 2인 현지 경비는 <b>73만 원</b>입니다. 2박3일은 56만 원으로 17만 원 차이입니다."),
        ('<tr><td>공항 왕복(지하철)</td><td class="num">5,627원</td><td class="num">5,627원</td></tr>',
         '<tr><td>공항 왕복(지하철)</td><td class="num">5,592원</td><td class="num">5,592원</td></tr>'),
        ('<tr><td>시내 교통</td><td class="num">15,072원</td><td class="num">20,097원</td></tr>',
         '<tr><td>시내 교통</td><td class="num">14,979원</td><td class="num">19,972원</td></tr>'),
        ('<tr><td>입장료·크루즈</td><td class="num">148,714원</td><td class="num">148,714원</td></tr>',
         '<tr><td>입장료·크루즈</td><td class="num">147,793원</td><td class="num">147,793원</td></tr>'),
        ('<tr><td>식비</td><td class="num">180,869원</td><td class="num">241,158원</td></tr>',
         '<tr><td>식비</td><td class="num">179,748원</td><td class="num">239,664원</td></tr>'),
        ('<tfoot><tr><td>합계(2인)</td><td class="num">566,476원</td><td class="num">737,387원</td></tr></tfoot>',
         '<tfoot><tr><td>합계(2인)</td><td class="num">564,306원</td><td class="num">734,812원</td></tr></tfoot>'),
        ("숙소 1박(105,597원)과 식비 1일(60,290원)", "숙소 1박(105,597원)과 식비 1일(59,916원)"),
        ('<tr><td><b>자기부상 + 2호선</b></td><td class="num">50 + 4위안</td><td class="num">50~60분</td><td>당일 항공권·교통카드 40위안</td></tr>',
         '<tr><td><b>자기부상 + 2호선</b></td><td class="num">50 + 4위안</td><td class="num">50~60분</td><td>당일 항공권(매표소)·상하이 교통카드 40위안, 해외 카드·QR 50위안</td></tr>'),
        ("<b>당일 항공권을 보여 주거나 교통카드로 결제하면 40위안</b>이고, 왕복권은 80위안(7일 유효)입니다.",
         "매표 창구에서 <b>당일 항공권을 보여 주거나 실물 상하이 교통카드를 태그하면 40위안</b>이고, 왕복권은 80위안(7일 유효)입니다. 해외 비접촉 카드나 알리페이·위챗 QR을 개찰구에 태그하면 50위안 정가입니다."),
        ("<h2 id=\"budget\">2인 실경비 — 3박4일 74만 원</h2>",
         "<h2 id=\"budget\">2인 실경비 — 3박4일 73만 원</h2>"),
        ('<tr><td>공항 왕복</td><td>2호선 7위안 × 4회</td><td class="num">5,627</td></tr>',
         '<tr><td>공항 왕복</td><td>2호선 7위안 × 4회</td><td class="num">5,592</td></tr>'),
        ('<tr><td>시내 교통 4일</td><td>2인 100위안(추정)</td><td class="num">20,097</td></tr>',
         '<tr><td>시내 교통 4일</td><td>2인 100위안(추정)</td><td class="num">19,972</td></tr>'),
        ('<tr><td>입장료·크루즈 2인</td><td>예원 80 + 타워 360 + 크루즈 300</td><td class="num">148,714</td></tr>',
         '<tr><td>입장료·크루즈 2인</td><td>예원 80 + 타워 360 + 크루즈 300</td><td class="num">147,793</td></tr>'),
        ('<tr><td>식비 4일</td><td>2인 1일 300위안(추정)</td><td class="num">241,158</td></tr>',
         '<tr><td>식비 4일</td><td>2인 1일 300위안(추정)</td><td class="num">239,664</td></tr>'),
        ('<tfoot><tr><td colspan="2">합계 (1인 368,694원)</td><td class="num">737,387</td></tr></tfoot>',
         '<tfoot><tr><td colspan="2">합계 (1인 367,406원)</td><td class="num">734,812</td></tr></tfoot>'),
        ("전망대를 진마오(120위안)로 낮추면 2인 24,116원이 줄고, 자기부상 왕복(80위안×2)으로 바꾸면 32,154원이 늘어납니다. 디즈니랜드를 넣으면 475위안 기준 2인 <b>190,917원</b>이 추가되어 총 92만 원 선이 됩니다.",
         "전망대를 진마오(120위안)로 낮추면 2인 23,966원이 줄고, 자기부상 왕복(80위안×2)으로 바꾸면 31,955원이 늘어납니다. 디즈니랜드를 넣으면 475위안 기준 2인 <b>189,734원</b>이 추가되어 총 92만 원 선이 됩니다."),
        ("2인 현지 경비는 2박3일 <b>57만 원</b>, 3박4일 <b>74만 원</b>(항공 제외)입니다.",
         "2인 현지 경비는 2박3일 <b>56만 원</b>, 3박4일 <b>73만 원</b>(항공 제외)입니다."),
        ("자기부상 50위안·왕복 80·당일 항공권·교통카드 40위안·8분: 상하이 공항공사 요금 안내(2026-11 확인)",
         "자기부상 50위안·왕복 80·당일 항공권(매표소)·상하이 교통카드 태그 40위안, 해외 카드·QR 50위안·8분: 상하이 자기부상(에스엠티디시) 공식 요금표(2026-12 확인)"),
        ("환율: 트립픽 fx.json 2026-11-25 고시 1위안 = 200.965원.",
         "환율: 트립픽 fx.json 2026-12-20 고시 1위안 = 199.72원."),
    ])
    print(f"상하이 가이드 치환 {n}곳")

    # ---------- 3) 중국 무비자·알리페이 ----------
    cv = GUIDES / "china-visa-free-alipay-wechat-pay-guide.html"
    n = edit(cv, [
        ("환율은 <b>1위안 = 201.3288원</b>, <b>1달러 = 1,344.09원</b>(2026-11-27)입니다.",
         "환율은 <b>1위안 = 199.72원</b>, <b>1달러 = 1,342.28원</b>(2026-12-20)입니다."),
        ("200위안(약 4만 266원)", "200위안(약 3만 9,944원)"),
        ("6.3위안(약 1,268원)", "6.3위안(약 1,258원)"),
        ("<b>수수료·한도 계산</b><span>1위안 201.3288원 · 2026-11-27</span>",
         "<b>수수료·한도 계산</b><span>1위안 199.72원 · 2026-12-20</span>"),
        ("<tr><td>100위안</td><td>0원</td><td>20,133원</td><td>20,133원</td></tr>",
         "<tr><td>100위안</td><td>0원</td><td>19,972원</td><td>19,972원</td></tr>"),
        ("<tr><td>200위안</td><td>0원</td><td>40,266원</td><td>40,266원</td></tr>",
         "<tr><td>200위안</td><td>0원</td><td>39,944원</td><td>39,944원</td></tr>"),
        ("<tr><td>210위안</td><td>3% = 6.30위안</td><td>42,279원</td><td>43,547원</td></tr>",
         "<tr><td>210위안</td><td>3% = 6.30위안</td><td>41,941원</td><td>43,199원</td></tr>"),
        ("<tr><td>1,000위안</td><td>3% = 30위안</td><td>201,329원</td><td>207,369원</td></tr>",
         "<tr><td>1,000위안</td><td>3% = 30위안</td><td>199,720원</td><td>205,711원</td></tr>"),
        ("<tr><td>자기부상열차</td><td>해외 비접촉 카드 또는 교통 QR</td><td>개찰구에 카드를 대면 50위안</td></tr>",
         "<tr><td>자기부상열차</td><td>해외 비접촉 카드 또는 교통 QR</td><td>개찰구에 대면 50위안(할인 불가)</td></tr>"),
        ("<tr><td>자기부상열차(편도)</td><td>50위안</td><td>10,066원</td><td>룽양루까지 8분 · 07:02~21:42, 20분 간격</td></tr>",
         "<tr><td>자기부상열차(편도)</td><td>50위안</td><td>9,986원</td><td>룽양루까지 8분 · 07:02~21:42, 20분 간격</td></tr>"),
        ("<tr><td>자기부상(당일 탑승권 제시)</td><td>40위안</td><td>8,053원</td><td>매표 창구에서만 할인</td></tr>",
         "<tr><td>자기부상(당일 항공권 제시)</td><td>40위안</td><td>7,989원</td><td>매표 창구에서만 · 1인 1매</td></tr>\n"
         "        <tr><td>자기부상(상하이 교통카드 태그)</td><td>40위안</td><td>7,989원</td><td>실물 교통카드 자동 20% 할인</td></tr>\n"
         "        <tr><td>자기부상(해외 카드·QR 태그)</td><td>50위안</td><td>9,986원</td><td>Visa·마스터·알리페이 QR은 정가</td></tr>"),
        ("<tr><td>자기부상 왕복</td><td>80위안</td><td>16,106원</td><td>7일 유효</td></tr>",
         "<tr><td>자기부상 왕복</td><td>80위안</td><td>15,978원</td><td>7일 유효</td></tr>"),
        ("<tr><td>지하철 2호선(인민광장)</td><td>7위안</td><td>1,409원</td><td>60~75분 · 06:00~22:30</td></tr>",
         "<tr><td>지하철 2호선(인민광장)</td><td>7위안</td><td>1,398원</td><td>60~75분 · 06:00~22:30</td></tr>"),
        ("<tr><td>자기부상 + 지하철 24시간권</td><td>55위안</td><td>11,073원</td><td>도착 당일 여러 번 탈 때</td></tr>",
         "<tr><td>자기부상 + 지하철 24시간권</td><td>55위안</td><td>10,985원</td><td>도착 당일 여러 번 탈 때</td></tr>"),
        ("<p>짐이 많고 숙소가 2호선 역 근처면 <b>자기부상 50위안 + 지하철 환승</b>이 빠릅니다.",
         "<p>짐이 많고 숙소가 2호선 역 근처면 <b>자기부상 50위안 + 지하철 환승</b>이 빠릅니다. 매표 창구에서 당일 항공권을 보여 주거나 실물 상하이 교통카드를 태그하면 40위안이고, 해외 비접촉 카드·알리페이 QR 태그는 50위안 정가입니다."),
        ("90위안(약 1만 8,119원)", "90위안(약 1만 7,975원)"),
    ])
    print(f"중국 무비자 가이드 치환 {n}곳")

    # ---------- 4) 항저우 2박3일 ----------
    hz = GUIDES / "hangzhou-2n3d-westlake-highspeed-rail-guide.html"
    n = edit(hz, [
        ("위안화는 사이트 고정 환산 <b>1위안 = 201.57원</b>입니다.",
         "위안화는 사이트 고정 환산 <b>1위안 = 199.72원</b>(2026-12-20 고시)입니다."),
        ("<b>2인 2박3일 계산</b><span>1위안 = 201.57원 · 항공 별도 표기</span>",
         "<b>2인 2박3일 계산</b><span>1위안 = 199.72원 · 항공 별도 표기</span>"),
        ("<td>11,491~17,537원</td>", "<td>11,384~17,376원</td>"),
        ("<td>9,675원</td>", "<td>9,587원</td>"),
        ("<td>18,142~34,066원</td>", "<td>17,975~33,753원</td>"),
        ("<td>17,537~24,793원</td>", "<td>17,376~24,566원</td>"),
        ("<td>1,411~1,814원</td>", "<td>1,398~1,797원</td>"),
        ("<td>4,031원</td>", "<td>3,994원</td>"),
        ("<td>5,644~7,055원</td>", "<td>5,592~6,990원</td>"),
        ("<td>20,157~30,236원</td>", "<td>19,972~29,958원</td>"),
        ("<td>403원</td>", "<td>399원</td>"),
        ("<td>806~1,008원</td>", "<td>799~999원</td>"),
        ("<td>3,024원</td>", "<td>2,996원</td>"),
        ("<td>8,063원</td>", "<td>7,989원</td>"),
        ("<td>12,094 / 16,126원</td>", "<td>11,983 / 15,978원</td>"),
        ("<td>11,086~14,110원</td>", "<td>10,985~13,980원</td>"),
        ("<td>30,236원</td>", "<td>29,958원</td>"),
        ("<td>22,173원</td>", "<td>21,969원</td>"),
        ("<td>38,299원</td>", "<td>37,947원</td>"),
        ("<td>14,110 / 16,126원</td>", "<td>13,980 / 15,978원</td>"),
        ("<td>64,503원</td>", "<td>63,910원</td>"),
        ("<td>11,086 / 15,118 / 26,204원</td>", "<td>10,985 / 14,979 / 25,964원</td>"),
        ('<tr><td>지하철 3일권 2인</td><td>40위안 × 2</td><td>16,126</td></tr>',
         '<tr><td>지하철 3일권 2인</td><td>40위안 × 2</td><td>15,978</td></tr>'),
        ('<tr><td>공항 19호선 왕복 2인</td><td>9위안 × 4</td><td>7,257</td></tr>',
         '<tr><td>공항 19호선 왕복 2인</td><td>9위안 × 4</td><td>7,190</td></tr>'),
        ('<tr><td>뇌봉탑 2인</td><td>40위안 × 2</td><td>16,126</td></tr>',
         '<tr><td>뇌봉탑 2인</td><td>40위안 × 2</td><td>15,978</td></tr>'),
        ('<tr><td>삼담인월 유람선 2인</td><td>70위안 × 2</td><td>28,220</td></tr>',
         '<tr><td>삼담인월 유람선 2인</td><td>70위안 × 2</td><td>27,961</td></tr>'),
        ('<tr><td>시시 습지 2인(비수기)</td><td>70위안 × 2</td><td>28,220</td></tr>',
         '<tr><td>시시 습지 2인(비수기)</td><td>70위안 × 2</td><td>27,961</td></tr>'),
        ('<tr><td>식비 2인 3일</td><td>1,000위안</td><td>201,572</td></tr>',
         '<tr><td>식비 2인 3일</td><td>1,000위안</td><td>199,720</td></tr>'),
        ("고속철 왕복 2인 <b>3만 8,702~7만 147원</b>(48~87위안)", "고속철 왕복 2인 <b>3만 8,346~6만 9,503원</b>(48~87위안)"),
        ("2인 150위안×2 = 6만 471원", "2인 150위안×2 = 5만 9,916원"),
    ])
    print(f"항저우 가이드 치환 {n}곳")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
