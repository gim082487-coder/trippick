#!/usr/bin/env python3
"""v131 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v131_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v131_src"
DEST = ROOT / "images" / "v131"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("panama-panama-city-san-blas-5n7d-guide", "panama.jpg",
     "해 질 무렵 파나마시티의 고층 빌딩 스카이라인과 태평양", "트립픽 · 파나마 파나마시티·산블라스",
     "파나마", "5박7일 · 파나마 운하·산블라스",
     "운하 17.22달러 · 산블라스 1박 180달러 · 왕복 143만 원~ · 2인 약 492만 원  |  2026.12", 0.5,
     "v131-panama-og.jpg"),
    ("guatemala-antigua-atitlan-tikal-5n7d-guide", "guatemala.jpg",
     "정글 위로 솟은 티칼 4호 신전의 유적", "트립픽 · 과테말라 안티구아·아티틀란·티칼",
     "과테말라", "5박7일 · 안티구아·티칼",
     "무비자 90일 · 티칼 Q150 · 안티구아 셔틀 17달러 · 왕복 174만 원~ · 2인 약 538만 원  |  2026.12", 0.5,
     "v131-guatemala-og.jpg"),
    ("bosnia-sarajevo-mostar-3n4d-guide", "bosnia.jpg",
     "네레트바 강 위로 아치를 그린 모스타르 스타리 모스트", "트립픽 · 보스니아 사라예보·모스타르",
     "보스니아", "3박4일 · 사라예보·모스타르",
     "무비자 90일 · 기차 16.90KM · 스타리 모스트 · 왕복 116만 원~ · 2인 약 313만 원  |  2026.12", 0.5,
     "v131-bosnia-og.jpg"),
    ("romania-bucharest-brasov-bran-4n5d-guide", "romania.jpg",
     "숲과 언덕 위 바위산에 올라앉은 브란성", "트립픽 · 루마니아 부쿠레슈티·브라쇼프",
     "루마니아", "4박5일 · 브라쇼프·브란성",
     "무비자 90일 · 브란성 100레우 · 뮌헨 경유 18시간 30분 · 2인 약 258만 원  |  2026.12", 0.5,
     "v131-romania-og.jpg"),
    ("kyrgyzstan-bishkek-issyk-kul-karakol-5n7d-guide", "kyrgyzstan.jpg",
     "천산 산맥 아래 펼쳐진 이식쿨호의 푸른 물", "트립픽 · 키르기스스탄 비슈케크·이식쿨",
     "키르기스스탄", "5박7일 · 이식쿨·카라콜",
     "무비자 30일 · 알마티 경유 6시간 40분 · 이식쿨·카라콜 · 2인 약 209만 원  |  2026.12", 0.5,
     "v131-kyrgyzstan-og.jpg"),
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
        data["photos"][f"v131/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v131_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v131_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
