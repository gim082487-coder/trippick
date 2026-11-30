#!/usr/bin/env python3
"""v78 이미지 — 신규 가이드 6편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v78_images.py

사진은 위키미디어 공용(CC0 / CC BY / CC BY-SA / 퍼블릭 도메인)에서 2026-11-30 내려받아
images/v78_src/에 두었다. 출처·저자는 data/photo_credits.json 의 v78 항목에 기록한다.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path
from urllib.parse import quote

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V78 = ROOT / "images" / "v78"
SRC = ROOT / "images" / "v78_src"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "europe-christmas-market-winter-course",
        "src": "strasbourg_market.jpg",
        "file": "Strasbourg Christmas Market 2017 (1) 02.jpg",
        "alt": "스트라스부르 크리스마스 마켓 야경",
        "credit": "사진: HarshLight / Wikimedia Commons, CC BY 2.0",
        "url": "https://commons.wikimedia.org/wiki/File:Strasbourg_Christmas_Market_2017_(1)_02.jpg",
        "og": "v78-xmas-og.jpg", "kicker": "트립픽 · 유럽 크리스마스 마켓",
        "title": "스트라스부르 12/24 마감", "title2": "프라하는 1/6까지",
        "sub": "뱅쇼 4~5유로  |  알자스 TER 6유로  |  2026.11 확인",
    },
    {
        "slug": "sapporo-snow-festival-2027-guide",
        "src": "sapporo_snow.jpg",
        "file": "2014 Navy Misawa Snow Team takes part in 65th Annual Sapporo Snow Festival 140205-N-EC644-020.jpg",
        "alt": "삿포로 눈축제 대설상",
        "credit": "사진: Ryan Delcore / U.S. Navy / Wikimedia Commons, 퍼블릭 도메인",
        "url": "https://commons.wikimedia.org/wiki/File:2014_Navy_Misawa_Snow_Team_takes_part_in_65th_Annual_Sapporo_Snow_Festival_140205-N-EC644-020.jpg",
        "og": "v78-sapporo-og.jpg", "kicker": "트립픽 · 삿포로 눈축제 2027",
        "title": "2027년 2월 4~11일", "title2": "오도리·쓰도무·스스키노",
        "sub": "전 회장 무료  |  공항 1,230엔  |  2026.11 확인",
    },
    {
        "slug": "tokyo-newyear-yearend-hours-guide",
        "src": "meiji_torii.jpg",
        "file": "Meiji Shrine Minami-sando-torii 2023-01-26.jpg",
        "alt": "메이지신궁 남산도 도리이",
        "credit": "사진: Asanagi / Wikimedia Commons, CC0",
        "url": "https://commons.wikimedia.org/wiki/File:Meiji_Shrine_Minami-sando-torii_2023-01-26.jpg",
        "og": "v78-tokyo-og.jpg", "kicker": "트립픽 · 도쿄 연말연시",
        "title": "1/1 백화점 휴무", "title2": "신사는 밤새 엽니다",
        "sub": "이세탄 12/31 17시  |  디즈니 11,900엔  |  2026.11 확인",
    },
    {
        "slug": "osaka-namba-umeda-shopping-taxfree",
        "src": "dotonbori.jpg",
        "file": "Dotonbori, Osaka, at night, November 2016.jpg",
        "alt": "오사카 도톤보리 야경",
        "credit": "사진: Martin Falbisoner / Wikimedia Commons, CC BY-SA 4.0",
        "url": "https://commons.wikimedia.org/wiki/File:Dotonbori,_Osaka,_at_night,_November_2016.jpg",
        "og": "v78-osaka-tax-og.jpg", "kicker": "트립픽 · 오사카 면세 쇼핑",
        "title": "11/1 리팬드 방식", "title2": "5,000엔부터 환급",
        "sub": "다이마루 5% 쿠폰  |  수수료 2.3%  |  2026.11 확인",
    },
    {
        "slug": "paris-disneyland-ticket-transfer-guide",
        "src": "disney_entrance.jpg",
        "file": "Entrance gate of Walt Disney Studios Park, Disneyland Paris.jpg",
        "alt": "월트 디즈니 스튜디오 파크(현 디즈니 어드벤처 월드) 입구",
        "credit": "사진: Wikimedia Commons, CC0",
        "url": "https://commons.wikimedia.org/wiki/File:Entrance_gate_of_Walt_Disney_Studios_Park,_Disneyland_Paris.jpg",
        "og": "v78-disney-og.jpg", "kicker": "트립픽 · 파리 디즈니랜드",
        "title": "1일권 52~150유로", "title2": "RER A 2.55유로",
        "sub": "12/31 새벽 1시  |  프리미어 5유로~  |  2026.11 확인",
    },
    {
        "slug": "vietnam-phu-quoc-hon-thom-safari-guide",
        "src": "hon_thom.jpg",
        "file": "Hon Thom Cable Car aerial view Phu Quoc Island Vietnam.jpg",
        "alt": "푸꾸옥 혼똔 케이블카",
        "credit": "사진: Vivu Vietnam / Wikimedia Commons, CC BY-SA 4.0",
        "url": "https://commons.wikimedia.org/wiki/File:Hon_Thom_Cable_Car_aerial_view_Phu_Quoc_Island_Vietnam.jpg",
        "og": "v78-phuquoc-og.jpg", "kicker": "트립픽 · 푸꾸옥",
        "title": "혼똔 케이블카 850,000동", "title2": "빈원더스 1,050,000동",
        "sub": "콤보 1,500,000동  |  사파리 950,000동  |  2026.11 확인",
    },
]


def download(job: dict) -> Path:
    SRC.mkdir(parents=True, exist_ok=True)
    out = SRC / job["src"]
    if out.exists() and out.stat().st_size > 50000:
        return out
    name = quote(job["file"].replace(" ", "_"))
    url = f"https://commons.wikimedia.org/wiki/Special:FilePath/{name}?width=1600"
    subprocess.run(["curl", "-sSL", "--max-time", "90", "-A",
                    "trippick-bot/1.0 (contact: gim082487@gmail.com)", "-o", str(out), url],
                   capture_output=True)
    print(f"  ↓ {job['src']} {out.stat().st_size // 1024}KB")
    return out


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
    V78.mkdir(parents=True, exist_ok=True)
    src = download(job)
    im = crop_ratio(Image.open(src), 1200, 800, 0.45)
    p = V78 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V78 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6)
    return p


def og(job: dict) -> Path:
    W, H = 1200, 630
    src = download(job)
    img = crop_ratio(Image.open(src), W, H, 0.42)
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
    draw.text((x, y), job["title"], font=font(FONT_BOLD, 56), fill=(255, 255, 255))
    y += 78
    draw.text((x, y), job["title2"], font=font(FONT_BOLD, 56), fill=(255, 255, 255))
    y += 90
    draw.text((x, y), job["sub"], font=font(FONT_NOTO, 23), fill=(221, 231, 243))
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
        pri["photos"][f"v78/{job['slug']}"] = {
            "credit": job["credit"], "alt": job["alt"],
            "source": "Wikimedia Commons (CC0 / CC BY / CC BY-SA / 퍼블릭 도메인 — 출처·저자 표기)",
            "from": f"images/v78_src/{job['src']}", "url": job["url"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
