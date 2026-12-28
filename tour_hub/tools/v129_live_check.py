#!/usr/bin/env python3
"""v129 라이브 확인 — 사이트맵 588 URL 전수 200, 신규 5편, /phuquoc 허브·푸꾸옥 백로그 정비, link_boost 카드, ads.txt·사이트맵 헤더.

    python3 tools/v129_live_check.py

결과는 trippick_repo/v129_shots/live_check.json 에 남긴다.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "v129_shots"
OUT.mkdir(exist_ok=True)
SITE = "https://trippick.pages.dev"
UA = "Mozilla/5.0 (trippick-live-check)"
NEW = [
    "china-chongqing-3n4d-guide",
    "australia-tasmania-hobart-cradle-4n5d-guide",
    "palau-koror-rock-islands-4n5d-guide",
    "namibia-windhoek-sossusvlei-etosha-6n8d-guide",
    "montenegro-kotor-budva-durmitor-4n5d-guide",
]
fails: list[str] = []


def get(url: str, tries: int = 3) -> tuple[int, str]:
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read().decode("utf-8", "ignore")
        except urllib.error.HTTPError as e:
            return e.code, e.read(500).decode("utf-8", "ignore")
        except Exception:
            if i == tries - 1:
                return 0, ""
            time.sleep(2)
    return 0, ""


def head(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return {k.lower(): v for k, v in r.headers.items()}


def check(ok: bool, msg: str) -> None:
    print(("  ✅ " if ok else "  ❌ ") + msg)
    if not ok:
        fails.append(msg)


def main() -> int:
    print("[1] 사이트맵 반영 대기·전수")
    urls: list[str] = []
    for i in range(45):
        code, xml = get(f"{SITE}/sitemap.xml")
        urls = re.findall(r"<loc>([^<]+)</loc>", xml)
        if len(urls) == 588:
            break
        print(f"  … sitemap {len(urls)} URL (기대 588) — 20초 대기 ({i + 1}/45)")
        time.sleep(20)
    check(len(urls) == 588 and len(set(urls)) == 588,
          f"sitemap {len(urls)} URL (기대 588, 중복 {len(urls) - len(set(urls))})")
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=12) as pool:
        res = list(pool.map(lambda u: (u, get(u, tries=2)[0]), urls))
    bad = [(u, c) for u, c in res if c != 200]
    check(not bad, f"전수 HTTP 200 (실패 {len(bad)} {bad[:3]})")

    print("[2] 사이트맵·ads.txt·robots 헤더")
    for name in ("sitemap-index.xml", "sitemap.xml", "sitemap-guides.xml", "sitemap-hubs.xml", "sitemap-core.xml"):
        try:
            h = head(f"{SITE}/{name}")
            check("x-robots-tag" not in h and "xml" in h.get("content-type", ""), f"/{name} {h.get('content-type')} · X-Robots-Tag 없음")
        except Exception as e:
            check(False, f"/{name} 헤더 확인 실패 {e}")
    try:
        h = head(f"{SITE}/ads.txt")
        req = urllib.request.Request(f"{SITE}/ads.txt", headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read().decode("utf-8", "ignore")
        check("google.com, pub-9563082990728787, DIRECT, f08c47fec0942fa0" in body and "text/plain" in h.get("content-type", ""),
              f"/ads.txt {len(body)}B · {h.get('content-type')}")
    except Exception as e:
        check(False, f"/ads.txt 실패 {e}")
    try:
        h = head(f"{SITE}/robots.txt")
        check("text/plain" in h.get("content-type", ""), f"/robots.txt {h.get('content-type')}")
    except Exception as e:
        check(False, f"/robots.txt 실패 {e}")
    try:
        h = head(f"{SITE}/")
        check(h.get("x-robots-tag") == "index, follow", "홈 X-Robots-Tag: index, follow 유지")
    except Exception as e:
        check(False, f"홈 헤더 확인 실패 {e}")

    print("[3] 신규 5편·/phuquoc 허브·푸꾸옥 백로그")
    for s in NEW:
        c, body = get(f"{SITE}/guides/{s}")
        check(c == 200 and len(body) > 50000, f"/guides/{s} {c} · {len(body.encode()):,}B")
        check(f"{SITE}/guides/{s}" in "\n".join(urls), f"{s} 사이트맵 포함")
    c, hub = get(f"{SITE}/phuquoc")
    check(c == 200 and len(hub.encode()) > 50000, f"/phuquoc {c} · {len(hub.encode()):,}B")
    for tok in ("푸꾸옥 3숫자", "850,000동(43,775원)", "950,000동(48,925원)", "1,500,000동(77,250원)",
                "그랩 12만~20만 동", "택시 18만~22만 동", "공항버스 11번 50,000동",
                "빈버스 17·19번", "유료 셔틀 100,000동", "분꾸어이", "빈산 씨푸드", "라코이",
                "카이호안", "피시소스", "심 와인", "캐슈넛", "2026년 12월 28일 확인"):
        check(tok in hub, f"/phuquoc 라이브 문구 {tok}")
    check("다음 업데이트에" not in hub, "/phuquoc 옛 임시 문구 없음")

    c, gw = get(f"{SITE}/guides/phu-quoc-grand-world-kiss-of-the-sea-guide")
    for tok in ("850,000동", "무비자 45일", "30일 무비자 특례", "유료 셔틀", "빈버스 17·19번", "09:00~11:30", "13:30~17:00"):
        check(tok in gw, f"그랜드월드 라이브 {tok}")
    check(all(x not in gw for x in ("650,000", "혼톰", "혼똔", "비자 없이 30일까지")), "그랜드월드 옛 값 없음")

    c, ht = get(f"{SITE}/guides/vietnam-phu-quoc-hon-thom-safari-guide")
    for tok in ("혼똠", "1,700,000동", "15:00 이후 입장이 막힙니다", "15~25분", "09:00~11:30"):
        check(tok in ht, f"혼똠 가이드 라이브 {tok}")
    check(all(x not in ht for x in ("혼똔", "2,040,000", "15~20분")), "혼똠 가이드 옛 값 없음")

    c, c3 = get(f"{SITE}/guides/phu-quoc-3n4d-4n5d-course")
    for tok in ("09:00~11:30, 13:30~17:00", "15~25분", "빈버스(VinBus 17·19번)", "20,000~50,000동", "15:00 이후 입장이 막힙니다"):
        check(tok in c3, f"3박4일 라이브 {tok}")
    check(all(x not in c3 for x in ("09:30~11:30", "09:30 구간", "10~15분", "빈버스 무료")), "3박4일 옛 값 없음")

    c, c4 = get(f"{SITE}/guides/vietnam-4cities-comparison-guide")
    check("15~25분" in c4 and "빈버스 17·19번" in c4 and "10~15분" not in c4, "4도시 라이브 정비")

    print("[4] 홈·가이드 목록·/prep")
    c, home = get(f"{SITE}/")
    check("534편" in home, "홈 ‘가이드 534편’ 표기")
    c, gidx = get(f"{SITE}/guides/")
    check("534편" in gidx, "/guides/ 534편 표기")
    c, prep = get(f"{SITE}/prep")
    check(c == 200 and all(s in prep for s in NEW), "/prep 에 신규 5편 링크")

    print("[5] 신규 5편 수치 라이브")
    checks = {
        NEW[0]: ["무비자 30일", "CA440", "472,272원", "6~8위안", "45~55위안", "홍야동", "18:30~23:00",
                 "편도 30위안", "128~138위안", "125위안", "85위안", "100위안", "11.7℃", "1,679,768", "약 168만 원"],
        NEW[1]: ["ETA", "A$20", "943,220원", "SkyBus", "A$52~65", "98.35", "30.70", "A$55", "A$45", "A$32",
                 "67.30", "21.0℃", "53.7mm", "4,025,483", "약 403만 원"],
        NEW[2]: ["Palau Entry Form", "Palau Pledge", "PPEF $100", "중화항공", "97만 8천 원", "$30", "$50",
                 "$100", "$130~140", "$140~156", "$192.50~220", "30.7℃", "300mm", "4,589,339", "약 459만 원"],
        NEW[3]: ["NAD 1,600", "120,418원", "20시간 10분", "1,533,281원", "NAD 280", "NAD 620", "NAD 250~260",
                 "NAD 3,095", "NAD 1,122", "NAD 26.08", "32.8℃", "6,592,623", "약 659만 원"],
        NEW[4]: ["무비자 90일", "819,323원", "1,097,600원", "€30", "€15", "€5", "€20", "€1", "287mm",
                 "12.1℃", "−6.0℃", "7,143원", "3,586,628", "약 359만 원"],
    }
    for s, keys in checks.items():
        c, body = get(f"{SITE}/guides/{s}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{s[:36]} 라이브 문구 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    print("[6] link_boost 카드 라이브")
    boost = {
        "guilin-yangshuo-longji-3n4d-guide": ["이 주제 더 보기", NEW[0]],
        "cairns-great-barrier-reef-kuranda-3n4d-guide": ["이 주제 더 보기", NEW[1], NEW[2]],
        "krabi-3n4d-guide": ["이 주제 더 보기", NEW[2]],
        "hotel-loyalty-points-free-night-guide": ["이 주제 더 보기", NEW[3], NEW[4]],
        "edinburgh-scotland-highlands-3n4d-guide": ["이 주제 더 보기", NEW[4]],
        NEW[0]: ["이 주제 더 보기", "china-yunnan-lijiang-dali-4n5d-guide"],
        NEW[1]: ["이 주제 더 보기", "sydney-4n5d-course"],
        NEW[2]: ["이 주제 더 보기", "guam-4n5d-course"],
        NEW[3]: ["이 주제 더 보기", "kenya-masai-mara-safari-6n8d-guide"],
        NEW[4]: ["이 주제 더 보기", "dubrovnik-split-plitvice-croatia-course"],
    }
    for src, keys in boost.items():
        c, body = get(f"{SITE}/guides/{src}")
        miss = [k for k in keys if k not in body]
        check(c == 200 and not miss, f"{src[:40]} → 카드 {len(keys) - len(miss)}/{len(keys)} {miss[:2]}")

    (OUT / "live_check.json").write_text(
        json.dumps({"fails": fails, "urls": len(urls)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print()
    if fails:
        print(f"[v129_live_check] 실패 {len(fails)}건")
        for f in fails:
            print("  -", f)
        raise SystemExit(1)
    print("[v129_live_check] PASS — 588 URL 전부 200 · 사이트맵·ads.txt 헤더 정상 · 신규 5편·푸꾸옥 정비·link_boost 반영")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
