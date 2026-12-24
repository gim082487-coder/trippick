#!/usr/bin/env python3
"""v125 괌 정비 — 38호 괌 쇼츠 백로그(13건) 중 수치·안내 통일.

    python3 tools/v125_guam_fix.py

기준(2026-12-24 확인):
  · 입국: 괌·북마리아나만 → 무료 G-CNMI ETA(최대 45일·유효 2년). 늦어도 출발 5일 전(CBP 최소 72시간 전) 신청.
          하와이·본토 이어가면 ESTA 40.62달러(1달러 = 1,338.69원 → 54,378원).
  · 공항→투몬 택시: 공식 정액 없음. 미터(기본 2.40 + 첫 1마일 4.00 + 0.25마일당 0.80)로 2마일 7.20달러
          + 짐 1개 1달러 + 팁 15~20% → 2인 짐 2개 약 10~11달러.
  · 렌터카(TAICO·ONES 공식 2026-12-24): 소형 49~52달러·SUV 59달러·7~8인승 밴 130달러/24h(세금·LP·무제한 포함),
          CDW 소형 17·SUV/밴 22, ZDW 10, NOC 7, 자기부담 1,000달러, 사고 처리비 150달러.
          DiscoverCars 12월 최저 36.31달러·평균 41.49달러.
  · 아쿠아리움 오브 괌(구 언더워터월드): 2025-10-01 휴관, 2026-11-03 공지로 재개장 2027년 봄 연기(날짜 미정·티켓 미판매).
          휴관 전 성인 23달러·어린이 12달러.
  · 팁: 식당 15~20%로 통일. 국제면허: 법적으로 불필요(한국 면허 30일)하나 회사가 요구할 수 있어 둘 다 지참.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
DATE = "2026-12-24"
USD = 1338.6881


def kr(usd: float) -> str:
    return f"{round(usd * USD):,}"


def sub_file(path: Path, pairs: list[tuple[str, str]]) -> None:
    txt = path.read_text(encoding="utf-8")
    errs = []
    for old, new in pairs:
        if old not in txt:
            errs.append(f"없음: {old[:80]!r}")
        elif txt.count(old) > 1:
            errs.append(f"중복 {txt.count(old)}: {old[:80]!r}")
        else:
            txt = txt.replace(old, new)
    if errs:
        raise SystemExit(f"[{path.name}]\n  " + "\n  ".join(errs))
    path.write_text(txt, encoding="utf-8")


def main() -> int:
    # ── 1. city_hubs.json /guam ────────────────────────────────────────────
    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v125pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v125pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    guam = [c for c in h["cities"] if c["slug"] == "guam"][0]
    guam["updated"] = DATE
    guam["metaDesc"] = guam["metaDesc"].replace(
        "렌터카·돌핀투어까지. 2026년 11월 확인.",
        "무료 G-CNMI ETA 45일, 렌터카·돌핀투어까지. 2026년 12월 24일 확인(에어텔은 11월 29일 조회).",
    )
    guam["intro"] = guam["intro"].replace(
        "4박5일 에어텔은 리가로얄 오션뷰 58만 1,030원(인천 출발), PIC 골드패스 79만 2,490원(부산 출발), 두짓타니 오션프론트 94만 9,630원이고,",
        "4박5일 에어텔은 2026년 11월 29일 조회 기준 리가로얄 오션뷰 58만 1,030원(인천 출발), PIC 골드패스 79만 2,490원(부산 출발), 두짓타니 오션프론트 94만 9,630원이고(12월 성수기 가격은 예약 화면에서 확인),",
    )
    tips = guam["tips"]
    for t in tips:
        if t["k"] == "공항 → 투몬":
            t["v"] = ("차로 10~15분. 택시는 정액 없이 미터로 2인 짐 2개 약 10~11달러(2마일 7.20달러+짐+팁 15~20%). "
                      "GRTA 블루라인 1은 1.50달러·1일권 4달러.")
        elif t["k"] == "입국 서류":
            t["v"] = ("괌만 가면 무료 G-CNMI ETA(최대 45일·유효 2년). 늦어도 출발 5일 전(CBP 최소 72시간 전) 신청. "
                      "하와이·본토 이어가면 ESTA 40.62달러(54,378원)")
    keys = [t["k"] for t in tips]
    if "괌 3숫자" not in keys:
        tips.insert(1, {"k": "괌 3숫자", "v": "무료 G-CNMI ETA 45일 · 렌터카 CDW 하루 17달러 · 피시아이 돌핀+수중전망대 성인 66달러"})
    if "렌터카" not in keys:
        tips.insert(4, {"k": "렌터카", "v": "소형 1일 49~52달러·SUV 59달러·7~8인승 밴 130달러(세금·LP 포함). CDW 17~22달러·자기부담 1,000달러·ZDW 10달러·NOC 7달러. 45mph·스쿨버스 양방향 정지"})
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # ── 2. guam-4n5d-course.html ───────────────────────────────────────────
    total = 536184 + round(21 * USD) + round(132 * USD) + round(25 * USD) + round(30 * USD) + round(16 * USD) \
        + round(132 * USD) + round(6 * USD) + round(480 * USD) + 2100
    half = round(total / 2)
    duri = 1723664 - 536184 + total
    sub_file(GUIDES / "guam-4n5d-course.html", [
        ("환율은 <b>1달러 = 1,342.28원</b>(트립픽 2026-11-25 고시)입니다.", "환율은 <b>1달러 = 1,338.69원</b>(트립픽 2026-12-24 고시)입니다."),
        ("<b>2인 현지 경비 160만 원대</b>", "<b>2인 현지 경비 167만 원대</b>"),
        ("1인 <b>40.62달러</b>(약 54,500원)", "1인 <b>40.62달러</b>(약 54,378원)"),
        ("<td class=\"num\">약 9~11달러 (12,000~14,800원)</td><td class=\"num\">10~15분</td><td>2마일 7.20달러 + 짐 + 팁</td>",
         "<td class=\"num\">약 10~11달러 (13,387~14,726원)</td><td class=\"num\">10~15분</td><td>공식 정액 없음 · 2마일 7.20달러 + 짐 1개 1달러 + 팁 15~20%</td>"),
        ("<td class=\"num\">2인 3달러 (4,027원)</td>", f"<td class=\"num\">2인 3달러 ({kr(3)}원)</td>"),
        ("<tr><td>렌터카</td><td class=\"num\">1일 28달러~</td><td class=\"num\">—</td><td>카운터는 수하물 찾는 곳 밖</td></tr>",
         "<tr><td><b>렌터카</b></td><td class=\"num\">소형 49~52달러~</td><td class=\"num\">—</td><td>세금·LP 포함 · CDW 17달러 별도 · 카운터는 수하물 찾는 곳 밖</td></tr>"),
        ("국제면허는 인정되지 않지만, 한국 면허증과 함께 가져가면 카운터에서 설명이 짧아집니다.",
         "국제운전면허증은 법적으로 필요 없지만(한국 면허 30일), 렌터카 회사가 요구할 수 있어 한국 면허증과 함께 가져가세요. 최고 속도 45mph, 스쿨버스는 양방향 정지입니다."),
        ("<h2 id=\"city\">투몬 안 이동 — 셔틀 7달러, 렌터카 45달러</h2>",
         "<h2 id=\"city\">투몬 안 이동 — 셔틀 7달러, 렌터카 66달러(CDW 포함)</h2>"),
        ("<b>투몬·하갓냐 이동 요금</b><span>레드 셔틀·GRTA·렌터카 2026-11 확인</span>",
         "<b>투몬·하갓냐 이동 요금</b><span>레드 셔틀·GRTA·렌터카 2026-12-24 확인</span>"),
        ("<tr><td><b>렌터카(5인승)</b></td><td class=\"num\">1일 28달러 + CDW 17달러</td><td>남부·북부 드라이브</td></tr>",
         "<tr><td><b>렌터카(소형)</b></td><td class=\"num\">1일 49~52달러 + CDW 17달러</td><td>세금·LP 포함 · 합계 66~69달러 · DiscoverCars 12월 최저 36.31달러·평균 41.49달러</td></tr>"),
        ("<tr><td>렌터카(7~8인승 밴)</td><td class=\"num\">1일 79달러</td><td>가족·짐 많을 때</td></tr>",
         "<tr><td>렌터카(SUV)</td><td class=\"num\">1일 59달러 + CDW 22달러</td><td>합계 81달러 · 4인 짐</td></tr>\n        <tr><td>렌터카(7~8인승 밴)</td><td class=\"num\">1일 130달러 + CDW 22달러</td><td>가족·짐 많을 때 · 합계 152달러</td></tr>"),
        ("2인이라면 투몬 안에서는 <b>레드 셔틀 1일권(2인 30달러)</b>이 렌터카(45달러+주유+주차)보다 쌉니다. 4인 이상이면 렌터카 한 대가 더 싸집니다. 렌터카 요금에는 세금과 대인·대물 보상(LP)이 들어 있고, <b>차량 자체 손상 보상(CDW)은 별도</b>입니다. 주유는 셀프 주유소에서 하고, 차를 뺄 때 연료 게이지를 사진으로 남겨 두세요.",
         "2인이라면 투몬 안에서는 <b>레드 셔틀 1일권(2인 30달러)</b>이 렌터카(소형 66달러+주유)보다 쌉니다. 4인 이상이면 렌터카 한 대가 더 싸집니다. 렌터카 요금에는 세금과 대인·대물 보상(LP)이 들어 있고, <b>차량 자체 손상 보상(CDW)은 별도</b>입니다(소형 17달러·SUV·밴 22달러, 자기부담 1,000달러). ZDW 10달러로 자기부담을 없애고, NOC 7달러로 휴차료를 면제합니다. 주유는 셀프 주유소에서 하고, 차를 뺄 때 연료 게이지를 사진으로 남겨 두세요."),
        ("<b>괌 주요 명소·투어 요금</b><span>각 시설 공식 요금 2026-11 확인</span>",
         "<b>괌 주요 명소·투어 요금</b><span>각 시설 공식 요금 2026-12-24 확인</span>"),
        (f"<tr><td><b>사랑의 절벽</b></td><td class=\"num\">3달러 (4,027원)</td><td>매일 9~19시</td></tr>",
         f"<tr><td><b>사랑의 절벽</b></td><td class=\"num\">3달러 ({kr(3)}원)</td><td>매일 9~19시</td></tr>"),
        (f"<tr><td><b>피시아이 해중전망대</b></td><td class=\"num\">16달러 (21,476원)</td><td>9~17시, 3일 전 예약 시 14달러</td></tr>",
         f"<tr><td><b>피시아이 해중전망대</b></td><td class=\"num\">16달러 ({kr(16)}원)</td><td>9~17시, 3일 전 예약 시 14달러</td></tr>"),
        (f"<tr><td>피시아이 돌고래+전망대</td><td class=\"num\">66달러 (88,590원)</td><td>약 2시간 20분, 오전 출발</td></tr>",
         f"<tr><td>피시아이 돌고래+전망대</td><td class=\"num\">66달러 ({kr(66)}원)</td><td>약 2시간 20분, 오전 출발 · 3세 이하 무료</td></tr>"),
        ("<tr><td>아쿠아리움 오브 괌</td><td class=\"num\">30달러 (40,268원)</td><td>2025-10부터 공사 휴관 보도 — 방문 전 확인</td></tr>",
         "<tr><td>아쿠아리움 오브 괌(구 언더워터월드)</td><td class=\"num\">휴관</td><td>2025-10-01 휴관 · 2026-11-03 공지로 재개장 <b>2027년 봄</b> 연기(날짜 미정·티켓 미판매) · 휴관 전 성인 23달러·어린이 12달러</td></tr>"),
        ("아이와 함께라면 피시아이 전망대의 <b>나선 계단 72칸</b>과 바다 위 다리 300m를 미리 생각해 두세요. 유모차는 다리 입구에 두고 아기띠로 내려가는 편이 낫습니다. 수족관은 2025년 10월부터 ‘아쿠아리움 오브 괌’으로 이름을 바꾸고 공사한다는 보도가 있어, <b>관광청 페이지의 운영시간만 믿고 가면 헛걸음</b>할 수 있습니다. 방문 전 시설에 직접 확인하세요.",
         "아이와 함께라면 피시아이 전망대의 <b>나선 계단 72칸</b>과 바다 위 다리 300m를 미리 생각해 두세요. 유모차는 다리 입구에 두고 아기띠로 내려가는 편이 낫습니다. 수족관은 2025년 3월 ‘아쿠아리움 오브 괌’으로 이름을 바꾸고 그해 10월 1일부터 개보수로 휴관했으며, 2026년 11월 3일 공지로 재개장이 <b>2027년 봄</b>으로 연기됐습니다(날짜 미정·티켓 미판매). 지금은 운영하지 않으니 ‘수족관 포함’ 상품은 피시아이인지 확인하세요."),
        ("<h2 id=\"budget\">2인 현지 경비 — 항공 제외 160만 원</h2>",
         "<h2 id=\"budget\">2인 현지 경비 — 항공 제외 약 167만 원</h2>"),
        ("<b>4박5일 2인 경비(절약형)</b><span>2026-11-25 환율 1,342.28원</span>",
         "<b>4박5일 2인 경비(절약형)</b><span>1달러 = 1,338.69원 · 2026-12-24</span>"),
        ("<tr><td>공항 택시 왕복</td><td>약 9.2달러 × 2회</td><td class=\"num\">24,698</td></tr>",
         f"<tr><td>공항 택시 왕복</td><td>약 10.5달러 × 2회</td><td class=\"num\">{round(21*USD):,}</td></tr>"),
        ("<tr><td>렌터카 2일</td><td>45달러 × 2일</td><td class=\"num\">120,805</td></tr>",
         f"<tr><td>렌터카 2일</td><td>66달러(소형 49 + CDW 17) × 2일</td><td class=\"num\">{round(132*USD):,}</td></tr>"),
        ("<tr><td>주유</td><td>약 25달러</td><td class=\"num\">33,557</td></tr>",
         f"<tr><td>주유</td><td>약 25달러</td><td class=\"num\">{round(25*USD):,}</td></tr>"),
        ("<tr><td>레드 셔틀 1일권</td><td>15달러 × 2인</td><td class=\"num\">40,268</td></tr>",
         f"<tr><td>레드 셔틀 1일권</td><td>15달러 × 2인</td><td class=\"num\">{round(30*USD):,}</td></tr>"),
        ("<tr><td>GRTA 나머지 날</td><td>4달러 × 2인 × 2일</td><td class=\"num\">21,476</td></tr>",
         f"<tr><td>GRTA 나머지 날</td><td>4달러 × 2인 × 2일</td><td class=\"num\">{round(16*USD):,}</td></tr>"),
        ("<tr><td>피시아이 돌고래+전망대</td><td>66달러 × 2인</td><td class=\"num\">177,181</td></tr>",
         f"<tr><td>피시아이 돌고래+전망대</td><td>66달러 × 2인</td><td class=\"num\">{round(132*USD):,}</td></tr>"),
        ("<tr><td>사랑의 절벽</td><td>3달러 × 2인</td><td class=\"num\">8,054</td></tr>",
         f"<tr><td>사랑의 절벽</td><td>3달러 × 2인</td><td class=\"num\">{round(6*USD):,}</td></tr>"),
        ("<tr><td>식비 4일</td><td>2인 1일 120달러(추정)</td><td class=\"num\">644,294</td></tr>",
         f"<tr><td>식비 4일</td><td>2인 1일 120달러(추정)</td><td class=\"num\">{round(480*USD):,}</td></tr>"),
        ("<tfoot><tr><td colspan=\"2\">합계 (1인 804,309원)</td><td class=\"num\">1,608,617</td></tr></tfoot>",
         f"<tfoot><tr><td colspan=\"2\">합계 (1인 {half:,}원)</td><td class=\"num\">{total:,}</td></tr></tfoot>"),
        ("숙소를 두짓타니로 바꾸면 4박에 118만 원이 더 붙어 <b>2인 279만 원</b>이 됩니다. 반대로 렌터카를 하루만 쓰고 셔틀·버스로 돌면 8만 원가량 줄어듭니다.",
         f"숙소를 두짓타니로 바꾸면 4박에 118만 원이 더 붙어 <b>2인 {round(duri/10000):,}만 원</b>이 됩니다. 반대로 렌터카를 하루만 쓰고 셔틀·버스로 돌면 9만 원가량 줄어듭니다."),
        ("<li><b>수족관 운영시간만 믿고 이동</b> — 아쿠아리움 오브 괌은 공사 휴관 보도가 있습니다. 방문 전 확인하세요.</li>",
         "<li><b>수족관 운영시간만 믿고 이동</b> — 아쿠아리움 오브 괌(구 언더워터월드)은 2025년 10월부터 휴관, 2027년 봄 재개장 예정이라 지금은 갈 수 없습니다.</li>"),
        ("공항은 <b>택시 9~11달러</b>, 투몬 안은 <b>레드 셔틀 1일권</b>, 섬 일주는 <b>렌터카 45달러</b>가 기준입니다. 숙소를 플라자로 잡으면 <b>2인 현지 경비 약 161만 원</b>(항공·ESTA 제외)입니다.",
         f"공항은 <b>택시 10~11달러</b>, 투몬 안은 <b>레드 셔틀 1일권</b>, 섬 일주는 <b>렌터카 66달러(CDW 포함)</b>가 기준입니다. 숙소를 플라자로 잡으면 <b>2인 현지 경비 약 {round(total/10000)}만 원</b>(항공·ESTA 제외)입니다."),
        ("<li>렌터카 5인승 1일 28달러·CDW 17달러·7~8인승 79달러: 렌터카 예약 화면(2026-11-13 조회)</li>",
         "<li>렌터카 소형 1일 49~52달러·SUV 59달러·7~8인승 밴 130달러(세금·LP·무제한 포함), CDW 소형 17·SUV·밴 22달러, ZDW 10달러, NOC 7달러: 타코·원스 공식 요금(2026-12-24 조회). DiscoverCars 12월 최저 36.31달러·평균 41.49달러</li>"),
        ("<li>아쿠아리움 오브 괌 일반 입장 30달러(성인)·10~18시, 2025-10-01부터 공사 휴관 보도: 시설 공식 요금 페이지·퍼시픽 아일랜드 타임스(2026-08-12) — 방문 전 확인</li>",
         "<li>아쿠아리움 오브 괌(구 언더워터월드): 2025-03 개명, 2025-10-01부터 개보수 휴관, 2026-11-03 공지로 재개장 2027년 봄 연기(날짜 미정·티켓 미판매), 휴관 전 성인 23달러·어린이 12달러: 시설 공식 홈페이지·퍼시픽 데일리 뉴스(2026-11-03)</li>"),
        ("<li>환율: 트립픽 fx.json 2026-11-25 고시 1달러 = 1,342.28원. 요금은 예고 없이 바뀌므로 출발 전 공식 안내를 확인하세요.</li>",
         "<li>환율: 트립픽 fx.json 2026-12-24 고시 1달러 = 1,338.69원. 요금은 예고 없이 바뀌므로 출발 전 공식 안내를 확인하세요.</li>\n    <li>택시 기본 2.40달러·첫 1마일 4.00달러·0.25마일당 0.80달러·짐 1개 1달러·팁 15~20%: 괌 법전 16 GCA §11106·§11106.1, 괌관광청(2026 확인)</li>\n    <li>G-CNMI ETA 신청 시점: CBP 최소 72시간 전, 권장 예약 전 또는 출발 최소 5일 전</li>"),
    ])

    # ── 3. hawaii-guam-travel-tips-resort-fee-guide.html ───────────────────
    hg = GUIDES / "hawaii-guam-travel-tips-resort-fee-guide.html"
    sub_file(hg, [
        ("괌 공항→투몬은 택시 20~25달러, 셔틀 10~15달러입니다.",
         "괌 공항→투몬은 택시가 정액 없이 미터로 2인 짐 2개 약 10~11달러(2마일 7.20달러+짐+팁 15~20%)이고, GRTA 블루라인 1은 1인 1.50달러(1일권 4달러)입니다."),
        ("<td class=\"num\">20~25달러</td><td>15분</td>", "<td class=\"num\">약 10~11달러</td><td>15분</td>"),
        ("<tr><td>괌→투몬</td><td>셔틀</td><td class=\"num\">10~15달러</td><td>20분</td></tr>",
         "<tr><td>괌→투몬</td><td>GRTA 블루라인 1</td><td class=\"num\">1.50달러(1일권 4달러)</td><td>46분</td></tr>"),
        ("괌은 대중교통이 약해 렌터카가 사실상 필수입니다. 1일 50~70달러이고, 한국 면허로 운전할 수 있습니다. 보험은 자차 포함(CDW) 상품을 고르고, 주차장 기둥·연석 손상은 보장 제외인 경우가 많습니다.",
         "괌은 대중교통이 약해 렌터카가 사실상 필수입니다. 괌 렌터카는 소형 1일 49~52달러·SUV 59달러·7~8인승 밴 130달러(세금·LP 포함)이고 CDW가 소형 17달러·SUV 22달러 별도입니다(타코·원스 공식 2026-12-24. DiscoverCars 12월 최저 36.31달러·평균 41.49달러). 한국 면허로 운전할 수 있습니다. 보험은 자차 포함(CDW) 상품을 고르고, 주차장 기둥·연석 손상은 보장 제외인 경우가 많습니다."),
        ("<tr><td>1일 요금</td><td class=\"num\">40~70달러</td><td class=\"num\">50~70달러</td></tr>",
         "<tr><td>1일 요금</td><td class=\"num\">40~70달러</td><td class=\"num\">49~52달러(소형)</td></tr>"),
        ("<tr><td>보험</td><td class=\"num\">20~35달러</td><td class=\"num\">20~30달러</td></tr>",
         "<tr><td>보험</td><td class=\"num\">20~35달러</td><td class=\"num\">17~22달러(CDW)</td></tr>"),
        ("레스토랑 저녁은 1인 40~70달러이고, 팁 18~20%와 세금이 붙습니다.",
         "레스토랑 저녁은 1인 40~70달러이고, 팁 15~20%와 세금이 붙습니다."),
        ("렌터카 1일 50~70달러로 남부 해변·차모로 마을·연인절을 도는 날을 만들고",
         "렌터카 1일 49~52달러(소형, CDW 별도)로 남부 해변·차모로 마을·연인절을 도는 날을 만들고"),
        ("<tr><td>2일</td><td>남부 렌터카</td><td class=\"num\">50~70달러</td></tr>",
         "<tr><td>2일</td><td>남부 렌터카</td><td class=\"num\">49~52달러(소형)</td></tr>"),
        ("<p>미국 팁은 식당 18~20%, 호텔 하우스키핑 하루 2~5달러, 벨보이 2달러입니다.",
         "<p>미국 팁은 식당 15~20%, 호텔 하우스키핑 하루 2~5달러, 벨보이 2달러입니다."),
    ])
    t = hg.read_text(encoding="utf-8").replace("2026-12-05", DATE)
    hg.write_text(t, encoding="utf-8")

    # ── 4. guam-vs-saipan-comparison.html ─────────────────────────────────
    sub_file(GUIDES / "guam-vs-saipan-comparison.html", [
        ("<b>공항에서 숙소까지</b><span>2026-11 확인</span>", f"<b>공항에서 숙소까지</b><span>{DATE} 확인</span>"),
        ("<tr><td>괌 GUM → 투몬</td><td>4~5km · 10~15분</td><td>택시 $30 안팎</td><td>호텔 셔틀 포함 상품이 많음</td></tr>",
         "<tr><td>괌 GUM → 투몬</td><td>4~5km · 10~15분</td><td>택시 약 $10~11</td><td>정액 없음 · 미터 7.20달러+짐+팁 15~20%(2인) · 호텔 셔틀 포함 상품이 많음</td></tr>"),
        ("렌터카는 공항 인수 기준 SUV 1일 $77(보험 포함)이 여행자 후기로 확인됩니다.",
         "렌터카는 소형 1일 $49~52·SUV $59(세금·LP 포함)이고 CDW는 소형 $17·SUV $22가 별도입니다(타코·원스 공식 2026-12-24. DiscoverCars 12월 최저 $36.31·평균 $41.49)."),
        ("<b>팁</b> — 식당 10~15%, 호텔 하우스키핑 $2/일이 관행입니다",
         "<b>팁</b> — 식당 15~20%, 호텔 하우스키핑 $2/일이 관행입니다"),
        ("<li>렌터카 SUV 1일 $77: 트립닷컴 괌 여행자 후기(2026-11 확인)</li>",
         "<li>렌터카 소형 $49~52·SUV $59, CDW 소형 $17·SUV $22: 타코·원스 공식(2026-12-24 조회). DiscoverCars 12월 최저 $36.31·평균 $41.49</li>"),
    ])

    # ── 5. guam-dolphin-watching-underwater-world-guide.html ──────────────
    sub_file(GUIDES / "guam-dolphin-watching-underwater-world-guide.html", [
        ("택시 기본요금은 $4 안팎이고, 공항에서 투몬까지 $25 정도입니다. 렌터카는 하루 $50~80에 보험을 더합니다. 주차는 호텔과 관광지 모두 대개 무료라, 차를 빌리면 이동 비용이 줄어듭니다.",
         "공항에서 투몬까지 택시는 정액 없이 미터로 2인 짐 2개 약 10~11달러(2마일 7.20달러+짐 1개 1달러+팁 15~20%)입니다. 렌터카는 소형 1일 49~52달러·SUV 59달러·7~8인승 밴 130달러(세금·LP 포함)에 CDW 17~22달러가 별도입니다. 주차는 호텔과 관광지 모두 대개 무료라, 차를 빌리면 이동 비용이 줄어듭니다."),
        ("<tr><td>공항 → 투몬</td><td class=\"num\">15분</td><td>택시 $25 안팎</td></tr>",
         "<tr><td>공항 → 투몬</td><td class=\"num\">15분</td><td>택시 약 $10~11</td></tr>"),
        ("<tr><td>렌터카</td><td>하루</td><td class=\"num\">$50~80</td></tr>",
         "<tr><td>렌터카</td><td>하루</td><td class=\"num\">소형 $49~52 (CDW $17 별도)</td></tr>"),
    ])

    # ── 6. guam-saipan-rental-car-license-guide.html ───────────────────────
    rg = GUIDES / "guam-saipan-rental-car-license-guide.html"
    sub_file(rg, [
        ("환율은 2026년 12월 2일 <b>1달러 = 1,328.02원</b>입니다.", "환율은 2026년 12월 24일 <b>1달러 = 1,338.69원</b>입니다."),
        ("<p>렌터카 요금은 <b>차종·시즌·예약 시점</b>에 따라 크게 달라집니다. 성수기(12월 말~1월 초, 설 연휴)에는 소형차가 하루 80~100달러까지 오르고, 비수기에는 40달러 아래로 내려갑니다. 예약은 2~3개월 전에 잡고, <b>공항 픽업</b>인지 <b>호텔 픽업</b>인지 확인하세요. 공항 카운터는 도착 시간대에 줄이 길어, 짐을 찾고 30분쯤 기다릴 각오를 해야 합니다.</p>",
         "<p>렌터카 요금은 <b>차종·시즌·예약 시점</b>에 따라 크게 달라집니다. 성수기(12월 말~1월 초, 설 연휴)에는 소형차가 하루 80~100달러까지 오르고, 비수기에는 40달러 아래로 내려갑니다. 예약은 2~3개월 전에 잡고, <b>공항 픽업</b>인지 <b>호텔 픽업</b>인지 확인하세요. 공항 카운터는 도착 시간대에 줄이 길어, 짐을 찾고 30분쯤 기다릴 각오를 해야 합니다.</p>\n\n<div class=\"tb\">\n  <div class=\"tb-h\"><b>차종별 24시간 요금 — 타코·원스 공식</b><span>2026-12-24 조회 · 세금·대인·대물(LP)·무제한 주행 포함</span></div>\n  <div class=\"tb-scroll\">\n    <table>\n      <thead><tr><th>차종</th><th class=\"num\">1일</th><th class=\"num\">CDW 1일</th><th class=\"num\">CDW 포함 하루</th></tr></thead>\n      <tbody>\n        <tr><td>소형(A-Special)</td><td class=\"num\">49달러</td><td class=\"num\">17달러</td><td class=\"num\">66달러</td></tr>\n        <tr><td>소형(A-Class)</td><td class=\"num\">52달러</td><td class=\"num\">17달러</td><td class=\"num\">69달러</td></tr>\n        <tr><td>SUV</td><td class=\"num\">59달러</td><td class=\"num\">22달러</td><td class=\"num\">81달러</td></tr>\n        <tr><td>7~8인승 밴</td><td class=\"num\">130달러</td><td class=\"num\">22달러</td><td class=\"num\">152달러</td></tr>\n        <tr><td>참고(DiscoverCars 12월)</td><td class=\"num\">최저 36.31달러</td><td class=\"num\">평균 41.49달러</td><td class=\"num\">보험 포함 여부 확인</td></tr>\n      </tbody>\n    </table>\n  </div>\n</div>\n\n<p>CDW는 <b>차 대 차</b> 사고만 보장하고 최대 5만 달러까지입니다. 자기부담 1,000달러를 없애려면 ZDW 10달러, 휴차료(NOC, 250·400달러)까지 막으려면 NOC 7달러를 더합니다. 사고 처리비는 건당 150달러이고, 소형차 5일 CDW는 85달러입니다.</p>"),
        ("<tr><td>CDW만</td><td class=\"num\">17달러</td><td class=\"num\">85달러</td><td class=\"num\">112,882</td></tr>",
         f"<tr><td>CDW만</td><td class=\"num\">17달러</td><td class=\"num\">85달러</td><td class=\"num\">{round(85*USD):,}</td></tr>"),
        ("<tr><td>CDW+ZDW</td><td class=\"num\">27달러</td><td class=\"num\">135달러</td><td class=\"num\">179,283</td></tr>",
         f"<tr><td>CDW+ZDW</td><td class=\"num\">27달러</td><td class=\"num\">135달러</td><td class=\"num\">{round(135*USD):,}</td></tr>"),
        ("<tr><td>CDW+ZDW+NOC</td><td class=\"num\">34달러</td><td class=\"num\">170달러</td><td class=\"num\">225,764</td></tr>",
         f"<tr><td>CDW+ZDW+NOC</td><td class=\"num\">34달러</td><td class=\"num\">170달러</td><td class=\"num\">{round(170*USD):,}</td></tr>"),
        ("<tr><td>SUV(CDW 22)</td><td class=\"num\">22달러</td><td class=\"num\">110달러</td><td class=\"num\">146,082</td></tr>",
         f"<tr><td>SUV(CDW 22)</td><td class=\"num\">22달러</td><td class=\"num\">110달러</td><td class=\"num\">{round(110*USD):,}</td></tr>"),
        ("<tr><td>SUV 풀(22+10+7)</td><td class=\"num\">39달러</td><td class=\"num\">195달러</td><td class=\"num\">258,964</td></tr>",
         f"<tr><td>SUV 풀(22+10+7)</td><td class=\"num\">39달러</td><td class=\"num\">195달러</td><td class=\"num\">{round(195*USD):,}</td></tr>"),
        ("<b>자기부담 1,000달러(132만 원)</b>", "<b>자기부담 1,000달러(약 134만 원)</b>"),
        ("<td>1달러 = 1,328.02원</td>", "<td>1달러 = 1,338.69원</td>"),
        ("<b>보험 가격 — 타코·GU렌터카</b><span>2026-11-25 확인 · 24시간</span>",
         "<b>보험 가격 — 타코·GU렌터카</b><span>2026-12-24 확인 · 24시간</span>"),
    ])

    # ── 7. guides.json 메타·FAQ ────────────────────────────────────────────
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v125guam").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v125guam")
    g = json.loads(gp.read_text(encoding="utf-8"))
    by = {x["slug"]: x for x in g["guides"]}

    x = by["guam-4n5d-course"]
    x["updated"] = DATE
    x["desc"] = ("괌 4박5일 2026. 무료 G-CNMI ETA 45일·ESTA 40.62달러, 공항→투몬 택시 10~11달러, "
                 "레드 셔틀 15달러·렌터카 49~52달러+CDW 17달러, 사랑의 절벽 3달러·피시아이 16달러, "
                 "숙소 4박 536,184원~, 2인 1,665,460원.")
    for qa in x["faq"]:
        q, a = qa
        a = a.replace("2인 짐 2개면 9~11달러 선입니다.", "2인 짐 2개면 10~11달러 선이고, 공식 정액은 없습니다.")
        a = a.replace("5인승 렌터카는 1일 28달러에 차량 손상 보상(CDW) 17달러가 붙어 하루 45달러 선이고",
                      "소형 렌터카는 1일 49~52달러(세금·LP 포함)에 차량 손상 보상(CDW) 17달러가 붙어 하루 66~69달러 선이고")
        a = a.replace("아쿠아리움 오브 괌은 공사 휴관 보도가 있어 방문 전에 확인하세요.",
                      "아쿠아리움 오브 괌(구 언더워터월드)은 2025년 10월부터 휴관 중이고 2027년 봄 재개장 예정이라 지금은 갈 수 없습니다.")
        a = a.replace("2인 1,608,617원(1인 804,309원)입니다.", f"2인 {total:,}원(1인 {half:,}원)입니다.")
        a = a.replace("숙소를 두짓타니로 바꾸면 2인 279만 원까지 올라갑니다.", f"숙소를 두짓타니로 바꾸면 2인 {round(duri/10000):,}만 원까지 올라갑니다.")
        qa[0], qa[1] = q, a

    x = by["hawaii-guam-travel-tips-resort-fee-guide"]
    x["updated"] = DATE
    x["desc"] = x["desc"].replace("괌 렌터카 2026-12-05 확인했습니다.",
                                  "괌 택시 10~11달러·렌터카 49~52달러(CDW 17~22) 2026-12-24 확인했습니다.")
    for qa in x["faq"]:
        qa[1] = qa[1].replace("1일 50~70달러이고, 한국 면허로 운전할 수 있습니다.",
                              "괌 렌터카는 소형 1일 49~52달러·SUV 59달러(세금·LP 포함)에 CDW 17~22달러가 별도이고, 한국 면허로 운전할 수 있습니다.")

    x = by["guam-vs-saipan-comparison"]
    x["updated"] = DATE
    for qa in x["faq"]:
        qa[1] = qa[1].replace("왕복 항공권과 숙소 주소, 여권 유효기간 6개월 이상은 확인하고 출발 전 CBP 안내를 다시 보세요.",
                              "괌·사이판만 방문한다면 CBP 공식 사이트(g-cnmi-eta.cbp.dhs.gov)에서 무료 G-CNMI ETA를 늦어도 출발 5일 전까지 신청하고, 왕복 항공권과 숙소 주소, 여권 유효기간 6개월 이상은 확인하세요.")

    x = by["guam-dolphin-watching-underwater-world-guide"]
    x["updated"] = DATE
    x["desc"] = x["desc"].replace("2026-12-06 확인했습니다.", "2026-12-24 확인했습니다.")

    x = by["guam-saipan-rental-car-license-guide"]
    x["updated"] = DATE
    x["desc"] = x["desc"].replace("괌·사이판은 한국 면허로 입국일부터 30일 운전할 수 있습니다.",
                                  "괌·사이판은 한국 면허로 입국일부터 30일 운전할 수 있고, 소형 1일 49~52달러·CDW 17달러입니다.")

    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # ── 8. guide_extra.json ────────────────────────────────────────────────
    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v125guam").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v125guam")
    e = json.loads(ep.read_text(encoding="utf-8"))
    gx = e["guides"]["guam-4n5d-course"]
    gx["takeaway"] = ("투몬 4박에 남부 드라이브 하루, 피시아이 반나절이면 괌 4박5일이 채워집니다. "
                      "2인 현지 경비는 숙소를 플라자로 잡으면 약 167만 원입니다.")
    gx["facts"] = [["공항→투몬 택시", "약 10~11달러(2인·짐 2개)"], ["렌터카 1일", "66달러(소형 49 + CDW 17)"]]
    e["guides"]["guam-saipan-rental-car-license-guide"]["facts"] = [["한국 면허", "30일"], ["CDW", "소형 17·SUV 22달러"]]
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # ── 9. 잔존 검사 ──────────────────────────────────────────────────────
    bad = []
    for f in ["guam-4n5d-course.html", "guam-resorts.html", "guam-vs-saipan-comparison.html",
              "hawaii-guam-travel-tips-resort-fee-guide.html", "guam-saipan-rental-car-license-guide.html",
              "guam-dolphin-watching-underwater-world-guide.html"]:
        txt = (GUIDES / f).read_text(encoding="utf-8")
        for pat in ["54,230", "54,500", "9~11달러", "20~25달러", "30 안팎", "$25 안팎", "50~70달러", "50~80달러",
                    "1일 28달러", "18~20%", "10~15%", "1,342.28", "1,328.02", "1,335원", "공사 휴관 보도"]:
            if pat in txt:
                bad.append((f, pat))
    hub = json.loads(hp.read_text(encoding="utf-8"))["cities"]
    hg_txt = json.dumps([c for c in hub if c["slug"] == "guam"][0], ensure_ascii=False)
    for pat in ["54,230", "54,500", "ESTA 40.62달러(54,230원)", "2026년 11월 확인"]:
        if pat in hg_txt:
            bad.append(("city_hubs/guam", pat))
    print("잔존:", bad if bad else "0건")
    print(f"4n5d 2인 합계 {total:,}원 (1인 {half:,}원) · 두짓타니 {duri:,}원")

    # visa-free 중국 만료일 확인(v121에서 2028-12-31로 정정됨)
    vf = (GUIDES / "visa-free-stay-duration-guide.html").read_text(encoding="utf-8")
    print("visa-free: 2028-12-31", "2028-12-31" in vf, "| 중국 2026-12-31 잔존", "중국" in vf and "2026-12-31" in vf.split("중국", 1)[1][:400])
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
