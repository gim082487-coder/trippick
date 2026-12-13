#!/usr/bin/env python3
"""v113 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v113_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v113_src"
DEST = ROOT / "images" / "v113"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name, credit
JOBS = [
    ("malta-valletta-gozo-blue-lagoon-3n4d-guide", "malta.jpg",
     "코미노 블루라군의 청록 물빛", "트립픽 · 몰타",
     "몰타 3박4일", "블루라군 15유로",
     "버스 2유로 · 고조 페리 4.65  |  2026.12", 0.45,
     "v113-malta-og.jpg", "사진: Frank Vincentz / Wikimedia Commons, CC BY-SA 3.0"),
    ("strasbourg-colmar-alsace-2n3d-guide", "strasbourg.jpg",
     "스트라스부르 쁘띠 프랑스 운하", "트립픽 · 알자스",
     "스트라스부르·콜마르", "2박3일",
     "TGV 19유로 · 콜마르 6유로  |  2026.12", 0.5,
     "v113-strasbourg-og.jpg", "사진: Dietmar Rabich / Wikimedia Commons, CC BY-SA 4.0"),
    ("poland-krakow-warsaw-auschwitz-3n4d-guide", "krakow.jpg",
     "비스와강에서 본 바벨 왕성", "트립픽 · 폴란드",
     "바르샤바·크라쿠프", "3박4일",
     "EIP 2시간15분 · 아우슈비츠 무료  |  2026.12", 0.5,
     "v113-poland-og.jpg", "사진: Ingo Mehling / Wikimedia Commons, CC BY-SA 4.0"),
    ("quebec-montreal-old-quebec-4n5d-guide", "quebec.jpg",
     "해질녘 샤토 프롱트낙", "트립픽 · 캐나다",
     "몬트리올·퀘벡시티", "4박5일",
     "747 11.25달러 · VIA 47달러  |  2026.12", 0.45,
     "v113-quebec-og.jpg", "사진: Wilfredo Rodríguez / Wikimedia Commons, CC0"),
    ("karuizawa-shinkansen-outlet-1n2d-guide", "karuizawa.jpg",
     "시라이토 폭포의 물줄기", "트립픽 · 가루이자와",
     "가루이자와 1박2일", "신칸센 6,130엔",
     "폭포 버스 720 · 온천 1,350  |  2026.12", 0.45,
     "v113-karuizawa-og.jpg", "사진: Σ64 / Wikimedia Commons, CC BY 4.0"),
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
        data["photos"][f"v113/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v113_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:60]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v113_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
