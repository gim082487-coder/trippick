#!/usr/bin/env python3
"""v74 — 신규 숙소 7지역(28곳)을 해당 가이드 본문 표 + /stays 앵커로 연결하고,
v73 후속(교토·두바이) 숙소 표도 본문에 붙인다.

    python3 tools/apply_v74_stay_links.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
G = ROOT / "content" / "guides"

# 가이드 slug → (stays 지역 id, 표 제목, 넣을 위치 힌트 문장)
TARGETS = {
    "hawaii-oahu-5n7d-course": ("hawaii", "오아후 숙소 4곳 — 와이키키·알라모아나"),
    "hawaii-hyatt-vs-sheraton": ("hawaii", "와이키키 해변 숙소 4곳"),
    "lisbon-porto-4n5d-course": ("lisbon", "리스본 숙소 4곳 — 바이샤·아헤이루"),
    "munich-neuschwanstein-salzburg-course": ("munich", "뮌헨 숙소 4곳 — 중앙역·테레지엔비제"),
    "eastern-europe-prague-vienna-budapest": ("prague", "프라하 숙소 4곳 — 구시가·홀레쇼비체"),
    "turkey-istanbul-cappadocia-guide": ("istanbul", "이스탄불 숙소 4곳 — 술탄아흐메트·탁심"),
    "goldcoast-brisbane-4n5d-course": ("goldcoast", "골드코스트 숙소 4곳 — 서퍼스·브로드비치"),
    "beijing-3n4d-course": ("beijing", "베이징 숙소 4곳 — 둥청·왕푸징"),
    "kyoto-2n3d-course-budget": ("kyoto", "교토 숙소 4곳 — 교토역·기온"),
    "dubai-stopover-3n4d-guide": ("dubai", "두바이 숙소 4곳 — 다운타운·마리나"),
}


def main() -> int:
    stays = json.loads((D / "stays.json").read_text(encoding="utf-8"))
    regions = {r["id"]: r for r in stays["regions"]}
    hotels = stays["hotels"]
    done = []
    for slug, (rid, title) in TARGETS.items():
        p = G / f"{slug}.html"
        if not p.exists():
            print("  ! no body", slug)
            continue
        body = p.read_text(encoding="utf-8")
        if f"stays.html#{rid}" in body:
            print("  = already", slug)
            continue
        r = regions[rid]
        hs = sorted([h for h in hotels if h["region"] == rid], key=lambda h: -(h["score"] or 0))[:4]
        rows = "\n".join(
            f'        <tr><td><a class="gact-link" href="{h["url"]}" target="_blank" rel="noopener sponsored">'
            f'{h["name"]}</a></td><td>{h["price"]:,}원</td><td>{h["score"]} · 리뷰 {h["reviews"]:,}개</td>'
            f'<td>{h["zone"]}</td></tr>'
            for h in hs)
        block = f'''<div class="tb">
  <div class="tb-h"><b>{title}</b><span>트립닷컴 2026-12-10~11 · 2인 · {r["name"]} 전체 {r["count"]}곳</span></div>
  <div class="tb-scroll">
    <table>
      <thead><tr><th>숙소</th><th>1박(2인)</th><th>평점·리뷰</th><th>위치</th></tr></thead>
      <tbody>
{rows}
      </tbody>
    </table>
  </div>
</div>

<p><a href="../stays.html#{rid}">{r["name"]} 숙소 {r["count"]}곳 — 평점·리뷰·1박 최저가를 한 표에서 비교</a> · <a href="{r["listUrl"]}" target="_blank" rel="noopener sponsored">트립닷컴 {r["name"]} 호텔 전체</a></p>

'''
        marker = None
        i = body.find('<h2 id="link"')
        if i > 0:
            marker = i
        else:
            j = body.find(f'<b>{r["name"]} 예약·준비 링크')
            if j > 0:                       # 링크 표(.tb) 바깥으로 올라가 그 앞에 넣는다
                k = body.rfind('<div class="tb">', 0, j)
                marker = k if k > 0 else j
        if marker is None:
            m = re.search(r'<h2[^>]*id="faq"[^>]*>', body)
            marker = m.start() if m else None
        if marker is None and "<!-- @FAQ -->" in body:
            marker = body.index("<!-- @FAQ -->")
        if marker is None:
            body = body.rstrip() + "\n\n" + block
        else:
            body = body[:marker] + block + body[marker:]
        p.write_text(body, encoding="utf-8")
        done.append(slug)
        print("  +", slug, rid, len(hs))

    # guide_extra stayRegions
    gx_path = D / "guide_extra.json"
    gx = json.loads(gx_path.read_text(encoding="utf-8"))
    for slug, (rid, _t) in TARGETS.items():
        node = gx["guides"].setdefault(slug, {})
        cur = node.get("stayRegions") or []
        if rid not in cur:
            node["stayRegions"] = [rid] + [x for x in cur if x != rid]
    gx_path.write_text(json.dumps(gx, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"[v74] stay tables {len(done)} · guide_extra stayRegions 갱신")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
