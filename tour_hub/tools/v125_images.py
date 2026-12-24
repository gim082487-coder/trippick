#!/usr/bin/env python3
"""v125 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v125_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v125_src"
DEST = ROOT / "images" / "v125"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("manila-tagaytay-3n4d-guide", "manila.jpg",
     "따가이따이 능선에서 바라본 따알 호수와 화산", "트립픽 · 필리핀 마닐라·따가이따이",
     "마닐라·따가이따이", "3박4일 · 인트라무로스·따알",
     "Grab ₱300~500 · 포르트 ₱75 · 2인 약 130만 원  |  2026.12", 0.5,
     "v125-manila-og.jpg"),
    ("turkey-antalya-fethiye-4n5d-guide", "antalya.jpg",
     "페티예 올뤼데니즈의 청록빛 석호와 해변", "트립픽 · 튀르키예 남부",
     "안탈리아·페티예", "4박5일 · 올뤼데니즈",
     "무비자 90일 · AntRay ₺42 · 2인 약 286만 원  |  2026.12", 0.5,
     "v125-antalya-og.jpg"),
    ("greece-crete-rhodes-5n7d-guide", "crete.jpg",
     "로도스 린도스 아크로폴리스와 에게해", "트립픽 · 그리스 크레타·로도스",
     "크레타·로도스", "5박7일 · 크노소스·린도스",
     "크노소스 €20 · 페리 €21~ · 2인 약 381만 원  |  2026.12", 0.45,
     "v125-crete-og.jpg"),
    ("portugal-algarve-faro-lagos-4n5d-guide", "algarve.jpg",
     "알가르브 프라이아 다 마리냐의 절벽과 아치", "트립픽 · 포르투갈 알가르브",
     "알가르브 4박5일", "파루·라고스·사그레스",
     "기차 €8.30 · 보트 €22~ · 2인 약 329만 원  |  2026.12", 0.5,
     "v125-algarve-og.jpg"),
    ("italy-sicily-palermo-catania-taormina-4n5d-guide", "sicily.jpg",
     "타오르미나 그리스 극장과 에트나 화산", "트립픽 · 이탈리아 시칠리아",
     "시칠리아 4박5일", "팔레르모·카타니아·타오르미나",
     "에트나 3000 €82 · 극장 €14 · 2인 약 361만 원  |  2026.12", 0.5,
     "v125-sicily-og.jpg"),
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
        data["photos"][f"v125/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v125_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v125_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
