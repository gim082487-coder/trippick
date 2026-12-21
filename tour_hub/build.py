#!/usr/bin/env python3
"""
트립픽(tour_hub) 정적 페이지 생성기 v4
------------------------------------
template.html 의 마커 자리에 data/*.json 내용을 그려 index.html 을 만듭니다.

    python3 build.py               # index.html 다시 생성
    python3 build.py --check       # 생성 결과가 현재 파일과 같은지 확인
    python3 build.py --out X.html  # 다른 경로로 미리보기 빌드(index.html 유지)

상품은 data/tours.json, 추천 코스는 data/courses.json,
여행 필수품은 data/essentials.json, 현장 추가금 추정과 계산기 설정은 data/planner.json,
검색용 FAQ는 data/faq.json 이 원본입니다.
"""
import json
import re
import sys
from datetime import datetime
from html import escape
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

ROOT = Path(__file__).parent
DATA = ROOT / "data"
TEMPLATE = ROOT / "template.html"
INDEX = ROOT / "index.html"
# v62: 홈이 링크하는 사이트 공통 CSS 버전(build_pages.py 의 CSS_V 와 같아야 한다)
CSS_V_HOME = "69"
_PROTECTED = re.compile(r"<(script|style|pre|textarea)\b[^>]*>.*?</\1>", re.S | re.I)

COUNTRIES = [
    ("kr", "국내 (서울·경주·제주·부산·강원)", "f-kr"),
    ("jp", "일본", "f-jp"),
    ("vn", "베트남", "f-vn"),
    ("th", "태국", "f-th"),
    ("tw", "대만", "f-tw"),
    ("sg", "싱가포르", "f-sg"),
    ("hk", "홍콩", "f-hk"),
    ("eu", "유럽", "f-eu"),
    ("us", "미주·하와이", "f-us"),
    ("oc", "대양주", "f-oc"),
    ("cn", "중국", "f-cn"),
    ("gu", "괌·사이판", "f-gu"),
]
COUNTRY_NAME = {c: n for c, n, _ in COUNTRIES}
FLAG_SYMBOL = {c: f for c, _, f in COUNTRIES}
# v32: 유럽 4개국을 국가별 깃발로 표시(홈 국가 탭 목록에는 넣지 않는다)
FLAG_SYMBOL.update({"fr": "f-fr", "gb": "f-gb", "it": "f-it", "es": "f-es",
                    "ch": "f-ch", "nl": "f-nl", "cz": "f-cz"})
# v61: 신규 코스 국가 — 홈 국가 탭에는 넣지 않고 이름만 붙인다(깃발 심볼 없음)
COUNTRY_NAME.update({"ph": "필리핀", "my": "말레이시아", "au": "호주",
                     "id": "인도네시아", "ae": "아랍에미리트", "tr": "튀르키예"})
TYPE_ORDER = ["가이드투어", "데이투어", "야경투어", "패스", "풀패키지", "세미패키지", "에어텔", "골프패키지", "국내패키지", "레저·액티비티"]
PREMIUM_FLOOR = 3_000_000

# v15: 출국 체크리스트의 나라별 패널에 붙일 트립닷컴 실링크(발급된 것만)
DEPART_LINKS = {
    "jp": ["esim_tokyo", "rail_skyliner"],
    "vn": ["esim_danang"],
    "th": ["esim_bangkok"],
    "tw": ["esim_taipei"],
}

GIFT_COUNTRIES = 0   # data/gifts.json 로드 시 채운다(main).
STAYS_COUNT = 0      # data/stays.json 로드 시 채운다(main).
GUIDES_COUNT = 0     # data/guides.json 로드 시 채운다(main).
HOME_JS = ""         # v73: 홈 인라인 스크립트 → assets/tp-home.js 로 분리(main).
HOME_JS2 = ""        # v73: 홈 검색 드롭다운 스크립트 → assets/tp-home-search.js
# v75: 홈에서 처음에는 보이지 않는 패널(탭 뒤·접힌 비교표)의 본문을 data/frags/*.json 로 뺀다.
#      FRAGS[파일명][조각 id] = 본문 HTML. 자리에는 <div class="lz" data-frag=...> 만 남는다.
FRAGS: dict[str, dict[str, str]] = {}
FRAG_DIR = "data/frags"
FRAG_V = "75"         # assets/tp-frag.js 캐시 버전(내용 그대로 — v76에서도 75)
# v76: 홈에 인라인으로 심던 JSON 세 덩어리(tpBundles·tpFinder·tpTripData, 약 56KB)를
#      data/*.json 으로 빼고 <script id data-src> 자리만 남긴다. 소비 스크립트가 필요할 때 fetch 한다.
LAZY: dict[str, str] = {}
FOOD_COUNT = 0       # data/restaurants.json 로드 시 채운다(main).
FOOD_CITY = 0
HUB_LIST = []        # data/city_hubs.json 의 도시 페이지 7곳(main).
HUB_OF_CITY = {}     # tours.json 의 도시 id → 도시 페이지 slug(main).
HUB_CITY_IDS = set()  # 도시 페이지가 있는 도시 id. 이 도시들은 홈에서 접지 않고 먼저 보여준다(main).

ESS_GROUPS = [
    ("여행용품", "🧳 여행 준비물 · 쿠팡", "출발 3일 전에 주문하면 배송일 안에 도착"),
    ("여행필수템", "🎒 출발 전 필수템 · 쿠팡", "충전기·저울·보조가방·샤워필터·우양산·방수팩 6종"),
    ("여행장비", "🎧 오래 쓰는 여행 장비 · 쿠팡", "캐리어·노이즈캔슬링·보조배터리처럼 한 번 사서 여러 번 쓰는 것"),
    ("eSIM", "📶 eSIM · 데이터", "도착 전에 설치하고 내리면 바로 켭니다"),
    ("교통패스", "🎫 교통 패스", "공항에서 시내까지, 하루 종일 타는 패스"),
    ("교통", "🚄 공항철도 · 셔틀", "예약 없이 타는 열차·버스"),
    ("공항픽업", "🚗 공항 픽업", "새벽 도착도 추가금 없는 단독차량"),
    ("입장권", "🎟️ 입장권", "현장 줄 서지 않고 바로 입장"),
]


# 카드의 도시 → 국기 코드 (v17: 태국·대만 추가)
CITY_COUNTRY = {
    **{c: "jp" for c in ("오사카", "도쿄", "후쿠오카", "삿포로", "오키나와", "교토")},
    **{c: "vn" for c in ("다낭", "나트랑", "푸꾸옥", "호이안", "하노이")},
    **{c: "th" for c in ("방콕", "푸켓", "치앙마이", "파타야")},
    **{c: "tw" for c in ("타이베이", "가오슝", "타이중")},
    **{c: "sg" for c in ("싱가포르",)},
    **{c: "kr" for c in ("제주", "부산", "강원")},
}

PLANNER = json.loads((DATA / "planner.json").read_text(encoding="utf-8"))
FAQ = json.loads((DATA / "faq.json").read_text(encoding="utf-8"))
EXTRAS = PLANNER["extras"]
ESS_BY_ID = {e["id"]: e for e in json.loads((DATA / "essentials.json").read_text(encoding="utf-8"))["products"]}

DEPART_RE = re.compile(r"(인천|부산|대구|청주|김포|묵호)\s*출발")
KR_DEPART = {
    "jeju": "전국 출발(항공)",
    "ulleung": "묵호항 출발",
    "busan": "광안리·해운대 현장",
    "gangwon": "현지(비발디·강릉)",
}

def flag_svg(country: str, w: int = 18, h: int = 12.6) -> str:
    sym = FLAG_SYMBOL.get(country)
    if not sym:
        return ""
    return f'<svg class="flag-ic" style="width:{w}px;height:{h}px" aria-hidden="true"><use href="#{sym}"/></svg>'


def won(n: int) -> str:
    return f"{n:,}"


def body_text(html_text: str) -> str:
    """본문 HTML 에서 태그·스크립트·목차를 걷어낸 순수 텍스트.

    글자수 기반 읽기 시간 계산에 쓴다. 손으로 쓴 <nav class="toc"> 는
    화면 맨 위 목차라 본문 분량에서 뺀다.
    """
    t = re.sub(r'<nav class="toc".*?</nav>', " ", html_text or "", flags=re.S)
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"&[a-zA-Z]+;|&#\d+;", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def read_minutes(html_text: str) -> int:
    """공백 제외 글자수 ÷ 분당 450자, 올림, 최소 2분(2026-11 v38 기준)."""
    chars = len(re.sub(r"\s", "", body_text(html_text)))
    return max(2, -(-chars // 450))


def esc(s) -> str:
    return escape(str(s), quote=True)


# v49: 같은 이미지의 WebP 변형(tools/v49_img_variants.py)이 있으면 <picture> 로 감싼다
def pic_sources(img: str, pref: str, sizes: str) -> str:
    p = ROOT / img
    if not p.exists() or p.suffix.lower() not in (".jpg", ".jpeg"):
        return ""
    folder = img.rsplit("/", 1)[0] + "/" if "/" in img else ""
    parts = [f"{pref}{folder}{p.stem}-{w}.webp {w}w"
             for w in (480, 720, 960, 1440) if p.with_name(f"{p.stem}-{w}.webp").exists()]
    if not parts:
        return ""
    return f'<source type="image/webp" srcset="{esc(", ".join(parts))}" sizes="{sizes}" />'



def duration_text(d: str) -> str:
    try:
        h, m = d.split(":")
        h, m = int(h), int(m)
    except ValueError:
        return d
    return f"{h}시간" + (f" {m}분" if m else "")


def pct_off(t: dict) -> int:
    if t["price"] <= t["sale"]:
        return 0
    return round((t["price"] - t["sale"]) / t["price"] * 100)


def is_noshop(t: dict) -> bool:
    return "노쇼핑" in (t.get("tags") or [])


def is_team_item(t: dict) -> bool:
    """팀·척·차량 단위로 파는 상품인가 (인원수 곱셈 제외 대상).

    priceUnit="team" 인 상품만 해당한다. 예) 부산 라나요트 단독대여 249,000원은
    1팀(1척) 단가이므로 2명이어도 2배가 되지 않는다.
    """
    return t.get("priceUnit") == "team"


def is_premium(t: dict) -> bool:
    return t["sale"] >= PREMIUM_FLOOR


# ---------------------------------------------------------------- 현장 추가금·출발지
def extra_rec(t: dict) -> dict:
    return EXTRAS.get(t["id"], {"krw": 0, "basis": "", "aside": "", "partial": False})


def real_price(t: dict) -> int:
    return t["sale"] + extra_rec(t)["krw"]


def depart_of(t: dict) -> str:
    m = DEPART_RE.search(t["title"])
    if m:
        return f"{m.group(1)} 출발"
    if t["country"] == "kr":
        return KR_DEPART.get(t["city"], "현지")
    return "현지 집결"


def flights_of(t: dict) -> bool:
    return "항공" in (t.get("includes") or "")


def trip_days(t: dict) -> int:
    for src in (t.get("duration") or "", t.get("title") or ""):
        m = re.search(r"(\d+)박\s*(\d+)일", src)
        if m:
            return int(m.group(2))
    return 1


def shopping_count(t: dict):
    """태그에 적힌 쇼핑 횟수. 노쇼핑은 0, 표기가 없으면 None."""
    if is_noshop(t):
        return 0
    for tag in t.get("tags") or []:
        m = re.search(r"쇼핑\s*(\d)\s*회", tag)
        if m:
            return int(m.group(1))
    return None


# ---------------------------------------------------------------- 상품 카드
def tag_html(t: dict) -> str:
    """카드 위 배지는 최대 2개 — 대표 라벨 + (노쇼핑 또는 출발확정)만."""
    hot = t["label"] in ("인기 1위", "베스트", "최저가", "베스트셀러")
    cls = "tag hot" if hot else "tag"
    out = f'<span class="{cls}">{esc(t["label"])}</span>'
    if is_noshop(t) and "노쇼핑" not in t["label"]:
        out += '<span class="tag noshop">노쇼핑</span>'
    elif t.get("booked") in ("출발확정", "실시간 확정") and t["booked"] not in t["label"]:
        out += f'<span class="tag confirm">{esc(t["booked"])}</span>'
    return out


def is_tripcom(t: dict) -> bool:
    """트립닷컴 파트너스 상품인지 — 제휴사 값이 제각각이라 URL 까지 함께 본다."""
    if (t.get("affiliate") or "").lower() in ("trip.com", "tripcom"):
        return True
    return "trip.com/" in (t.get("url") or "")


def rating_html(t: dict) -> str:
    star = ('<svg class="star" viewBox="0 0 24 24" aria-hidden="true">'
            '<path d="m12 3.6 2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.9-5.2 2.9 1-5.9L3.5 9.8l5.9-.8L12 3.6Z"/></svg>')
    # v30: 평점 출처가 네이버 쇼핑이 아니라 트립닷컴인 상품을 구분한다.
    source = "트립닷컴" if is_tripcom(t) else "네이버"
    if t.get("rating") in (None, "", "—"):
        if t.get("country") == "kr":
            return f'<p class="rate">{star}정상가 그대로 비교 <span>· 할인 표기 없음</span></p>'
        booked = t.get("booked") or "가격·조건 한눈에 비교"
        base = "네이버 여행 기준" if source == "네이버" else "트립닷컴 판매 조건 기준"
        return f'<p class="rate">{star}{esc(booked)} <span>· {base}</span></p>'
    rv = t["reviews"] or 0
    rv_txt = f'{rv/10000:.1f}만' if rv >= 10000 else (f'{rv:,}' if rv else "")
    rate_src = "트립닷컴 기준" if source == "트립닷컴" else "네이버 쇼핑 기준"
    tail = f' <span>· 리뷰 {rv_txt} · {rate_src}</span>' if rv else f' <span>· {rate_src}</span>'
    return f'<p class="rate">{star}{esc(t["rating"])}{tail}</p>'


def price_html(t: dict) -> str:
    pct = pct_off(t)
    badge = f'<span class="pct">{pct}%</span>' if pct else '<span class="pct flat">정가</span>'
    was = f'<s>{won(t["price"])}원</s>' if pct else ''
    # 팀·척 단위 상품은 "1인"이 아니라 "1팀" 기준임을 카드에 밝힌다.
    unit = "/ 1팀(1척)" if is_team_item(t) else "/ 1인"
    return f'<div class="priceline">{badge}<b>{won(t["sale"])}원</b>{was}<span class="unit">{unit}</span></div>'


def real_line(t: dict) -> str:
    ex = extra_rec(t)
    if not ex["krw"]:
        return ""
    tip = f'현장 추가금 근거: {ex["basis"]}'
    return (f'<p class="real" title="{esc(tip)}">현장 추가금 포함 실질 '
            f'<b>{won(real_price(t))}원</b></p>')


def book_cta(t: dict) -> str:
    """예약 버튼 문구 — 제휴사에 따라 판매처를 정확히 적는다(v30)."""
    aff = (t.get("affiliate") or "").lower()
    if aff == "shopping-connect":
        return "네이버에서 구매"
    if is_tripcom(t):
        return "트립닷컴에서 예약"
    return "네이버 여행에서 예약"


# ---------------------------------------------------------------- v41 결정 배지
# 데이터에 실제로 적혀 있는 속성만 배지로 만든다. 없는 값은 만들지 않는다.
BADGE_TEXT_FIELDS = ("perks", "meeting")


def _badge_text(t: dict) -> str:
    return " ".join(str(t.get(k) or "") for k in BADGE_TEXT_FIELDS)


def decide_badges(t: dict, limit: int = 4) -> list:
    """카드·비교표에 붙일 (문구, 클래스, 설명) 목록.

    - 한국어 가이드: guide 값에 '한국어'가 있을 때만
    - 즉시확정·모바일 바우처/티켓: perks·meeting 안내문에 그 표현이 있을 때만
      (caution 의 '즉시 확정되는 상품이 아닙니다' 같은 부정 문장은 읽지 않는다)
    - 무료 취소 / 취소 불가: cancelShort·cancel 규정 문구 그대로
    - 노쇼핑·출발확정·단독·노팁·1팀 단가: tags·private·priceUnit
    """
    out: list = []

    def add(txt: str, cls: str, title: str = "") -> None:
        if len(out) < limit:
            out.append((txt, cls, title))

    guide = str(t.get("guide") or "")
    if "한국어" in guide:
        add("한국어 가이드", "ko", f"가이드 언어: {guide}")
    txt = _badge_text(t)
    if re.search(r"즉시\s*확정", txt):
        add("즉시확정", "now", "상품 안내에 '즉시 확정'으로 적힌 상품")
    if "모바일 바우처" in txt:
        add("모바일 바우처", "now", "현장에서 모바일 바우처를 제시")
    elif "모바일 티켓" in txt:
        add("모바일 티켓", "now", "모바일 티켓으로 발송")
    cs = str(t.get("cancelShort") or "")
    if "무료" in cs or "전액 환불" in cs:
        add("무료 취소", "free", str(t.get("cancel") or cs))
    elif cs in ("취소 불가", "취소·변경 불가"):
        add("취소 불가", "warn", str(t.get("cancel") or cs))
    if is_noshop(t):
        add("노쇼핑", "plain", "쇼핑 0회 상품")
    if "출발확정" in (t.get("tags") or []) or str(t.get("booked") or "") in ("출발확정", "실시간 확정"):
        add("출발확정", "plain", "출발이 확정된 상품")
    if t.get("private"):
        add("단독 진행", "plain", "단독(프라이빗) 상품")
    if "노팁" in (t.get("tags") or []):
        add("노팁", "plain", "팁 없음")
    if t.get("priceUnit") == "team":
        add("1팀 단가", "plain", "인원수와 무관한 팀(척) 단가")
    return out


def _date_badge(day: str):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(day or ""))
    if not m:
        return None
    return (f"{m.group(2)}.{m.group(3)} 조회", "date", f"가격·조건 확인일 {day}")


def badges_html(t: dict) -> str:
    items = decide_badges(t)
    if t.get("checkedAt"):
        d = _date_badge(t["checkedAt"])
        if d:
            items.append(d)
    if not items:
        return ""
    return '<div class="dbadges">' + "".join(
        f'<span class="db db--{c}" title="{esc(ti)}">{esc(x)}</span>' for x, c, ti in items
    ) + "</div>"


_TICKET_CACHE = None


def tour_ticket_url(city: str) -> str:
    """도시 코드 → 트립닷컴 입장권·액티비티 목록 링크(있는 도시만)."""
    global _TICKET_CACHE
    if _TICKET_CACHE is None:
        try:
            _TICKET_CACHE = json.loads((DATA / "tripcom.json").read_text(encoding="utf-8")).get("tickets") or []
        except (OSError, ValueError):
            _TICKET_CACHE = []
    for tk in _TICKET_CACHE:
        if tk.get("cityId") == city:
            return tk["url"]
    return ""


def wish_item(t: dict) -> str:
    """찜 버튼이 localStorage 에 남길 최소 정보(이름·링크·사진·가격)."""
    unit = "1팀" if is_team_item(t) else "1인"
    data = {"n": t["title"], "u": t["url"], "i": t["img"], "p": f"{unit} {won(t['sale'])}원~", "t": "투어",
            "pr": t["sale"], "un": unit, "ct": t.get("city_label", "")}
    # v42: 같은 도시의 트립닷컴 입장권·액티비티 목록이 있으면 견적서에 두 번째 CTA 로 붙인다
    ticket = tour_ticket_url(t.get("city"))
    if ticket:
        data["tu"] = ticket
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))



def card_html(t: dict, order: int, extra_cls: str = "") -> str:
    search_key = " ".join([
        t["title"], t["seller"], t.get("theme", ""), t.get("label", ""),
        t.get("type", ""), COUNTRY_NAME.get(t["country"], ""), t["city_label"],
        " ".join(t.get("tags", [])),
    ]).lower()

    specs = [
        f'<li><svg class="ic" aria-hidden="true"><use href="#i-clock"/></svg><span>{esc(duration_text(t["duration"]))}</span></li>',
        f'<li><svg class="ic" aria-hidden="true"><use href="#i-pin"/></svg><span>{esc(t["meetShort"])}</span></li>',
        f'<li class="{"alert" if "별도" in t["ticket"] else ""}"><svg class="ic" aria-hidden="true"><use href="#i-ticket"/></svg><span>{esc(t["ticket"])}</span></li>',
    ]
    ex = extra_rec(t)
    if t["extraFees"]:
        label = f'현장 +{won(ex["krw"])}원' if ex["krw"] else "현장 추가금"
        specs.append('<li class="alert" title="' + esc(ex["basis"]) + '">'
                     '<svg class="ic" aria-hidden="true"><use href="#i-info"/></svg>'
                     f'<span>{esc(label)}</span></li>')

    caution = (f'<p class="caution"><svg class="ic" aria-hidden="true"><use href="#i-info"/></svg>'
               f'<span>{esc(t["caution"])}</span></p>') if t.get("caution") else ""

    return f"""<article class="pcard{(' ' + extra_cls) if extra_cls else ''}" id="t-{t['id']}" data-id="{t['id']}" data-city="{t['city']}" data-country="{t['country']}"
        data-type="{esc(t.get('type',''))}" data-fee="{t.get('fee', 3)}"
        data-extra="{1 if t['extraFees'] else 0}" data-korean="{1 if '한국어' in t['guide'] else 0}"
        data-notip="{1 if '노팁' in t.get('tags', []) else 0}" data-noshop="{1 if is_noshop(t) else 0}"
        data-premium="{1 if is_premium(t) else 0}" data-private="{1 if t.get('private') else 0}"
        data-price="{t['sale']}" data-cancel="{t['cancelDays']}" data-order="{order}" data-search="{esc(search_key)}">
        <div class="thumb">
          <img src="{esc(t['img'])}" srcset="{esc(t['img'])} 660w, {esc(t['imgLg'])} 1200w"
               sizes="(max-width:620px) 92vw, (max-width:1000px) 46vw, 380px"
               width="1200" height="800" alt="{esc(t['theme'])} — {esc(t['title'])}" loading="lazy" />
          {tag_html(t)}
        </div>
        <div class="body">
          <p class="loc">{flag_svg(t['country'], 15, 10.5)}<span>{esc(t['city_label'])} · {esc(t['seller'])}</span></p>
          <h3>{esc(t['title'])}</h3>
          {badges_html(t)}
          {rating_html(t)}
          <ul class="specs">{''.join(specs)}</ul>
          <p class="cancels"><svg class="ic" aria-hidden="true"><use href="#i-check"/></svg>{esc(t['cancelShort'])}</p>
          {caution}
          {price_html(t)}
          {real_line(t)}
          <div class="card-actions">
            <a class="book" href="{esc(t['url'])}" target="_blank" rel="noopener sponsored">{book_cta(t)} <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>
            <button class="cmp-btn" type="button" data-cmp-add="tour:{t['id']}" aria-pressed="false" title="이 상품을 비교 바구니에 담기">비교</button>
            <button class="wish-btn" type="button" data-wish="tour:{t['id']}" aria-pressed="false" aria-label="찜하기" title="찜하기">
              <svg aria-hidden="true"><use href="#i-heart"/></svg><span class="wish-t">찜</span>
            </button>
          </div>
        </div>
      </article>"""


