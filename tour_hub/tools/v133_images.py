#!/usr/bin/env python3
"""v133 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v133_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v133_src"
DEST = ROOT / "images" / "v133"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("jamaica-montego-bay-ocho-rios-kingston-4n5d-guide", "jamaica.jpg",
     "오초리오스 던스리버폴스의 계단식 폭포", "트립픽 · 자메이카 몬테고베이·오초리오스·킹스턴",
     "자메이카", "4박5일 · 몬테고베이·오초리오스·킹스턴",
     "무비자 90일 · 던스리버폴스 25달러 · 밥 말리 뮤지엄 25달러 · 2인 약 700만 원  |  2027.01", 0.5,
     "v133-jamaica-og.jpg"),
    ("north-macedonia-skopje-ohrid-3n4d-guide", "macedonia.jpg",
     "오흐리드 호수 절벽 위의 성 요한 카네오 교회", "트립픽 · 북마케도니아 스코페·오흐리드",
     "북마케도니아", "3박4일 · 스코페·오흐리드",
     "무비자 90일 · 카네오 교회 150디나르 · 사무엘 성채 150디나르 · 2인 약 331만 원  |  2027.01", 0.5,
     "v133-macedonia-og.jpg"),
    ("belize-belize-city-san-ignacio-caye-caulker-4n5d-guide", "belize.jpg",
     "산이그나시오 수난투니치의 엘 카스티요 피라미드", "트립픽 · 벨리즈 카이커컬커·산이그나시오",
     "벨리즈", "4박5일 · 카이커컬커·산이그나시오",
     "무비자 90일·ESTA · ATM 케이브 145달러 · 수난투니치 BZ$25 · 2인 약 612만 원  |  2027.01", 0.5,
     "v133-belize-og.jpg"),
    ("el-salvador-san-salvador-santa-ana-suchitoto-3n4d-guide", "elsalvador.jpg",
     "산타아나 화산(일라마테펙)의 화구와 호수", "트립픽 · 엘살바도르 산살바도르·산타아나·수치토토",
     "엘살바도르", "3박4일 · 산살바도르·산타아나·수치토토",
     "CA-4 무비자 90일 · 산타아나 화산 6달러 · 타수말 5달러 · 2인 약 507만 원  |  2027.01", 0.5,
     "v133-elsalvador-og.jpg"),
    ("madagascar-antananarivo-andasibe-4n5d-guide", "madagascar.jpg",
     "안다시베 숲의 인드리(Indri indri)", "트립픽 · 마다가스카르 안타나나리보·안다시베",
     "마다가스카르", "4박5일 · 안타나나리보·안다시베",
     "비자 35달러 · 안다시베 입장 45,000아리아리 · 인드리 가이드 25,000 · 2인 약 497만 원  |  2027.01", 0.4,
     "v133-madagascar-og.jpg"),
]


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


def credit_for(name: str) -> str:
    meta = json.loads((SRC / "meta.json").read_text(encoding="utf-8")).get(name, {})
    artist = meta.get("artist") or "Wikimedia Commons"
    lic = meta.get("license") or "CC"
    return f"사진: {artist} / Wikimedia Commons, {lic}"


def make(job):
    slug, srcname, alt, kicker, t1, t2, sub, top, ogname = job
    cred = credit_for(srcname)
    src = SRC / srcname
    if not src.exists() or src.stat().st_size < 20000:
        raise RuntimeError(f"사진 없음: {srcname}")
    DEST.mkdir(parents=True, exist_ok=True)
    hero = crop_ratio(Image.open(src), 1200, 800, top)
    hp = DEST / f"{slug}.jpg"
    hero.save(hp, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        hero.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            DEST / f"{slug}-{w}.webp", "WEBP", quality=78, method=6)

    W, H = 1200, 630
    img = crop_ratio(Image.open(src), W, H, top)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(shade)
    for x in range(W):
        a = int(210 * max(0.0, 1 - x / (W * 1.12)))
        d.rectangle([x, 0, x + 1, H], fill=(7, 18, 33, a))
    d.rectangle([0, H - 190, W, H], fill=(7, 18, 33, 130))
    img = Image.alpha_composite(img.convert("RGBA"), shade).convert("RGB")
    d = ImageDraw.Draw(img)
    x, y = 68, 140
    d.text((x, y), kicker, font=font(FONT_NOTO, 29), fill=(196, 219, 255))
    y += 62
    d.text((x, y), t1, font=font(FONT_BOLD, 50), fill=(255, 255, 255))
    y += 72
    d.text((x, y), t2, font=font(FONT_BOLD, 50), fill=(255, 255, 255))
    y += 84
    d.text((x, y), sub, font=font(FONT_NOTO, 22), fill=(221, 231, 243))
    d.ellipse([x, H - 74, x + 15, H - 59], fill=(27, 92, 240))
    d.text((x + 26, H - 82), "trippick.pages.dev", font=font(FONT_NOTO, 26), fill=(226, 234, 244))
    OG.mkdir(parents=True, exist_ok=True)
    ogp = OG / ogname
    img.save(ogp, "JPEG", quality=88, optimize=True, progressive=True)
    return hp, ogp, cred, alt


def main() -> int:
    data = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    out = {}
    for job in JOBS:
        hp, ogp, cred, alt = make(job)
        data["photos"][f"v133/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v133_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v133_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
