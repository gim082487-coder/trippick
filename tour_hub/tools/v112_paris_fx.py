#!/usr/bin/env python3
"""v112: 파리 가이드의 환율 기준을 사이트 공통 고정 환산(1유로 = 1,472.04원)으로 맞춘다.

    python3 tools/v112_paris_fx.py [--apply]

각 글에 적힌 기준 환율(1,429·1,445.09·1,428.57·1,459.85·1,464.13·1,474.93)로 계산된
유로-원화 짝을 찾아 1,472.04 기준으로 다시 계산한다. 짝의 비율이 그 글의 기준과
1.5% 안에서 맞을 때만 바꾸므로, 상품 가격(원화 고정)이나 무관한 숫자는 건드리지 않는다.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDES = ROOT / "content" / "guides"
TARGET = 1472.04

FILES = {
    "paris-france-travel-tips-essentials-guide.html": 1429.0,
    "paris-metro-navigo-guide.html": 1474.93,
    "paris-museum-pass-vs-individual-tickets-guide.html": 1445.09,
    "paris-louvre-orsay-museum-reservation-guide.html": 1428.57,
    "paris-disneyland-ticket-transfer-guide.html": 1459.85,
    "paris-mont-saint-michel-giverny.html": 1464.13,
}

EURO = re.compile(r"€\s*([0-9]+(?:\.[0-9]+)?)|([0-9]+(?:\.[0-9]+)?)\s*유로")
WON = re.compile(r"((?:[0-9]+만\s*)?[0-9][0-9,]*)\s*원")


def fmt(n: int, style: str) -> str:
    if "만" in style:
        man, rest = divmod(n, 10000)
        if man and rest:
            return f"{man}만 {rest:,}원"
        if man:
            return f"{man}만원"
    return f"{n:,}원"


def convert_row(row: str, basis: float) -> tuple[str, int]:
    won_m = WON.search(row)
    if not won_m:
        return row, 0
    won = int(re.sub(r"[^0-9]", "", won_m.group(1)))
    best = None
    for m in EURO.finditer(row):
        euro = float(m.group(1) or m.group(2))
        if euro <= 0:
            continue
        ratio = won / euro
        if abs(ratio - basis) / basis <= 0.015:
            best = euro
    if best is None:
        return row, 0
    new = round(best * TARGET)
    if new == won:
        return row, 0
    return row[: won_m.start()] + fmt(new, won_m.group(0)) + row[won_m.end():], 1


def main() -> int:
    apply = "--apply" in sys.argv
    total = 0
    for name, basis in FILES.items():
        p = GUIDES / name
        src = p.read_text(encoding="utf-8")
        out = []
        n = 0
        for row in re.split(r"(?i)(?=<tr>)", src):
            if not row.startswith("<tr>"):
                out.append(row)
                continue
            chunk, k = convert_row(row, basis)
            out.append(chunk)
            n += k
        text = "".join(out)
        # 문장 안의 짝 (예: 2.55유로(3,761원))
        def inline(m):
            nonlocal n
            euro, won = float(m.group(1)), int(m.group(2).replace(",", ""))
            if abs(won / euro - basis) / basis <= 0.015:
                new = round(euro * TARGET)
                if new != won:
                    n += 1
                    return m.group(0).replace(m.group(2), f"{new:,}")
            return m.group(0)

        text = re.sub(r"([0-9]+(?:\.[0-9]+)?)유로\(([0-9][0-9,]*)(원)?\)", inline, text)
        if n:
            print(f"  {name}: {n}곳 ({basis} → {TARGET})")
            total += n
            if apply:
                p.write_text(text, encoding="utf-8")
    print(("적용 " if apply else "미리보기 ") + f"{total}곳")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
