#!/usr/bin/env python3
"""v122: /prague 도시 허브 신설(35→36곳) + 체코 국기·HUB_ORDER 등록 + stays.json 허브 연결.

    python3 tools/apply_v122_prague_hub.py

프라하 허브 데이터(모든 숫자는 기존 프라하 가이드·공개 요금에서 확인):
  · 프라하성 주 회랑 450 CZK(2일 유효) · 천문시계탑 350 CZK · 교통권 24시간 150 CZK
  · 공항 59번 트롤리버스 + 90분권 50 CZK · AE 200 CZK · 숙박세 1인 1박 50 CZK
  · 1 CZK = 58.55원 (2026-12-21 고시)
  · 투어 5개(tours.json city=prague) · 찐숙소 4곳(stays.json region=prague) · 관련 가이드 10편
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

HUB = {
    "slug": "prague",
    "name": "프라하",
    "nav": "프라하",
    "cityIds": ["prague"],
    "country": "cz",
    "flag": "cz",
    "kicker": "PRAGUE",
    "seoTitle": "프라하 여행 3박4일 코스·숙소 (2026) — 성 450 CZK·교통권 | 트립픽",
    "metaDesc": (
        "프라하 여행 3박4일 코스·숙소 총정리. 프라하성 주 회랑 450 CZK, 천문시계탑 350 CZK, "
        "24시간 교통권 150 CZK, 공항 59번 버스 50 CZK, 투어·패키지 5개, 찐숙소 4곳, 관련 가이드 10편. "
        "1 CZK = 58.55원(2026년 12월 확인)."
    ),
    "keywords": (
        "프라하 여행, 프라하 3박4일, 프라하 숙소, 프라하성 입장료, 프라하 천문시계탑, 프라하 교통권, "
        "프라하 공항 버스, 프라하 환율, 프라하 크리스마스 마켓, 체코 여행, 체스키 크룸로프 투어"
    ),
    "h1": "프라하 여행, <em>성·교통권·숙소</em>를 한 페이지에",
    "intro": (
        "프라하는 구시가·바츨라프 광장, 말라스트라나(프라하 성 아래), 홀레쇼비체가 서로 다른 권역이라 "
        "숙소 위치가 하루 동선을 정합니다. 프라하성 주 회랑은 450 CZK(2일 유효·A·B 코스 폐지), "
        "구시가지 천문시계탑은 350 CZK, 24시간 교통권은 150 CZK(앱 140)이고 1 CZK = 58.55원(2026-12-21 고시)입니다. "
        "공항에서는 59번 트롤리버스로 30~40분, 90분권 50 CZK(앱 46)로 시내에 들어옵니다. "
        "아래에서 요금, 3박4일 동선, 숙소, 투어를 같은 기준으로 확인하세요."
    ),
    "hotels": [],
    "flight": "프라하",
    "tripcomCity": "prague",
    "image": "images/v108/prague-3n4d-course-budget-guide.jpg",
    "imageAlt": "카를교에서 바라본 프라하성",
    "imageCredit": "사진: Godot13 / Wikimedia Commons, CC BY-SA 4.0",
    "ogImage": "images/og/v108-prague-og.jpg",
    "stayCards": True,
    "giftCountry": "eu",
    "foodFallback": (
        "프라하 맛집은 영업 여부와 메뉴 가격을 확인한 뒤 싣습니다. "
        "그전까지 식비와 하루 동선은 아래 3박4일 가이드에 숫자로 계산해 두었습니다."
    ),
    "tips": [
        {"k": "무비자·EES", "v": "쉥겐 180일 중 90일 · EES 2026-04-10 시행(첫 입국 지문·얼굴 등록)"},
        {"k": "환율", "v": "1 CZK = 58.55원 (2026-12-21 고시) · 카드 대부분 가능 · 소액 현금"},
        {"k": "공항 → 시내", "v": "59번 트롤리버스 + 지하철 A선 30~40분 · 90분권 50 CZK(앱 46) · AE 200 CZK"},
        {"k": "시내 교통권", "v": "30분 39 CZK · 90분 50 CZK · 24시간 150 CZK(앱 140) · 72시간 350 CZK(앱 340)"},
        {"k": "프라하성", "v": "주 회랑 450 CZK · 2일 유효 · A·B 코스 폐지"},
        {"k": "천문시계탑", "v": "350 CZK · 리프트 +100 CZK · 얼리버드 175 CZK"},
        {"k": "숙박세", "v": "1인 1박 50 CZK · 호텔에 별도"},
        {"k": "12월", "v": "일몰 16:00 무렵 · 크리스마스 마켓 기간 · 방한 준비"},
    ],
    "guides": [
        "prague-3n4d-course-budget-guide",
        "eastern-europe-prague-vienna-budapest",
        "vienna-3n4d-course-budget-guide",
        "budapest-3n4d-course-nightview-guide",
        "europe-christmas-market-winter-course",
        "europe-ees-etias-guide",
        "europe-train-eurail-vs-point",
        "europe-pickpocket-tax-refund-guide",
        "europe-shopping-tax-refund",
        "travel-insurance-guide",
    ],
    "updated": "2026-12-21",
}

CZ_SYMBOL = (
    '  <symbol id="f-cz" viewBox="0 0 20 14">'
    '<rect x=".6" y=".6" width="18.8" height="12.8" rx="2" fill="#fff"/>'
    '<path d="M.6 7h18.8v4.4a2 2 0 0 1-2 2H2.6a2 2 0 0 1-2-2V7Z" fill="#D7141A"/>'
    '<path d="M.6 2.2 9.4 7 .6 11.8V2.2Z" fill="#11457E"/>'
    '<rect x=".6" y=".6" width="18.8" height="12.8" rx="2" fill="none" stroke="#c8d4e3"/>'
    '</symbol>\n'
)


def main() -> int:
    hp = DATA / "city_hubs.json"
    if not (DATA / "city_hubs.json.bak-v122pre").exists():
        shutil.copy2(hp, DATA / "city_hubs.json.bak-v122pre")
    h = json.loads(hp.read_text(encoding="utf-8"))
    slugs = [c["slug"] for c in h["cities"]]
    if "prague" not in slugs:
        h["cities"].append(HUB)
    else:
        for i, c in enumerate(h["cities"]):
            if c["slug"] == "prague":
                h["cities"][i] = HUB
    n = len(h["cities"])
    h["updated"] = "2026-12-21"
    h["indexTitle"] = f"도시별 여행 페이지 {n}곳 — 투어·맛집·선물·숙소 한 번에 | 트립픽"
    h["indexDesc"] = (
        f"오사카·교토·도쿄·후쿠오카·삿포로·오키나와·나고야·다낭·푸꾸옥·방콕·타이베이·싱가포르·홍콩·괌·파리·런던·로마·프라하·뉴욕·시드니 {n}곳. "
        "도시마다 판매 중인 투어·패키지, 검증한 맛집, 선물 가격, 숙소·항공권, 관련 가이드를 한 페이지에."
    )
    if "프라하" not in h.get("indexIntro", ""):
        h["indexIntro"] = h["indexIntro"].replace(
            "해외 27곳과 국내 6곳", "해외 28곳(프라하 포함)과 국내 6곳")
    hp.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"city_hubs {n}곳 · metaDesc {len(HUB['metaDesc'])}자 · seoTitle {len(HUB['seoTitle'])}자")

    sp = DATA / "stays.json"
    if not (DATA / "stays.json.bak-v122pre").exists():
        shutil.copy2(sp, DATA / "stays.json.bak-v122pre")
    s = json.loads(sp.read_text(encoding="utf-8"))
    for r in s["regions"]:
        if r["id"] == "prague" and not r.get("hub"):
            r["hub"] = "prague"
    sp.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    bp = ROOT / "build_pages.py"
    src = bp.read_text(encoding="utf-8")
    if '"prague"' not in src.split("HUB_ORDER = [")[1].split("]")[0]:
        old = '"switzerland", "amsterdam",'
        assert src.count(old) == 1
        src = src.replace(old, '"switzerland", "amsterdam", "prague",')
        bp.write_text(src, encoding="utf-8")
    print("HUB_ORDER:", "prague" in bp.read_text(encoding="utf-8").split("HUB_ORDER = [")[1].split("]")[0])

    bpy = ROOT / "build.py"
    src = bpy.read_text(encoding="utf-8")
    if '"cz": "f-cz"' not in src:
        old = '"ch": "f-ch", "nl": "f-nl"})'
        assert src.count(old) == 1, src.count(old)
        src = src.replace(old, '"ch": "f-ch", "nl": "f-nl", "cz": "f-cz"})')
        bpy.write_text(src, encoding="utf-8")
    print("FLAG cz:", '"cz": "f-cz"' in bpy.read_text(encoding="utf-8"))

    tp = ROOT / "template.html"
    src = tp.read_text(encoding="utf-8")
    if 'id="f-cz"' not in src:
        m = re.search(r'^.*<symbol id="f-eu".*$', src, re.M)
        assert m, "f-eu symbol not found"
        src = src[:m.end() + 1] + CZ_SYMBOL + src[m.end() + 1:]
        tp.write_text(src, encoding="utf-8")
    print("template f-cz:", 'id="f-cz"' in tp.read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
