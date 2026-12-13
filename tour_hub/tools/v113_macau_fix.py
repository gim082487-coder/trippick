#!/usr/bin/env python3
"""v113: 마카오·홍콩 가이드 5건 정비 + HKD 환산 기준 통일(169.20원).

    python3 tools/v113_macau_fix.py

1) hongkong-macau-3n4d-course: 2인 왕복 페리 388 → 776, 차액 128 → 516(87,307원)
2) hongkong-macau-ferry-turbojet-cotai-guide: 왕복 총액 표에 주말·야간/평일 낮 병기
3) hongkong-macau-travel-tips-essentials-guide: 마카오 페리 160~190 → 194·192(주말 212·209·야간 242)
4) macau-cotai-strip-free-shuttle-gondola-guide: 택시 기본 19 → 21, 공항·타이파 +8
5) 위 4편 + macau-1n2d-ferry-bus-guide 의 HKD/MOP 원화를 169.20원 기준으로 재계산
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
G = ROOT / "content" / "guides"
RATE = 169.20
OLD_RATES = {"170.5321": "169.20", "169.38": "169.20", "171.53": "169.20", "168": "169.20"}


def won(hkd: float) -> str:
    return f"{round(hkd * RATE):,}"


def patch(name: str, pairs: list[tuple[str, str]]) -> None:
    p = G / f"{name}.html"
    src = p.read_text(encoding="utf-8")
    out = src
    for a, b in pairs:
        if a not in out:
            raise SystemExit(f"[{name}] 못 찾음: {a[:70]}")
        out = out.replace(a, b)
    if out == src:
        raise SystemExit(f"[{name}] 변경 없음")
    p.write_text(out, encoding="utf-8")
    print(f"  · {name}: {len(pairs)}곳")


def main() -> int:
    # 1) 3박4일 — 2인 왕복 페리 776, 차액 516
    patch("hongkong-macau-3n4d-course", [
        ("2인 왕복 기준으로는 셔틀 260홍콩달러, 페리 388홍콩달러로 <b>차액 128홍콩달러(약 21,828원)</b>입니다.",
         f"2인 왕복 기준으로는 셔틀 260홍콩달러, 페리 776홍콩달러(1인 편도 194×2명×왕복)로 <b>차액 516홍콩달러(약 {won(516)}원)</b>입니다."),
        ("환율은 <b>1홍콩달러 = 170.5321원</b>(트립픽 환율 모듈 2026-11-30 고시)입니다.",
         f"환율은 <b>1홍콩달러 = {RATE:,.2f}원</b>(트립픽 fx.json 2026-12-13 고시)입니다."),
        ("요금은 1홍콩달러 = 170.5321원으로 환산했습니다.",
         f"요금은 1홍콩달러 = {RATE:,.2f}원(2026-12-13 고시)으로 환산했습니다."),
        ("<td class=\"num\">73,329</td>", f"<td class=\"num\">{won(430)}</td>"),
        ("<td class=\"num\">44,338</td>", f"<td class=\"num\">{won(260)}</td>"),
        ("<td class=\"num\">68,213</td>", f"<td class=\"num\">{won(400)}</td>"),
        ("<td class=\"num\">39,563</td>", f"<td class=\"num\">{won(232)}</td>"),
        ("<td class=\"num\">3,411</td>", f"<td class=\"num\">{won(20)}</td>"),
        ("<td class=\"num\">409,277</td>", f"<td class=\"num\">{won(2400)}</td>"),
        ("합계 (1인 517,788원)</td><td class=\"num\">1,035,575</td>",
         f"합계 (1인 {round(1030590/2):,}원)</td><td class=\"num\">1,030,590</td>"),
        ("디즈니랜드를 넣으면 2인 <b>228,172원</b>(669홍콩달러×2)이 더 붙습니다.",
         f"디즈니랜드를 넣으면 2인 <b>{won(1338)}원</b>(669홍콩달러×2)이 더 붙습니다."),
        ("옥토퍼스 2장 68,213원 중 51,160원은 충전금이라",
         f"옥토퍼스 2장 {won(400)}원 중 {won(300)}원은 충전금이라"),
    ])

    # 2) 페리 비교 — 주말·야간/평일 낮 병기
    patch("hongkong-macau-ferry-turbojet-cotai-guide", [
        ("환율은 <b>1홍콩달러 = 169.38원</b>입니다.",
         f"환율은 <b>1홍콩달러 = {RATE:,.2f}원</b>(트립픽 fx.json 2026-12-13 고시)입니다."),
        ('<div class="tb-h"><b>왕복 총액 — 2인</b><span>2026-12-02</span></div>',
         '<div class="tb-h"><b>왕복 총액 — 2인</b><span>2026-12-13 · 일반석</span></div>'),
        ('<tr><td>터보젯</td><td class="num">976달러</td><td class="num">165,315</td></tr>\n        <tr><td>코타이젯</td><td class="num">968달러</td><td class="num">163,960</td></tr>',
         f'<tr><td>터보젯(주말·야간)</td><td class="num">976달러</td><td class="num">{won(976)}</td></tr>\n'
         f'        <tr><td>터보젯(주중 낮)</td><td class="num">776달러</td><td class="num">{won(776)}</td></tr>\n'
         f'        <tr><td>코타이젯(주말·야간)</td><td class="num">968달러</td><td class="num">{won(968)}</td></tr>\n'
         f'        <tr><td>코타이젯(주중 낮)</td><td class="num">768달러</td><td class="num">{won(768)}</td></tr>'),
        ('<tr><td>금바(시내버스 포함)</td><td class="num">428달러</td><td class="num">72,494</td></tr>',
         f'<tr><td>금바(시내버스 포함)</td><td class="num">428달러</td><td class="num">{won(428)}</td></tr>'),
        ("<p>2인이면 페리 왕복에 <b>16만 원</b>, 버스 왕복에 <b>7만 원</b>입니다. 차액 9만 원은 마카오에서 <b>1박 숙소 값의 3분의 1</b>입니다.",
         f"<p>2인이면 페리 왕복이 평일 낮 <b>{won(776)}원</b>, 주말·야간 <b>{won(976)}원</b>이고 버스 왕복은 <b>{won(428)}원</b>입니다. 차액은 5만 9천~9만 3천 원으로, 마카오 <b>1박 숙소 값의 3분의 1</b>입니다."),
        ('<td>1달러 = 169.38원</td>', f'<td>1달러 = {RATE:,.2f}원</td>'),
    ])

    # 3) 홍콩·마카오 꿀팁 — 마카오 페리 최신 요금
    patch("hongkong-macau-travel-tips-essentials-guide", [
        ("환율은 같은 날 고시 1홍콩달러 = 168원입니다.",
         f"환율은 트립픽 fx.json 2026-12-13 고시 1홍콩달러 = {RATE:,.2f}원입니다."),
        ("마카오는 홍콩에서 터보젯·코타이 페리로 60분, 160~190홍콩달러입니다.",
         "마카오는 홍콩에서 터보젯·코타이 페리로 60분입니다. 2026년 4월 25일 인상 기준으로 주중 낮 터보젯 <b>194</b>·코타이젯 <b>192</b>홍콩달러, 주말·공휴일 212·209, 야간 242홍콩달러입니다."),
        ('<tr><td>터보젯</td><td class="num">160~190</td><td>60분</td></tr>\n        <tr><td>코타이 페리</td><td class="num">160~180</td><td>60분</td></tr>',
         '<tr><td>터보젯</td><td class="num">194~242</td><td>60분 · 주중 낮~야간</td></tr>\n        <tr><td>코타이 페리</td><td class="num">192~242</td><td>60분 · 주중 낮~야간</td></tr>'),
        ('<tr><td>택시</td><td>19 MOP~</td><td>기본</td></tr>',
         '<tr><td>택시</td><td>21 MOP~</td><td>기본 · 공항·타이파 +8</td></tr>'),
    ])

    # 4) 코타이 셔틀 — 택시 기본 21, 공항·타이파 +8
    patch("macau-cotai-strip-free-shuttle-gondola-guide", [
        ('<tr><td>택시 기본</td><td class="num">19</td><td>공항 할증</td></tr>',
         '<tr><td>택시 기본</td><td class="num">21</td><td>1,600m까지 · 공항·타이파 승차 +8</td></tr>'),
        ("택시는 100MOP 안팎이고, 심야 할증이 붙으면 130MOP까지 가고",
         "택시는 기본 21MOP에 공항·타이파 승차 +8MOP가 붙고, 100MOP 안팎이며 심야 할증이 붙으면 130MOP까지 가고"),
    ])

    # 5) 1박2일 — 환산 기준 통일
    patch("macau-1n2d-ferry-bus-guide", [
        ("환율은 <b>1홍콩달러 = 171.53원</b>입니다.",
         f"환율은 <b>1홍콩달러 = {RATE:,.2f}원</b>(트립픽 fx.json 2026-12-13 고시)입니다."),
        ('<div class="tb-h"><b>2인 현지 경비</b><span>2026-11 확인 · 1홍콩달러 171.53원</span></div>',
         f'<div class="tb-h"><b>2인 현지 경비</b><span>2026-12-13 환산 · 1홍콩달러 {RATE:,.2f}원</span></div>'),
        ("HK$212</td><td>3만 6,364원</td>", f"HK$212</td><td>{won(212)}원</td>"),
        ("HK$776(13만 3,105원)", f"HK$776({won(776)}원)"),
        ("<td>13만 3,105원(HK$776)</td>", f"<td>{won(776)}원(HK$776)</td>"),
        ("<td>4만 4,597원(HK$260)</td>", f"<td>{won(260)}원(HK$260)</td>"),
        ("<td>1만 2,350원(MOP72)</td>", f"<td>{won(72)}원(MOP72)</td>"),
        ("<td>1만 2,350원</td>", f"<td>{won(72)}원</td>"),
        ("<td>8,919원(MOP52)</td>", f"<td>{won(52)}원(MOP52)</td>"),
        ("<td>8,919원</td>", f"<td>{won(52)}원</td>"),
        ("<b>24만 1,348원</b>", f"<b>{239253//10000}만 {239253%10000:,}원</b>"),
        ("<b>15만 2,840원</b>", f"<b>{151946//10000}만 {151946%10000:,}원</b>"),
        ("2인 기준 <b>8만 8,500원</b> 차이입니다.", f"2인 기준 <b>{87307//10000}만 {87307%10000:,}원</b> 차이입니다."),
        ("<td>MOP6</td><td>1,029원</td>", f"<td>MOP6</td><td>{won(6)}원</td>"),
        ("<td>MOP3</td><td>515원</td>", f"<td>MOP3</td><td>{won(3)}원</td>"),
        ("<td>MOP12</td><td>2,058원</td>", f"<td>MOP12</td><td>{won(12)}원</td>"),
        ("<td>MOP21~</td><td>3,602원~</td>", f"<td>MOP21~</td><td>{won(21)}원~</td>"),
    ])

    # fx.json — PLN·CAD 고정 환산 추가(2026-11-20 ECB 교차환율, 기존 값은 그대로)
    fp = ROOT / "data" / "fx.json"
    if not (ROOT / "data" / "fx.json.bak-v113pre").exists():
        shutil.copy2(fp, ROOT / "data" / "fx.json.bak-v113pre")
    fx = json.loads(fp.read_text(encoding="utf-8"))
    per = fx["staticBasis"]["perUnit"]
    per["PLN"] = "330.19 (2026-11-20 ECB · 4.4583 PLN/EUR)"
    per["CAD"] = "936.29 (2026-11-20 ECB · 1.5723 CAD/EUR)"
    fp.write_text(json.dumps(fx, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("  · fx.json staticBasis에 PLN·CAD 추가")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
