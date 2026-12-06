#!/usr/bin/env python3
"""v97: tools/v97_credits.json 의 위키미디어 저자·라이선스를 guides.json imageCredit 에 반영한다."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def main() -> int:
    creds = json.loads((ROOT / "tools" / "v97_credits.json").read_text(encoding="utf-8"))
    gp = DATA / "guides.json"
    g = json.loads(gp.read_text(encoding="utf-8"))
    n = 0
    for guide in g["guides"]:
        c = creds.get(guide["slug"])
        if c and guide.get("imageCredit") != c:
            guide["imageCredit"] = c
            n += 1
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"imageCredit {n}편 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
