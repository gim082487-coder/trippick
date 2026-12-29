#!/usr/bin/env python3
"""v130: 43호 충칭 백로그 정비 — 장강 케이블카 연례 정비 문구를 현재형으로 정리,
핵심 3숫자 요약 블록 추가, updated 2026-12-29 갱신, guide_extra facts 보강.

    python3 tools/v130_chongqing_fix.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
DATE = "2026-12-29"
CQ = "china-chongqing-3n4d-guide"


def rep(text: str, old: str, new: str, n: int | None = None) -> str:
    c = text.count(old)
    if c == 0:
        if new in text:
            return text
        raise SystemExit(f"찾지 못함: {old[:80]!r}")
    if n is not None and c != n:
        raise SystemExit(f"개수 불일치({c} != {n}): {old[:80]!r}")
    return text.replace(old, new)


def backup(name: str) -> None:
    p = DATA / name
    if p.exists() and not (DATA / f"{name}.bak-v130pre").exists():
        shutil.copy2(p, DATA / f"{name}.bak-v130pre")


def fix_html() -> None:
    p = GUIDES / f"{CQ}.html"
    s = p.read_text(encoding="utf-8")

    # 1) 장강 케이블카 연례 정비 문구 → 현재형
    s = rep(s, "겨울 08:00~21:00 · 정비 12/7~21 휴무, 12/22 재개",
            "2026-12 정비 완료 · 겨울 08:00~21:00")
    s = rep(s, "2026년 12월 7~21일은 연례 정비로 운휴하고 22일 재개 예정이었으니, 그 전후 여행이라면 공식 공지를 확인하세요.",
            "2026년 12월 연례 정비는 끝났고 겨울 운행은 08:00~21:00입니다. 당일 운휴는 공식 공지에서 확인하세요.")

    # 2) 환율 변동 표기 확인(2026-12-29 09:02 고시)
    s = rep(s, "환율은 트립픽 fx.json 2026-12-28 09:02 고시로 <b>1위안 = 199.56원</b>, <b>1달러 = 1,333.33원</b>입니다.</p>",
            "환율은 트립픽 fx.json 2026-12-28 09:02 고시로 <b>1위안 = 199.56원</b>, <b>1달러 = 1,333.33원</b>입니다. "
            "2026년 12월 29일 09:02 고시는 1위안 = 199.68원·1달러 = 1,338.69원으로, 아래 원화 환산은 12월 28일 고시 기준입니다.</p>")

    # 3) 핵심 3숫자 요약 블록(43호 쇼츠 유입 착지)
    note3 = ('<div class="note"><span class="lb">충칭 핵심 3숫자</span>\n'
             '<p>① <b>중국 무비자 30일</b> — 2028년 12월 31일까지 연장 ② <b>장강 케이블카 편도 30위안·왕복 50위안</b> — 겨울 08:00~21:00 '
             '③ <b>우룽 천생삼교 비수기 125위안</b> — 11~2월(성수기 155위안)</p>\n'
             '</div>')
    anchor = '<div class="note"><span class="lb">3줄 요약</span>'
    if "충칭 핵심 3숫자" not in s:
        s = rep(s, anchor, note3 + "\n\n" + anchor, n=1)

    p.write_text(s, encoding="utf-8")


def fix_guides_json() -> None:
    backup("guides.json")
    gp = DATA / "guides.json"
    g = json.loads(gp.read_text(encoding="utf-8"))
    x = next(a for a in g["guides"] if a["slug"] == CQ)
    x["updated"] = DATE
    x["fxNote"] = ("2026-12-29 09:02 고시 · 주한중국대사관·중국관광청·충칭 장베이공항·우룽 관광·"
                   "대쭈석각연구원·WMO · 1위안 = 199.68원 · 1달러 = 1,338.69원")
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def fix_guide_extra() -> None:
    backup("guide_extra.json")
    ep = DATA / "guide_extra.json"
    e = json.loads(ep.read_text(encoding="utf-8"))
    cq = e["guides"][CQ]
    facts = [f for f in cq.get("facts", []) if f[0] not in ("장강 케이블카", "무비자", "공항 지하철")]
    facts.insert(1, ["장강 케이블카", "편도 30위안 · 왕복 50위안"])
    facts.append(["무비자", "30일 · 2028-12-31까지"])
    facts.append(["공항 지하철", "10호선 6~8위안"])
    cq["facts"] = facts
    cq["takeaway"] = ("무비자 30일(2028-12-31까지), CA440 직항 3시간 55분·왕복 472,272원, 공항 지하철 10호선 6~8위안·K01 15위안·택시 45~55위안, "
                      "홍야동 무료(18:30~23:00 점등), 장강 케이블카 편도 30/왕복 50위안, 야간 유람선 128위안~, 우룽 천생삼교 비수기 125위안. 2인 3박4일 약 168만 원.")
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> int:
    fix_html()
    fix_guides_json()
    fix_guide_extra()
    print("v130 Chongqing fix done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
