#!/usr/bin/env python3
"""v81 이미지 — 신규 가이드 8편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v81_images.py

사진 출처는 data/photo_credits.json 의 v81 항목에 기록한다.
위키미디어 공용 8장을 images/v81_src/에 2026-12-01 내려받았다(tools/v81_fetch_photos.py).
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V81 = ROOT / "images" / "v81"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "sendai-zao-snow-monster-ginzan-onsen-course",
        "src": "images/v81_src/zao.jpg",
        "alt": "눈과 서리가 붙어 만들어진 자오의 수빙 지대",
        "credit": "사진: Suz-b / Wikimedia Commons, CC BY-SA 3.0",
        "og": "v81-zao-og.jpg", "kicker": "트립픽 · 센다이·자오 3박4일",
        "title": "자오 로프웨이 왕복 4,600엔", "title2": "긴잔 셔틀은 예약제",
        "sub": "지조산 정상 1,661m  |  긴잔 왕복 700~1,200엔  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "matsuyama-dogo-onsen-shimanami-course",
        "src": "images/v81_src/dogo.jpg",
        "alt": "마쓰야마 도고온천 본관의 목조 삼층 건물",
        "credit": "사진: z tanuki / Wikimedia Commons, CC BY 3.0",
        "og": "v81-dogo-og.jpg", "kicker": "트립픽 · 마쓰야마·시마나미 2박3일",
        "title": "도고온천 신노유 700엔", "title2": "시마나미 자전거 3,000엔",
        "sub": "이요철도 250엔  |  본관 전관 재개관  |  2026.12 확인",
        "top": 0.4,
    },
    {
        "slug": "kobe-himeji-kinosaki-onsen-course",
        "src": "images/v81_src/kinosaki.jpg",
        "alt": "기노사키 온천의 강변과 온천 거리",
        "credit": "사진: 663highland / Wikimedia Commons, CC BY 2.5",
        "og": "v81-kinosaki-og.jpg", "kicker": "트립픽 · 고베·히메지·기노사키",
        "title": "히메지성 2,500엔", "title2": "외탕 1일권 1,500엔",
        "sub": "三宮–姫路 960엔·41분  |  외탕 1곳 800엔  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "okinawa-winter-whale-watching-course",
        "src": "images/v81_src/whale.jpg",
        "alt": "수면 위로 뛰어오르는 혹등고래",
        "credit": "사진: Giles Laurent / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v81-whale-og.jpg", "kicker": "트립픽 · 오키나와 겨울 3박4일",
        "title": "고래 투어 5,500엔부터", "title2": "야에다케 벚꽃 1/16~31",
        "sub": "시즌 12/19~4/4  |  츄라우미 2,180엔  |  2026.12 확인",
        "top": 0.4,
    },
    {
        "slug": "thai-songkran-chiangmai-bangkok-guide",
        "src": "images/v81_src/songkran.jpg",
        "alt": "방콕 실롬 거리의 송끄란 물놀이 인파",
        "credit": "사진: Chainwit. / Wikimedia Commons, CC BY 4.0",
        "og": "v81-songkran-og.jpg", "kicker": "트립픽 · 태국 송끄란",
        "title": "4월 13~15일 사흘", "title2": "물놀이는 밤 10시까지",
        "sub": "방콕·치앙마이  |  방수 파우치 50~100바트  |  2026.12 확인",
        "top": 0.4,
    },
    {
        "slug": "vietnam-sapa-fansipan-sleeper-train-guide",
        "src": "images/v81_src/fansipan.jpg",
        "alt": "사파 계단식 논 위로 이어지는 판시판 케이블카",
        "credit": "사진: Vivu Vietnam / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v81-fansipan-og.jpg", "kicker": "트립픽 · 사파·판시판 2박3일",
        "title": "판시판 케이블카 850,000동", "title2": "야간열차 4인칸 440,000동",
        "sub": "케이블카 15~20분  |  리무진 350,000동  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "japan-ski-niseko-hakuba-gala-yuzawa-guide",
        "src": "images/v81_src/niseko.jpg",
        "alt": "설면이 펼쳐진 니세코 스키장 슬로프",
        "credit": "사진: Excellent moniteur de ski / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v81-ski-og.jpg", "kicker": "트립픽 · 일본 스키장 4곳 비교",
        "title": "니세코 13,500엔", "title2": "갈라유자와 8,000엔",
        "sub": "루스츠 16,700엔  |  도쿄→갈라 71분  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "airplane-seat-upgrade-mileage-lounge-guide",
        "src": "images/v81_src/lounge.jpg",
        "alt": "공항 라운지의 좌석과 창가 전망",
        "credit": "사진: Randy Breese / Wikimedia Commons, CC BY 2.0",
        "og": "v81-lounge-og.jpg", "kicker": "트립픽 · 좌석·마일리지·라운지",
        "title": "레그룸 30,000원부터", "title2": "라운지는 실적 채워야",
        "sub": "출발 48시간 전까지  |  동반 US$27  |  2026.12 확인",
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
    V81.mkdir(parents=True, exist_ok=True)
    src = ROOT / job["src"]
    im = crop_ratio(Image.open(src), 1200, 800, job.get("top", 0.45))
    p = V81 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V81 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6)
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
        pri["photos"][f"v81/{job['slug']}"] = {
            "credit": job["credit"], "alt": job["alt"],
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": job["src"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