def table_row(t: dict) -> str:
    if t["extraFees"]:
        more = f' 외 {len(t["extraFees"]) - 1}건' if len(t["extraFees"]) > 1 else ""
        extra = f'<span class="extra">⚠ {esc(t["extraFees"][0])}{more}</span>'
    else:
        extra = '<span class="none">없음</span>'
    minpax = (
        '<span class="na">상세페이지 확인 필요</span>'
        if "확인" in t["minPax"]
        else f'{esc(t["minPax"])} / {esc(t["maxPax"])}'
    )
    pct = pct_off(t)
    price_cell = (f'<span class="was">{won(t["price"])}원</span>{won(t["sale"])}원 <em>{pct}% 할인가</em>'
                  if pct else f'{won(t["sale"])}원 <em>정가 판매</em>')
    # v73: 표의 미팅·포함·취소 칸은 카드에 같은 내용이 이미 있어 짧은 표기(meetShort·ticket·cancelShort)로 줄인다
    meet_s = t.get("meetShort") or t["meeting"]
    incl_s = t.get("ticket") or t["includes"]
    cancel_s = t.get("cancelShort") or t["cancel"]
    return (f'<tr data-id="{t["id"]}"><td class="pname">'
            f'<a href="{esc(t["url"])}" target="_blank" rel="noopener sponsored">{esc(t["title"])}</a>'
            f'<span>{esc(t["seller"])} · {esc(t["type"])}</span></td>'
            f'<td class="price">{price_cell}</td>'
            f'<td class="cell">{esc(t["duration"])}<br /><span class="na">{esc(t["guide"])}</span></td>'
            f'<td class="cell">{esc(meet_s)}<br /><span class="na">{esc(t["meetingTime"])}</span></td>'
            f'<td class="cell">{esc(incl_s)}</td><td class="cell">{extra}</td>'
            f'<td class="cell">{minpax}</td><td class="cell">{esc(cancel_s)}</td></tr>')


def promo_tile(city: dict, count: int, wide: bool = False) -> str:
    if count == 1:
        title = f"{esc(city['title'])} 상품<br />가격·조건 상세표"
        sub = "미팅 장소·포함 내역·취소 규정을 한 줄로 정리했어요"
        kicker = "DETAIL"
    else:
        title = f"{esc(city['title'])} {count}개 상품<br />가격·조건 비교표"
        sub = "입장료·현장 추가금·취소 규정을 한 줄로 정리했어요"
        kicker = "COMPARE"
    cls = "promo promo--wide" if wide else "promo"
    return f"""<button class="{cls}" type="button" data-open-cmp="{city['id']}">
        <span class="promo-ic"><svg class="ic" aria-hidden="true"><use href="#i-ticket"/></svg></span>
        <span class="promo-kicker">{kicker}</span>
        <b>{title}</b>
        <span class="promo-sub">{sub}</span>
        <span class="promo-go">표 펼쳐보기 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></span>
      </button>"""


def render_intent() -> str:
    """v94: 홈 첫 화면(모바일 375px 기준 한 화면 안)에 붙는 검색 의도별 빠른 진입.

    쇼츠·검색으로 들어온 사람이 첫 화면에서 바로 글·도구로 갈 수 있게 4가지 의도로 묶는다.
    링크는 모두 실제 페이지(가이드 350편 안)나 도구 페이지다.
    """
    groups = [
        ("일본 입국·교통·면세", "JP", [
            ("비짓재팬 QR", "guides/japan-visit-japan-web-qr-code-entry-guide.html"),
            ("모바일 스이카", "guides/japan-mobile-suica-pasmo-icoca-guide.html"),
            ("돈키호테 면세", "guides/japan-drugstore-matsukiyo-donki-shopping-guide.html"),
            ("교토 1일권", "kyoto.html"),
        ]),
        ("항공 수하물·자리·결제", "FLIGHT", [
            ("LCC 수하물", "guides/lcc-baggage-fee-saving-tips-guide.html"),
            ("좌석 고르기", "guides/airline-seat-selection-tips-guide.html"),
            ("DCC·ATM 수수료", "guides/overseas-card-dcc-atm-tips-guide.html"),
            ("수하물 규정", "baggage.html"),
        ]),
        ("동남아·유럽 꿀팁", "ASIA·EU", [
            ("방콕 사기 예방", "guides/bangkok-thailand-travel-tips-scam-guide.html"),
            ("다낭 필수 정보", "guides/danang-vietnam-travel-tips-essentials-guide.html"),
            ("파리 꿀팁", "guides/paris-france-travel-tips-essentials-guide.html"),
            ("런던 꿀팁", "guides/london-uk-travel-tips-essentials-guide.html"),
        ]),
        ("공항·환전·체크리스트", "BEFORE GO", [
            ("인천공항 T1/T2", "guides/incheon-airport-terminal1-vs-terminal2-guide.html"),
            ("출국 체크리스트", "checklist.html"),
            ("출발 전 준비 허브", "prep.html"),
            ("환전·카드 수수료", "guides/currency-payment-fees.html"),
            ("SOS 긴급번호", "sos.html"),
        ]),
    ]
    rows = []
    for title, kicker, links in groups:
        chips = "".join(f'<a href="{u}">{esc(t)}</a>' for t, u in links)
        rows.append(
            f'<div class="intent-row"><span class="intent-k">{kicker}</span>'
            f'<b class="intent-t">{esc(title)}</b><div class="intent-links">{chips}</div></div>'
        )
    return (
        '<section class="intent" aria-label="지금 많이 찾는 여행 준비">\n  <div class="wrap">\n'
        '    <div class="intent-head"><b>지금 많이 찾는 여행 준비</b>'
        '<span>쇼츠·검색에서 가장 많이 들어오는 주제로 바로</span>'
        f'<a href="guides/">가이드 {GUIDES_COUNT}편 전체 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a></div>\n'
        '    <div class="intent-grid">\n      ' + "\n      ".join(rows) + '\n    </div>\n  </div>\n</section>'
    )


def render_hub_strip(data: dict) -> str:
    """첫 화면 CTA 아래에 붙는 도시 페이지 바로가기(홈 → 허브 내부 링크).

    v25: 13곳으로 늘고 서울·여수·경주는 단독 투어 상품이 없어, 그 도시는
    '투어 0' 대신 찐숙소 수를 보여 준다(숙소도 없으면 가이드).
    """
    chips = []
    for hub in HUB_LIST:
        ids = set(hub.get("cityIds") or [hub["slug"]])
        items = [t for t in data["tours"] if t["city"] in ids]
        low = min((t["sale"] for t in items), default=0)
        n = len(items)
        stays = STAY_CNT.get(hub["slug"], 0)
        if n:
            meta, title = f"투어 {n}", f"{hub['name']} 투어 {n}개 · {won(low)}원~"
        elif stays:
            meta, title = f"숙소 {stays}", f"{hub['name']} 찐숙소 {stays}곳 · 맛집·가이드"
        else:
            meta, title = "가이드", f"{hub['name']} 여행 가이드·맛집"
        chips.append(
            f'<a class="hub-chip" href="{hub["slug"]}" title="{esc(title)}">'
            f'<span class="hc-fl">{flag_svg(hub["flag"], 16, 11.2)}</span>'
            f'<span class="hc-t"><b>{esc(hub["nav"])}</b><i>{meta}</i></span></a>'
        )
    return ("\n        ").join(chips)


def city_section(city: dict, items: list, tours: list) -> str:
    lowest = min(t["sale"] for t in items)
    korean_n = sum(1 for t in items if "한국어" in t["guide"])
    free_n = sum(1 for t in items if "자유" in t["guide"])
    extra_count = sum(1 for t in items if t["extraFees"])
    types = []
    for t in items:
        if t["type"] not in types:
            types.append(t["type"])
    cards = "\n        ".join(
        card_html(t, tours.index(t), "pcard--wide" if len(items) == 1 else "") for t in items
    )
    grid_cls = "pgrid"
    strip = ""
    if len(items) == 1:
        grid_cls += " pgrid--single"
        cards += "\n        " + promo_tile(city, len(items))
    elif len(items) % 3 == 1:
        grid_cls += " pgrid--two"
    elif len(items) % 3 == 2:
        cards += "\n        " + promo_tile(city, len(items))
    rows = "\n            ".join(table_row(t) for t in items)
    # v75: 접힌 비교표 본문은 조각으로 뺀다(처음 화면에서 display:none 인 영역)
    table_html = f"""<div class="table-wrap">
          <table class="compare">
            <caption class="sr-only">{esc(city['title'])} 네이버 여행 상품 {len(items)}개 비교표</caption>
            <thead>
              <tr>
                <th scope="col">상품</th>
                <th scope="col">가격(1인)</th>
                <th scope="col">소요·가이드</th>
                <th scope="col">미팅·시각</th>
                <th scope="col">포함 사항</th>
                <th scope="col">현장 추가금</th>
                <th scope="col">최소/최대 인원</th>
                <th scope="col">취소 규정</th>
              </tr>
            </thead>
            <tbody>
            {rows}
            </tbody>
          </table>
        </div>"""

    if korean_n == len(items):
        guide_stat = "전 상품 한국어 가이드"
    elif korean_n and free_n:
        guide_stat = f"한국어 가이드 {korean_n}개 · 자유일정 {free_n}개"
    elif free_n == len(items):
        guide_stat = "전 상품 자유일정(가이드 없음)"
    else:
        guide_stat = "가이드 언어 확인"

    hub_slug = HUB_OF_CITY.get(city["id"])
    # v75: 찜 버튼의 트립닷컴 보조 링크(tu)를 카드마다 반복하지 않고 도시 섹션에 한 번만 둔다
    _tu = tour_ticket_url(city["id"])
    tu_attr = f' data-tu="{esc(_tu)}"' if _tu else ""
    hub_link = (
        f'<a class="city-hub" href="{hub_slug}">도시 페이지 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>'
        if hub_slug else ""
    )
    stats = [
        f'<span class="stat low">최저 {won(lowest)}원</span>',
        f'<span class="stat">상품 {len(items)}개 · {"·".join(types)}</span>',
        f'<span class="stat{" warn" if extra_count else ""}">현장 추가금 {extra_count}개 상품</span>',
        f'<span class="stat">{guide_stat}</span>',
    ]
    tc_city = TC_CITY.get(city["id"])
    if tc_city:
        stats.append(
            f'<a class="stat stat-link" href="#tripcom" data-tc-city="{esc(tc_city[0])}">'
            f'🏨 {esc(tc_city[1])} 숙소·항공 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>'
        )

    return f"""<section class="city" id="{city['id']}" data-country="{city['country']}"{tu_attr}>
      <div class="city-head">
        <div class="city-title">
          <span class="flag" aria-hidden="true">{flag_svg(city['country'], 25, 17.5)}</span>
          <h2>{esc(city['title'])}</h2>
          <span class="cnt">{len(items)}개 상품</span>
          {hub_link}
        </div>
        <p class="sub">{esc(city['tagline'])}</p>
        <div class="city-stats">
          {''.join(stats)}
        </div>
      </div>

      <div class="{grid_cls}">
        {cards}
      </div>{strip}

      <details class="cmp">
        <summary>
          <span class="lhs"><svg class="ic" aria-hidden="true"><use href="#i-ticket"/></svg><span>{esc(city['title'])} {len(items)}개 상품, 가격·조건 한눈에 비교표</span></span>
          <span class="hint">표 펼치기</span>
        </summary>
        {frag(f"cmp-{city['id']}", "tables.json", table_html, "near")}
        <p class="scroll-hint">표는 좌우로 넘겨서 볼 수 있습니다. 취소선은 할인 전 판매가이고, ‘상세페이지 확인 필요’는 판매 페이지에 값이 표기되지 않은 항목입니다.</p>
      </details>
    </section>"""


# ---------------------------------------------------------------- 탭/필터/검색
def country_counts(tours: list) -> dict:
    counts = {c: 0 for c, _, _ in COUNTRIES}
    for t in tours:
        if t["country"] in counts:
            counts[t["country"]] += 1
    return counts


def render_quickstrip(data: dict, courses: dict, essentials: dict, tripcom: dict) -> str:
    tc_flights = tripcom["flights"]
    tc_hotels = tripcom["hotels"]
    tours = data["tours"]
    counts = country_counts(tours)
    kr_n = counts.get("kr", 0)
    sea_n = counts.get("vn", 0) + counts.get("th", 0) + counts.get("sg", 0)
    west_n = counts.get("eu", 0) + counts.get("us", 0) + counts.get("oc", 0)

    items = [
        f'<a class="qn accent" href="#regions"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-search"/></svg></span><b>투어 찾기</b><i>{len(tours)}개</i></a>',
        f'<a class="qn" href="cities/"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-compass"/></svg></span><b>도시 페이지</b><i>{len(HUB_LIST)}곳</i></a>',
        f'<a class="qn" href="stays.html"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-pin"/></svg></span><b>찐숙소</b><i>{STAYS_COUNT}곳</i></a>',
        f'<a class="qn" href="#tripcom"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-plane"/></svg></span><b>숙소·항공·입장권</b><i>{len(tc_flights) + len(tc_hotels) + len(tripcom.get("tickets") or []) + len(tripcom.get("transfers") or []) + len(tripcom.get("cars") or []) + len(tripcom.get("esims") or []) + len(tripcom.get("rails") or [])}개</i></a>',
        f'<a class="qn" href="#planner"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-won"/></svg></span><b>예산 계산기</b><i>1분</i></a>',
        '<a class="qn" href="#checklist"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-check"/></svg></span><b>출국 준비</b><i>입국서류</i></a>',
        '<a class="qn" href="exchange.html"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-globe"/></svg></span><b>환율·면세</b><i>12통화</i></a>',
        '<a class="qn" href="passes.html"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-ticket"/></svg></span><b>패스 본전</b><i>4도시</i></a>',
        '<a class="qn" href="calendar.html"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-calendar"/></svg></span><b>시즌 캘린더</b><i>12개월</i></a>',
        '<a class="qn" href="baggage.html"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-plane"/></svg></span><b>수하물</b><i>8곳</i></a>',
        f'<a class="qn" href="#essentials"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-signal"/></svg></span><b>필수품</b><i>{len(essentials["products"])}개</i></a>',
        f'<a class="qn" href="#gifts"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-ticket"/></svg></span><b>선물·기념품</b><i>{GIFT_COUNTRIES}개국</i></a>',
        f'<a class="qn" href="#foods"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-pin"/></svg></span><b>맛집</b><i>{FOOD_COUNT}곳</i></a>',
        f'<a class="qn" href="guides/"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-compass"/></svg></span><b>여행 가이드</b><i>{GUIDES_COUNT}편</i></a>',
        '<a class="qn" href="#alert"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-bell"/></svg></span><b>특가 알림</b><i>무료</i></a>',
        f'<a class="qn" href="#courses"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-image"/></svg></span><b>여행 코스</b><i>{len(courses["courses"])}개</i></a>',
        f'<button class="qn" type="button" data-quick-scope="kr"><span class="qn-ic"><svg class="flag-ic" aria-hidden="true"><use href="#f-kr"/></svg></span><b>국내</b><i>{kr_n}개</i></button>',
        f'<button class="qn" type="button" data-quick-scope="jp"><span class="qn-ic"><svg class="flag-ic" aria-hidden="true"><use href="#f-jp"/></svg></span><b>일본</b><i>{counts.get("jp", 0)}개</i></button>',
        f'<button class="qn" type="button" data-quick-scope="sea"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-sun"/></svg></span><b>동남아</b><i>{sea_n}개</i></button>',
        f'<button class="qn" type="button" data-quick-scope="eu_us"><span class="qn-ic"><svg aria-hidden="true"><use href="#i-globe"/></svg></span><b>유럽·미주</b><i>{west_n}개</i></button>',
    ]
    return "\n    ".join(items)


def render_hot_strip(data: dict, courses: dict, essentials: dict, tripcom: dict) -> str:
    """모바일 첫 화면용 '최저가 바로가기' 6장 (v10).

    도시별 최저가 상품 4개 + 트립닷컴 숙소 1개 + eSIM 1개를 실제 제휴 링크로 바로 건다.
    데스크톱에서는 CSS 로 숨기고, 모바일(<=768px)에서만 보인다.
    """
    tours = data["tours"]
    cards = []
    for city in ("osaka", "tokyo", "danang", "jeju"):
        items = [t for t in tours if t["city"] == city]
        if not items:
            continue
        t = min(items, key=lambda x: x["sale"])
        short = re.split(r"\s*[(（]", t["title"])[0].strip()
        cards.append(
            f'<a class="hot-c" href="{esc(t["url"])}" target="_blank" rel="noopener sponsored">'
            f'<span class="hot-th"><img src="{esc(t["img"])}" alt="{esc(short)} — {esc(t["city_label"])} 여행 상품 사진" width="320" height="180" loading="lazy" /></span>'
            f'<span class="hot-k">{flag_svg(t["country"], 13, 9.1)} {esc(t["city_label"])}</span>'
            f'<b>{esc(short)}</b>'
            f'<span class="hot-p">{won(t["sale"])}원~ <em>1인</em></span></a>'
        )

    hotel = next((h for h in tripcom["hotels"] if h.get("cityId") == "osaka"), tripcom["hotels"][0])
    cards.append(
        f'<a class="hot-c" href="{esc(hotel["url"])}" target="_blank" rel="noopener sponsored">'
        f'<span class="hot-th hot-th--ic"><svg aria-hidden="true"><use href="#i-pin"/></svg></span>'
        f'<span class="hot-k">트립닷컴 · 숙소</span>'
        f'<b>{esc(hotel["city"])} 숙소 최저가 검색</b>'
        f'<span class="hot-p">가격비교 <em>무료취소</em></span></a>'
    )

    esim = next((e for e in essentials["products"] if e["id"] == "jp-esim-usimsa-3d"), None)
    if esim:
        cards.append(
            f'<a class="hot-c" href="{esc(ess_url(esim))}" target="_blank" rel="noopener sponsored">'
            f'<span class="hot-th hot-th--ic"><svg aria-hidden="true"><use href="#i-signal"/></svg></span>'
            f'<span class="hot-k">일본 · eSIM</span>'
            f'<b>일본 eSIM 3일 무제한</b>'
            f'<span class="hot-p">{won(esim["price"])}원~ <em>도착 즉시</em></span></a>'
        )

    head = ('<div class="hot-head"><b>지금 눈에 띄는 최저가</b><span>1인 기준</span>'
            f'<a href="#regions">투어 {len(tours)}개 전체 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a></div>')
    return head + '<div class="hot-row">' + "".join(cards) + "</div>"


def render_city_select(data: dict) -> str:
    tours = data["tours"]
    counts = country_counts(tours)
    per_city = {}
    for t in tours:
        per_city[t["city"]] = per_city.get(t["city"], 0) + 1
    out = ['<option value="all">전체 여행지</option>']
    for code, name, _ in COUNTRIES:
        if not counts[code]:
            continue
        out.append(f'<option value="{code}">{esc(name)} 전체</option>')
        for c in data["cities"]:
            if c["country"] == code and per_city.get(c["id"]):
                out.append(f'<option value="{c["id"]}">{esc(name)} · {esc(c["name"])}</option>')
    # 국가 탭에 없는 나라(발리·두바이·튀르키예 등)도 목록에서 고를 수 있게 뒤에 붙인다
    known = {code for code, _n, _s in COUNTRIES}
    for c in data["cities"]:
        if c["country"] in known or not per_city.get(c["id"]):
            continue
        out.append(f'<option value="{c["id"]}">{esc(COUNTRY_NAME.get(c["country"], c["name"]))} · {esc(c["name"])}</option>')
    return ("\n            ").join(out)


def render_country_tabs(data: dict) -> str:
    tours = data["tours"]
    counts = country_counts(tours)
    out = [f'<button type="button" role="tab" class="ctab" data-scope="all" aria-selected="true">전체 <b class="n">{len(tours)}</b></button>']
    for code, name, sym in COUNTRIES:
        if counts[code]:
            out.append(
                f'<button type="button" role="tab" class="ctab" data-scope="{code}" aria-selected="false">'
                f'<svg class="flag-ic"><use href="#{sym}"/></svg> {esc(name)} <b class="n">{counts[code]}</b></button>'
            )
    return ("\n      ").join(out)


def render_city_chips(data: dict) -> str:
    per_city = {}
    for t in data["tours"]:
        per_city[t["city"]] = per_city.get(t["city"], 0) + 1
    out = []
    for c in data["cities"]:
        n = per_city.get(c["id"])
        if not n:
            continue
        out.append(
            f'<button type="button" class="cchip" data-city="{c["id"]}" data-country="{c["country"]}">'
            f'{flag_svg(c["country"], 14, 9.8)} {esc(c["name"])} <span class="n">{n}</span></button>'
        )
    return ("\n        ").join(out)


def render_typebar(data: dict) -> str:
    tours = data["tours"]
    type_counts = {}
    for t in tours:
        type_counts[t["type"]] = type_counts.get(t["type"], 0) + 1
    types = ['<button class="chip type-chip" type="button" data-type="all" aria-pressed="true">전체 유형</button>']
    for typ in TYPE_ORDER:
        if type_counts.get(typ):
            types.append(f'<button class="chip type-chip" type="button" data-type="{esc(typ)}" aria-pressed="false">{esc(typ)} <b>{type_counts[typ]}</b></button>')
    notip = sum(1 for t in tours if "노팁" in (t.get("tags") or []))
    noshop = sum(1 for t in tours if is_noshop(t))
    premium = sum(1 for t in tours if is_premium(t))
    filters = [
        f'<button class="chip" type="button" data-filter="notip" aria-pressed="false">노팁 <b>{notip}</b></button>',
        f'<button class="chip" type="button" data-filter="noshop" aria-pressed="false">노쇼핑 <b>{noshop}</b></button>',
        '<button class="chip" type="button" data-filter="korean" aria-pressed="false">한국어 가이드</button>',
        f'<button class="chip" type="button" data-filter="premium" aria-pressed="false">300만원+ <b>{premium}</b></button>',
    ]
    return ('<div class="tgroup">' + "".join(types) + '</div>'
            '<div class="tgroup tgroup--filters">' + "".join(filters) + '</div>')


# ---------------------------------------------------------------- 추천 코스
PRICE_TEXT = {
    "danang-bana-hills": "4,890원~",
    "tokyo-skyliner": "12,200원~",
    "tokyo-metro-pass": "5,600원~",
}


