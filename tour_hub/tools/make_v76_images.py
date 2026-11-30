#!/usr/bin/env python3
"""v76 이미지 — 신규 가이드 4편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v76_images.py

사진은 위키미디어 공용(CC BY / CC BY-SA)에서 2026-11-30 내려받아 images/v76_src/에 두었다.
출처·저자는 data/photo_credits.json 의 v76 항목에 기록한다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V76 = ROOT / "images" / "v76"
SRC = ROOT / "images" / "v76_src"
OG = ROOT / "images" / "og"
PICK = Path("/workspace/tmp/v76_img")
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "swiss-travel-pass-vs-half-fare-guide",
        "src": "jungfraujoch.jpg",
        "file": "CH.BE.Grindelwald_2021-04-20_Jungfraujoch_Sphinx-Observatory.jpg",
        "alt": "융프라우요흐 스핑크스 전망대와 아레트 빙하",
        "credit": "사진: Roy Egloff / Wikimedia Commons, CC BY-SA 4.0",
        "url": "https://commons.wikimedia.org/wiki/File:CH.BE.Grindelwald_2021-04-20_Jungfraujoch_Sphinx-Observatory.jpg",
        "og": "v76-swiss-og.jpg", "kicker": "트립픽 · 스위스 패스",
        "title": "트래블 패스 4일 309프랑", "title2": "하프 페어 150프랑",
        "sub": "융프라우 151 vs 112프랑  |  고르너그라트 66  |  2026.11 확인",
    },
    {
        "slug": "kobe-arima-onsen-rokkosan-course",
        "src": "arima.jpg",
        "file": "Arima_Onsen_River_2013.jpg",
        "alt": "아리마온천 유모토 거리와 온천천",
        "credit": "사진: Wpcpey / Wikimedia Commons, CC BY-SA 4.0",
        "url": "https://commons.wikimedia.org/wiki/File:Arima_Onsen_River_2013.jpg",
        "og": "v76-kobe-arima-og.jpg", "kicker": "트립픽 · 고베·아리마",
        "title": "산노미야에서 720엔", "title2": "킨노유 800엔",
        "sub": "2관권 1,200엔  |  롯코-아리마 1,400엔  |  2026.11 확인",
    },
    {
        "slug": "milan-como-verona-course-guide",
        "src": "duomo.jpg",
        "file": "Rooftops_@_Duomo_di_Milano_@_Milan_(50001886228).jpg",
        "alt": "밀라노 두오모 테라스 위 첨탑과 시내",
        "credit": "사진: Guilhem Vellut / Wikimedia Commons, CC BY 2.0",
        "url": "https://commons.wikimedia.org/wiki/File:Rooftops_@_Duomo_di_Milano_@_Milan_(50001886228).jpg",
        "og": "v76-milan-og.jpg", "kicker": "트립픽 · 밀라노·꼬모·베로나",
        "title": "두오모 테라스 16유로", "title2": "최후의 만찬 15유로",
        "sub": "말펜사 15유로  |  꼬모 배 12유로  |  2026.11 확인",
    },
    {
        "slug": "bangkok-ayutthaya-floating-market-guide",
        "src": "ayutthaya.jpg",
        "file": "02d_Wat_Mahathat_(NgnL)-08467.jpg",
        "alt": "아유타야 왓 마하탓 나무뿌리에 감긴 불두",
        "credit": "사진: No(0)GoodNamesLeft / Wikimedia Commons, CC BY-SA 4.0",
        "url": "https://commons.wikimedia.org/wiki/File:02d_Wat_Mahathat_(NgnL)-08467.jpg",
        "og": "v76-ayutthaya-og.jpg", "kicker": "트립픽 · 방콕 근교",
        "title": "아유타야 입장 80바트", "title2": "기차 44바트",
        "sub": "통합권 300바트  |  수상시장 투어 28,043원  |  2026.11 확인",
    },
]


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def crop_ratio(im: Image.Image, tw: int, th: int, top: float = 0.42) -> Image.Image:
    im = ImageOps.exif_transpose(im).convert("RGB")
    target = tw / th
    sw, sh = im.size
    if sw / sh > target:
        nw = int(sh * target)
        im = im.crop(((sw - nw) // 2, 0, (sw + nw) // 2, sh))
    else:
        nh = int(sw / target)
        t = int((sh - nh) * top)
        im = im.crop((0, t, sw, t + nh))
    return im.resize((tw, th), Image.LANCZOS)


def hero(job: dict) -> Path:
    V76.mkdir(parents=True, exist_ok=True)
    im = crop_ratio(Image.open(PICK / job["src"]), 1200, 800, 0.45)
    p = V76 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V76 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6
        )
    return p


def og(job: dict) -> Path:
    W, H = 1200, 630
    img = crop_ratio(Image.open(PICK / job["src"]), W, H, 0.42)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(shade)
    for x in range(W):
        a = int(200 * max(0.0, 1 - x / (W * 1.18)))
        d.rectangle([x, 0, x + 1, H], fill=(7, 18, 33, a))
    d.rectangle([0, H - 190, W, H], fill=(7, 18, 33, 120))
    img = Image.alpha_composite(img.convert("RGBA"), shade).convert("RGB")

    draw = ImageDraw.Draw(img)
    x, y = 68, 150
    draw.text((x, y), job["kicker"], font=font(FONT_NOTO, 30), fill=(196, 219, 255))
    y += 64
    draw.text((x, y), job["title"], font=font(FONT_BOLD, 62), fill=(255, 255, 255))
    y += 86
    draw.text((x, y), job["title2"], font=font(FONT_BOLD, 62), fill=(255, 255, 255))
    y += 98
    draw.text((x, y), job["sub"], font=font(FONT_NOTO, 24), fill=(221, 231, 243))
    draw.ellipse([x, H - 74, x + 15, H - 59], fill=(27, 92, 240))
    draw.text((x + 26, H - 82), "trippick.pages.dev", font=font(FONT_NOTO, 26), fill=(226, 234, 244))

    OG.mkdir(parents=True, exist_ok=True)
    p = OG / job["og"]
    img.save(p, "JPEG", quality=88, optimize=True, progressive=True)
    return p


def main() -> int:
    SRC.mkdir(parents=True, exist_ok=True)
    pri = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    for job in GUIDES:
        raw = SRC / job["file"]
        if not raw.exists():
            shutil.copy2(PICK / job["src"], raw)
        h = hero(job)
        o = og(job)
        print(f"  · {h.relative_to(ROOT)} {Image.open(h).size} {h.stat().st_size // 1024}KB")
        print(f"  · {o.relative_to(ROOT)} {Image.open(o).size} {o.stat().st_size // 1024}KB")
        pri["photos"][f"v76/{job['slug']}"] = {
            "credit": job["credit"],
            "alt": job["alt"],
            "source": "Wikimedia Commons (CC BY / CC BY-SA — 출처·저자 표기)",
            "from": f"images/v76_src/{job['file']}",
            "url": job["url"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
