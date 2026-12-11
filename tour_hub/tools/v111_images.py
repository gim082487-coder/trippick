#!/usr/bin/env python3
"""v111 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v111_images.py

크레딧은 data/photo_credits.json `v111/<slug>` 에 남긴다(tools/v111_credits.json 도 함께).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v111_src"
DEST = ROOT / "images" / "v111"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

# slug, source file, alt, kicker, line1, line2, sub, crop-top, og file, credit
JOBS = [
    ("seoul-climate-card-tourist-pass-guide",
     "seoul.jpg",
     "서울 지하철 청량리역 승강장", "트립픽 · 서울",
     "기후동행카드 단기권", "1일 5,000 · 3일 10,000",
     "30일권 폐지 · 공항은 하차만  |  2026.12", 0.5,
     "v111-seoul-og.jpg",
     "사진: LERK / Wikimedia Commons, CC BY-SA 4.0"),
    ("visit-busan-pass-24-48h-big3-big5-guide",
     "busan.jpg",
     "해운대 해수욕장과 부산 해안", "트립픽 · 부산",
     "비짓부산패스", "BIG3 45,000의 손익",
     "24시간 55,000 · 스카이캡슐 제외  |  2026.12", 0.45,
     "v111-busan-og.jpg",
     "사진: bryan... / Wikimedia Commons, CC BY-SA 2.0"),
    ("roma-pass-vs-omnia-card-colosseum-vatican-guide",
     "rome.jpg",
     "로마 콜로세움과 포로 로마노", "트립픽 · 로마",
     "로마 패스 vs 옴니아", "38 vs 149유로",
     "콜로세움 예약 2유로 · 바티칸 미포함  |  2026.12", 0.5,
     "v111-rome-og.jpg",
     "사진: Wilfredo Rodríguez / Wikimedia Commons, CC0"),
    ("amsterdam-i-amsterdam-city-card-vs-gvb-guide",
     "amsterdam.jpg",
     "암스테르담 프린센그라흐트 운하", "트립픽 · 암스테르담",
     "아이 암스테르담 카드", "67~140유로",
     "반 고흐 · 안네 프랑크는 미포함  |  2026.12", 0.5,
     "v111-amsterdam-og.jpg",
     "사진: Aforaseem / Wikimedia Commons, CC BY-SA 4.0"),
    ("edinburgh-scotland-highlands-3n4d-guide",
     "edinburgh.jpg",
     "겨울 에든버러성", "트립픽 · 에든버러",
     "에든버러 3박4일", "성 23.50 · 트램 7.90",
     "자코바이트는 4월부터  |  2026.12", 0.5,
     "v111-edinburgh-og.jpg",
     "사진: Peulle / Wikimedia Commons, CC BY 4.0"),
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


def make(job) -> tuple[Path, Path, str, str]:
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
    jobs = JOBS
    if len(sys.argv) > 2 and sys.argv[1] == "one":
        jobs = [j for j in JOBS if j[0] == sys.argv[2]]
        if not jobs:
            print("없는 슬러그:", sys.argv[2])
            return 1
    data = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    out = {}
    if (ROOT / "tools" / "v111_credits.json").exists():
        out = json.loads((ROOT / "tools" / "v111_credits.json").read_text(encoding="utf-8"))
    for job in jobs:
        hp, ogp, cred, alt = make(job)
        data["photos"][f"v111/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v111_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v111_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
