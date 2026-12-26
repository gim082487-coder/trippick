#!/usr/bin/env python3
"""v127 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v127_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v127_src"
DEST = ROOT / "images" / "v127"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("argentina-buenos-aires-iguazu-6n8d-guide", "argentina.jpg",
     "이과수 폭포의 아르헨티나 쪽 폭포와 정글", "트립픽 · 아르헨티나 부에노스아이레스·이과수",
     "아르헨티나", "6박8일 · 부에노스아이레스·이과수",
     "이과수 60,000페소 · 지하철 1,966페소 · 2인 약 644만 원  |  2026.12", 0.5,
     "v127-argentina-og.jpg"),
    ("cuba-havana-varadero-5n7d-guide", "cuba.jpg",
     "아바나 말레콘 해안도로를 달리는 클래식카와 도시 스카이라인", "트립픽 · 쿠바 아바나·바라데로",
     "쿠바", "5박7일 · 아바나·바라데로",
     "e-Visa 90일 · 공항 택시 $25~35 · 2인 약 683만 원  |  2026.12", 0.45,
     "v127-cuba-og.jpg"),
    ("china-yunnan-lijiang-dali-4n5d-guide", "yunnan.jpg",
     "리장 고성의 기와지붕 물결", "트립픽 · 중국 윈난 리장·다리",
     "윈난 리장·다리", "4박5일 · 옥룡설산·이해",
     "옥룡설산 100위안 · 고속철 다리 145위안 · 2인 약 221만 원  |  2026.12", 0.5,
     "v127-yunnan-og.jpg"),
    ("laos-vientiane-vang-vieng-3n4d-guide", "laos.jpg",
     "방비엥 카르스트 산봉우리와 들녘의 반영", "트립픽 · 라오스 비엔티안·방비엥",
     "비엔티안·방비엥", "3박4일 · 열기구·블루라군",
     "무비자 30일 · 열차 52분 · 2인 약 99만 원  |  2026.12", 0.5,
     "v127-laos-og.jpg"),
    ("australia-perth-fremantle-rottnest-4n5d-guide", "perth.jpg",
     "사우스퍼스에서 바라본 퍼스 스카이라인과 스완강", "트립픽 · 호주 퍼스·프리맨틀·로트네스트",
     "퍼스·프리맨틀", "4박5일 · 로트네스트·쿼카",
     "ETA A$20 · 로트네스트 페리 A$87.50 · 2인 약 323만 원  |  2026.12", 0.5,
     "v127-perth-og.jpg"),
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
        data["photos"][f"v127/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v127_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v127_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
