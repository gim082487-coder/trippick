#!/usr/bin/env python3
"""v134 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v134_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v134_src"
DEST = ROOT / "images" / "v134"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("luxembourg-city-vianden-mullerthal-3n4d-guide", "luxembourg.jpg",
     "비안덴 성과 우르 계곡", "트립픽 · 룩셈부르크 룩셈부르크시·비안덴",
     "룩셈부르크", "3박4일 · 룩셈부르크시·비안덴",
     "셴겐 무비자 90일 · 전국 대중교통 무료 · 복 카제마트 11유로 · 2인 약 344만 원  |  2027.01", 0.45,
     "v134-luxembourg-og.jpg"),
    ("moldova-chisinau-orheiul-vechi-cricova-3n4d-guide", "moldova.jpg",
     "오르헤이울 베키의 라우트 강 절벽과 동굴 수도원", "트립픽 · 몰도바 키시너우·오르헤이울 베키",
     "몰도바", "3박4일 · 키시너우·오르헤이울 베키",
     "무비자 90일 · 크리코바 400레우~ · 오르헤이울 베키 · 2인 약 317만 원  |  2027.01", 0.45,
     "v134-moldova-og.jpg"),
    ("brunei-bandar-seri-begawan-ulu-temburong-3n4d-guide", "brunei.jpg",
     "반다르스리브가완의 오마르 알리 사이푸딘 사원과 석호", "트립픽 · 브루나이 반다르스리브가완",
     "브루나이", "3박4일 · 반다르스리브가완·울루 템부롱",
     "무비자 30일 · 인천 직항 5시간 20분 · 울루 템부롱 B$80~120 · 2인 약 241만 원  |  2027.01", 0.5,
     "v134-brunei-og.jpg"),
    ("botswana-maun-okavango-chobe-kasane-4n5d-guide", "botswana.jpg",
     "초베 국립공원의 코끼리 가족", "트립픽 · 보츠와나 마운·카사네",
     "보츠와나", "4박5일 · 마운 오카방고·초베",
     "무비자 90일 · 초베·모레미 270풀라 · 초베 3시간 투어 475풀라~ · 2인 약 645만 원  |  2027.01", 0.45,
     "v134-botswana-og.jpg"),
    ("nicaragua-granada-leon-ometepe-4n5d-guide", "nicaragua.jpg",
     "니카라과호와 오메테페의 콘셉시온 화산", "트립픽 · 니카라과 그라나다·레온·오메테페",
     "니카라과", "4박5일 · 그라나다·레온·오메테페",
     "CA-4 무비자 90일 · 레온 대성당 지붕 4달러 · 마사야 야간 10달러 · 2인 약 540만 원  |  2027.01", 0.45,
     "v134-nicaragua-og.jpg"),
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
        data["photos"][f"v134/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v134_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v134_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
