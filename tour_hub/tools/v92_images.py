#!/usr/bin/env python3
"""v92 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP)와 OG(1200×630) 생성.

    python3 tools/v92_images.py all
"""
from __future__ import annotations

import json
import re
import subprocess
import urllib.parse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v92_src"
V92 = ROOT / "images" / "v92"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")
API = "https://commons.wikimedia.org/w/api.php"
UA = "trippick-guide-builder/1.0 (contact: gim082487@gmail.com)"

JOBS = [
    ("kyoto-kinkakuji-ryoanji-nijo-course-guide",
     "Water reflection of Kinkaku-ji Temple a sunny day, Kyoto, Japan.jpg",
     "연못에 비친 교토 금각사 금빛 누각", "트립픽 · 교토",
     "금각사 500엔", "료안지 600엔",
     "니조성 1,300엔 · 12월 화요일 휴관  |  2026.12 확인", 0.5,
     "v92-kinkakuji-og.jpg"),
    ("seoul-gyeongbokgung-bukchon-hanbok-guide",
     "Front view of the Imperial Throne Hall Geunjeongjeon at Gyeongbokgung Palace with blue sky in Seoul.jpg",
     "서울 경복궁 근정전 전경", "트립픽 · 서울",
     "한복 입으면 무료", "북촌 10~17시",
     "경복궁 3,000원 · 화요일 휴궁  |  2026.12", 0.45,
     "v92-gyeongbokgung-og.jpg"),
    ("hongkong-victoria-peak-tram-nightview-guide",
     "Hong Kong Night Skyline.jpg",
     "빅토리아 피크에서 내려다본 홍콩 야경", "트립픽 · 홍콩",
     "피크트램 HK$116", "428 세트 HK$182",
     "12월 일몰 17:38 · 마지막 입장 21:30  |  2026.12", 0.5,
     "v92-peak-og.jpg"),
    ("rome-trevi-pantheon-spanish-steps-guide",
     "Fuente de Trevi, Roma, Italia, 2022-09-15, DD 02.jpg",
     "로마 트레비 분수 전경", "트립픽 · 로마",
     "판테온 7유로", "트레비 2유로",
     "스페인 계단 착석 250유로  |  2026.12 확인", 0.45,
     "v92-trevi-og.jpg"),
    ("london-tower-bridge-borough-market-guide",
     "Tower Bridge golden hour.jpg",
     "해 질 무렵 템스강과 런던 타워브릿지", "트립픽 · 런던",
     "타워브릿지 18파운드", "런던아이 29파운드",
     "버로우마켓 무료 · 12월 일몰 15:53  |  2026.12", 0.5,
     "v92-towerbridge-og.jpg"),
    ("amsterdam-canal-cruise-anne-frank-vangogh-guide",
     "Water reflection of canal houses at blue hour in Damrak Amsterdam the Netherlands.jpg",
     "암스테르담 담락 운하와 집들", "트립픽 · 암스테르담",
     "반고흐 25유로", "안네 프랑크 16.50",
     "화요일 10시 6주 전 오픈  |  2026.12", 0.45,
     "v92-amsterdam-og.jpg"),
    ("taipei-101-observatory-xiangshan-nightview-guide",
     "View of Taipei, centered on 101, from Xiangshan.jpg",
     "샹산에서 바라본 타이베이 101", "트립픽 · 타이베이",
     "101 전망대 600", "샹산 무료",
     "12월 일몰 17:03 · 마지막 입장 20:15  |  2026.12", 0.45,
     "v92-taipei101-og.jpg"),
    ("bangkok-chatuchak-weekend-market-shopping-guide",
     "Chatuchak Weekend Market 2.jpg",
     "방콕 짜뚜짝 주말시장의 꽃가게 골목", "트립픽 · 방콕",
     "짜뚜짝 토·일", "09:00~18:00",
     "MRT 깜팽펫 2번 출구  |  2026.12", 0.5,
     "v92-chatuchak-og.jpg"),
]


def api(params: dict) -> dict:
    q = urllib.parse.urlencode(params)
    out = subprocess.run(["curl", "-s", "--max-time", "60", "-A", UA, f"{API}?{q}"],
                         capture_output=True, text=True).stdout
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        return {}


