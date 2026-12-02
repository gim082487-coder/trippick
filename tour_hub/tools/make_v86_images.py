#!/usr/bin/env python3
"""v86 이미지 — 신규 가이드 8편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v86_images.py

사진 출처는 data/photo_credits.json 의 v86 항목에 기록한다.
위키미디어 공용 사진을 images/v86_src/에 2026-12-02 내려받았다(tools/v86_fetch_photos.py).
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V86 = ROOT / "images" / "v86"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "japan-visit-japan-web-qr-code-entry-guide",
        "src": "images/v86_src/vjw.jpg",
        "alt": "나리타 공항 제1터미널 도착 로비와 입국심사 안내판",
        "credit": "사진: Kentaro Iemoto / Wikimedia Commons, CC BY-SA 2.0",
        "og": "v86-vjw-og.jpg", "kicker": "트립픽 · 비짓재팬웹 2026",
        "title": "QR 하나로 입국", "title2": "면세는 출국 환급",
        "sub": "출국세 3,000엔  |  동반가족 10명  |  2026.12 확인",
        "top": 0.5,
    },
    {
        "slug": "osaka-kansai-airport-haruka-vs-rapit-guide",
        "src": "images/v86_src/kix.jpg",
        "alt": "난카이 라피트 50000계 열차",
        "credit": "사진: Daniel Lu / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v86-kix-og.jpg", "kicker": "트립픽 · 간사이공항",
        "title": "난바 970엔", "title2": "교토 2,700엔",
        "sub": "라피트 1,670엔  |  하루카 11월 인상  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "fukuoka-yufuin-no-mori-vs-bus-reservation-guide",
        "src": "images/v86_src/yufuin.jpg",
        "alt": "유후인노모리 기차",
        "credit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v86-yufuin-og.jpg", "kicker": "트립픽 · 유후인노모리",
        "title": "한 달 전 10시", "title2": "버스는 8시",
        "sub": "기차 6,130엔  |  버스 3,250엔  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "bangkok-airport-suvarnabhumi-vs-donmueang-transfer-guide",
        "src": "images/v86_src/bangkok.jpg",
        "alt": "수완나품 공항철도 열차",
        "credit": "사진: My Train Pix / Wikimedia Commons, CC BY-SA 2.0",
        "og": "v86-bangkok-og.jpg", "kicker": "트립픽 · 방콕 두 공항",
        "title": "수완나품 45밧", "title2": "돈므앙 30밧",
        "sub": "ARL 27분  |  레드라인 33밧  |  2026.12 확인",
        "top": 0.5,
    },
    {
        "slug": "da-nang-hoian-grab-vs-charter-car-price-guide",
        "src": "images/v86_src/hoian.jpg",
        "alt": "호이안 올드타운 일본교",
        "credit": "사진: Alexkom000 / Wikimedia Commons, CC BY 4.0",
        "og": "v86-hoian-og.jpg", "kicker": "트립픽 · 다낭→호이안",
        "title": "그랩 30만동", "title2": "단독차 18달러",
        "sub": "30km 40~60분  |  4인은 차량  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "singapore-ez-link-vs-tourist-pass-vs-contactless-guide",
        "src": "images/v86_src/singapore.jpg",
        "alt": "싱가포르 MRT 개찰구",
        "credit": "사진: Pizza1016 / Wikimedia Commons, 퍼블릭 도메인",
        "og": "v86-singapore-og.jpg", "kicker": "트립픽 · 싱가포르 교통카드",
        "title": "8일이 갈림길", "title2": "1회 1.40달러부터",
        "sub": "이지링크 10달러  |  패스 29달러  |  2026.12 확인",
        "top": 0.5,
    },
    {
        "slug": "hongkong-airport-express-ael-vs-bus-guide",
        "src": "images/v86_src/hk.jpg",
        "alt": "홍콩공항 공항철도 승강장",
        "credit": "사진: WiNG / Wikimedia Commons, CC BY-SA 3.0",
        "og": "v86-hk-og.jpg", "kicker": "트립픽 · 홍콩 AEL",
        "title": "AEL 120달러", "title2": "버스 34.6달러",
        "sub": "24분 vs 84분  |  2인 그룹 170  |  2026.12 확인",
        "top": 0.5,
    },
    {
        "slug": "taiwan-taipei-airport-mrt-vs-kuokuang-bus-guide",
        "src": "images/v86_src/taoyuan.jpg",
        "alt": "타오위안 공항 MRT 직통 열차",
        "credit": "사진: Subscriptshoe9 / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v86-taipei-og.jpg", "kicker": "트립픽 · 타오위안 공항",
        "title": "MRT 160", "title2": "버스 133",
        "sub": "35분 vs 55분  |  막차 23:35  |  2026.12 확인",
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
    V86.mkdir(parents=True, exist_ok=True)
    src = ROOT / job["src"]
    im = crop_ratio(Image.open(src), 1200, 800, job.get("top", 0.45))
    p = V86 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V86 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6)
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
        pri["photos"][f"v86/{job['slug']}"] = {
            "credit": job["credit"], "alt": job["alt"],
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": job["src"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
