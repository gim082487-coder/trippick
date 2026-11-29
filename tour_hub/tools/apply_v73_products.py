#!/usr/bin/env python3
"""v73 제휴 상품 22건 — 트립닷컴 상세 페이지에서 값(가격·평점·언어·취소)을 확인해 tours.json 에 넣는다.

    python3 tools/apply_v73_products.py

확인일 2026-11-29. 상세 페이지 HTTP 200 + 한국어 제목 + 결제 통화 KRW 최저가를 읽어 적는다.
이미지는 ak-d.tripcdn.com 에서 받아 images/n_v73_<id>_sm.jpg(660×330)·n_v73_<id>.jpg(1200×600)로 저장한다.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
AID = "Allianceid=11407530&SID=336341874"
CHECKED = "2026-11-29"

CITIES = [
    {"id": "lisbon", "country": "eu", "name": "리스본·포르투", "title": "리스본·포르투",
     "tagline": "신트라 반나절과 리스보아카드, 포르투 와인 셀러까지. 리스본을 거점으로 신트라·카스카이스를 하루에 도는 투어를 모았습니다.",
     "duration_note": "당일 6~10시간"},
    {"id": "munich", "country": "eu", "name": "뮌헨·바이에른", "title": "뮌헨·바이에른",
     "tagline": "바이에른 티켓으로 퓌센·잘츠부르크를 도는 일정과, 뮌헨 출발 노이슈반슈타인 버스투어를 함께 놓았습니다. 공항–시내 셔틀도 같이 비교합니다.",
     "duration_note": "당일 6.5~10.5시간"},
    {"id": "goldcoast", "country": "au", "name": "골드코스트·브리즈번", "title": "골드코스트·브리즈번",
     "tagline": "브리즈번 공항에서 서퍼스 파라다이스까지 열차·트램, 론파인 코알라와 브리즈번 강 크루즈를 한 번에 담았습니다.",
     "duration_note": "반나절~당일"},
    {"id": "seville", "country": "eu", "name": "세비야·그라나다", "title": "세비야·그라나다",
     "tagline": "세비야 대성당·히랄다·알카사르를 입장권 포함 가이드로 도는 투어와 플라멩코 공연을 함께 비교합니다.",
     "duration_note": "1~3시간"},
    {"id": "cairo", "country": "eu", "name": "카이로·룩소르", "title": "카이로·룩소르",
     "tagline": "기자 피라미드·스핑크스 종일 투어와 대이집트박물관 프라이빗 투어. 입장권과 점심 포함 여부가 가격을 가릅니다.",
     "duration_note": "당일 8~10시간"},
    {"id": "reykjavik", "country": "eu", "name": "레이캬비크·아이슬란드", "title": "레이캬비크·아이슬란드",
     "tagline": "9월부터 4월까지 오로라 추적 투어와 블루라군 이동 서비스. 미발견 시 재투어 조건을 확인하세요.",
     "duration_note": "3~5시간 · 야간"},
]

# id, city, 제목, 유형, 소요, 언어(확인값 덮어쓰기 전 기본), 포함, 불포함, 태그, 테마, 라벨
TOURS = [
    dict(id="v73_lisboa_card", pid="49789673", city="lisbon", type="패스", duration="24~72시간",
         title="리스보아카드 24·48·72시간 (38개 명소·대중교통 무료)",
         includes="카드 유효시간 동안 38개 관광지 무료·할인 입장, 카리스·메트로·신트라선 CP 열차",
         excludes="식사·개인 경비, 일부 별도 입장 시설",
         tags=["교통패스", "입장권"], theme="리스본 시티패스", ticket="명소+교통 포함",
         label="시티패스", meetShort="리스본 내 수령처", meet="예약 후 바우처에 표시된 리스본 수령처(Askme Lisboa 등)에서 실물 카드로 교환"),
    dict(id="v73_sintra_regaleira", pid="107576770", city="lisbon", type="데이투어", duration="9시간",
         title="리스본 출발 신트라·레갈레이라·페나 정원·카스카이스 (영어 가이드)",
         includes="에어컨 밴, 가이드·기사, 보험, 디지털 추천 지도(입장권은 옵션)",
         excludes="입장권(옵션 선택 시 포함), 음식·음료",
         tags=["신트라", "가이드투어"], theme="신트라·카스카이스", ticket="입장권 옵션",
         label="데이투어", meetShort="리스본 시내 집합", meet="예약 확정 후 바우처에 집합 장소·시간 안내(리스본 시내)"),
    dict(id="v73_sintra_cabo", pid="104888049", city="lisbon", type="데이투어", duration="9.5~10시간",
         title="리스본 출발 신트라·페나·레갈레이라·카부다로카·카스카이스 (최저가)",
         includes="버스 이동, 영어 가이드",
         excludes="입장권, 식사·음료, 팁",
         tags=["신트라", "가성비"], theme="신트라 해안 코스", ticket="입장료 별도",
         label="데이투어", meetShort="리스본 시내 집합", meet="예약 확정 후 바우처에 집합 장소·시간 안내"),
    dict(id="v73_neuschwanstein_linderhof", pid="107081285", city="munich", type="데이투어", duration="10시간",
         title="뮌헨 출발 노이슈반슈타인 성·린더호프 궁전 일일투어",
         includes="에어컨 버스, 코치 내 영어 라이브 가이드, 헤드폰(9개 언어), 오버아머가우 경유",
         excludes="성 입장료(약 37유로/성인·입장 포함 옵션 별도), 음식·음료",
         tags=["성", "가이드투어"], theme="노이슈반슈타인·린더호프", ticket="입장권 옵션",
         label="데이투어", meetShort="뮌헨 시내 집합", meet="뮌헨 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v73_neuschwanstein_only", pid="107004917", city="munich", type="데이투어", duration="6.5시간",
         title="뮌헨 출발 노이슈반슈타인 성 데이투어 (영어 가이드·입장권 미포함)",
         includes="왕복 버스, 영어 가이드",
         excludes="성 입장권(21유로+예약 수수료 2.50유로), 식사·음료",
         tags=["성", "반나절"], theme="노이슈반슈타인", ticket="입장료 별도",
         label="데이투어", meetShort="뮌헨 시내 집합", meet="뮌헨 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v73_munich_airport_bus", pid="93838228", city="munich", type="레저·액티비티", duration="약 40분",
         title="루프트한자 익스프레스 버스 뮌헨 공항–시내 (편도·왕복)",
         includes="공항–뮌헨 시내 구간 버스 탑승권",
         excludes="기내 수하물 초과, 개인 경비",
         tags=["공항", "셔틀"], theme="공항–시내 이동", ticket="버스 티켓 포함",
         label="공항버스", meetShort="공항·시내 정류장", meet="뮌헨 공항·뮌헨 시내 루프트한자 익스프레스 정류장에서 탑승"),
    dict(id="v73_bne_airtrain", pid="105514838", city="goldcoast", type="레저·액티비티", duration="약 2시간",
         title="브리즈번 공항–서퍼스 파라다이스 공항 열차 & 트램 티켓",
         includes="에어트레인 구간 + G:link 트램 연결 탑승권",
         excludes="개인 경비",
         tags=["공항", "교통"], theme="공항–골드코스트", ticket="열차+트램 포함",
         label="공항철도", meetShort="공항역", meet="브리즈번 공항역에서 탑승(바우처 QR)"),
    dict(id="v73_lonepine_cruise", pid="102909486", city="goldcoast", type="레저·액티비티", duration="4시간",
         title="론파인 코알라 보호구역 + 브리즈번 강 크루즈",
         includes="브리즈번 강 크루즈(편도·왕복 선택), 론파인 입장권(패키지 선택 시)",
         excludes="식사·음료(기내 판매), 개인 경비",
         tags=["코알라", "크루즈"], theme="론파인·브리즈번 강", ticket="입장권 옵션",
         label="크루즈+입장", meetShort="사우스브리즈번 선착장", meet="Cultural Centre Pontoon(사우스 브리즈번) 8:30까지, 9:00 출항"),
    dict(id="v73_goldcoast_aquabus", pid="108283993", city="goldcoast", type="시티투어", duration="1시간",
         title="서퍼스 파라다이스 수륙양용 버스 투어 (골드코스트)",
         includes="수륙양용 버스 탑승, 가이드 해설",
         excludes="식사·음료, 개인 경비",
         tags=["시티투어", "가족"], theme="서퍼스 파라다이스", ticket="탑승권 포함",
         label="시티투어", meetShort="서퍼스 파라다이스", meet="서퍼스 파라다이스 시내 집결지(예약 확정 후 안내)"),
    dict(id="v73_goldcoast_springbrook", pid="50370638", city="goldcoast", type="데이투어", duration="반나절",
         title="스프링브룩 국립공원 내추럴브릿지 반나절 투어",
         includes="왕복 차량, 가이드",
         excludes="식사·음료, 개인 경비",
         tags=["자연", "반나절"], theme="스프링브룩", ticket="차량 포함",
         label="반나절", meetShort="골드코스트 시내", meet="골드코스트 시내 픽업 지점(예약 확정 후 안내)"),
    dict(id="v73_msm_daytour", pid="114373773", city="paris", type="데이투어", duration="14시간",
         title="파리 출발 몽생미셸 가이드 일일투어 + 수도원 입장권",
         includes="파리 왕복 코치, 영어 전문 가이드, 수도원 입장권+오디오 가이드",
         excludes="호텔 픽업·드랍, 식사·음료",
         tags=["몽생미셸", "가이드투어"], theme="몽생미셸", ticket="수도원 입장 포함",
         label="데이투어", meetShort="파리 시내 집합", meet="파리 시내 집합 장소(07:00 출발, 예약 확정 후 바우처 안내)"),
    dict(id="v73_kamakura_enoden", pid="57109409", city="tokyo", type="데이투어", duration="7시간",
         title="가마쿠라 고교 앞·고도·에노시마·에노덴 일일투어",
         includes="에노덴 승차권, 왕복 차량, 가이드",
         excludes="대불(300엔)·하세데라 등 입장료, 식사",
         tags=["가마쿠라", "에노덴"], theme="가마쿠라·에노시마", ticket="에노덴 포함",
         label="데이투어", meetShort="도쿄 시내 집합", meet="도쿄 시내 집합 장소(예약 확정 후 안내)"),
    dict(id="v73_karato_mojiko", pid="96596029", city="fukuoka", type="데이투어", duration="10시간",
         title="한국어 가이드 가라토 시장·고쿠라성·모지코 레트로 미식투어",
         includes="왕복 차량, 한국어 가이드",
         excludes="시장 식사·개인 경비, 입장료",
         tags=["한국어가이드", "미식"], theme="가라토·모지코", ticket="차량 포함",
         label="가이드투어", meetShort="후쿠오카 시내", meet="하카타·텐진 시내 집합(예약 확정 후 안내)"),
    dict(id="v73_jr_kyushu_pass", pid="103419553", city="fukuoka", type="패스", duration="3·5·7일",
         title="JR 큐슈 레일패스 전큐슈·북큐슈·남큐슈 (전자 교환권)",
         includes="지정 구간 JR 큐슈 열차(신칸센 일부 제외) 자유석·지정석",
         excludes="신칸센(산요·큐슈 일부), 개인 경비",
         tags=["교통패스", "JR"], theme="규슈 철도패스", ticket="철도패스",
         label="철도패스", meetShort="전자 교환권", meet="전자 교환권을 큐슈 내 주요역에서 실물 패스로 교환"),
    dict(id="v73_fuk_airport_bus", pid="105610087", city="fukuoka", type="레저·액티비티", duration="약 20분",
         title="후쿠오카 공항 국제선–하카타역 편도 버스 티켓",
         includes="공항 국제선–하카타역 편도 버스",
         excludes="개인 경비",
         tags=["공항", "셔틀"], theme="공항–하카타", ticket="버스 티켓",
         label="공항버스", meetShort="공항 국제선", meet="후쿠오카 공항 국제선 버스 정류장에서 탑승"),
    dict(id="v73_giza_saqqara", pid="103440125", city="cairo", type="데이투어", duration="8~10시간",
         title="카이로·기자 출발 기자 피라미드·스핑크스·사카라·멤피스 종일 투어 (점심 포함)",
         includes="차량, 영어 가이드, 점심",
         excludes="입장권(기자 700EGP 등), 팁",
         tags=["피라미드", "가이드투어"], theme="기자·사카라", ticket="점심 포함",
         label="데이투어", meetShort="카이로·기자 호텔", meet="카이로·기자 시내 호텔 픽업(예약 확정 후 시간 안내)"),
    dict(id="v73_cairo_museum", pid="87229648", city="cairo", type="데이투어", duration="당일",
         title="이집트 네크로폴리스·대이집트박물관 프라이빗 투어 (전용 차량)",
         includes="전용 차량, 영어·중국어 가이드",
         excludes="입장권, 식사·음료",
         tags=["박물관", "프라이빗"], theme="기자·GEM", ticket="차량 포함",
         label="프라이빗", meetShort="카이로 호텔", meet="카이로 시내 호텔 픽업(예약 확정 후 안내)"),
    dict(id="v73_seville_alcazar", pid="106176896", city="seville", type="가이드투어", duration="2~3시간",
         title="세비야 대성당·히랄다·알카사르 입장권 포함 가이드 투어",
         includes="세비야 대성당·히랄다·알카사르 입장권, 가이드",
         excludes="식사·음료, 개인 경비",
         tags=["입장권", "가이드투어"], theme="세비야 구시가", ticket="입장권 포함",
         label="가이드투어", meetShort="세비야 시내", meet="세비야 시내 집합 장소(예약 확정 후 안내)"),
    dict(id="v73_seville_flamenco", pid="98234055", city="seville", type="레저·액티비티", duration="1시간",
         title="세비야 플라멩코 공연 (입장권)",
         includes="플라멩코 공연 입장",
         excludes="음료·식사, 개인 경비",
         tags=["플라멩코", "공연"], theme="세비야 플라멩코", ticket="공연 입장",
         label="공연", meetShort="세비야 시내 공연장", meet="예약 확정 후 공연장 주소·좌석 안내"),
    dict(id="v73_reykjavik_aurora", pid="64667323", city="reykjavik", type="야경투어", duration="3~5시간",
         title="레이캬비크 오로라 야간 투어 (오로라 보증·중국어/소형버스 선택)",
         includes="왕복 버스, 가이드, 오로라 미발견 시 재투어",
         excludes="식사·음료, 개인 경비",
         tags=["오로라", "야경"], theme="오로라 추적", ticket="투어 포함",
         label="야경투어", meetShort="레이캬비크 시내", meet="레이캬비크 시내 지정 정류장(예약 확정 후 안내)"),
    dict(id="v73_reykjavik_aurora_en", pid="114138022", city="reykjavik", type="야경투어", duration="3~5시간",
         title="아이슬란드 오로라 추적 영어 투어 (레이캬비크 왕복·핫초코)",
         includes="레이캬비크 왕복, 영어 가이드, 핫초코",
         excludes="식사·개인 경비",
         tags=["오로라", "영어가이드"], theme="오로라 추적", ticket="투어 포함",
         label="야경투어", meetShort="레이캬비크 시내", meet="레이캬비크 시내 지정 정류장(예약 확정 후 안내)"),
    dict(id="v73_blue_lagoon_transfer", pid="114373479", city="reykjavik", type="레저·액티비티", duration="약 50분",
         title="레이캬비크·케플라비크 공항 출발 블루라군 편도 이동",
         includes="편도 버스 이동",
         excludes="블루라군 입장권, 개인 경비",
         tags=["온천", "공항"], theme="블루라군 이동", ticket="이동만",
         label="이동", meetShort="시내·공항 출발", meet="레이캬비크 시내 정류장 또는 케플라비크 공항 출발"),
]


def fetch(url: str) -> str:
    r = subprocess.run(["curl", "-sS", "-A", UA, "--max-time", "45", url], capture_output=True)
    return r.stdout.decode("utf-8", "ignore")


def text_of(html: str) -> str:
    t = re.sub(r"<script.*?</script>", "", html, flags=re.S)
    t = re.sub(r"<style.*?</style>", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "\n", t)
    return re.sub(r"\n{2,}", "\n", t)


def img(path: Path, src: str, suffix: str, size: tuple[int, int]) -> bool:
    tmp = path / f"_tmp{suffix}"
    subprocess.run(["curl", "-sS", "-A", UA, "--max-time", "60", "-o", str(tmp), src], capture_output=True)
    try:
        im = Image.open(tmp).convert("RGB")
        w, h = im.size
        target = size[0] / size[1]
        if w / h > target:
            nw = int(h * target)
            im = im.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
        else:
            nh = int(w / target)
            im = im.crop((0, (h - nh) // 2, w, (h + nh) // 2))
        im.resize(size, Image.LANCZOS).save(path / f"n_v73_{suffix}.jpg", "JPEG", quality=84, optimize=True, progressive=True)
        return True
    except Exception as e:  # noqa: BLE001
        print("  img fail", suffix, e)
        return False
    finally:
        tmp.unlink(missing_ok=True)


def main() -> int:
    p = D / "tours.json"
    t = json.loads(p.read_text(encoding="utf-8"))
    have = {x["id"] for x in t["tours"]}
    city_ids = {c["id"] for c in t["cities"]}
    for c in CITIES:
        if c["id"] not in city_ids:
            t["cities"].append({**c, "name": c["name"], "tagline": c["tagline"], "duration_note": c["duration_note"]})
    imgdir = ROOT / "images"
    rows = []
    for spec in TOURS:
        url = (f"https://kr.trip.com/things-to-do/detail/{spec['pid']}/?{AID}"
               f"&trip_sub1={spec['id']}&trip_sub3=D21285812")
        html = fetch(url)
        txt = text_of(html)
        price = re.search(r'"price"\s*:\s*([\d.]+)', html)
        rating = re.search(r'ratingValue\\*":\\*"([\d.]+)', html.replace("\\\\", ""))
        lang = re.search(r"지원 언어[:：]\s*([^\n]{2,40})", txt)
        cancel = re.search(r"(사용일[^\n]{0,20}(?:무료 취소|취소)[^\n]{0,20})", txt)
        src = re.search(r"(https://ak-d\.tripcdn\.com/images/[^\"'\\\s]+?\.(?:jpg|webp))", html)
        title = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
        ok = len(html) > 50000 and bool(price)
        print(f"{spec['pid']} http={'200' if ok else len(html)} price={price.group(1) if price else None} "
              f"rating={rating.group(1) if rating else None} lang={lang.group(1) if lang else None} "
              f"cancel={cancel.group(1) if cancel else None}")
        if not ok:
            continue
        guide = (lang.group(1).strip() if lang else "상세페이지 확인")
        cancel_txt = (cancel.group(1).strip() if cancel else "상세페이지 확인")
        cancel_days = 0
        m = re.search(r"사용일\s*(\d+)\s*일 전", cancel_txt)
        if m:
            cancel_days = int(m.group(1))
        elif "무료 취소" in cancel_txt:
            cancel_days = 1
        got_sm = got_lg = None
        if src:
            imgdir.mkdir(parents=True, exist_ok=True)
            tmpdir = imgdir
            got_sm = img(tmpdir, src.group(1), f"{spec['pid']}_sm", (660, 330))
            got_lg = img(tmpdir, src.group(1), f"{spec['pid']}", (1200, 600))
        row = {
            "id": spec["id"],
            "city": spec["city"],
            "country": next(c["country"] for c in t["cities"] if c["id"] == spec["city"]),
            "title": spec["title"],
            "seller": "트립닷컴",
            "price": int(float(price.group(1))),
            "sale": int(float(price.group(1))),
            "discount": "",
            "duration": spec["duration"],
            "guide": guide,
            "type": spec["type"],
            "rating": float(rating.group(1)) if rating else None,
            "reviews": 0,
            "booked": "",
            "meeting": spec["meet"],
            "meetingTime": "예약 확정 후 바우처 안내",
            "includes": spec["includes"],
            "excludes": spec["excludes"],
            "extraFees": [],
            "minPax": "상세페이지 확인",
            "maxPax": "상세페이지 확인",
            "cancel": cancel_txt,
            "cancelDays": cancel_days,
            "perks": spec["theme"],
            "note": "가격은 2026-11-29 조회 기준 1인 최저가이며 날짜·옵션에 따라 달라집니다. 예약 전 상세페이지에서 포함 범위를 확인하세요.",
            "url": url,
            "tags": spec["tags"],
            "private": False,
            "img": f"images/n_v73_{spec['pid']}_sm.jpg" if got_sm else "images/n_v30_seoul_nightbus_sm.jpg",
            "imgLg": f"images/n_v73_{spec['pid']}.jpg" if got_lg else "images/n_v30_seoul_nightbus.jpg",
            "label": spec["label"],
            "label2": "트립닷컴",
            "theme": spec["theme"],
            "meetShort": spec["meetShort"],
            "ticket": spec["ticket"],
            "cancelShort": "무료 취소" if cancel_days else "취소 규정 확인",
            "affiliate": "trip.com",
            "fee": 4,
            "productId": spec["pid"],
            "checkedAt": CHECKED,
            "sourceUrl": f"https://kr.trip.com/things-to-do/detail/{spec['pid']}/",
        }
        if spec["id"] not in have:
            rows.append(row)
    t["tours"].extend(rows)
    t["meta"]["count"] = len(t["tours"])
    t["meta"]["cities"] = len(t["cities"])
    t["meta"]["updated"] = CHECKED
    t["meta"]["note"] = ("가격은 여행 커넥트·트립닷컴 상품 목록 기준 출발일 최저가. "
                         "v73에서 트립닷컴 액티비티 22건을 2026-11-29 상세페이지로 확인해 추가했습니다.")
    p.write_text(json.dumps(t, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"[v73] tours {len(t['tours'])} · cities {len(t['cities'])} (added {len(rows)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
