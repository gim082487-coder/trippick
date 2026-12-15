#!/usr/bin/env python3
"""v115 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v115_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v115_src"
DEST = ROOT / "images" / "v115"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name, credit
JOBS = [
    ("cinque-terre-monterosso-vernazza-daytrip-guide", "cinque_terre.jpg",
     "몬테로소 해안과 친퀘테레 마을", "트립픽 · 친퀘테레",
     "친퀘테레", "카드 17.30유로",
     "트레노 22~35 · 단일 5~10유로  |  2026.12", 0.5,
     "v115-cinqueterre-og.jpg", "사진: trolvag / Wikimedia Commons, CC BY-SA 3.0"),
    ("mallorca-palma-soller-3n4d-guide", "mallorca.jpg",
     "소예르 항구의 일몰", "트립픽 · 마요르카",
     "마요르카 3박4일", "소예르 열차 30유로",
     "TIB 버스 무료 · 대성당 10유로  |  2026.12", 0.5,
     "v115-mallorca-og.jpg", "사진: Robert Wetzlmayr / Wikimedia Commons, CC BY-SA 4.0"),
    ("koh-samui-ang-thong-3n4d-guide", "koh_samui.jpg",
     "차웽 해변과 코사무이 바다", "트립픽 · 코사무이",
     "코사무이 3박4일", "앙통 12월 16일 재개",
     "입장료 300바트 · 직항 3,000바트~  |  2026.12", 0.5,
     "v115-samui-og.jpg", "사진: Damian Moore / Wikimedia Commons, CC BY-SA 2.0"),
    ("cairns-great-barrier-reef-kuranda-3n4d-guide", "cairns.jpg",
     "케언즈 그레이트 배리어 리프 항공 전경", "트립픽 · 케언즈",
     "케언즈 3박4일", "리프 275~338달러",
     "쿠란다 콤보 145.50 · EMC 8.50  |  2026.12", 0.5,
     "v115-cairns-og.jpg", "사진: Ank Kumar / Wikimedia Commons, CC BY-SA 4.0"),
    ("georgia-tbilisi-kazbegi-4n5d-guide", "georgia.jpg",
     "카즈베기 게르게티 삼위일체 성당", "트립픽 · 조지아",
     "트빌리시·카즈베기", "4박5일 58만 원~",
     "무비자 365일 · 마슈르카 20라리  |  2026.12", 0.5,
     "v115-georgia-og.jpg", "사진: Andrzej Wójtowicz / Wikimedia Commons, CC BY-SA 2.0"),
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
        data["photos"][f"v115/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v115_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:60]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v115_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
