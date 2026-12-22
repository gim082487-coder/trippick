#!/usr/bin/env python3
"""v123 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v123_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v123_src"
DEST = ROOT / "images" / "v123"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("azerbaijan-baku-3n4d-guide", "baku.jpg",
     "바쿠 구시가지의 처녀의 탑과 고대 목욕탕 돔", "트립픽 · 아제르바이잔",
     "아제르바이잔 바쿠", "3박4일 · 처녀의 탑 19 AZN",
     "공항 H1 1.30 AZN · 무비자 30일  |  2026.12", 0.5,
     "v123-baku-og.jpg"),
    ("armenia-yerevan-3n4d-guide", "yerevan.jpg",
     "아라라트산을 배경으로 본 예레반 도심", "트립픽 · 아르메니아",
     "아르메니아 예레반", "3박4일 · 무비자 180일",
     "가르니 1,500 AMD · 타테브 5,500~9,000 AMD  |  2026.12", 0.5,
     "v123-yerevan-og.jpg"),
    ("colombia-bogota-cartagena-5n7d-guide", "colombia.jpg",
     "몬세라테에서 내려다본 보고타 도심", "트립픽 · 콜롬비아",
     "콜롬비아 보고타·카르타헤나", "5박7일 · 무비자 90일",
     "몬세라테 35,000페소 · 카르타헤나 성 38,000페소  |  2026.12", 0.5,
     "v123-colombia-og.jpg"),
    ("seychelles-mahe-praslin-ladigue-5n7d-guide", "seychelles.jpg",
     "라디그 섬 앙스 수르스다르장의 화강암 해변", "트립픽 · 세이셸",
     "세이셸 5박7일", "마헤·프라슬랭·라디그",
     "Travel Authorisation €12.06 · 페리 €56~  |  2026.12", 0.5,
     "v123-seychelles-og.jpg"),
    ("brazil-rio-iguazu-5n7d-guide", "brazil.jpg",
     "리우데자네이루 코르코바두 정상의 그리스도상과 슈가로프", "트립픽 · 브라질",
     "브라질 리우·이과수", "5박7일 · 무비자 90일",
     "코르코바두 R$139 · 이과수 134헤알  |  2026.12", 0.5,
     "v123-brazil-og.jpg"),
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


def credit_for(name: str) -> str:
    meta = json.loads((SRC / "meta.json").read_text(encoding="utf-8")).get(name, {})
    artist = meta.get("artist") or "Wikimedia Commons"
    lic = meta.get("license") or "CC"
    return f"사진: {artist} / Wikimedia Commons, {lic}"


def make(job):
    slug, srcname, alt, kicker, t1, t2, sub, top, ogname = job
    cred = credit_for(srcname)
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
        data["photos"][f"v123/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v123_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v123_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
