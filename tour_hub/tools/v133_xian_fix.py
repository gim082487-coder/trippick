#!/usr/bin/env python3
"""v133: 46호 시안 3박4일 백로그 정비.

- 본문 상단 '시안 핵심 3숫자' 요약 블록을 기존 '먼저 알아 둘 것' 위에 삽입
  (① 병마용 성인 120위안 ② 성벽 성인 54위안 ③ 셴양공항→시내 지하철 14호선 7위안)
- 원문·표·FAQ 핵심 수치(120위안·54위안·7위안·관광버스 306 시안 동역 출발·무비자 2028-12-31) 확인
- fxNote·본문에 2027-01-01 09:02 고시(1위안 199.88원·1달러 1,329.79원) 병기
  — 기존 원화 숫자는 2026-12-08 1위안=201원 기준 그대로 두고 기준일만 표시
- guide_extra 시안 facts 2 → 6개 보강·takeaway 2027-01-01 기준
- updated 2027-01-01 (published 2026-12-08 유지)

    python3 tools/v133_xian_fix.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
DATE = "2027-01-01"
CD = "xian-terracotta-3n4d-guide"

BLOCK = ('<div class="note"><span class="lb">시안 핵심 3숫자</span>\n'
         '<p>① <b>병마용 성인 120위안</b> — 여권으로 7일 전 예약 · 겨울(11/16~3/15) 마지막 입장 16:30 '
         '② <b>시안 성벽 성인 54위안</b> — 자전거 1인 45위안 · 매표 창구 없음 '
         '③ <b>셴양공항→시내 지하철 14호선 7위안</b> — 30~35분 · 막차 22:24(T5) · 해외 카드 비접촉 불가</p>\n'
         '</div>')

FX = ('<p>환율은 <b>2027년 1월 1일 09:02 고시</b>로 <b>1위안 = 199.88원</b>·<b>1달러 = 1,329.79원</b>입니다. '
      '아래 원화 표기는 2026년 12월 8일 기준(1위안 201원)으로 환산한 값이라 2027년 1월 1일 기준과 1% 안팎 차이가 납니다. '
      '핵심 수치(병마용 120위안·성벽 54위안·자전거 45위안·공항 14호선 7위안·관광버스 306번 시안 동역 출발·무비자 2028년 12월 31일)는 '
      '진시황제릉박물원·시안 성벽·시안 지하철·시안시 교통 공식 안내와 변동 없음을 다시 확인했습니다.</p>')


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
    if p.exists() and not (DATA / f"{name}.bak-v133pre").exists():
        shutil.copy2(p, DATA / f"{name}.bak-v133pre")


def fix_html() -> None:
    p = GUIDES / f"{CD}.html"
    s = p.read_text(encoding="utf-8")
    if "시안 핵심 3숫자" not in s:
        anchor = '<div class="note">\n  <span class="lb">먼저 알아 둘 것</span>'
        s = rep(s, anchor, BLOCK + "\n\n" + anchor, n=1)
    if "199.88원" not in s:
        anchor2 = "1위안 = 201원(사이트 고정 환산)으로 계산했습니다.</p>"
        s = rep(s, anchor2, anchor2 + "\n\n" + FX, n=1)
    # 원화 기준일 표시(숫자는 그대로)
    s = rep(s, "<span>3박 4일 · 1위안=201원</span>", "<span>3박 4일 · 1위안=201원(2026-12-08 기준)</span>", n=1)
    # 핵심 수치 재확인 표기
    s = rep(s, "<b>시안 3박 4일 기본 동선</b><span>2026-12 확인</span>",
            "<b>시안 3박 4일 기본 동선</b><span>2026-12 확인 · 2027-01-01 재확인</span>", n=1)
    s = rep(s, "<b>진시황제릉박물원 요금·시간</b><span>2026-12 확인</span>",
            "<b>진시황제릉박물원 요금·시간</b><span>2026-12 확인 · 2027-01-01 재확인</span>", n=1)
    s = rep(s, "<b>성벽 요금과 대여</b><span>2026-12 확인</span>",
            "<b>성벽 요금과 대여</b><span>2026-12 확인 · 2027-01-01 재확인</span>", n=1)
    s = rep(s, "<b>공항 → 시내</b><span>2026-11 확인</span>",
            "<b>공항 → 시내</b><span>2026-11 확인 · 2027-01-01 재확인</span>", n=1)
    p.write_text(s, encoding="utf-8")

    # 재확인: 핵심 수치가 본문에 모두 남아 있는지
    for token in ("병마용 성인 120위안", "성벽 성인 54위안", "지하철 14호선 7위안",
                  "관광버스 5번(306)", "시안 동역 출발", "2028-12-31", "199.88원"):
        if token not in s:
            raise SystemExit(f"핵심 수치 누락: {token}")


def fix_json() -> None:
    backup("guides.json")
    gp = DATA / "guides.json"
    g = json.loads(gp.read_text(encoding="utf-8"))
    by = {x["slug"]: x for x in g["guides"]}
    cd = by[CD]
    cd["updated"] = DATE
    note = " · 2027년 1월 1일 09:02 고시 1위안 = 199.88원 · 1달러 = 1,329.79원(원화 환산은 2026-12-08 1위안 201원 기준)"
    if "199.88원" not in (cd.get("fxNote") or ""):
        cd["fxNote"] = (cd.get("fxNote") or "") + note
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    backup("guide_extra.json")
    ep = DATA / "guide_extra.json"
    e = json.loads(ep.read_text(encoding="utf-8"))
    ex = e["guides"][CD]
    ex["facts"] = [
        ["병마용", "120위안 · 16:30 마감"],
        ["성벽", "54위안"],
        ["공항 14호선", "7위안 · 막차 22:24"],
        ["성벽 자전거 1인", "45위안"],
        ["시내 지하철", "2위안~"],
        ["공항버스", "25위안"],
    ]
    ex["takeaway"] = ("병마용 120위안(여권 7일 전 예약 · 겨울 11/16~3/15 마지막 입장 16:30), "
                      "성벽 54위안·자전거 45위안, 셴양공항→시내 14호선 7위안(막차 22:24). "
                      "무비자는 2028년 12월 31일까지 30일, 2027-01-01 09:02 고시 1위안=199.88원.")
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> int:
    fix_html()
    fix_json()
    print("v133 xian fix done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
