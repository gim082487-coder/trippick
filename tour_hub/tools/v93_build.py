#!/usr/bin/env python3
"""v93: 배치 스펙을 content/guides/*.html 로 쓰고 guides.json·guide_extra.json 에 반영.

    python3 tools/v93_build.py v93_specs_b1 v93_specs_b2 v93_specs_b3 v93_specs_b4
"""
from __future__ import annotations

import importlib
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v93_common as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
DATE = "2026-12-05"


def main(mods: list[str]) -> int:
    specs = []
    for m in mods:
        mod = importlib.import_module(m)
        specs.extend(mod.SPECS)
    gp = DATA / "guides.json"
    bak = DATA / "guides.json.bak-v93"
    if not bak.exists():
        shutil.copy2(gp, bak)
    g = json.loads(gp.read_text(encoding="utf-8"))
    have = {x["slug"] for x in g["guides"]}
    known = have | {s["slug"] for s in specs}

    written = 0
    cred_path = Path(__file__).resolve().parent / "v93_credits.json"
    credits = json.loads(cred_path.read_text(encoding="utf-8")) if cred_path.exists() else {}
    for spec in specs:
        slug = spec["slug"]
        body = C.render_body(spec)
        (GUIDES / f"{slug}.html").write_text(body, encoding="utf-8")
        written += 1
        item = dict(spec["meta"])
        if slug in credits:
            item["imageCredit"] = credits[slug]
        item.setdefault("read", 11)
        item["published"] = item.get("published", DATE)
        item["updated"] = DATE
        item["related"] = [r for r in item.get("related", []) if r in known and r != slug]
        if slug in have:
            for i, x in enumerate(g["guides"]):
                if x["slug"] == slug:
                    g["guides"][i] = item
        else:
            g["guides"].append(item)
        print(f"  · {slug}: 본문 {C.text_len(body):,}자 · 표 {body.count('class=\"tb\"')}개 · "
              f"제휴 {body.count('rel=\"noopener sponsored\"')}건")

    # 역링크
    for spec in specs:
        slug = spec["slug"]
        for target in spec["meta"].get("related", []):
            for x in g["guides"]:
                if x["slug"] != target:
                    continue
                rel = x.setdefault("related", [])
                if slug in rel:
                    rel.remove(slug)
                rel.insert(0, slug)
    for x in g["guides"]:
        x["related"] = [r for r in (x.get("related") or []) if r in known and r != x["slug"]]

    g["updated"] = DATE
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    eb = DATA / "guide_extra.json.bak-v93"
    if not eb.exists():
        shutil.copy2(ep, eb)
    e = json.loads(ep.read_text(encoding="utf-8"))
    for spec in specs:
        e["guides"][spec["slug"]] = spec["extra"]
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"[v93_build] 본문 {written}편 · 가이드 {len(g['guides'])}편 · "
          f"guide_extra {len(e['guides'])}편")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
