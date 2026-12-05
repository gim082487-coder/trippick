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
    ("paris-france-travel-tips-essentials-guide",
     "Eiffel tower from trocadero.jpg",
     "트로카데로에서 본 파리 에펠탑", "트립픽 · 파리",
     "지하철 2.55유로", "나비고 10회 17.35",
     "CDG 택시 56/65유로 · 소매치기 주의  |  2026.12", 0.45,
     "v93-paris-tips-og.jpg"),
    ("london-uk-travel-tips-essentials-guide",
     "Big Ben at sunset - 2014-10-27 17-30.jpg",
     "해 질 녘 런던 빅벤과 웨스트민스터", "트립픽 · 런던",
     "튜브 £3.10", "버스 £1.85",
     "일일 캡 £8.90 · G형 플러그  |  2026.12", 0.5,
     "v93-london-tips-og.jpg"),
    ("italy-travel-tips-zlt-pickpocket-guide",
     "Colosseum in Rome, Italy - April 2007.jpg",
     "로마 콜로세움 전경", "트립픽 · 이탈리아",
     "코페르토 1~3유로", "바 커피 1.2유로",
     "지역열차 펀칭 · ZTL 주의  |  2026.12", 0.5,
     "v93-italy-tips-og.jpg"),
    ("spain-travel-tips-siesta-dining-guide",
     "Sagrada Familia March 2015-10a.jpg",
     "바르셀로나 사그라다 파밀리아", "트립픽 · 스페인",
     "점심 14~16시", "저녁 21~23시",
     "메뉴 델 디아 12~18유로  |  2026.12", 0.5,
     "v93-spain-tips-og.jpg"),
    ("switzerland-travel-tips-saving-guide",
     "View of Interlaken and Lake Brienz from Harder Kulm (Ank Kumar) 04.jpg",
     "하르더 쿨름에서 본 인터라켄과 브리엔츠호", "트립픽 · 스위스",
     "하프페어 150프랑", "마트 5~8프랑",
     "트래블패스 3일 254프랑  |  2026.12", 0.5,
     "v93-switzerland-tips-og.jpg"),
    ("newyork-usa-travel-tips-tipping-guide",
     "Lower Manhattan skyline from under the Brooklyn Bridge deck, New York City.jpg",
     "브루클린 브릿지 아래에서 본 맨해튼", "트립픽 · 뉴욕",
     "지하철 3달러", "팁 18~20%",
     "판매세 8.875% · 주간 35달러  |  2026.12", 0.5,
     "v93-newyork-tips-og.jpg"),
    ("hawaii-guam-travel-tips-resort-fee-guide",
     "Waikiki Beach (2024)-L1004709.jpg",
     "와이키키 해변과 다이아몬드헤드", "트립픽 · 하와이",
     "리조트 피 45~50", "주차 45~65",
     "숙박세 TAT 11%+3%  |  2026.12", 0.5,
     "v93-hawaii-tips-og.jpg"),
    ("sydney-australia-travel-tips-essentials-guide",
     "Sydney Opera House and Harbour Bridge Dusk (2) 2019-06-21.jpg",
     "해 질 녘 시드니 오페라하우스와 하버브릿지", "트립픽 · 시드니",
     "오팔 일일 캡 19.30", "주말 9.65",
     "서차지 10~20% · 검역 신고  |  2026.12", 0.5,
     "v93-sydney-tips-og.jpg"),
    ("jeju-travel-tips-local-saving-guide",
     "Seongsan Ilchulbong from the air.jpg",
     "제주 성산일출봉 항공 사진", "트립픽 · 제주",
     "렌터카 만 21세+", "완전자차 0원",
     "성산 5,000원 · 만장굴 4,000원  |  2026.12", 0.5,
     "v93-jeju-tips-og.jpg"),
    ("seoul-korea-travel-tips-transit-apps-guide",
     "Gyeonghoeru (Royal Banquet Hall) at Gyeongbokgung Palace, Seoul.jpg",
     "서울 경복궁 경회루", "트립픽 · 서울",
     "단기권 5,000원", "지하철 1,400원",
     "경복궁 3,000원 · 짐 보관  |  2026.12", 0.5,
     "v93-seoul-tips-og.jpg"),
    ("airline-seat-selection-tips-guide",
     "Economy Class Cabin, Batik Air Boeing 737-900ER (04052020).jpg",
     "비행기 이코노미 객실 좌석", "트립픽 · 좌석",
     "창가 6시간+", "화장실 3~4열",
     "LCC 좌석비 3,000~20,000원  |  2026.12", 0.5,
     "v93-seat-tips-og.jpg"),
    ("lcc-baggage-fee-saving-tips-guide",
     "Baggage carousel (Barcelona) in 2021.02.jpg",
     "공항 수하물 컨베이어", "트립픽 · 수하물",
     "베이직 0kg", "스탠다드 15kg",
     "사전 5kg 40,000원  |  2026.12", 0.5,
     "v93-baggage-tips-og.jpg"),
    ("hotel-checkin-upgrade-tips-guide",
     "Reception desk at Hotel Esplanade in Stockholm.jpg",
     "호텔 리셉션 데스크", "트립픽 · 호텔",
     "디포짓 50~200달러", "레이트 1~2시간",
     "리조트피 30~50달러  |  2026.12", 0.5,
     "v93-hotel-checkin-og.jpg"),
    ("airbnb-vs-hotel-checklist-tips-guide",
     "Modern living room with stylish furniture and a view of the outdoors in a cozy apartment setting.jpg",
     "아파트 거실 인테리어", "트립픽 · 숙소",
     "청소비 5만~15만원", "서비스 14%",
     "3박 이하 호텔 · 5박 이상 에어비앤비  |  2026.12", 0.5,
     "v93-airbnb-og.jpg"),
    ("overseas-card-dcc-atm-tips-guide",
     "LaCuCa card reader - payment terminal at supermarket register.jpg",
     "매장 카드 결제 단말기", "트립픽 · 결제",
     "DCC 3~8%", "ATM 현지통화",
     "WITHOUT CONVERSION  |  2026.12", 0.5,
     "v93-dcc-og.jpg"),
    ("flight-layover-transit-tips-guide",
     "Exiting Directly Into the Terminal at Tocumen International Airport.jpg",
     "공항 터미널 환승 통로", "트립픽 · 환승",
     "환승 1~2시간", "셀프 3시간+",
     "무료 시티투어 1~5시간  |  2026.12", 0.5,
     "v93-layover-og.jpg"),
    ("solo-travel-safety-photo-tips-guide",
     "Cafe Max interior Russell Street Stroud Gloucestershire England.jpg",
     "한적한 카페 내부", "트립픽 · 혼행",
     "역 도보 5분", "22시 귀가",
     "삼각대 규정 확인  |  2026.12", 0.5,
     "v93-solo-og.jpg"),
    ("parents-family-travel-tips-guide",
     "Grandparents-1969824.jpg",
     "가족과 함께하는 여행", "트립픽 · 가족",
     "하루 2곳", "휠체어 무료",
     "70세+ 보험 1.5~3배  |  2026.12", 0.5,
     "v93-parents-og.jpg"),
    ("kids-family-travel-flight-tips-guide",
     "Packing for a Family Vacation.jpg",
     "가족 여행 짐 싸기", "트립픽 · 아이",
     "유아 10%", "아동 75%",
     "유모차 게이트 체크  |  2026.12", 0.5,
     "v93-kids-og.jpg"),
    ("travel-packing-minimalist-checklist-guide",
     "A Neatly Packed Suitcase for a Holiday.jpg",
     "정리된 여행 캐리어", "트립픽 · 짐싸기",
     "기내 10kg", "위탁 23kg",
     "액체 100ml · 배터리 기내  |  2026.12", 0.5,
     "v93-packing-og.jpg"),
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
