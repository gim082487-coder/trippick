#!/usr/bin/env python3
"""v116 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v117_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v117_src"
DEST = ROOT / "images" / "v117"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name, credit
JOBS = [
    ("germany-munich-neuschwanstein-romantic-road-guide", "munich.jpg",
     "노이슈반슈타인성과 알프스 풍경", "트립픽 · 독일",
     "뮌헨 5박7일", "성 입장료 21유로",
     "바이에른권 47유로 · 공항 15.10유로  |  2026.12", 0.5,
     "v117-munich-og.jpg"),
    ("los-angeles-3n4d-course-budget", "losangeles.jpg",
     "로스앤젤레스 다운타운 스카이라인", "트립픽 · LA",
     "LA 3박4일", "디즈니 104~224달러",
     "플라이어웨이 15달러 · 메트로 1.75달러  |  2026.12", 0.45,
     "v117-losangeles-og.jpg"),
    ("tromso-aurora-norway-3n4d-guide", "tromso.jpg",
     "트롬쇠 상공의 오로라", "트립픽 · 트롬쇠",
     "트롬쇠 3박4일", "오로라 1,285크로네",
     "케이블카 645크로네 · 극야 11~1월  |  2026.12", 0.5,
     "v117-tromso-og.jpg"),
    ("kenya-masai-mara-safari-6n8d-guide", "kenya.jpg",
     "마사이마라 사바나의 코끼리", "트립픽 · 케냐",
     "마사이마라 6박8일", "공원료 하루 200달러",
     "eTA 30달러 · 경비행기 245.60달러  |  2026.12", 0.5,
     "v117-kenya-og.jpg"),
    ("san-francisco-3n4d-course-budget", "sanfrancisco.jpg",
     "금문교와 샌프란시스코", "트립픽 · 샌프란시스코",
     "샌프란시스코 3박4일", "알카트라즈 47.95달러",
     "BART 11.80달러 · 케이블카 9달러  |  2026.12", 0.45,
     "v117-sanfrancisco-og.jpg"),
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
        data["photos"][f"v117/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v117_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:60]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v117_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
