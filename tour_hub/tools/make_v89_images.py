#!/usr/bin/env python3
"""v89 이미지 — 신규 가이드 4편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v89_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V89 = ROOT / "images" / "v89"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "fukuoka-2n3d-budget-course-guide",
        "src": "images/v89_src/fukuoka.jpg",
        "alt": "해 질 무렵의 캐널시티 하카타와 운하",
        "credit": "사진: そらみみ / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v89-fukuoka-og.jpg", "kicker": "트립픽 · 후쿠오카 2박 3일",
        "title": "항공 빼고 33만 7천", "title2": "산큐패스는 손해",
        "sub": "숙소 2박 173,117원  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "tokyo-narita-skyliner-nex-bus-guide",
        "src": "images/v89_src/narita.jpg",
        "alt": "나리타공항에 정차한 게이세이 스카이라이너 AE 계열 전동차",
        "credit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v89-narita-og.jpg", "kicker": "트립픽 · 나리타 → 도쿄",
        "title": "스카이라이너 2,580엔", "title2": "저가버스 1,500엔",
        "sub": "11/19 04:30 온라인 판매 재개  |  2026.12 확인",
        "top": 0.5,
    },
    {
        "slug": "tokyo-disneysea-fantasy-springs-dpa-guide",
        "src": "images/v89_src/disney.jpg",
        "alt": "도쿄 디즈니씨 판타지 스프링스 전경과 프로즌 킹덤",
        "credit": "사진: Fred Cherrygarden / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v89-disney-og.jpg", "kicker": "트립픽 · 판타지 스프링스",
        "title": "스탠바이패스 없음", "title2": "DPA 2,000~2,500엔",
        "sub": "2인 하루 263,757원  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "taipei-yehliu-shifen-jiufen-bus-vs-taxi-guide",
        "src": "images/v89_src/taipei.jpg",
        "alt": "예류지질공원의 버섯바위 여왕머리와 관람객",
        "credit": "사진: 姜 明雄 / Wikimedia Commons, CC0",
        "og": "v89-taipei-og.jpg", "kicker": "트립픽 · 예스진지 교통",
        "title": "버스 47,322원", "title2": "차량 35만 원",
        "sub": "4인이면 1인 33,067원  |  2026.12 확인",
        "top": 0.45,
    },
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


def hero(job: dict) -> Path:
    V89.mkdir(parents=True, exist_ok=True)
    src = ROOT / job["src"]
    im = crop_ratio(Image.open(src), 1200, 800, job.get("top", 0.45))
    p = V89 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V89 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6)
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
        pri["photos"][f"v89/{job['slug']}"] = {
            "credit": job["credit"], "alt": job["alt"],
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": job["src"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
