#!/usr/bin/env python3
"""v119 백로그 — 발리 꿀팁 가이드의 ‘30일 무비자’ 오기 정정 + fx.json staticBasis에 IDR 추가.

    python3 tools/v119_bali_fix.py

- 한국인 관광 입국은 무비자가 아니라 도착비자(VOA/e-VOA 500,000루피아)가 필수이고,
  All Indonesia(무료)·발리 관광세(150,000루피아)가 따로 붙는다.
  다른 발리 가이드(bali-ubud-seminyak-3n4d-course)와 같은 숫자·표현으로 맞춘다.
- 본문 템플릿 자리표시자로 남아 있던 {A('tour:...')} 문자열도 함께 정리한다.
- fx.json staticBasis.perUnit 에 IDR(1,000루피아 ≈ 73.6원, 발리 가이드 2026-11-25 기준)을
  추가한다. 기존 통화 값은 건드리지 않는다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CONTENT = ROOT / "content" / "guides"
SLUG = "bali-indonesia-travel-tips-essentials-guide"


def main() -> int:
    cp = CONTENT / f"{SLUG}.html"
    if not (CONTENT / f"{SLUG}.html.bak-v119pre").exists():
        shutil.copy2(cp, CONTENT / f"{SLUG}.html.bak-v119pre")
    b = cp.read_text(encoding="utf-8")
    n = 0

    reps = [
        ("<tr><td>비자?</td><td>30일 무비자/e-VOA</td><td>500,000루피아</td></tr>",
         "<tr><td>비자?</td><td>도착비자(VOA/e-VOA) 필수</td><td>500,000루피아</td></tr>"),
        ("<p>한국 여권은 30일 무비자 입국이 가능합니다. 30일을 넘거나 연장할 계획이면 도착비자(e-VOA) 500,000루피아를 사야 하고, 1회 30일 연장이 됩니다. 2025년 9월 1일부터는 All Indonesia 앱·웹에서 입국·세관·검역 신고를 한 번에 합니다.</p>",
         "<p>한국 여권은 무비자가 아닙니다. <b>도착비자(VOA) 또는 전자 도착비자(e-VOA)</b>를 받아야 하고, 수수료는 1인 <b>500,000루피아</b>입니다(30일·1회 30일 연장). 공식 사이트는 evisa.imigrasi.go.id 하나뿐이고, 비슷한 이름의 대행 사이트가 수수료를 얹는 경우가 많습니다. 여기에 All Indonesia 도착신고(무료)와 발리 관광세 150,000루피아가 각각 따로 붙습니다. 2025년 9월 1일부터는 All Indonesia 앱·웹에서 입국·세관·검역 신고를 한 번에 합니다.</p>"),
        ("<tr><td>무비자</td><td class=\"num\">0원</td><td>30일</td></tr>",
         "<tr><td>VOA(공항 현장)</td><td>500,000루피아</td><td>입국장 카운터</td></tr>"),
        ("2인 이상이고 짐이 많으면 {A('tour:v74_bali_private_car', '프라이빗 차량 12시간')}이 하루 700,000~900,000루피아로 오히려 경제적입니다.",
         "2인 이상이고 짐이 많으면 프라이빗 차량 12시간 대절이 하루 700,000~900,000루피아로 오히려 경제적입니다."),
        ("이 글은 발리주 관광세 규정, 인도네시아 이민국 비자 안내, 선월드 발리 요금을 2026년 12월 5일에 확인해 정리했습니다.",
         "이 글은 발리주 관광세 규정, 인도네시아 이민국 비자 안내, 선월드 발리 요금을 2026년 12월 5일에 확인하고, 2026년 12월 19일 도착비자(VOA/e-VOA) 규정을 다시 확인해 정리했습니다."),
    ]
    for old, new in reps:
        if old not in b:
            print("  ! 본문 문구 없음:", old[:50])
            continue
        b = b.replace(old, new)
        n += 1
    if "무비자/e-VOA" in b or "한국 여권은 30일 무비자" in b or "무비자 입국" in b:
        print("  ! 남은 무비자 표현 확인 필요")
    cp.write_text(b, encoding="utf-8")
    print(f"본문 치환 {n}곳 · 남은 ‘무비자’ {b.count('무비자')}회(‘무비자가 아닙니다’ 포함)")

    gp = DATA / "guides.json"
    if not (DATA / "guides.json.bak-v119bali").exists():
        shutil.copy2(gp, DATA / "guides.json.bak-v119bali")
    g = json.loads(gp.read_text(encoding="utf-8"))
    for x in g["guides"]:
        if x["slug"] != SLUG:
            continue
        x["dek"] = ("발리 관광세는 1인 150,000루피아, 한국 여권은 무비자가 아니라 도착비자(VOA/e-VOA) 500,000루피아입니다. "
                    "그랩·고젝은 공항과 일부 관광지에서 제한되고, 사설 택시가 2배를 부릅니다. 발리밸리 예방, 12월 우기, 사원 복장까지 숫자로 정리했습니다.")
        x["desc"] = ("발리 여행 꿀팁. 관광세 150,000루피아(Love Bali)·도착비자(VOA/e-VOA) 500,000루피아(무비자 아님)·All Indonesia 신고, "
                     "그랩/고젝 제한 지역과 사설 택시, 환전 신권, 발리밸리 예방, 사원 사롱, 12월 30도 우기, 렌터카·스쿠터 주의.")
        for f in x.get("faq") or []:
            if f[0].startswith("발리 도착비자는"):
                f[1] = ("네, 한국 여권은 무비자가 아니라 도착비자(VOA/e-VOA) 대상입니다. 수수료는 1인 500,000루피아(30일)이고 "
                        "1회 30일 연장이 가능합니다. 공식 사이트는 evisa.imigrasi.go.id 하나이며, 도착 전 온라인(e-VOA)으로 미리 받거나 "
                        "공항 VOA 카운터에서 받을 수 있습니다.")
        x["updated"] = "2026-12-19"
        print(f"  · {SLUG} desc {len(x['desc'])}자 · updated {x['updated']}")
    g["updated"] = "2026-12-19"
    gp.write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ep = DATA / "guide_extra.json"
    e = json.loads(ep.read_text(encoding="utf-8"))
    ex = e["guides"].get(SLUG)
    if ex:
        ex["takeaway"] = ("한국 여권은 무비자가 아니라 도착비자(VOA/e-VOA) 500,000루피아이고, 관광세 150,000루피아·All Indonesia(무료)가 따로 붙습니다. "
                          "그랩은 공항·일부 관광지에서 제한되고, 12월은 30도 우기라 우비와 생수가 기본입니다.")
        ex["facts"] = [["도착비자(VOA/e-VOA)", "500,000루피아 · 필수"], ["관광세", "150,000루피아"],
                       ["All Indonesia", "무료 · 3일 전"], ["12월", "30도/24도"]]
        ep.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("  · guide_extra 요약 갱신")

    fp = DATA / "fx.json"
    if not (DATA / "fx.json.bak-v119pre").exists():
        shutil.copy2(fp, DATA / "fx.json.bak-v119pre")
    fx = json.loads(fp.read_text(encoding="utf-8"))
    per = fx["staticBasis"]["perUnit"]
    if "IDR" not in per:
        per["IDR"] = "0.0736 (1,000루피아 ≈ 73.6원 · 발리 가이드 2026-11-25 고시 기준)"
        fx["staticBasis"]["note"] = (fx["staticBasis"].get("note", "") +
                                     " IDR은 2026-12-19 추가(발리 가이드 1루피아=0.0736원 기준), 기존 통화 값은 변경하지 않았다.")
        fp.write_text(json.dumps(fx, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("  · fx.json staticBasis.perUnit에 IDR 추가")
    else:
        print("  · fx.json IDR 이미 있음")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
