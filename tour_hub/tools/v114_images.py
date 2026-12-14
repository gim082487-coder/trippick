#!/usr/bin/env python3
"""v114 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v114_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v114_src"
DEST = ROOT / "images" / "v114"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name, credit
JOBS = [
    ("tokyo-harry-potter-studio-booking-guide", "tokyo_hp.jpg",
     "도쿄 해리포터 스튜디오 입구", "트립픽 · 도쿄",
     "도쿄 해리포터 스튜디오", "6,600엔 예매",
     "버터비어 1,280 · 관람 4시간  |  2026.12", 0.5,
     "v114-tokyo-hp-og.jpg", "사진: Asanagi / Wikimedia Commons, CC0"),
    ("shizuoka-fuji-view-2n3d-guide", "shizuoka.jpg",
     "니혼다이라에서 본 후지산과 시미즈 항구", "트립픽 · 시즈오카",
     "시즈오카 2박3일", "바다에서 보는 후지산",
     "패스 6,500 · 공항버스 1,200  |  2026.12", 0.45,
     "v114-shizuoka-og.jpg", "사진: Alpsdake / Wikimedia Commons, CC BY-SA 4.0"),
    ("hallstatt-salzkammergut-daytrip-guide", "hallstatt.jpg",
     "할슈타트 호수와 마을", "트립픽 · 잘츠카머구트",
     "할슈타트", "소금광산 49유로",
     "버스 12.80 · 페리 4유로  |  2026.12", 0.5,
     "v114-hallstatt-og.jpg", "사진: Gopavasanth / Wikimedia Commons, CC BY 4.0"),
    ("aomori-oirase-gorge-sukayu-onsen-guide", "aomori.jpg",
     "눈 덮인 스카유 온천", "트립픽 · 아오모리",
     "오이라세·스카유", "겨울 2박3일",
     "스카유 1,500 · 핫코다호 1,570  |  2026.12", 0.5,
     "v114-aomori-og.jpg", "사진: Nogiuchi / Wikimedia Commons, CC BY-SA 3.0"),
    ("barcelona-sagrada-familia-tickets-towers-guide", "sagrada.jpg",
     "사그라다 파밀리아 나티비다드 탑", "트립픽 · 바르셀로나",
     "사그라다 파밀리아", "종탑 36유로",
     "기본 26 · 가이드+종탑 40  |  2026.12", 0.4,
     "v114-sagrada-og.jpg", "사진: Ank Kumar / Wikimedia Commons, CC BY-SA 4.0"),
]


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


def make(job):
    slug, srcname, alt, kicker, t1, t2, sub, top, ogname, cred = job
    src = SRC / srcname
    if not src.exists() or src.stat().st_size < 20000:
        raise RuntimeError(f"사진 없음: {srcname}")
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
    d.text((x, y), t1, font=font(FONT_BOLD, 50), fill=(255, 255, 255))
    y += 72
    d.text((x, y), t2, font=font(FONT_BOLD, 50), fill=(255, 255, 255))
    y += 84
    d.text((x, y), sub, font=font(FONT_NOTO, 22), fill=(221, 231, 243))
    d.ellipse([x, H - 74, x + 15, H - 59], fill=(27, 92, 240))
    d.text((x + 26, H - 82), "trippick.pages.dev", font=font(FONT_NOTO, 26), fill=(226, 234, 244))
    OG.mkdir(parents=True, exist_ok=True)
    ogp = OG / ogname
    img.save(ogp, "JPEG", quality=88, optimize=True, progressive=True)
    return hp, ogp, cred, alt


def main() -> int:
    data = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    out = {}
    for job in JOBS:
        hp, ogp, cred, alt = make(job)
        data["photos"][f"v114/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v114_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:60]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v114_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
