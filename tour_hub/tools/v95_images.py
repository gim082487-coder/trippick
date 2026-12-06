#!/usr/bin/env python3
"""v92 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP)와 OG(1200×630) 생성.

    python3 tools/v93_images.py all
"""
from __future__ import annotations

import json
import re
import subprocess
import urllib.parse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v95_src"
V95 = ROOT / "images" / "v95"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")
API = "https://commons.wikimedia.org/w/api.php"
UA = "trippick-guide-builder/1.0 (contact: gim082487@gmail.com)"

JOBS = [
    ("osaka-newyear-hatsumode-hours-guide",
     "Sumiyoshi-taisha, keidai.jpg",
     "스미요시타이샤 경내", "트립픽 · 오사카",
     "12/31 22시 개문", "1/1 20시 폐문",
     "백화점 1/1·2 휴무 · USJ 16,900엔  |  2026.12", 0.5,
     "v95-osaka-newyear-og.jpg"),
    ("kyoto-hatsumode-okera-crowd-guide",
     "Honden, Yasaka-jinja, Kyoto, 20240820 1700 5154.jpg",
     "야사카신사 본전", "트립픽 · 교토",
     "오케라 19:30~", "청수사 06:00",
     "버스 230엔 · 1일권 1,100엔  |  2026.12", 0.5,
     "v95-kyoto-hatsumode-og.jpg"),
    ("fukuoka-newyear-sansha-mairi-guide",
     "Hakozaki Shrine the 2nd Torii Hakozaki-1-chōme Higashi-ku Fukuoka City 2022117.jpg",
     "하코자키구 두 번째 도리이", "트립픽 · 후쿠오카",
     "1/1 0시~1/2 21시", "1/3 玉せせり",
     "산샤마이리 반나절  |  2026.12", 0.5,
     "v95-fukuoka-newyear-og.jpg"),
    ("tokyo-fukubukuro-hatsuuri-2027-guide",
     "Illuminated street corner at blue hour - facade of the building Fujiya in Ginza Chuo-ku Tokyo Japan.jpg",
     "긴자 거리의 겨울 조명", "트립픽 · 도쿄",
     "이세탄 1/2 10시", "다카시마야 1/3",
     "1/1 백화점 휴무  |  2026.12", 0.5,
     "v95-tokyo-fukubukuro-og.jpg"),
    ("taipei-newyear-101-countdown-beitou-onsen-guide",
     "Taipei Taiwan Taipei-101-Tower-01.jpg",
     "타이베이 101 타워", "트립픽 · 타이베이",
     "1/1 0시 불꽃", "MRT 42시간",
     "베이터우 탕옥 2,500NT~  |  2026.12", 0.5,
     "v95-taipei-101-og.jpg"),
    ("chiangmai-bangkok-cool-season-guide",
     "Wat Chedi Luang, Buddhist temple, Chiang Mai, Thailand.jpg",
     "치앙마이 왓체디루앙", "트립픽 · 치앙마이",
     "12월 29.2도", "정상 0~4도",
     "비 14.1mm · 건기  |  2026.12", 0.5,
     "v95-thailand-cool-og.jpg"),
    ("paris-london-january-sale-shopping-guide",
     "Galeries Lafayette (51723271767).jpg",
     "파리 갈레리 라파예트", "트립픽 · 파리",
     "세일 1/6 08:00", "런던 12/26",
     "환급 100유로부터  |  2026.12", 0.5,
     "v95-paris-london-sale-og.jpg"),
    ("shirakawago-winter-lightup-2027-guide",
     "Shirakawa-go 20170202-2.jpg",
     "눈 덮인 시라카와고", "트립픽 · 시라카와고",
     "1/11·17·24·31", "17:30~19:30",
     "완전예약 · 주차 7,000엔  |  2026.12", 0.5,
     "v95-shirakawago-og.jpg"),
    ("winter-cabin-hotpack-powerbank-guide",
     "Gold Hand Warmers (4275934116).jpg",
     "일회용 손난로", "트립픽 · 기내 반입",
     "핫팩 기내 OK", "충전식 위탁 X",
     "보조배터리 100Wh 2개  |  2026.12", 0.5,
     "v95-winter-cabin-og.jpg"),
    ("jeju-winter-camellia-tangerine-guide",
     "Camellia japonica NBG.jpg",
     "붉은 동백꽃", "트립픽 · 제주",
     "카멜리아힐 12,000원", "위미 군락 무료",
     "애기동백 12월 · 토종 1월  |  2026.12", 0.5,
     "v95-jeju-camellia-og.jpg"),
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
    V95.mkdir(parents=True, exist_ok=True)
    hero = crop_ratio(Image.open(src), 1200, 800, top)
    hp = V95 / f"{slug}.jpg"
    hero.save(hp, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        hero.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V95 / f"{slug}-{w}.webp", "WEBP", quality=78, method=6)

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
        data["photos"][f"v93/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v93_src/{job[0]}.jpg",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v93_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
