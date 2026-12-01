#!/usr/bin/env python3
"""v80 이미지 — 신규 가이드 3편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v80_images.py

사진 출처는 data/photo_credits.json 의 v80 항목에 기록한다.
위키미디어 공용 3장(노보리벹 지옥계곡·아라시야마 대나무숲·밀라노 첸트랄레)을
images/v80_src/에 2026-12-01 내려받았다.
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V80 = ROOT / "images" / "v80"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "hokkaido-asahikawa-noboribetsu-winter-course",
        "src": "images/v80_src/noboribetsu_jigokudani.jpg",
        "alt": "눈 덮인 노보리벹 지옥계곡의 분기공과 증기",
        "credit": "사진: Calistemon / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v80-hokkaido-og.jpg", "kicker": "트립픽 · 홋카이도 3박4일",
        "title": "펭귄 산책은 11시·14시 30분", "title2": "겨울 문은 15시 30분에 닫힘",
        "sub": "특급 5,440엔  |  입탕세 300엔  |  2026.11 확인",
        "top": 0.45,
    },
    {
        "slug": "kyoto-arashiyama-fushimi-inari-1day-course",
        "src": "images/v80_src/arashiyama_bamboo.jpg",
        "alt": "해질녘 아라시야마 대나무숲 길",
        "credit": "사진: Bjørn Christian Tørrissen / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v80-kyoto-og.jpg", "kicker": "트립픽 · 교토 1일",
        "title": "JR 240엔 · 17분", "title2": "아침 후시미, 오후 청수사",
        "sub": "란덴 1일 700엔  |  덴류지 500엔  |  2026.12 확인",
        "top": 0.5,
    },
    {
        "slug": "europe-switzerland-italy-rail-luggage-guide",
        "src": "images/v80_src/milano_frecciarossa.jpg",
        "alt": "밀라노 첸트랄레 역에 정차한 트레니탈리아 프레차로사",
        "credit": "사진: Sabas88 / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v80-europe-rail-og.jpg", "kicker": "트립픽 · 유럽 기차",
        "title": "SBB 좌석 예약 5프랑", "title2": "이탈로 Smart 75×53×30cm",
        "sub": "취리히–밀라노 3시간 17분  |  라커 6시간 CHF 5~6  |  2026.12 확인",
        "top": 0.45,
    },
]


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    for p in (path, FONT_NOTO):
        if p.exists():
            return ImageFont.truetype(str(p), size)
    raise SystemExit(f"폰트를 찾지 못했습니다: {path}")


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


def hero(job: dict) -> Path:
    V80.mkdir(parents=True, exist_ok=True)
    src = ROOT / job["src"]
    im = crop_ratio(Image.open(src), 1200, 800, job.get("top", 0.45))
    p = V80 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V80 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6)
    return p


def og(job: dict) -> Path:
    W, H = 1200, 630
    src = ROOT / job["src"]
    img = crop_ratio(Image.open(src), W, H, job.get("top", 0.42))
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(shade)
    for x in range(W):
        a = int(205 * max(0.0, 1 - x / (W * 1.15)))
        d.rectangle([x, 0, x + 1, H], fill=(7, 18, 33, a))
    d.rectangle([0, H - 190, W, H], fill=(7, 18, 33, 120))
    img = Image.alpha_composite(img.convert("RGBA"), shade).convert("RGB")

    draw = ImageDraw.Draw(img)
    x, y = 68, 148
    draw.text((x, y), job["kicker"], font=font(FONT_NOTO, 29), fill=(196, 219, 255))
    y += 62
    draw.text((x, y), job["title"], font=font(FONT_BOLD, 52), fill=(255, 255, 255))
    y += 74
    draw.text((x, y), job["title2"], font=font(FONT_BOLD, 52), fill=(255, 255, 255))
    y += 86
    draw.text((x, y), job["sub"], font=font(FONT_NOTO, 22), fill=(221, 231, 243))
    draw.ellipse([x, H - 74, x + 15, H - 59], fill=(27, 92, 240))
    draw.text((x + 26, H - 82), "trippick.pages.dev", font=font(FONT_NOTO, 26), fill=(226, 234, 244))

    OG.mkdir(parents=True, exist_ok=True)
    p = OG / job["og"]
    img.save(p, "JPEG", quality=88, optimize=True, progressive=True)
    return p


def main() -> int:
    pri = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    for job in GUIDES:
        h = hero(job)
        o = og(job)
        print(f"  · {h.relative_to(ROOT)} {Image.open(h).size} {h.stat().st_size // 1024}KB")
        print(f"  · {o.relative_to(ROOT)} {Image.open(o).size} {o.stat().st_size // 1024}KB")
        pri["photos"][f"v80/{job['slug']}"] = {
            "credit": job["credit"], "alt": job["alt"],
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": job["src"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
