#!/usr/bin/env python3
"""v95 공통 — 가이드 본문 렌더러·링크 표 생성 (v93 계승).

스펙 형식(각 배치 파일의 SPECS):
{
  "slug": str, "meta": {...guides.json 항목...},
  "extra": {...guide_extra 항목...},
  "body": [("p", "문단"), ("h2", "id", "제목"),
           ("t", "표제목", "기준·출처", ["헤더", ...], [["셀", ...], ...]),
           ("ul", ["항목", ...])],
  "links": ["flight:TYO", "hotel:228", "tour:tk_g", "klook:시부야 스카이 입장권", ...],
}
"""
from __future__ import annotations

import html
import json
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AFF = "target=\"_blank\" rel=\"noopener sponsored\""
DATE = "2026-12-06"

FLIGHTS = {
    "TYO": ("도쿄", "Tokyo", "TYO", "2시간 15분"),
    "OSA": ("오사카", "Osaka", "OSA", "1시간 35분"),
    "FUK": ("후쿠오카", "Fukuoka", "FUK", "1시간 25분"),
    "OKA": ("오키나와", "Okinawa", "OKA", "2시간 20분"),
    "CTS": ("삿포로", "Sapporo", "CTS", "2시간 40분"),
    "NGO": ("나고야", "Nagoya", "NGO", "1시간 45분"),
    "TPE": ("타이베이", "Taipei", "TPE", "2시간 30분"),
    "HKG": ("홍콩", "Hong-Kong", "HKG", "3시간 45분"),
    "MFM": ("마카오", "Macau", "MFM", "3시간 50분"),
    "BKK": ("방콕", "Bangkok", "BKK", "5시간 50분"),
    "CNX": ("치앙마이", "Chiang-Mai", "CNX", "5시간 30분"),
    "DAD": ("다낭", "Da-Nang", "DAD", "4시간 40분"),
    "CXR": ("나트랑", "Nha-Trang", "CXR", "5시간 10분"),
    "PQC": ("푸꾸옥", "Phu-Quoc", "PQC", "5시간 40분"),
    "SIN": ("싱가포르", "Singapore", "SIN", "6시간 20분"),
    "DPS": ("발리", "Bali", "DPS", "7시간"),
    "CDG": ("파리", "Paris", "CDG", "14시간 30분"),
    "FCO": ("로마", "Rome", "FCO", "12시간 50분"),
    "AMS": ("암스테르담", "Amsterdam", "AMS", "14시간 20분"),
    "LHR": ("런던", "London", "LHR", "14시간 40분"),
    "BCN": ("바르셀로나", "Barcelona", "BCN", "15시간"),
    "FLR": ("피렌체", "Florence", "FLR", "16시간"),
    "ZRH": ("취리히", "Zurich", "ZRH", "14시간"),
    "JFK": ("뉴욕", "New-York", "JFK", "14시간 20분"),
    "SYD": ("시드니", "Sydney", "SYD", "10시간 30분"),
    "GUM": ("괌", "Guam", "GUM", "4시간 30분"),
    "HNL": ("호놀룰루", "Honolulu", "HNL", "9시간"),
    "CJU": ("제주", "Jeju", "CJU", "1시간 10분"),
}

