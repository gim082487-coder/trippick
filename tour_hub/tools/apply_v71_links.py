#!/usr/bin/env python3
"""v71: 신규 3편 → 도시 허브 연결 + 기존 가이드 → 신규 3편 역링크.

    python3 tools/apply_v71_links.py

- nha-trang-dalat-3n4d-course → ../nhatrang.html
- japan-mobile-suica-pasmo-icoca-guide → ../tokyo.html · ../osaka.html
- 역링크 9편(나트랑 3 · 일본 3 · 세관 3)
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
G = ROOT / "content" / "guides"

# 신규 글 본문에 도시 허브 링크 추가 (마지막 문단 뒤)
HUB = {
    "nha-trang-dalat-3n4d-course.html": (
        '<p>나트랑 숙소·맛집·투어를 한 화면에서 고르려면 <a href="../nhatrang.html">나트랑·달랏 허브</a>로 이어집니다. '
        '파나마 55,113원부터 리조트 261,873원까지 1박 값을 같은 표에 두었습니다.</p>'
    ),
    "japan-mobile-suica-pasmo-icoca-guide.html": (
        '<p>도쿄 일정은 <a href="../tokyo.html">도쿄 허브</a>, 오사카·교토는 <a href="../osaka.html">오사카 허브</a>에서 '
        '숙소·패스·공항 이동을 함께 볼 수 있습니다.</p>'
    ),
}

LINKS = {
    "nhatrang-3n4d-food-resort.html": (
        '<p>달랏까지 하루 더 움직이는 일정이라면 <a href="nha-trang-dalat-3n4d-course.html">나트랑·달랏 3박4일 코스</a>에 '
        '깜란공항 18번 버스 50,000동, 나트랑–달랏 리무진 175,000동, 빈원더스 1,050,000동, '
        '2인 확정 지출 406,727원을 정리해 두었습니다.</p>'
    ),
    "nhatrang-dalat-tour-vs-free.html": (
        '<p>투어 대신 직접 움직이는 쪽을 계산 중이라면 <a href="nha-trang-dalat-3n4d-course.html">나트랑·달랏 3박4일 코스</a>를 보세요. '
        '칸레 고개 통행 시간(05:00~18:00)과 리무진·FUTA 요금, 달랏 명소 입장료가 같은 표에 있습니다.</p>'
    ),
    "vietnam-4cities-comparison-guide.html": (
        '<p>나트랑과 달랏을 함께 도는 일정은 <a href="nha-trang-dalat-3n4d-course.html">나트랑·달랏 3박4일 코스</a>에 '
        '이동·숙소·예산까지 한 번에 정리해 두었습니다.</p>'
    ),
    "japan-ic-card.html": (
        '<p>실물 카드 대신 폰으로 발급·충전하는 방법은 <a href="japan-mobile-suica-pasmo-icoca-guide.html">모바일 스이카·파스모·이코카</a>에 '
        'Apple Pay Suica, Welcome Suica Mobile 180일, TOURIST PASMO 28일, 해외 발급 카드의 공식 원칙까지 정리했습니다.</p>'
    ),
    "tokyo-subway-ticket.html": (
        '<p>지하철 패스와 함께 쓸 교통카드가 필요하면 <a href="japan-mobile-suica-pasmo-icoca-guide.html">모바일 스이카·파스모·이코카</a>에서 '
        '충전 한도 20,000엔과 환불 수수료 220엔을 확인하세요.</p>'
    ),
    "kansai-airport-osaka-kyoto-transfer.html": (
        '<p>공항에서 바로 개찰구로 가려면 <a href="japan-mobile-suica-pasmo-icoca-guide.html">모바일 스이카·파스모·이코카</a>를 보세요. '
        '하루카 2,700엔·라피트 1,410엔 요금과 Apple Pay ICOCA 발급 절차가 함께 있습니다.</p>'
    ),
    "airport-checkin-customs-guide.html": (
        '<p>입국 세관에서 800달러를 넘겼을 때의 계산은 <a href="korea-customs-duty-free-limit-guide.html">입국 면세한도 800달러</a>에 '
        '초과분 간이세율 15·18%, 자진신고 30% 감면(20만원 한도), 가족 합산 규칙까지 따로 정리했습니다.</p>'
    ),
    "entry-immigration-guide.html": (
        '<p>입국 후 세관 신고 대상과 세액은 <a href="korea-customs-duty-free-limit-guide.html">입국 면세한도 800달러</a>에 '
        '모바일 세관신고 6단계와 검역 대상 농림축산물까지 정리해 두었습니다.</p>'
    ),
    "travel-insurance-guide.html": (
        '<p>귀국 때 휴대품 신고가 걸리는 물품이라면 <a href="korea-customs-duty-free-limit-guide.html">입국 면세한도 800달러</a>에서 '
        '자진신고 감면과 미신고 가산세를 먼저 확인하세요.</p>'
    ),
}


def insert(p: Path, para: str) -> bool:
    html = p.read_text(encoding="utf-8")
    href = para.split('href="', 1)[1].split('"', 1)[0]
    if href in html:
        print(f"  · {p.name} 이미 연결됨")
        return False
    if "<!-- @FAQ -->" in html:
        html = html.replace("<!-- @FAQ -->", para + "\n\n<!-- @FAQ -->", 1)
    else:
        html = html.rstrip("\n") + "\n\n" + para + "\n"
    p.write_text(html, encoding="utf-8")
    print(f"  · {p.name} 연결 추가")
    return True


def main() -> int:
    n = 0
    for name, para in {**HUB, **LINKS}.items():
        p = G / name
        if not p.exists():
            print(f"  ! {name} 없음")
            continue
        n += insert(p, para)
    print(f"[v71] 링크 추가 {n}건")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
