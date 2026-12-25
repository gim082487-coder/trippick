#!/usr/bin/env python3
"""v126 세부 백로그 정비 (39호 쇼츠 백로그) — 오슬롭 요금·운영시간, 오션젯 편수·터미널피,
stayRegions 3편, /cebu 허브 foodFallback·giftFallback·세부 3숫자, tours.json 투말로그 대체 안내,
cebu-3n4d-course 확인일/조회일 분리·오슬롭 차량 별도 표기.

    python3 tools/v126_cebu_fix.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
G = ROOT / "content" / "guides"
DATE = "2026-12-25"
misses: list[str] = []


def rep(s: str, old: str, new: str, label: str = "") -> str:
    if old not in s:
        misses.append(f"{label or ''} :: {old[:70]}")
        return s
    return s.replace(old, new, 1)


def backup(p: Path, tag: str) -> None:
    b = p.with_name(p.name + f".bak-{tag}")
    if not b.exists():
        shutil.copy2(p, b)


# ------------------------------------------------------------------ 오슬롭 가이드
def fix_oslob() -> None:
    p = G / "cebu-oslob-whaleshark-kawasan-canyoneering-guide.html"
    s = p.read_text(encoding="utf-8")
    s = rep(s,
            '<tr><td>고래상어 스노클링</td><td>외국인</td><td class="num">1,500페소</td></tr>',
            '<tr><td>고래상어 관람·스노클링</td><td>외국인</td><td class="num">1,000페소</td></tr>\n'
            '        <tr><td>스쿠버</td><td>외국인 · 장비 별도</td><td class="num">1,500페소</td></tr>',
            "oslob summary")
    s = rep(s, '<h2 id="fee">입장료 — 관람과 입수가 다릅니다</h2>',
            '<h2 id="fee">입장료 — 관람·스노클링 1,000페소, 스쿠버 1,500페소</h2>', "oslob fee h2")
    s = rep(s,
            '<p>오슬롭 현장 요금은 <b>보트에서 보기만 하면 1,000페소</b>, <b>물에 들어가 스노클링하면 1,500페소</b>입니다. 외국인 기준이고, 구명조끼와 스포터 안내, 지정 시간대 입수가 포함됩니다. 마스크·스노클 대여는 별도인 경우가 많습니다. 보트 한 척에는 가이드를 포함해 10명 안팎이 타므로, 일행이 많으면 나눠 탑니다.</p>',
            '<p>오슬롭 현장 요금은 외국인 기준 <b>관람·스노클링 모두 1,000페소</b>이고, 보트·스포터 안내·구명조끼와 지정 시간대 입수가 포함됩니다. <b>스쿠버 1,500페소</b>는 장비·업체 요금이 별도인 선택 옵션입니다. 2025년 3월 21일 시행된 시 조례 요금이고 2026년 5월 현지 보도로 같은 금액이 다시 확인됐습니다. 마스크·스노클 대여는 별도인 경우가 많습니다. 보트 한 척에는 가이드를 포함해 10명 안팎이 타므로, 일행이 많으면 나눠 탑니다.</p>',
            "oslob fee para")
    s = rep(s,
            '<tr><td>관람만(보트)</td><td class="num">1,000</td><td class="num">20,556원</td></tr>\n'
            '        <tr><td>스노클링(입수)</td><td class="num">1,500</td><td class="num">30,834원</td></tr>',
            '<tr><td>관람·스노클링</td><td class="num">1,000</td><td class="num">20,556원</td></tr>\n'
            '        <tr><td>스쿠버(선택)</td><td class="num">1,500</td><td class="num">30,834원</td></tr>',
            "oslob fee table")
    s = rep(s,
            '<p>오슬롭 탄아완 앞바다의 고래상어 관람은 <b>오전 6시부터 정오까지</b>입니다. 늦게 도착하면 줄이 길어지고, 배를 타는 순서가 밀립니다.',
            '<p>오슬롭 탄아완 앞바다의 고래상어 관람은 <b>오전 6시부터 10시까지</b>입니다(일부 자료는 정오까지·등록 11시 마감으로 적습니다). 늦게 도착하면 줄이 길어지고, 배를 타는 순서가 밀립니다.',
            "oslob hours para")
    s = rep(s, '<tr><td>현지 등록(개별)</td><td>—</td><td>—</td><td>06:00~12:00</td></tr>',
            '<tr><td>현지 등록(개별)</td><td>—</td><td>—</td><td>06:00~10:00 (일부 자료 정오·등록 11시)</td></tr>',
            "oslob hours table")
    s = rep(s, '<tr><td>스노클링 2인</td><td class="num">3,000</td><td class="num">61,668원</td></tr>',
            '<tr><td>관람·스노클링 2인</td><td class="num">2,000</td><td class="num">41,112원</td></tr>\n'
            '        <tr><td>스쿠버 1인(선택)</td><td class="num">1,500</td><td class="num">30,834원</td></tr>',
            "oslob 2pax table")
    p.write_text(s, encoding="utf-8")


# ------------------------------------------------------------------ cebu-3n4d-course
def fix_cebu_course() -> None:
    p = G / "cebu-3n4d-course.html"
    s = p.read_text(encoding="utf-8")
    s = rep(s,
            '<p>이 글의 값은 2026년 11월 26일에 확인한 것만 씁니다. 숙소는 트립닷컴 1박·성인 2명·세금 포함 최저가(2026-12-10~11 조회), 오슬롭 요금은 오슬로브 시 관광과가 2026년 5월 현지 언론에 밝힌 조례 요금(2025-03-21 시행), 공항 교통은 막탄 세부 국제공항 공식 안내와 2026-09-28 인상된 택시 요금, 입국은 필리핀 관광부 한국지사 안내와 필리핀 외교부 비자 FAQ입니다. 환율은 <b>1페소 = 21.05원</b>(트립픽 2026-11-25 고시)입니다.</p>',
            '<p><b>요금 확인일은 2026년 11월 26일</b>(2026-12-25 오슬롭 요금·운영시간 정정)이고, <b>숙소 표만 트립닷컴 1박·성인 2명·세금 포함 최저가 2026-12-10~11 조회값</b>입니다. 오슬롭 요금은 오슬로브 시 관광과가 2026년 5월 현지 언론에 밝힌 조례 요금(2025-03-21 시행), 공항 교통은 막탄 세부 국제공항 공식 안내와 2026-09-28 인상된 택시 요금, 입국은 필리핀 관광부 한국지사 안내와 필리핀 외교부 비자 FAQ입니다. 환율은 <b>1페소 = 21.05원</b>(트립픽 2026-11-25 고시)입니다.</p>',
            "3n4d dates")
    s = rep(s,
            '  <div class="tb-h"><b>세부 3박4일 2인 경비 (항공 제외)</b><span>숙소 2026-12-10~11 조회값 · 식비 1끼 1인 250페소 가정</span></div>',
            '  <div class="tb-h"><b>세부 3박4일 2인 경비 (항공 제외 · 오슬롭 왕복 차량·투어 별도)</b><span>요금 2026-11-26 확인 · 숙소 2026-12-10~11 조회값 · 식비 1끼 1인 250페소 가정</span></div>',
            "3n4d budget head")
    s = rep(s,
            '        <tr><td><b>합계</b></td><td><b>23만 8,485원</b></td><td><b>109만 9,404원</b></td></tr>',
            '        <tr><td>오슬롭 왕복 차량·투어(2인)</td><td>별도 견적</td><td>별도 견적</td></tr>\n'
            '        <tr><td><b>합계(오슬롭 차량·투어 별도)</b></td><td><b>23만 8,485원</b></td><td><b>109만 9,404원</b></td></tr>',
            "3n4d budget row")
    s = rep(s,
            '<p>운영은 <b>오전 6시~10시</b>이고, 고래상어가 나타나지 않으면 일찍 닫습니다.',
            '<p>운영은 <b>오전 6시~10시</b>(일부 자료는 정오까지·등록 11시 마감)이고, 고래상어가 나타나지 않으면 일찍 닫습니다.',
            "3n4d hours")
    s = rep(s, '<h2 id="oslob">오슬롭 고래상어 — 1,000페소, 오전 6~10시</h2>',
            '<h2 id="oslob">오슬롭 고래상어 — 관람·스노클링 1,000페소, 오전 6~10시</h2>', "3n4d oslob h2")
    p.write_text(s, encoding="utf-8")


# ------------------------------------------------------------------ 오션젯 표기 (3편)
def fix_oceanjet() -> None:
    p = G / "cebu-bohol-ferry-transfer-guide.html"
    s = p.read_text(encoding="utf-8")
    s = rep(s,
            '<p>오션젯은 세부 시티 <b>피어1</b>에서 타그빌라란으로 하루 10편을 띄웁니다. 공시 운항표 기준 07:00~17:40이고 가장 긴 공백이 80분을 넘지 않습니다. 예약 화면에는 05:10·06:00편도 잡히니 아침 일정이면 앱에서 그날 편을 확인하세요. 소요는 약 2시간입니다.</p>',
            '<p>오션젯은 세부 시티 <b>피어1</b>에서 타그빌라란으로 <b>하루 10~12편(05:10~17:40)</b>을 띄웁니다. 공시 운항표는 07:00~17:40이고, 예약 화면에는 05:10·06:00편도 잡히니 아침 일정이면 앱에서 그날 편을 확인하세요. 소요는 약 2시간입니다.</p>',
            "ferry oceanjet para")
    s = rep(s,
            '<tr><td>비즈니스</td><td>1,440~1,450페소</td><td>3만 318원</td><td>20kg + 130cm 이하 캐리어</td></tr>\n'
            '        <tr><td>터미널 이용료</td><td>약 25페소(현금)</td><td>527원</td><td>피어에서 별도</td></tr>',
            '<tr><td>비즈니스</td><td>1,440~1,450페소</td><td>3만 318원</td><td>운임표 1,440 / 예약 화면 1,450 · 20kg + 130cm 이하</td></tr>\n'
            '        <tr><td>터미널 이용료</td><td>피어1 25 / 타그빌라란 20페소(현금)</td><td>527 / 421원</td><td>편도 기준 · 부두에서 별도</td></tr>',
            "ferry fare table")
    s = rep(s, '<tr><td>오션젯</td><td>투어리스트</td><td>960페소</td><td>2시간·하루 10편</td></tr>',
            '<tr><td>오션젯</td><td>투어리스트</td><td>960페소</td><td>2시간·하루 10~12편(05:10~17:40)</td></tr>',
            "ferry alt table")
    s = rep(s,
            '<p>돌아오는 배도 같은 요금입니다. 타그빌라란→세부 투어리스트 960페소, 비즈니스 1,440~1,450페소이고 터미널 이용료 약 25페소가 또 붙습니다.',
            '<p>돌아오는 배도 같은 요금입니다. 타그빌라란→세부 투어리스트 960페소, 비즈니스 1,440~1,450페소(운임표 1,440 / 예약 화면 1,450)이고 터미널 이용료는 타그빌라란 20페소·피어1 25페소가 편도 기준으로 또 붙습니다.',
            "ferry return para")
    p.write_text(s, encoding="utf-8")

    p = G / "cebu-bohol-island-hopping-3n4d-budget.html"
    s = p.read_text(encoding="utf-8")
    s = rep(s,
            '하루 10편 남짓이라',
            '하루 10~12편(05:10~17:40)이라', "hopping intro")
    s = rep(s, '<p>세부–보홀 구간은 오션젯(OceanJet)이 가장 빠릅니다. 세부 피어1에서 타그빌라란까지 <b>약 2시간</b>, 하루 10~12편이 05:10~17:40 사이에 나갑니다. 운임은 2026년 9월 21일부터 <b>투어리스트·오픈에어 960페소</b>, 비즈니스 1,450페소입니다. 10% 유류할증료가 포함된 값입니다.</p>',
            '<p>세부–보홀 구간은 오션젯(OceanJet)이 가장 빠릅니다. 세부 피어1에서 타그빌라란까지 <b>약 2시간</b>, 하루 10~12편이 05:10~17:40 사이에 나갑니다. 운임은 2026년 9월 21일부터 <b>투어리스트·오픈에어 960페소</b>, 비즈니스 1,440~1,450페소(운임표 1,440 / 예약 화면 1,450)입니다. 10% 유류할증료가 포함된 값입니다.</p>',
            "hopping ferry para")
    s = rep(s,
            '<tr><td>비즈니스</td><td class="num">1,450페소</td><td class="num">30,341원</td><td>에어컨 실내석</td></tr>\n'
            '        <tr><td>터미널피</td><td class="num">약 25페소</td><td class="num">523원</td><td>탑승 직전 현금</td></tr>',
            '<tr><td>비즈니스</td><td class="num">1,440~1,450페소</td><td class="num">30,132~30,341원</td><td>운임표 1,440 / 예약 화면 1,450</td></tr>\n'
            '        <tr><td>터미널피</td><td class="num">피어1 25 / 타그빌라란 20페소</td><td class="num">523 / 418원</td><td>편도 기준 · 탑승 직전 현금</td></tr>',
            "hopping fare table")
    s = rep(s,
            '표값은 페리 운임만이고, 피어에서 탑승 직전에 25페소를 현금으로 냅니다.',
            '표값은 페리 운임만이고, 부두에서 탑승 직전에 터미널피를 현금으로 냅니다(피어1 25페소, 타그빌라란 20페소).',
            "hopping terminal fee")
    p.write_text(s, encoding="utf-8")

    p = G / "bohol-3n4d-course.html"
    s = p.read_text(encoding="utf-8")
    s = rep(s,
            '<p>오션젯은 세부 시티 <b>피어1</b>에서 타그빌라란으로 하루 여러 편을 띄웁니다. 공시 운항표 기준 <b>07:00~17:40</b> 사이 10편이고, 가장 긴 공백이 80분을 넘지 않습니다. 예약 화면에는 05:10·06:00편도 잡히니, 아침 일정이면 앱에서 그날 편을 확인하세요.</p>',
            '<p>오션젯은 세부 시티 <b>피어1</b>에서 타그빌라란으로 <b>하루 10~12편(05:10~17:40)</b>을 띄웁니다. 공시 운항표 기준 07:00~17:40이며, 예약 화면에는 05:10·06:00편도 잡히니 아침 일정이면 앱에서 그날 편을 확인하세요.</p>',
            "bohol oceanjet para")
    s = rep(s,
            '<tr><td>비즈니스</td><td>1,440페소(3만 318원)</td><td>20kg + 130cm 이하 캐리어</td><td>좌석 넓음</td></tr>\n'
            '        <tr><td>터미널 이용료</td><td>약 25페소(현금)</td><td>—</td><td>피어1에서 별도</td></tr>',
            '<tr><td>비즈니스</td><td>1,440~1,450페소(3만 318원~)</td><td>운임표 1,440 / 예약 화면 1,450 · 20kg + 130cm 이하 캐리어</td><td>좌석 넓음</td></tr>\n'
            '        <tr><td>터미널 이용료</td><td>피어1 25 / 타그빌라란 20페소(현금)</td><td>—</td><td>편도 기준 · 부두에서 별도</td></tr>',
            "bohol fare table")
    p.write_text(s, encoding="utf-8")


# ------------------------------------------------------------------ data json
def fix_data() -> None:
    gp = DATA / "guides.json"
    backup(gp, "v126cebu")
    g = json.loads(gp.read_text(encoding="utf-8"))
    by = {x["slug"]: x for x in g["guides"]}

    x = by["cebu-oslob-whaleshark-kawasan-canyoneering-guide"]
    x["navTitle"] = "오슬롭 고래상어+가와산 — 관람·스노클링 1,000페소"
    x["seoTitle"] = "세부 오슬롭 고래상어 1,000페소·새벽 4시 + 가와산 캐녀닝 147,757원 (2026) | 트립픽"
    x["dek"] = "고래상어는 관람·스노클링 모두 1,000페소, 스쿠버 1,500페소입니다. 운영 06:00~10:00(일부 자료 정오·등록 11시), 픽업 04:00~05:00, 물속 30분. 선크림 금지·3m 거리 규정과 투말로그 폭포 휴장까지."
    x["desc"] = "세부 오슬롭·가와산 총정리. 고래상어 관람·스노클링 1,000페소(스쿠버 1,500), 운영 06:00~10:00, 픽업 04:00, JMC 2020-01 규정(몸통 3m·꼬리 4m·선크림 금지), 투말로그 2026-10-28 휴장. 2026-12-25 정정."
    x["fxNote"] = "1페소 = 20.56원(2026-12-06 고시) · 2026-12-25 요금·운영시간 정정"
    x["faq"][0][1] = "탄아완 앞바다 관람은 오전 6시부터 10시까지입니다(일부 자료는 정오까지·등록 11시 마감으로 적습니다). 막탄에서 3시간~3시간 반 걸려 조인·캐녀닝 투어는 04:00, 프라이빗 투어는 05:00에 픽업합니다. 성수기·우기에는 03:00까지 당겨지는 날도 있습니다."
    x["faq"][1][1] = "외국인 기준 관람·스노클링 모두 1,000페소이고 보트·스포터 안내·구명조끼, 30분 관람이 포함됩니다. 스쿠버는 1,500페소에 장비·업체 요금이 별도입니다. 마스크·스노클 대여와 환경료는 별도일 수 있습니다."
    x["updated"] = DATE

    x = by["cebu-3n4d-course"]
    x["desc"] = "세부 3박4일 코스. 오슬롭 고래상어 관람·스노클링 1,000페소(6~10시), 공항 MyBus 50페소, 숙소 1박 3만 6,684~32만 3,657원, 무비자 30일·eTravel, 2인 23만~109만 원(오슬롭 차량·투어 별도, 항공 제외). 2026-12-25 정정."
    x["fxNote"] = "1페소 = 21.05원 · 2026-11-25 고시 기준 · 숙소 2026-12-10~11 조회 · 2026-12-25 정정"
    x["updated"] = DATE

    x = by["cebu-bohol-ferry-transfer-guide"]
    x["desc"] = "세부·보홀 이동(2026-12-25 정정). 오션젯 960/1,440~1,450페소·2시간·하루 10~12편(05:10~17:40), 터미널피 피어1 25·타그빌라란 20, 수하물 10/20kg·초과 10~25페소/kg, 알로나 30~40분, 오슬롭 1,000페소."
    x["updated"] = DATE

    x = by["cebu-bohol-island-hopping-3n4d-budget"]
    x["desc"] = "세부·보홀 3박4일 2인 총액. 오션젯 960페소(2시간·하루 10~12편·터미널피 피어1 25), 오슬롭 고래상어 1,000페소, 호핑 보트 2,000~2,500페소, 숙소 3박 요금. 2026-12-25 정정."
    x["updated"] = DATE

    x = by["bohol-3n4d-course"]
    x["desc"] = "보홀 3박4일. 오션젯 세부→타그빌라란 960페소(비즈니스 1,440~1,450)·2시간·하루 10~12편, 알로나 30~40분, 버진 아일랜드 재개장·정원 250명, 무비자 30일·eTravel, 2인 약 19만~28만 원. 2026-12-25 정정."
    x["updated"] = DATE

    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    backup(ep, "v126cebu")
    edoc = json.loads(ep.read_text(encoding="utf-8"))
    e = edoc["guides"]
    e["cebu-3n4d-course"]["stayRegions"] = ["cebu"]
    e["bohol-3n4d-course"]["stayRegions"] = ["bohol"]
    e["cebu-oslob-whaleshark-kawasan-canyoneering-guide"]["stayRegions"] = ["cebu"]
    e["cebu-oslob-whaleshark-kawasan-canyoneering-guide"]["takeaway"] = (
        "고래상어는 관람·스노클링 모두 1,000페소, 스쿠버 1,500페소입니다. 운영 06:00~10:00(일부 자료 정오·등록 11시), "
        "픽업 04:00~05:00, 물속 30분, 몸통 3m·선크림 금지. 투말로그 폭포는 2026-10-28부터 휴장(헤리티지 공원 대체).")
    e["cebu-oslob-whaleshark-kawasan-canyoneering-guide"]["facts"] = [
        ["관람·스노클링", "1,000페소"], ["스쿠버", "1,500페소"], ["픽업", "04:00"]]
    e["cebu-3n4d-course"]["takeaway"] = (
        "3박4일은 막탄 2박+시티 1박이 이동을 덜 씁니다. 오슬롭 고래상어는 외국인 관람·스노클링 1,000페소·오전 6~10시(일부 자료 정오)이고, "
        "공항 MyBus는 50페소지만 막차가 22시라 한국 직항 도착편으로는 탑승이 어렵습니다.")
    e["cebu-bohol-ferry-transfer-guide"]["takeaway"] = (
        "세부→보홀은 오션젯 960페소·2시간·하루 10~12편(05:10~17:40)이고 터미널피가 따로입니다(피어1 25·타그빌라란 20페소). "
        "수하물은 투어리스트 10kg이라 캐리어가 크면 비즈니스 1,440~1,450페소가 낫고, 체크인은 30분 전에 마감됩니다.")
    e["cebu-bohol-island-hopping-3n4d-budget"]["takeaway"] = (
        "오션젯 세부–보홀은 편도 960페소(2시간·하루 10~12편)·터미널피 피어1 25페소, 오슬롭 고래상어는 관람·스노클링 1,000페소(06~10시), "
        "호핑 보트는 2,000~2,500페소입니다. 2인 3박4일은 숙소·투어 선택에 따라 51만~95만 원입니다.")
    edoc["guides"] = e
    ep.write_text(json.dumps(edoc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # ---------------- /cebu 허브
    hp = DATA / "city_hubs.json"
    backup(hp, "v126cebu")
    h = json.loads(hp.read_text(encoding="utf-8"))
    c = next(x for x in h["cities"] if x["slug"] == "cebu")
    c["metaDesc"] = ("세부 여행 숙소·보홀 이동·오슬롭 총정리. 숙소 5곳 1박 4만 3,415원~13만 8,006원(2인), 막탄공항 MyBus 50페소, "
                     "오션젯 보홀 960페소·2시간·하루 10~12편, 오슬롭 관람·스노클링 1,000페소, 관련 가이드 8편. 2026년 12월 25일 확인.")
    c["updated"] = DATE
    tips = c.get("tips") or []
    for t in tips:
        if t.get("k") == "보홀 페리":
            t["v"] = "오션젯 960페소·2시간·하루 10~12편(05:10~17:40) · 터미널피 피어1 25 / 타그빌라란 20페소"
        if t.get("k") == "오슬롭":
            t["v"] = "관람·스노클링 1,000페소 · 스쿠버 1,500페소 · 06:00~10:00(일부 자료 정오)"
        if t.get("k") == "숙소 1박(2인)":
            t["v"] = "쎄프리 4만 3,415원 · 머큐어 7만 6,553원 · 마리바고 13만 8,006원 (2027-01-15~16 조회)"
    if not any(t.get("k") == "세부 3숫자" for t in tips):
        tips.insert(0, {"k": "세부 3숫자", "v": "MyBus 50페소 · 오션젯 960페소 · 오슬롭 1,000페소"})
    c["tips"] = tips
    c["foodFallback"] = (
        "세부 맛집·식비 — ① 하우스 오브 레촌(아얄라 옆 아카시아 거리): 카르카르 레촌 125g ₱275~390·250g ₱390~545, 갈릭 라이스 ₱70. "
        "② 라르시안 사 푸엔테(16:00~자정, 피크 18~21시): BBQ 꼬치 ₱10~40, 1인 ₱150~300. "
        "③ 수그보 메르카도(IT파크, 화~일 16:00~24:00): 1인 ₱100~250, 레촌 밸리 ₱180·가리비 치즈구이 ₱200·생망고 셰이크 ₱120. "
        "④ 카르본 마켓 노점: 접시 ₱50~120, 저녁 20시~자정. ⑤ 막탄 레드크랩: 칠리 크랩 100g ₱330. "
        "리조트 레스토랑은 1끼 600~1,200페소로 시내보다 2배, 1끼 1인 250페소가 현지 식당 기준입니다. (2026-12 확인)")
    c["giftFallback"] = (
        "세부 선물·기념품 — ① 7D 건망고 200g ₱237.75(아얄라 메트로 마트 2026-12), Guadalupe 200g ₱231, 일반 100~200g ₱120~200. "
        "② Shamrock 오타프 ₱60~150/박스, Titay's 로스퀴요스 ₱75~180/박스. "
        "③ 타보안 시장 다긋(건어) 1kg ₱400~550, 기타 건어 ₱150~500/kg — 오전 8시~정오가 좋고 진공포장 ₱ 부탁. "
        "④ 막탄 기타·우쿨렐레(아레그레 기타 공방): 우쿨렐레 ₱1,500~20,000, 기타 ₱3,000부터. "
        "⑤ 공항 면세·파살루봉 숍은 시내보다 20~40% 비쌉니다. SM시티·아얄라 마트가 정찰가로 편합니다. (2026-12 확인)")
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # ---------------- tours.json 오슬롭 상품 3개
    tp = DATA / "tours.json"
    backup(tp, "v126cebu")
    t = json.loads(tp.read_text(encoding="utf-8"))
    for item in t["tours"]:
        if item.get("id") in ("v74_cebu_oslob_whale", "v78_cebu_oslob_sumilon", "v78_cebu_joiner_oslob"):
            old = item.get("note", "")
            add = (" 투말로그 폭포는 2026-10-28부터 휴장 중이며, 폭포 포함 상품은 휴장 시 오슬롭 헤리티지 공원으로 대체해 운영합니다"
                   "(2026-12-25 확인 · 예약 전 상품 공지 확인).")
            if "헤리티지 공원" not in old:
                item["note"] = old.rstrip() + add
            for f in ("includes", "excludes"):
                if "투말로그" in (item.get(f) or "") and "헤리티지" not in (item.get(f) or ""):
                    item[f] = item[f] + " (폭포 휴장 시 오슬롭 헤리티지 공원 대체)"
    tp.write_text(json.dumps(t, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> int:
    fix_oslob()
    fix_cebu_course()
    fix_oceanjet()
    fix_data()
    print("누락:", len(misses))
    for m in misses:
        print("  -", m)
    return 1 if misses else 0


if __name__ == "__main__":
    raise SystemExit(main())
