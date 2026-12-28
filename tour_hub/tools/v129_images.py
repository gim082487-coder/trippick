#!/usr/bin/env python3
"""v129 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v129_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v129_src"
DEST = ROOT / "images" / "v129"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("china-chongqing-3n4d-guide", "chongqing.jpg",
     "밤에 금빛 조명이 켜진 충칭 홍야동 절벽 건물과 도시 스카이라인", "트립픽 · 중국 충칭",
     "충칭", "3박4일 · 홍야동·무릉",
     "무비자 30일 · 홍야동 무료 · 강강 케이블카 30위안 · 2인 약 168만 원  |  2026.12", 0.55,
     "v129-chongqing-og.jpg"),
    ("australia-tasmania-hobart-cradle-4n5d-guide", "tasmania.jpg",
     "도브 호수의 보트하우스와 크래들마운틴", "트립픽 · 호주 태즈메이니아",
     "태즈메이니아", "4박5일 · 크래들마운틴·호바트",
     "ETA A$20 · 크래들마운틴 30.70호주달러 · 포트아서 55호주달러 · 2인 약 403만 원  |  2026.12", 0.5,
     "v129-tasmania-og.jpg"),
    ("palau-koror-rock-islands-4n5d-guide", "palau.jpg",
     "팔라우 록아일랜드의 에메랄드빛 석회암 섬 항공 사진", "트립픽 · 팔라우 코롤·록아일랜드",
     "팔라우", "4박5일 · 록아일랜드·해파리호수",
     "무비자 30일 · 록아일랜드 투어 130달러~ · 해파리호수 허가 100달러 · 2인 약 459만 원  |  2026.12", 0.5,
     "v129-palau-og.jpg"),
    ("namibia-windhoek-sossusvlei-etosha-6n8d-guide", "namibia.jpg",
     "나미비아 데드블레이의 하얀 점토 평원과 붉은 사구, 마른 나무", "트립픽 · 나미비아 빈트후크·소수스블레이·에토샤",
     "나미비아", "6박8일 · 소수스블레이·에토샤",
     "도착비자 N$1,600 · 입장료 N$280 · 데드블레이 셔틀 N$250 · 2인 약 659만 원  |  2026.12", 0.55,
     "v129-namibia-og.jpg"),
    ("montenegro-kotor-budva-durmitor-4n5d-guide", "montenegro.jpg",
     "몬테네그로 스베티스테판 섬 마을과 아드리아해", "트립픽 · 몬테네그로 코토르·부드바·두르미토르",
     "몬테네그로", "4박5일 · 코토르·부드바·두르미토르",
     "무비자 90일 · 코토르 성벽 15유로 · 두르미토르 5유로 · 2인 약 359만 원  |  2026.12", 0.55,
     "v129-montenegro-og.jpg"),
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
        data["photos"][f"v129/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v129_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v129_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
