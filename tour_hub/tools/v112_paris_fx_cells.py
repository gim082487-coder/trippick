#!/usr/bin/env python3
"""v112: 파리 가이드 표의 ‘원화’ 열(단위 없는 숫자)을 1유로 = 1,472.04원으로 다시 계산한다.

    python3 tools/v112_paris_fx_cells.py [--apply]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDES = ROOT / "content" / "guides"
TARGET = 1472.04

FILES = {
    "paris-museum-pass-vs-individual-tickets-guide.html": 1445.09,
    "paris-louvre-orsay-museum-reservation-guide.html": 1428.57,
    "paris-mont-saint-michel-giverny.html": 1464.13,
    "paris-disneyland-ticket-transfer-guide.html": 1459.85,
    "paris-metro-navigo-guide.html": 1474.93,
    "paris-versailles-palace-ticket-rer-c-guide.html": 1428.57,
}

EURO = re.compile(r"€\s*([0-9]+(?:\.[0-9]+)?)|([0-9]+(?:\.[0-9]+)?)\s*유로")
TD = re.compile(r"<td[^>]*>(.*?)</td>", re.S)


def won_index(thead: str):
    ths = re.findall(r"<th[^>]*>(.*?)</th>", thead, re.S)
    for i, t in enumerate(ths):
        t = re.sub(r"<[^>]+>", "", t).strip()
        if t in ("원화", "원", "원화(성인)", "원화(비유럽)"):
            return i
    return None


def main() -> int:
    apply = "--apply" in sys.argv
    total = 0
    for name, basis in FILES.items():
        p = GUIDES / name
        src = p.read_text(encoding="utf-8")
        out, pos, n = [], 0, 0
        for m in re.finditer(r"<table>(.*?)</table>", src, re.S):
            out.append(src[pos:m.start()])
            table = m.group(1)
            thead_m = re.search(r"<thead>(.*?)</thead>", table, re.S)
            idx = won_index(thead_m.group(1)) if thead_m else None
            if idx is None:
                out.append(m.group(0))
                pos = m.end()
                continue
            rows = []
            for row in re.split(r"(?i)(?=<tr>)", table):
                if not row.startswith("<tr>"):
                    rows.append(row)
                    continue
                cells = list(TD.finditer(row))
                if len(cells) <= idx:
                    rows.append(row)
                    continue
                cell = cells[idx]
                txt = re.sub(r"<[^>]+>", "", cell.group(1)).strip()
                num = re.fullmatch(r"([0-9][0-9,]*)", txt)
                if not num:
                    rows.append(row)
                    continue
                won = int(num.group(1).replace(",", ""))
                euro = None
                for c in cells:
                    if c is cell:
                        continue
                    for e in EURO.finditer(c.group(1)):
                        v = float(e.group(1) or e.group(2))
                        if v > 0 and abs(won / v - basis) / basis <= 0.015:
                            euro = v
                if euro is None:
                    rows.append(row)
                    continue
                new = round(euro * TARGET)
                if new == won:
                    rows.append(row)
                    continue
                rows.append(row[: cell.start(1)] + f"{new:,}" + row[cell.end(1):])
                n += 1
            out.append("".join(rows))
            pos = m.end()
        out.append(src[pos:])
        text = "".join(out)
        if n:
            print(f"  {name}: {n}칸 ({basis} → {TARGET})")
            total += n
            if apply:
                p.write_text(text, encoding="utf-8")
    print(("적용 " if apply else "미리보기 ") + f"{total}칸")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
