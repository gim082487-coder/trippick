#!/usr/bin/env python3
"""v126: 클룩 12/25 제휴 뉴스레터 마감 임박 쿠폰(상하이 디즈니 15% KLKSHDLDEC · 유럽 투어 20% KLKEUTOUR20% ·
삿포로·나고야 겨울 투어 5% TNA5223128, 모두 ~12/31)을 /coupons 페이지와 해당 가이드·허브에 반영한다.

    python3 tools/v126_klook_coupons.py
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
G = ROOT / "content" / "guides"
SRC = "2026-12-25 클룩 제휴 뉴스레터"
misses: list[str] = []


def rep(s: str, old: str, new: str, label: str = "", count: int = 1) -> str:
    if old not in s:
        misses.append(f"{label} :: {old[:60]}")
        return s
    return s.replace(old, new, count)


def backup(p: Path, tag: str = "v126klook") -> None:
    b = p.with_name(p.name + f".bak-{tag}")
    if not b.exists():
        shutil.copy2(p, b)


def cut_block(s: str, ident: str) -> str:
    """KLOOK 리스트에서 id 가 ident 인 dict 블록을 통째로 지운다."""
    pat = re.compile(r'        \{\n            "id": "' + re.escape(ident) + r'",.*?\n        \},\n', re.S)
    m = pat.search(s)
    if not m:
        misses.append(f"cut {ident}")
        return s
    return s[:m.start()] + s[m.end():]


SHANGHAI_BLOCK = '''    {
            "id": "klk-shd", "brand": "클룩", "kind": "디즈니 15%",
            "title": "상하이 디즈니랜드 15% 할인 (8만 원 이상)",
            "body": "상하이 디즈니랜드 입장권을 8만 원 이상 결제할 때 15%가 빠지는 코드입니다. 12월 31일에 끝나므로 연말 상하이 일정에만 쓸 수 있습니다.",
            "code": "KLKSHDLDEC",
            "cond": ["8만 원 이상 구매", "15% 할인", "일부 상품 제외", "~2026-12-31"],
            "when": "클룩 결제 화면 쿠폰 입력",
            "expiry": "~2026.12.31",
            "src": "클룩 제휴 뉴스레터 2026-12-25",
            "links": [("상하이 디즈니랜드 보기", "https://www.klook.com/ko/search/result/?query=%EC%83%81%ED%95%98%EC%9D%B4%20%EB%94%94%EC%A6%88%EB%8B%88%EB%9E%9C%EB%93%9C&aid=144067")],
        },
'''

WINTER_BLOCK = '''    {
            "id": "klk-winter5", "brand": "클룩", "kind": "겨울 투어 5%",
            "title": "삿포로·나고야 겨울 투어 5% 할인",
            "body": "삿포로·나고야의 겨울 투어 상품에 쓰는 코드입니다. 12월 31일까지이고 일부 상품은 제외됩니다.",
            "code": "TNA5223128",
            "cond": ["삿포로·나고야 겨울 투어", "5% 할인", "일부 상품 제외", "~2026-12-31"],
            "when": "클룩 결제 화면 쿠폰 입력",
            "expiry": "~2026.12.31",
            "src": "클룩 제휴 뉴스레터 2026-12-25",
            "links": [("삿포로 겨울 투어 보기", "https://www.klook.com/ko/search/result/?query=%EC%82%BF%ED%8F%AC%EB%A1%9C%20%EA%B2%A8%EC%9A%B8%20%ED%88%AC%EC%96%B4&aid=144067"),
                      ("나고야 겨울 투어 보기", "https://www.klook.com/ko/search/result/?query=%EB%82%98%EA%B3%A0%EC%95%BC%20%EA%B2%A8%EC%9A%B8%20%ED%88%AC%EC%96%B4&aid=144067")],
        },
'''


def fix_coupons_page() -> None:
    p = ROOT / "build_pages.py"
    backup(p)
    s = p.read_text(encoding="utf-8")
    s = rep(s, '    CHK = "2026-11-27"', '    CHK = "2026-12-25"', "CHK")
    s = cut_block(s, "klk-bf")
    s = cut_block(s, "klk-hokkaido5")
    s = cut_block(s, "klk-interrail")
    # 새 코드를 KLOOK 리스트 맨 앞에 넣는다
    s = rep(s, '    KLOOK = [\n        {\n            "id": "klk-eu20"',
            '    KLOOK = [\n' + SHANGHAI_BLOCK + WINTER_BLOCK + '        {\n            "id": "klk-eu20"',
            "insert klook blocks")
    s = rep(s,
            '"expiry": "~2026.12.31",\n            "src": "클룩 제휴 뉴스레터 2026-11-27",\n            "links": [("유럽 투어 보기"',
            '"expiry": "~2026.12.31",\n            "src": "클룩 제휴 뉴스레터 2026-11-27 · 2026-12-25 재확인",\n            "links": [("유럽 투어 보기"',
            "eu20 src")
    s = rep(s,
            '("klook", "클룩 블프·투어 쿠폰", "투어·렌터카·호텔 코드 4종", KLOOK)',
            '("klook", "클룩 투어·겨울·디즈니 쿠폰", "투어·디즈니·렌터카 코드 5종", KLOOK)', "CATS label")
    s = rep(s,
            '"클룩 결제 화면의 쿠폰 입력 칸에 코드를 넣고 적용 금액이 줄었는지 확인한 뒤 결제합니다. 홋카이도 5%(홋카이도투어5%)는 11월 30일, 유럽 투어 20%(KLKEUTOUR20%)·일본 렌터카 2만 원(KLKJPCAR20000)·미국 렌터카 10%(KLKUSCAR10%)는 12월 31일까지이고, 일부 상품은 제외됩니다. 코드는 2026년 11월 27일 클룩 제휴 뉴스레터에 안내된 값입니다."',
            '"클룩 결제 화면의 쿠폰 입력 칸에 코드를 넣고 적용 금액이 줄었는지 확인한 뒤 결제합니다. 2026년 12월 25일 클룩 제휴 뉴스레터 기준으로 상하이 디즈니랜드 15%(KLKSHDLDEC, 8만 원 이상)·유럽 투어 20%(KLKEUTOUR20%, 최대 1만 원)·삿포로·나고야 겨울 투어 5%(TNA5223128)가 12월 31일까지이고, 일본 렌터카 2만 원(KLKJPCAR20000)·미국 렌터카 10%(KLKUSCAR10%)도 12월 31일까지입니다. 일부 상품은 제외됩니다."',
            "faq klook")
    p.write_text(s, encoding="utf-8")


def add_guide_block(slug: str, html_block: str) -> None:
    p = G / f"{slug}.html"
    s = p.read_text(encoding="utf-8")
    if "KLKSHDLDEC" in s or "KLKEUTOUR20%" in s or "TNA5223128" in s:
        # 이미 해당 코드 안내가 들어 있다(바르셀로나·튀르키예) → 확인일만 갱신
        s2 = s.replace("클룩 제휴 뉴스레터 2026-11-27", "클룩 제휴 뉴스레터 2026-11-27 · 2026-12-25 재확인")
        if s2 != s:
            p.write_text(s2, encoding="utf-8")
        return
    if "<!-- @FAQ -->" not in s:
        misses.append(f"@FAQ {slug}")
        return
    s = s.replace("<!-- @FAQ -->", html_block + "\n\n<!-- @FAQ -->", 1)
    p.write_text(s, encoding="utf-8")


SH_BLOCK = ('<p>결제 전 할인 — 클룩 <b>상하이 디즈니랜드</b> 입장권을 8만 원 이상 결제하면 코드 <b>KLKSHDLDEC</b>로 15% 할인됩니다'
            '(~2026-12-31 종료 · 일부 상품 제외, 2026-12-25 클룩 제휴 뉴스레터 확인). 결제 화면 쿠폰 입력 칸에 코드를 넣어 '
            '적용 금액이 줄었는지 확인하세요. 다른 쿠폰은 <a href="../coupons.html">여행 할인코드·쿠폰</a>에 있습니다.</p>')
EU_BLOCK = ('<p>결제 전 할인 — 클룩 <b>유럽 투어</b> 전상품은 코드 <b>KLKEUTOUR20%</b>로 20% 할인(최대 1만 원 · ~2026-12-31, '
            '2026-12-25 클룩 제휴 뉴스레터 재확인 · 일부 상품 제외)됩니다. 오세아노그라픽·알부페라처럼 클룩에서 파는 투어·입장권을 '
            '예약한다면 결제 화면에서 적용 금액을 확인하세요. 전체 쿠폰은 <a href="../coupons.html">여행 할인코드·쿠폰</a>.</p>')
WINTER_BLOCK_HTML = ('<p>결제 전 할인 — 클룩 <b>삿포로·나고야 겨울 투어</b>는 코드 <b>TNA5223128</b>로 5% 할인됩니다'
                     '(~2026-12-31 종료 · 일부 상품 제외, 2026-12-25 클룩 제휴 뉴스레터 확인). 겨울 투어를 클룩에서 예약한다면 '
                     '결제 화면 쿠폰 입력 칸에 코드를 넣어 적용 금액을 확인하세요. 전체 쿠폰은 <a href="../coupons.html">여행 할인코드·쿠폰</a>.</p>')


def fix_guides() -> None:
    add_guide_block("shanghai-2n3d-3n4d-course", SH_BLOCK)
    add_guide_block("spain-valencia-3n4d-guide", EU_BLOCK)
    add_guide_block("barcelona-gaudi-montserrat-3n4d-guide", EU_BLOCK)   # 기존 11/27 문구 → 재확인일 갱신
    add_guide_block("turkey-istanbul-cappadocia-guide", EU_BLOCK)
    for slug in ("sapporo-hokkaido-3n4d-winter", "sapporo-snow-festival-2027-guide", "sapporo-biei-winter",
                 "hokkaido-asahikawa-noboribetsu-winter-course", "nagoya-3n4d-course-budget",
                 "nagoya-ghibli-shirakawago-takayama-course"):
        add_guide_block(slug, WINTER_BLOCK_HTML)
    # 허브 tips
    hp = DATA / "city_hubs.json"
    backup(hp, "v126klook")
    doc = json.loads(hp.read_text(encoding="utf-8"))
    tips = {
        "shanghai": ("클룩 디즈니 15%", "상하이 디즈니랜드 8만 원 이상 → 코드 KLKSHDLDEC (~12/31 · 2026-12-25 클룩 제휴 뉴스레터)"),
        "paris": ("클룩 유럽 투어 20%", "코드 KLKEUTOUR20% · 최대 1만 원 · ~12/31 (2026-12-25 클룩 제휴 뉴스레터)"),
        "rome": ("클룩 유럽 투어 20%", "코드 KLKEUTOUR20% · 최대 1만 원 · ~12/31 (2026-12-25 클룩 제휴 뉴스레터)"),
        "barcelona": ("클룩 유럽 투어 20%", "코드 KLKEUTOUR20% · 최대 1만 원 · ~12/31 (2026-12-25 클룩 제휴 뉴스레터)"),
        "london": ("클룩 유럽 투어 20%", "코드 KLKEUTOUR20% · 최대 1만 원 · ~12/31 (2026-12-25 클룩 제휴 뉴스레터)"),
        "amsterdam": ("클룩 유럽 투어 20%", "코드 KLKEUTOUR20% · 최대 1만 원 · ~12/31 (2026-12-25 클룩 제휴 뉴스레터)"),
        "prague": ("클룩 유럽 투어 20%", "코드 KLKEUTOUR20% · 최대 1만 원 · ~12/31 (2026-12-25 클룩 제휴 뉴스레터)"),
        "switzerland": ("클룩 유럽 투어 20%", "코드 KLKEUTOUR20% · 최대 1만 원 · ~12/31 (2026-12-25 클룩 제휴 뉴스레터)"),
        "sapporo": ("클룩 겨울 투어 5%", "삿포로·나고야 겨울 투어 코드 TNA5223128 (~12/31 · 2026-12-25 클룩 제휴 뉴스레터)"),
        "nagoya": ("클룩 겨울 투어 5%", "삿포로·나고야 겨울 투어 코드 TNA5223128 (~12/31 · 2026-12-25 클룩 제휴 뉴스레터)"),
    }
    for c in doc["cities"]:
        if c["slug"] in tips:
            k, v = tips[c["slug"]]
            tl = c.setdefault("tips", [])
            if not any(t.get("k") == k for t in tl):
                tl.insert(0, {"k": k, "v": v})
    hp.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> int:
    fix_coupons_page()
    fix_guides()
    print("누락:", len(misses))
    for m in misses:
        print("  -", m)
    return 1 if misses else 0


if __name__ == "__main__":
    raise SystemExit(main())
