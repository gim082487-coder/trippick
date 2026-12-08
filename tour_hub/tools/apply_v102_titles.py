#!/usr/bin/env python3
"""v102: 기존 가이드 중 제목이 짧거나 모호한 편을 검색 CTR이 나오는 형태로 다듬는다.

    python3 tools/apply_v102_titles.py

· 본문에 이미 검증돼 있는 숫자만 제목에 올린다(새 수치를 만들지 않는다).
· 슬러그·URL·본문·navTitle 은 그대로 둔다(seoTitle 만 바꾼다).
· 한글로 읽어야 하는 자리에 남아 있던 일본어 표기(초詣·湯屋)를 바로잡는다.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GP = ROOT / "data" / "guides.json"

NEW = {
    "sapporo-otaru-biei-summer-course":
        "삿포로·오타루·비에이 여름가을 3박4일 — 버스투어 53,625원~ | 트립픽",
    "tokyo-kamakura-enoshima-daytrip":
        "도쿄 근교 가마쿠라·에노시마 당일치기 — 오다큐 패스 1,640엔 | 트립픽",
    "munich-neuschwanstein-salzburg-course":
        "뮌헨·노이슈반슈타인·잘츠부르크 3박4일 — 바이에른 티켓 44유로 | 트립픽",
    "international-driving-permit-guide":
        "국제운전면허증 9,000원·유효기간 1년 — 발급·영문면허 총정리 | 트립픽",
    "bali-nusa-penida-east-west-tour-guide":
        "발리 누사페니다 동부·서부 투어 — 보트 20만 루피아·12시간 | 트립픽",
    "taiwan-lucky-land-5000-ntd-guide":
        "대만 여행지원금 5,000+3,000대만달러 신청·사용처 (2026) | 트립픽",
    "goldcoast-brisbane-4n5d-course":
        "골드코스트·브리즈번 4박5일 — 교통 50센트·무비월드 129달러 | 트립픽",
    "takamatsu-naoshima-art-island-course":
        "다카마쓰·나오시마 2박3일 — 페리 680엔·지추 미술관 | 트립픽",
    "japan-shinkansen-smart-ex-luggage-guide":
        "신칸센 스마트EX — 특대 수하물 1,000엔·좌석 14,520엔 | 트립픽",
    "fukuoka-mojiko-shimonoseki-daytrip":
        "후쿠오카 근교 모지코·시모노세키 — 연락선 400엔 당일치기 | 트립픽",
    "macau-cotai-strip-free-shuttle-gondola-guide":
        "마카오 코타이 무료 셔틀·곤돌라 165MOP (2026) | 트립픽",
    "barcelona-sagrada-familia-park-guell-guide":
        "바르셀로나 사그라다 26유로·구엘공원 18유로 예약 | 트립픽",
    "london-harry-potter-studio-booking-guide":
        "런던 해리포터 스튜디오 £58.50·유스턴 20분 예약 | 트립픽",
    "singapore-changi-jewel-rain-vortex-guide":
        "싱가포르 창이 주얼 레인보텍스 — 짐보관 S$6·입장 무료 | 트립픽",
    "tokyo-newyear-yearend-hours-guide":
        "도쿄 연말연시 영업시간·디즈니·하쓰모데 총정리 | 트립픽",
    "taipei-newyear-101-countdown-beitou-onsen-guide":
        "타이베이 101 카운트다운·베이터우 온천 — 12/31 불꽃·MRT 42시간 (2027) | 트립픽",
    "osaka-namba-umeda-shopping-taxfree":
        "오사카 면세 리펀드 방식·난바 우메다 쇼핑 (2026) | 트립픽",
}

# 설명(desc)이 짧고 검색어가 앞에 없는 편 — 숫자는 본문 값 유지
DESC = {
    "osaka-fukuoka-local-gift-list-guide":
        "오사카·후쿠오카 여행 선물 총정리. 간사이공항·후쿠오카공항 면세점 한정, 하카타 한큐 한정, 551·도리몬·리쿠로 가격과 액체·육가공품 반입 규정까지 공식 가격으로 확인했습니다.",
}


def main() -> int:
    data = json.loads(GP.read_text(encoding="utf-8"))
    by = {g["slug"]: g for g in data["guides"]}
    miss = [s for s in NEW if s not in by]
    if miss:
        print("없는 슬러그:", miss)
        return 1
    for slug, title in NEW.items():
        old = by[slug]["seoTitle"]
        by[slug]["seoTitle"] = title
        print(f"  · {slug}\n    {len(old):d}자 → {len(title)}자 | {title}")
    for slug, desc in DESC.items():
        by[slug]["desc"] = desc
        print(f"  · {slug}\n    desc → {desc[:60]}…")
    GP.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"제목 {len(NEW)}편 · 설명 {len(DESC)}편 갱신")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
