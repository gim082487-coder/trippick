#!/usr/bin/env python3
"""v97 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP)와 OG(1200×630) 생성.

    python3 tools/v97_images.py            # 전체
    python3 tools/v97_images.py b1         # 배치1 5편
    python3 tools/v97_images.py b2         # 배치2 5편
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v97_src"
V97 = ROOT / "images" / "v97"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")
API = "https://commons.wikimedia.org/w/api.php"
UA = "trippick-guide-builder/1.0 (contact: gim082487@gmail.com)"

B1 = [
    ("fukuoka-dazaifu-yanagawa-nishitetsu-pass-guide",
     "DazaifuTenmangu.jpg",
     "다자이후 천만궁 로몬", "트립픽 · 후쿠오카",
     "패스 3,620엔", "다자이후+야나가와",
     "뱃놀이 2,200엔 · 텐진 480엔  |  2026.12", 0.5,
     "v97-dazaifu-og.jpg"),
    ("danang-marble-mountains-hoian-basket-boat-guide",
     "Buddhist temple complex on the Thuy Son, Da Nang Marble Mountains (2024) - img 01.jpg",
     "다낭 오행산 수이선의 사찰", "트립픽 · 다낭",
     "오행산 40,000동", "바구니배 90,000동",
     "엘리베이터 15,000동 별도  |  2026.12", 0.5,
     "v97-marble-og.jpg"),
    ("paris-versailles-palace-ticket-rer-c-guide",
     "Parc de Versailles, parterre de Latone, bassin de Latone 05.jpg",
     "베르사유 정원의 라토나 분수", "트립픽 · 베르사유",
     "패스포트 35유로", "RER C 2.55유로",
     "분수쇼 주말 · 월 휴관  |  2026.12", 0.5,
     "v97-versailles-og.jpg"),
    ("nhatrang-vinwonders-cable-car-ticket-guide",
     "Vinpearl Cable Car to Hon Tre, Nha Trang, Khanh Hoa.jpg",
     "나트랑 혼째섬으로 이어지는 빈펄 케이블카", "트립픽 · 나트랑",
     "1,050,000동", "케이블카 포함",
     "08:30~22:00 · 막차 21:45  |  2026.12", 0.5,
     "v97-vinwonders-og.jpg"),
    ("jeju-udo-ferry-electric-car-rental-guide",
     "Udo, Jeju Province, South Korea 07.jpg",
     "우도 서빈백사의 산호 모래 해변", "트립픽 · 제주 우도",
     "왕복 11,000원", "막배 17:00",
     "렌터카 반입 제한 · 전기차 3만원~  |  2026.12", 0.5,
     "v97-udo-og.jpg"),
]

B2 = [
    ("cebu-oslob-whaleshark-kawasan-canyoneering-guide",
     "Whale shark in Oslob, Cebu 02.jpg",
     "오슬롭 앞바다의 고래상어", "트립픽 · 세부",
     "고래상어 1,500페소", "새벽 4시 출발",
     "선크림 금지 · 가와산 캐녀닝  |  2026.12", 0.5,
     "v97-oslob-og.jpg"),
    ("guam-dolphin-watching-underwater-world-guide",
     "Sailboat with Two Lovers Point in Tumon Bay, Guam.jpg",
     "투몬 베이와 사랑의 절벽", "트립픽 · 괌",
     "돌핀크루즈 $66", "사랑의 절벽 $3",
     "수족관은 2027년 봄 재개장  |  2026.12", 0.5,
     "v97-guam-og.jpg"),
    ("okinawa-kerama-snorkeling-ferry-tokashiki-guide",
     "Japan, Okinawa prefecture, Tokashiki Island - clear seawater 2009.jpg",
     "도카시키섬의 맑은 바다와 산호", "트립픽 · 오키나와",
     "페리 4,180엔", "아하렌 버스 400엔",
     "켈라마 블루 · 40분  |  2026.12", 0.5,
     "v97-tokashiki-og.jpg"),
    ("chiangmai-doi-inthanon-national-park-tour-guide",
     "Phra Maha Dhatu Naphamethinidon and Naphaphonphumisiri Pagoda - Doi Inthanon.jpg",
     "도이인타논의 쌍둥이 왕실 파고다", "트립픽 · 치앙마이",
     "입장 300바트", "해발 2,565m",
     "파고다 100바트 · 일출 06:44  |  2026.12", 0.5,
     "v97-inthanon-og.jpg"),
    ("singapore-sentosa-skyline-luge-cable-car-guide",
     "Sentosa Luge and Skyride, Sentosa, Aug 06.JPG",
     "센토사 스카이라인 루지와 스카이라이드", "트립픽 · 싱가포르",
     "루지 3회 S$31", "스카이패스 S$32.90",
     "윙스 오브 타임 19:40  |  2026.12", 0.5,
     "v97-sentosa-og.jpg"),
]

JOBS = B1 + B2


def api(params: dict) -> dict:
    q = urllib.parse.urlencode(params)
    out = subprocess.run(["curl", "-s", "--max-time", "60", "-A", UA, f"{API}?{q}"],
                         capture_output=True, text=True).stdout
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        return {}


def fetch_source(title: str, dest: Path) -> dict | None:
    dest.parent.mkdir(parents=True, exist_ok=True)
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
    V97.mkdir(parents=True, exist_ok=True)
    hero = crop_ratio(Image.open(src), 1200, 800, top)
    hp = V97 / f"{slug}.jpg"
    hero.save(hp, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        hero.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V97 / f"{slug}-{w}.webp", "WEBP", quality=78, method=6)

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
    pick = sys.argv[1] if len(sys.argv) > 1 else "all"
    jobs = B1 if pick == "b1" else B2 if pick == "b2" else JOBS
    data = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    out = {}
    if (ROOT / "tools" / "v97_credits.json").exists():
        out = json.loads((ROOT / "tools" / "v97_credits.json").read_text(encoding="utf-8"))
    for job in jobs:
        hp, ogp, cred, alt = make(job)
        data["photos"][f"v97/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v97_src/{job[0]}.jpg",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v97_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
