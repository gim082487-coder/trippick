#!/usr/bin/env python3
"""v105 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v105_images.py            # 전체 5편
    python3 tools/v105_images.py one <slug> # 한 편만

크레딧은 data/photo_credits.json `v105/<slug>` 에 남긴다(tools/v105_credits.json 도 함께).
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
SRC = ROOT / "images" / "v105_src"
DEST = ROOT / "images" / "v105"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")
API = "https://commons.wikimedia.org/w/api.php"
UA = "trippick-guide-builder/1.0 (contact: gim082487@gmail.com)"

JOBS = [
    ("nagasaki-2n3d-tram-hashima-guide",
     "Nagasaki, viewed from Mount Inasayama; January 2013.jpg",
     "이나사산에서 내려다본 나가사키 야경", "트립픽 · 나가사키",
     "나가사키 2박3일", "전차 150엔·군함도",
     "글러버 1,300엔 · 직항 주 4회  |  2026.12", 0.5,
     "v105-nagasaki-og.jpg"),
    ("ishigaki-miyakojima-4n5d-guide",
     "Kabira Bay Ishigaki Island40bs3s4592.jpg",
     "이시가키 카비라만", "트립픽 · 야에야마",
     "이시가키·미야코지마", "4박5일 두 섬",
     "직항 2시간 40분 · 카비라만 2,300엔  |  2026.12", 0.5,
     "v105-ishigaki-og.jpg"),
    ("uzbekistan-tashkent-samarkand-bukhara-5n6d-guide",
     "Registan square 2014.JPG",
     "사마르칸트 레기스탄 광장", "트립픽 · 우즈베키스탄",
     "우즈베키스탄 5박6일", "실크로드 세 도시",
     "아프로시욥 311,000솜 · 무비자 30일  |  2026.12", 0.5,
     "v105-uzbek-og.jpg"),
    ("nordic-copenhagen-stockholm-6n8d-guide",
     "Nyhavn winter 2026 1.jpg",
     "겨울 뉘하운", "트립픽 · 북유럽",
     "코펜하겐·스톡홀름", "6박8일 두 수도",
     "SJ 5시간 35분 · 바사 195 SEK  |  2026.12", 0.5,
     "v105-nordic-og.jpg"),
    ("overseas-rental-car-deposit-insurance-guide",
     "The Hertz Corporation Airport Car Rental Counter Charleston AutoRentals.jpg",
     "공항 렌터카 카운터", "트립픽 · 렌터카",
     "해외 렌터카", "보증금·면책보험",
     "독일 +300유로 · 일본 0엔 · 면책 1,100엔  |  2026.12", 0.5,
     "v105-rental-og.jpg"),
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
    DEST.mkdir(parents=True, exist_ok=True)
    hero = crop_ratio(Image.open(src), 1200, 800, top)
    hp = DEST / f"{slug}.jpg"
    hero.save(hp, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        hero.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            DEST / f"{slug}-{w}.webp", "WEBP", quality=78, method=6)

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
    if (ROOT / "tools" / "v105_credits.json").exists():
        out = json.loads((ROOT / "tools" / "v105_credits.json").read_text(encoding="utf-8"))
    for job in jobs:
        hp, ogp, cred, alt = make(job)
        data["photos"][f"v105/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v105_src/{job[0]}.jpg",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v105_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