def course_item_html(item: dict, tours_by_id: dict, ess_by_id: dict, tc_by_id: dict | None = None) -> str:
    if item["kind"] == "tour":
        t = tours_by_id[item["ref"]]
        kind = t["type"]
        name = t["title"]
        price = f'{won(t["sale"])}원'
        url = t["url"]
    elif item["kind"] == "tc":
        # v61: 트립닷컴 입장권·공항픽업·eSIM 카드. 가격은 날짜·차종에 따라 달라 비운다.
        t = (tc_by_id or {})[item["ref"]]
        kind = t.get("label") or "트립닷컴"
        name = t["title"]
        price = "요금 보기"
        url = t["url"]
    else:
        e = ess_by_id[item["ref"]]
        kind = e.get("categoryLabel") or e["category"]
        name = e["name"]
        price = PRICE_TEXT.get(e["id"]) or f'{won(e["price"])}원'
        url = ess_url(e)
    note = f'<span class="tdl-why">{esc(item["note"])}</span>' if item.get("note") else ""
    warn = (f'<p class="tdl-note"><svg class="ic" aria-hidden="true"><use href="#i-info"/></svg>{esc(item["warn"])}</p>'
            if item.get("warn") else "")
    return f"""<a class="tdl" href="{esc(url)}" target="_blank" rel="noopener sponsored">
                  <span class="tdl-kind">{esc(kind)}</span>
                  <span class="tdl-txt"><b>{esc(name)}</b>{note}</span>
                  <span class="tdl-price">{esc(price)}</span>
                  <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg>
                </a>{warn}"""


def course_pick(course: dict, idx: int, link_count: int) -> str:
    sel = "true" if idx == 0 else "false"
    nights = ""
    m = re.search(r"(\d박\s*\d일)", course["title"])
    if m:
        nights = m.group(1)
    return f"""<button type="button" class="pick" role="tab" data-course="{course['id']}" aria-selected="{sel}"
        aria-controls="course-{course['id']}" id="cpick-{course['id']}">
        <picture>{pic_sources(course['img'], "", "(max-width:620px) 46vw, 260px")}
        <img src="{esc(course['img'])}" alt="{esc(course['title'])} 대표 사진" width="1600" height="1000" loading="lazy" decoding="async" /></picture>
        <span class="pk-tag">{esc(course.get('tag', nights))}</span>
        <span class="pk-b"><b>{esc(course['title'])}</b><span class="pk-d">{len(course['days'])}일 일정 · 예약 링크 {link_count}곳</span></span>
      </button>"""


def course_panel(course: dict, idx: int, tours_by_id: dict, ess_by_id: dict,
                 tc_by_id: dict | None = None, guides_by_slug: dict | None = None) -> str:
    days = []
    link_count = 0
    for d in course["days"]:
        items = "\n              ".join(course_item_html(i, tours_by_id, ess_by_id, tc_by_id) for i in d["items"])
        link_count += len(d["items"])
        if d.get("img"):
            photo = (f'<div class="day-photo"><img src="{esc(d["img"])}" alt="{esc(d["title"])}" '
                     f'width="900" height="600" loading="lazy" /></div>')
        else:
            photo = '<div class="day-photo empty"><svg aria-hidden="true"><use href="#i-image"/></svg></div>'
        links = (f'<div class="day-links">\n              {items}\n              </div>'
                 if d["items"] else
                 '<p class="day-free"><svg class="ic" aria-hidden="true"><use href="#i-check"/></svg>자유일정 · 예약할 것이 없습니다</p>')
        days.append(f"""<li class="day">
            <div class="day-no"><span>DAY</span><b>{d['no']}</b></div>
            {photo}
            <div class="day-main">
              <h4>{esc(d['title'])}</h4>
              <p class="day-memo">{esc(d['memo'])}</p>
              {links}
            </div>
          </li>""")

    pkg = course.get("package")
    p = tours_by_id[pkg["ref"]] if pkg else None
    more_n = len(course["days"]) - 2
    days_more = ("" if more_n < 1 else
                 f'<button class="days-more" type="button" data-days-more aria-expanded="false" '
                 f'data-more-label="남은 {more_n}일 일정 더 보기">남은 {more_n}일 일정 더 보기 '
                 '<svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></button>')
    active = " active" if idx == 0 else ""
    hidden = "" if idx == 0 else " hidden"
    why = "".join(f"<li>{esc(w)}</li>" for w in course.get("why", []))
    prices = [tours_by_id[i["ref"]]["sale"] for d in course["days"] for i in d["items"] if i["kind"] == "tour"]
    if prices:
        lowest = min(prices)
    elif p:
        lowest = p["sale"]
    else:
        lowest = None
    price_fact = f'<span>최저 <b>{won(lowest)}원</b>~</span>' if lowest else ""
    pkg_html = (f'<a class="side-card pkg" href="{esc(p["url"])}" target="_blank" rel="noopener sponsored">'
                f'<span class="pkg-k">항공+숙소까지 한 번에</span>'
                f'<b>{esc(p["title"])}</b>'
                f'<span class="pkg-p">{won(p["sale"])}원~ · {esc(p["seller"])}</span>'
                f'<span class="pkg-n">{esc(pkg["note"])}</span>'
                f'<span class="pkg-go">패키지 보기 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></span>'
                '</a>') if p else ""
    cguides = "".join(
        f'<a class="cguide" href="guides/{esc(g["slug"])}"><b>{esc((guides_by_slug or {}).get(g["slug"], {}).get("navTitle") or g["label"])}</b>'
        f'<span>{esc(g["label"])}</span><svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>'
        for g in (course.get("guides") or [])
    )
    cguides_html = (f'<div class="side-card cguide-card">'
                    f'<span class="side-k"><svg aria-hidden="true"><use href="#i-compass"/></svg>이 코스 자세히 보기</span>'
                    f'<div class="cguide-list">{cguides}</div></div>') if cguides else ""

    # v75: 일차별 타임라인(패널 본문에서 가장 무거운 부분)은 조각으로 빼고,
    #       히어로·사이드의 코스 가이드 링크는 HTML 에 남긴다(내부 링크 유지)
    p_main = f"""<div class="p-main">
          <p class="p-lead">{esc(course['lead'])}</p>
          <ol class="timeline">
            {''.join(days)}
          </ol>
          {days_more}
        </div>"""
    if idx:
        p_main = frag(f"course-{course['id']}", "courses.json", p_main, "idle")

    inner = f"""
      <div class="panel-hero">
        <picture>{pic_sources(course['img'], "", "(max-width:620px) 92vw, 800px")}
        <img src="{esc(course['img'])}" alt="{esc(course['title'])} 분위기 사진" width="1600" height="1000" loading="lazy" decoding="async" /></picture>
        <div class="ph-t">
          <div class="left">
            <span class="ph-k">COURSE {idx + 1:02d} · {esc(COUNTRY_NAME.get(course['country'], ''))} · {esc(course.get('tag', ''))}</span>
            <h3>{esc(course['title'])}</h3>
            <p class="ph-hook">{esc(course.get('hook', ''))}</p>
          </div>
          <div class="ph-facts">
            <span><b>{len(course['days'])}일</b> 일정</span>
            <span>예약 링크 <b>{link_count}곳</b></span>
            {price_fact}
          </div>
        </div>
      </div>

      <div class="panel-body">
        {p_main}

        <aside class="side">
          <div class="side-card why-card">
            <span class="side-k"><svg aria-hidden="true"><use href="#i-compass"/></svg>왜 이 코스인가</span>
            <ul class="why-list">{why}</ul>
          </div>
          <div class="side-card lodge">
            <span class="side-k"><svg aria-hidden="true"><use href="#i-pin"/></svg>숙소 추천 지역</span>
            <b>{esc(course['lodge']['area'])}</b>
            <p>{esc(course['lodge']['note'])}</p>
            <a class="lodge-link" href="#alert">특가 뜨면 알림 신청 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>
          </div>
          {cguides_html}
          {pkg_html}
        </aside>
      </div>"""
    return (f'<div class="panel{active}" id="course-{course["id"]}" role="tabpanel" '
            f'aria-labelledby="cpick-{course["id"]}"{hidden}>{inner}</div>')


def render_course_picker(courses: dict, tours_by_id: dict, ess_by_id: dict) -> str:
    out = []
    for idx, c in enumerate(courses["courses"]):
        n = sum(len(d["items"]) for d in c["days"])
        out.append(course_pick(c, idx, n))
    return ("\n      ").join(out)


def render_course_index(courses: dict) -> str:
    """v62: 모바일 코스 빠른 선택 칩 — 21편을 한눈에 보고 바로 열 수 있게."""
    out = []
    for idx, c in enumerate(courses["courses"]):
        short = re.sub(r"\s*\d+박\s*\d+일\s*$", "", c["title"]).strip()
        cur = "true" if idx == 0 else "false"
        out.append(f'<button type="button" class="pidx" data-course="{c["id"]}" aria-current="{cur}"'
                   f' aria-controls="course-{c["id"]}"><span class="pidx-n">{idx + 1:02d}</span>'
                   f'<b>{esc(short)}</b></button>')
    return "\n      ".join(out)


def render_course_panels(courses: dict, tours_by_id: dict, ess_by_id: dict,
                         tc_by_id: dict | None = None, guides_by_slug: dict | None = None) -> str:
    return ("\n\n    ").join(
        course_panel(c, i, tours_by_id, ess_by_id, tc_by_id, guides_by_slug)
        for i, c in enumerate(courses["courses"])
    )


# ---------------------------------------------------------------- 여행 필수품
def ess_url(e: dict) -> str:
    """제휴 링크: 쿠팡 파트너스는 url, 네이버 커넥트는 naverMe."""
    return e.get("url") or e["naverMe"]


def ess_cta(e: dict) -> str:
    if e.get("partner") == "coupang":
        return "쿠팡에서 구매"
    if e.get("partner") == "trip.com":
        return "트립닷컴에서 예약"
    return "네이버에서 구매"


def render_essentials(essentials: dict) -> str:
    groups = {}
    for e in essentials["products"]:
        groups.setdefault(e["category"], []).append(e)

    blocks = []
    for key, label, note in ESS_GROUPS:
        items = groups.get(key, [])
        if not items:
            continue
        cards = []
        for e in items:
            city = e.get("cities", ["공통"])[0]
            flag = ""
            code = CITY_COUNTRY.get(city, "")
            if code:
                flag = flag_svg(code, 13, 9.1)
            city_txt = "모든 여행지" if city == "공통" else city
            thumb = ""
            if e.get("image"):
                thumb = (f'<span class="ess-thumb"><img src="{esc(e["image"])}" alt="{esc(e["name"])}"'
                         f' width="400" height="400" loading="lazy" /></span>')
            if e.get("listPrice") and e["listPrice"] > e["price"]:
                price_html = f'{won(e["price"])}원<small class="sl">{won(e["listPrice"])}원</small>'
            else:
                price_html = f'{won(e["price"])}원<small>~</small>'
            cards.append(f"""<a class="ess" href="{esc(ess_url(e))}" target="_blank" rel="noopener sponsored">
              {thumb}
              <span class="ess-k">{flag}{esc(city_txt)} · {esc(e.get('categoryLabel') or e['category'])}</span>
              <b>{esc(e['name'])}</b>
              <span class="ess-store">{esc(e['store'])}</span>
              <span class="ess-foot"><span class="ess-price">{price_html}</span>
                <span class="ess-go">{ess_cta(e)} <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></span></span>
            </a>""")
        cp_note = (""
                   if key not in ("여행용품", "여행필수템", "여행장비") else
                   '<p class="ess-cp-note">이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다. '
                   f'가격·재고는 2026년 11월 20일 확인 기준이며 판매자가 수시로 바꿀 수 있습니다.</p>')
        grid_cls = "ess-grid ess-grid-4" if key in ("여행용품", "여행필수템", "여행장비", "eSIM") else "ess-grid"
        blocks.append(f"""<div class="ess-group">
      <div class="ess-ghead"><h3>{label}</h3><span class="n">{len(items)}</span><span class="line" aria-hidden="true"></span><span class="ess-gnote">{esc(note)}</span></div>
      <div class="{grid_cls}">
        {''.join(cards)}
      </div>
      {cp_note}
    </div>""")
    # v80: 준비물 카드 65장(약 46KB)은 첫 화면 파싱에서 빼고 data/frags/essentials.json 으로 옮긴다.
    # 자리(div.lz)는 tp-frag.js 가 이 섹션이 화면 1,200px 앞에 오면 채운다.
    return ('<div class="ess-flow" data-mf="3" data-mf-label="eSIM·교통패스·입장권·공항픽업 더 보기">'
            + frag("ess-flow-groups", "essentials.json", "\n    ".join(blocks), "near") + "</div>")


# ---------------------------------------------------------------- 나라별 선물·기념품
def _gift_links(links: list, data: dict, essentials: dict, tripcom: dict, guides: dict) -> list:
    """gifts.json 의 링크 id 를 이미 검증된 제휴 링크로 바꾼다.

    새 URL 을 만들지 않고 tours.json·tripcom.json·essentials.json·guides.json 에
    실제로 있는 항목만 참조한다(없는 id 는 조용히 건너뛴다).
    """
    tours = {t["id"]: t for t in data["tours"]}
    ess = {e["id"]: e for e in essentials["products"]}
    hotels = {h.get("cityId"): h for h in tripcom["hotels"] if h.get("cityId")}
    gby = {g["slug"]: g for g in guides.get("guides", [])}
    out = []
    for ln in links:
        kind = ln.get("kind")
        i = ln.get("id")
        if kind == "tour" and i in tours:
            t = tours[i]
            title = re.split(r"\s*[(（]", t["title"])[0].strip()
            out.append((t["url"], "투어", title, f"{won(t['sale'])}원~"))
        elif kind == "hotel" and i in hotels:
            h = hotels[i]
            out.append((h["url"], "숙소", f"{h['city']} 숙소 최저가", "트립닷컴"))
        elif kind == "ess" and i in ess:
            e = ess[i]
            name = re.sub(r"^\[[^\]]+\]\s*", "", e["name"])
            name = re.split(r"\s{2,}|\s*\(", name)[0].strip()
            if len(name) > 24:
                name = name[:24].rstrip() + "…"
            out.append((e.get("url") or e["naverMe"], "준비물", name, f"{won(e['price'])}원"))
        elif kind == "guide" and i in gby:
            g = gby[i]
            out.append((f"guides/{g['slug']}.html", "가이드", g["navTitle"], f"{g['read']}분"))
    return out


def render_gifts(data: dict, gifts: dict, essentials: dict, tripcom: dict, guides: dict) -> str:
    """나라 탭 6개 + 카드 리스트. 탭 전환은 template.html 의 JS 가 처리한다."""
    tabs, panels = [], []
    for n, c in enumerate(gifts["countries"]):
        cid = c["id"]
        on = n == 0
        tabs.append(
            f'<button class="gift-tab{" on" if on else ""}" type="button" role="tab" id="gtab-{cid}"'
            f' aria-controls="gpanel-{cid}" aria-selected="{"true" if on else "false"}" data-gift-tab="{cid}">'
            f'{flag_svg(c["flag"], 15, 10.5)}<b>{esc(c["name"])}</b><span>{len(c["items"])}</span></button>'
        )

        cards = []
        for it in c["items"]:
            lvl = " warn" if it.get("level") == "warn" else ""
            cards.append(f"""<article class="gift">
            <div class="gift-name"><b>{esc(it['name'])}</b><span>{esc(it.get('local', ''))}</span></div>
            <div class="gift-price"><b>{esc(it['price'])}</b><span>{esc(it['krw'])}</span></div>
            <div class="gift-where"><svg class="ic" aria-hidden="true"><use href="#i-pin"/></svg>{esc(it['where'])}</div>
            <p class="gift-tip">{esc(it['tip'])}</p>
            <span class="gift-cau{lvl}">{esc(it['caution'])}</span>
          </article>""")

        link_rows = []
        for url, kind, title, meta in _gift_links(c.get("links", []), data, essentials, tripcom, guides):
            ext = ' target="_blank" rel="noopener sponsored"' if url.startswith("http") else ""
            link_rows.append(
                f'<a class="gift-link" href="{esc(url)}"{ext}><i>{kind}</i><b>{esc(title)}</b><span>{esc(meta)}{" · 제휴" if ext else ""}</span></a>'
            )

        body = f"""
          <div class="gift-intro">
            <p>{c['intro']}</p>
            <div class="gift-duty"><b>{esc(c['name'])} 반입·면세 한 줄</b><span>{esc(c['duty'])}</span></div>
          </div>
          <div class="gift-grid" data-mf="3" data-mf-label="선물 목록 더 보기">
          {''.join(cards)}
          </div>
          <div class="gift-links">
          {''.join(link_rows)}
          </div>"""
        # v75: 첫 나라 외의 탭패널 본문은 조각으로 뺀다
        if not on:
            body = frag(f"gift-{cid}", "gifts.json", body, "idle")
        panels.append(
            f'<div class="gift-panel" id="gpanel-{cid}" role="tabpanel" aria-labelledby="gtab-{cid}"'
            f'{" hidden" if not on else ""}>{body}</div>'
        )

    return (
        '<div class="gift-card">\n'
        '  <div class="gift-tabs" role="tablist" aria-label="나라별 선물·기념품">\n    '
        + "\n    ".join(tabs)
        + '\n  </div>\n  '
        + "\n  ".join(panels)
        + f'\n  <p class="gift-note">가격은 2026년 11월 현지 매장 정가·공식 판매가 기준이고 환율은 {esc(gifts["fx"])}입니다. 매장·시기에 따라 달라지고, 면세·환급 절차와 반입 규정은 출국 전 관세청·검역본부 안내로 한 번 더 확인하세요.</p>\n</div>'
    )


# ---------------------------------------------------------------- 출국 준비 체크리스트
KR_ORDER = ("seoul", "incheon", "gangneung", "sokcho", "busan", "gyeongju", "tongyeong", "yeosu", "jeonju", "jeju")


def food_intro_line(rest: dict) -> str:
    """맛집 섹션 첫 문장 — 도시·가게 수는 data/restaurants.json 을 그대로 세어 만든다.

    도시를 추가할 때 문구를 손대지 않아도 숫자가 어긋나지 않게 한다.
    """
    cities = [c for c in rest["cities"] if c.get("items")]
    kr = [c for c in cities if c.get("country") == "kr"]
    ab = [c for c in cities if c.get("country") != "kr"]
    kr.sort(key=lambda c: (KR_ORDER.index(c["id"]) if c["id"] in KR_ORDER else len(KR_ORDER), cities.index(c)))
    total = sum(len(c["items"]) for c in cities)

    def names(group: list[dict]) -> str:
        return " / ".join(esc(c["name"]) for c in group)

    if kr and ab:
        lead = (f"실제로 영업 중인 가게 {total}곳을 골랐습니다 — "
                f"국내 {len(kr)}개 도시({names(kr)}), 해외 {len(ab)}개 도시({names(ab)}).")
    else:
        lead = f"실제로 영업 중인 가게 {total}곳을 골랐습니다."
    return lead


def render_restaurants(data: dict, rest: dict, guides: dict, tripcom: dict) -> str:
    """도시 탭 6개 + 맛집 카드. 카드마다 오전 투어 → 식사 → 선물 → 숙소 동선 링크를 붙인다.

    투어·숙소·가이드 링크는 새 URL 을 만들지 않고 tours.json · tripcom.json ·
    guides.json 에 실제로 있는 항목만 참조한다(없는 id 는 조용히 건너뛴다).
    """
    tours = {t["id"]: t for t in data["tours"]}
    hotels = {h.get("cityId"): h for h in tripcom["hotels"] if h.get("cityId")}
    gby = {g["slug"]: g for g in guides.get("guides", [])}

    def tour_short(t: dict) -> str:
        return re.split(r"\s*[(（]", t["title"])[0].strip()

    tabs, panels = [], []
    for n, c in enumerate(rest["cities"]):
        cid = c["id"]
        on = n == 0
        tabs.append(
            f'<button class="food-tab{" on" if on else ""}" type="button" role="tab" id="ftab-{cid}"'
            f' aria-controls="fpanel-{cid}" aria-selected="{"true" if on else "false"}" data-food-tab="{cid}">'
            f'{flag_svg(c["flag"], 15, 10.5)}<b>{esc(c["name"])}</b><span>{len(c["items"])}</span></button>'
        )

        # --- 동선: 오전 투어 → 점심 → 오후 선물·쇼핑 → 저녁 → 숙소
        def meal_step(slot: str, label: str) -> str:
            pick = next((i for i in c["items"] if i.get("slot") == slot), None)
            if not pick:
                return ""
            segs = pick["price"].split(" · ")
            short = " · ".join(segs[:2]) if len(segs) > 1 and segs[1].startswith("약") else segs[0]
            return (
                f'<li><span class="fr-k">{label}</span><a class="js-food-jump" href="#{esc(pick["id"])}">'
                f'{esc(pick["nameKo"])}</a><span class="fr-m">{esc(short)}</span></li>'
            )

        steps = []
        t = tours.get(c.get("tour"))
        if t:
            label = c.get("tourSlot") or ("오전" if c.get("tour", "").endswith("_g") else "패키지")
            steps.append(
                f'<li><span class="fr-k">{label}</span><a href="{esc(t["url"])}" target="_blank" rel="noopener sponsored">'
                f'{esc(tour_short(t))}</a><span class="fr-m">{won(t["sale"])}원~</span></li>'
            )
        steps.append(meal_step("점심", "점심"))
        g = gby.get(c.get("gift"))
        if g:
            steps.append(
                f'<li><span class="fr-k">오후</span><a href="#gifts">선물·기념품 {esc(c["name"])}</a>'
                f'<span class="fr-m">{g["read"]}분 가이드</span></li>'
            )
        steps.append(meal_step("저녁", "저녁"))
        h = hotels.get(c.get("hotel"))
        if h:
            steps.append(
                f'<li><span class="fr-k">숙소</span><a href="#tripcom">{esc(h["city"])} 숙소 최저가</a>'
                f'<span class="fr-m">트립닷컴</span></li>'
            )

        cards = []
        for it in c["items"]:
            _map = (f'https://www.google.com/maps/place/?q=place_id:{quote(it["place"])}' if it.get("place")
                    else f'https://www.google.com/maps/search/?api=1&query={quote(it.get("mapQ") or it.get("nameKo") or it.get("name", ""))}')
            links = [
                f'<a href="{esc(_map)}" target="_blank" rel="noopener nofollow">'
                f'<svg class="ic" aria-hidden="true"><use href="#i-pin"/></svg>지도</a>'
            ]
            if t:
                links.append(f'<a href="{esc(t["url"])}" target="_blank" rel="noopener sponsored">이 도시 투어</a>')
            if g:
                links.append(f'<a href="guides/{esc(g["slug"])}.html">선물 동선</a>')
            if h:
                links.append(f'<a href="#tripcom">숙소</a>')
            cards.append(f"""<article class="food" id="{esc(it['id'])}">
            <div class="food-top"><span class="food-area">{esc(it['area'])}</span><span class="food-slot">{esc(it['slot'])}</span></div>
            <h3 class="food-name">{esc(it['name'])}<span>{esc(it['nameKo'])} · {esc(it['category'])}</span></h3>
            <div class="food-dish"><b>{esc(it['dish'])}</b><span>{esc(it['price'])}</span></div>
            <ul class="food-facts">
              <li><i>영업</i>{esc(it['hours'])}</li>
              <li><i>휴무</i>{esc(it['closed'])}</li>
              <li><i>대기</i>{esc(it['wait'])}</li>
            </ul>
            <p class="food-tip">{esc(it['tip'])}</p>
            <span class="food-cau">{esc(it['caution'])}</span>
            <div class="food-foot">{''.join(links)}<span class="food-rate">{('구글 ' + esc(it['rating']) + (' · ' + esc(it['reviews']) if it.get('reviews') else '')) if it.get('rating') else '영업·메뉴는 지도에서 확인'}</span></div>
          </article>""")

        body = f"""
          <div class="food-intro"><p>{c['intro']}</p></div>
          <ol class="food-route" aria-label="{esc(c['name'])} 하루 동선">{''.join(steps)}</ol>
          <div class="food-grid" data-mf="3" data-mf-label="맛집 카드 더 보기">
          {''.join(cards)}
          </div>"""
        # v75: 첫 도시 외의 탭패널 본문은 조각으로 뺀다
        if not on:
            body = frag(f"food-{cid}", "foods.json", body, "idle")
        panels.append(
            f'<div class="food-panel" id="fpanel-{cid}" role="tabpanel" aria-labelledby="ftab-{cid}"'
            f'{" hidden" if not on else ""}>{body}</div>'
        )

    total = sum(len(c["items"]) for c in rest["cities"])
    return (
        '<div class="food-card">\n'
        '  <div class="food-tabs" role="tablist" aria-label="도시별 현지 맛집">\n    '
        + "\n    ".join(tabs)
        + '\n  </div>\n  '
        + "\n  ".join(panels)
        + f'\n  <p class="food-note">가게 {total}곳은 2026년 11월 20일 구글 지도에서 영업 중(OPERATIONAL)임을 확인했고, 가격은 공식 메뉴판·공식 안내 또는 2026년 10~11월 방문 기록이 일치하는 값만 적었습니다. 환율은 {esc(rest["fx"])}이고, 영업시간·휴무는 시장 휴시일이나 임시휴무로 달라질 수 있으니 출발 전에 가게 지도 링크로 한 번 더 확인하세요.</p>\n</div>'
    )


