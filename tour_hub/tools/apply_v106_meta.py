#!/usr/bin/env python3
"""v106 메타 보정 — 설명 120~155자·제목 30자 이상으로 정리한다.

    python3 tools/apply_v106_meta.py

대상은 기존 가이드 중 설명이 120자 미만인 글과 제목이 30자 미만인 글이다.
설명은 이미 그 글에 있던 `dek`(사실 요약)에서 155자 이내로 잘라 채우고,
dek가 짧으면 기존 설명 뒤에 덧붙인다. 제목은 브랜드 앞에 연도를 넣어 늘린다.
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def cut(text: str, limit: int = 155) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    head = text[:limit]
    for sep in (". ", "다. ", ", ", " "):
        i = head.rfind(sep)
        if i >= limit * 0.7:
            return head[: i + (1 if sep.startswith(".") else 0)].strip()
    return head.strip()


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v106meta").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v106meta")
    g = json.loads(gp.read_text(encoding="utf-8"))
    fixed_desc = fixed_title = 0
    for x in g["guides"]:
        desc = x.get("desc") or ""
        if len(desc) < 120:
            dek = x.get("dek") or ""
            cand = cut(dek) if len(dek) >= 120 else cut((desc + " " + dek).strip())
            if len(cand) < 120:
                cand = cut(desc + " " + (x.get("h1") or "").replace("<em>", "").replace("</em>", "") + " " + dek)
            if 120 <= len(cand) <= 155:
                x["desc"] = cand
                fixed_desc += 1
        if len(x.get("seoTitle") or "") < 30:
            t = x["seoTitle"]
            if " | 트립픽" in t:
                base, tail = t.split(" | 트립픽", 1)
                if "2026" not in base:
                    base = base.rstrip() + " 2026"
                else:
                    base = base.rstrip() + " 총정리"
                x["seoTitle"] = base + " | 트립픽" + tail
            else:
                x["seoTitle"] = t + " 2026"
            fixed_title += 1
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    short_desc = [x["slug"] for x in g["guides"] if len(x["desc"]) < 120]
    long_desc = [x["slug"] for x in g["guides"] if len(x["desc"]) > 155]
    short_title = [x["slug"] for x in g["guides"] if len(x["seoTitle"]) < 30]
    dup = len(g["guides"]) - len({x["seoTitle"] for x in g["guides"]})
    print(f"설명 보정 {fixed_desc}편 · 제목 보정 {fixed_title}편")
    print(f"남은 설명 120자 미만 {len(short_desc)}편 {short_desc[:6]}")
    print(f"남은 설명 155자 초과 {len(long_desc)}편 {long_desc[:6]}")
    print(f"남은 제목 30자 미만 {len(short_title)}편 {short_title[:6]} · 제목 중복 {dup}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
