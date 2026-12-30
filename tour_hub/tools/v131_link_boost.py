#!/usr/bin/env python3
"""v131: link_boost.json 확장(271 → 283소스) — 신규 5편 소스 추가 + 각 편 유입 4개 이상(카드당 4개 이하·중복 0).

    python3 tools/v131_link_boost.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

PA = "panama-panama-city-san-blas-5n7d-guide"
GT = "guatemala-antigua-atitlan-tikal-5n7d-guide"
BA = "bosnia-sarajevo-mostar-3n4d-guide"
RO = "romania-bucharest-brasov-bran-4n5d-guide"
KG = "kyrgyzstan-bishkek-issyk-kul-karakol-5n7d-guide"
NEW = (PA, GT, BA, RO, KG)

NEW_SRC = {
    PA: [GT, "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
         "colombia-bogota-cartagena-5n7d-guide",
         "dominican-republic-punta-cana-santo-domingo-5n7d-guide"],
    GT: [PA, "costa-rica-san-jose-arenal-monteverde-6n8d-guide",
         "mexico-city-4n5d-teotihuacan-cdmx-guide", "peru-lima-cusco-machu-picchu-5n7d-guide"],
    BA: ["serbia-belgrade-novi-sad-3n4d-guide", "montenegro-kotor-budva-durmitor-4n5d-guide",
         "dubrovnik-split-plitvice-croatia-course", "budapest-3n4d-course-nightview-guide"],
    RO: ["budapest-3n4d-course-nightview-guide", "prague-3n4d-course-budget-guide",
         "vienna-3n4d-course-budget-guide", "poland-krakow-warsaw-auschwitz-3n4d-guide"],
    KG: ["almaty-kazakhstan-3n4d-guide", "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide",
         "georgia-tbilisi-kazbegi-4n5d-guide", "mongolia-ulaanbaatar-terelj-gobi-4n5d-course"],
}

# 아직 link_boost 소스가 아니던 기존 가이드를 새 소스로 추가 (+7)
NEW_EXISTING_SRC = {
    "mongolia-ulaanbaatar-terelj-gobi-4n5d-course": [
        KG, "almaty-kazakhstan-3n4d-guide",
        "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide", "georgia-tbilisi-kazbegi-4n5d-guide"],
    "armenia-yerevan-3n4d-guide": [
        KG, "georgia-tbilisi-kazbegi-4n5d-guide",
        "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide", "azerbaijan-baku-3n4d-guide"],
    "azerbaijan-baku-3n4d-guide": [
        KG, "armenia-yerevan-3n4d-guide",
        "georgia-tbilisi-kazbegi-4n5d-guide", "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide"],
    "bhutan-6n7d-paro-thimphu-punakha-guide": [
        KG, "nepal-6n8d-kathmandu-pokhara-annapurna-guide",
        "uzbekistan-tashkent-samarkand-bukhara-5n6d-guide", "mongolia-ulaanbaatar-terelj-gobi-4n5d-course"],
    "baltic-riga-vilnius-tallinn-4n5d-guide": [
        RO, BA, "poland-krakow-warsaw-auschwitz-3n4d-guide", "belgium-brussels-bruges-ghent-2n3d-guide"],
    "mauritius-port-louis-le-morne-5n7d-guide": [
        PA, GT, "seychelles-mahe-praslin-ladigue-5n7d-guide", "maldives-resort-transfer-budget"],
    "belgium-brussels-bruges-ghent-2n3d-guide": [
        BA, RO, "baltic-riga-vilnius-tallinn-4n5d-guide", "prague-3n4d-course-budget-guide"],
}

# 기존 소스의 빈 자리(4−기존)에 신규 편 연결
APPEND_SRC = {
    "edinburgh-scotland-highlands-3n4d-guide": [BA],
    "ireland-dublin-cliffs-of-moher-3n4d-guide": [BA],
    "nice-monaco-eze-cotedazur-3n4d-guide": [RO],
    "tromso-aurora-norway-3n4d-guide": [RO],
}

# 기존 소스의 카드 1장을 신규 편으로 교체(미주 연결) — v128~v130 신규 편 유입은 건드리지 않음
SWAP_SRC = {
    "costa-rica-san-jose-arenal-monteverde-6n8d-guide": ("travel-insurance-guide", PA),
    "colombia-bogota-cartagena-5n7d-guide": ("cancun-all-inclusive-isla-mujeres-5n7d-guide", PA),
    "mexico-city-4n5d-teotihuacan-cdmx-guide": ("cancun-all-inclusive-isla-mujeres-5n7d-guide", GT),
    "peru-lima-cusco-machu-picchu-5n7d-guide": ("sri-lanka-5n7d-colombo-kandy-ella-galle-guide", GT),
}


def main() -> int:
    p = DATA / "link_boost.json"
    if not (DATA / "link_boost.json.bak-v131pre").exists():
        shutil.copy2(p, DATA / "link_boost.json.bak-v131pre")
    d = json.loads(p.read_text(encoding="utf-8"))
    pages = d["pages"]
    guides = {g["slug"] for g in json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]}
    hubs = {h["slug"] for h in json.loads((DATA / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    known = guides | hubs

    added = appended = swapped = 0
    for src, targets in NEW_SRC.items():
        if src not in known:
            raise SystemExit("없는 소스: " + src)
        if src in pages:
            raise SystemExit("이미 소스: " + src)
        pages[src] = list(dict.fromkeys(targets))[:4]
        added += 1
    for src, targets in NEW_EXISTING_SRC.items():
        if src not in known:
            raise SystemExit("없는 소스: " + src)
        if src in pages:
            raise SystemExit("이미 소스: " + src)
        pages[src] = list(dict.fromkeys(targets))[:4]
        added += 1
    for src, targets in APPEND_SRC.items():
        if src not in pages:
            raise SystemExit("추가 대상 소스가 없음: " + src)
        for t in targets:
            if t in pages[src]:
                continue
            if len(pages[src]) >= 4:
                raise SystemExit("빈 자리 없음: " + src)
            pages[src].append(t)
            appended += 1
    for src, (old, new) in SWAP_SRC.items():
        if src not in pages:
            raise SystemExit("교체 대상 소스가 없음: " + src)
        if old not in pages[src]:
            raise SystemExit(f"교체할 기존 타깃이 없음: {src} -> {old}")
        if new in pages[src]:
            continue
        pages[src][pages[src].index(old)] = new
        swapped += 1

    bad_t = [t for ts in pages.values() for t in ts if t not in known]
    over = [s for s, ts in pages.items() if len(ts) > 4 or len(set(ts)) != len(ts)]
    if bad_t:
        raise SystemExit(f"! 없는 타깃: {sorted(set(bad_t))[:10]}")
    if over:
        raise SystemExit(f"! 카드 초과·중복: {over[:10]}")
    d["basis"] = (d.get("basis") or "") + " · 2026-12-30 v131 신규 5편(파나마·과테말라·보스니아·루마니아·키르기스스탄) 소스 추가"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    inc = {s: sum(1 for ts in pages.values() if s in ts) for s in NEW}
    print(f"link_boost 소스 {len(pages)}개 (+{added} 신규, {appended} 추가 연결, {swapped} 교체) · 카드 {sum(len(v) for v in pages.values())}건")
    print("신규 유입:", inc)
    for s in NEW:
        if inc[s] < 4:
            raise SystemExit("유입 4개 미만: " + s)
    v130 = ["china-jiuzhaigou-huanglong-4n5d-guide", "france-provence-avignon-arles-aix-marseille-4n5d-guide",
            "cambodia-phnom-penh-kampot-kep-3n4d-guide", "australia-uluru-red-centre-4n5d-guide",
            "serbia-belgrade-novi-sad-3n4d-guide"]
    print("v130 유입 유지:", {s: sum(1 for ts in pages.values() if s in ts) for s in v130})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