# ---------------------------------------------------------------- v26 여행 준비 D-Day
TIMELINE: dict = {}


def dday_steps() -> list[dict]:
    return TIMELINE.get("steps") or []


def dday_visible(it: dict, scope: str) -> bool:
    return it.get("scope", "both") in ("both", scope)


def dday_total(scope: str = "intl") -> int:
    return sum(1 for s in dday_steps() for it in s["items"] if dday_visible(it, scope))


def dday_meta_json() -> str:
    """홈 스트립·/checklist·#prepBox가 같이 쓰는 진행률 계산용 메타(작게)."""
    data = {
        "steps": [
            {
                "id": s["id"],
                "d": s["d"],
                "short": s.get("short", s["title"]),
                "items": [[it["id"], it.get("scope", "both")] for it in s["items"]],
            }
            for s in dday_steps()
        ],
        "totals": {sc: dday_total(sc) for sc in ("intl", "dom")},
    }
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def dday_item(it: dict, ess_by_id: dict) -> str:
    hint = f'<i>{esc(it["hint"])}</i>' if it.get("hint") else ""
    go = ""
    prod = it.get("product")
    if prod and prod in ess_by_id:
        e = ess_by_id[prod]
        go = (f'<a class="dstep-go" href="{esc(ess_url(e))}" target="_blank" rel="noopener sponsored">'
              f'{esc(it.get("cta") or "제휴 상품")} <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>')
    elif it.get("href"):
        go = (f'<a class="dstep-go" href="{esc(it["href"])}">'
              f'{esc(it.get("cta") or "바로 가기")} <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>')
    return (
        f'<li class="dstep-item" data-scope="{esc(it.get("scope", "both"))}">'
        f'<label><input type="checkbox" data-dday-id="{esc(it["id"])}" />'
        f'<span class="dstep-box" aria-hidden="true"></span>'
        f'<span class="dstep-txt"><b>{esc(it["label"])}</b>{hint}</span></label>{go}</li>'
    )


def dday_timeline_html(ess_by_id: dict | None = None) -> str:
    """v26: /checklist 상단 — D-30 → D-14 → D-3 → D-0 순서 타임라인.

    체크 상태는 브라우저 localStorage(assets/trip-save.js)가 복원하고,
    국내여행으로 바꾸면 여권·환전·eSIM 항목을 숨깁니다.
    """
    ess_by_id = ess_by_id or {}
    steps = dday_steps()
    scopes = TIMELINE.get("scopes") or [{"id": "intl", "name": "해외여행"}, {"id": "dom", "name": "국내여행"}]
    switch = "".join(
        f'<button type="button" data-dday-scope="{esc(s["id"])}" class="{"on" if i == 0 else ""}"'
        f' aria-pressed="{"true" if i == 0 else "false"}">{esc(s["name"])}</button>'
        for i, s in enumerate(scopes)
    )
    steps_html = "".join(
        f'<li class="dstep" data-step="{esc(s["id"])}">'
        f'<div class="dstep-h"><b class="dstep-d">{esc(s["d"])}</b>'
        f'<span class="dstep-t">{esc(s["title"])}</span>'
        f'<span class="dstep-when">{esc(s["when"])}</span>'
        f'<span class="dstep-n" data-dstep-count="{esc(s["id"])}">0/{sum(1 for it in s["items"] if dday_visible(it, "intl"))}</span></div>'
        f'<p class="dstep-why">{esc(s["why"])}</p>'
        f'<ul class="dstep-items">{"".join(dday_item(it, ess_by_id) for it in s["items"])}</ul>'
        f'<div class="dstep-tools">'
        + "".join(f'<a href="{esc(t["href"])}">{esc(t["label"])} <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>' for t in s.get("tools", []))
        + "</div></li>"
        for s in steps
    )
    scope_note = " · ".join(f'{esc(s["name"])} {dday_total(s["id"])}개' for s in scopes)
    return f"""<div class="dday" data-dday>
  <div class="dday-head">
    <span class="dday-k"><svg aria-hidden="true"><use href="#i-check"/></svg>여행 준비 D-Day</span>
    <div class="dday-switch" role="group" aria-label="국내·해외 여행">{switch}</div>
    <span class="dday-prog"><b data-dday-done>0</b>/<span data-dday-total>{dday_total('intl')}</span> 체크</span>
  </div>
  <div class="dday-bar" aria-hidden="true"><i data-dday-bar></i></div>
  <ol class="dday-steps">{steps_html}</ol>
  <p class="dday-note">{esc(TIMELINE.get('note', ''))} <b>{scope_note}</b></p>
  <script type="application/json" data-dday-meta>{dday_meta_json()}</script>
</div>"""


def dday_strip_html() -> str:
    """홈 #checklist 상단의 4단계 요약(진행률은 스크립트가 채웁니다)."""
    steps = dday_steps()
    cells = "".join(
        f'<div class="dds"><b>{esc(s["d"])}</b><span>{esc(s.get("short") or s["title"])}</span>'
        f'<em data-dstep-strip="{esc(s["id"])}">0/{sum(1 for it in s["items"] if dday_visible(it, "intl"))}</em></div>'
        for s in steps
    )
    return f"""<div class="ddstrip" data-ddstrip>
  <div class="ddstrip-h"><b><svg aria-hidden="true"><use href="#i-check"/></svg>여행 갈 때 D-Day 순서</b>
    <span data-ddstrip-prog>0/{dday_total('intl')} 체크</span>
    <a href="checklist.html">4단계 순서대로 정리 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a></div>
  <div class="ddstrip-steps">{cells}</div>
  <script type="application/json" data-dday-meta>{dday_meta_json()}</script>
</div>"""


# ----------------------------------------------------------------------
# v43 — 내 여행 D-Day 위젯(홈·/checklist 공통)
# ----------------------------------------------------------------------
def trip_widget_payload(hubs: list, guides: list, ess_by_id: dict) -> dict:
    """도시 13곳의 필수 가이드 2편·미예약 필수품과 단계별 할 일을 JS 에 넘긴다.

    값은 data/city_hubs.json·guides.json·essentials.json/timeline.json 에서만 만든다.
    """
    by_slug = {g["slug"]: g for g in guides}
    guide_pick = {
        "osaka": ["airport-arrival-city-transfer-guide", "osaka-kyoto-3n4d"],
        "tokyo": ["airport-arrival-city-transfer-guide", "tokyo-subway-ticket"],
        "fukuoka": ["airport-arrival-city-transfer-guide", "fukuoka-yufuin"],
        "danang": ["airport-arrival-city-transfer-guide", "danang-food-route"],
        "bangkok": ["airport-arrival-city-transfer-guide", "bangkok-pattaya-3n5d-course-budget"],
        "taipei": ["airport-arrival-city-transfer-guide", "taipei-food-route"],
        "nhatrang": ["nhatrang-3n4d-food-resort", "nhatrang-dalat-tour-vs-free"],
        "jeju": ["jeju-3n4d-course-budget", "jeju-aircarotel-3-packages"],
        "seoul": ["seoul-seongsu-bukchon-1d", "incheon-airport-smartpass-lounge"],
        "busan": ["busan-haeundae-gwangalli-2d", "busan-yacht"],
        "gangneung": ["gangwon-gangneung-winter-sea-2d", "gangwon-ski"],
        "yeosu": ["yeosu-night-sea-2d", "busan-haeundae-gwangalli-2d"],
        "gyeongju": ["gyeongju-hwangridangil-2d", "busan-haeundae-gwangalli-2d"],
        # v55: 해외 9개 도시 허브
        "okinawa": ["okinawa-3n4d-course", "japan-rental-car-etc-guide"],
        "guam": ["airport-arrival-city-transfer-guide", "guam-4n5d-course"],
        "saipan": ["guam-vs-saipan-comparison", "travel-insurance-guide"],
        "singapore": ["airport-arrival-city-transfer-guide", "singapore-3n4d-course-budget"],
        "hongkong": ["hongkong-macau-3n4d-course", "airport-arrival-city-transfer-guide"],
        "macau": ["hongkong-macau-3n4d-course", "currency-payment-fees"],
        "paris": ["paris-london-5n7d", "europe-shopping-tax-refund"],
        "london": ["paris-london-5n7d", "entry-immigration-guide"],
        "rome": ["italy-rome-florence-venice", "europe-shopping-tax-refund"],
        "barcelona": ["spain-barcelona-madrid", "europe-pickpocket-tax-refund-guide"],
        # v59: 치앙마이·발리·상하이 허브
        "chiangmai": ["chiang-mai-3n4d-course", "thailand-souvenir-list"],
        "bali": ["bali-ubud-seminyak-3n4d-course", "entry-immigration-guide"],
        "shanghai": ["shanghai-2n3d-3n4d-course", "currency-payment-fees"],
        # v65: 삿포로·나고야·푸꾸옥·세부·뉴욕·시드니 허브
        "sapporo": ["airport-arrival-city-transfer-guide", "sapporo-hokkaido-3n4d-winter"],
        "nagoya": ["nagoya-3n4d-course-budget", "japan-ic-card"],
        "phuquoc": ["phu-quoc-3n4d-4n5d-course", "vietnam-4cities-comparison-guide"],
        "cebu": ["cebu-3n4d-course", "cebu-bohol-ferry-transfer-guide"],
        "newyork": ["new-york-4n5d-course-budget", "us-esta-application-guide"],
        "sydney": ["sydney-4n5d-course", "oceania-eta-nzeta"],
        # v96: v94·v95에서 생긴 교토·스위스·암스테르담 허브
        "kyoto": ["kyoto-2n3d-course-budget", "kyoto-kiyomizudera-fushimi-inari-course-guide"],
        "switzerland": ["switzerland-jungfrau-zermatt-pass", "swiss-travel-pass-vs-half-fare-guide"],
        "amsterdam": ["amsterdam-canal-cruise-anne-frank-vangogh-guide", "europe-shopping-tax-refund"],
    }
    country_ess = {"jp": "jp-esim-usimsa-3d", "vn": "vn-esim-usimsa-3d",
                   "th": "th-esim-usimsa-3d", "tw": "tw-esim-usimsa-3d",
                   "us": "gu-esim-trip-101949204", "sg": "sg-esim-trip-46011732",
                   "id": "id-esim-trip-46278708"}
    short = {"osaka": "오사카", "tokyo": "도쿄", "fukuoka": "후쿠오카", "danang": "다낭",
             "bangkok": "방콕", "taipei": "타이베이", "nhatrang": "나트랑", "jeju": "제주",
             "seoul": "서울", "busan": "부산", "gangneung": "강릉", "yeosu": "여수", "gyeongju": "경주",
             "guam": "괌", "saipan": "사이판", "singapore": "싱가포르", "hongkong": "홍콩", "macau": "마카오",
             "okinawa": "오키나와",
             "paris": "파리", "london": "런던", "rome": "로마", "barcelona": "바르셀로나",
             "chiangmai": "치앙마이", "bali": "발리", "shanghai": "상하이",
             "sapporo": "삿포로", "nagoya": "나고야", "phuquoc": "푸꾸옥", "cebu": "세부",
             "newyork": "뉴욕", "sydney": "시드니",
             "kyoto": "교토", "switzerland": "스위스", "amsterdam": "암스테르담"}
    cities = []
    for h in hubs:
        slug = h["slug"]
        picks = []
        for gs in guide_pick.get(slug, []):
            g = by_slug.get(gs)
            if g:
                picks.append({"t": g["navTitle"], "u": f"guides/{gs}.html", "m": f'{g["category"]} · {g["read"]}분'})
        ess = None
        eid = country_ess.get(h.get("country"))
        if eid and eid in ess_by_id:
            e = ess_by_id[eid]
            ess = {"k": "미예약 필수품", "t": e["categoryLabel"].split("(")[0],
                   "p": f'{e["price"]:,}원 · {e["store"]}', "u": e.get("url") or e["naverMe"]}
        else:
            ess = {"k": "미예약 숙소", "t": "숙소 아직 안 잡았다면", "p": "평점·1박 최저가 비교", "u": "stays.html"}
        cities.append({"s": slug, "n": h["name"], "short": short.get(slug, h["name"]),
                       "hub": f"{slug}.html", "g": picks, "e": ess})

    stages = [
        {"d": "D-14", "t": "투어·eSIM", "items": [
            {"t": "투어·입장권 예약", "h": "취소 규정·최소 인원 확인", "u": "index.html#regions"},
            {"t": "eSIM·유심 구매", "h": "출국 전 설치·개통", "u": "index.html#essentials"},
            {"t": "교통패스 본전 계산", "h": "하루 몇 번 타면 남는지", "u": "passes.html"}]},
        {"d": "D-7", "t": "서류·보험", "items": [
            {"t": "여권 만료일 확인", "h": "6개월 이상 남기기", "u": "guides/passport-application-guide.html"},
            {"t": "비자·입국서류 확인", "h": "국가별 수수료·시기", "u": "guides/entry-immigration-guide.html"},
            {"t": "여행자보험 가입", "h": "휴대품·지연·의료비", "u": "index.html#travelins"}]},
        {"d": "D-3", "t": "짐·환전", "items": [
            {"t": "기내·위탁 수하물", "h": "항공사별 무게·개수", "u": "baggage.html"},
            {"t": "보조배터리 2개 이하", "h": "기내 휴대만", "u": "guides/packing-powerbank-liquid.html"},
            {"t": "환전·트래블카드", "h": "수수료·환율 비교", "u": "exchange.html"}]},
        {"d": "D-1", "t": "체크인·서류", "items": [
            {"t": "온라인 체크인·좌석", "h": "출발 24~48시간 전", "u": "guides/airport-checkin-customs-guide.html"},
            {"t": "입국 QR·예약서 저장", "h": "오프라인으로도 열리게", "u": "checklist.html"},
            {"t": "공항 도착 시간", "h": "국제선 2시간 전", "u": "guides/airport-arrival-city-transfer-guide.html"}]},
        {"d": "현지", "t": "도착 후", "items": [
            {"t": "데이터 회선 확인", "h": "eSIM·로밍 1분 점검", "u": "guides/overseas-roaming-esim-install-troubleshooting.html"},
            {"t": "공항→숙소 이동", "h": "막차·요금 다시 확인", "u": "guides/airport-arrival-city-transfer-guide.html"},
            {"t": "첫 끼니·첫 일정", "h": "도시 페이지에서 고르기", "u": "cities/index.html"}]},
    ]
    return {"cities": cities, "stages": stages}


def trip_widget_html(hubs: list, guides: list, ess_by_id: dict) -> str:
    """홈(#planner 위)·/checklist 상단의 D-Day 위젯. 값이 없으면 JS 가 입력 바만 보여 준다.

    v76: 도시별 단계별 할 일 JSON(약 18KB)은 첫 화면을 막지 않도록 정적 파일로 빼고
    <script id> 자리만 남긴다(tp-v43.js 의 tripData() 가 필요할 때 fetch 해서 채운다).
    """
    payload = json.dumps(trip_widget_payload(hubs, guides, ess_by_id), ensure_ascii=False,
                         separators=(",", ":")).replace("</", "<\\/")
    LAZY["home-trip.json"] = payload
    opts = "".join(f'<option value="{esc(c["s"])}">{esc(c["short"])}</option>' for c in trip_widget_payload(hubs, guides, ess_by_id)["cities"])
    return f"""<section class="tp-trip" id="tpTrip" aria-label="내 여행 D-Day">
  <div class="wrap">
    <div class="tp-trip-card" data-tp-trip>
      <span class="tp-trip-kicker">MY TRIP · 다시 오면 여기서 이어집니다</span>
      <form class="tp-trip-form" data-tp-trip-form>
        <b>내 여행 D-Day</b>
        <p>도시와 출발일만 넣으면 D-14부터 현지 도착까지 할 일과 그 도시 가이드 2편을 이 자리에 보여드립니다. 저장은 이 브라우저에만 됩니다.</p>
        <div class="tp-trip-ctl">
          <select data-tp-trip-city aria-label="여행 도시">{opts}</select>
          <input type="date" data-tp-trip-date aria-label="출발일" />
          <button class="tp-trip-save" type="submit">D-Day 저장</button>
        </div>
      </form>
      <div class="tp-trip-saved" data-tp-trip-saved hidden></div>
    </div>
    {lazy_json_script("tpTripData", "data/home-trip.json")}
  </div>
</section>"""


