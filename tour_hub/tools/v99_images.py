#!/usr/bin/env python3
"""v99 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v99_images.py            # 전체 5편
    python3 tools/v99_images.py one <slug> # 한 편만

크레딧은 data/photo_credits.json `v99/<slug>` 에 남긴다(tools/v99_credits.json 도 함께).
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v99_src"
V99 = ROOT / "images" / "v99"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")
API = "https://commons.wikimedia.org/w/api.php"
UA = "trippick-guide-builder/1.0 (contact: gim082487@gmail.com)"

JOBS = [
    ("eurostar-paris-london-ticket-guide",
     "Eurostar e320 at St. Pancras International 2025-04-06.jpg",
     "런던 세인트판크라스역에 정차한 유로스타 e320", "트립픽 · 유로스타",
     "파리–런던 2시간 16분", "75분 전 도착",
     "스탠더드 €44부터 · 게이트 30분 전  |  2026.12", 0.55,
     "v99-eurostar-og.jpg"),
    ("siem-reap-angkor-wat-3n4d-guide",
     "Angkor Wat at sunrise 3.jpg",
     "앙코르와트 일출", "트립픽 · 앙코르와트",
     "1일권 $37", "일출 05:00",
     "3일권 $62 · 7일 내 사용  |  2026.12", 0.5,
     "v99-angkor-og.jpg"),
    ("rovaniemi-aurora-santa-3n4d-guide",
     "Aurora borealis over Lapland (Unsplash).jpg",
     "라플란드 상공의 오로라", "트립픽 · 라플란드",
     "야간열차 €59", "산타마을 무료",
     "오로라 8월 말~4월 초  |  2026.12", 0.5,
     "v99-aurora-og.jpg"),
    ("athens-santorini-5n7d-guide",
     "Oia, Santorini sunset.jpg",
     "산토리니 이아의 일몰", "트립픽 · 그리스",
     "아크로폴리스 €30", "페리 €46.50",
     "케이블카 €10 · 12월 10~15도  |  2026.12", 0.45,
     "v99-santorini-og.jpg"),
    ("passport-six-month-validity-country-guide",
     "Republic of Korea Passport.png",
     "대한민국 여권 표지", "트립픽 · 여권",
     "6개월? 나라마다", "일본·미국은 없음",
     "입국일 기준 계산  |  2026.12", 0.45,
     "v99-passport-og.jpg"),
]


def api(params: dict) -> dict:
    q = urllib.parse.urlencode(params)
    out = subprocess.run(["curl", "-s", "--max-time", "60", "-A", UA, f"{API}?{q}"],
                         capture_output=True, text=True).stdout
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        return {}


def fetch_source(title: str, dest: Path) -> dict | None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 20000:
        d = api({"action": "query", "titles": f"File:{title}", "prop": "imageinfo",
                 "iiprop": "extmetadata", "format": "json"})
        for p in (d.get("query", {}).get("pages") or {}).values():
            em = ((p.get("imageinfo") or [{}])[0]).get("extmetadata", {})
            return {"license": (em.get("LicenseShortName") or {}).get("value"),
                    "artist": (em.get("Artist") or {}).get("value"), "title": title}
        return {"license": "", "artist": "", "title": title}
    d = api({"action": "query", "titles": f"File:{title}", "prop": "imageinfo",
             "iiprop": "url|size|extmetadata", "iiurlwidth": "1800", "format": "json"})
    pages = (d.get("query", {}).get("pages") or {})
    for p in pages.values():
        ii = (p.get("imageinfo") or [None])[0]
        if not ii:
            continue
        em = ii.get("extmetadata", {})
        url = (ii.get("thumburl") or ii.get("url") or "").split("?")[0]
        url = url.replace("thumb.wikimedia.org", "upload.wikimedia.org")
        subprocess.run(["curl", "-sL", "--max-time", "120", "-A", UA, "-o", str(dest), url],
                       check=False)
        return {
            "license": (em.get("LicenseShortName") or {}).get("value"),
            "artist": (em.get("Artist") or {}).get("value"),
            "title": title,
        }
    return None


def font(path: Path, size: int):
    try:
        return ImageFont.truetype(str(path), size)
    except OSError:
        return ImageFont.load_default()


def crop_ratio(im: Image.Image, tw: int, th: int, top: float = 0.5) -> Image.Image:
    im = ImageOps.exif_transpose(im).convert("RGB")
    target = tw / th
    sw, sh = im.size
    if sw / sh > target:
        nw = int(sh * target)
        left = int((sw - nw) / 2)
        im = im.crop((left, 0, left + nw, sh))
    else:
        nh = int(sw / target)
        top_y = int((sh - nh) * top)
        im = im.crop((0, top_y, sw, top_y + nh))
    return im.resize((tw, th), Image.LANCZOS)


def make(job) -> tuple[Path, Path, str, str]:
    slug, title, alt, kicker, t1, t2, sub, top, ogname = job
    src = SRC / f"{slug}.jpg"
    info = fetch_source(title, src)
    if info is None or not src.exists() or src.stat().st_size < 20000:
        raise RuntimeError(f"사진 없음: {title}")
    V99.mkdir(parents=True, exist_ok=True)
    hero = crop_ratio(Image.open(src), 1200, 800, top)
    hp = V99 / f"{slug}.jpg"
    hero.save(hp, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        hero.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V99 / f"{slug}-{w}.webp", "WEBP", quality=78, method=6)

    W, H = 1200, 630
    img = crop_ratio(Image.open(src), W, H, top)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(shade)
    for x in range(W):
        a = int(210 * max(0.0, 1 - x / (W * 1.12)))
        d.rectangle([x, 0, x + 1, H], fill=(7, 18, 33, a))
    d.rectangle([0, H - 190, W, H], fill=(7, 18, 33, 130))
    img = Image.alpha_composite(img.convert("RGBA"), shade).convert("RGB")
    d = ImageDraw.Draw(img)
    x, y = 68, 140
    d.text((x, y), kicker, font=font(FONT_NOTO, 29), fill=(196, 219, 255))
    y += 62
    d.text((x, y), t1, font=font(FONT_BOLD, 52), fill=(255, 255, 255))
    y += 74
    d.text((x, y), t2, font=font(FONT_BOLD, 52), fill=(255, 255, 255))
    y += 86
    d.text((x, y), sub, font=font(FONT_NOTO, 22), fill=(221, 231, 243))
    d.ellipse([x, H - 74, x + 15, H - 59], fill=(27, 92, 240))
    d.text((x + 26, H - 82), "trippick.pages.dev", font=font(FONT_NOTO, 26), fill=(226, 234, 244))
    OG.mkdir(parents=True, exist_ok=True)
    ogp = OG / ogname
    img.save(ogp, "JPEG", quality=88, optimize=True, progressive=True)

    cred = "사진: Wikimedia Commons"
    if info and info.get("artist"):
        artist = re.sub(r"<[^>]+>", "", info["artist"]).strip()
        artist = re.sub(r"\s+", " ", artist)
        cred = f"사진: {artist} / Wikimedia Commons, {info.get('license') or ''}".strip()
    return hp, ogp, cred, alt


def main() -> int:
    jobs = JOBS
    if len(sys.argv) > 2 and sys.argv[1] == "one":
        jobs = [j for j in JOBS if j[0] == sys.argv[2]]
        if not jobs:
            print("없는 슬러그:", sys.argv[2])
            return 1
    data = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    out = {}
    if (ROOT / "tools" / "v99_credits.json").exists():
        out = json.loads((ROOT / "tools" / "v99_credits.json").read_text(encoding="utf-8"))
    for job in jobs:
        hp, ogp, cred, alt = make(job)
        data["photos"][f"v99/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v99_src/{job[0]}.jpg",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v99_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
