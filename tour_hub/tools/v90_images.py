#!/usr/bin/env python3
"""v90 이미지 — 위키미디어 사진으로 히어로(1200×800·WebP)와 OG(1200×630) 생성.

    python3 tools/v90_images.py b1     # 배치 1만
    python3 tools/v90_images.py all
"""
from __future__ import annotations

import json
import subprocess
import sys
import urllib.parse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "v90_src"
V90 = ROOT / "images" / "v90"
OG = ROOT / "images" / "og"
FONT_BOLD = Path("/workspace/tmp_font/Pretendard-Bold.otf")
FONT_NOTO = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")
API = "https://commons.wikimedia.org/w/api.php"

JOBS = [
    ("b1", "tokyo-shibuya-sky-reservation-sunset-guide", "Tokyo Tower and Skyscrapers from Shibuya Sky Observation Deck (53416648661).jpg",
     "시부야 스카이 옥상에서 본 도쿄 타워와 도심", "트립픽 · 시부야 스카이", "3,400엔과", "매진 대안", "2주 전 0시 예약  |  2026.12 확인", 0.45),
    ("b1", "tokyo-teamlab-planets-vs-borderless-guide", "Photos at teamlab planets tokyo.jpg",
     "팀랩 플래닛의 물과 빛 설치 작품", "트립픽 · 팀랩 비교", "플래닛 3,800엔", "보더리스 3,400엔", "12월은 3,800~4,800엔  |  2026.12", 0.5),
    ("b1", "tokyo-shinjuku-haneda-airport-limousine-guide", "Views of Haneda airport near Terminal 3.jpg",
     "하네다공항 제3터미널 전경", "트립픽 · 하네다 → 신주쿠", "게이큐 590엔", "리무진 1,400엔", "신주쿠까지 45~60분  |  2026.12 확인", 0.5),
    ("b1", "osaka-umeda-sky-hepfive-nightview-guide", "Umeda Sky Building, Osaka, November 2016 -01.jpg",
     "우메다 스카이빌딩 전경", "트립픽 · 우메다 야경", "공중정원 2,000엔", "헵파이브 1,000엔", "주유패스 15시까지 무료  |  2026.12", 0.45),
    ("b1", "osaka-dotonbori-shinsekai-night-food-guide", "Dotonbori at night 2020-01-27 1.jpg",
     "밤의 도톤보리 운하와 간판", "트립픽 · 오사카 야식", "하루 4,000~7,500엔", "도톤보리·신세카이", "타코야키 630엔  |  2026.12 확인", 0.45),
    ("b1", "kyoto-uji-byodoin-matcha-halfday-guide", "Phoenix Hall, Byodo-in, November 2016 -01.jpg",
     "우지 뵤도인 봉황당과 연못", "트립픽 · 교토 우지", "뵤도인 700엔", "말차 반나절", "JR 17분·내부 300엔  |  2026.12", 0.45),
    ("b1", "fukuoka-hakata-tenjin-shopping-taxfree-guide", "Canal City Hakata 2011.jpg",
     "하카타 캐널시티와 운하", "트립픽 · 후쿠오카 쇼핑", "면세 리펀드", "11월 1일부터", "공항 세관 키오스크  |  2026.12 확인", 0.5),
    ("b1", "okinawa-kokusai-street-senagajima-guide", "Naha Kokusai Street 202005 02.jpg",
     "나하 국제거리 상점가", "트립픽 · 오키나와 시내", "모노레일 290엔", "세나가시마 노을", "1일권 1,000엔  |  2026.12 확인", 0.45),
    ("b1", "sapporo-otaru-biei-bus-tour-vs-jr-guide", "Essential Biei (HOKKAIDO-JAPAN) (2371081681).jpg",
     "비에이의 언덕과 설경", "트립픽 · 삿포로 근교", "비에이 버스투어", "5만 원 vs JR", "오타루 800엔  |  2026.12 확인", 0.45),
    ("b1", "nagoya-legoland-nabana-no-sato-guide", "Nabana no Sato Illumination.jpg",
     "나바나노사토 겨울 일루미네이션", "트립픽 · 나고야", "레고랜드 4,900엔", "나바나 3,000엔", "1박 2일 코스  |  2026.12 확인", 0.5),
    ("b2", "taipei-ximending-raohe-nightmarket-food-guide", "Raohe Night Market 2022.jpg",
     "라오허제 야시장 입구", "트립픽 · 타이베이 야시장", "야시장 1인 300NT", "세 곳 비교", "라오허 17:00~00:00  |  2026.12", 0.45),
    ("b2", "taiwan-taichung-sunmoonlake-2n3d-guide", "Sun Moon Lake, 2016-09-11.jpg",
     "일월담 호수와 산", "트립픽 · 타이중·일월담", "버스 193NT", "케이블카 420NT", "2박 3일 코스  |  2026.12 확인", 0.45),
    ("b2", "hongkong-disneyland-ticket-premier-access-guide", "Disneyland Hong Kong China 10.jpg",
     "홍콩 디즈니랜드 성", "트립픽 · 홍콩 디즈니", "1일권 669HKD", "프리미어 199HKD", "티어별 요금  |  2026.12 확인", 0.5),
    ("b2", "macau-cotai-strip-free-shuttle-gondola-guide", "Venetian (98716).jpg",
     "베네시안 마카오 외관", "트립픽 · 마카오 코타이", "무료 셔틀", "곤돌라 165MOP", "코타이 야경 코스  |  2026.12", 0.45),
    ("b2", "bangkok-icon-siam-jodd-fairs-nightmarket-guide", "Approaching Iconsiam from Chao Phraya River, Bangkok.jpg",
     "차오프라야강에서 본 아이콘시암", "트립픽 · 방콕", "아이콘시암", "보트 12바트", "쩟페어 야시장  |  2026.12 확인", 0.45),
    ("b2", "bangkok-pattaya-sanctuary-of-truth-2n3d-guide", "Sanctuary of Truth 2016-02-19-02.jpg",
     "파타야 진리의 성전", "트립픽 · 방콕-파타야", "진리의 성전 500바트", "버스 144바트", "2박 3일 코스  |  2026.12", 0.45),
    ("b2", "chiangmai-nimman-sunday-market-cafe-guide", "Chiang Mai sunday evening walking street.jpg",
     "치앙마이 선데이 마켓", "트립픽 · 치앙마이", "선데이 마켓", "썽태우 30바트", "님만 카페 70바트  |  2026.12", 0.45),
    ("b2", "danang-hoi-an-basket-boat-han-market-guide", "Lanterns in Hoi An 2.jpg",
     "호이안 올드타운 등불", "트립픽 · 다낭·호이안", "바구니배 9만동", "올드타운 12만동", "반나절 코스  |  2026.12 확인", 0.45),
    ("b2", "nha-trang-vinwonders-mud-spa-course-guide", "Nha Trang Bay and Vinwonders. Nha Trang, Vietnam. June 2025.jpg",
     "나트랑 혼째섬과 빈원더스", "트립픽 · 나트랑", "빈원더스 105만동", "머드스파 10.8만동", "시내 코스  |  2026.12 확인", 0.5),
    ("b2", "phu-quoc-grand-world-kiss-of-the-sea-guide", "2023-07-30 Grand World Phú Quốc 202418.jpg",
     "푸꾸옥 그랜드월드 운하", "트립픽 · 푸꾸옥", "키스오브더씨", "3만 7천 원~", "그랜드월드 무료  |  2026.12", 0.45),
    ("b3", "singapore-changi-jewel-rain-vortex-guide", "Rain Vortex Jewel Changi Airport.jpg",
     "창이공항 주얼 레인보텍스", "트립픽 · 창이 주얼", "폭포 무료", "짐보관 S$11", "쇼 20:00·21:00  |  2026.12", 0.45),
    ("b3", "bali-nusa-penida-east-west-tour-guide", "Kelingking Beach (T-Rex Bay) of Nusa Penida, Bali (2025) - img 07.jpg",
     "누사페니다 켈링킹 비치", "트립픽 · 발리 누사페니다", "보트 20만 루피아", "동부 vs 서부", "데이투어 비교  |  2026.12", 0.45),
    ("b3", "paris-eiffel-tower-summit-reservation-guide", "Eiffel Tower sunset skyline (Unsplash).jpg",
     "노을 진 파리와 에펠탑", "트립픽 · 파리 에펠탑", "정상 36.70유로", "2층 23.50유로", "60일 전 예약  |  2026.12", 0.45),
    ("b3", "london-harry-potter-studio-booking-guide", "Entrance to the Making of Harry Potter studio tour.jpg",
     "해리포터 스튜디오 입구", "트립픽 · 런던 해리포터", "성인 £58.50", "유스턴 20분", "매진 대안  |  2026.12 확인", 0.45),
    ("b3", "barcelona-sagrada-familia-park-guell-guide", "Sagrada Familia March 2015-10a.jpg",
     "바르셀로나 사그라다 파밀리아", "트립픽 · 바르셀로나", "사그라다 26유로", "구엘공원 18유로", "예약·동선  |  2026.12", 0.45),
    ("b3", "italy-florence-uffizi-duomo-ticket-guide", "Florence Duomo from Michelangelo hill.jpg",
     "피렌체 두오모와 시내", "트립픽 · 피렌체", "우피치 29유로", "브루넬레스키 30유로", "예약 가이드  |  2026.12", 0.45),
    ("b3", "swiss-interlaken-grindelwald-first-guide", "00 3403 Grindelwald-First (Schweiz).jpg",
     "그린델발트 피르스트 전경", "트립픽 · 스위스", "피르스트 76프랑", "패스 38프랑", "액티비티 35프랑  |  2026.12", 0.45),
    ("b3", "newyork-summit-edge-top-of-the-rock-guide", "View of Empire State Building from Rockefeller Center New York City dllu.jpg",
     "록펠러센터에서 본 엠파이어스테이트", "트립픽 · 뉴욕 전망대", "서밋 44달러", "엣지 34달러", "탑오브더락 42달러  |  2026.12", 0.45),
    ("b3", "jeju-winter-hallasan-oreum-3n4d-guide", "Seongsan Ilchulbong 01.jpg",
     "제주 성산일출봉", "트립픽 · 제주 겨울", "3박 4일", "한라산·오름", "렌터카 72시간  |  2026.12 확인", 0.5),
    ("b3", "incheon-airport-terminal1-vs-terminal2-guide", "Q31178924 ICN Terminal 2 01.jpg",
     "인천공항 제2터미널 출국장", "트립픽 · 인천공항", "T1 vs T2", "항공사·동선", "환승·라운지  |  2026.12 확인", 0.5),
]

