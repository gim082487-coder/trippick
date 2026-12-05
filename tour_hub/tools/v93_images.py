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
SRC = ROOT / "images" / "v93_src"
V93 = ROOT / "images" / "v93"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")
API = "https://commons.wikimedia.org/w/api.php"
UA = "trippick-guide-builder/1.0 (contact: gim082487@gmail.com)"

JOBS = [
    ("tokyo-travel-tips-mistake-prevention-guide",
     "Shibuya crossing at night, Tokyo, Japan.jpg",
     "도쿄 시부야 스크램블 교차로의 밤", "트립픽 · 도쿄",
     "스카이라이너 2,580엔", "메트로 24h 700엔",
     "기본 180엔 · 월요일 휴관 주의  |  2026.12 확인", 0.5,
     "v93-tokyo-tips-og.jpg"),
    ("kyoto-travel-tips-crowd-avoidance-guide",
     "Kiyomizu-dera, Kyoto, November 2016 -01.jpg",
     "교토 기요미즈데라 전경", "트립픽 · 교토",
     "버스 230엔", "지하철 220엔",
     "1일권 1,100엔 · 일몰 16:45  |  2026.12 확인", 0.5,
     "v93-kyoto-tips-og.jpg"),
    ("okinawa-travel-tips-weather-driving-guide",
     "Onna Okinawa Japan Cape-Manzamo-01.jpg",
     "오키나와 만좌모의 절벽과 바다", "트립픽 · 오키나와",
     "유이레일 250엔", "1일권 1,000엔",
     "북부는 렌터카 · 12월 21도  |  2026.12", 0.5,
     "v93-okinawa-tips-og.jpg"),
    ("sapporo-hokkaido-winter-tips-guide",
     "The 66th Sapporo Snow Festival - panoramio.jpg",
     "삿포로 눈축제의 대형 눈 조형물", "트립픽 · 삿포로",
     "지하철 210엔", "공항열차 1,150엔",
     "일몰 16:00 · 빙판 주의  |  2026.12", 0.5,
     "v93-sapporo-tips-og.jpg"),
    ("taipei-taiwan-travel-tips-essentials-guide",
     "Ximending rainbow crossing 201910.jpg",
     "타이베이 시먼딩의 무지개 횡단보도", "트립픽 · 타이베이",
     "이지카드 100", "MRT 20~65",
     "공항MRT 160 · 영수증 복권  |  2026.12", 0.5,
     "v93-taipei-tips-og.jpg"),
    ("hongkong-macau-travel-tips-essentials-guide",
     "Hong Kong Night Skyline.jpg",
     "홍콩 빅토리아 하버 야경", "트립픽 · 홍콩",
     "옥토퍼스 보증금 50", "공항철도 120",
     "피크트램 82/116 · 스타페리 5.0  |  2026.12", 0.5,
     "v93-hongkong-tips-og.jpg"),
    ("bangkok-thailand-travel-tips-scam-guide",
     "Templo Wat Arun, Bangkok, Tailandia, 2013-08-22, DD 30.jpg",
     "방콕 왓아룬 사원과 짜오프라야강", "트립픽 · 방콕",
     "왕궁 500바트", "왓포 300바트",
     "BTS 17~65바트 · 복장 규정  |  2026.12", 0.5,
     "v93-bangkok-tips-og.jpg"),
    ("danang-vietnam-travel-tips-essentials-guide",
     "My Khe Beach, Da Nang, Vietnam.jpg",
     "다낭 미케 비치의 백사장", "트립픽 · 다낭",
     "그랩 5km 5만동", "마사지 20만동",
     "바나힐 100만동 · 45일 무비자  |  2026.12", 0.5,
     "v93-danang-tips-og.jpg"),
    ("singapore-travel-tips-etiquette-fine-guide",
     "Marina Bay Sands (230913).jpg",
     "싱가포르 마리나베이 샌즈와 스카이라인", "트립픽 · 싱가포르",
     "취식 최대 500", "호커 트레이 반납",
     "GST 9% · 12월 30도  |  2026.12", 0.5,
     "v93-singapore-tips-og.jpg"),
    ("bali-indonesia-travel-tips-essentials-guide",
     "1 Tegalalang rice terrace ubud bali.jpg",
     "발리 우붓 테갈랄랑 계단식 논", "트립픽 · 발리",
     "관광세 150,000", "도착비자 500,000",
     "그랩 제한 · 12월 우기  |  2026.12", 0.5,
     "v93-bali-tips-og.jpg"),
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
    V93.mkdir(parents=True, exist_ok=True)
    hero = crop_ratio(Image.open(src), 1200, 800, top)
    hp = V93 / f"{slug}.jpg"
    hero.save(hp, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        hero.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V93 / f"{slug}-{w}.webp", "WEBP", quality=78, method=6)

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
