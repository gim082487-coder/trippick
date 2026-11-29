#!/usr/bin/env python3
"""v74 상품 취소 규정 정규화 — 상세 페이지의 상태 문구(무료 취소·조건부·불가)를 다시 읽어 tours.json 의
cancel / cancelShort / cancelDays 를 채운다.

    python3 tools/patch_v74_cancel.py
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

PATTERNS = [
    (r"(사용일\s*\d+\s*일\s*전\s*\d{1,2}:\d{2}까지\s*무료\s*취소\s*가능)", "free"),
    (r"(사용일\s*\d+\s*일\s*전까지\s*무료\s*취소\s*가능)", "free"),
    (r"(예약\s*날짜\s*\d{1,2}:\d{2}[^\n]{0,12}까지\s*무료\s*취소)", "free"),
    (r"(조건부\s*취소\s*가능)", "cond"),
    (r"(취소\s*불가)", "none"),
]


def fetch(url: str) -> str:
    r = subprocess.run(["curl", "-sS", "-A", UA, "--max-time", "60", url], capture_output=True)
    return r.stdout.decode("utf-8", "ignore")


def text_of(h: str) -> str:
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", "\n", t)
    return re.sub(r"\n{2,}", "\n", t)


def main() -> int:
    p = D / "tours.json"
    t = json.loads(p.read_text(encoding="utf-8"))
    rows = [x for x in t["tours"] if x["id"].startswith("v74_")]
    print("v74 rows", len(rows))
    for r in rows:
        txt = text_of(fetch(r["sourceUrl"]))
        found = None
        for pat, kind in PATTERNS:
            m = re.search(pat, txt)
            if m:
                found = (m.group(1).strip(), kind)
                break
        if not found:
            print("  ?", r["id"], "no status")
            continue
        txt_c, kind = found
        r["cancel"] = txt_c
        if kind == "free":
            m = re.search(r"사용일\s*(\d+)\s*일 전", txt_c)
            r["cancelDays"] = int(m.group(1)) if m else 0
            r["cancelShort"] = "무료 취소"
        elif kind == "cond":
            r["cancel"] = "조건부 취소 가능(상세페이지 규정 확인)"
            r["cancelDays"] = 0
            r["cancelShort"] = "조건부 취소"
        else:
            r["cancel"] = "취소 불가(예약 후 환불 없음)"
            r["cancelDays"] = 0
            r["cancelShort"] = "취소 불가"
        print(f'  {r["id"]:34} {kind:5} {r["cancel"]}')
    p.write_text(json.dumps(t, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
