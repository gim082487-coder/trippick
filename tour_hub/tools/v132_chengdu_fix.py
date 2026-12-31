#!/usr/bin/env python3
"""v132: 45호 청두 3박4일 백로그 정비.

- 본문 상단 '청두 핵심 3숫자' 요약 블록을 '세 줄로 요약' 위에 삽입
  (① 판다기지 성인 55위안 ② 톈푸공항→청두남역 18호선 10위안·33분 ③ 낙산대불 입장 80위안)
- 낙산대불 입장료·유람선·고속철 요금을 공식 공지·12306 확인값으로 확정
  (입장 80위안·겨울 08:00~17:30, 유람선 70위안·승선 08:30~17:30, 고속철 2등석 51~54위안·46분~1시간)
- fxNote·본문에 2026-12-31 09:02 고시(1위안 199.36원·1달러 1,333.33원) 병기 — 원화 환산은 12-07 201원 기준 유지 안내
- guide_extra 청두 facts 2 → 6개 보강(낙산대불·유람선·고속철·관광차·지하철 3일권)
- updated 2026-12-31(published 2026-12-07 유지)

    python3 tools/v132_chengdu_fix.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GUIDES = ROOT / "content" / "guides"
DATE = "2026-12-31"
CD = "chengdu-3n4d-course-guide"


def rep(text: str, old: str, new: str, n: int | None = None) -> str:
    c = text.count(old)
    if c == 0:
        if new in text:
            return text
        raise SystemExit(f"찾지 못함: {old[:90]!r}")
    if n is not None and c != n:
        raise SystemExit(f"개수 불일치({c} != {n}): {old[:90]!r}")
    return text.replace(old, new)


def backup(name: str) -> None:
    p = DATA / name
    if p.exists() and not (DATA / f"{name}.bak-v132pre").exists():
        shutil.copy2(p, DATA / f"{name}.bak-v132pre")


def fix_html() -> None:
    p = GUIDES / f"{CD}.html"
    s = p.read_text(encoding="utf-8")

    # 1) 청두 핵심 3숫자 요약 블록을 '세 줄로 요약' 표 위에 삽입
    note3 = ('<div class="note"><span class="lb">청두 핵심 3숫자</span>\n'
             '<p>① <b>판다기지 성인 55위안</b> — 전원 온라인 실명 예약·14일 전부터, 겨울 08:00~12:00 / 12:00~16:30 '
             '② <b>톈푸공항→청두남역 지하철 18호선 10위안·33분</b> — 06:00~23:30 '
             '③ <b>낙산대불 입장 80위안</b> — 겨울 08:00~17:30 · 유람선 70위안 · 청두동→낙산 고속철 2등석 51~54위안</p>\n'
             '</div>')
    anchor = '<div class="tb">\n  <div class="tb-h"><b>세 줄로 요약</b>'
    if "청두 핵심 3숫자" not in s:
        s = rep(s, anchor, note3 + "\n\n" + anchor, n=1)

    # 2) 환율 병기 — 원화 환산은 12-07 201원 기준 유지, 12-31 고시 안내
    fx_para = ('<p>환율은 2026년 12월 31일 09:02 고시로 <b>1위안 = 199.36원</b>·<b>1달러 = 1,333.33원</b>입니다. '
               '아래 원화 표기는 2026년 12월 7일 기준(1위안 201원)으로 환산한 값이라 12월 31일 기준과 1% 안팎 차이가 납니다. '
               '낙산대불 입장료·유람선·고속철 요금은 2026년 12월 31일 러산대불 관광 공지와 12306 시간표로 다시 확인해 확정값으로 고쳤습니다.</p>')
    anchor2 = '을 기준으로 짰습니다. 다른 편을 타면 첫날과 마지막 날 시간이 달라집니다.</p>'
    if "1위안 = 199.36원" not in s:
        s = rep(s, anchor2, anchor2 + "\n\n" + fx_para, n=1)

    # 3) 3일차 본문 — 낙산대불 요금 확정값
    s = rep(s,
            "청두동역에서 고속철로 낙산역까지 약 1시간입니다. 낙산대불은 강을 끼고 앉은 71m 석불로, 걸어서 계단으로 내려가 가까이 보거나 유람선을 타고 앞모습을 볼 수 있습니다. 입장료는 성인 80위안 선이고(현장 확인), 유람선은 따로 70위안 안팎입니다.",
            "청두동역에서 고속철로 낙산역까지 <b>46분~1시간</b>·2등석 <b>51~54위안</b>입니다. 낙산대불은 강을 끼고 앉은 71m 석불로, 걸어서 계단으로 내려가 가까이 보거나 유람선을 타고 앞모습을 볼 수 있습니다. 입장료는 성인 <b>80위안</b>, 유람선은 따로 <b>70위안</b>입니다(2026-12-31 공식 공지 확인).",
            n=1)

    # 4) 낙산대불 이동 표 — 요금·시간 확정값
    s = rep(s, "<b>낙산대불 이동</b><span>2026-12-07 확인</span>",
            "<b>낙산대불 이동</b><span>2026-12-31 확인 · 러산대불 관광 공지·12306</span>", n=1)
    s = rep(s,
            "<tr><td>청두동역 → 낙산역</td><td>고속철</td><td>약 1시간</td><td>54위안 선</td></tr>\n"
            "        <tr><td>낙산역 → 대불</td><td>버스·택시</td><td>20~30분</td><td>버스 1~2위안</td></tr>\n"
            "        <tr><td>대불 입장</td><td>—</td><td>2~3시간</td><td>80위안 선</td></tr>\n"
            "        <tr><td>유람선</td><td>—</td><td>30분</td><td>70위안 선</td></tr>",
            "<tr><td>청두동역 → 낙산역</td><td>고속철</td><td>46분~1시간</td><td>51~54위안(2등석)</td></tr>\n"
            "        <tr><td>낙산역 → 대불</td><td>버스·택시</td><td>20~30분</td><td>버스 1~2위안</td></tr>\n"
            "        <tr><td>대불 입장</td><td>—</td><td>2~3시간</td><td>80위안(겨울 08:00~17:30)</td></tr>\n"
            "        <tr><td>유람선</td><td>—</td><td>30분</td><td>70위안(승선 08:30~17:30)</td></tr>",
            n=1)

    # 5) 공식 확인 안내 문단 추가 (낙산대불 표 아래 · 구채구 링크 문단 위)
    official = ('<p>입장권은 성인 <b>80위안</b>(1.2m 미만·6세 미만 무료, 7~17세 학생 40위안, 65세 이상 무료)이고, '
                '<b>겨울 운영(10월 8일~3월 31일) 08:00~17:30</b>·여름(4월 1일~10월 7일) 07:30~18:30입니다. '
                '주간 유람선은 <b>70위안</b>·겨울 승선 08:30~17:30(매표 08:00~17:00)이고, 입장권과 따로 삽니다. '
                '2026년 10월 7일 공지 기준 구곡잔도는 정비로 닫혀 있어 <b>능운잔도</b>로 불상 발치에 내려갑니다. '
                '표는 위챗·알리페이 미니프로그램 ‘大佛旅游’나 당일 매표소에서 사고, 입장 때 여권 원본을 챙기세요. '
                '고속철은 청두동역에서 하루 50편 넘게 다니고 첫차 06:15·막차 21:49, 최단 46분입니다.</p>')
    anchor3 = '</div>\n\n<p>일정을 하루 더 늘려 <b>구채구·황룡</b>'
    if "능운잔도" not in s:
        s = rep(s, anchor3, '</div>\n\n' + official + '\n\n<p>일정을 하루 더 늘려 <b>구채구·황룡</b>', n=1)

    # 6) 식비 표 머리 — 원화 기준일 명시
    s = rep(s, "<b>1인 식비 기준</b><span>2026-12 · 1위안 201원</span>",
            "<b>1인 식비 기준</b><span>2026-12 · 1위안 201원(12-07 기준)</span>", n=1)

    p.write_text(s, encoding="utf-8")


def fix_json() -> None:
    backup("guides.json")
    gp = DATA / "guides.json"
    g = json.loads(gp.read_text(encoding="utf-8"))
    by = {x["slug"]: x for x in g["guides"]}
    cd = by[CD]
    cd["updated"] = DATE
    note = " · 2026년 12월 31일 09:02 고시 1위안 = 199.36원 · 1달러 = 1,333.33원(원화 환산은 2026-12-07 1위안 201원 기준)"
    if "199.36원" not in (cd.get("fxNote") or ""):
        cd["fxNote"] = (cd.get("fxNote") or "") + note
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    backup("guide_extra.json")
    ep = DATA / "guide_extra.json"
    e = json.loads(ep.read_text(encoding="utf-8"))
    ex = e["guides"][CD]
    ex["facts"] = [
        ["판다기지", "55위안 · 08:00"],
        ["공항→시내", "10위안 · 33분"],
        ["낙산대불", "80위안 · 유람선 70위안"],
        ["청두동→낙산", "51~54위안 · 46분~1시간"],
        ["판다기지 관광차", "30위안"],
        ["지하철 3일권", "50위안"],
    ]
    ex["takeaway"] = ("무비자는 2028년 12월 31일까지 30일. 판다기지 55위안은 14일 전부터 실명 예약이고, "
                      "톈푸공항에서 18호선으로 33분·10위안입니다. 낙산대불은 80위안(유람선 70위안), "
                      "청두동→낙산 고속철은 51~54위안·46분~1시간입니다.")
    ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> int:
    fix_html()
    fix_json()
    print("v132 chengdu fix done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
