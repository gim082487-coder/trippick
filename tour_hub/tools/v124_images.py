#!/usr/bin/env python3
"""v124 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP 480/720/960)와 OG(1200×630) 생성.

    python3 tools/v124_images.py
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v124_src"
DEST = ROOT / "images" / "v124"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

# slug, source, alt, kicker, line1, line2, sub, crop-top, og name
JOBS = [
    ("naples-amalfi-positano-capri-4n5d-guide", "naples.jpg",
     "포지타노 해안 절벽 마을의 알록달록한 집들", "트립픽 · 이탈리아 남부",
     "나폴리·아말피·카프리", "4박5일 · 폼페이 €20",
     "Alibus €5 · SITA €2.50 · 2인 약 387만 원  |  2026.12", 0.5,
     "v124-naples-og.jpg"),
    ("tenerife-costa-adeje-teide-5n7d-guide", "tenerife.jpg",
     "테이데 화산과 테이데 국립공원의 카냐다스 풍경", "트립픽 · 스페인 테네리페",
     "테네리페 5박7일", "테이데 케이블카 €43 · 12월 22℃",
     "TITSA 40번 €3.70 · 시암파크 €44  |  2026.12", 0.5,
     "v124-tenerife-og.jpg"),
    ("guilin-yangshuo-longji-3n4d-guide", "guilin.jpg",
     "양숴 리강과 카르스트 봉우리를 달리는 유람선", "트립픽 · 중국 구이린",
     "구이린·양숴·룽지", "4박5일 · 리강 유람선 215위안",
     "무비자 30일 · 룽지 80위안  |  2026.12", 0.5,
     "v124-guilin-og.jpg"),
    ("toronto-niagara-falls-4n5d-guide", "toronto.jpg",
     "토론토 스카이라인과 CN 타워", "트립픽 · 캐나다 토론토",
     "토론토·나이아가라", "4박5일 · CN 타워 CA$47",
     "UP Express CA$9.25 · Wonder Pass CA$70  |  2026.12", 0.5,
     "v124-toronto-og.jpg"),
    ("mauritius-port-louis-le-morne-5n7d-guide", "mauritius.jpg",
     "르몬 브라방 산을 배경으로 한 모리셔스 르몬 해변", "트립픽 · 모리셔스",
     "모리셔스 5박7일", "무비자 90일 · 샴아렐 800루피",
     "르몬 해변 · 일레오세르프 · 12월 30℃  |  2026.12", 0.5,
     "v124-mauritius-og.jpg"),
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
        data["photos"][f"v124/{job[0]}"] = {
            "credit": cred, "alt": alt,
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v124_src/{job[1]}",
        }
        out[job[0]] = cred
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:70]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "tools" / "v124_credits.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
