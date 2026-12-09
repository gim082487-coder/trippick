#!/usr/bin/env python3
"""v106 라이브 확인 — 사이트맵 472 URL 전수 HTTP 200 + 중복 0 + sitemap-guides 420.

    python3 tools/live_check_v106.py
"""
from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path

SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-livecheck)"
OUT = Path("/workspace/trippick_repo/v106_shots")
OUT.mkdir(exist_ok=True)


def get(url: str, timeout: int = 30):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:  # noqa: BLE001
        return "ERR", str(e)[:80]


def main() -> int:
    code, xml = get(f"{SITE}/sitemap.xml", 60)
    locs = re.findall(r"<loc>([^<]+)</loc>", xml)
    print(f"sitemap.xml {code} · {len(locs)} URL · 중복 {len(locs) - len(set(locs))}")
    gcode, gxml = get(f"{SITE}/sitemap-guides.xml", 60)
    print(f"sitemap-guides {gcode} · {len(re.findall(r'<loc>', gxml))} URL")
    bad = []
    for i, u in enumerate(locs, 1):
        c, _ = get(u)
        if c != 200:
            bad.append((c, u))
        if i % 100 == 0:
            print(f"  … {i}/{len(locs)} · 실패 {len(bad)}")
    print(f"실패 {len(bad)}건")
    for b in bad[:10]:
        print("  -", b)
    res = {"sitemap": code, "urls": len(locs), "dups": len(locs) - len(set(locs)),
           "guides_xml": len(re.findall(r"<loc>", gxml)), "bad": bad}
    (OUT / "live_check.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0 if not bad and len(locs) == 472 else 1


if __name__ == "__main__":
    raise SystemExit(main())
