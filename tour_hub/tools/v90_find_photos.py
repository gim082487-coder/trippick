#!/usr/bin/env python3
"""v90: 위키미디어 공용 후보 검색 (API 결과만 저장)."""
import json
import subprocess
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "v90_src"
OUT.mkdir(parents=True, exist_ok=True)

TOPICS = {
    "shibuya-sky": ["Shibuya Sky observation deck", "Shibuya Scramble Square"],
    "teamlab": ["teamLab Planets Tokyo", "teamLab Borderless"],
    "haneda": ["Haneda Airport terminal 3", "Tokyo Monorail Haneda"],
    "umeda": ["Umeda Sky Building"],
    "dotonbori": ["Dotonbori at night", "Shinsekai Tsutenkaku"],
    "uji": ["Byodo-in Uji", "Uji River Kyoto"],
    "fukuoka": ["Tenjin Fukuoka", "Canal City Hakata"],
    "okinawa": ["Kokusai Street Naha", "Senagajima"],
    "sapporo": ["Biei winter", "Otaru canal"],
    "nagoya": ["Nabana no Sato illumination", "Nagoya Castle"],
    "taipei": ["Raohe Night Market", "Shilin Night Market"],
    "taichung": ["Sun Moon Lake", "Cingjing Farm"],
    "hongkong-disney": ["Hong Kong Disneyland castle", "Hong Kong Disneyland"],
    "macau": ["Venetian Macao", "Cotai Strip"],
    "bangkok-iconsiam": ["ICONSIAM", "Jodd Fairs"],
    "pattaya": ["Sanctuary of Truth Pattaya", "Pattaya beach"],
    "chiangmai": ["Sunday Walking Street Chiang Mai", "Nimmanhaemin"],
    "hoian": ["Hoi An lanterns", "Hoi An ancient town"],
    "nhatrang": ["Nha Trang VinWonders", "Hon Tre island"],
    "phuquoc": ["Phu Quoc Grand World", "Phu Quoc beach sunset"],
    "jewel": ["Jewel Changi Airport Rain Vortex"],
    "penida": ["Kelingking Beach Nusa Penida"],
    "paris": ["Eiffel Tower sunset", "Disneyland Paris castle"],
    "london": ["Warner Bros Studio Tour London", "Leavesden Harry Potter"],
    "barcelona": ["Sagrada Familia", "Park Guell"],
    "florence": ["Florence Cathedral", "Uffizi Gallery"],
    "swiss": ["Grindelwald First", "Grindelwald village"],
    "newyork": ["Manhattan skyline Empire State Building", "Top of the Rock view"],
    "jeju": ["Seongsan Ilchulbong", "Jeju coast"],
    "incheon": ["Incheon International Airport Terminal 2", "Incheon airport"],
}

API = "https://commons.wikimedia.org/w/api.php"


def api(params: dict) -> dict:
    q = urllib.parse.urlencode(params)
    out = subprocess.run(
        ["curl", "-s", "--max-time", "40", "-A",
         "trippick-guide-builder/1.0 (contact: gim082487@gmail.com)", f"{API}?{q}"],
        capture_output=True, text=True).stdout
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        return {}


def search(term: str, limit: int = 7) -> list[dict]:
    d = api({"action": "query", "generator": "search",
             "gsrsearch": f"filetype:bitmap {term}", "gsrnamespace": "6",
             "gsrlimit": str(limit), "prop": "imageinfo",
             "iiprop": "url|size|extmetadata", "iiurlwidth": "1800", "format": "json"})
    res = []
    for p in (d.get("query", {}).get("pages") or {}).values():
        ii = p["imageinfo"][0]
        em = ii.get("extmetadata", {})
        res.append({
            "title": p["title"],
            "w": ii["width"], "h": ii["height"],
            "thumb": ii.get("thumburl"),
            "license": (em.get("LicenseShortName") or {}).get("value"),
            "artist": (em.get("Artist") or {}).get("value"),
            "url": ii.get("url"),
        })
    return res


def main() -> int:
    data = {}
    for key, terms in TOPICS.items():
        cands = []
        for t in terms:
            for c in search(t):
                c["term"] = t
                cands.append(c)
        data[key] = cands
        print(key, len(cands))
    (ROOT / "v90_photo_candidates.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