OGNAME = {
    "tokyo-shibuya-sky-reservation-sunset-guide": "v90-shibuya-og.jpg",
    "tokyo-teamlab-planets-vs-borderless-guide": "v90-teamlab-og.jpg",
    "tokyo-shinjuku-haneda-airport-limousine-guide": "v90-haneda-og.jpg",
    "osaka-umeda-sky-hepfive-nightview-guide": "v90-umeda-og.jpg",
    "osaka-dotonbori-shinsekai-night-food-guide": "v90-dotonbori-og.jpg",
    "kyoto-uji-byodoin-matcha-halfday-guide": "v90-uji-og.jpg",
    "fukuoka-hakata-tenjin-shopping-taxfree-guide": "v90-fukuoka-shopping-og.jpg",
    "okinawa-kokusai-street-senagajima-guide": "v90-okinawa-og.jpg",
    "sapporo-otaru-biei-bus-tour-vs-jr-guide": "v90-sapporo-og.jpg",
    "nagoya-legoland-nabana-no-sato-guide": "v90-nagoya-og.jpg",
    "taipei-ximending-raohe-nightmarket-food-guide": "v90-taipei-night-og.jpg",
    "taiwan-taichung-sunmoonlake-2n3d-guide": "v90-taichung-og.jpg",
    "hongkong-disneyland-ticket-premier-access-guide": "v90-hkdisney-og.jpg",
    "macau-cotai-strip-free-shuttle-gondola-guide": "v90-macau-og.jpg",
    "bangkok-icon-siam-jodd-fairs-nightmarket-guide": "v90-iconsiam-og.jpg",
    "bangkok-pattaya-sanctuary-of-truth-2n3d-guide": "v90-pattaya-og.jpg",
    "chiangmai-nimman-sunday-market-cafe-guide": "v90-chiangmai-og.jpg",
    "danang-hoi-an-basket-boat-han-market-guide": "v90-hoian-og.jpg",
    "nha-trang-vinwonders-mud-spa-course-guide": "v90-nhatrang-og.jpg",
    "phu-quoc-grand-world-kiss-of-the-sea-guide": "v90-phuquoc-og.jpg",
    "singapore-changi-jewel-rain-vortex-guide": "v90-jewel-og.jpg",
    "bali-nusa-penida-east-west-tour-guide": "v90-penida-og.jpg",
    "paris-eiffel-tower-summit-reservation-guide": "v90-eiffel-og.jpg",
    "london-harry-potter-studio-booking-guide": "v90-harrypotter-og.jpg",
    "barcelona-sagrada-familia-park-guell-guide": "v90-barcelona-og.jpg",
    "italy-florence-uffizi-duomo-ticket-guide": "v90-florence-og.jpg",
    "swiss-interlaken-grindelwald-first-guide": "v90-swiss-og.jpg",
    "newyork-summit-edge-top-of-the-rock-guide": "v90-newyork-og.jpg",
    "jeju-winter-hallasan-oreum-3n4d-guide": "v90-jeju-og.jpg",
    "incheon-airport-terminal1-vs-terminal2-guide": "v90-incheon-og.jpg",
}

