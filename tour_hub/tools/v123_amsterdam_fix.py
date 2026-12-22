#!/usr/bin/env python3
"""v123 백로그 정비: /amsterdam 도시 허브에 잘못 연결된 폴란드·헬싱키 가이드를 원래대로 되돌린다.

    python3 tools/v123_amsterdam_fix.py

- v112(헬싱키) · v113(폴란드) 회차에서 도시 허브가 없어 임시로 /amsterdam 허브 최상단에 붙였던
  두 가이드를 /amsterdam 허브 목록·guide_extra.hub·guides.json toolHub 에서 뺀다.
- 폴란드·헬싱키 전용 도시 허브는 아직 없으므로 두 가이드는 목적지 무관(/prep)으로 돌아간다.
- 암스테르담 허브의 관련 가이드는 실제 암스테르담 가이드 2편만 남는다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

AMSTERDAM_HUB = "amsterdam"
WRONG = [
    "poland-krakow-warsaw-auschwitz-3n4d-guide",
    "helsinki-tallinn-ferry-2n3d-guide",
]
AMSTERDAM_GUIDES = [
    "amsterdam-i-amsterdam-city-card-vs-gvb-guide",
    "amsterdam-canal-cruise-anne-frank-vangogh-guide",
]


def main() -> int:
    # 1) city_hubs.json — /amsterdam 허브 guides 목록 정리
    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v123ams").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v123ams")
    h = json.loads(hp.read_text(encoding="utf-8"))
    hub = next(c for c in h["cities"] if c["slug"] == AMSTERDAM_HUB)
    before = list(hub.get("guides") or [])
    kept = [s for s in (hub.get("guides") or []) if s not in WRONG]
    # 남는 가이드가 비면 실제 암스테르담 가이드로 채운다(순서는 기존 순서 유지)
    if not kept:
        kept = list(AMSTERDAM_GUIDES)
    hub["guides"] = kept
    hub["updated"] = "2026-12-22"
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"/amsterdam guides {len(before)}편 → {len(kept)}편: {before} → {kept}")

    # 2) guides.json — 두 가이드 toolHub null
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v123amsp").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v123amsp")
    g = json.loads(gp.read_text(encoding="utf-8"))
    for x in g["guides"]:
        if x["slug"] in WRONG:
            print(f"  guides.json toolHub {x['slug']}: {x.get('toolHub')} → None")
            x["toolHub"] = None
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 3) guide_extra.json — 두 가이드 hub null
    ep = DATA / "guide_extra.json"
    if not (DATA / "guide_extra.json.bak-v123amse").exists():
        shutil.copy2(ep, DATA / "guide_extra.json.bak-v123amse")
    e = json.loads(ep.read_text(encoding="utf-8"))
    for s in WRONG:
        rec = e["guides"].get(s)
        if rec is not None:
            print(f"  guide_extra hub {s}: {rec.get('hub')} → None")
            rec["hub"] = None
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 검증
    still = [s for s in kept if s in WRONG]
    print("잔존 오연결:", still)
    return 1 if still else 0


if __name__ == "__main__":
    raise SystemExit(main())
