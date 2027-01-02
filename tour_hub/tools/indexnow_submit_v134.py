#!/usr/bin/env python3
"""v134 IndexNow 전수 제출 (100개 단위 배치).

    python3 tools/indexnow_submit_v134.py

배포가 끝난 뒤에만 실행한다(키 파일이 라이브에서 200이어야 유효).
결과는 trippick_repo/v134_shots/indexnow_result.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v134_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
cfg = json.loads((ROOT / "data" / "indexnow.json").read_text(encoding="utf-8"))
KEY = cfg["key"]
ENDPOINT = cfg.get("endpoint") or "https://api.indexnow.org/indexnow"
UA = "Mozilla/5.0 (trippick-indexnow)"


def fetch_sitemap() -> list[str]:
    req = urllib.request.Request(f"{SITE}/sitemap.xml", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        xml = r.read().decode("utf-8")
    return re.findall(r"<loc>([^<]+)</loc>", xml)


def main() -> int:
    urls = fetch_sitemap()
    print(f"IndexNow 대상 {len(urls)} URL · key {KEY[:8]}…")
    if len(urls) != 613:
        print(f"  ! 사이트맵 {len(urls)} URL — 613 반영 대기")
    results = []
    for i in range(0, len(urls), 100):
        batch = urls[i:i + 100]
        payload = json.dumps({
            "host": cfg.get("host") or "trippick.pages.dev",
            "key": KEY,
            "keyLocation": f"{SITE}/{KEY}.txt",
            "urlList": batch,
        }, ensure_ascii=False).encode("utf-8")
        code = None
        body = ""
        for attempt in range(3):
            req = urllib.request.Request(ENDPOINT, data=payload, method="POST", headers={
                "Content-Type": "application/json; charset=utf-8", "User-Agent": UA})
            try:
                with urllib.request.urlopen(req, timeout=40) as r:
                    code = r.status
                    body = r.read(300).decode("utf-8", "ignore")
            except urllib.error.HTTPError as e:
                code = e.code
                body = e.read(300).decode("utf-8", "ignore")
            except Exception as e:
                code = "ERR"
                body = str(e)[:200]
            if code in (200, 202):
                break
            time.sleep(4)
        results.append({"batch": i // 100 + 1, "count": len(batch), "status": code, "body": body[:120]})
        print(f"  배치 {i // 100 + 1}: {len(batch)} URL → {code} {body[:60]}")
        time.sleep(2)
    ok = all(r["status"] in (200, 202) for r in results)
    (OUT / "indexnow_result.json").write_text(
        json.dumps({"total": len(urls), "batches": results, "ok": ok}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(f"[indexnow] {len(urls)} URL · 배치 {len(results)} · {'성공' if ok else '일부 실패'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
