#!/usr/bin/env python3
"""v77 이미지 — 신규 가이드 8편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v77_images.py

사진은 위키미디어 공용(CC0 / CC BY / CC BY-SA)에서 2026-11-30 내려받아 images/v77_src/에 두었다.
출처·저자는 data/photo_credits.json 의 v77 항목에 기록한다.
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V77 = ROOT / "images" / "v77"
SRC = ROOT / "images" / "v77_src"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "nagoya-ghibli-shirakawago-takayama-course",
        "src": "ghibli_park.jpg",
        "file": "Ghibli Park - GhibliPark293.jpg",
        "alt": "지브리파크 마녀의 계곡 마녀의 집",
        "credit": "사진: lumoplank / Wikimedia Commons, CC0",
        "url": "https://commons.wikimedia.org/wiki/File:Ghibli_Park_-_GhibliPark293.jpg",
        "og": "v77-nagoya-og.jpg", "kicker": "트립픽 · 나고야·시라카와고",
        "title": "지브리파크 7,300엔", "title2": "시라카와고 버스 2,900엔",
        "sub": "예약 2개월 전 10일 14시  |  히다 6,140엔  |  2026.11 확인",
    },
    {
        "slug": "hakone-kawaguchiko-fuji-onsen-course",
        "src": "kawaguchiko_fuji.jpg",
        "file": "Mount Fuji @ Lake Kawaguchiko (10862985754).jpg",
        "alt": "가와구치코 호수와 후지산",
        "credit": "사진: Guilhem Vellut / Wikimedia Commons, CC BY 2.0",
        "url": "https://commons.wikimedia.org/wiki/File:Mount_Fuji_@_Lake_Kawaguchiko_(10862985754).jpg",
        "og": "v77-hakone-og.jpg", "kicker": "트립픽 · 하코네·가와구치코",
        "title": "하코네 프리패스 7,100엔", "title2": "단품 8,322엔",
        "sub": "로프웨이 2,000엔  |  가와구치코 버스 2,200엔  |  2026.11 확인",
    },
    {
        "slug": "madrid-toledo-segovia-3n4d-course",
        "src": "madrid_palace.jpg",
        "file": "Royal Palace of Madrid 01.jpg",
        "alt": "마드리드 왕궁 외관",
        "credit": "사진: Bernard Gagnon / Wikimedia Commons, CC BY-SA 3.0",
        "url": "https://commons.wikimedia.org/wiki/File:Royal_Palace_of_Madrid_01.jpg",
        "og": "v77-madrid-og.jpg", "kicker": "트립픽 · 마드리드·톨레도·세고비아",
        "title": "프라도 15유로", "title2": "왕궁 18유로",
        "sub": "톨레도 33분  |  세고비아 27분  |  2026.11 확인",
    },
    {
        "slug": "venice-dolomites-northern-italy-course",
        "src": "venice_canal.jpg",
        "file": "Canal Grande Chiesa della Salute e Dogana dal ponte dell Accademia.jpg",
        "alt": "베네치아 대운하와 살루테 성당",
        "credit": "사진: Wolfgang Moroder / Wikimedia Commons, CC BY-SA 3.0",
        "url": "https://commons.wikimedia.org/wiki/File:Canal_Grande_Chiesa_della_Salute_e_Dogana_dal_ponte_dell_Accademia.jpg",
        "og": "v77-venice-og.jpg", "kicker": "트립픽 · 베네치아·돌로미티",
        "title": "바포레토 9.50유로", "title2": "곤돌라 90유로",
        "sub": "산마르코 10유로  |  코르티나 버스 15유로  |  2026.11 확인",
    },
    {
        "slug": "chiangmai-chiangrai-white-temple-tour",
        "src": "wat_rong_khun.jpg",
        "file": "Chiang Rai - Wat Rong Khun วัดร่องขุ่น (2026) - img 11.jpg",
        "alt": "치앙라이 백색사원 외관",
        "credit": "사진: Chainwit. / Wikimedia Commons, CC BY 4.0",
        "url": "https://commons.wikimedia.org/wiki/File:Chiang_Rai_-_Wat_Rong_Khun_%E0%B8%A7%E0%B8%B1%E0%B8%94%E0%B8%A3%E0%B9%88%E0%B8%AD%E0%B8%87%E0%B8%82%E0%B8%B8%E0%B9%88%E0%B8%99_(2026)_-_img_11.jpg",
        "og": "v77-chiangrai-og.jpg", "kicker": "트립픽 · 치앙마이·치앙라이",
        "title": "백색사원 200바트", "title2": "청색사원 무료",
        "sub": "그린버스 300~400바트  |  도이인타논 300바트  |  2026.11 확인",
    },
    {
        "slug": "yufuin-ryokan-beppu-hell-onsen-guide",
        "src": "yufuin_kinrinko.jpg",
        "file": "Stream near Tenso Shrine and Lake Kinrinko.JPG",
        "alt": "유후인 긴린코 호수와 개울",
        "credit": "사진: そらみみ / Wikimedia Commons, CC BY-SA 4.0",
        "url": "https://commons.wikimedia.org/wiki/File:Stream_near_Tenso_Shrine_and_Lake_Kinrinko.JPG",
        "og": "v77-yufuin-og.jpg", "kicker": "트립픽 · 유후인·벳푸",
        "title": "유후인노모리 6,130엔", "title2": "지옥 공통권 2,400엔",
        "sub": "유후인–벳푸 1,100엔  |  모래찜질 1,500엔  |  2026.11 확인",
    },
    {
        "slug": "newzealand-south-island-queenstown-milford",
        "src": "milford_sound.jpg",
        "file": "Milford Sound Mitre Peak Cabbage tree Toetoe.JPG",
        "alt": "밀포드사운드 미터 피크",
        "credit": "사진: MurielBendel / Wikimedia Commons, CC BY-SA 4.0",
        "url": "https://commons.wikimedia.org/wiki/File:Milford_Sound_Mitre_Peak_Cabbage_tree_Toetoe.JPG",
        "og": "v77-nz-og.jpg", "kicker": "트립픽 · 뉴질랜드 남섬",
        "title": "밀포드 크루즈 179", "title2": "NZeTA 117 NZD",
        "sub": "테아나우 2시간  |  글로우웜 154 NZD  |  2026.11 확인",
    },
    {
        "slug": "taiwan-hualien-yilan-east-coast-guide",
        "src": "qixingtan.jpg",
        "file": "Qixingtan Beach, Taiwan.jpg",
        "alt": "화롄 치싱탄 해변",
        "credit": "사진: Artemas Liu / Wikimedia Commons, CC BY-SA 2.0",
        "url": "https://commons.wikimedia.org/wiki/File:Qixingtan_Beach,_Taiwan.jpg",
        "og": "v77-hualien-og.jpg", "kicker": "트립픽 · 화롄·이란",
        "title": "타이베이–화롄 583", "title2": "자오시 족욕 무료",
        "sub": "타로코 부분 개방  |  화롄–이란 314  |  2026.11 확인",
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
    V77.mkdir(parents=True, exist_ok=True)
    im = crop_ratio(Image.open(SRC / job["src"] if (SRC / job["src"]).exists() else Path(job["src"])), 1200, 800, 0.45)
    p = V77 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V77 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6
        )
    return p


def og(job: dict) -> Path:
    W, H = 1200, 630
    src = SRC / job["src"] if (SRC / job["src"]).exists() else Path(job["src"])
    img = crop_ratio(Image.open(src), W, H, 0.42)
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
        h = hero(job)
        o = og(job)
        print(f"  · {h.relative_to(ROOT)} {Image.open(h).size} {h.stat().st_size // 1024}KB")
        print(f"  · {o.relative_to(ROOT)} {Image.open(o).size} {o.stat().st_size // 1024}KB")
        pri["photos"][f"v77/{job['slug']}"] = {
            "credit": job["credit"],
            "alt": job["alt"],
            "source": "Wikimedia Commons (CC0 / CC BY / CC BY-SA — 출처·저자 표기)",
            "from": f"images/v77_src/{job['file']}",
            "url": job["url"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
