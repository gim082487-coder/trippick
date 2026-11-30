#!/usr/bin/env python3
"""v79 이미지 — 신규 가이드 8편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v79_images.py

사진 출처는 data/photo_credits.json 의 v79 항목에 기록한다.
위키미디어 공용 4장(incheon·aso·naoshima·card)은 images/v79_src/에 2026-11-30 내려받았고,
나머지 4편은 이미 사이트에서 쓰는 트립픽 보유 이미지를 잘라 쓴다.
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V79 = ROOT / "images" / "v79"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "incheon-airport-fast-track-t1-t2-guide",
        "src": "images/v79_src/incheon_terminal.jpg",
        "alt": "인천공항 제1여객터미널 출국층 체크인 카운터",
        "credit": "사진: Arne Müseler / Wikimedia Commons, CC BY-SA 3.0 de",
        "og": "v79-incheon-og.jpg", "kicker": "트립픽 · 인천공항 출국",
        "title": "스마트패스는 출국장 입구만", "title2": "출국심사는 SES 따로",
        "sub": "T1 2·5번 · T2 1D·2C·2D  |  우대출구 만 7세 미만  |  2026.11 확인",
        "top": 0.42,
    },
    {
        "slug": "japan-shinkansen-smart-ex-luggage-guide",
        "src": "images/v60/japan-shinkansen-jr-pass-guide.jpg",
        "alt": "도카이도 신칸센 N700S 노조미",
        "credit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v79-shinkansen-og.jpg", "kicker": "트립픽 · 신칸센 스마트EX",
        "title": "특대 수하물 160cm", "title2": "예약은 무료, 안 하면 1,000엔",
        "sub": "자유석 13,870엔  |  지정석 14,520엔  |  2026.11 확인",
        "top": 0.45,
    },
    {
        "slug": "vietnam-grab-payment-card-scam-guide",
        "src": "images/card_danang_hoian.jpg",
        "alt": "호이안 강변의 등불과 배",
        "credit": "사진: 트립픽 보유 이미지(2026)",
        "og": "v79-grab-og.jpg", "kicker": "트립픽 · 베트남 그랩",
        "title": "해외 카드는 4% 더", "title2": "공항 픽업 레인부터 확인",
        "sub": "400,000동 → +16,000동  |  다낭 1·2번 레인  |  2026.11 확인",
        "top": 0.40,
    },
    {
        "slug": "taiwan-lucky-land-5000-ntd-guide",
        "src": "images/v65/taiwan-transport-thsr-guide.jpg",
        "alt": "타이베이 101과 도심 스카이라이프",
        "credit": "사진: 트립픽 보유 이미지(2026)",
        "og": "v79-taiwan-og.jpg", "kicker": "트립픽 · 대만 여행지원금",
        "title": "럭키랜드는 2025-09-30 종료", "title2": "2026-10 새 사업으로",
        "sub": "재방문 5,000 + 동행 3,000 NTD  |  입국 7~90일 전  |  2026.11 확인",
        "top": 0.42,
    },
    {
        "slug": "seoul-yeouido-hannam-seongsu-2n3d-course",
        "src": "images/v24/seoul-seongsu-bukchon.jpg",
        "alt": "서울 성수동 골목",
        "credit": "사진: Pexels (거열 박)",
        "og": "v79-seoul-og.jpg", "kicker": "트립픽 · 서울 2박3일",
        "title": "성수·한남·여의도·경복궁", "title2": "2인 58만~105만 원",
        "sub": "지하철 1,550원  |  경복궁 3,000원  |  2026.11 확인",
        "top": 0.45,
    },
    {
        "slug": "kumamoto-aso-mount-kurokawa-onsen-course",
        "src": "images/v79_src/aso_kusasenri.jpg",
        "alt": "쿠사센리에서 본 아소 나카다케 화구 연기",
        "credit": "사진: そらみみ / Wikimedia Commons, CC BY-SA 3.0",
        "og": "v79-kumamoto-og.jpg", "kicker": "트립픽 · 구마모토·아소",
        "title": "화구는 지금 못 봅니다", "title2": "쿠사센리·쿠로카와로",
        "sub": "입욕 테가타 1,500엔  |  리무진 1,400엔  |  2026.11 확인",
        "top": 0.55,
    },
    {
        "slug": "takamatsu-naoshima-art-island-course",
        "src": "images/v79_src/naoshima_pumpkin.jpg",
        "alt": "나오시마 미야노우라 해변과 노란 호박",
        "credit": "사진: KimonBerlin / Wikimedia Commons, CC BY-SA 2.0",
        "og": "v79-naoshima-og.jpg", "kicker": "트립픽 · 나오시마",
        "title": "페리 680엔 50분", "title2": "지추는 예약 필수",
        "sub": "지추 2,500엔  |  막배 17:00  |  2026.11 확인",
        "top": 0.40,
    },
    {
        "slug": "korea-tax-free-overseas-card-dcc-guide",
        "src": "images/v79_src/card_terminal.jpg",
        "alt": "해외 매장의 카드 결제 단말기",
        "credit": "사진: Alper Çuğun / Wikimedia Commons, CC BY 2.0",
        "og": "v79-dcc-og.jpg", "kicker": "트립픽 · 해외결제·면세",
        "title": "원화결제는 3~8% 손해", "title2": "면세한도는 800달러",
        "sub": "DCC 차단 3분  |  자진신고 30% 감면  |  2026.11 확인",
        "top": 0.45,
    },
]


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def crop_ratio(im: Image.Image, tw: int, th: int, top: float = 0.42) -> Image.Image:
    im = ImageOps.exif_transpose(im).convert("RGB")
    target = tw / th
    sw, sh = im.size
    if sw / sh > target:
        nw = int(sh * target)
        im = im.crop(((sw - nw) // 2, 0, (sw + nw) // 2, sh))
    else:
        nh = int(sw / target)
        t = int((sh - nh) * top)
        im = im.crop((0, t, sw, t + nh))
    return im.resize((tw, th), Image.LANCZOS)


def hero(job: dict) -> Path:
    V79.mkdir(parents=True, exist_ok=True)
    src = ROOT / job["src"]
    im = crop_ratio(Image.open(src), 1200, 800, job.get("top", 0.42))
    p = V79 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V79 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6)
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
        pri["photos"][f"v79/{job['slug']}"] = {
            "credit": job["credit"], "alt": job["alt"],
            "source": "Wikimedia Commons(출처·저자 표기) 또는 트립픽 보유 이미지",
            "from": job["src"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
