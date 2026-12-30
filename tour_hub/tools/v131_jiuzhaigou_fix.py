#!/usr/bin/env python3
"""v131: 44호 구채구·황룡 백로그 정비.

- 본문 상단 '구채구·황룡 핵심 3숫자' 요약 블록을 '3줄 요약' 위에 삽입
  (① 청두동→황룡구채역 고속철 2등석 141위안 ② 구채구 비수기 160위안(성수기 280위안)
   ③ 황룡 비수기 60위안(12/16~5/31))
- '성수기 280위안(55,910원)' 반올림 규칙 확인(199.68×280=55,910.4 → 반올림 55,910, 다른 금액과 일치)
  및 '2인 55,910원으로 23,962원 더' 문장의 1인/2인 혼동을 정정(1인 55,910원·2인 111,821원, 1인 23,962원·2인 47,923원 더)
- 2026-12-30 환율(1위안 200.04원·1달러 1,331.56원) 안내 한 줄 병기(원화 환산은 12-29 고시 기준 유지)
- '인천–청두 왕복 333,400원~'이 2027-02-20~25 조회 운임임을 본문·표에 명시
- updated 2026-12-30 갱신(fxNote에 12-30 고시 추가)
- 청두 3박4일 가이드: 본문에 구채구·황룡 가이드 링크 + 고속철 최단 1시간 39분 한 줄,
  FAQ 구채구 답변에 같은 안내 보강, updated 2026-12-30

    python3 tools/v131_jiuzhaigou_fix.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
DATE = "2026-12-30"
JZ = "china-jiuzhaigou-huanglong-4n5d-guide"
CD = "chengdu-3n4d-course-guide"


def rep(text: str, old: str, new: str, n: int | None = None) -> str:
    c = text.count(old)
    if c == 0:
        if new in text:
            return text
        raise SystemExit(f"찾지 못함: {old[:90]!r}")
    if n is not None and c != n:
        raise SystemExit(f"개수 불일치({c} != {n}): {old[:90]!r}")
    return text.replace(old, new)


def backup(name: str) -> None:
    p = DATA / name
    if p.exists() and not (DATA / f"{name}.bak-v131pre").exists():
        shutil.copy2(p, DATA / f"{name}.bak-v131pre")


def fix_jiuzhaigou_html() -> None:
    p = GUIDES / f"{JZ}.html"
    s = p.read_text(encoding="utf-8")

    # 1) 핵심 3숫자 요약 블록을 3줄 요약 위에 삽입
    note3 = ('<div class="note"><span class="lb">구채구·황룡 핵심 3숫자</span>\n'
             '<p>① <b>청두동→황룡구채역 고속철 2등석 141위안</b> — 최단 1시간 39분·하루 28편 '
             '② <b>구채구 비수기 160위안</b> — 입장 80+관광차 80(성수기 280위안) '
             '③ <b>황룡 비수기 60위안</b> — 12월 16일~5월 31일(성수기 170위안)</p>\n'
             '</div>')
    anchor = '<div class="note"><span class="lb">3줄 요약</span>'
    if "구채구·황룡 핵심 3숫자" not in s:
        s = rep(s, anchor, note3 + "\n\n" + anchor, n=1)

    # 2) 2026-12-30 환율 안내 한 줄(원화 환산 기준은 12-29 고시 유지)
    s = rep(s,
            "환율은 트립픽 fx.json 2026-12-29 09:02 고시로 <b>1위안 = 199.68원</b>, <b>1달러 = 1,338.69원</b>입니다.</p>",
            "환율은 트립픽 fx.json 2026-12-29 09:02 고시로 <b>1위안 = 199.68원</b>, <b>1달러 = 1,338.69원</b>입니다. "
            "2026년 12월 30일 09:02 고시는 1위안 = 200.04원·1달러 = 1,331.56원으로, 아래 원화 환산은 12월 29일 고시 기준입니다.</p>",
            n=1)

    # 3) 1인/2인 혼동 정정 (성수기 280위안 = 1인 55,910원)
    s = rep(s,
            "반대로 여름 성수기로 바꾸면 구채구 입장이 2인 55,910원으로 23,962원 더 오릅니다.",
            "반대로 여름 성수기로 바꾸면 구채구 입장이 1인 55,910원(2인 111,821원)으로 1인 23,962원(2인 47,923원) 더 오릅니다.",
            n=1)

    # 4) 인천–청두 왕복 333,400원~ = 2027-02-20~25 조회 운임임을 표·본문·경비표·링크표에 명시
    s = rep(s,
            '<td>트립닷컴 2026-12-29 · 2/20~25 · 일반석</td>',
            '<td>트립닷컴 2026-12-29 조회 · 2027-02-20~25 출발 · 일반석</td>',
            n=1)
    s = rep(s,
            "2026년 12월 29일 기준 직항 왕복은 <b>333,400원</b>부터(쓰촨항공, 2월 20일~25일) 검색됐습니다.",
            "2026년 12월 29일 조회 기준 직항 왕복은 <b>333,400원</b>부터(쓰촨항공, <b>2027년 2월 20일~25일 출발</b>) 검색됐습니다. "
            "이는 2월 조회 운임이라 12~1월 겨울 출발 운임과 다릅니다.",
            n=1)
    s = rep(s,
            '<td>쓰촨항공 직항 · 트립닷컴 2026-12-29</td>',
            '<td>쓰촨항공 직항 · 2027-02-20~25 조회 운임(트립닷컴 2026-12-29)</td>',
            n=1)
    s = rep(s,
            '<td>CA402 직항 4시간 · 왕복 333,400원~</td>',
            '<td>CA402 직항 4시간 · 왕복 333,400원~(2027-02-20~25 조회)</td>',
            n=1)

    p.write_text(s, encoding="utf-8")


def fix_chengdu_html() -> None:
    p = GUIDES / f"{CD}.html"
    s = p.read_text(encoding="utf-8")
    line = ('<p>일정을 하루 더 늘려 <b>구채구·황룡</b>까지 가려면 '
            '<a href="china-jiuzhaigou-huanglong-4n5d-guide.html">구채구·황룡 4박5일 가이드</a>를 보세요. '
            '청두동역→황룡구채역 고속철이 <b>최단 1시간 39분</b>·2등석 141위안이고, '
            '역에서 구채구 입구까지 직통버스 51~60위안·약 2시간입니다.</p>')
    anchor = '<h2 id="food">음식 가격 — 훠궈 1인 70~120위안</h2>'
    if "china-jiuzhaigou-huanglong-4n5d-guide.html" not in s:
        s = rep(s, anchor, line + "\n\n" + anchor, n=1)
    p.write_text(s, encoding="utf-8")


def fix_guides_json() -> None:
    backup("guides.json")
    gp = DATA / "guides.json"
    g = json.loads(gp.read_text(encoding="utf-8"))
    by = {x["slug"]: x for x in g["guides"]}

    jz = by[JZ]
    jz["updated"] = DATE
    note = " · 2026-12-30 09:02 고시 1위안 = 200.04원 · 1달러 = 1,331.56원(원화 환산은 12-29 고시 기준)"
    if "2026-12-30 09:02" not in (jz.get("fxNote") or ""):
        jz["fxNote"] = (jz.get("fxNote") or "") + note

    cd = by[CD]
    cd["updated"] = DATE
    old_q = "3박 4일이면 어디까지 가능한가요?"
    for pair in cd.get("faq") or []:
        if pair[0] == old_q:
            if "china-jiuzhaigou-huanglong-4n5d-guide" not in pair[1]:
                pair[1] = (pair[1].rstrip()
                           + " 구채구·황룡은 청두동→황룡구채역 고속철 최단 1시간 39분 코스이고, "
                             "구채구·황룡 4박5일 가이드(china-jiuzhaigou-huanglong-4n5d-guide)에 정리했습니다.")
            break
    else:
        raise SystemExit("청두 FAQ 문항을 찾지 못함")

    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> int:
    fix_jiuzhaigou_html()
    fix_chengdu_html()
    fix_guides_json()
    print("v131 jiuzhaigou·chengdu fix done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
