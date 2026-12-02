#!/usr/bin/env python3
"""v87 이미지 — 신규 가이드 6편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v87_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V87 = ROOT / "images" / "v87"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "osaka-travel-tips-mistake-prevention-guide",
        "src": "images/v87_src/osaka.jpg",
        "alt": "밤의 도톤보리 에비스바시와 네온 간판",
        "credit": "사진: そらみみ / Wikimedia Commons, CC BY-SA 3.0",
        "og": "v87-osaka-og.jpg", "kicker": "트립픽 · 오사카 실수 방지",
        "title": "난바 970엔", "title2": "우메다 1,900엔",
        "sub": "짐은 12:30 전 배송  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "fukuoka-travel-tips-local-guide",
        "src": "images/v87_src/fukuoka.jpg",
        "alt": "나카스의 야타이와 야키토리",
        "credit": "사진: Nesnad / Wikimedia Commons, CC BY 4.0",
        "og": "v87-fukuoka-og.jpg", "kicker": "트립픽 · 후쿠오카 실전",
        "title": "국제선 셔틀 10분", "title2": "야타이 18시",
        "sub": "하카타 260엔  |  2026.12 확인",
        "top": 0.5,
    },
    {
        "slug": "japan-travel-tips-2026-essentials-guide",
        "src": "images/v87_src/japan.jpg",
        "alt": "간사이공항 제1터미널 면세점",
        "credit": "사진: Fotointheworld / Wikimedia Commons, CC BY 4.0",
        "og": "v87-japan-og.jpg", "kicker": "트립픽 · 일본 2026",
        "title": "출국세 3,000엔", "title2": "면세는 출국 환급",
        "sub": "2026-07-01 / 11-01 시행  |  2026.12 확인",
        "top": 0.5,
    },
    {
        "slug": "osaka-fukuoka-local-gift-list-guide",
        "src": "images/v87_src/gift.jpg",
        "alt": "백화점 지하 식품관의 과자 진열",
        "credit": "사진: ayustety / Wikimedia Commons, CC BY-SA 2.0",
        "og": "v87-gift-og.jpg", "kicker": "트립픽 · 오사카·후쿠오카 한정",
        "title": "551 1,000엔", "title2": "하카타 1,500엔",
        "sub": "공항 면세구역 한정  |  2026.12 확인",
        "top": 0.5,
    },
    {
        "slug": "japan-budget-gift-list-coworker-parents-guide",
        "src": "images/v87_src/budget.jpg",
        "alt": "551하라이 매장 앞의 돼지만두",
        "credit": "사진: spinachdip / Wikimedia Commons, CC BY-SA 2.0",
        "og": "v87-budget-og.jpg", "kicker": "트립픽 · 대상별 선물",
        "title": "직장 81엔", "title2": "부모님 698엔",
        "sub": "인원×단가로 총액  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "japan-travel-apps-qr-checklist-guide",
        "src": "images/v87_src/apps.jpg",
        "alt": "도쿄메트로 이야바시역 개찰구",
        "credit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v87-apps-og.jpg", "kicker": "트립픽 · 일본 앱 세팅",
        "title": "QR 하나로", "title2": "IC는 폰에",
        "sub": "비짓재팬웹·스이카·eSIM  |  2026.12 확인",
        "top": 0.5,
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
    V87.mkdir(parents=True, exist_ok=True)
    src = ROOT / job["src"]
    im = crop_ratio(Image.open(src), 1200, 800, job.get("top", 0.45))
    p = V87 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V87 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6)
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
        pri["photos"][f"v87/{job['slug']}"] = {
            "credit": job["credit"], "alt": job["alt"],
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": job["src"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
