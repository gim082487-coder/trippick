#!/usr/bin/env python3
"""v73 이미지 — 신규 가이드 8편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v73_images.py

사진은 위키미디어 공용(CC BY / CC BY-SA / Public domain)에서 2026-11-29 내려받아 images/v73_src/에 두었다.
출처·저자는 data/photo_credits.json 의 v73 항목에 기록한다.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V73 = ROOT / "images" / "v73"
SRC = ROOT / "images" / "v73_src"
OG = ROOT / "images" / "og"
PICK = Path("/workspace/tmp/v73_img")
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "lisbon-porto-4n5d-course", "src": "lisbon.jpg",
        "file": "Tram_Line_28_in_Alfama_(50662582522).jpg", "w": 5472, "h": 3648,
        "alt": "리스본 알파마의 28번 트램과 좁은 골목", "credit": "사진: Wikimedia Commons (Sonse, CC BY 2.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Tram_Line_28_in_Alfama_(50662582522).jpg",
        "og": "v73-lisbon-og.jpg", "kicker": "트립픽 · 리스본·포르투",
        "title": "리스보아카드 31유로", "title2": "포르투 알파 35.70유로",
        "sub": "신트라 열차 2.30유로  |  4박5일  |  2026.11 확인",
    },
    {
        "slug": "munich-neuschwanstein-salzburg-course", "src": "neuschwanstein.jpg",
        "file": "Neuschwanstein_Castle_from_Marienbrücke,_2011_May.jpg", "w": 3600, "h": 2400,
        "alt": "마리엔브뤼케에서 본 노이슈반슈타인 성", "credit": "사진: Wikimedia Commons (Ximonic, Simo Räsänen, CC BY-SA 3.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Neuschwanstein_Castle_from_Marienbr%C3%BCcke,_2011_May.jpg",
        "og": "v73-neuschwanstein-og.jpg", "kicker": "트립픽 · 뮌헨·잘츠부르크",
        "title": "바이에른 티켓 44유로", "title2": "성 입장 21유로+2.50",
        "sub": "뮌헨–퓌센 2시간  |  잘츠부르크 1시간 30분  |  2026.11 확인",
    },
    {
        "slug": "sapporo-otaru-biei-summer-course", "src": "biei.jpg",
        "file": "Farm_Tomita_1.jpg", "w": 4000, "h": 3000,
        "alt": "후라노 팜도미타의 보랏빛 라벤더 밭", "credit": "사진: Wikimedia Commons (Douglas Perkins, CC BY 4.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Farm_Tomita_1.jpg",
        "og": "v73-biei-og.jpg", "kicker": "트립픽 · 삿포로·비에이",
        "title": "팜도미타 무료", "title2": "버스투어 49,000원~",
        "sub": "고속버스 2,700엔  |  청의호수 주차 500엔  |  2026.11 확인",
    },
    {
        "slug": "goldcoast-brisbane-4n5d-course", "src": "goldcoast.jpg",
        "file": "Surfers_Paradise_Beach,_Gold_Coast,_Queensland,_Australia.jpg", "w": 5000, "h": 3373,
        "alt": "골드코스트 서퍼스 파라다이스 해변과 스카이라인", "credit": "사진: Wikimedia Commons (Jack Bain, CC BY 4.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Surfers_Paradise_Beach,_Gold_Coast,_Queensland,_Australia.jpg",
        "og": "v73-goldcoast-og.jpg", "kicker": "트립픽 · 골드코스트·브리즈번",
        "title": "교통비 한 번에 50센트", "title2": "무비월드 129호주달러",
        "sub": "에어트레인 23.30호주달러  |  론파인 코알라 63호주달러  |  2026.11 확인",
    },
    {
        "slug": "tokyo-kamakura-enoshima-daytrip", "src": "kamakura.jpg",
        "file": "Le_Grand_Bouddha_du_Kotoku-in_(Kamakura,_Japon)_(42096289494).jpg", "w": 2133, "h": 1600,
        "alt": "가마쿠라 고토쿠인 대불", "credit": "사진: Wikimedia Commons (Jean-Pierre Dalbéra, CC BY 2.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Le_Grand_Bouddha_du_Kotoku-in_(Kamakura,_Japon)_(42096289494).jpg",
        "og": "v73-kamakura-og.jpg", "kicker": "트립픽 · 도쿄 근교 가마쿠라",
        "title": "오다큐 프리패스 1,640엔", "title2": "에노덴 1일권 800엔",
        "sub": "대불 300엔  |  하세데라 400엔  |  2026.11 확인",
    },
    {
        "slug": "fukuoka-mojiko-shimonoseki-daytrip", "src": "mojiko.jpg",
        "file": "Kammonkyo_Bridge_and_Mojiko_Retro_Area_from_Mimosusogawa_Park.JPG", "w": 3264, "h": 2448,
        "alt": "미모스소가와 공원에서 본 간몬교와 모지코 레트로", "credit": "사진: Wikimedia Commons (そらみみ, CC BY-SA 4.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Kammonkyo_Bridge_and_Mojiko_Retro_Area_from_Mimosusogawa_Park.JPG",
        "og": "v73-mojiko-og.jpg", "kicker": "트립픽 · 후쿠오카 근교",
        "title": "간몬 터널 도보 무료", "title2": "관문 연락선 400엔",
        "sub": "하카타–고쿠라 2,110엔  |  가라토 시장  |  2026.11 확인",
    },
    {
        "slug": "paris-mont-saint-michel-giverny", "src": "msm.jpg",
        "file": "Mont_Saint_Michel_at_sunset,_April_2025.jpg", "w": 5096, "h": 3512,
        "alt": "해질녘 몽생미셸과 바다", "credit": "사진: Wikimedia Commons (Giladtop, CC BY-SA 4.0)",
        "url": "https://commons.wikimedia.org/wiki/File:Mont_Saint_Michel_at_sunset,_April_2025.jpg",
        "og": "v73-msm-og.jpg", "kicker": "트립픽 · 파리 근교",
        "title": "수도원 13~16유로", "title2": "렌 버스 왕복 25유로",
        "sub": "TGV 1시간 25분  |  지베르니 13유로  |  2026.11 확인",
    },
    {
        "slug": "international-driving-permit-guide", "src": "idp.jpg",
        "file": "International_Driving_Permit-ROK.jpg", "w": 2460, "h": 1749,
        "alt": "대한민국 국제운전면허증 표지", "credit": "사진: Wikimedia Commons (IRTC1015 스캔, Public domain)",
        "url": "https://commons.wikimedia.org/wiki/File:International_Driving_Permit-ROK.jpg",
        "og": "v73-idp-og.jpg", "kicker": "트립픽 · 국제운전면허",
        "title": "9,000원 · 유효기간 1년", "title2": "제네바 협약 서식",
        "sub": "여권+면허증 동시 지참  |  영문면허와 다름  |  2026.11 확인",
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
    V73.mkdir(parents=True, exist_ok=True)
    im = crop_ratio(Image.open(src_path(job)), 1200, 800, 0.45)
    p = V73 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V73 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6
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
        pri["photos"][f"v73/{job['slug']}"] = {
            "credit": job["credit"],
            "alt": job["alt"],
            "source": "Wikimedia Commons (CC BY / CC BY-SA / Public domain — 출처·저자 표기)",
            "from": f"images/v73_src/{job['file']}",
            "url": job["url"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
