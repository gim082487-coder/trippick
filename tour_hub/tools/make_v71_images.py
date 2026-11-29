#!/usr/bin/env python3
"""v71 이미지 — 신규 가이드 3편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v71_images.py

새로 받는 사진 3장은 펙셀스(Pexels License)에서 images/v71_src/로 내려받았다(2026-11-29).
- 나트랑·달랏: 나트랑 해변(Thang Nguyen, 37797688)
- 일본 IC: JR 노선 개찰구(Tien Nguyen, 17689069)
- 입국 세관: 공항 도착장(David Guerrero, 13252418)
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V71 = ROOT / "images" / "v71"
SRC = ROOT / "images" / "v71_src"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "nha-trang-dalat-3n4d-course",
        "pexels": 37797688,
        "alt": "나트랑 해변과 남중국해",
        "credit": "사진: Pexels (Thang Nguyen)",
        "og": "v71-nhatrang-dalat-og.jpg",
        "kicker": "트립픽 · 나트랑·달랏 3박4일",
        "title": "공항버스 5만동",
        "title2": "빈원더스 105만동",
        "sub": "달랏 코스터 25만동  |  2인 40만 6,727원  |  2026.11 확인",
    },
    {
        "slug": "japan-mobile-suica-pasmo-icoca-guide",
        "pexels": 17689069,
        "alt": "일본 JR 노선 개찰구",
        "credit": "사진: Pexels (Tien Nguyen)",
        "og": "v71-suica-og.jpg",
        "kicker": "트립픽 · 일본 교통카드",
        "title": "폰으로 3분 발급",
        "title2": "보증금 500엔",
        "sub": "Welcome Suica 28일  |  TOURIST PASMO 28일  |  2026.11 확인",
    },
    {
        "slug": "korea-customs-duty-free-limit-guide",
        "pexels": 13252418,
        "alt": "공항 도착장의 여행객과 수하물",
        "credit": "사진: Pexels (David Guerrero)",
        "og": "v71-customs-og.jpg",
        "kicker": "트립픽 · 입국 세관",
        "title": "면세는 800달러",
        "title2": "자진신고 30% 감면",
        "sub": "술 2L·400달러  |  담배 200개비  |  2026.11 확인",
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


def src_path(job: dict) -> Path:
    return SRC / f"pexels-{job['pexels']}.jpg"


def hero(job: dict) -> Path:
    V71.mkdir(parents=True, exist_ok=True)
    im = crop_ratio(Image.open(src_path(job)), 1200, 800, 0.45)
    p = V71 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V71 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6
        )
    return p


def og(job: dict) -> Path:
    W, H = 1200, 630
    img = crop_ratio(Image.open(src_path(job)), W, H, 0.42)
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
    pri = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    for job in GUIDES:
        h = hero(job)
        o = og(job)
        print(f"  · {h.relative_to(ROOT)} {Image.open(h).size} {h.stat().st_size // 1024}KB")
        print(f"  · {o.relative_to(ROOT)} {Image.open(o).size} {o.stat().st_size // 1024}KB")
        pri["photos"][f"v71/{job['slug']}"] = {
            "credit": job["credit"],
            "alt": job["alt"],
            "source": "Pexels (Pexels License — 무료 상업적 사용)",
            "from": f"images/v71_src/pexels-{job['pexels']}.jpg",
            "url": f"https://www.pexels.com/photo/{job['pexels']}/",
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
