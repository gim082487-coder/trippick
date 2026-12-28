#!/usr/bin/env python3
"""v129: link_boost.json 확장 — 신규 5편 소스 추가 + 각 편 유입 소스 4개 이상(카드당 4개 이하·중복 0)."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

CQ = "china-chongqing-3n4d-guide"
TS = "australia-tasmania-hobart-cradle-4n5d-guide"
PL = "palau-koror-rock-islands-4n5d-guide"
NM = "namibia-windhoek-sossusvlei-etosha-6n8d-guide"
MN = "montenegro-kotor-budva-durmitor-4n5d-guide"
NEW = (CQ, TS, PL, NM, MN)

NEW_SRC = {
    # 신규 5편 자체가 소스
    CQ: ["china-yunnan-lijiang-dali-4n5d-guide", "chengdu-3n4d-course-guide",
         "china-hainan-sanya-4n5d-guide", "china-visa-free-alipay-wechat-pay-guide"],
    TS: ["sydney-4n5d-course", "melbourne-sydney-6n7d-guide",
         "australia-perth-fremantle-rottnest-4n5d-guide", "newzealand-south-island-queenstown-milford"],
    PL: ["guam-4n5d-course", "saipan-3n4d-course-budget",
         "bora-bora-tahiti-5n7d-guide", "maldives-resort-transfer-budget"],
    NM: ["kenya-masai-mara-safari-6n8d-guide", "tanzania-serengeti-ngorongoro-6n8d-guide",
         "cape-town-south-africa-5n7d-table-mountain-guide", "morocco-marrakech-fes-sahara-6n8d-guide"],
    MN: ["dubrovnik-split-plitvice-croatia-course", "slovenia-ljubljana-bled-postojna-2n3d-guide",
         "albania-tirana-berat-saranda-ksamil-4n5d-guide", "greece-athens-delphi-meteora-6n7d-guide"],
    # 기존 소스 빈 자리 — 충칭 4, 태즈메이니아 4, 팔라우 4, 나미비아 4, 몬테네그로 5
    "guilin-yangshuo-longji-3n4d-guide": [CQ],
    "zhangjiajie-special-terms": [CQ],
    "hongkong-macau-3n4d-course": [CQ],
    "macau-1n2d-ferry-bus-guide": [CQ],
    "cairns-great-barrier-reef-kuranda-3n4d-guide": [TS, PL],
    "international-driving-permit-guide": [TS, NM],
    "working-holiday-visa-countries-application-guide": [TS, NM],
    "lcc-baggage-fee-saving-tips-guide": [TS, NM],
    "krabi-3n4d-guide": [PL],
    "phuket-3n4d-budget": [PL],
    "koh-samui-ang-thong-3n4d-guide": [PL],
    "hotel-loyalty-points-free-night-guide": [NM, MN],
    # 유럽 신규 소스 — 몬테네그로 연결
    "edinburgh-scotland-highlands-3n4d-guide": [MN, "dubrovnik-split-plitvice-croatia-course"],
    "ireland-dublin-cliffs-of-moher-3n4d-guide": [MN, "slovenia-ljubljana-bled-postojna-2n3d-guide"],
    "nice-monaco-eze-cotedazur-3n4d-guide": [MN, "greece-athens-delphi-meteora-6n7d-guide"],
    "tromso-aurora-norway-3n4d-guide": [MN, "albania-tirana-berat-saranda-ksamil-4n5d-guide"],
}


def main() -> int:
    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v129pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v129pre")
    d = json.loads(p.read_text(encoding="utf-8"))
    pages = d["pages"]
    guides = {g["slug"] for g in json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]}
    hubs = {h["slug"] for h in json.loads((DATA / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    known = guides | hubs

    added = 0
    for src, targets in NEW_SRC.items():
        if src not in known:
            raise SystemExit("없는 소스: " + src)
        if src in pages:
            for t in targets:
                if t not in pages[src] and len(pages[src]) < 4:
                    pages[src].append(t)
            continue
        pages[src] = list(dict.fromkeys(targets))[:4]
        added += 1
    bad_t = [t for ts in pages.values() for t in ts if t not in known]
    over = [s for s, ts in pages.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
    if bad_t:
        raise SystemExit(f"! 없는 타깃: {sorted(set(bad_t))[:10]}")
    if over:
        raise SystemExit(f"! 카드 초과·중복: {over[:10]}")
    d["basis"] = (d.get("basis") or "") + " · 2026-12-28 v129 신규 5편(충칭·태즈메이니아·팔라우·나미비아·몬테네그로) 소스 추가"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    inc = {s: sum(1 for ts in pages.values() if s in ts) for s in NEW}
    print(f"link_boost 소스 {len(pages)}개 (+{added}) · 신규 유입 {inc}")
    for s in NEW:
        if inc[s] < 4:
            raise SystemExit("유입 4개 미만: " + s)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
