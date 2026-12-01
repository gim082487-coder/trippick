#!/usr/bin/env python3
"""v82 이미지 — 신규 가이드 8편 히어로(1200×800 + WebP 480/720/960)와 OG(1200×630).

    python3 tools/make_v82_images.py

사진 출처는 data/photo_credits.json 의 v82 항목에 기록한다.
위키미디어 공용 사진을 images/v82_src/에 2026-12-01 내려받았다(tools/v82_fetch_photos.py).
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
V82 = ROOT / "images" / "v82"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

GUIDES = [
    {
        "slug": "kanazawa-shirakawago-toyama-alpine-course",
        "src": "images/v82_src/kenrokuen.jpg",
        "alt": "눈이 덮인 겐로쿠엔 정원의 등롱과 소나무",
        "credit": "사진: tab2_dawa / Wikimedia Commons, CC BY 2.0",
        "og": "v82-kanazawa-og.jpg", "kicker": "트립픽 · 가나자와·시라카와고 3박4일",
        "title": "시라카와고 버스 2,900엔", "title2": "알펜루트는 4월 재개",
        "sub": "겐로쿠엔 320엔  |  오기자와~무로도 12,300엔  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "aomori-hakodate-tohoku-winter-course",
        "src": "images/v82_src/hakodate.jpg",
        "alt": "하코다테산에서 내려다본 하코다테 야경",
        "credit": "사진: Satellizer / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v82-hakodate-og.jpg", "kicker": "트립픽 · 아오모리·하코다테 3박4일",
        "title": "도쿄→하코다테 3시간 57분", "title2": "패스 40,000엔",
        "sub": "로프웨이 1,800엔  |  겨울 막차 20:30  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "dubrovnik-split-plitvice-croatia-course",
        "src": "images/v82_src/dubrovnik.jpg",
        "alt": "두브로브니크 구시가와 성벽, 붉은 지붕",
        "credit": "사진: donald judge / Wikimedia Commons, CC BY 2.0",
        "og": "v82-croatia-og.jpg", "kicker": "트립픽 · 크로아티아 5박6일",
        "title": "성벽 12월 20유로", "title2": "플리트비체 10유로",
        "sub": "성수기 40유로  |  쿠나 없음·유로  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "norway-fjords-flam-bergen-oslo-course",
        "src": "images/v82_src/flam.jpg",
        "alt": "플롬 마을과 네뢰이피오르드의 물빛",
        "credit": "사진: Harvey Barrison / Wikimedia Commons, CC BY-SA 2.0",
        "og": "v82-norway-og.jpg", "kicker": "트립픽 · 노르웨이 피오르드 4박5일",
        "title": "플롬산악열차 538크로네", "title2": "크루즈 550크로네",
        "sub": "베르겐선 359크로네~  |  플뢰이바넨 145  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "seoul-lotteworld-everland-ticket-transfer-guide",
        "src": "images/v82_src/everland.jpg",
        "alt": "에버랜드 매직트리와 겨울 조명",
        "credit": "사진: Wikiwater2020 / Wikimedia Commons, CC BY-SA 3.0",
        "og": "v82-themepark-og.jpg", "kicker": "트립픽 · 에버랜드·롯데월드 비교",
        "title": "에버랜드 12월 55,000원", "title2": "롯데월드 온라인 46,900원",
        "sub": "한국민속촌 17,000원  |  서울스카이 33,000원  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "japan-drugstore-matsukiyo-donki-shopping-guide",
        "src": "images/v82_src/drugstore.jpg",
        "alt": "일본 마쓰모토키요시 드럭스토어 매장",
        "credit": "사진: Mr.ちゅらさん / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v82-drugstore-og.jpg", "kicker": "트립픽 · 일본 드럭스토어 4곳",
        "title": "면세는 출국 후 환급", "title2": "5,000엔부터",
        "sub": "2026-11-01 제도 변경  |  돈키 쿠폰 5~7%  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "malaysia-penang-ipoh-langkawi-course",
        "src": "images/v82_src/langkawi.jpg",
        "alt": "랑카위 섬과 바다, 케이블카 상부역",
        "credit": "사진: Marufish / Wikimedia Commons, CC BY-SA 2.0",
        "og": "v82-malaysia-og.jpg", "kicker": "트립픽 · 페낭·이포·랑카위 4박5일",
        "title": "페낭힐 40링깃", "title2": "스카이캡 55~87링깃",
        "sub": "KL→이포 48링깃  |  페리 2링깃  |  2026.12 확인",
        "top": 0.45,
    },
    {
        "slug": "usa-sanfrancisco-yosemite-monterey-course",
        "src": "images/v82_src/goldengate.jpg",
        "alt": "샌프란시스코 금문교 전경",
        "credit": "사진: Daniel L. Lu / Wikimedia Commons, CC BY-SA 4.0",
        "og": "v82-usa-og.jpg", "kicker": "트립픽 · 샌프란시스코·요세미티 4박5일",
        "title": "요세미티 예약 없음", "title2": "비거주자 1인 $100",
        "sub": "알카트라즈 $47.95  |  뮤니 $2.85  |  2026.12 확인",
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
    V82.mkdir(parents=True, exist_ok=True)
    src = ROOT / job["src"]
    im = crop_ratio(Image.open(src), 1200, 800, job.get("top", 0.45))
    p = V82 / f"{job['slug']}.jpg"
    im.save(p, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        im.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V82 / f"{job['slug']}-{w}.webp", "WEBP", quality=78, method=6)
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
        pri["photos"][f"v82/{job['slug']}"] = {
            "credit": job["credit"], "alt": job["alt"],
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": job["src"],
        }
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(pri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