def fetch_source(title: str, dest: Path) -> dict | None:
    if dest.exists() and dest.stat().st_size > 20000:
        d = api({"action": "query", "titles": f"File:{title}", "prop": "imageinfo",
                 "iiprop": "extmetadata", "format": "json"})
        for p in (d.get("query", {}).get("pages") or {}).values():
            em = ((p.get("imageinfo") or [{}])[0]).get("extmetadata", {})
            return {"license": (em.get("LicenseShortName") or {}).get("value"),
                    "artist": (em.get("Artist") or {}).get("value"), "title": title}
        return {"license": "", "artist": "", "title": title}
    d = api({"action": "query", "titles": f"File:{title}", "prop": "imageinfo",
             "iiprop": "url|size|extmetadata", "iiurlwidth": "1800", "format": "json"})
    pages = (d.get("query", {}).get("pages") or {})
    for p in pages.values():
        ii = (p.get("imageinfo") or [None])[0]
        if not ii:
            continue
        em = ii.get("extmetadata", {})
        url = (ii.get("thumburl") or ii.get("url") or "").split("?")[0]
        url = url.replace("thumb.wikimedia.org", "upload.wikimedia.org")
        subprocess.run(["curl", "-sL", "--max-time", "120", "-A", UA, "-o", str(dest), url],
                       check=False)
        return {
            "license": (em.get("LicenseShortName") or {}).get("value"),
            "artist": (em.get("Artist") or {}).get("value"),
            "title": title,
        }
    return None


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


def make(job) -> tuple[Path, Path, str, str]:
    slug, title, alt, kicker, t1, t2, sub, top, ogname = job
    src = SRC / f"{slug}.jpg"
    info = fetch_source(title, src)
    if info is None or not src.exists() or src.stat().st_size < 20000:
        raise RuntimeError(f"사진 없음: {title}")
    V92.mkdir(parents=True, exist_ok=True)
    hero = crop_ratio(Image.open(src), 1200, 800, top)
    hp = V92 / f"{slug}.jpg"
    hero.save(hp, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        hero.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V92 / f"{slug}-{w}.webp", "WEBP", quality=78, method=6)

    W, H = 1200, 630
    img = crop_ratio(Image.open(src), W, H, top)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(shade)
    for x in range(W):
        a = int(205 * max(0.0, 1 - x / (W * 1.15)))
        d.rectangle([x, 0, x + 1, H], fill=(7, 18, 33, a))
    d.rectangle([0, H - 190, W, H], fill=(7, 18, 33, 120))
    img = Image.alpha_composite(img.convert("RGBA"), shade).convert("RGB")
    d = ImageDraw.Draw(img)
    x, y = 68, 140
    d.text((x, y), kicker, font=font(FONT_NOTO, 29), fill=(196, 219, 255))
    y += 62
    d.text((x, y), t1, font=font(FONT_BOLD, 52), fill=(255, 255, 255))
    y += 74
    d.text((x, y), t2, font=font(FONT_BOLD, 52), fill=(255, 255, 255))
    y += 86
    d.text((x, y), sub, font=font(FONT_NOTO, 22), fill=(221, 231, 243))
    d.ellipse([x, H - 74, x + 15, H - 59], fill=(27, 92, 240))
    d.text((x + 26, H - 82), "trippick.pages.dev", font=font(FONT_NOTO, 26), fill=(226, 234, 244))
    OG.mkdir(parents=True, exist_ok=True)
    ogp = OG / ogname
    img.save(ogp, "JPEG", quality=88, optimize=True, progressive=True)

    cred = "사진: Wikimedia Commons"
    if info and info.get("artist"):
        artist = re.sub(r"<[^>]+>", "", info["artist"]).strip()
        artist = re.sub(r"\s+", " ", artist)
        cred = f"사진: {artist} / Wikimedia Commons, {info.get('license') or ''}".strip()
    return hp, ogp, cred, alt


def main() -> int:
    data = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    out = {}
    for job in JOBS:
        hp, ogp, cred, alt = make(job)
        data["photos"][f"v92/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v92_src/{job[0]}.jpg",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v92_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
