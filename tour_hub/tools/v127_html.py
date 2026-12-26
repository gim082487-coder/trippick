#!/usr/bin/env python3
"""v127 가이드 HTML 공통 조각 — 표(tb)·요약상자(note)·제휴 링크(aff)·검색형 트립닷컴 링크."""
from __future__ import annotations

from urllib.parse import quote

AFF = "https://link.coupang.com/a/"
PASSPORT = AFF + "iKiP8FH93s"      # RFID 여권지갑
ADAPTER = AFF + "iKiDFEr6wm"       # 5포트 멀티어댑터
POWER = AFF + "iKiLyrquui"         # 10,000mAh 보조배터리
UMBRELLA = AFF + "iNuTVziXcq"      # 접이식 우산
DRYPACK = AFF + "iNuVwhnQY0"       # IPX8 방수팩
PILLOW = AFF + "iKiNv5XIMC"        # 메모리폼 목베개
CARRYON = AFF + "iKiHMeYyES"       # 20인치 기내용 캐리어
SCALE = AFF + "iNuOrg1BqC"         # 휴대용 손저울
POUCH = AFF + "iKiJGbykx2"         # 압축 파우치 5종

TRIP = "Allianceid=11407530&amp;SID=336341874"


def flight(slug: str, code_to: str, sub: str) -> str:
    return (f"https://kr.trip.com/flights/Seoul-to-{slug}/tickets-SEL-{code_to}"
            f"?flighttype=S&amp;dcity=SEL&amp;acity={code_to}&amp;{TRIP}"
            f"&amp;trip_sub1={sub}&amp;trip_sub3=D21275837")


def hotel_kw(name: str, sub: str) -> str:
    q = quote(name)
    return (f"https://kr.trip.com/hotels/list?keyword={q}&amp;{TRIP}"
            f"&amp;trip_sub1={sub}&amp;trip_sub3=D21372570")


def ttd_kw(name: str, sub: str) -> str:
    q = quote(name)
    return (f"https://kr.trip.com/things-to-do/list?searchkey={q}&amp;searchtype=1&amp;{TRIP}"
            f"&amp;trip_sub1={sub}&amp;trip_sub3=D21303312")


def transfer(iata: str, sub: str) -> str:
    return (f"https://kr.trip.com/airport-transfers/airport-{iata}/?{TRIP}"
            f"&amp;trip_sub1={sub}&amp;trip_sub3=D21303312")


def klook_esim(query: str) -> str:
    return f"https://www.klook.com/ko/search/result/?query={query}&amp;aid=144067"


def aff(url: str, text: str, cls: str = "gact-link") -> str:
    return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener sponsored">{text}</a>'


def _th(h: str) -> str:
    cls = ' class="num"' if h.startswith("#") else ""
    return f'<th{cls}>{h.lstrip("#")}</th>'


def tb(title: str, meta: str, head: list[str], rows: list[list[str]]) -> str:
    """head: ['항목', '가격', ...]. cell 앞에 '#' 을 붙이면 class="num" 우측 정렬."""
    th = "".join(_th(h) for h in head)
    body = []
    for r in rows:
        tds = []
        for c in r:
            if c.startswith("#"):
                tds.append(f'<td class="num">{c[1:]}</td>')
            else:
                tds.append(f"<td>{c}</td>")
        body.append("        <tr>" + "".join(tds) + "</tr>")
    return ('<div class="tb">\n'
            f'  <div class="tb-h"><b>{title}</b><span>{meta}</span></div>\n'
            '  <div class="tb-scroll">\n'
            '    <table>\n'
            f'      <thead><tr>{th}</tr></thead>\n'
            '      <tbody>\n' + "\n".join(body) + "\n      </tbody>\n"
            '    </table>\n  </div>\n</div>')


def note(lb: str, para: str, cls: str = "note") -> str:
    return f'<div class="{cls}"><span class="lb">{lb}</span>\n<p>{para}</p>\n</div>'
