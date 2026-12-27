#!/usr/bin/env python3
"""v128 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v128_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v128_src"
DEST = ROOT / "images" / "v128"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("chile-santiago-atacama-6n8d-guide", "chile.jpg",
     "아타카마 발레 데 라 루나의 붉은 사막 능선", "트립픽 · 칠레 산티아고·아타카마",
     "칠레", "6박8일 · 산티아고·아타카마",
     "무비자 90일 · 달의 계곡 37,900페소 · 2인 약 662만 원  |  2026.12", 0.45,
     "v128-chile-og.jpg"),
    ("dominican-republic-punta-cana-santo-domingo-5n7d-guide", "dominican.jpg",
     "푼타카나 바바로 해변의 하얀 모래와 야자수", "트립픽 · 도미니카공화국 푼타카나·산토도밍고",
     "도미니카공화국", "5박7일 · 푼타카나·산토도밍고",
     "무비자 30일 · 사오나섬 59달러 · 2인 약 633만 원  |  2026.12", 0.5,
     "v128-dominican-og.jpg"),
    ("costa-rica-san-jose-arenal-monteverde-6n8d-guide", "costa_rica.jpg",
     "아레날 화산과 초록 들녘", "트립픽 · 코스타리카 산호세·아레날·몬테베르데",
     "코스타리카", "6박8일 · 아레날·몬테베르데",
     "무비자 180일 · 아레날 16.95달러 · 2인 약 622만 원  |  2026.12", 0.45,
     "v128-costa-rica-og.jpg"),
    ("greece-athens-delphi-meteora-6n7d-guide", "greece.jpg",
     "안개 낀 메테오라 루사누 수도원과 바위 봉우리", "트립픽 · 그리스 아테네·델포이·메테오라",
     "그리스", "6박7일 · 아테네·메테오라",
     "아크로폴리스 30유로 · 메테오라 버스 36.30유로 · 2인 약 475만 원  |  2026.12", 0.5,
     "v128-greece-og.jpg"),
    ("japan-wakayama-koyasan-kumano-3n4d-guide", "wakayama.jpg",
     "고야산 오쿠노인 등롱당의 황금빛 등불들", "트립픽 · 일본 와카야마 고야산·시라하마",
     "와카야마", "3박4일 · 고야산·시라하마",
     "고야산 티켓 3,980엔 · 슈쿠보 36,000엔 · 2인 약 177만 원  |  2026.12", 0.5,
     "v128-wakayama-og.jpg"),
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
        data["photos"][f"v128/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v128_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v128_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
