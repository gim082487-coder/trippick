#!/usr/bin/env python3
"""v118: data/link_boost.json 갱신 — 신규 5편과 기존 미색인 글을 색인된 인기 페이지 사이드 카드에서 잇는다.

    python3 tools/v118_link_boost.py

- 기존 39개 색인 페이지의 '이 주제 더 보기' 목록을 유지한 채, 주제가 맞는 목록에 신규 5편을 앞에 더한다.
- 색인된 europe-ees-etias-guide 는 새 소스로 추가한다(입국서류·무비자 → 입국신고서·항저우).
- 목록은 최대 4개(렌더 한도)로 자르고, hongkong-macau 목록의 중복(hongkong-octopus-ael-guide)을 제거한다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

YOK = "yokohama-1n2d-minatomirai-daytrip-guide"
TSU = "tsushima-1n2d-ferry-hitakatsu-izuhara-guide"
ARR = "southeast-asia-arrival-card-tdac-etravel-mdac-sgac-guide"
ORL = "orlando-5n7d-disney-universal-epic-guide"
HZH = "hangzhou-2n3d-westlake-highspeed-rail-guide"

# 소스(색인된 페이지) → 앞에 더할 신규 슬러그들
ADD = {
    "tokyo-subway-ticket": [YOK],
    "airport-arrival-city-transfer-guide": [YOK],
    "busan-haeundae-gwangalli-2d": [TSU],
    "busan-yacht": [TSU],
    "visa-free-stay-duration-guide": [ARR, TSU],
    "taipei-3n4d-course-budget": [ARR],
    "taipei-food-route": [ARR],
    "taipei-yehliu": [ARR],
    "hongkong-macau-3n4d-course": [ARR],
    "us-east-canada-10d": [ORL],
    "hawaii-hyatt-vs-sheraton": [ORL],
    "guam-resorts": [ORL],
    "travel-insurance-guide": [ORL],
    "currency-payment-fees": [HZH],
    "incheon-airport-fast-track-t1-t2-guide": [HZH],
    "incheon-airport-smartpass-lounge": [HZH],
}
# 새 소스 (색인된 73개 중 기존 소스에 없던 가이드)
NEW_SOURCE = {
    "europe-ees-etias-guide": [ARR, HZH],
}


def main() -> int:
    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v118pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v118pre")
    d = json.loads(p.read_text(encoding="utf-8"))
    pages = d["pages"]
    added = 0
    for src, slugs in ADD.items():
        if src not in pages:
            print("  ! 없는 소스:", src)
            continue
        cur = [x for x in pages[src]]
        # 중복 제거 + 새 슬러그를 앞에
        out = []
        for s in slugs + cur:
            if s not in out:
                out.append(s)
        pages[src] = out[:4]
        added += len(slugs)
    for src, slugs in NEW_SOURCE.items():
        if src in pages:
            continue
        pages[src] = list(slugs)[:4]
        added += len(slugs)
    d["note"] = (
        "v118: GSC '크롤링됨 - 현재 색인이 생성되지 않음'(2026-12-14 기준 66건) 중 색인된 페이지에서 오는 링크가 적은 "
        "가이드와 v118 신규 5편(요코하마·대마도·동남아 입국신고서·올랜도·항저우)을, 색인된 40개 페이지의 "
        "'이 주제 더 보기' 카드에서 이어 주는 내부 링크 목록. 키는 색인된 페이지의 슬러그, 값은 끌어올릴 글 슬러그"
        "(최대 4개 표시). 출처: Search Console 페이지 보고서(2026-12-14) + 2026-12-18 새벽 site:trippick.pages.dev 116건 "
        "확인(뮌헨 가이드 공개 몇 시간 만에 색인) + deploy_site 링크 그래프 계산(2026-12-18)."
    )
    d["basis"] = (
        "2026-12-18 갱신: 기존 39개 소스 유지 + 색인된 europe-ees-etias-guide 소스 추가(총 40개). "
        "신규 5편은 각각 2개 이상의 색인 페이지에서 카드로 연결되고, 기존 미색인 32개 대상도 모두 유지."
    )
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    targets = {}
    for src, ts in pages.items():
        for t in ts:
            targets.setdefault(t, []).append(src)
    print(f"소스 {len(pages)}개 · 대상 {len(targets)}개 · 신규 연결 {added}건")
    for s in (YOK, TSU, ARR, ORL, HZH):
        print(f"  · {s} ← {len(targets.get(s, []))}개: {targets.get(s, [])}")
    over = [s for s, ts in pages.items() if len(ts) > 4]
    if over:
        print("  ! 4개 초과:", over)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