HOTELS = {
    "tokyo": 228, "osaka": 219, "fukuoka": 248, "okinawa": 92573, "sapporo": 641,
    "nagoya": 360, "taipei": 617, "hongkong": 58, "macau": 59, "bangkok": 359,
    "chiangmai": 623, "danang": 1356, "nhatrang": 1777, "singapore": 73, "bali": 723,
    "paris": 192, "london": 338, "barcelona": 40795, "newyork": 633, "jeju": 737,
    "incheon": 410, "kyoto": 734, "rome": 343, "sydney": 501, "hawaii": 757,
    "guam": 753, "seoul": 274, "busan": 253, "zurich": 434, "amsterdam": 176,
}
HOTEL_NAMES = {
    "tokyo": "도쿄 호텔", "osaka": "오사카 호텔", "fukuoka": "하카타·텐진 호텔",
    "okinawa": "나하 호텔", "sapporo": "삿포로 호텔", "nagoya": "나고야역 호텔",
    "taipei": "시먼·타이베이역 호텔", "hongkong": "홍콩 호텔", "macau": "코타이 호텔",
    "bangkok": "방콕 호텔", "chiangmai": "치앙마이 호텔", "danang": "다낭 호텔",
    "nhatrang": "나트랑 호텔", "singapore": "싱가포르 호텔", "bali": "발리 호텔",
    "paris": "파리 호텔", "london": "런던 호텔", "barcelona": "바르셀로나 호텔",
    "newyork": "뉴욕 호텔", "jeju": "제주 호텔", "incheon": "인천공항 호텔",
    "kyoto": "교토 호텔", "rome": "로마 호텔", "sydney": "시드니 호텔",
    "hawaii": "와이키키 호텔", "guam": "괌 호텔", "seoul": "서울 호텔", "busan": "부산 호텔",
    "zurich": "취리히 호텔", "amsterdam": "암스테르담 호텔",
}

COUPANG = {
    "adapter": ("해외 멀티어댑터", "https://link.coupang.com/a/iKiDFEr6wm", "5포트·12,900원"),
    "powerbank": ("10,000mAh 보조배터리", "https://link.coupang.com/a/iKiLyrquui", "기내 반입"),
    "umbrella": ("3단 경량 우산", "https://link.coupang.com/a/iNuTVziXcq", "비 오는 날"),
    "waterproof": ("IPX8 방수팩", "https://link.coupang.com/a/iNuVwhnQY0", "물놀이·우천"),
    "neckpillow": ("메모리폼 목베개", "https://link.coupang.com/a/iKiNv5XIMC", "장거리 비행"),
    "carrier": ("기내용 20인치 캐리어", "https://link.coupang.com/a/iKiHMeYyES", "기내 반입"),
    "passport": ("RFID 여권지갑", "https://link.coupang.com/a/iKiP8FH93s", "여권·카드"),
    "pouch": ("압축 파우치 5종", "https://link.coupang.com/a/iKiJGbykx2", "짐 줄이기"),
}

# 내부 상품(투어·필수품)은 JSON에서 읽는다.
_tours = {t["id"]: t for t in json.loads(
    (ROOT / "data" / "tours.json").read_text(encoding="utf-8"))["tours"]}
_ess = {e["id"]: e for e in json.loads(
    (ROOT / "data" / "essentials.json").read_text(encoding="utf-8"))["products"]}

# 본문에서 자주 쓰는 필수품을 coupang: 키로도 쓸 수 있게 연결한다.
for _key, _id in {
    "sleepmask": "cp-sleepmask-slipfit",
    "earbuds": "cp-earbuds-airpods-pro3",
    "luggagescale": "cp-luggagescale-homeplanet",
    "compress": "cp-compress-urbantrip",
    "washbag": "cp-washbag-bromi",
}.items():
    _e = _ess.get(_id)
    if _e:
        COUPANG[_key] = (_e["categoryLabel"], _e.get("naverMe") or COUPANG["adapter"][1],
                         f"{_e['price']:,}원")


