#!/usr/bin/env python3
"""v112 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v112_images.py

크레딧은 data/photo_credits.json `v112/<slug>` 에 남긴다(tools/v112_credits.json 도 함께).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v112_src"
DEST = ROOT / "images" / "v112"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

# slug, source file, alt, kicker, line1, line2, sub, crop-top, og file, credit
JOBS = [
    ("nice-monaco-eze-cotedazur-3n4d-guide",
     "nice.jpg",
     "에즈 마을과 지중해 해안", "트립픽 · 남프랑스",
     "니스·모나코·에즈", "3박4일",
     "기차 6.10 · 에즈 정원 10유로  |  2026.12", 0.55,
     "v112-nice-og.jpg",
     "사진: Spike / Wikimedia Commons, CC BY-SA 4.0"),
    ("newzealand-north-island-auckland-rotorua-guide",
     "nz.jpg",
     "홉비튼 영화 세트의 호빗 굴", "트립픽 · 뉴질랜드",
     "북섬 4박5일", "홉비튼 130 · 와이토모 85",
     "NZeTA 117 · 12월은 성수기  |  2026.12", 0.5,
     "v112-nz-og.jpg",
     "사진: lumoplank / Wikimedia Commons, CC0"),
    ("chicago-3n4d-architecture-citypass-guide",
     "chicago.jpg",
     "시카고강 건축 크루즈", "트립픽 · 시카고",
     "시카고 3박4일", "시티패스 144달러",
     "건축 크루즈 39 · 스카이덱 32  |  2026.12", 0.5,
     "v112-chicago-og.jpg",
     "사진: Roy Luck / Wikimedia Commons, CC BY 2.0"),
    ("ireland-dublin-cliffs-of-moher-3n4d-guide",
     "ireland.jpg",
     "모허 절벽과 대서양", "트립픽 · 아일랜드",
     "더블린·모허 절벽", "3박4일",
     "절벽 투어 75 · 게이트 15유로  |  2026.12", 0.5,
     "v112-ireland-og.jpg",
     "사진: Berthold Werner / Wikimedia Commons, CC BY-SA 4.0"),
    ("helsinki-tallinn-ferry-2n3d-guide",
     "helsinki.jpg",
     "헬싱키 상원광장과 대성당", "트립픽 · 핀란드",
     "헬싱키·탈린", "2박3일 페리",
     "HSL 4.50 · 페리 22유로  |  2026.12", 0.45,
     "v112-helsinki-og.jpg",
     "사진: JIP / Wikimedia Commons, CC BY-SA 4.0"),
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
    if (ROOT / "tools" / "v112_credits.json").exists():
        out = json.loads((ROOT / "tools" / "v112_credits.json").read_text(encoding="utf-8"))
    for job in jobs:
        hp, ogp, cred, alt = make(job)
        data["photos"][f"v112/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v112_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v112_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
