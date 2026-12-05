#!/usr/bin/env python3
"""v94 — 가이드 350편 ↔ 도시 허브 연결 정리 + 교토(/kyoto) 허브 신설.

    python3 tools/v94_hub_links.py

하는 일
 1. 도시 매핑 단일화: guides.json `toolHub` > guide_extra.json `hub` > 아래 INFER.
    (교토 글은 오사카 허브에 묶여 있던 것을 교토로 옮긴다)
 2. 두 파일의 값을 같은 값으로 맞춘다(요약 박스 링크·도구 바·사이트맵 lastmod가 같은 도시를 가리키게).
 3. city_hubs.json 의 각 허브 `guides` 목록에 그 도시 가이드를 빠짐없이 넣는다(기존 순서 유지, 새 글은 최신순으로 뒤에).
 4. `kyoto` 허브를 신설한다(투어는 `tourIds` 로 기존 교토 버스투어 2건을 붙인다).
 5. stays.json 교토 지역 `hub` 값을 채운다.

백업: data/*.json.bak-v94
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# 두 출처가 비어 있는데 도시가 분명한 글만 손으로 적는다.
# (각 허브 `guides` 목록에 예전부터 그 도시 글로 들어 있던 코스·패키지 글)
INFER = {
    "kyoto-uji-byodoin-matcha-halfday-guide": "kyoto",
    "taiwan-taichung-sunmoonlake-2n3d-guide": "taipei",
    "italy-florence-uffizi-duomo-ticket-guide": "rome",
    "danang-hoian-3n5d": "danang",
    "taipei-3n4d-course-budget": "taipei",
    "busan-yacht": "busan",
    "gangwon-ski": "gangneung",
    "gangwon-bustour": "gangneung",
    "ulleung-2n3d": "gangneung",
    "nhatrang-dalat-tour-vs-free": "nhatrang",
    "guam-resorts": "guam",
    "singapore-3n4d-course-budget": "singapore",
    "italy-rome-florence-venice": "rome",
    "italy-9d-packages": "rome",
    "spain-barcelona-madrid": "barcelona",
    "spain-portugal-9-vs-11": "barcelona",
    "bali-ubud-seminyak-3n4d-course": "bali",
    "shanghai-2n3d-3n4d-course": "shanghai",
    "sapporo-hokkaido-3n4d-winter": "sapporo",
    "sapporo-biei-winter": "sapporo",
    "sapporo-winter": "sapporo",
    "nagoya-3n4d-course-budget": "nagoya",
    "phu-quoc-3n4d-4n5d-course": "phuquoc",
    "cebu-3n4d-course": "cebu",
    "bohol-3n4d-course": "cebu",
    "new-york-4n5d-course-budget": "newyork",
    "sydney-4n5d-course": "sydney",
    "saipan-3n4d-course-budget": "saipan",
    "guam-vs-saipan-comparison": "guam",
    "jeonju-hanok-food-2d": None,
    "tongyeong-geoje-2d": None,
}

KYOTO_TOURS = ["os_g", "osaka_kyoto_nara_small"]

KYOTO_HUB = {
    "slug": "kyoto",
    "name": "교토",
    "nav": "교토",
    "cityIds": ["kyoto"],
    "country": "jp",
    "flag": "jp",
    "kicker": "KYOTO",
    "seoTitle": "교토 여행 코스·버스·맛집·숙소 총정리 (2026년 12월) | 트립픽",
    "metaDesc": "교토 지하철·버스 1일권 1,100엔(버스 5회면 본전), 청수사·금각사 500엔, 료안지 600엔, 교토 버스투어 2인 160,900원 vs 자유일정 91,300원, 교토 숙소 4곳 158,982원부터, 관련 가이드 8편을 한 페이지에. 2026년 12월 확인 기준.",
    "keywords": "교토 여행, 교토 2박3일, 교토 버스 1일권, 교토 시내버스 230엔, 청수사 입장료, 금각사 입장료, 료안지, 후시미이나리, 아라시야마, 교토 버스투어, 교토 숙소, 간사이공항 교토 이동",
    "h1": "교토 여행, <em>버스·사찰 입장료·숙소</em>를 한 페이지에",
    "intro": "교토는 버스 전용 1일권이 폐지돼 지하철·버스 1일권 1,100엔만 남았습니다. 시내버스 한 번 230엔이라 다섯 번 타면 본전이고, 하루 세 곳 이하로 도는 날은 그냥 IC카드가 쌉니다. 청수사·금각사는 각 500엔, 료안지는 600엔, 니조성 세트는 1,300엔이고, 간사이공항에서 교토역까지는 하루카 2,700엔입니다. 하루 네 곳을 도는 날은 버스투어 2인 160,900원, 세 곳 이하면 자유일정 91,300원으로 갈립니다. 숙소는 교토역 앞 231,957원부터 기온 158,982원까지 네 곳을 평점·리뷰로 골랐습니다.",
    "restaurants": None,
    "giftCountry": "jp",
    "hotels": ["kyoto"],
    "flight": "오사카",
    "image": "images/v92/kyoto-kinkakuji-ryoanji-nijo-course-guide.jpg",
    "imageAlt": "연못에 비친 교토 금각사 금빛 누각",
    "imageW": 1200,
    "imageH": 800,
    "tourIds": KYOTO_TOURS,
    "guides": [],
    "tips": [
        {"k": "시내버스", "v": "1회 230엔 · 1일권 1,100엔(5회부터 본전)"},
        {"k": "지하철", "v": "1회 220엔 · 1일권 800엔"},
        {"k": "공항→교토역", "v": "하루카 2,700엔 · JR 특급 약 75분"},
        {"k": "사찰 입장", "v": "청수사·금각사 500엔 · 료안지 600엔"},
        {"k": "12월 일몰", "v": "16:45 · 사찰 마감 17:00 전"},
    ],
    # 아래는 기존 허브와 같은 키를 맞추기 위한 값
    "updated": "2026-12-05",
    "imageCredit": "사진: Pexels",
}


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def save(name: str, obj):
    bak = DATA / f"{name}.bak-v94"
    if not bak.exists():
        shutil.copy2(DATA / name, bak)
    (DATA / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> None:
    guides_doc = load("guides.json")
    guides = guides_doc["guides"]
    extra_doc = load("guide_extra.json")
    extra = extra_doc["guides"]
    hubs_doc = load("city_hubs.json")
    hubs = hubs_doc["cities"]
    by_slug = {h["slug"]: h for h in hubs}

    mapping: dict[str, str | None] = {}
    for g in guides:
        s = g["slug"]
        th = g.get("toolHub")
        eh = (extra.get(s) or {}).get("hub")
        if s.startswith("kyoto-"):
            hub = "kyoto"
        elif th:
            hub = th
        elif eh:
            hub = eh
        elif s in INFER:
            hub = INFER[s]
        else:
            hub = None
        if hub and hub not in by_slug and hub != "kyoto":
            raise SystemExit(f"unknown hub {hub!r} for {s}")
        mapping[s] = hub

    # 2) 두 데이터의 값을 맞춘다
    for g in guides:
        g["toolHub"] = mapping[g["slug"]]
    for s, hub in mapping.items():
        if s in extra:
            extra[s]["hub"] = hub

    # 4) 교토 허브 신설(오사카 바로 뒤)
    if "kyoto" not in by_slug:
        hub = dict(KYOTO_HUB)
        idx = next((i for i, h in enumerate(hubs) if h["slug"] == "osaka"), -1) + 1
        hubs.insert(idx, hub)
        by_slug["kyoto"] = hub

    # 3) 허브 guides 목록 채우기
    ordered = sorted(guides, key=lambda g: g.get("updated") or "", reverse=True)
    for h in hubs:
        cur = list(h.get("guides") or [])
        seen = set(cur)
        add = [g["slug"] for g in ordered if mapping[g["slug"]] == h["slug"] and g["slug"] not in seen]
        h["guides"] = cur + add

    save("guides.json", guides_doc)
    save("guide_extra.json", extra_doc)
    save("city_hubs.json", hubs_doc)

    stays = load("stays.json")
    for r in stays.get("regions", []):
        if r["id"] == "kyoto":
            r["hub"] = "kyoto"
            if not any(x.get("slug") == "kyoto-2n3d-course-budget" for x in r.get("guides") or []):
                r.setdefault("guides", []).append({"slug": "kyoto-2n3d-course-budget", "label": "교토 2박3일"})
    save("stays.json", stays)

    print("[v94] 매핑 결과")
    from collections import Counter
    c = Counter(mapping.values())
    print("  허브 없음(목적지 무관):", c.pop(None, 0))
    for h in hubs:
        n = c.get(h["slug"], 0)
        print(f"  {h['slug']:10s} {n:3d}편 · 허브 목록 {len(h['guides'])}편")
    missing = [s for s, hub in mapping.items() if hub and s not in by_slug[hub]["guides"]]
    print("  연결 누락:", len(missing))


if __name__ == "__main__":
    main()