UA = "trippick-guide-builder/1.0 (contact: gim082487@gmail.com)"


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
        return {"cached": True}
    d = api({"action": "query", "titles": title if title.startswith("File:") else f"File:{title}", "prop": "imageinfo",
             "iiprop": "url|size|extmetadata", "iiurlwidth": "1800", "format": "json"})
    pages = (d.get("query", {}).get("pages") or {})
    for p in pages.values():
        ii = (p.get("imageinfo") or [None])[0]
        if not ii:
            continue
        em = ii.get("extmetadata", {})
        url = ii.get("thumburl") or ii.get("url")
        subprocess.run(["curl", "-sL", "--max-time", "120", "-A", UA, "-o", str(dest), url], check=False)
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


def make(job) -> tuple[Path, Path, str]:
    _, slug, title, alt, kicker, t1, t2, sub, top = job
    src = SRC / f"{slug}.jpg"
    info = fetch_source(title, src)
    if info is None or not src.exists() or src.stat().st_size < 20000:
        raise RuntimeError(f"사진 없음: {title}")
    V90.mkdir(parents=True, exist_ok=True)
    hero = crop_ratio(Image.open(src), 1200, 800, top)
    hp = V90 / f"{slug}.jpg"
    hero.save(hp, "JPEG", quality=86, optimize=True, progressive=True)
    for w in (480, 720, 960):
        hero.resize((w, round(800 * w / 1200)), Image.LANCZOS).save(
            V90 / f"{slug}-{w}.webp", "WEBP", quality=78, method=6)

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
    ogp = OG / OGNAME[slug]
    img.save(ogp, "JPEG", quality=88, optimize=True, progressive=True)

    cred = ""
    if info and info.get("artist"):
        artist = info["artist"]
        import re
        artist = re.sub(r"<[^>]+>", "", artist).strip()
        cred = f"사진: {artist} / Wikimedia Commons, {info.get('license') or ''}".strip()
    return hp, ogp, cred or "사진: Wikimedia Commons"


def main(batch: str) -> int:
    data = json.loads((ROOT / "data" / "photo_credits.json").read_text(encoding="utf-8"))
    jobs = [j for j in JOBS if batch == "all" or j[0] == batch]
    for job in jobs:
        hp, ogp, cred = make(job)
        data["photos"][f"v90/{job[1]}"] = {
            "credit": cred, "alt": job[3],
            "source": "Wikimedia Commons(출처·저자·라이선스 표기)",
            "from": f"images/v90_src/{job[1]}.jpg",
        }
        print(f"  · {hp.name} {Image.open(hp).size} · {ogp.name} {Image.open(ogp).size} · {cred[:60]}")
    (ROOT / "data" / "photo_credits.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "all"))