def link_row(spec: str) -> tuple[str, str, str]:
    kind, _, val = spec.partition(":")
    if kind == "flight":
        kr, en, code, dur = FLIGHTS[val]
        url = (f"https://kr.trip.com/flights/Seoul-to-{en}/tickets-SEL-{code}"
               f"?flighttype=S&dcity=SEL&acity={code}&Allianceid=11407530&SID=336341874"
               f"&trip_sub1=v95_{val.lower()}_flight&trip_sub3=D21275837")
        return (f"인천–{kr} 항공권", url, dur)
    if kind == "hotel":
        cid = HOTELS[val]
        url = (f"https://kr.trip.com/hotels/list?city={cid}&Allianceid=11407530"
               f"&SID=336341874&trip_sub1=v95_{val}_hotel&trip_sub3=D21372570")
        return (HOTEL_NAMES[val], url, "역·해변 도보 기준")
    if kind == "tour":
        t = _tours[val]
        return (t["title"].split("(")[0].strip()[:34], t["url"],
                f"{t['sale']:,}원·{t.get('duration', '')}")
    if kind == "klook":
        q = urllib.parse.quote(val)
        url = f"https://www.klook.com/ko/search/result/?query={q}&aid=144067"
        return (val, url, "클룩 즉시 확정")
    if kind == "coupang":
        label, url, note = COUPANG[val]
        return (label, url, note)
    if kind == "ess":
        e = _ess[val]
        url = e.get("naverMe") or "https://link.coupang.com/a/iKiDFEr6wm"
        return (e["categoryLabel"], url, f"{e['price']:,}원")
    raise ValueError(spec)


def A(spec: str, label: str) -> str:
    """본문 인라인 제휴 링크(rel=sponsored, 새 창)."""
    _, url, _ = link_row(spec)
    return (f'<a class="gact-link" href="{html.escape(url, quote=True)}" {AFF}>'
            f"{esc_plain(label)}</a>")


def L(url: str, label: str) -> str:
    """공식 사이트 등 비제휴 안내 링크."""
    return (f'<a href="{html.escape(url, quote=True)}" target="_blank" '
            f'rel="noopener"> {esc_plain(label)}</a>')


def link_table(links: list[str], note: str | None = None) -> str:
    rows = []
    for spec in links:
        label, url, memo = link_row(spec)
        rows.append(f'<tr><td>{esc_plain(label)}</td><td><a class="gact-link" '
                    f'href="{html.escape(url, quote=True)}" {AFF}>{esc_plain(label)}</a>'
                    f'</td><td>{esc_plain(memo)}</td></tr>')
    return table("예약·비교 링크", note or f"트립닷컴·클룩·쿠팡 · {DATE} 확인",
                 ["항목", "링크", "메모"], rows, raw=True)


def esc_plain(s: str) -> str:
    return html.escape(str(s), quote=False)


def table(caption: str, note: str, head: list[str], rows: list[str] | list[list[str]],
          raw: bool = False) -> str:
    th = "".join(f"<th>{h}</th>" for h in head)
    trs = []
    for r in rows:
        if raw:
            trs.append(f"        {r}")
        else:
            cells = ""
            for i, c in enumerate(r):
                cls = ' class="num"' if (i and _num(c)) else ""
                cells += f"<td{cls}>{c}</td>"
            trs.append(f"        <tr>{cells}</tr>")
    body = "\n".join(trs)
    return f"""<div class="tb">
  <div class="tb-h"><b>{caption}</b><span>{note}</span></div>
  <div class="tb-scroll">
    <table>
      <thead><tr>{th}</tr></thead>
      <tbody>
{body}
      </tbody>
    </table>
  </div>
</div>"""


def _num(s: str) -> bool:
    import re
    return bool(re.fullmatch(r"[0-9,\.~%원엔달러유로바트동대만프랑파운드약 ]+", str(s)))


def render_body(spec: dict) -> str:
    out: list[str] = []
    for blk in spec["body"]:
        kind = blk[0]
        if kind == "p":
            out.append(f"<p>{blk[1]}</p>")
        elif kind == "h2":
            out.append(f'<h2 id="{blk[1]}">{blk[2]}</h2>')
        elif kind == "t":
            _, cap, note, head, rows = blk
            out.append(table(cap, note, head, rows))
        elif kind == "ul":
            items = "".join(f"<li>{x}</li>" for x in blk[1])
            out.append(f"<ul>{items}</ul>")
    if spec.get("links"):
        out.append("<h2 id=\"link\">예약·비교 링크</h2>")
        out.append(link_table(spec["links"], spec.get("linkNote")))
    out.append("<!-- @FAQ -->")
    return "\n\n".join(out) + "\n"


def text_len(body_html: str) -> int:
    import re
    return len(re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", body_html)))