def render_checklist(check: dict, ess_by_id: dict, tripcom: dict) -> str:
    """나라를 고르면 입국서류·기내반입·준비물 체크가 바뀌는 인터랙티브 섹션.

    체크 상태는 브라우저 localStorage 에 저장하고, 서버는 나라별 패널을 모두 그려 둔 뒤
    JS 가 보이는 패널만 바꾼다. 스크립트가 꺼져 있어도 첫 나라 내용은 읽을 수 있다.
    """
    tc_by_city = {h.get("cityId"): h for h in tripcom["hotels"] if h.get("cityId")}
    tc_act = {}
    for key in ("tickets", "transfers", "cars", "esims", "rails"):
        for it in tripcom.get(key) or []:
            tc_act[it["id"]] = it
    pb = check["powerbank"]
    liquid = check["liquid"]
    tabs, panels = [], []
    for i, c in enumerate(check["countries"]):
        on = i == 0
        tabs.append(
            f'<button class="cl-tab{" on" if on else ""}" type="button" role="tab" id="cltab-{c["id"]}"'
            f' aria-controls="clpanel-{c["id"]}" aria-selected="{"true" if on else "false"}" data-cl-tab="{c["id"]}">'
            f'{flag_svg(c["flag"], 16, 11.2)}<b>{esc(c["name"])}</b><span>{esc(c["badge"])}</span></button>'
        )

        docs = []
        for d in c["docs"]:
            must = '<em class="cl-must">필수</em>' if d.get("must") else '<em class="cl-opt">선택</em>'
            fee = ""
            if d.get("fee") and d["fee"] not in ("—", "-", ""):
                fee = f'<span class="cl-doc-fee">{esc(d["fee"])}</span>'
            link = (f'<a class="cl-doc-go" href="{esc(d["url"])}" target="_blank" rel="noopener">공식 사이트</a>'
                    if d.get("url") else "")
            docs.append(
                f'<li><div class="cl-doc-h"><b>{esc(d["name"])}</b>{must}{fee}</div>'
                f'<p>{esc(d["note"])}</p>'
                f'<div class="cl-doc-m"><span>{esc(d["when"])}</span>{link}</div></li>'
            )

        items = []
        for it in c["checklist"]:
            hint = f'<i>{esc(it["hint"])}</i>' if it.get("hint") else ""
            items.append(
                f'<li><label class="cl-item"><input type="checkbox" data-cl-id="{c["id"]}:{esc(it["id"])}" />'
                f'<span class="cl-box" aria-hidden="true"></span>'
                f'<span class="cl-txt"><b>{esc(it["label"])}</b>{hint}</span></label></li>'
            )

        links = []
        for eid in c.get("links", []):
            e = ess_by_id.get(eid)
            if not e:
                continue
            links.append(
                f'<a class="cl-link" href="{esc(ess_url(e))}" target="_blank" rel="noopener sponsored">'
                f'<span class="cl-link-k">{esc(e.get("categoryLabel") or e["category"])}</span>'
                f'<b>{esc(e["name"])}</b><span class="cl-link-p">{won(e["price"])}원</span></a>'
            )
        tc_city = c.get("tcCity") or ""
        if tc_city and tc_city in tc_by_city:
            h = tc_by_city[tc_city]
            links.append(
                f'<a class="cl-link cl-link--tc" href="#tripcom" data-tc-city="{esc(tc_city)}">'
                f'<span class="cl-link-k">숙소·항공</span><b>{esc(h["city"])} 숙소 최저가(트립닷컴)</b>'
                f'<span class="cl-link-p">{esc(h["sub"])}</span></a>'
            )
        # v15: 나라별 eSIM·공항철도 실링크 (발급된 링크가 있는 나라만)
        for pid in DEPART_LINKS.get(c["id"], []):
            it = tc_act.get(pid)
            if not it:
                continue
            links.append(
                f'<a class="cl-link cl-link--tc" href="{esc(it["url"])}" target="_blank" rel="noopener sponsored">'
                f'<span class="cl-link-k">{esc(it["label"])}</span><b>{esc(it["title"])}</b>'
                f'<span class="cl-link-p">{esc(it.get("highlight") or "")}</span></a>'
            )

        notes = "".join(f"<li>{esc(n)}</li>" for n in c.get("notes", []))
        body = f"""
      <div class="cl-grid">
        <div class="cl-col">
          <div class="cl-block">
            <div class="cl-h"><h3>입국서류·수수료</h3><span class="cl-fee">{esc(c['feeTotal'])}</span></div>
            <p class="cl-sum">{esc(c['summary'])}</p>
            <ul class="cl-docs">{''.join(docs)}</ul>
          </div>
        </div>
        <div class="cl-col">
          <div class="cl-block">
            <div class="cl-h"><h3>출발 전 체크</h3><span class="cl-prog"><b data-cl-count>0</b>/{len(c['checklist'])}</span></div>
            <div class="cl-bar" aria-hidden="true"><i data-cl-bar></i></div>
            <ul class="cl-items">{''.join(items)}</ul>
            <button class="cl-reset" type="button" data-cl-reset="{c['id']}">이 나라 체크 초기화</button>
          </div>
        </div>
      </div>
      <div class="cl-grid cl-grid--2">
        <details class="cl-block cl-fold" data-mfold open>
          <summary class="cl-h"><h3>기내반입 규정</h3><span class="cl-tag">2026.4.20 기준</span></summary>
          <dl class="cl-facts">
            <div><dt>보조배터리</dt><dd>{esc(pb['rule'])}</dd></div>
            <div><dt>액체류</dt><dd>{esc(liquid['rule'])}</dd></div>
            <div><dt>전원·플러그</dt><dd>{esc(c['plug'])}</dd></div>
            <div><dt>현금</dt><dd>{esc(c['cash'])}</dd></div>
          </dl>
          <ul class="cl-notes">{notes}</ul>
        </details>
        <div class="cl-block">
          <div class="cl-h"><h3>이 나라 준비물 바로 사기</h3><span class="cl-tag">제휴</span></div>
          <div class="cl-links">{''.join(links)}</div>
        </div>
      </div>"""
        # v75: 첫 나라 외의 탭패널 본문은 조각으로 뺀다(체크 입력은 tp-frag 가 채운 뒤 다시 동기화)
        if not on:
            body = frag(f"cl-{c['id']}", "checklist.json", body, "idle")
        panels.append(
            f'<div class="cl-panel" id="clpanel-{c["id"]}" role="tabpanel" aria-labelledby="cltab-{c["id"]}"'
            f' data-cl-panel="{c["id"]}"{" hidden" if not on else ""}>{body}</div>'
        )

    examples = "".join(
        f'<tr><td>{ex["mah"]:,}mAh</td><td class="num">{ex["wh"]}</td><td>{"기내 2개까지" if ex["mah"] <= 27000 else "항공사 승인"}</td></tr>'
        for ex in pb["examples"]
    )
    src = " · ".join(pb["sources"][:3])
    return f"""<div class="cl-tabs" role="tablist" aria-label="나라 선택">{''.join(tabs)}</div>
    {''.join(panels)}
    <details class="cl-calc-box" data-mfold open>
    <summary class="cl-calc-sum">보조배터리 mAh → Wh 계산기 <span>기내 반입 기준</span></summary>
    <div class="cl-calc">
      <div class="cl-calc-in">
        <h3>보조배터리 mAh → Wh 계산기</h3>
        <p>항공사가 보는 기준은 mAh가 아니라 Wh(와트시)입니다. 보조배터리 셀 전압 3.7V로 환산합니다.</p>
        <label class="cl-input"><span>표시 용량(mAh)</span>
          <input id="clMah" type="number" inputmode="numeric" min="0" step="1000" placeholder="20000" aria-label="보조배터리 용량 mAh" />
        </label>
        <div class="cl-verdict" id="clVerdict" aria-live="polite">용량을 넣으면 기내 반입 가능 여부가 바로 나옵니다.</div>
        <p class="cl-calc-note">충전·사용은 기내에서 금지이고, 위탁 수하물에는 어떤 용량도 넣을 수 없습니다. 단자 테이프·개별 지퍼백으로 단락을 막으세요.</p>
      </div>
      <div class="cl-calc-out">
        <h4>용량별 기준</h4>
        <table class="cl-table"><thead><tr><th scope="col">표시 용량</th><th scope="col" class="num">환산</th><th scope="col">기내 반입</th></tr></thead>
        <tbody>{examples}</tbody></table>
        <p class="cl-src">기준: {esc(src)}. 160Wh 초과는 반입 불가입니다.</p>
      </div>
    </div>
    </details>
    <p class="cl-note">수수료·규정은 {esc(check['updated'])} 확인 기준입니다. 정부 요금은 예고 없이 바뀌므로 결제·출국 직전에 각 공식 사이트에서 다시 확인하세요. 체크 상태는 이 브라우저에만 저장되며 서버로 보내지 않습니다.</p>"""



def _dk_col(c: dict, best: bool = False) -> str:
    rows = "".join(
        f'<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in c.get("rows", [])
    )
    return (
        f'<div class="dk-col{" is-best" if best else ""}">'
        f'<div class="dk-name">{esc(c["name"])}</div>'
        f'<div class="dk-issuer">{esc(c.get("issuer") or c.get("kind", ""))}</div>'
        f'<div class="dk-big">{esc(c["big"])}<small>{esc(c.get("bigSub", ""))}</small></div>'
        f'<dl class="dk-rows">{rows}</dl>'
        f'<span class="dk-pick">{esc(c["pick"])}</span>'
        f'<a class="dk-go" href="{esc(c["url"])}" target="_blank" rel="noopener">공식 안내 '
        f'<svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>'
        f'</div>'
    )


def render_depart_kit(check: dict) -> str:
    """출국 체크리스트 아래에 붙는 환전 카드·여행자보험 비교 카드.

    제휴 링크가 아니라 카드사·보험사 공식 안내로 보낸다(수수료를 받지 않는 정보 섹션).
    """
    money = check["money"]
    ins = check["insurance"]
    mcards = "".join(_dk_col(c) for c in money["cards"])
    icards = "".join(_dk_col(c) for c in ins["items"])
    checks = "".join(
        f'<li><b>{esc(t)}</b><span>{esc(d)}</span></li>' for t, d in ins["checks"]
    )
    return f"""<div class="dk" data-mf="1" data-mf-label="해외여행자보험 3곳 비교 보기" data-mf-exact>
  <section class="dk-card" id="fxcards" aria-labelledby="fxcards-t">
    <div class="dk-head">
      <div><h3 id="fxcards-t">💳 해외결제·환전 카드 3종 비교</h3><p>{esc(money["intro"])}</p></div>
      <span class="dk-tag">{esc(money["updated"])} 확인</span>
    </div>
    <p class="dk-verdict">{money["verdict"]}</p>
    <div class="dk-grid">{mcards}</div>
    <p class="cl-note">{esc(money["caution"])}</p>
    <p class="dk-src">출처: {esc(" · ".join(money["sources"]))}</p>
  </section>
  <section class="dk-card" id="travelins" aria-labelledby="travelins-t">
    <div class="dk-head">
      <div><h3 id="travelins-t">🛡️ 해외여행자보험 3곳 비교</h3><p>{esc(ins["intro"])}</p></div>
      <span class="dk-tag">{esc(ins["updated"])} 확인</span>
    </div>
    <p class="dk-verdict">{ins["verdict"]}</p>
    <div class="dk-grid">{icards}</div>
    <ul class="dk-checks">{checks}</ul>
    <p class="cl-note">{esc(ins["caution"])}</p>
    <p class="dk-src">출처: {esc(" · ".join(ins["sources"]))}</p>
  </section>
</div>"""


# ---------------------------------------------------------------- 트립닷컴 제휴
def tc_act_card(a: dict, cta: str = "") -> str:
    """입장권·공항픽업·렌터카 카드. 숙소 카드(.tc-card)와 달리 필터 JS 가 건드리지 않도록 별도 클래스를 쓴다."""
    if not cta:
        cta = "입장권 보기" if a.get("category") == "ticket" else ("렌터카 보기" if a.get("category") == "car" else "픽업 예약")
    return (
        f'<a class="tc-act" href="{esc(a["url"])}" target="_blank" rel="noopener sponsored">'
        f'<span class="tc-act-top"><span class="tc-act-k">{esc(a.get("label", ""))}</span>'
        f'<span class="tc-act-city">{esc(a["city"])}{flag_svg(a.get("flag", ""), 13, 9.1)}</span></span>'
        f'<b class="tc-act-t">{esc(a["title"])}</b>'
        f'<span class="tc-act-h">{esc(a.get("highlight", ""))}</span>'
        f'<span class="tc-go">{esc(cta)} <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></span>'
        f'</a>'
    )


def resort_card(r: dict) -> str:
    """v19: 휴양지·단거리 도시 카드 — 입장권과 공항픽업 두 링크를 한 카드에 둔다."""
    t, f = r["ticket"], r["transfer"]
    code = (r.get("airport") or "").split()[0]
    return (
        f'<div class="rs-card">'
        f'<span class="rs-head"><span class="rs-city">{esc(r["city"])}{flag_svg(r.get("flag", ""), 14, 9.8)}</span>'
        f'<span class="rs-air" title="{esc(r["airport"])}">{esc(code)}</span></span>'
        f'<span class="rs-h">{esc(t["highlight"])}</span>'
        f'<span class="rs-links">'
        f'<a class="rs-link" href="{esc(t["url"])}" target="_blank" rel="noopener sponsored">입장권·액티비티 보기'
        f' <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>'
        f'<a class="rs-link" href="{esc(f["url"])}" target="_blank" rel="noopener sponsored">공항픽업 예약'
        f' <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>'
        f'</span></div>'
    )


def render_resorts(tc: dict) -> str:
    """v19: 인기 휴양지·단거리 8곳 — 도시 허브 없이도 입장권·공항픽업으로 바로 전환."""
    rs = tc.get("resorts") or []
    if not rs:
        return ""
    names = " · ".join(r["city"] for r in rs)
    cards = "".join(resort_card(r) for r in rs)
    return ('<div class="tc-group tc-group--act tc-group--resort" id="tcResorts">\n'
            '      <div class="ess-ghead"><h3>🏝️ 인기 휴양지·단거리 8곳 입장권·공항픽업</h3><span class="n">' + str(len(rs)) +
            '</span><span class="line" aria-hidden="true"></span><span class="ess-gnote">' + esc(names) + '</span></div>\n'
            '      <div class="rs-grid">' + cards + '</div>\n'
            '      <p class="ess-cp-note">휴양지 입장권·공항픽업 링크는 트립닷컴 파트너스 제휴 링크입니다. 방문일과 도착 공항·목적지를 넣어야 실제 요금이 나오고, 예약·결제는 트립닷컴에서 그대로 이루어집니다. 트립픽은 가격에 아무것도 더하지 않습니다.</p>\n'
            '    </div>')


def render_klook(kl: dict) -> str:
    """v19: 클룩(Klook) 도시 링크 3종 — 트립닷컴 단건 딥링크가 안 되는 입장권을 보완."""
    links = (kl or {}).get("links") or []
    if not links:
        return ""
    order = " · ".join(dict.fromkeys(k["city"] for k in links))
    cards = "".join(tc_act_card(k, "클룩에서 보기") for k in links)
    return ('<div class="tc-group tc-group--act" id="tcKlook">\n'
            '      <div class="ess-ghead"><h3>🌏 클룩에서도 비교</h3><span class="n">' + str(len(links)) +
            '</span><span class="line" aria-hidden="true"></span><span class="ess-gnote">' + esc(order) +
            ' · 도시 페이지 3곳 + 액티비티 단건 4종</span></div>\n'
            '      <div class="tc-acts">' + cards + '</div>\n'
            '      <p class="ess-cp-note">' + esc(kl["disclosure"]) + '</p>\n'
            '    </div>')


def render_tripcom(tc: dict, klook: dict | None = None) -> str:
    """트립닷컴 파트너스 전용 숙소·항공 큐레이션.

    네이버·쿠팡 링크와 섞지 않고 이 섹션 안에서만 노출한다.
    숙소 카드는 data-tags·data-city 를 달아 필터 탭과 지역 섹션의 딥링크가 같은 카드를 가리키게 한다.
    v79: 입장권·공항픽업·eSIM·공항철도 카드 더미(179장, 합계 60KB)는 첫 화면 파싱에서 빼고
    data/frags/tripcom.json 으로 옮긴다. 자리(div.lz)는 tp-frag.js 가 이 섹션이 화면 1,200px
    앞에 오면 채우므로, 스크롤로 내려가는 사용자에게는 빈 곳이 보이지 않는다.
    """
    flights = "".join(
        f'<a class="tc-flight" href="{esc(f["url"])}" target="_blank" rel="noopener sponsored">'
        f'<span class="tc-fr">{esc(f["route"])}</span>'
        f'<span class="tc-fs">{esc(f["sub"])}</span>'
        f'<span class="tc-go">항공권 검색 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></span>'
        f'</a>'
        for f in tc["flights"]
    )
    hotels = "".join(
        f'<a class="tc-card" href="{esc(h["url"])}" target="_blank" rel="noopener sponsored"'
        f' data-city="{esc(h.get("cityId", ""))}" data-tags="{esc(" ".join(h.get("tags", [])))}">'
        f'<span class="tc-city">{esc(h["city"])}{flag_svg(h["flag"], 14, 9.8)}</span>'
        f'<span class="tc-sub">{esc(h["sub"])}</span>'
        f'<span class="tc-note">{esc(h["note"])}</span>'
        f'<span class="tc-go">숙소 최저가 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></span>'
        f'</a>'
        for h in tc["hotels"]
    )
    filters = tc.get("filters") or [
        ("all", "전체"),
        ("value", "가성비 숙소"),
        ("family", "가족·리조트"),
        ("airport", "공항 이동 편한 곳"),
        ("flight", "항공권"),
    ]
    tabs = "".join(
        f'<button class="tc-tab{" on" if i == 0 else ""}" type="button" data-tc-filter="{esc(f["id"] if isinstance(f, dict) else f[0])}"'
        f' aria-pressed="{"true" if i == 0 else "false"}">'
        f'{esc(f["label"] if isinstance(f, dict) else f[1])}</button>'
        for i, f in enumerate(filters)
    )
    src = tc["source"]
    tickets = tc.get("tickets") or []
    transfers = tc.get("transfers") or []
    cars = tc.get("cars") or []
    esims = tc.get("esims") or []
    rails = tc.get("rails") or []
    acts = tc.get("activitySource") or {}
    ticket_cards = "".join(tc_act_card(a) for a in tickets)
    pickup_cards = "".join(tc_act_card(a) for a in transfers + cars)
    esim_cards = "".join(tc_act_card(a, "유심·eSIM 보기") for a in esims)
    rail_cards = "".join(tc_act_card(a, "기차표 보기") for a in rails)
    ticket_order = " · ".join(a["city"] for a in tickets)
    resort_html = render_resorts(tc)
    klook_html = render_klook(klook) if klook else ""
    resort_n = len(tc.get("resorts") or [])
    klook_n = len((klook or {}).get("links") or [])
    transfer_order = " · ".join(dict.fromkeys(a["city"] for a in transfers))
    return f"""<div class="tc-filter">
      <div class="tc-tabs" role="group" aria-label="트립닷컴 숙소·항공 필터">{tabs}<a class="tc-tab tc-tab--jump" href="#tcTickets">입장권·액티비티 <span>{len(tickets)}</span></a><a class="tc-tab tc-tab--jump" href="#tcResorts">휴양지 8곳 <span>{resort_n}</span></a><a class="tc-tab tc-tab--jump" href="#tcTransfers">공항픽업·렌터카 <span>{len(transfers) + len(cars)}</span></a><a class="tc-tab tc-tab--jump" href="#tcEsim">eSIM·유심 <span>{len(esims)}</span></a><a class="tc-tab tc-tab--jump" href="#tcRail">공항철도 <span>{len(rails)}</span></a></div>
      <p class="tc-filter-note" id="tcFilterNote">숙소 {len(tc["hotels"])}곳·항공 {len(tc["flights"])}개 노선에 입장권 {len(tickets)}개 도시·공항픽업 {len(transfers)}개 공항·렌터카 {len(cars)}곳, eSIM·유심 {len(esims)}개 도시·공항철도 {len(rails)}개 노선, 휴양지 {resort_n}곳 입장권·공항픽업과 클룩 링크 {klook_n}개를 더했습니다. 지역 섹션의 ‘이 도시 숙소’ 버튼을 누르면 그 도시 카드로 바로 내려갑니다.</p>
    </div>
    <div class="tc-group" data-tc-group="flight">
      <div class="ess-ghead"><h3>✈️ 항공권 검색</h3><span class="n">{len(tc["flights"])}</span><span class="line" aria-hidden="true"></span><span class="ess-gnote">편도 기준 · 실시간 최저가</span></div>
      <div class="tc-flights">{flights}</div>
    </div>
    <div class="tc-group" data-tc-group="hotel">
      <div class="ess-ghead"><h3>🏨 도시별 숙소</h3><span class="n">{len(tc["hotels"])}</span><span class="line" aria-hidden="true"></span><span class="ess-gnote">체크인 날짜를 넣으면 그날 최저가로 열립니다</span></div>
      <div class="tc-grid">{hotels}</div>
      <p class="tc-empty" id="tcEmpty" hidden>이 분류에 해당하는 숙소가 아직 없습니다. ‘전체’로 돌아가면 도시 {len(tc["hotels"])}곳을 모두 볼 수 있습니다.</p>
      <p class="ess-cp-note">{esc(tc["disclosure"])} 링크는 {esc(src["checked"])} 트립닷컴 파트너스에서 발급했고, 요율은 호텔 5~7%·국제선 항공 0.5~0.8%(예약 건수에 따라)입니다.</p>
    </div>
    <div class="tc-group tc-group--act" data-tc-group="ticket" id="tcTickets">
      <div class="ess-ghead"><h3>🎟️ 입장권·액티비티</h3><span class="n">{len(tickets)}</span><span class="line" aria-hidden="true"></span><span class="ess-gnote">{esc(ticket_order)} · 한국어 페이지</span></div>
      {frag("tc-ticket-acts", "tripcom.json", f'<div class="tc-acts">{ticket_cards}</div>', "near")}
      <p class="ess-cp-note">파크·전망대·크루즈별 실제 판매 상품과 가격은 트립닷컴 페이지에서 날짜를 넣어야 확정됩니다. 예약·결제는 트립닷컴에서 그대로 이루어지고, 트립픽은 가격에 아무것도 더하지 않습니다.</p>
    </div>
    {resort_html}
    {klook_html}
    <div class="tc-group tc-group--act" data-tc-group="transport" id="tcTransfers">
      <div class="ess-ghead"><h3>🚗 공항픽업·렌터카</h3><span class="n">{len(transfers) + len(cars)}</span><span class="line" aria-hidden="true"></span><span class="ess-gnote">{esc(transfer_order)}{" · 렌터카 " + str(len(cars)) + "곳" if cars else ""}</span></div>
      {frag("tc-pickup-acts", "tripcom.json", f'<div class="tc-acts">{pickup_cards}</div>', "near")}
      <p class="ess-cp-note">공항픽업은 도착 공항과 시내 목적지를, 렌터카는 인수·반납 지점과 날짜를 넣어야 실제 요금이 나옵니다. 표시 요금은 트립닷컴 페이지 기준이고 차종·시간대에 따라 달라집니다. {esc(acts.get("rate", ""))}</p>
    </div>
    <div class="tc-group tc-group--act" data-tc-group="esim" id="tcEsim">
      <div class="ess-ghead"><h3>📶 eSIM·유심</h3><span class="n">{len(esims)}</span><span class="line" aria-hidden="true"></span><span class="ess-gnote">도착 전 설치 · 무료 취소 조건은 상품마다 다릅니다</span></div>
      {frag("tc-esim-acts", "tripcom.json", f'<div class="tc-acts">{esim_cards}</div>', "near")}
      <p class="ess-cp-note">eSIM은 기기가 eSIM을 지원해야 하고, 설치에 인터넷이 필요해 출발 6~12시간 전 설치가 안전합니다. 1일 500MB·1GB·2GB와 총량형이 같이 팔리므로, 테더링이 필요한 날이 있으면 무제한형을 고르세요.</p>
    </div>
    <div class="tc-group tc-group--act" data-tc-group="rail" id="tcRail">
      <div class="ess-ghead"><h3>🚄 공항철도·기차표</h3><span class="n">{len(rails)}</span><span class="line" aria-hidden="true"></span><span class="ess-gnote">나리타 스카이라이너 · 간사이공항 라피트</span></div>
      {frag("tc-rail-acts", "tripcom.json", f'<div class="tc-acts">{rail_cards}</div>', "near")}
      <p class="ess-cp-note">공항철도는 전자 바우처를 역 발매기·창구에서 실물 승차권으로 교환하는 방식입니다. 같은 구간을 현장에서 사는 값과 비교하려면 공항 이동 가이드를 함께 보세요.</p>
    </div>"""


# ---------------------------------------------------------------- v19 고단가 맞춤 패키지
PACKAGE_CITY = {"hongkong": "홍콩·마카오", "nhatrang": "나트랑·달랏", "bangkok": "방콕·파타야", "danang": "다낭·호이안", "fukuoka": "후쿠오카·규슈", "osaka": "오사카·교토"}


def render_packages(pkg: dict) -> str:
    """v19: 네이버 여행 커넥트 고단가 패키지 2종.

    tours.json 의 투어와 섞지 않는다 — 미팅·취소 조건 데이터가 없고 1인 60만~70만원대라
    비교 축이 다르기 때문. 카드 하단에 여행 커넥트 고지 문구를 그대로 둔다.
    """
    items = pkg.get("packages") or []
    if not items:
        return ""
    cards = []
    for p in items:
        off = round((p["price"] - p["sale"]) / p["price"] * 100) if p["price"] > p["sale"] else 0
        where = PACKAGE_CITY.get(p.get("city"), p.get("city", ""))
        price_html = f'<b>{won(p["sale"])}원</b>' + (f'<small>{won(p["price"])}원</small><em>{off}% 할인</em>' if off else '')
        cards.append(f'''<article class="pkg-card">
        <span class="pkg-top"><span class="pkg-tag">{esc(p.get("type") or "해외패키지")}</span><span class="pkg-dur">{esc(where)} · {esc(p.get("duration", ""))}</span></span>
        <b class="pkg-t">{esc(p["title"])}</b>
        <p class="pkg-p">{esc(p.get("pitch", ""))}</p>
        <span class="pkg-price">{price_html}</span>
        <a class="pkg-btn" href="{esc(p["url"])}" target="_blank" rel="noopener sponsored">네이버에서 상품 보기 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></a>
        <p class="pkg-note">{esc(p.get("displayNote") or p.get("note", ""))}</p>
      </article>''')
    return ("<div class=\"pkg-grid\" data-mf=\"3\" data-mf-label=\"패키지 4종 더 보기\" data-mf-exact>" + "".join(cards) + "</div>"
            + f'<p class="ess-cp-note">{esc(pkg["disclosure"])} {esc(pkg.get("note", ""))}</p>')


