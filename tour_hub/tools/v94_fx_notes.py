#!/usr/bin/env python3
"""v94 — 838원 표기를 '사이트 고정 환산(2026-11-20)' 으로 명시한다.

staticBasis(100엔 = 838원)는 임의로 바꾸지 않는다. 대신 본문·메타에 날짜 없이
'100엔 = 838원'만 적혀 있던 곳에 기준을 붙여, 화면 위 도구 바의 실시간 환율
(예: 100엔 = 821원)과 왜 다른지 읽는 사람이 알 수 있게 한다.

    python3 tools/v94_fx_notes.py [--dry]
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
DATA = ROOT / "data"
DRY = "--dry" in sys.argv

NOTE = "(사이트 고정 환산, 2026-11-20)"
# 표 헤더(‘… · 100엔 = 838원’ 같은 한 줄)는 건드리지 않고, 산문·각주 문장만 기준을 붙인다.
PAT = re.compile(
    r"100엔\s*=\s*838원(?=(?:</b>)?입니다|으로|</li>)", re.M
)


def main() -> None:
    total = 0
    touched = []
    for path in sorted(list((CONTENT / "guides").glob("*.html")) + list((CONTENT / "pages").glob("*.html"))):
        src = path.read_text(encoding="utf-8")
        out, n = PAT.subn("100엔 = 838원" + NOTE, src)
        if n:
            total += n
            touched.append((path.relative_to(ROOT), n))
            if not DRY:
                bak = path.with_suffix(path.suffix + ".bak-v94")
                if not bak.exists():
                    shutil.copy2(path, bak)
                path.write_text(out, encoding="utf-8")

    gj = DATA / "guides.json"
    doc = json.loads(gj.read_text(encoding="utf-8"))
    fx = 0
    for g in doc["guides"]:
        note = (g.get("fxNote") or "").strip()
        if note in ("100엔 = 838원", "100엔=838원"):
            g["fxNote"] = "100엔 = 838원 · 고정 환산(2026-11-20)"
            fx += 1
    if fx and not DRY:
        bak = DATA / "guides.json.bak-v94fx"
        if not bak.exists():
            shutil.copy2(gj, bak)
        gj.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(f"[v94 fx] 본문 {total}곳 · 메타 {fx}편 {'(dry)' if DRY else ''}")
    for p, n in touched[:12]:
        print(f"  {p} {n}")


if __name__ == "__main__":
    main()
