#!/usr/bin/env python3
"""v96 — 표 헤더·계산기 라벨·각주에 남아 있던 '100엔 = 838원' 표기에 기준일을 붙인다.

금액 자체는 staticBasis(2026-11-20 고정 환산)로 계산된 값이라 바꾸지 않는다.
staticBasis 재계산은 사용자 확인 대기 항목이고, 여기서는 '언제 기준 환산인지'만
화면에 드러내 도구 바의 실시간 환율(821원)과 왜 다른지 읽는 사람이 알 수 있게 한다.
fukuoka-2n3d-budget-course-guide 는 쇼츠 옛 환산값과의 차이를 비교 설명하는 글이라
의도적으로 그대로 둔다.

    python3 tools/v96_fx_labels.py [--dry]
"""
from __future__ import annotations

import glob
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRY = "--dry" in sys.argv
SKIP = {"fukuoka-2n3d-budget-course-guide.html"}

RULES = [
    # 목록형 산문: 기준 문구에 날짜를 붙인다.
    ("사이트 공통 기준 <b>100엔", "사이트 공통 기준(고정 환산, 2026-11-20) <b>100엔"),
    ("사이트 공통 기준 <b>100엔 = 838원, 1유로", "사이트 공통 기준(고정 환산, 2026-11-20) <b>100엔 = 838원, 1유로"),
    # 각주 괄호 표기
    ("838원(사이트 공통 기준환율)", "838원(사이트 고정 환산, 2026-11-20)"),
    ("838원(사이트 공통 기준)", "838원(사이트 고정 환산, 2026-11-20)"),
    ("838원(사이트 공통, ", "838원(사이트 고정 환산, 2026-11-20 · "),
    ("838원(2026-11 기준, ", "838원(사이트 고정 환산, 2026-11-20, "),
    ("838원(2026-11 기준)", "838원(사이트 고정 환산, 2026-11-20)"),
    ("838원 (2026-11-17 기준, ", "838원(사이트 고정 환산, 2026-11-20, "),
    ("838원 환율로", "838원 환율(사이트 고정, 2026-11-20)로"),
    # 표 헤더·계산기 라벨
    ("100엔=838원", "100엔=838원(고정 2026-11-20)"),
    ("100엔 = 838원", "100엔 = 838원(사이트 고정 환산, 2026-11-20)"),
]


def main() -> int:
    changed = []
    total = 0
    for path in sorted(glob.glob(str(ROOT / "content" / "guides" / "*.html"))):
        p = Path(path)
        if p.name in SKIP:
            continue
        src = p.read_text(encoding="utf-8")
        out = src
        n = 0
        for a, b in RULES:
            if a not in out:
                continue
            # 이미 기준이 붙은 자리는 건너뛴다(중복 방지).
            parts = out.split(a)
            rebuilt = parts[0]
            for nxt in parts[1:]:
                if a == "100엔 = 838원" and nxt.lstrip().startswith("(") and "고정" in nxt[:40]:
                    rebuilt += a + nxt
                elif a == "100엔=838원" and nxt.lstrip().startswith("(고정"):
                    rebuilt += a + nxt
                else:
                    rebuilt += b + nxt
                    n += 1
            out = rebuilt
        if out != src:
            if not DRY:
                bak = p.with_suffix(".html.bak-v96fx")
                if not bak.exists():
                    shutil.copy2(p, bak)
                p.write_text(out, encoding="utf-8")
            changed.append((p.name, n))
            total += n
    print(f"[v96 fx] {len(changed)}편 {total}곳 표기 정비 {'(dry)' if DRY else ''}")
    for name, n in changed:
        print(f"  · {name} {n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
