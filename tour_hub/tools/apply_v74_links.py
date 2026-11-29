#!/usr/bin/env python3
"""v74 가이드 제휴 동선 보강 — 200편 본문의 제휴 링크가 7건 미만이면 도시·주제에 맞는 검증 링크를 채운다.

    python3 tools/apply_v74_links.py --dry     # 후보 URL HTTP 확인 + 계획만 출력
    python3 tools/apply_v74_links.py           # 본문 삽입 + guides.json tours 배열 보강

규칙
- 링크는 ① tours.json 의 도시 상품(2026-11-29 상세페이지 확인) ② stays.json 지역 호텔 목록 ③ 항공권
  ④ 액티비티 목록 ⑤ eSIM·준비물(essentials) 순으로 채우고, 실제 HTTP 200 인 URL 만 쓴다(결과는 캐시).
- 본문에 이미 있는 href 는 다시 넣지 않는다.
- 삽입 위치는 `<!-- @FAQ -->` 앞(없으면 본문 끝).
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
G = ROOT / "content" / "guides"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
CACHE_PATH = Path("/workspace/v74_link_http_cache.json")
AID = "Allianceid=11407530&SID=336341874"

C = dict  # 짧은 표기용
CITY = {
    "osaka": C(name="오사카", tcity="osaka", stays="osaka", flight=("Osaka", "OSA", "인천–오사카 항공권"),
               things="219", sim="osaka", airport="kix", klook="오사카"),
    "kyoto": C(name="오사카·교토", tcity="osaka", stays="kyoto", flight=("Osaka", "OSA", "인천–오사카 항공권(교토는 하루카)"),
               things="219", sim="osaka", airport="kix", klook="교토"),
    "tokyo": C(name="도쿄", tcity="tokyo", stays="tokyo", flight=("Tokyo", "TYO", "인천–도쿄 항공권"),
               things="228", sim="tokyo", airport="hnd", klook="도쿄"),
    "fukuoka": C(name="후쿠오카", tcity="fukuoka", stays="fukuoka", flight=("Fukuoka", "FUK", "인천–후쿠오카 항공권"),
                 things="248", sim="fukuoka", airport="fuk", klook="후쿠오카"),
    "sapporo": C(name="삿포로", tcity="sapporo", stays="sapporo", flight=("Sapporo", "SPK", "인천–삿포로 항공권"),
                 things=None, sim="sapporo", airport="cts", klook="삿포로"),
    "okinawa": C(name="오키나와", tcity="okinawa", stays="okinawa", flight=("Okinawa", "OKA", "인천–오키나와 항공권"),
                 things=None, sim="okinawa", airport="oka", klook="오키나와"),
    "nagoya": C(name="나고야", tcity="nagoya", stays="nagoya", flight=("Nagoya", "NGO", "인천–나고야 항공권"),
                things=None, sim=None, airport="ngo", klook="나고야"),
    "danang": C(name="다낭", tcity="danang", stays="danang", flight=("Da Nang", "DAD", "인천–다낭 항공권"),
                things=None, sim=None, airport="dad", klook="다낭"),
    "nhatrang": C(name="나트랑", tcity="nhatrang", stays="nhatrang", flight=("Nha Trang", "CXR", "인천–나트랑 항공권"),
                  things="1777", sim=None, airport="cxr", klook="나트랑"),
    "bangkok": C(name="방콕", tcity="bangkok", stays="bangkok", flight=("Bangkok", "BKK", "인천–방콕 항공권"),
                 things="359", sim="bangkok", airport="bkk", klook="방콕"),
    "chiangmai": C(name="치앙마이", tcity="chiangmai", stays="chiangmai", flight=("Chiang Mai", "CNX", "인천–치앙마이 항공권"),
                   things=None, sim=None, airport="cnx", klook="치앙마이"),
    "phuket": C(name="푸켓", tcity=None, stays="phuket", flight=("Phuket", "HKT", "인천–푸켓 항공권"),
                things=None, sim=None, airport="hkt", klook="푸켓"),
    "cebu": C(name="세부", tcity="cebu", stays="cebu", flight=("Cebu", "CEB", "인천–세부 항공권"),
              things=None, sim=None, airport="ceb", klook="세부"),
    "bohol": C(name="세부·보홀", tcity="cebu", stays=None, flight=("Cebu", "CEB", "인천–세부 항공권"),
               things=None, sim=None, airport="tag", klook="보홀"),
    "bali": C(name="발리", tcity="bali", stays="bali", flight=("Bali", "DPS", "인천–발리 항공권"),
              things=None, sim="bali", airport="dps", klook="발리"),
    "singapore": C(name="싱가포르", tcity="singapore", stays="singapore", flight=("Singapore", "SIN", "인천–싱가포르 항공권"),
                   things=None, sim=None, airport="sin", klook="싱가포르"),
    "taipei": C(name="타이베이", tcity="taipei", stays="taipei", flight=("Taipei", "TPE", "인천–타이베이 항공권"),
                things="617", sim="taipei", airport="tpe", klook="타이베이"),
    "kaohsiung": C(name="가오슝", tcity=None, stays=None, flight=("Kaohsiung", "KHH", "인천–가오슝 항공권"),
                   things=None, sim=None, airport="khh", klook="가오슝"),
    "hongkong": C(name="홍콩", tcity="hongkong", stays="hongkong", flight=("Hong Kong", "HKG", "인천–홍콩 항공권"),
                  things=None, sim=None, airport="hkg", klook="홍콩"),
    "macau": C(name="마카오", tcity=None, stays="macau", flight=("Macau", "MFM", "인천–마카오 항공권"),
               things=None, sim=None, airport="mfm", klook="마카오"),
    "beijing": C(name="베이징", tcity="beijing", stays="beijing", flight=("Beijing", "BJS", "인천–베이징 항공권"),
                 things=None, sim=None, airport="pek", klook="베이징"),
    "shanghai": C(name="상하이", tcity=None, stays="shanghai", flight=("Shanghai", "SHA", "인천–상하이 항공권"),
                  things=None, sim=None, airport="pvg", klook="상하이"),
    "guam": C(name="괌", tcity="guam", stays="guam", flight=("Guam", "GUM", "인천–괌 항공권"),
              things=None, sim=None, airport="gum", klook="괌"),
    "saipan": C(name="사이판", tcity=None, stays="saipan", flight=("Saipan", "SPN", "인천–사이판 항공권"),
                things=None, sim=None, airport="spn", klook="사이판"),
    "hawaii": C(name="호놀룰루", tcity="hawaii", stays="hawaii", flight=("Honolulu", "HNL", "인천–호놀룰루 항공권"),
                things=None, sim=None, airport="hnl", klook="호놀룰루"),
    "jeju": C(name="제주", tcity="jeju", stays="jeju", flight=("Jeju", "CJU", "김포–제주 항공권"),
              things=None, sim=None, airport="cju", klook="제주"),
    "busan": C(name="부산", tcity="busan", stays="busan", flight=("Busan", "PUS", "김포–부산 항공권"),
               things=None, sim=None, airport="pus", klook="부산"),
    "seoul": C(name="서울", tcity="seoul", stays="seoul", flight=None, things=None, sim=None, airport=None, klook="서울"),
    "gangwon": C(name="강원", tcity="gangwon", stays="gangneung", flight=None, things=None, sim=None, airport=None, klook="강릉"),
    "gyeongju": C(name="경주", tcity="gyeongju", stays="gyeongju", flight=None, things=None, sim=None, airport=None, klook="경주"),
    "yeosu": C(name="여수", tcity=None, stays="yeosu", flight=("Yeosu", "RSU", "김포–여수 항공권"),
               things=None, sim=None, airport="rsu", klook="여수"),
    "jeonju": C(name="전주", tcity=None, stays="jeonju", flight=None, things=None, sim=None, airport=None, klook="전주"),
    "tongyeong": C(name="통영", tcity=None, stays="tongyeong", flight=None, things=None, sim=None, airport=None, klook="통영"),
    "incheon": C(name="인천", tcity=None, stays="incheon", flight=None, things=None, sim=None, airport="icn", klook="인천"),
    "sokcho": C(name="속초", tcity=None, stays="sokcho", flight=None, things=None, sim=None, airport=None, klook="속초"),
    "ulleung": C(name="울릉도", tcity="ulleung", stays=None, flight=None, things=None, sim=None, airport=None, klook="울릉도"),
    "paris": C(name="파리", tcity="paris", stays="paris", flight=("Paris", "PAR", "인천–파리 항공권"),
               things="192", sim=None, airport="cdg", klook="파리"),
    "london": C(name="런던", tcity="london", stays="london", flight=("London", "LON", "인천–런던 항공권"),
                things="338", sim="london", airport="lhr", klook="런던"),
    "rome": C(name="로마", tcity="rome", stays="rome", flight=("Rome", "ROM", "인천–로마 항공권"),
              things="343", sim="rome", airport="fco", klook="로마"),
    "barcelona": C(name="바르셀로나", tcity="barcelona", stays="barcelona", flight=("Barcelona", "BCN", "인천–바르셀로나 항공권"),
                   things=None, sim=None, airport="bcn", klook="바르셀로나"),
    "lisbon": C(name="리스본", tcity="lisbon", stays="lisbon", flight=("Lisbon", "LIS", "인천–리스본 항공권"),
                things=None, sim=None, airport="lis", klook="리스본"),
    "munich": C(name="뮌헨", tcity="munich", stays="munich", flight=("Munich", "MUC", "인천–뮌헨 항공권"),
                things=None, sim=None, airport="muc", klook="뮌헨"),
    "prague": C(name="프라하", tcity="prague", stays="prague", flight=("Prague", "PRG", "인천–프라하 항공권"),
                things=None, sim=None, airport="prg", klook="프라하"),
    "istanbul": C(name="이스탄불", tcity="istanbul", stays="istanbul", flight=("Istanbul", "IST", "인천–이스탄불 항공권"),
                  things=None, sim=None, airport="ist", klook="이스탄불"),
    "cappadocia": C(name="카파도키아", tcity="cappadocia", stays=None, flight=None, things=None, sim=None, airport=None, klook="카파도키아"),
    "cairo": C(name="카이로", tcity="cairo", stays=None, flight=("Cairo", "CAI", "인천–카이로 항공권"),
               things=None, sim=None, airport="cai", klook="카이로"),
    "reykjavik": C(name="레이캬비크", tcity="reykjavik", stays=None, flight=("Reykjavik", "REK", "인천–레이캬비크 항공권"),
                   things=None, sim=None, airport="kef", klook="레이캬비크"),
    "seville": C(name="세비야", tcity="seville", stays=None, flight=("Madrid", "MAD", "인천–마드리드 항공권"),
                 things=None, sim=None, airport="mad", klook="세비야"),
    "sydney": C(name="시드니", tcity="sydney", stays="sydney", flight=("Sydney", "SYD", "인천–시드니 항공권"),
                things=None, sim=None, airport="syd", klook="시드니"),
    "goldcoast": C(name="골드코스트", tcity="goldcoast", stays="goldcoast", flight=("Gold Coast", "OOL", "인천–골드코스트 항공권"),
                   things=None, sim=None, airport="ool", klook="골드코스트"),
    "newyork": C(name="뉴욕", tcity="newyork", stays="newyork", flight=("New York", "NYC", "인천–뉴욕 항공권"),
                 things="633", sim=None, airport="jfk", klook="뉴욕"),
    "us_west": C(name="미서부", tcity="us_west", stays=None, flight=("Los Angeles", "LAX", "인천–로스앤젤레스 항공권"),
                 things=None, sim=None, airport="lax", klook="로스앤젤레스"),
    "us_east": C(name="미동부", tcity="us_east", stays=None, flight=("New York", "NYC", "인천–뉴욕 항공권"),
                 things="633", sim=None, airport="jfk", klook="뉴욕"),
    "dubai": C(name="두바이", tcity="dubai", stays="dubai", flight=("Dubai", "DXB", "인천–두바이 항공권"),
               things=None, sim=None, airport="dxb", klook="두바이"),
    "italy": C(name="이탈리아", tcity="italy", stays="rome", flight=("Rome", "ROM", "인천–로마 항공권"),
               things="343", sim="rome", airport="fco", klook="이탈리아"),
    "eu_west": C(name="서유럽", tcity="eu_west", stays="paris", flight=("Paris", "PAR", "인천–파리 항공권"),
                 things="192", sim=None, airport="cdg", klook="유럽"),
    "eu_iberia": C(name="스페인·포르투갈", tcity="eu_iberia", stays="barcelona", flight=("Barcelona", "BCN", "인천–바르셀로나 항공권"),
                   things=None, sim=None, airport="bcn", klook="바르셀로나"),
    "switzerland": C(name="스위스", tcity=None, stays=None, flight=("Zurich", "ZRH", "인천–취리히 항공권"),
                     things=None, sim=None, airport="zrh", klook="스위스"),
    "iceland": C(name="아이슬란드", tcity="reykjavik", stays=None, flight=("Reykjavik", "REK", "인천–레이캬비크 항공권"),
                 things=None, sim=None, airport="kef", klook="아이슬란드"),
    "canada": C(name="캐나다", tcity=None, stays=None, flight=("Vancouver", "YVR", "인천–밴쿠버 항공권"),
                things=None, sim=None, airport="yvr", klook="밴프"),
    "maldives": C(name="몰디브", tcity=None, stays=None, flight=("Male", "MLE", "인천–몰디브 항공권"),
                  things=None, sim=None, airport="mle", klook="몰디브"),
    "zhangjiajie": C(name="장가계", tcity="zhangjiajie", stays=None, flight=("Zhangjiajie", "DYG", "인천–장가계 항공권"),
                     things=None, sim=None, airport="dyg", klook="장가계"),
    "europe": C(name="유럽", tcity="eu_west", stays="paris", flight=("Paris", "PAR", "인천–파리 항공권"),
                things="192", sim=None, airport="cdg", klook="유럽"),
}

SLUG_CITY = [
    ("okinawa", "okinawa"), ("naha", "okinawa"), ("osaka", "osaka"), ("kyoto", "kyoto"),
    ("kansai", "osaka"), ("usj", "osaka"), ("kamakura", "tokyo"), ("disney", "tokyo"),
    ("narita", "tokyo"), ("haneda", "tokyo"), ("tokyo", "tokyo"), ("fuji", "tokyo"),
    ("fukuoka", "fukuoka"), ("yufuin", "fukuoka"), ("beppu", "fukuoka"), ("kyushu", "fukuoka"),
    ("mojiko", "fukuoka"), ("sapporo", "sapporo"), ("hokkaido", "sapporo"), ("biei", "sapporo"),
    ("otaru", "sapporo"), ("nagoya", "nagoya"), ("danang", "danang"), ("hoian", "danang"),
    ("nha-trang", "nhatrang"), ("nhatrang", "nhatrang"), ("dalat", "nhatrang"),
    ("bangkok", "bangkok"), ("pattaya", "bangkok"), ("chiang", "chiangmai"), ("phuket", "phuket"),
    ("cebu", "cebu"), ("bohol", "bohol"), ("phu-quoc", "danang"), ("hanoi", "danang"),
    ("halong", "danang"), ("palawan", "cebu"), ("el-nido", "cebu"), ("boracay", "cebu"),
    ("kota-kinabalu", "bangkok"), ("malaysia", "bangkok"), ("bali", "bali"), ("nusa", "bali"),
    ("singapore", "singapore"), ("taipei", "taipei"), ("jiufen", "taipei"), ("yehliu", "taipei"),
    ("kaohsiung", "kaohsiung"), ("tainan", "kaohsiung"), ("hongkong", "hongkong"), ("macau", "macau"),
    ("beijing", "beijing"), ("shanghai", "shanghai"), ("qingdao", "shanghai"), ("zhangjiajie", "zhangjiajie"),
    ("guam", "guam"), ("saipan", "saipan"), ("hawaii", "hawaii"), ("honolulu", "hawaii"),
    ("jeju", "jeju"), ("busan", "busan"), ("haeundae", "busan"), ("gwangalli", "busan"),
    ("gangwon", "gangwon"), ("gangneung", "gangwon"), ("sokcho", "sokcho"), ("yangyang", "sokcho"),
    ("ski", "gangwon"), ("seoul", "seoul"), ("gyeongju", "gyeongju"), ("yeosu", "yeosu"),
    ("jeonju", "jeonju"), ("tongyeong", "tongyeong"), ("geoje", "tongyeong"), ("incheon", "incheon"),
    ("ulleung", "ulleung"), ("daebudo", "incheon"), ("paris", "paris"), ("london", "london"),
    ("rome", "rome"), ("vatican", "rome"), ("barcelona", "barcelona"), ("madrid", "barcelona"),
    ("lisbon", "lisbon"), ("porto", "lisbon"), ("munich", "munich"), ("neuschwanstein", "munich"),
    ("salzburg", "munich"), ("prague", "prague"), ("istanbul", "istanbul"), ("cappadocia", "cappadocia"),
    ("turkey", "istanbul"), ("cairo", "cairo"), ("luxor", "cairo"), ("egypt", "cairo"),
    ("iceland", "iceland"), ("nordic", "iceland"), ("reykjavik", "iceland"), ("aurora", "iceland"),
    ("seville", "seville"), ("granada", "seville"), ("andalusia", "seville"),
    ("sydney", "sydney"), ("melbourne", "sydney"), ("goldcoast", "goldcoast"), ("brisbane", "goldcoast"),
    ("oceania", "sydney"), ("nzeta", "sydney"), ("new-york", "newyork"), ("newyork", "newyork"),
    ("la-las-vegas", "us_west"), ("canyons", "us_west"), ("canada", "canada"), ("banff", "canada"),
    ("rockies", "canada"), ("maldives", "maldives"), ("switzerland", "switzerland"),
    ("jungfrau", "switzerland"), ("zermatt", "switzerland"), ("eurail", "europe"),
    ("eu-west", "eu_west"), ("spain-portugal", "eu_iberia"), ("italy", "italy"), ("dubai", "dubai"),
]

TOPIC_CATEGORY = {
    "esim": ("eSIM",), "insurance": ("eSIM", "여행 필수품"), "packing": ("여행 필수품",),
    "luggage": ("여행 필수품",), "carry": ("여행 필수품",), "powerbank": ("여행 필수품",),
    "adapter": ("여행 필수품",), "voltage": ("여행 필수품",),
}

http_cache_path = CACHE_PATH
CACHE: dict[str, int] = json.loads(http_cache_path.read_text(encoding="utf-8")) if http_cache_path.exists() else {}


def http(url: str) -> int:
    if url in CACHE:
        return CACHE[url]
    r = subprocess.run(["curl", "-sSL", "-o", "/dev/null", "-w", "%{http_code}", "-A", UA,
                        "--max-time", "40", url], capture_output=True)
    try:
        code = int(r.stdout.decode().strip()[:3])
    except ValueError:
        code = 0
    CACHE[url] = code
    return code


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def main() -> int:
    dry = "--dry" in sys.argv
    tours = json.loads((D / "tours.json").read_text(encoding="utf-8"))
    stays = json.loads((D / "stays.json").read_text(encoding="utf-8"))
    ess = json.loads((D / "essentials.json").read_text(encoding="utf-8"))["products"]
    gd = json.loads((D / "guides.json").read_text(encoding="utf-8"))
    guides = gd["guides"]

    by_city: dict[str, list] = {}
    for t in tours["tours"]:
        by_city.setdefault(t["city"], []).append(t)
    for k in by_city:
        by_city[k].sort(key=lambda t: (-(t.get("reviews") or 0), t.get("sale") or 0))
    stay_by_id = {r["id"]: r for r in stays["regions"]}
    ess_by_id = {e["id"]: e for e in ess}

    def ess_url(e):
        return e.get("url") or e.get("naverMe")

    def city_links(ck: str) -> list[tuple[str, str, str]]:
        c = CITY[ck]
        name = c["name"]
        out = []
        if c["tcity"] and by_city.get(c["tcity"]):
            for t in by_city[c["tcity"]][:4]:
                out.append((t["url"], t["title"][:52], f'{t["sale"]:,}원~'))
        if c["stays"] and c["stays"] in stay_by_id:
            r = stay_by_id[c["stays"]]
            out.append((r["listUrl"], f'{r["name"]} 호텔 {r["count"]}곳', "평점·리뷰·1박 최저가 비교"))
        if c["flight"]:
            en, iata, label = c["flight"]
            q = urllib.parse.quote(en)
            out.append((f"https://kr.trip.com/flights/Seoul-to-{q}/tickets-SEL-{iata}"
                        f"?flighttype=S&dcity=SEL&acity={iata}&{AID}&trip_sub1=flight_sel_{iata.lower()}"
                        f"&trip_sub3=D21275837", label, f"SEL–{iata} 왕복"))
        if c["things"]:
            out.append((f"https://kr.trip.com/things-to-do/list?city={c['things']}&{AID}"
                        f"&trip_sub1=ttd_{ck}&trip_sub3=D21303312", f"{name} 액티비티 전체", "투어·입장권 목록"))
        if c["sim"]:
            out.append((f"https://kr.trip.com/things-to-do/experiences/{c['sim']}-simcard/?{AID}"
                        f"&trip_sub1=sim_{ck}&trip_sub3=D21303312", f"{name} eSIM·유심", "도착 즉시 사용"))
        if c["airport"]:
            out.append((f"https://kr.trip.com/airport-transfers/airport-{c['airport']}/?{AID}"
                        f"&trip_sub1=tr_{ck}&trip_sub3=D21303312", f"{name} 공항 픽업·샌딩", "단독차량·셔틀"))
        out.append((f"https://www.klook.com/ko/search/result/?query={urllib.parse.quote(c['klook'])}&aid=144067",
                    f"클룩 {name} 투어", "같은 상품 최저가 비교"))
        return out

    def topic_links(slug: str) -> list[tuple[str, str, str]]:
        cats = next((v for k, v in TOPIC_CATEGORY.items() if k in slug), None)
        picks = []
        for e in ess:
            u = ess_url(e)
            if not u or http(u) != 200:
                continue
            if cats and e["category"] not in cats and e["categoryLabel"] not in cats:
                continue
            label = e["categoryLabel"]
            if any(p[1] == label for p in picks):      # 같은 라벨 중복 금지
                continue
            picks.append((u, label, f'{e["price"]:,}원'))
            if len(picks) >= 12:
                break
        if len(picks) < 12:                              # 부족하면 필수품 전체로 확장(URL 중복만 막는다)
            for e in ess:
                u = ess_url(e)
                if not u or http(u) != 200 or any(p[0] == u for p in picks):
                    continue
                picks.append((u, e["categoryLabel"], f'{e["price"]:,}원'))
                if len(picks) >= 12:
                    break
        return picks

    changed = 0
    report = []
    for g in guides:
        slug = g["slug"]
        body_path = G / f"{slug}.html"
        if not body_path.exists():
            continue
        body = body_path.read_text(encoding="utf-8")
        have_norm = {h.replace("&amp;", "&") for h in re.findall(r'href="([^"]+)"', body)}
        existing = body.count('class="gact-link"')
        if existing >= 7:
            report.append((slug, existing, 0))
            continue
        ck = next((c for k, c in SLUG_CITY
                   if re.search(r'(?:^|[-_])' + re.escape(k) + r'(?:[-_]|$)', slug)), None)
        cands = (city_links(ck) if ck else []) + topic_links(slug)
        picked = []
        for href, label, memo in cands:
            if len(picked) >= 7 - existing:
                break
            if href in have_norm or any(href == p[0] for p in picked):
                continue
            if http(href) != 200:
                continue
            picked.append((href, label, memo))
        if not picked:
            report.append((slug, existing, 0))
            print("  ! no link", slug, ck)
            continue
        title = f"{CITY[ck]['name']} 예약·준비 링크" if ck else "이 글에 맞춘 예약·준비 링크"
        def cat_of(lb: str) -> str:
            for k, v in (("호텔", "숙소"), ("항공권", "항공"), ("eSIM", "eSIM"), ("공항 픽업", "공항이동"),
                         ("클룩", "비교"), ("액티비티 전체", "투어"), ("공항철도", "교통")):
                if k in lb:
                    return v
            return "투어"

        rows = "\n".join(
            f'        <tr><td>{cat_of(label)}</td><td><a class="gact-link" href="{esc(href)}" target="_blank" '
            f'rel="noopener sponsored">{esc(label if len(label) <= 30 else label[:29] + "…")}</a></td>'
            f'<td>{esc(memo)}</td></tr>'
            for href, label, memo in picked)
        block = f'''<div class="tb">
  <div class="tb-h"><b>{esc(title)}</b><span>트립닷컴·클룩 · 2026-11-29 확인</span></div>
  <div class="tb-scroll">
    <table>
      <thead><tr><th>항목</th><th>링크</th><th>메모</th></tr></thead>
      <tbody>
{rows}
      </tbody>
    </table>
  </div>
</div>

'''
        if dry:
            print(f"{slug:46} +{len(picked)} ({existing}→{existing + len(picked)}) {[x[1] for x in picked]}")
        else:
            m_faq = re.search(r'<h2[^>]*id="faq"[^>]*>.*?</h2>\s*(?:<!-- @FAQ -->)?', body, re.S)
            if m_faq and m_faq.start() > len(body) * 0.5:
                body = body[:m_faq.start()] + block + body[m_faq.start():]
            elif "<!-- @FAQ -->" in body:
                body = body.replace("<!-- @FAQ -->", block + "<!-- @FAQ -->", 1)
            else:
                body = body.rstrip() + "\n\n" + block
            body_path.write_text(body, encoding="utf-8")
        changed += 1
        report.append((slug, existing, len(picked)))
        if ck and CITY[ck]["tcity"] and by_city.get(CITY[ck]["tcity"]):
            ids = [t["id"] for t in by_city[CITY[ck]["tcity"]][:3]]
            rest = [x for x in (g.get("tours") or []) if x not in ids]
            g["tours"] = ids + rest[:3]
    if not dry:
        (D / "guides.json").write_text(json.dumps(gd, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        http_cache_path.write_text(json.dumps(CACHE, ensure_ascii=False, indent=0), encoding="utf-8")
    under = [r for r in report if r[1] + r[2] < 7]
    print(f"[v74] guides touched {changed} · still under 7: {len(under)}")
    for r in under[:40]:
        print("   under", r)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
