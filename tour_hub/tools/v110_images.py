#!/usr/bin/env python3
"""v110 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v110_images.py

크레딧은 data/photo_credits.json `v110/<slug>` 에 남긴다(tools/v110_credits.json 도 함께).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v110_src"
DEST = ROOT / "images" / "v110"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

# slug, source file, alt, kicker, line1, line2, sub, crop-top, og file, credit
JOBS = [
    ("taiwan-easycard-vs-ipass-comparison-guide",
     "taiwan-easycard-vs-ipass-comparison-guide.jpg",
     "아이패스 카드 뒷면", "트립픽 · 대만",
     "이지카드 vs 아이패스", "카드값 100 · 환불 20",
     "공항 MRT 160 · 상시 할인 5·10·15%  |  2026.12", 0.5,
     "v110-taiwan-og.jpg",
     "사진: Solomon203 / Wikimedia Commons, CC BY-SA 4.0"),
    ("bangkok-bts-mrt-rabbit-card-fare-touch-guide",
     "bkk2.jpg",
     "방콕 BTS 승강장과 열차", "트립픽 · 방콕",
     "BTS vs MRT", "래빗 120 · 터치 640",
     "BTS 17~65밧 · MRT 17~44밧  |  2026.12", 0.5,
     "v110-bangkok-og.jpg",
     "사진: Vyacheslav Argenberg / Wikimedia Commons, CC BY 4.0"),
    ("kyoto-subway-bus-1day-pass-fare-ic-guide",
     "kyoto.jpg",
     "교토 시내버스", "트립픽 · 교토",
     "교토 1일권", "1,100엔 · 버스 230엔",
     "버스 1일권 700엔 폐지  |  2026.12", 0.55,
     "v110-kyoto-og.jpg",
     "사진: ドルフィン大佐 / Wikimedia Commons, CC BY-SA 4.0"),
    ("fukuoka-subway-1day-pass-touch-fare-guide",
     "fukuoka.jpg",
     "후쿠오카 지하철 1000계 열차", "트립픽 · 후쿠오카",
     "지하철 1일권", "640엔 = 터치 상한",
     "공항–하카타 260엔·5분  |  2026.12", 0.5,
     "v110-fukuoka-og.jpg",
     "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0"),
    ("osaka-metro-enjoy-eco-card-1day-pass-guide",
     "osaka.jpg",
     "오사카 메트로 미도스지선 열차", "트립픽 · 오사카",
     "엔조이 에코 카드", "평일 820 · 주말 620",
     "1구간 190엔 · 주유패스 3,500엔  |  2026.12", 0.5,
     "v110-osaka-og.jpg",
     "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0"),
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
    if (ROOT / "tools" / "v110_credits.json").exists():
        out = json.loads((ROOT / "tools" / "v110_credits.json").read_text(encoding="utf-8"))
    for job in jobs:
        hp, ogp, cred, alt = make(job)
        data["photos"][f"v110/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v110_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v110_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