# ---------------------------------------------------------------- 예산 계산기
def style_score(t: dict, style: str) -> float:
    tags = t.get("tags") or []
    tagset = " ".join(tags)
    price = t["sale"]
    typ = t["type"]
    s = 0.0
    if style == "value":
        if typ == "에어텔":
            s += 34
        if "자유일정" in tagset:
            s += 16
        if "최저가" in tagset:
            s += 15
        if typ == "세미패키지":
            s += 8
        if typ == "국내패키지":
            s += 8
        if typ == "레저·액티비티":
            s -= 6
        if typ == "가이드투어":
            s -= 10
        if "골프" in tagset:
            s -= 18
        s -= price / 150_000
    elif style == "nosh":
        if is_noshop(t):
            s += 45
        if "노팁" in tags:
            s += 14
        if "노옵션" in tags:
            s += 10
        if "인솔자동행" in tags:
            s += 9
        if typ == "풀패키지":
            s += 10
        if typ in ("세미패키지", "에어텔"):
            s += 4
        if typ == "레저·액티비티":
            s -= 45
        if typ == "가이드투어":
            s -= 22
        if "골프" in tagset:
            s -= 20
        s += min(price / 300_000, 10)
        sh = shopping_count(t)
        if sh:
            s -= 25 * sh
    elif style == "family":
        if "효도" in tags:
            s += 40
        if "가족" in tags:
            s += 34
        if "온천" in tags:
            s += 12
        if "5성호텔" in tagset or "5성리조트" in tagset:
            s += 10
        if "조식포함" in tags:
            s += 8
        if "인솔자동행" in tags:
            s += 8
        if t["ticket"].startswith("입장료 포함"):
            s += 8
        if typ == "풀패키지":
            s += 12
        if typ == "세미패키지":
            s += 10
        if typ == "국내패키지":
            s += 8
        if typ in ("레저·액티비티", "가이드투어"):
            s -= 35
        if "골프" in tagset:
            s -= 25
        sh = shopping_count(t)
        if sh:
            s -= 6 * sh
    elif style == "active":
        if typ == "레저·액티비티":
            s += 50
        for k, w in (("요트", 10), ("스키", 10), ("스노우래프팅", 14), ("호핑투어", 10), ("골프", 8),
                     ("바나힐", 8), ("트래킹", 12), ("크루즈", 6), ("단독대여", 8), ("리프트", 10),
                     ("골드패스", 12), ("워터파크", 10), ("온천", 4), ("체험", 4)):
            if k in tagset or k in t["title"]:
                s += w
        if typ == "풀패키지":
            s += 4
        if "자유일정" in tags:
            s -= 8
    return s


ACTIVITY_KW = ("요트", "스키", "스노우래프팅", "호핑투어", "골프", "바나힐", "트래킹", "크루즈",
                "단독대여", "리프트", "골드패스", "워터파크")


def activity_key(t: dict) -> str:
    hay = " ".join(t.get("tags") or []) + " " + t["title"]
    for k in ACTIVITY_KW:
        if k in hay:
            return k
    return ""


def combo_note(pool: list, style: str) -> str:
    """지역에 그 스타일의 전용 상품이 아예 없을 때만 한 줄로 알린다."""
    if style == "nosh" and not any(is_noshop(t) for t in pool):
        return "이 지역엔 쇼핑 0회 상품이 없어, 쇼핑 횟수가 적고 가격대가 높은 상품 위주로 골랐습니다."
    if style == "family" and not any(("효도" in (t.get("tags") or []) or "가족" in (t.get("tags") or [])) for t in pool):
        return "가족·효도 전용 상품이 없어 5성 호텔·온천·조식 포함 상품 위주로 골랐습니다."
    if style == "active" and not any(t["type"] == "레저·액티비티" for t in pool):
        return "전용 액티비티 상품이 없어 트래킹·워터파크·온천처럼 몸을 쓰는 일정으로 골랐습니다."
    if style == "value" and not any(t["type"] == "에어텔" for t in pool):
        return "자유여행(에어텔) 상품이 없는 지역이라 가장 저렴한 패키지로 골랐습니다."
    return ""


TRANSIT = {"osaka": "osaka-nankai-rapit", "tokyo": "tokyo-skyliner"}
CITY_PASS = {"osaka": "osaka-amazing-pass", "tokyo": "tokyo-metro-pass"}
CITY_PICKUP = {"danang": "danang-airport-pickup"}
CITY_TICKET = {"danang": "danang-bana-hills"}
ESS_KIND = {"eSIM": "eSIM", "교통패스": "패스", "교통": "교통", "공항픽업": "픽업", "입장권": "입장권"}


def ess_kind(e: dict) -> str:
    return ESS_KIND.get(e["category"], e.get("categoryLabel") or e["category"])


def ess_ids_for(t: dict) -> list:
    out = []
    days = trip_days(t)
    if t["country"] == "jp":
        out.append("jp-esim-usimsa-3d" if days >= 3 else "jp-esim-usimsa-1d")
    elif t["country"] == "vn":
        out.append("vn-esim-usimsa-3d" if days >= 3 else "vn-esim-usimsa-1d")
    city = t["city"]
    inc = t.get("includes") or ""
    if days >= 2 and city in TRANSIT and "항공" in inc:
        out.append(TRANSIT[city])
    if city in CITY_PASS and days >= 2:
        out.append(CITY_PASS[city])
    if city in CITY_PICKUP and "픽업" not in inc and "전용차량" not in inc:
        out.append(CITY_PICKUP[city])
    if city in CITY_TICKET and "바나힐" not in (t["title"] + inc):
        out.append(CITY_TICKET[city])
    return out[:3]


def build_plans(data: dict):
    plans, notes = {}, {}
    for region in PLANNER["regions"]:
        pool = [t for t in data["tours"] if t["country"] in region["countries"]]
        for style in PLANNER["styles"]:
            ordered = sorted(pool, key=lambda t: (-style_score(t, style["id"]), t["sale"]))
            chosen = []
            used_kw = set()
            # 1차: 같은 도시·같은 유형(액티비티는 같은 활동 키워드)은 한 번만
            for t in ordered:
                if t["type"] != "레저·액티비티" and any(
                        t["city"] == c["city"] and t["type"] == c["type"] for c in chosen):
                    continue
                kw = activity_key(t)
                if style["id"] == "active" and kw and kw in used_kw:
                    continue
                chosen.append(t)
                if kw:
                    used_kw.add(kw)
                if len(chosen) == 3:
                    break
            # 2차: 후보가 3개가 안 되면 조건을 풀어 빈자리를 채운다
            if len(chosen) < 3:
                for t in ordered:
                    if t in chosen:
                        continue
                    chosen.append(t)
                    if len(chosen) == 3:
                        break
            key = f"{region['id']}|{style['id']}"
            plans[key] = [{"t": t["id"], "e": ess_ids_for(t)} for t in chosen]
            notes[key] = combo_note(pool, style["id"])
    return plans, notes


def plan_lines(plan: dict, pax: int, tours_by_id: dict, ess_by_id: dict) -> list:
    t = tours_by_id[plan["t"]]
    ex = extra_rec(t)
    short = re.split(r"\s*\(", t["title"])[0]
    # 팀·척 단위로 파는 상품(요트 단독대여 등)은 인원수를 곱하지 않는다.
    per_team = is_team_item(t)
    team_label = t.get("priceUnitLabel") or "1팀 기준"
    lines = [{
        "k": "상품", "n": short, "u": t["url"], "unit": t["sale"],
        "qty": 1 if per_team else pax,
        "sub": f'{t["seller"]} · {t["type"]}' + (f' · {team_label}' if per_team else ""),
    }]
    if ex["krw"]:
        lines.append({"k": "현장", "n": "현장 필수 추가금", "u": None,
                      "unit": ex["krw"], "qty": pax, "sub": ex["basis"]})
    for eid in plan["e"]:
        e = ess_by_id[eid]
        per_vehicle = e["category"] == "공항픽업"
        lines.append({
            "k": ess_kind(e), "n": e["name"], "u": ess_url(e),
            "unit": e["price"], "qty": 1 if per_vehicle else pax,
            "sub": "1대 기준(차량)" if per_vehicle else "",
        })
    return lines


def plan_card_html(plan: dict, idx: int, pax: int, tours_by_id: dict, ess_by_id: dict,
                   courses_by_city: dict, active: bool = True) -> str:
    t = tours_by_id[plan["t"]]
    lines = plan_lines(plan, pax, tours_by_id, ess_by_id)
    total = sum(l["unit"] * l["qty"] for l in lines)
    badge = "ABC"[idx] if idx < 3 else str(idx + 1)

    rows = []
    for l in lines:
        name = esc(l["n"])
        if l["u"]:
            name = f'<a href="{esc(l["u"])}" target="_blank" rel="noopener sponsored">{name}</a>'
        qty = f'{won(l["unit"])}' + (f' × {l["qty"]}' if l["qty"] > 1 else "")
        rows.append(
            f'<li><span class="pl-k">{esc(l["k"])}</span>'
            f'<span class="pl-n"><span class="pl-t">{name}</span><em>{esc(l["sub"])}</em></span>'
            f'<span class="pl-q">{qty}</span><b>{won(l["unit"] * l["qty"])}원</b></li>'
        )

    ex = extra_rec(t)
    note_parts = []
    if ex["krw"]:
        note_parts.append(f'현장 추가금 근거: {ex["basis"]}')
    if ex["aside"]:
        note_parts.append(f'별도: {ex["aside"]}')
    if not plan["e"]:
        if t["country"] == "kr":
            note_parts.append("국내 상품은 eSIM·교통패스가 필요 없어 상품가만 계산했습니다")
        else:
            note_parts.append("이 지역은 eSIM·패스 링크가 없어 상품가만 계산했습니다")
    note = " · ".join(note_parts)

    fl = '항공·숙소 포함' if flights_of(t) else '항공·숙소 별도'
    fl_cls = "on" if flights_of(t) else "off"
    course = courses_by_city.get(t["city"])
    course_link = (f'<a class="plan-course" href="#course-{course["id"]}">{esc(course["title"])} 코스 일정 보기 →</a>'
                   if course else "")
    cls = "plan on" if active else "plan"
    return f"""<div class="{cls}" data-plan="{idx}"{'' if active else ' hidden'}>
            <div class="plan-head">
              <span class="plan-badge">{badge}안</span>
              <h4><a href="{esc(t['url'])}" target="_blank" rel="noopener sponsored">{esc(t['title'])}</a></h4>
              <p class="plan-meta"><span class="flag-chip {fl_cls}">{fl}</span>{esc(t['seller'])} · {esc(t['type'])} · {esc(t['duration'])}</p>
              {course_link}
            </div>
            <ul class="plan-lines">{''.join(rows)}</ul>
            <div class="plan-total">
              <div><span>{pax}인 총액</span><b>{won(total)}원</b></div>
              <div><span>1인 환산</span><b>{won(round(total / pax))}원</b></div>
            </div>
            <p class="plan-note">{esc(note)}</p>
          </div>"""


def render_region_chips() -> str:
    out = []
    for i, r in enumerate(PLANNER["regions"]):
        sel = "true" if i == 1 else "false"
        out.append(f'<button type="button" class="pc-chip" data-region="{r["id"]}" aria-pressed="{sel}">'
                   f'{esc(r["label"])}<em>{esc(r["sub"])}</em></button>')
    return "\n            ".join(out)


def render_style_chips() -> str:
    out = []
    for i, st in enumerate(PLANNER["styles"]):
        sel = "true" if i == 0 else "false"
        out.append(f'<button type="button" class="pc-chip" data-style="{st["id"]}" aria-pressed="{sel}">'
                   f'{esc(st["label"])}<em>{esc(st["sub"])}</em></button>')
    return "\n            ".join(out)


def render_plan_tabs(region: str, style: str, pax: int, plans: dict, tours_by_id: dict, courses_by_city: dict) -> str:
    out = []
    for i, plan in enumerate(plans[f"{region}|{style}"]):
        t = tours_by_id[plan["t"]]
        lines = plan_lines(plan, pax, tours_by_id, ESS_BY_ID)
        total = sum(l["unit"] * l["qty"] for l in lines)
        sel = "true" if i == 0 else "false"
        out.append(f'<button type="button" class="pl-tab" data-plan-tab="{i}" aria-selected="{sel}">'
                   f'<span class="pt-b">{"ABC"[i]}안</span>'
                   f'<span class="pt-n">{esc(t["city_label"])} · {esc(t["type"])}</span>'
                   f'<b>{won(total)}원</b></button>')
    return "\n          ".join(out)


def render_planner_default(plans: dict, tours_by_id: dict, ess_by_id: dict, courses_by_city: dict,
                           region: str = "jp", style: str = "value", pax: int = 2) -> str:
    return "\n          ".join(
        plan_card_html(plan, i, pax, tours_by_id, ess_by_id, courses_by_city, active=(i == 0))
        for i, plan in enumerate(plans[f"{region}|{style}"])
    )


def tp_data_payload(data: dict, essentials: dict, courses: dict) -> dict:
    tours = {}
    for t in data["tours"]:
        ex = extra_rec(t)
        tours[t["id"]] = {
            "ti": t["title"], "se": t["seller"], "sa": t["sale"], "ex": ex["krw"],
            "ba": ex["basis"], "as": ex["aside"], "pt": 1 if ex["partial"] else 0,
            "de": depart_of(t), "fl": 1 if flights_of(t) else 0, "inc": t["includes"],
            "ca": t["cancelShort"], "ns": 1 if is_noshop(t) else 0,
            "sh": shopping_count(t), "u": t["url"], "ty": t["type"], "du": t["duration"],
            "ci": t["city_label"], "cid": t["city"], "co": t["country"], "im": t["img"], "id": t["id"],
            "ptm": 1 if is_team_item(t) else 0, "ptl": t.get("priceUnitLabel") or "1팀 기준",
        }
    ess = {}
    for e in essentials["products"]:
        ess[e["id"]] = {
            "n": e["name"], "p": e["price"], "c": ess_kind(e),
            "u": ess_url(e), "v": 1 if e["category"] == "공항픽업" else 0,
        }
    course = {c["city"]: {"id": c["id"], "title": c["title"]} for c in courses["courses"] if c.get("city")}
    return {"tours": tours, "ess": ess, "fx": PLANNER["fx"], "course": course}


def plans_payload(plans: dict, notes: dict) -> dict:
    return {"plans": plans, "notes": notes}


def frag(pid: str, file: str, inner: str, when: str = "idle") -> str:
    """v75: 초기 비노출 패널 본문을 정적 JSON 조각으로 빼고 자리만 남긴다.

    자리(div.lz)는 assets/tp-frag.js 가 받아서 outerHTML 로 갈아 끼운다. 갈아 끼운 요소는
    원래 클래스·id·hidden 속성을 그대로 가지므로 탭 스크립트(template.html)의 캐시된
    패널 목록도 그대로 맞는다. when: idle(로드 뒤 유휴 시간) · near(접힌 표: 펼치거나 가까워질 때)
    """
    FRAGS.setdefault(file, {})[pid] = inner
    return (f'<div class="lz" data-frag="{pid}" data-frag-file="{file}" '
            f'data-frag-when="{when}"></div>')


def lazy_json_script(eid: str, src: str, extra: str = "") -> str:
    """v50: 첫 화면을 막지 않도록 무거운 JSON 은 정적 파일로 빼고 필요할 때 fetch 한다.

    <script id> 자리는 그대로 두어 기존 스크립트·검증이 같은 id 로 찾을 수 있게 한다.
    """
    return f'<script type="application/json" id="{eid}" data-src="{src}"{extra}></script>'


