#!/usr/bin/env python3
"""v130 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v130_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v130_src"
DEST = ROOT / "images" / "v130"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("china-jiuzhaigou-huanglong-4n5d-guide", "jiuzhaigou.jpg",
     "에메랄드빛 오화해와 단풍 든 숲, 쓰촨 구채구", "트립픽 · 중국 쓰촨 구채구·황룡",
     "구채구", "4박5일 · 황룡·청두",
     "무비자 30일 · 구채구 비수기 160위안 · 고속철 1시간 39분 · 2인 약 163만 원  |  2026.12", 0.5,
     "v130-jiuzhaigou-og.jpg"),
    ("france-provence-avignon-arles-aix-marseille-4n5d-guide", "provence.jpg",
     "론강 위에 3층 아치를 걸친 로마 시대 폰 뒤 가르 수로교", "트립픽 · 프랑스 프로방스",
     "프로방스", "4박5일 · 아비뇽·아를·마르세유",
     "TGV 2시간 40분 · 교황청 16유로 · 아를 11유로 · 2인 약 435만 원  |  2026.12", 0.5,
     "v130-provence-og.jpg"),
    ("cambodia-phnom-penh-kampot-kep-3n4d-guide", "phnompenh.jpg",
     "황금 지붕이 빛나는 프놈펜 왕궁의 찬차야 파빌리온", "트립픽 · 캄보디아 프놈펜·캄폿·켑",
     "프놈펜", "3박4일 · 캄폿·켑",
     "e비자 36달러 · 왕궁 10달러 · 공항버스 1,500리엘 · 2인 약 203만 원  |  2026.12", 0.5,
     "v130-phnompenh-og.jpg"),
    ("australia-uluru-red-centre-4n5d-guide", "uluru.jpg",
     "일몰에 붉게 물든 울루루 거대 바위", "트립픽 · 호주 울룰루·레드센터",
     "울룰루", "4박5일 · 카타추타·킹스캐니언",
     "ETA 20호주달러 · 공원 3일권 38호주달러 · 필드 오브 라이트 50달러 · 2인 약 403만 원  |  2026.12", 0.5,
     "v130-uluru-og.jpg"),
    ("serbia-belgrade-novi-sad-3n4d-guide", "belgrade.jpg",
     "해 질 무렵 사바강과 다뉴브강이 만나는 벨그라데 야경", "트립픽 · 세르비아 베오그라드·노비사드",
     "베오그라드", "3박4일 · 노비사드",
     "무비자 90일 · 시내 대중교통 무료 · 노비사드 38분 679디나르 · 2인 약 230만 원  |  2026.12", 0.5,
     "v130-belgrade-og.jpg"),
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
        data["photos"][f"v130/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v130_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v130_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
