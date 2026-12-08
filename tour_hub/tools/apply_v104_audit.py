#!/usr/bin/env python3
"""v104 기존 가이드 제휴·전환 감사 — related 가 6편 미만인 8편을 보강하고 상호 연결한다.

    python3 tools/apply_v104_audit.py

감사 결과(2026-12-08): 409편 전부 인라인 제휴 6건 이상, related 4편 이하 4편·5편 4편.
아래 8편에 주제가 인접한 글을 더해 related 6편 이상으로 올리고, 더한 글 쪽에도 역링크를 넣는다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

ADD = {
    "busan-yacht": ["busan-haeundae-gwangalli-2d", "busan-incheon-departure-cruise-guide"],
    "gyeongju-hwangridangil-2d": ["busan-haeundae-gwangalli-2d", "seoul-yeouido-hannam-seongsu-2n3d-course"],
    "vietnam-golf-54-vs-36": ["danang-hoian-3n5d", "nhatrang-3n4d-food-resort"],
    "zhangjiajie-special-terms": ["china-visa-free-alipay-wechat-pay-guide", "beijing-3n4d-course", "chengdu-3n4d-course-guide"],
    "shirakawago-winter-lightup-2027-guide": ["kanazawa-shirakawago-toyama-alpine-course", "nagoya-ghibli-shirakawago-takayama-course"],
    "gangwon-bustour": ["gangwon-ski", "gangwon-gangneung-winter-sea-2d"],
    "ulleung-2n3d": ["gyeongju-hwangridangil-2d", "busan-haeundae-gwangalli-2d"],
    "yeosu-night-sea-2d": ["tongyeong-geoje-2d", "sokcho-yangyang-2d"],
}


def main() -> int:
    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v104audit").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v104audit")
    g = json.loads(gp.read_text(encoding="utf-8"))
    by = {x["slug"]: x for x in g["guides"]}
    for slug, adds in ADD.items():
        src = by.get(slug)
        if not src:
            print("  ! 없는 가이드:", slug)
            continue
        rel = src.setdefault("related", [])
        for a in adds:
            if a not in by[a]["related"]:
                by[a].setdefault("related", []).insert(0, slug)
            if a not in rel:
                rel.append(a)
    for x in g["guides"]:
        x["related"] = list(dict.fromkeys(x.get("related") or []))
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for slug in ADD:
        src = by[slug]
        back = [r for r in src["related"] if slug in (by[r].get("related") or [])]
        print(f"  · {slug} related {len(src['related'])} · 양방향 {len(back)}")
    thin = sorted(g["guides"], key=lambda x: len(x.get("related") or []))[:5]
    print("related 최소:", [(x["slug"], len(x["related"])) for x in thin])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