def render_bundles_json() -> str:
    """v34 — data/bundles.json(도시별 제휴 묶음)을 JSON 스크립트로 심는다.

    v76: 24KB짜리 묶음 링크 표는 첫 화면 파싱에서 빼고 정적 파일로 둔다(<script id> 자리만 유지).
    tp-v35.js 가 화면에 묶음 자리가 가까워지거나 사용자가 누를 때 fetch 해서 채운다.
    """
    path = DATA / "bundles.json"
    if not path.exists():
        return ""
    raw = json.dumps(json.loads(path.read_text(encoding="utf-8")),
                     ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    LAZY["home-bundles.json"] = raw
    return lazy_json_script("tpBundles", "data/home-bundles.json")


def render_plans_json(plans: dict, notes: dict) -> str:
    raw = json.dumps({"plans": plans, "notes": notes}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/json" id="plansData">{raw}</script>'


# ---------------------------------------------------------------- FAQ
def faq_text(s: str, tokens: dict) -> str:
    for k, v in tokens.items():
        s = s.replace("{" + k + "}", str(v))
    return s


def render_faq(items: list, tokens: dict) -> str:
    blocks = []
    for i, it in enumerate(items):
        q = faq_text(it["q"], tokens)
        a = faq_text(it["a"], tokens)
        points = "".join(f"<li>{esc(faq_text(p, tokens))}</li>" for p in it.get("points") or [])
        open_attr = " open" if i == 0 else ""
        pts = f'<ul>{points}</ul>' if points else ""
        blocks.append(f"""<details class="fq"{open_attr}>
        <summary><span class="fq-q"><b>Q.</b> {esc(q)}</span><span class="fq-ic" aria-hidden="true"></span></summary>
        <div class="fq-a"><p>{esc(a)}</p>{pts}</div>
      </details>""")
    return "\n      ".join(blocks)


# ---------------------------------------------------------------- 렌더
def render_sections(data: dict) -> str:
    """도시 페이지가 있는 7개 도시만 먼저 펼치고, 나머지 도시는 한 번 접어 둔다.

    접은 안에도 상품 카드·비교표·제휴 링크가 그대로 있어(스크립트 없이도 크롤링됨)
    첫 화면 길이만 줄인다. 도시 칩·검색·해시 링크로 들어오면 template.html 의 JS 가
    해당 <details> 를 자동으로 연다.
    """
    tours = data["tours"]
    city_label = {c["id"]: c["name"] for c in data["cities"]}
    for t in tours:
        t["city_label"] = city_label.get(t["city"], "")

    first, rest = [], []
    rest_cards = 0
    rest_names = []
    for city in data["cities"]:
        items = [t for t in tours if t["city"] == city["id"]]
        if not items:
            continue
        block = city_section(city, items, tours)
        if city["id"] in HUB_CITY_IDS:
            first.append(block)
        else:
            rest.append(block)
            rest_cards += len(items)
            rest_names.append(city["name"])

    out = "\n\n".join(first)
    if rest:
        names = " · ".join(rest_names[:7]) + (" …" if len(rest_names) > 7 else "")
        out += f"""

<details class="regions-more" id="more-regions">
  <summary>
    <span class="rm-t"><b>그 밖의 지역 {len(rest)}개 도시 · {rest_cards}개 상품 더 보기</b>
      <span>{esc(names)}</span></span>
    <span class="rm-go">펼치기 <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></span>
  </summary>
  <div class="rm-body">

{chr(10).join(rest)}

  </div>
</details>"""
    return out


DEFAULT_REGION, DEFAULT_STYLE, DEFAULT_PAX = "jp", "value", 2
SITE = "https://trippick.pages.dev"
SITE_NAME = "트립픽"
# main() 에서 채운다: 도시 id → (트립닷컴 cityId, 도시명). 지역 섹션에서 숙소 섹션으로 딥링크할 때 쓴다.
TC_CITY: dict[str, tuple[str, str]] = {}
STAY_CNT: dict[str, int] = {}   # 지역 id → 찐숙소 수 (홈 도시 칩 라벨)


def abs_url(path: str) -> str:
    if path.startswith("http"):
        return path
    return SITE + "/" + path.lstrip("/")


def clean_site_urls(text: str, site: str = SITE) -> str:
    """Cloudflare Pages 는 `*.html` 주소를 확장자 없는 주소로 308 리다이렉트한다.

    정본(canonical)·og:url·JSON-LD·내부 링크·사이트맵을 실제로 200 이 오는
    확장자 없는 주소로 맞춘다. 폴더의 index.html 은 폴더 주소(`/guides/`)로 바꾼다.
    """

    def _abs(m: "re.Match") -> str:
        path = m.group(1)
        if path.endswith("index.html"):
            path = path[: -len("index.html")]
        else:
            path = path[:-len(".html")]
        return site + "/" + path

    text = re.sub(re.escape(site) + r"/([A-Za-z0-9_\-./]*\.html)", _abs, text)

    def _rel(m: "re.Match") -> str:
        path = m.group(2)
        if path.endswith("index.html"):
            path = path[: -len("index.html")] or "./"
        else:
            path = path[: -len(".html")]
        return m.group(1) + path + m.group(3) + m.group(4)

    return re.sub(
        r'(href=")(?!https?:|mailto:|tel:|data:|javascript:|#)([^"#?]*?\.html)([^"]*)(")',
        _rel,
        text,
    )


def faq_tokens(data: dict, courses: dict, essentials: dict) -> dict:
    tours = data["tours"]
    return {
        "TOTAL": len(tours),
        "ESS_COUNT": len(essentials["products"]),
        "COURSE_COUNT": len(courses["courses"]),
        "NOSHOP": sum(1 for t in tours if is_noshop(t)),
        "MINPAX_KNOWN": sum(1 for t in tours if "확인" not in t["minPax"]),
        "MINPAX_UNKNOWN": sum(1 for t in tours if "확인" in t["minPax"]),
    }


def search_payload(data: dict, guides: dict, hubs: list) -> list:
    """홈 검색창 드롭다운용 색인 — 가이드 44편 + 투어 57개 + 도시 7곳.

    URL 은 Cloudflare Pages 가 200 으로 서빙하는 확장자 없는 주소로 직접 적는다.
    """
    extra = {}
    p = DATA / "guide_extra.json"
    if p.exists():
        extra = json.loads(p.read_text(encoding="utf-8")).get("guides") or {}
    region_names = {r["code"]: r["name"] for r in (json.loads(p.read_text(encoding="utf-8")).get("regions") or [])} if p.exists() else {}

    def norm(s: str) -> str:
        return re.sub(r"\s+", " ", str(s or "")).strip().lower()

    items = []
    for g in guides.get("guides", []):
        ex = extra.get(g["slug"]) or {}
        q = " ".join([
            g.get("navTitle", ""),
            re.sub(r"<[^>]+>", "", g.get("h1", "")),
            g.get("dek", ""),
            g.get("keywords", ""),
            g.get("category", ""),
            " ".join(ex.get("tags") or []),
            " ".join(region_names.get(c, c) for c in (ex.get("regions") or [])),
            ex.get("takeaway") or "",
        ])
        items.append({
            "t": g["navTitle"],
            "k": "가이드",
            "m": f'{g["category"]} · {g["read"]}분 · 최종 검증 {g["updated"].replace("-", ".")}',
            "u": f'guides/{g["slug"]}',
            "q": norm(q)[:420],
        })
    for t in data["tours"]:
        items.append({
            "t": t["title"],
            "k": "투어",
            "m": f'{t.get("city_label", "")} · {won(t["sale"])}원~ · {t["type"]}',
            "u": "#regions",
            "q": norm(" ".join([t["title"], t.get("city_label", ""), t.get("seller", ""), t["type"], t.get("country", "")]))[:280],
        })
    for h in hubs:
        items.append({
            "t": f'{h["name"]} 여행 페이지',
            "k": "도시",
            "m": "투어·맛집·선물·숙소 한 화면",
            "u": h["slug"],
            "q": norm(" ".join([h["name"], h.get("keywords", ""), h.get("nav", "")])),
        })
    return items


def compare_payload(data: dict) -> dict:
    """v41 — 홈 투어 카드의 「나란히 비교」가 쓰는 값(최대 3개).

    비교표에 필요한 값만 데이터에서 옮긴다: 가격·현장 추가금·실질가·평점·출발/소요·
    포함 내역·취소 규정·배지·예약 링크. 화면(JS)은 이 값을 그대로 그린다.
    """
    items = {}
    for t in data["tours"]:
        ex = extra_rec(t)
        items["tour:" + t["id"]] = {
            "k": "tour",
            "n": t["title"],
            "im": t["img"],
            "u": t["url"],
            "sub": f'{t.get("city_label", "")} · {t.get("seller", "")} · {t.get("type", "")}',
            "p": t["sale"],
            "was": t["price"] if t["price"] > t["sale"] else 0,
            "ptm": is_team_item(t),
            "ex": ex["krw"],
            "exb": ex["basis"],
            "exas": ex["aside"],
            "real": t["sale"] + ex["krw"],
            "rt": t.get("rating"),
            "rv": t.get("reviews") or 0,
            "book": t.get("booked") or "",
            "de": depart_of(t),
            "du": t.get("duration") or "",
            "gui": t.get("guide") or "",
            "inc": t.get("includes") or "",
            "ca": t.get("cancelShort") or "",
            "caf": t.get("cancel") or "",
            "bd": [[x, c] for x, c, _ in decide_badges(t)],
            "cta": book_cta(t),
        }
    return items


def render_jsonld(data: dict, courses: dict, essentials: dict) -> str:
    tours = data["tours"]
    FAQ_TOKENS = faq_tokens(data, courses, essentials)
    city_name = {c["id"]: c["name"] for c in data["cities"]}

    course_items = []
    for i, c in enumerate(courses["courses"], start=1):
        course_items.append({
            "@type": "ListItem",
            "position": i,
            "item": {
                "@type": "TouristTrip",
                "name": c["title"],
                "description": f'{c.get("hook", "")} {c["lead"]}'.strip(),
                "url": SITE + "/#course-" + c["id"],
                "image": abs_url(c["img"]),
                "touristType": c.get("tag", ""),
                "itinerary": {
                    "@type": "ItemList",
                    "numberOfItems": len(c["days"]),
                    "itemListElement": [
                        {"@type": "ListItem", "position": d["no"],
                         "item": {"@type": "TouristAttraction", "name": d["title"], "description": d["memo"]}}
                        for d in c["days"]
                    ],
                },
            },
        })

    tour_items = []
    for i, t in enumerate(tours, start=1):
        # 주의: 트립픽은 판매 당사자가 아니라 제휴 링크를 모아 비교하는 사이트다.
        # Product/Offer 로 두면 구글 '제품 스니펫'·'판매자 목록'이 평점·리뷰·
        # 반품정책·배송정보를 요구하고, 없는 값을 지어내야 한다. 그래서 실제 성격인
        # TouristTrip(여행 상품)으로 표기하고, 판매·가격·재고는 주장하지 않는다.
        # 가격은 페이지 본문에만 크게 표시하고 구조화 데이터에는 넣지 않는다.
        item = {
            "@type": "TouristTrip",
            "name": t["title"],
            "description": f'{t["theme"]} · {t["type"]} · {t["duration"]}',
            "image": abs_url(t["imgLg"]),
            "url": t["url"],
            "touristType": t["type"],
            "provider": {"@type": "Organization", "name": t["seller"]},
            "areaServed": {"@type": "Place", "name": city_name.get(t["city"], t["city"])},
        }
        tour_items.append({"@type": "ListItem", "position": i, "item": item})

    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": SITE + "/#organization",
                "name": "트립픽",
                "alternateName": "TripPick",
                "url": SITE + "/",
                "logo": {"@type": "ImageObject", "url": SITE + "/images/logo-512.png",
                          "width": 512, "height": 512},
                "description": "여행 상품·숙소·환전·수하물·공항 이동을 같은 기준으로 비교하는 여행 준비 사이트",
            },
            {
                "@type": "WebSite",
                "@id": SITE + "/#website",
                "url": SITE + "/",
                "name": "트립픽",
                "alternateName": "TripPick",
                "description": "네이버 여행 실제 판매 상품을 가격·미팅·입장료·현장 추가금·취소 규정까지 같은 기준으로 비교하는 여행 코스·투어 사이트",
                "inLanguage": "ko-KR",
                "publisher": {"@id": SITE + "/#organization"},
            },
            {
                "@type": "ItemList",
                "@id": SITE + "/#courses",
                "name": "추천 여행 코스",
                "description": "오사카·교토, 도쿄·후지, 다낭·호이안, 삿포로·홋카이도, 제주 2박3일 일차별 동선",
                "numberOfItems": len(course_items),
                "itemListElement": course_items,
            },
            {
                "@type": "BreadcrumbList",
                "@id": SITE + "/#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "트립픽", "item": SITE + "/"},
                ],
            },
            {
                "@type": "FAQPage",
                "@id": SITE + "/#faq",
                "name": "여행 예약 전 자주 묻는 질문",
                "inLanguage": "ko-KR",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": faq_text(it["q"], FAQ_TOKENS),
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": " ".join([faq_text(it["a"], FAQ_TOKENS)] + [faq_text(x, FAQ_TOKENS) for x in it.get("points") or []]),
                        },
                    }
                    for it in FAQ["items"]
                ],
            },
            # v73: 106개 상품 ItemList(약 38KB)는 홈 카드·비교표와 같은 내용을 그대로 반복해 뺐다.
            # TouristTrip 은 구글 리치 결과 대상이 아니고, 코스 ItemList·FAQPage·Organization 은 유지한다.
        ],
    }
    payload = json.dumps(graph, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return '<script type="application/ld+json">' + payload + "</script>"


# v48: 사이트맵에 함께 넣는 도구·계산기 페이지 — build_pages.py 의 write_sitemap() 과 동일하게 유지한다.
TOOL_PAGES = [
    ("exchange", "0.8", "monthly"),
    ("quiz", "0.9", "monthly"),
    ("baggage", "0.8", "monthly"),
    ("checklist", "0.9", "monthly"),
    ("sos", "0.9", "monthly"),
    ("stays", "0.9", "weekly"),
    ("passes", "0.9", "monthly"),
    ("calendar", "0.9", "monthly"),
    ("coupons", "0.9", "weekly"),
    ("prep", "0.9", "weekly"),
]


def render_sitemap(data: dict, courses: dict) -> str:
    # v47: 하드코딩("2026-11-20") 제거 — 빌드 실행 시점의 KST 날짜를 씁니다.
    lastmod = datetime.now(ZoneInfo("Asia/Seoul")).date().isoformat()
    # 단일 페이지 사이트: #fragment 는 검색엔진이 별도 URL로 색인하지 않으므로
    # 사이트맵에는 정규 URL만 넣는다(중복·무효 URL 경고 방지).
    # 가이드·필수 페이지(data/guides.json)가 있으면 그 URL도 함께 넣는다.
    urls = [(SITE + "/", "1.0", "weekly")]
    hpath = DATA / "city_hubs.json"
    if hpath.exists():
        hs = json.loads(hpath.read_text(encoding="utf-8"))["cities"]
        # v48: build_pages.py 의 HUB_ORDER 와 같은 순서로 정렬해 두 빌드의 sitemap 이 한 글자까지 같게 한다.
        _order = {s: i for i, s in enumerate(
            ["osaka", "tokyo", "fukuoka", "okinawa", "danang", "nhatrang", "bangkok", "taipei",
             "singapore", "hongkong", "macau", "guam", "saipan",
             "paris", "london", "rome", "barcelona",
             "jeju", "seoul", "busan", "gangneung", "yeosu", "gyeongju"])}
        hs = sorted(hs, key=lambda h: _order.get(h["slug"], 99))
        urls.append((SITE + "/cities/", "0.9", "weekly"))
        urls += [(f"{SITE}/{h['slug']}.html", "0.9", "weekly") for h in hs]
    gpath = DATA / "guides.json"
    if gpath.exists():
        gspec = json.loads(gpath.read_text(encoding="utf-8"))
        urls.append((SITE + "/guides/", "0.9", "weekly"))
        urls += [(f"{SITE}/guides/{g['slug']}.html", "0.8", "monthly") for g in gspec.get("guides", [])]
        # v48: 도구 8개 페이지 — build_pages.py 의 write_sitemap() 과 같은 목록·순서·우선순위여야
        # 두 빌드가 어느 순서로 돌아도 sitemap 이 같습니다(이전에는 build.py 가 도구 URL 없이
        # 120개로 덮어써서 /exchange·/quiz·/stays·/sos 등이 사이트맵에서 빠졌습니다).
        urls += [(f"{SITE}/{slug}.html", pr, cf) for slug, pr, cf in TOOL_PAGES]
        urls.append((SITE + "/sitemap/", "0.7", "weekly"))
        urls += [(f"{SITE}/{p['slug']}.html", "0.6" if p["slug"] in ("about", "contact") else "0.4",
                  "monthly" if p["slug"] in ("about", "contact") else "yearly") for p in gspec.get("pages", [])]
    body = "".join(
        f'  <url><loc>{u}</loc><lastmod>{lastmod}</lastmod>'
        f'<changefreq>{cf}</changefreq><priority>{pr}</priority></url>\n'
        for u, pr, cf in urls
    )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '</urlset>\n')


def replace_block(html: str, marker: str, body: str) -> str:
    if marker not in html:
        raise SystemExit(f"template.html 에 {marker} 마커가 없습니다.")
    return html.replace(marker, body, 1)


# ----------------------------------------------------------------------
# 애드센스 슬롯 (승인 전에는 빈 박스 없이 내부 추천 배너로 대체)
# ----------------------------------------------------------------------
ADSENSE_CLIENT = "ca-pub-9563082990728787"


def ad_slot(slot: str, title: str, text: str, href: str, cta: str, kicker: str = "트립픽 추천") -> str:
    """승인 전: 내부 추천 배너만 보입니다(빈 <ins> 없음 → 레이아웃 깨짐 없음).
    승인 후: 주석을 풀고 ca-pub-… / data-ad-slot 두 값만 복사하면 바로 켜집니다."""
    return f'''<aside class="adslot" data-ad-slot="{slot}" aria-label="광고·추천 영역">
  <!-- v22 광고 슬롯 — 승인 전이라 주석 상태입니다. 켜는 방법은 두 단계뿐입니다.
       ① 로더 스크립트는 이미 <head> 에 있습니다(pagead2 … client={ADSENSE_CLIENT}).
       ② 아래 주석을 풀고 <ins> 의 data-ad-slot="0000000000" 만 애드센스에서 만든
          광고 단위 ID로 바꾸면 바로 표시됩니다(게시자 ID·형식·반응형 설정은 그대로 두세요).
       승인 전에는 <ins> 가 없으므로 빈 박스가 생기지 않고, 내부 추천 배너가 대신 보입니다. -->
  <!--
  <ins class="adsbygoogle" style="display:block" data-ad-client="{ADSENSE_CLIENT}" data-ad-slot="0000000000" data-ad-format="auto" data-full-width-responsive="true"></ins>
  <script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script>
  -->
  <a class="adslot-in" href="{href}">
    <span class="adslot-tag">{kicker}</span>
    <span class="adslot-copy"><b>{title}</b><span>{text}</span></span>
    <span class="adslot-go">{cta} →</span>
  </a>
</aside>'''


