#!/usr/bin/env python3
"""v101 — FAQ 없는 69편에 guides.json `faq` 를 넣고, 본문에 FAQ 절(화면)을 붙인다.

- 도구 FAQ 는 `tools/v101_faqs.json`(slug → [[q, a], ...]) 한 곳에서 온다.
- 화면 FAQ 는 build_pages.py 가 `<!-- @FAQ -->` 자리에 guides.json faq 로 그린다.
- 이미 본문에 손으로 쓴 FAQ 절(<h2 id="faq">)이 있는 6편은 그 절을 그대로 두고
  JSON-LD 만 만들기 위해 guides.json 에만 넣는다(중복 방지).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
FAQ_SRC = ROOT / "tools" / "v101_faqs.json"


def short_title(g: dict) -> str:
    for key in ("navTitle", "seoTitle"):
        raw = g.get(key) or ""
        if not raw:
            continue
        txt = re.sub(r"<[^>]+>", "", raw)
        txt = re.sub(r"\s*\|.*$", "", txt)          # " | 트립픽" 제거
        txt = re.split(r"[—,·(]", txt)[0].strip()
        if 2 <= len(txt) <= 34:
            return txt
    return "자주 묻는 질문"


def main() -> None:
    data = json.loads((DATA / "guides.json").read_text(encoding="utf-8"))
    faqs = json.loads(FAQ_SRC.read_text(encoding="utf-8"))
    added, screen = 0, 0
    for g in data["guides"]:
        slug = g["slug"]
        pairs = faqs.get(slug)
        if not pairs:
            continue
        if not g.get("faq"):
            g["faq"] = [list(p) for p in pairs]
            added += 1
        body_path = GUIDES / f"{slug}.html"
        body = body_path.read_text(encoding="utf-8")
        if "<!-- @FAQ -->" in body or 'id="faq"' in body:
            continue
        block = f'<h2 id="faq">{short_title(g)} FAQ</h2>\n\n<!-- @FAQ -->\n'
        m = list(re.finditer(r'<div class="win">', body))
        if m and body[m[-1].start():].count("<h2") == 0:
            pos = m[-1].start()
            body = body[:pos] + block + "\n" + body[pos:]
        else:
            body = body.rstrip() + "\n\n" + block
        body_path.write_text(body, encoding="utf-8")
        screen += 1
    (DATA / "guides.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    print(f"[v101_faq] guides.json faq 추가 {added}편 · 본문 FAQ 절 추가 {screen}편")


if __name__ == "__main__":
    main()
