#!/usr/bin/env python3
"""v125 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v125_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v126_src"
DEST = ROOT / "images" / "v126"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("china-hainan-sanya-4n5d-guide", "sanya.jpg",
     "싼야 야룽완의 백사장과 남중국해", "트립픽 · 중국 하이난 싼야",
     "하이난 싼야", "4박5일 · 야룽완·우즈저우섬",
     "무비자 30일 · 우즈저우섬 ¥144 · 2인 약 183만 원  |  2026.12", 0.55,
     "v126-sanya-og.jpg"),
    ("spain-valencia-3n4d-guide", "valencia.jpg",
     "발렌시아 과학도시의 현대 건축과 반사 연못", "트립픽 · 스페인 발렌시아",
     "발렌시아 3박4일", "과학도시·알부페라",
     "오세아노그라픽 €39.45 · 공항 지하철 €4.80 · 2인 약 306만 원  |  2026.12", 0.5,
     "v126-valencia-og.jpg"),
    ("usa-miami-key-west-4n5d-guide", "miami.jpg",
     "마이애미 사우스비치 오션드라이브의 아르데코 건물", "트립픽 · 미국 마이애미·키웨스트",
     "마이애미·키웨스트", "4박5일 · 사우스비치·에버글레이즈",
     "Metrorail $2.25 · 에버글레이즈 $35+$100 · 2인 약 511만 원  |  2026.12", 0.5,
     "v126-miami-og.jpg"),
    ("fiji-nadi-denarau-yasawa-5n7d-guide", "fiji.jpg",
     "피지 야사와 제도 나비티 섬의 백사장과 바다", "트립픽 · 피지 나디·데나라우·야사와",
     "피지 5박7일", "나디·데나라우·야사와",
     "무비자 120일 · 택시 FJD 35~45 · 2인 약 433만 원  |  2026.12", 0.5,
     "v126-fiji-og.jpg"),
    ("indonesia-lombok-gili-4n5d-guide", "lombok.jpg",
     "길리 메노 너머로 보이는 롬복섬과 린자니산", "트립픽 · 인도네시아 롬복·길리",
     "롬복·길리", "4박5일 · 린자니·트라왕안",
     "공공 보트 Rp25,000~30,000 · 해양공원 Rp100,000 · 2인 약 150만 원  |  2026.12", 0.45,
     "v126-lombok-og.jpg"),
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
        data["photos"][f"v126/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v126_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v126_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