def ga4_head() -> str:
    """GA4 로더 — data/analytics.json 의 ga4.measurementId 한 곳만 채우면 홈 head 에 붙는다.

    비어 있으면(기본값) 아무 스크립트도 넣지 않는다. 서브페이지는 build_pages.py 의
    같은 이름 함수가 같은 파일을 읽어 쓰므로 두 빌드의 설정이 갈라지지 않는다.
    """
    try:
        cfg = json.loads((DATA / "analytics.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ""
    mid = str((cfg.get("ga4") or {}).get("measurementId") or "").strip()
    if not re.fullmatch(r"G-[A-Z0-9]{6,}", mid):
        return ""
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={mid}"></script>\n'
            "<script>window.dataLayer=window.dataLayer||[];"
            "function gtag(){dataLayer.push(arguments);}"
            f"gtag('js',new Date());gtag('config','{mid}',{{anonymize_ip:true}});</script>")


# ----------------------------------------------------------------------
# v42 — 「어디든지 1초 추천 파인더」
#   season.json(기온·강수·성수기·score) + stays.json(1박 최저가) + tours.json(1팀·1인가)을
#   한 줄로 합쳐, 시기·인원·예산을 고르면 도시 3곳이 바로 나오게 한다.
#   계산에 쓰는 값은 데이터에 있는 것만 쓴다(항공 구간·숙소 1박가·투어 1인가).
# ----------------------------------------------------------------------
FINDER_SEASONS = [("spring", "봄", [3, 4, 5]), ("summer", "여름", [6, 7, 8]),
                  ("autumn", "가을", [9, 10, 11]), ("winter", "겨울", [12, 1, 2])]
BAND_RANK = {"off": 0, "shoulder": 1, "peak": 2}

# v47: 파인더 기본 상태(이번 달 시즌 · 2인 · 100~200만원)를 서버에서 먼저 그립니다.
#   전에는 #fdList 가 비어 있다가 tp-v43.js 가 3곳을 채우면서 아래 콘텐츠가 1,100px 밀렸습니다(모바일 CLS 0.078).
#   기본 상태를 HTML 로 미리 그리면 JS 가 같은 내용으로 다시 그려도 높이가 같아 이동이 없고,
#   자바스크립트가 늦게 오거나 꺼져 있어도 추천 3곳이 보입니다(색인·애드센스 심사에도 도움).
FD_MONTH_SEASON = {3: "spring", 4: "spring", 5: "spring", 6: "summer", 7: "summer", 8: "summer",
                   9: "autumn", 10: "autumn", 11: "autumn", 12: "winter", 1: "winter", 2: "winter"}
FD_BUDGETS = {"b50": (0, 500000, "50만원 이하"), "b100": (500000, 1000000, "50~100만원"),
              "b200": (1000000, 2000000, "100~200만원"), "b200p": (2000000, 0, "200만원 이상")}
FD_SEASON_NAME = {"spring": "봄", "summer": "여름", "autumn": "가을", "winter": "겨울", "any": "상관없음"}


def _fd_esc(value) -> str:
    return (str("" if value is None else value)
            .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def _fd_won(n) -> str:
    return f"{int(round(float(n or 0))):,}"


def _fd_man(n) -> str:
    return _fd_won(int(round(float(n or 0) / 10000.0)) * 10000) + "원"


def finder_default_view(payload: dict) -> tuple[str, str]:
    """tp-v43.js 의 fdRender() 기본 상태와 같은 HTML 을 만든다(높이가 같아 CLS 없음)."""
    month = datetime.now(ZoneInfo("Asia/Seoul")).month
    season = FD_MONTH_SEASON.get(month, "any")
    people = 2
    b_min, b_max, b_label = FD_BUDGETS["b200"]
    rows = []
    for c in payload.get("cities") or []:
        se_map = c.get("se") or {}
        if season != "any":
            code, se = season, se_map.get(season)
        else:
            code, se = None, None
            for key in ("spring", "summer", "autumn", "winter"):
                cand = se_map.get(key)
                if not cand:
                    continue
                if se is None or cand["score"] > se["score"]:
                    code, se = key, cand
        if not se:
            continue
        band = (c.get("fare") or {}).get(se["band"]) or (c.get("fare") or {}).get("off") or [0, 0]
        est = band[0] * people + int(round(c["stay"]["p"] * 2)) + c["tour"]["p"] * people
        cls = 0
        if b_max and est > b_max:
            cls = 2
        if b_min and est < b_min:
            cls = 1
        if b_max and b_min <= est <= b_max:
            cls = 0
        rows.append({"c": c, "se": se, "code": code, "est": est, "cls": cls})
    rows.sort(key=lambda r: (r["cls"], -r["se"]["score"], r["est"]))
    over = 0
    parts = []
    for i, r in enumerate(rows[:3]):
        c, se = r["c"], r["se"]
        if r["cls"] == 2:
            over += 1
            gap = "예산 +" + str(int(round((r["est"] - b_max) / 10000.0))) + "만원"
        elif r["cls"] == 1:
            gap = "예산보다 " + str(int(round((b_min - r["est"]) / 10000.0))) + "만원 낮음"
        else:
            gap = "예산 안"
        why = []
        themes = se.get("themes") or []
        if themes:
            why.append("·".join(themes))
        why.append(f"{FD_SEASON_NAME.get(r['code'], '상관없음')} 평균 {se['temp']}도 · 비 {se['rain']}일")
        why.append(f"시즌 점수 {se['score']}")
        price_note = (f"{people}인 총액 · 1인 " + _fd_man(r["est"] / people)) if people > 1 else "1인 총액"
        jump = ""
        if c.get("deep"):
            d = c["deep"]
            jump = ('<div class="fd-jump">'
                    f'<a href="{_fd_esc(d["c"])}">일정표</a>'
                    f'<a href="{_fd_esc(d["g"])}">가이드 모음</a>'
                    f'<a href="{_fd_esc(d["s"])}">숙소 목록</a>'
                    '</div>')
        parts.append(
            '<article class="fd-item">'
            f'<div class="fd-top"><span class="fd-rank">{i + 1}</span>'
            f'<div class="fd-name"><b>{_fd_esc(c["n"])}</b>'
            f'<span>{_fd_esc(c["country"])} · {_fd_esc(gap)}</span></div>'
            f'<span class="fd-price{" over" if r["cls"] == 2 else ""}">{_fd_man(r["est"])}'
            f'<em>{_fd_esc(price_note)}</em></span></div>'
            f'<p class="fd-why">{_fd_esc(" · ".join(why))}</p>'
            f'{jump}'
            '<div class="fd-parts">'
            f'<a class="fd-part" href="{_fd_esc(c["stay"]["u"])}" target="_blank" rel="noopener sponsored">'
            f'<span>숙소 · 최저가</span><b>{_fd_esc(c["stay"]["n"])}</b>'
            f'<em>1박 {_fd_won(c["stay"]["p"])}원 · {c["stay"]["sc"]}점 · {_fd_esc(c["stay"]["z"])}</em></a>'
            f'<a class="fd-part" href="{_fd_esc(c["tour"]["u"])}" target="_blank" rel="noopener sponsored">'
            f'<span>투어 · 최저가</span><b>{_fd_esc(c["tour"]["n"])}</b>'
            f'<em>1인 {_fd_won(c["tour"]["p"])}원 · {_fd_esc(c["tour"]["d"])}</em></a>'
            '</div>'
            '<div class="fd-acts">'
            f'<a class="fd-go primary" href="{_fd_esc(c["stay"]["u"])}" target="_blank" rel="noopener sponsored">숙소 예약</a>'
            f'<a class="fd-go" href="{_fd_esc(c["tour"]["u"])}" target="_blank" rel="noopener sponsored">투어 보기</a>'
            f'<a class="fd-go" href="{_fd_esc(c["hub"])}">도시 허브</a>'
            '</div></article>'
        )
    list_html = "".join(parts) or '<p class="fd-note">조건에 맞는 도시를 찾지 못했습니다. 예산을 한 단계 올려 보세요.</p>'
    msg = (f"{FD_SEASON_NAME.get(season, '상관없음')} · {people}인 · {b_label} — "
           f"{len(payload.get('cities') or [])}개 도시에서 3곳을 골랐습니다. ")
    if over:
        msg += f'<span class="fd-warn">위에서 {over}곳은 예산을 넘습니다(가까운 순).</span>'
    else:
        msg += '<span class="fd-good">세 곳 모두 예산 안입니다.</span>'
    msg += " 예상 총액은 항공 최저가 + 숙소 2박 + 대표 투어 1개이고, 세금·식비·현지 교통은 빠져 있습니다."
    return list_html, msg


def finder_payload() -> str:
    season = json.loads((DATA / "season.json").read_text(encoding="utf-8"))
    stays = json.loads((DATA / "stays.json").read_text(encoding="utf-8"))
    tours = json.loads((DATA / "tours.json").read_text(encoding="utf-8"))["tours"]
    theme_name = {t["code"]: t["name"] for t in ((season.get("filters") or {}).get("themes") or [])}
    hub_by_city = {}
    for h in json.loads((DATA / "city_hubs.json").read_text(encoding="utf-8"))["cities"]:
        for cid in (h.get("cityIds") or [h["slug"]]):
            hub_by_city[cid] = h
    out = []
    for c in season["cities"]:
        fare = c.get("fare")
        reg = (c.get("links") or {}).get("stays")
        if not fare or not reg:
            continue
        hotels = [h for h in stays["hotels"] if h.get("region") == reg]
        ts = [t for t in tours if t.get("city") == c["id"]]
        if not hotels or not ts:
            continue
        stay = min(hotels, key=lambda h: h["price"])
        tour = min(ts, key=lambda t: t["sale"])
        seasons = {}
        for code, _name, months in FINDER_SEASONS:
            band = max((c["season"][m - 1] for m in months), key=lambda b: BAND_RANK.get(b, 0))
            themes = []
            for m in months:
                for th in (c["themes"][m - 1] or []):
                    nm = theme_name.get(th)
                    if nm and nm not in themes:
                        themes.append(nm)
            seasons[code] = {
                "band": band,
                "score": round(sum(c["score"][m - 1] for m in months) / 3),
                "temp": round(sum(c["temp"][m - 1] for m in months) / 3, 1),
                "rain": round(sum(c["rainDays"][m - 1] for m in months) / 3, 1),
                "themes": themes[:3],
            }
        city_page = (c.get("links") or {}).get("cityPage")
        if city_page:
            hub = f"/{city_page}"
        elif reg:
            hub = f"/stays#{reg}"
        else:
            hub = "/calendar"
        hubrec = hub_by_city.get(c["id"])
        deep = None
        if hubrec:
            hs = hubrec["slug"]
            course = next((g for g in (hubrec.get("guides") or [])
                           if re.search(r"course|-\d+d|n\d+d", g)), None)
            deep = {"h": f"/{hs}", "g": f"/{hs}#guides", "s": f"/{hs}#stay",
                    "c": f"/guides/{course}" if course else f"/{hs}#guides"}
        out.append({
            "id": c["id"], "n": c["name"], "flag": c.get("flag") or "",
            "country": c.get("country") or "", "region": c.get("region") or "",
            "trip": c.get("trip") or "international",
            "fare": fare, "se": seasons, "hub": hub, "deep": deep,
            "stay": {"n": stay["name"], "p": stay["price"], "sc": stay["score"],
                     "u": stay["url"], "z": stay.get("zone") or "", "r": reg},
            "tour": {"n": tour["title"], "p": tour["sale"], "u": tour["url"],
                      "d": tour.get("duration") or "", "s": tour.get("seller") or ""},
        })
    payload = {"seasons": [{"code": c, "n": n, "months": m} for c, n, m in FINDER_SEASONS],
               "cities": out}
    return (json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
            .replace("</", "<\\/"))


def render_finder() -> str:
    payload = finder_payload()
    LAZY["home-finder.json"] = payload
    fd_list_html, fd_note_html = finder_default_view(json.loads(payload))
    season_btns = "".join(
        f'<button type="button" class="pc-chip" data-fd-season="{code}" aria-pressed="false">{name}</button>'
        for code, name, _m in FINDER_SEASONS
    ) + '<button type="button" class="pc-chip" data-fd-season="any" aria-pressed="true">상관없음</button>'
    budgets = [("b50", "50만 이하"), ("b100", "50~100만"), ("b200", "100~200만"), ("b200p", "200만+")]
    budget_btns = "".join(
        f'<button type="button" class="pc-chip" data-fd-budget="{bid}" aria-pressed="false">{label}</button>'
        for bid, label in budgets
    )
    return f"""<section class="finder" id="find">
  <div class="wrap">
    <div class="sec-head">
      <div class="t">
        <span class="kicker">ANYWHERE FINDER</span>
        <h2>시기와 예산만 고르면 <em>갈 도시 3곳</em>이 바로 나옵니다</h2>
        <p>봄·여름·가을·겨울과 1인·2인 예산을 고르면, {len(json.loads(payload)["cities"])}개 도시의 시즌 기온·강수일·항공 구간·숙소 1박 최저가·투어 1인가를 한 번에 계산해 추천 3곳을 보여 줍니다.</p>
      </div>
      <div class="sh-meta">예상 총액은 <b>항공 최저가 + 숙소 2박 + 대표 투어 1개</b>입니다. 세금·식비·현지 교통은 빠져 있고, 숙소는 2인 1실 1박가를 인원으로 나눕니다.</div>
    </div>
    <div class="fd-card">
      <div class="fd-controls">
        <div class="pc-group">
          <span class="pc-label">출발 시기</span>
          <div class="pc-chips" data-group="fd-season">{season_btns}</div>
        </div>
        <div class="pc-group">
          <span class="pc-label">인원</span>
          <div class="pc-chips" data-group="fd-people">
            <button type="button" class="pc-chip" data-fd-people="1" aria-pressed="false">1인</button>
            <button type="button" class="pc-chip" data-fd-people="2" aria-pressed="true">2인</button>
          </div>
        </div>
        <div class="pc-group">
          <span class="pc-label">예산(총액)</span>
          <div class="pc-chips" data-group="fd-budget">{budget_btns}</div>
        </div>
      </div>
      <div class="fd-note" id="fdNote" aria-live="polite">{fd_note_html}</div>
      <div class="fd-list" id="fdList" aria-live="polite">{fd_list_html}</div>
      <noscript><p class="fd-note">추천 계산은 자바스크립트로 동작합니다. 스크립트가 꺼져 있으면 <a href="/calendar">월별 시즌 캘린더</a>에서 같은 값을 직접 볼 수 있습니다.</p></noscript>
    </div>
  </div>
  <script type="application/json" id="tpFinder" data-src="data/home-finder.json"></script>
</section>"""


def render_ad_slots() -> dict:
    return {
        "<!-- @AD_SLOT_1 -->": ad_slot(
            "home-after-courses",
            "내 날짜·인원으로 항공+숙소+투어 총액 계산",
            "출발일과 인원을 넣으면 A/B/C 세 가지 예산안으로 한 번에 보여줍니다.",
            "#planner",
            "계산기 열기",
        ),
        "<!-- @AD_SLOT_2 -->": ad_slot(
            "home-after-regions",
            "숙소는 도시별 최저가로 비교해 보세요",
            "트립닷컴 파트너스 링크로 도시 15곳 숙소와 항공 6개 노선을 모았습니다.",
            "#tripcom",
            "숙소·항공 보기",
        ),
        "<!-- @AD_SLOT_3 -->": ad_slot(
            "home-after-tripcom",
            "특가가 뜨면 가장 먼저 알려드릴게요",
            "원하는 여행지와 예산만 남기면 특가·땡처리 소식을 메일로 보내드립니다.",
            "#alert",
            "알림 신청",
        ),
    }


def compact_html(html: str) -> str:
    """v62: 태그 사이 들여쓰기·빈 줄만 걷어낸다(홈 기준 약 110KB).
    script·style·pre·textarea 안쪽은 한 글자도 건드리지 않는다(템플릿 문자열·코드 들여쓰기 보존)."""
    parts, last = [], 0
    for m in _PROTECTED.finditer(html):
        parts.append(_compact_text(html[last:m.start()]))
        parts.append(m.group(0))
        last = m.end()
    parts.append(_compact_text(html[last:]))
    return "".join(parts)


def _compact_text(s: str) -> str:
    s = re.sub(r"(?m)^[ \t]+", "", s)    # 줄 앞 들여쓰기(요소 사이 공백은 줄바꿈으로 유지)
    s = re.sub(r"(?m)^[ \t]*\n", "", s)  # 빈 줄
    return s


def extern_home_js(html: str) -> str:
    """v73: 홈 인라인 스크립트(상품 목록 필터·정렬, 약 40KB)를 assets/tp-home.js 로 분리한다.

    위치·실행 순서를 그대로 두기 위해 defer 를 쓰지 않고 같은 자리에서 불러온다
    (앞의 tpBundles JSON 을 읽는 코드라 순서가 바뀌면 안 된다)."""
    global HOME_JS
    m = re.search(r"<script>\n(const state = \{ scope: 'all'.*?)</script>", html, re.S)
    if not m:
        return html
    global HOME_JS2
    HOME_JS = m.group(1)
    html = html[:m.start()] + '<script src="assets/tp-home.js?v=73"></script>' + html[m.end():]
    # 실시간 검색 드롭다운 스크립트(약 4KB)는 별도 파일로 분리한다(같은 파일을 두 번 부르면 const 중복 선언)
    m2 = re.search(r"<script>\n(/\* =+ 홈 실시간 검색 드롭다운.*?)</script>", html, re.S)
    if m2:
        HOME_JS2 = m2.group(1)
        html = html[:m2.start()] + '<script src="assets/tp-home-search.js?v=73"></script>' + html[m2.end():]
    return html


def extern_home_css(html: str) -> str:
    """v62: 홈에 인라인돼 있던 CSS(약 200KB)를 사이트 공통 assets/site.css 로 옮긴다.

    template.html 의 <style> 은 그대로 두어 build_pages.py 가 site.css 를 계속 추출한다.
    인라인 CSS 는 site.css 의 부분집합임을 확인했고(규칙 1,887개 중 1,886개 동일),
    같은 파일을 모든 페이지가 쓰므로 첫 방문 뒤에는 캐시로 다시 받지 않는다.
    """
    m = re.search(r"<style>.*?</style>[ \t]*\n?", html, re.S)
    if not m:
        return html
    link = f'<link rel="stylesheet" href="assets/site.css?v={CSS_V_HOME}" />\n'
    return html[:m.start()] + link + html[m.end():]


def main() -> int:
    global GIFT_COUNTRIES, GUIDES_COUNT, STAYS_COUNT
    FRAGS.clear()
    LAZY.clear()
    check = "--check" in sys.argv
    data = json.loads((DATA / "tours.json").read_text(encoding="utf-8"))
    courses = json.loads((DATA / "courses.json").read_text(encoding="utf-8"))
    essentials = json.loads((DATA / "essentials.json").read_text(encoding="utf-8"))
    tripcom = json.loads((DATA / "tripcom.json").read_text(encoding="utf-8"))
    klook = json.loads((DATA / "klook.json").read_text(encoding="utf-8"))
    packages = json.loads((DATA / "packages.json").read_text(encoding="utf-8"))
    checklist = json.loads((DATA / "checklist.json").read_text(encoding="utf-8"))
    gifts = json.loads((DATA / "gifts.json").read_text(encoding="utf-8"))
    guides = json.loads((DATA / "guides.json").read_text(encoding="utf-8"))
    # v38: 읽기 시간은 본문 글자수에서 자동 계산한다(guides.json 의 read 는 기본값일 뿐)
    for _g in guides.get("guides", []):
        _p = ROOT / "content" / "guides" / f"{_g['slug']}.html"
        if _p.exists():
            _g["read"] = read_minutes(_p.read_text(encoding="utf-8"))
    rest = json.loads((DATA / "restaurants.json").read_text(encoding="utf-8"))
    global TIMELINE
    TIMELINE = json.loads((DATA / "timeline.json").read_text(encoding="utf-8"))
    global HUB_LIST, HUB_OF_CITY, HUB_CITY_IDS
    HUB_LIST = json.loads((DATA / "city_hubs.json").read_text(encoding="utf-8"))["cities"]
    # v55: 사이트맵·홈 칩 순서를 /cities(build_pages)와 같게 고정한다
    # v94: 교토 추가 — build_pages.HUB_ORDER 와 같은 순서를 쓴다
    _order = {s: i for i, s in enumerate([
        "osaka", "kyoto", "tokyo", "nagoya", "fukuoka", "sapporo", "okinawa",
        "danang", "phuquoc", "cebu", "nhatrang", "bangkok", "taipei",
        "singapore", "hongkong", "macau", "guam", "saipan",
        "paris", "london", "rome", "barcelona", "newyork", "sydney",
        "jeju", "seoul", "busan", "gangneung", "yeosu", "gyeongju", "chiangmai", "bali", "shanghai"])}
    HUB_LIST.sort(key=lambda h: _order.get(h["slug"], 99))
    HUB_CITY_IDS = {cid for h in HUB_LIST for cid in (h.get("cityIds") or [h["slug"]])}
    HUB_OF_CITY = {cid: h["slug"] for h in HUB_LIST for cid in (h.get("cityIds") or [h["slug"]])}
    global FOOD_COUNT, FOOD_CITY
    FOOD_COUNT = sum(len(c["items"]) for c in rest["cities"])
    FOOD_CITY = len(rest["cities"])
    GIFT_COUNTRIES = len(gifts["countries"])
    GUIDES_COUNT = len(guides["guides"])
    _stays = json.loads((DATA / "stays.json").read_text(encoding="utf-8"))
    STAYS_COUNT = len(_stays["hotels"])
    STAY_CNT.clear()
    for _h in _stays["hotels"]:
        STAY_CNT[_h["region"]] = STAY_CNT.get(_h["region"], 0) + 1

    TC_CITY.clear()
    for h in tripcom["hotels"]:
        if h.get("cityId"):
            TC_CITY[h["cityId"]] = (h["cityId"], h["city"])
    for alias, target in {"vietnam_golf": "danang", "hawaii": "honolulu", "gangwon": "pyeongchang"}.items():
        if target in TC_CITY:
            TC_CITY[alias] = TC_CITY[target]

    tours_by_id = {t["id"]: t for t in data["tours"]}
    ess_by_id = {e["id"]: e for e in essentials["products"]}
    # v61: 코스 일차에 트립닷컴 입장권·공항픽업·eSIM 카드를 붙인다
    tc_by_id = {x["id"]: x for k in ("tickets", "transfers", "cars", "esims", "rails")
                for x in (tripcom.get(k) or [])}
    guides_by_slug = {g["slug"]: g for g in guides.get("guides", [])}
    city_label = {c["id"]: c["name"] for c in data["cities"]}
    for t in data["tours"]:
        t["city_label"] = city_label.get(t["city"], "")
    courses_by_city = {c["city"]: c for c in courses["courses"] if c.get("city")}
    plans, plan_notes = build_plans(data)

    html = TEMPLATE.read_text(encoding="utf-8")

    # v109: 홈의 고정 환산 기준일을 fx.json staticBasis 하나에서 가져온다.
    # (예전에는 템플릿에 2026.11.18 이 박혀 있어 /exchange·tp-data.json 의 2026-11-20 과 어긋났다)
    _sb = (json.loads((DATA / "fx.json").read_text(encoding="utf-8")).get("staticBasis") or {})

    def _sb_rate(code: str) -> float:
        try:
            return float(str((_sb.get("perUnit") or {}).get(code) or "0").split()[0])
        except ValueError:
            return 0.0

    _rates = []
    if _sb_rate("JPY"):
        _rates.append(f"100엔 = {round(_sb_rate('JPY') * 100):,}원")
    if _sb_rate("USD"):
        _rates.append(f"1달러 = {round(_sb_rate('USD')):,}원")
    if _sb_rate("EUR"):
        _rates.append(f"1유로 = {round(_sb_rate('EUR')):,}원")

    tokens = {
        "FX_BASIS_DATE": _sb.get("date", ""),
        "FX_BASIS_RATES": " · ".join(_rates),
        "TOTAL": str(len(data["tours"])),
        "CITY_COUNT": str(len(data["cities"])),
        "FOOD_INTRO": food_intro_line(rest),
        "COUNTRY_COUNT": str(len([c for c in COUNTRIES if any(t["country"] == c[0] for t in data["tours"])])),
        "COURSE_COUNT": str(len(courses["courses"])),
        "ESS_COUNT": str(len(essentials["products"])),
        "HUB_COUNT": str(len(HUB_LIST)),
        "GUIDE_COUNT": str(len(guides.get("guides", []))),
    }
    for k, v in tokens.items():
        html = html.replace("{{" + k + "}}", v)

    html = replace_block(html, "<!-- @CITYSELECT -->", render_city_select(data))
    html = replace_block(html, "<!-- @COURSE_PICKER -->", render_course_picker(courses, tours_by_id, ess_by_id))
    html = replace_block(html, "<!-- @COURSE_INDEX -->", render_course_index(courses))
    html = replace_block(html, "<!-- @COURSE_PANELS -->", render_course_panels(courses, tours_by_id, ess_by_id, tc_by_id, guides_by_slug))
    html = replace_block(html, "<!-- @COUNTRY_TABS -->", render_country_tabs(data))
    html = replace_block(html, "<!-- @CITY_CHIPS -->", render_city_chips(data))
    html = replace_block(html, "<!-- @TYPEBAR -->", render_typebar(data))
    html = replace_block(html, "<!-- @CITIES -->", render_sections(data))
    html = replace_block(html, "<!-- @ESSENTIALS -->", render_essentials(essentials))
    html = replace_block(html, "<!-- @RESTAURANTS -->", render_restaurants(data, rest, guides, tripcom))
    html = replace_block(html, "<!-- @GIFTS -->", render_gifts(data, gifts, essentials, tripcom, guides))
    html = replace_block(html, "<!-- @TRIPWIDGET -->", trip_widget_html(HUB_LIST, guides["guides"], ess_by_id))
    html = replace_block(html, "<!-- @DDAYSTRIP -->", dday_strip_html())
    html = replace_block(html, "<!-- @CHECKLIST -->", render_checklist(checklist, ess_by_id, tripcom))
    html = replace_block(html, "<!-- @MONEYKIT -->", render_depart_kit(checklist))
    html = replace_block(html, "<!-- @TRIPCOM -->", render_tripcom(tripcom, klook))
    html = replace_block(html, "<!-- @PACKAGES -->", render_packages(packages))
    html = replace_block(html, "<!-- @INTENT -->", render_intent())
    html = replace_block(html, "<!-- @HUB_STRIP -->", render_hub_strip(data))
    html = replace_block(html, "<!-- @FINDER -->", render_finder())
    html = replace_block(html, "<!-- @QUICKSTRIP -->", render_quickstrip(data, courses, essentials, tripcom))
    html = replace_block(html, "<!-- @HOTSTRIP -->", render_hot_strip(data, courses, essentials, tripcom))
    html = replace_block(html, "<!-- @REGION_CHIPS -->", render_region_chips())
    html = replace_block(html, "<!-- @STYLE_CHIPS -->", render_style_chips())
    html = replace_block(html, "<!-- @PLAN_NOTE -->", plan_notes.get(f"{DEFAULT_REGION}|{DEFAULT_STYLE}", ""))
    html = replace_block(html, "<!-- @PLAN_TABS -->", render_plan_tabs(DEFAULT_REGION, DEFAULT_STYLE, DEFAULT_PAX, plans, tours_by_id, courses_by_city))
    html = replace_block(html, "<!-- @PLAN_BODY -->", render_planner_default(plans, tours_by_id, ess_by_id, courses_by_city))
    html = replace_block(html, "<!-- @FAQ -->", render_faq(FAQ["items"], faq_tokens(data, courses, essentials)))
    html = replace_block(html, "<!-- @TP_DATA -->",
                         f'<script src="assets/tp-frag.js?v={FRAG_V}" defer></script>\n'
                         + lazy_json_script("tpData", "data/tp-data.json") + "\n"
                         + lazy_json_script("plansData", "data/tp-plans.json"))
    # v34: 도시별 「한 번에 예약·준비 묶음」 링크 표(data/bundles.json)를 홈에 심는다
    html = replace_block(html, "<!-- @TP_BUNDLES -->", render_bundles_json())
    html = replace_block(html, "<!-- @SEARCH_INDEX -->", lazy_json_script("tpSearch", "data/tp-search.json"))
    html = replace_block(html, "<!-- @COMPARE_DATA -->",
                         lazy_json_script("tpCompare", "data/tp-compare.json", ' data-kind="tour" data-max="3"'))
    html = replace_block(html, "<!-- @JSONLD -->", render_jsonld(data, courses, essentials))
    # v35: GA4 — data/analytics.json 의 측정 ID 한 곳으로 전체 계측을 켠다(비워 두면 아무 스크립트도 넣지 않는다)
    html = html.replace("<!-- @GA4 -->", ga4_head())
    for marker, slot_html in render_ad_slots().items():
        html = replace_block(html, marker, slot_html)

    if "{{" in html:
        raise SystemExit("치환되지 않은 토큰이 있습니다: " + str(re.findall(r"\{\{\w+\}\}", html)))

    # Cloudflare Pages 가 200 으로 서빙하는 확장자 없는 주소로 정본·내부 링크를 맞춘다
    html = clean_site_urls(html)
    # v62: 홈 인라인 CSS(약 200KB) → assets/site.css, 태그 사이 들여쓰기 제거(약 110KB)
    html = extern_home_css(html)
    html = extern_home_js(html)
    html = compact_html(html)

    out_path = INDEX
    for i, a in enumerate(sys.argv):
        if a == "--out" and i + 1 < len(sys.argv):
            out_path = ROOT / sys.argv[i + 1]

    if check:
        current = out_path.read_text(encoding="utf-8") if out_path.exists() else ""
        same = current == html
        print("변경 없음" if same else "변경 있음 (build.py 실행 필요)")
        return 0 if same else 2

    # v49: 지연 로드 이미지는 디코딩을 메인 스레드에서 떼어낸다
    html = re.sub(r'<img\b(?![^>]*\bdecoding=)', '<img decoding="async"', html)
    out_path.write_text(html, encoding="utf-8")

    # v50: 홈 인라인 JSON(약 260KB)을 정적 파일로 분리 — 첫 화면 파싱·전송량을 줄인다
    payloads = {
        "tp-data.json": tp_data_payload(data, essentials, courses),
        "tp-plans.json": plans_payload(plans, plan_notes),
        "tp-search.json": search_payload(data, guides, HUB_LIST),
        "tp-compare.json": compare_payload(data),
    }
    for fname, payload in payloads.items():
        raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        for d in {(ROOT / "data"), (out_path.parent / "data")}:
            d.mkdir(parents=True, exist_ok=True)
            (d / fname).write_text(raw, encoding="utf-8")
    # v75: 처음에 보이지 않는 패널·접힌 표 본문을 data/frags/*.json 으로 내보낸다
    for fname, payload in FRAGS.items():
        raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        for d in {(ROOT / "data" / "frags"), (out_path.parent / "data" / "frags")}:
            d.mkdir(parents=True, exist_ok=True)
            (d / fname).write_text(raw, encoding="utf-8")
    # v76: 홈 인라인 JSON 세 덩어리(묶음·파인더·D-Day)를 data/*.json 으로 내보낸다
    for fname, raw in LAZY.items():
        for d in {(ROOT / "data"), (out_path.parent / "data")}:
            d.mkdir(parents=True, exist_ok=True)
            (d / fname).write_text(raw, encoding="utf-8")
    if LAZY:
        print(f"  · 지연 JSON {len(LAZY)}개 ({', '.join(f'{k} {len(v.encode())}B' for k, v in LAZY.items())})")
    if FRAGS:
        print(f"  · 지연 조각 {sum(len(v) for v in FRAGS.values())}개 "
              f"({', '.join(f'{k} {len(v)}' for k, v in FRAGS.items())})")
    (ROOT / "sitemap.xml").write_text(clean_site_urls(render_sitemap(data, courses)), encoding="utf-8")
    (ROOT / "assets").mkdir(parents=True, exist_ok=True)
    if HOME_JS:
        (ROOT / "assets" / "tp-home.js").write_text(HOME_JS + "\n", encoding="utf-8")
    if HOME_JS2:
        (ROOT / "assets" / "tp-home-search.js").write_text(HOME_JS2 + "\n", encoding="utf-8")
    # v75: 지연 조각 로더(원본은 content/frag.js)를 assets 로 내보낸다
    frag_src = ROOT / "content" / "frag.js"
    if frag_src.exists():
        (ROOT / "assets" / "tp-frag.js").write_text(frag_src.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"index.html 생성 완료 — 상품 {len(data['tours'])}개, 도시 {len(data['cities'])}곳, "
          f"코스 {len(courses['courses'])}개, 필수품 {len(essentials['products'])}개, {len(html) // 1024}KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
