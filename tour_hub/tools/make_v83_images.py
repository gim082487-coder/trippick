#!/usr/bin/env python3
"""v83 이미지 — 신규 가이드 8편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v83_images.py

사진 출처는 data/photo_credits.json 의 v83 항목에 기록한다.
위키미디어 공용 사진을 images/v83_src/에 2026-12-02 내려받았다(tools/v83_fetch_photos.py).
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V83 = ROOT / "images" / "v83"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "tokyo-subway-pass-vs-suica-guide",
        "src": "images/v83_src/tokyo.jpg",
        "alt": "도쿄 지하철 긴자선 승강장과 스크린도어",
        "credit": "사진: Nesnad / Wikimedia Commons, CC BY 4.0",
        "og": "v83-tokyo-og.jpg", "kicker": "트립픽 · 도쿄 지하철 패스",
        "title": "72시간 2,000엔", "title2": "하루 3.8회면 본전",
        "sub": "24h 1,000엔  |  야마노테선 불가  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "paris-museum-pass-vs-individual-tickets-guide",
        "src": "images/v83_src/louvre.jpg",
        "alt": "파리 루브르 박물관 나폴레옹 광장의 유리 피라미드",
        "credit": "사진: Benh LIEU SONG / Wikimedia Commons, CC BY 2.5",
        "og": "v83-paris-og.jpg", "kicker": "트립픽 · 파리 뮤지엄패스",
        "title": "2일권 85유로", "title2": "루브르는 32유로",
        "sub": "4곳이면 본전  |  예약 필수  |  2026.12 확인",
        "top": 0.42,
    },
    {
        "slug": "singapore-sentosa-universal-studios-guide",
        "src": "images/v83_src/sentosa.jpg",
        "alt": "센토사 유니버설 스튜디오 싱가포르 입구의 지구본",
        "credit": "사진: Cempaka Source / Wikimedia Commons, CC BY-SA 3.0",
        "og": "v83-singapore-og.jpg", "kicker": "트립픽 · 센토사·USS",
        "title": "입장은 4달러", "title2": "USS 76~89달러",
        "sub": "익스프레스 140달러  |  루지 4회 34달러  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "osaka-hankyu-hanshin-pass-vs-icoca-guide",
        "src": "images/v83_src/hankyu.jpg",
        "alt": "오사카 우메다역 한큐 전철 승강장",
        "credit": "사진: MaedaAkihiko / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v83-osaka-og.jpg", "kicker": "트립픽 · 한큐·한신 패스",
        "title": "700엔 패스는 없음", "title2": "지금은 1,300엔",
        "sub": "교토 왕복 820엔  |  이코카가 답  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "guam-saipan-rental-car-license-guide",
        "src": "images/v83_src/guam.jpg",
        "alt": "괌 투몬 베이 해변과 하얀 모래",
        "credit": "사진: Daderot / Wikimedia Commons, CC0",
        "og": "v83-guam-og.jpg", "kicker": "트립픽 · 괌·사이판 렌터카",
        "title": "한국 면허 30일", "title2": "최고 속도 45mph",
        "sub": "CDW 17~22달러  |  스쿨버스 양방향 정지  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "vietnam-danang-bana-hills-cablecar-guide",
        "src": "images/v83_src/banahills.jpg",
        "alt": "다낭 바나힐 골든브릿지와 거대한 손 석상",
        "credit": "사진: Vivu Vietnam / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v83-danang-og.jpg", "kicker": "트립픽 · 다낭 바나힐",
        "title": "입장 100만 동", "title2": "뷔페 콤보 130만",
        "sub": "그랩 왕복 70만 동  |  08시 입장  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "london-oyster-vs-contactless-card-guide",
        "src": "images/v83_src/london.jpg",
        "alt": "런던 지하철역 개찰구와 카드 리더기",
        "credit": "사진: ell brown / Wikimedia Commons, CC BY-SA 2.0",
        "og": "v83-london-og.jpg", "kicker": "트립픽 · 런던 교통카드",
        "title": "오이스터 10.50", "title2": "컨택트리스는 0원",
        "sub": "1~2존 상한 8.90  |  히드로 15.50  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "hongkong-macau-ferry-turbojet-cotai-guide",
        "src": "images/v83_src/sheungwan.jpg",
        "alt": "홍콩 셩완 순탁센터와 마카오 페리 터미널",
        "credit": "사진: Yaibote Hopait / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v83-hongkong-og.jpg", "kicker": "트립픽 · 홍콩-마카오",
        "title": "페리 194달러", "title2": "금바는 65달러",
        "sub": "2인 왕복 9만원 차  |  밤엔 금바  |  2026.12 확인",
        "top": 0.45,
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
    V83.mkdir(parents=True, exist_ok=True)
    src = ROOT / job["src"]
    im = crop_ratio(Image.open(src), 1200, 800, job.get("top", 0.45))
    p = V83 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V83 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6)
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
        pri["photos"][f"v83/{job['slug']}"] = {
            "credit": job["credit"], "alt": job["alt"],
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": job["src"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
