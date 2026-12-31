#!/usr/bin/env python3
"""v132 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v132_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v132_src"
DEST = ROOT / "images" / "v132"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("slovakia-bratislava-high-tatras-4n5d-guide", "slovakia.jpg",
     "브라티슬라바 성의 네 모서리 탑과 흰 외벽", "트립픽 · 슬로바키아 브라티슬라바·하이타트라",
     "슬로바키아", "4박5일 · 브라티슬라바·하이타트라",
     "무비자 90일 · 브라티슬라바 성 14유로 · 타트라 전철 24시간 6유로 · 2인 약 352만 원  |  2026.12", 0.45,
     "v132-slovakia-og.jpg"),
    ("cyprus-paphos-limassol-ayia-napa-4n5d-guide", "cyprus.jpg",
     "페트라 투 로미우(아프로디테의 바위) 해변", "트립픽 · 키프로스 파포스·리마솔·아이아나파",
     "키프로스", "4박5일 · 파포스·리마솔·아이아나파",
     "무비자 90일 · 파포스 유적공원 4.50유로 · 톰스 오브 더 킹스 2.50유로 · 2인 약 280만 원  |  2026.12", 0.5,
     "v132-cyprus-og.jpg"),
    ("bulgaria-sofia-plovdiv-rila-4n5d-guide", "bulgaria.jpg",
     "산 협곡에 둘러싸인 릴라 수도원의 중정", "트립픽 · 불가리아 소피아·플로브디프·릴라",
     "불가리아", "4박5일 · 소피아·플로브디프·릴라",
     "셴겐 무비자 90일 · 2026년 유로 전환 · 릴라 수도원 · 플로브디프 기차 5.62유로 · 2인 약 241만 원  |  2026.12", 0.5,
     "v132-bulgaria-og.jpg"),
    ("uruguay-montevideo-punta-del-este-colonia-3n4d-guide", "uruguay.jpg",
     "푼타델에스테 브라바 해변 모래 위로 솟은 다섯 손가락 조각상", "트립픽 · 우루과이 몬테비데오·푼타델에스테",
     "우루과이", "3박4일 · 몬테비데오·콜로니아",
     "무비자 90일 · 카사푸에블로 600페소 · 라 플라타 페리 · 2인 약 540만 원  |  2026.12", 0.5,
     "v132-uruguay-og.jpg"),
    ("honduras-roatan-copan-4n5d-guide", "honduras.jpg",
     "로아탄 웨스트베이의 백사장과 청록빛 카리브해", "트립픽 · 온두라스 로아탄·코판",
     "온두라스", "4박5일 · 로아탄·코판",
     "CA-4 무비자 90일 · 코판 유적 20달러 · 로아탄 펀다이빙 45달러~ · 2인 약 603만 원  |  2026.12", 0.45,
     "v132-honduras-og.jpg"),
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
        data["photos"][f"v132/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v132_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v132_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
