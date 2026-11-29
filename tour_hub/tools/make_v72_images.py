#!/usr/bin/env python3
"""v72 이미지 — 신규 가이드 10편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v72_images.py

사진은 위키미디어 공용(CC BY / CC BY-SA)에서 2026-11-29 내려받아 images/v72_src/에 두었다.
출처·저자는 data/photo_credits.json 의 v72 항목에 기록한다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V72 = ROOT / "images" / "v72"
SRC = ROOT / "images" / "v72_src"
OG = ROOT / "images" / "og"
PICK = Path("/workspace/tmp/v72_img")
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "kyushu-rail-pass-yufuin-beppu", "src": "kyushu_1.jpg",
        "file": "YUFUIN_NO_MORI_AND_KiHa220.JPG", "w": 2304, "h": 1728,
        "alt": "유후인 노모리 열차와 기차역", "credit": "사진: Wikimedia Commons (R34SkylineGT-R V-SpecⅡNür, CC BY 3.0)",
        "url": "https://commons.wikimedia.org/wiki/File:YUFUIN_NO_MORI_AND_KiHa220.JPG",
        "og": "v72-kyushu-og.jpg", "kicker": "트립픽 · 규슈 철도패스",
        "title": "북큐슈 3일 15,000엔", "title2": "유후인·벳푸·구마모토",
        "sub": "올큐슈 3일 22,000엔  |  단품 24,720엔  |  2026.11 확인",
    },
    {
        "slug": "palawan-el-nido-coron-course", "src": "palawan_2.jpg",
        "file": "Big_Lagoon_at_El_Nido,_Palawan,_Philippines.jpg", "w": 4272, "h": 2848,
        "alt": "엘니도 빅라군의 석회암 절벽과 에메랄드 바다", "credit": "사진: Wikimedia Commons (Marciano Villavito, CC BY-SA 4.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Big_Lagoon_at_El_Nido,_Palawan,_Philippines.jpg",
        "og": "v72-palawan-og.jpg", "kicker": "트립픽 · 팔라완 엘니도·코론",
        "title": "투어 A 1,500페소", "title2": "코론 페리 2,600페소",
        "sub": "ETDF 400페소  |  라군 200페소  |  2026.11 확인",
    },
    {
        "slug": "egypt-cairo-luxor-tour-guide", "src": "egypt_0.jpg",
        "file": "All_Gizah_Pyramids.jpg", "w": 4372, "h": 2906,
        "alt": "기자 피라미드 3기와 사막", "credit": "사진: Wikimedia Commons (Ricardo Liberato, CC BY-SA 2.0)",
        "url": "https://commons.wikimedia.org/wiki/File:All_Gizah_Pyramids.jpg",
        "og": "v72-egypt-og.jpg", "kicker": "트립픽 · 이집트 카이로·룩소르",
        "title": "피라미드 700 EGP", "title2": "룩소르 열기구 85달러",
        "sub": "도착비자 25달러  |  나일강  |  2026.11 확인",
    },
    {
        "slug": "spain-andalusia-seville-granada", "src": "spain_2.jpg",
        "file": "Plaza_de_España_(Sevilla)_-_01.jpg", "w": 3888, "h": 2592,
        "alt": "세비야 스페인 광장", "credit": "사진: Wikimedia Commons (Carlos Delgado, CC BY-SA 4.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Plaza_de_Espa%C3%B1a_(Sevilla)_-_01.jpg",
        "og": "v72-andalusia-og.jpg", "kicker": "트립픽 · 안달루시아",
        "title": "알함브라 22.27유로", "title2": "세비야–그라나다 29유로",
        "sub": "알카사르 15.50유로  |  메스키타 15유로  |  2026.11 확인",
    },
    {
        "slug": "canada-banff-rockies-course", "src": "canada_2.jpg",
        "file": "Moraine_Lake-Banff_NP.JPG", "w": 2000, "h": 1429,
        "alt": "밴프 모레인 호수와 로키 산맥", "credit": "사진: Wikimedia Commons (Tobias Alt, CC BY-SA 4.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Moraine_Lake-Banff_NP.JPG",
        "og": "v72-banff-og.jpg", "kicker": "트립픽 · 밴프·로키",
        "title": "모레인호수 예약제", "title2": "공원 1일 12.25 CAD",
        "sub": "셔틀 12.75 CAD  |  곤돌라 70~95 CAD  |  2026.11 확인",
    },
    {
        "slug": "nordic-iceland-aurora-ringroad", "src": "iceland_0.jpg",
        "file": "Aurora_Borealis_activity_on_top_of_the_Kirkjufell_mountain_in_September_2018.jpg",
        "w": 5604, "h": 4203,
        "alt": "커크윌산 위로 퍼지는 오로라", "credit": "사진: Wikimedia Commons (vaidyanathan, CC BY-SA 4.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Aurora_Borealis_activity_on_top_of_the_Kirkjufell_mountain_in_September_2018.jpg",
        "og": "v72-iceland-og.jpg", "kicker": "트립픽 · 아이슬란드 오로라",
        "title": "오로라 9~4월", "title2": "블루라군 12,990 ISK",
        "sub": "렌터카 보험  |  링로드 1,332km  |  2026.11 확인",
    },
    {
        "slug": "taipei-jiufen-shifen-pingxi-guide", "src": "taipei_1.jpg",
        "file": "Jiufen,_November_27,_2024_-_181.jpg", "w": 4032, "h": 3024,
        "alt": "지우펀 옛거리의 홍등", "credit": "사진: Wikimedia Commons (Another Believer, CC BY-SA 4.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Jiufen,_November_27,_2024_-_181.jpg",
        "og": "v72-taipei-jiufen-og.jpg", "kicker": "트립픽 · 타이베이 근교",
        "title": "지우펀 버스 94 NT", "title2": "예류 입장 120 NT",
        "sub": "핑시선 1일권 80 NT  |  베이터우 MRT 35 NT  |  2026.11 확인",
    },
    {
        "slug": "okinawa-churaumi-northern-course", "src": "okinawa_0.jpg",
        "file": "Okinawa_Aquarium.jpg", "w": 5862, "h": 3912,
        "alt": "츄라우미 수족관 대형 수조", "credit": "사진: Wikimedia Commons (Jordy Meow, CC BY-SA 3.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Okinawa_Aquarium.jpg",
        "og": "v72-okinawa-north-og.jpg", "kicker": "트립픽 · 오키나와 북부",
        "title": "수족관 2,180엔", "title2": "버스투어 44,900원~",
        "sub": "렌터카 6,600엔  |  만좌모 100엔  |  2026.11 확인",
    },
    {
        "slug": "jeju-east-west-rental-car-course", "src": "jeju_3.jpg",
        "file": "Seongsan_Ilchulbong_from_the_air.jpg", "w": 5641, "h": 3675,
        "alt": "항공에서 본 성산일출봉", "credit": "사진: Wikimedia Commons (Korea.net, CC BY-SA 2.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Seongsan_Ilchulbong_from_the_air.jpg",
        "og": "v72-jeju-rental-og.jpg", "kicker": "트립픽 · 제주 2박3일",
        "title": "렌터카 27,482원~", "title2": "완전자차 1만~2만원",
        "sub": "성산 5,000원  |  우도 5,500원  |  2026.11 확인",
    },
    {
        "slug": "maldives-resort-transfer-budget", "src": "maldives_0.jpg",
        "file": "Anantara_Kihavah_-_Aerial_Hero_Shot_2024.jpg", "w": 5464, "h": 3116,
        "alt": "몰디브 환초와 수상 빌라 항공 전경", "credit": "사진: Wikimedia Commons (Matheenfaiz, CC BY-SA 4.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Anantara_Kihavah_-_Aerial_Hero_Shot_2024.jpg",
        "og": "v72-maldives-og.jpg", "kicker": "트립픽 · 몰디브 리조트",
        "title": "스피드보트 140달러", "title2": "수상비행기 490달러~",
        "sub": "그린택스 1박 12달러  |  GST 17%  |  2026.11 확인",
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


def src_path(job: dict) -> Path:
    return PICK / job["src"]


def hero(job: dict) -> Path:
    V72.mkdir(parents=True, exist_ok=True)
    im = crop_ratio(Image.open(src_path(job)), 1200, 800, 0.45)
    p = V72 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V72 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6
        )
    return p


def og(job: dict) -> Path:
    W, H = 1200, 630
    img = crop_ratio(Image.open(src_path(job)), W, H, 0.42)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(shade)
    for x in range(W):
        a = int(200 * max(0.0, 1 - x / (W * 1.18)))
        d.rectangle([x, 0, x + 1, H], fill=(7, 18, 33, a))
    d.rectangle([0, H - 190, W, H], fill=(7, 18, 33, 120))
    img = Image.alpha_composite(img.convert("RGBA"), shade).convert("RGB")

    draw = ImageDraw.Draw(img)
    x, y = 68, 150
    draw.text((x, y), job["kicker"], font=font(FONT_NOTO, 30), fill=(196, 219, 255))
    y += 64
    draw.text((x, y), job["title"], font=font(FONT_BOLD, 62), fill=(255, 255, 255))
    y += 86
    draw.text((x, y), job["title2"], font=font(FONT_BOLD, 62), fill=(255, 255, 255))
    y += 98
    draw.text((x, y), job["sub"], font=font(FONT_NOTO, 24), fill=(221, 231, 243))
    draw.ellipse([x, H - 74, x + 15, H - 59], fill=(27, 92, 240))
    draw.text((x + 26, H - 82), "trippick.pages.dev", font=font(FONT_NOTO, 26), fill=(226, 234, 244))

    OG.mkdir(parents=True, exist_ok=True)
    p = OG / job["og"]
    img.save(p, "JPEG", quality=88, optimize=True, progressive=True)
    return p


def main() -> int:
    SRC.mkdir(parents=True, exist_ok=True)
    pri = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    for job in GUIDES:
        raw = SRC / job["file"]
        if not raw.exists():
            shutil.copy2(src_path(job), raw)
        h = hero(job)
        o = og(job)
        print(f"  · {h.relative_to(ROOT)} {Image.open(h).size} {h.stat().st_size // 1024}KB")
        print(f"  · {o.relative_to(ROOT)} {Image.open(o).size} {o.stat().st_size // 1024}KB")
        pri["photos"][f"v72/{job['slug']}"] = {
            "credit": job["credit"],
            "alt": job["alt"],
            "source": "Wikimedia Commons (CC BY / CC BY-SA — 출처·저자 표기)",
            "from": f"images/v72_src/{job['file']}",
            "url": job["url"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
