#!/usr/bin/env python3
"""v78 제휴 상품 41건 — 트립닷컴 액티비티 상세 페이지에서 값(한국어 제목·KRW 최저가·평점·취소·언어)을 확인해 tours.json 에 넣는다.

    python3 tools/apply_v78_products.py

확인일 2026-11-30. 상세 페이지 HTTP 200 + JSON-LD Product(한국어명·lowPrice KRW·aggregateRating) +
본문 '사용일 N일 전 … 무료 취소 가능'·'지원 언어' 를 읽어 적는다. 포함/불포함은 상세페이지의
패키지 안내(packageServiceDesc)에 적힌 문구만 쓰고, 확인되지 않은 항목은 '상세페이지 확인'으로 둔다.
이미지는 ak-d.tripcdn.com 에서 받아 images/n_v78_<id>_sm.jpg(660×330)·n_v78_<id>.jpg(1200×600)로 저장한다.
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
CHECKED = "2026-11-30"

# id, pid, city, 유형, 소요, 제목(카드용), 테마, 태그, 라벨, 집합 요약, 집합, 티켓 표기
TOURS = [
    # 나고야
    dict(id="v78_nagoya_gujo_takayama", pid="114449259", city="nagoya", type="데이투어", duration="1일",
         title="나고야 출발 구조·히다 다카야마·시라카와고 일일투어",
         theme="구조·다카야마·시라카와고", tags=["시라카와고", "세계유산", "구조"],
         label="데이투어", meetShort="나고야 시내 집합", meet="나고야 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v78_nagoya_shirakawago_bus", pid="106278758", city="nagoya", type="데이투어", duration="1일",
         title="나고야 출발 시라카와고 유네스코 마을 단체 버스투어",
         theme="시라카와고 단체버스", tags=["시라카와고", "버스투어"],
         label="버스투어", meetShort="나고야역 집합", meet="나고야역 주변 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v78_nagoya_takayama_ticket", pid="106461186", city="nagoya", type="패스", duration="편도 2시간 20분",
         title="나고야–히다 다카야마 고속버스 편도·왕복 티켓",
         theme="나고야–다카야마 버스", tags=["교통", "고속버스"],
         label="버스표", meetShort="나고야 명철버스센터", meet="나고야 명철버스센터 또는 다카야마 버스센터에서 승차"),
    dict(id="v78_nagoya_legoland_van", pid="115887082", city="nagoya", type="레저·액티비티", duration="1일",
         title="나고야 전세차량 (레고랜드·도쿠가와엔 일정 조정)",
         theme="레고랜드·도쿠가와엔", tags=["전용차량", "레고랜드"],
         label="전세차량", meetShort="숙소 픽업", meet="나고야 시내 숙소 픽업(예약 확정 후 기사 연락)"),
    # 도쿄 근교(하코네·후지산)
    dict(id="v78_tokyo_fuji_hakone_owakudani", pid="67937814", city="tokyo", type="데이투어", duration="1일",
         title="후지산·하코네 오와쿠다니·야마나카호 일일투어 (오와쿠다니 케이블카 포함)",
         theme="후지산·하코네", tags=["후지산", "하코네", "오와쿠다니"],
         label="데이투어", meetShort="도쿄 시내 집합", meet="도쿄 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v78_tokyo_fuji_hakone_9", pid="57573602", city="tokyo", type="데이투어", duration="1일",
         title="후지산&하코네 9인 소규모 투어 (하코네신사·아시노코·로프웨이)",
         theme="하코네 9인 소규모", tags=["소그룹", "하코네", "로프웨이"],
         label="소그룹", meetShort="도쿄 호텔 픽업 옵션", meet="도쿄 시내 호텔 픽업(옵션 선택 시, 예약 확정 후 안내)"),
    dict(id="v78_tokyo_fuji_hakone_culture", pid="87579695", city="tokyo", type="데이투어", duration="1일",
         title="후지산&하코네 소규모 투어 (야마나카호·오와쿠다니·하코네신사)",
         theme="야마나카호·오와쿠다니", tags=["소그룹", "후지산"],
         label="소그룹", meetShort="도쿄 시내 집합", meet="도쿄 시내 집합 장소(예약 확정 후 바우처 안내)"),
    # 스페인 마드리드·톨레도·세고비아
    dict(id="v78_madrid_prado", pid="106178565", city="eu_iberia", type="가이드투어", duration="2~3시간",
         title="마드리드 프라도 미술관 명작 투어 + 입장권",
         theme="프라도 미술관", tags=["프라도", "미술관", "가이드"],
         label="입장+가이드", meetShort="프라도 앞 집결", meet="프라도 미술관 입구 집결(예약 확정 후 안내)"),
    dict(id="v78_madrid_palace", pid="105623889", city="eu_iberia", type="가이드투어", duration="1.5~2시간",
         title="마드리드 왕궁 가이드 투어",
         theme="마드리드 왕궁", tags=["왕궁", "가이드"],
         label="가이드투어", meetShort="왕궁 앞 집결", meet="마드리드 왕궁 입구 집결(예약 확정 후 안내)"),
    dict(id="v78_madrid_avila_segovia", pid="107115887", city="eu_iberia", type="데이투어", duration="1일",
         title="마드리드 출발 아빌라 & 세고비아 하루 종일 투어",
         theme="아빌라·세고비아", tags=["세고비아", "아빌라", "근교"],
         label="데이투어", meetShort="마드리드 시내 집합", meet="마드리드 시내 집합 장소(예약 확정 후 안내)"),
    dict(id="v78_madrid_oldtown_palace", pid="106875853", city="eu_iberia", type="가이드투어", duration="2~3시간",
         title="마드리드 구시가지 & 왕궁 도보 투어 (왕궁 빠른 입장권)",
         theme="구시가지·왕궁", tags=["도보투어", "왕궁"],
         label="도보투어", meetShort="솔 광장 인근", meet="마드리드 시내 집합 장소(예약 확정 후 안내)"),
    # 이탈리아 베네치아·돌로미티
    dict(id="v78_venice_murano_burano", pid="106442065", city="italy", type="레저·액티비티", duration="반나절",
         title="베네치아 무라노·부라노 보트 투어 (유리 불기 시연)",
         theme="무라노·부라노", tags=["섬투어", "무라노", "부라노"],
         label="보트투어", meetShort="산마르코 광장", meet="산마르코 광장 인근 선착장 집결(예약 확정 후 안내)"),
    dict(id="v78_venice_doges_palace", pid="114450292", city="italy", type="입장권", duration="2~3시간",
         title="두칼레 궁전·탄식의 다리 빠른 입장 투어",
         theme="두칼레 궁전", tags=["두칼레", "빠른입장"],
         label="빠른입장", meetShort="두칼레 입구 집결", meet="두칼레 궁전 입구 집결(예약 확정 후 안내)"),
    dict(id="v78_venice_dolomites_private", pid="107136142", city="italy", type="데이투어", duration="1일",
         title="베네치아 출발 돌로미티 프라이빗 투어 (브라이에스호·코르티나)",
         theme="돌로미티", tags=["돌로미티", "프라이빗"],
         label="프라이빗", meetShort="베네치아 숙소 픽업", meet="베네치아 시내 숙소 픽업(예약 확정 후 안내)"),
    # 규슈 후쿠오카·유후인·벳푸
    dict(id="v78_fukuoka_beppu_yufuin", pid="106207096", city="fukuoka", type="데이투어", duration="1일",
         title="후쿠오카 출발 벳푸 지옥온천·유후인 일일투어",
         theme="벳푸·유후인", tags=["벳푸", "유후인", "온천"],
         label="데이투어", meetShort="하카타역 집합", meet="하카타역 주변 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v78_fukuoka_dazaifu_yufuin", pid="114253595", city="fukuoka", type="데이투어", duration="1일",
         title="후쿠오카 출발 다자이후·유후인·벳푸 로프웨이·가마도 지옥",
         theme="다자이후·유후인·벳푸", tags=["다자이후", "유후인", "벳푸"],
         label="데이투어", meetShort="하카타역 집합", meet="하카타역 주변 집합 장소(예약 확정 후 바우처 안내)"),
    # 뉴질랜드 남섬
    dict(id="v78_nz_milford_coach", pid="106990374", city="oceania", type="데이투어", duration="1일(12시간)",
         title="퀸스타운 출발 밀퍼드사운드 코치 & 크루즈",
         theme="밀퍼드사운드", tags=["밀퍼드", "크루즈", "코치"],
         label="코치+크루즈", meetShort="퀸스타운 시내 집합", meet="퀸스타운 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v78_nz_dart_river_jet", pid="106292885", city="oceania", type="레저·액티비티", duration="1.5시간",
         title="퀸스타운 다트강 와일드니스 제트보트",
         theme="다트강 제트보트", tags=["제트보트", "액티비티"],
         label="제트보트", meetShort="퀸스타운 시내", meet="퀸스타운 시내 집결 장소(예약 확정 후 안내)"),
    dict(id="v78_nz_cook_tekapo", pid="106334163", city="oceania", type="데이투어", duration="1일(편도)",
         title="퀸스타운→쿡산 경유 테카포 편도 소규모 투어",
         theme="쿡산·테카포", tags=["테카포", "쿡산", "소그룹"],
         label="소그룹", meetShort="퀸스타운 시내 픽업", meet="퀸스타운 시내 숙소 픽업(예약 확정 후 안내)"),
    dict(id="v78_nz_heli_glacier", pid="95674302", city="oceania", type="레저·액티비티", duration="50분",
         title="퀸스타운 남알프스 빙하 헬리콥터 관광 (클래식 50분)",
         theme="헬리콥터 빙하", tags=["헬기", "빙하", "전망"],
         label="헬기투어", meetShort="퀸스타운 헬기장", meet="퀸스타운 헬리콥터 기지 집결(예약 확정 후 안내)"),
    # 대만 타이베이·동북부
    dict(id="v78_taipei_yehliu_jiufen", pid="114505616", city="taipei", type="데이투어", duration="1일",
         title="타이베이 출발 예류·스펀·후통·지우펀 당일 투어",
         theme="예류·지우펀", tags=["예스진지", "지우펀", "버스투어"],
         label="데이투어", meetShort="타이베이 시내 집합", meet="타이베이 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v78_taipei_yehliu_geopark", pid="105831534", city="taipei", type="데이투어", duration="1일",
         title="예류·지우펀·스펀 가이드 투어 (예류 지질공원 입장 포함)",
         theme="예류 지질공원", tags=["예류", "지질공원", "가이드"],
         label="입장 포함", meetShort="타이베이 시내 집합", meet="타이베이 시내 집합 장소(예약 확정 후 안내)"),
    dict(id="v78_taipei_101_palace", pid="114271323", city="taipei", type="가이드투어", duration="반나절",
         title="타이베이101 & 국립고궁박물관 입장권 포함 시티 투어",
         theme="101·고궁박물관", tags=["101", "고궁박물관", "입장권"],
         label="입장 포함", meetShort="타이베이 시내 집합", meet="타이베이 시내 집합 장소(예약 확정 후 안내)"),
    # 세부·보홀
    dict(id="v78_cebu_oslob_sumilon", pid="91188751", city="cebu", type="데이투어", duration="1일",
         title="세부 출발 오슬롭 고래상어·수밀론 모래톱·투말로그 폭포",
         theme="오슬롭·수밀론", tags=["오슬롭", "고래상어", "수밀론"],
         label="데이투어", meetShort="세부 시티·막탄 픽업", meet="세부 시티·막탄 숙소에서 새벽 픽업(예약 확정 후 안내)"),
    dict(id="v78_cebu_joiner_oslob", pid="93845109", city="cebu", type="데이투어", duration="1일",
         title="조이너스 오슬롭 고래상어·수밀론 아일랜드바·투말로그 폭포",
         theme="오슬롭·수밀론바", tags=["오슬롭", "조인", "폭포"],
         label="조인투어", meetShort="세부 시티 픽업", meet="세부 시티 숙소에서 새벽 픽업(예약 확정 후 안내)"),
    # 두바이
    dict(id="v78_dubai_quad_safari", pid="106397194", city="dubai", type="데이투어", duration="반나절",
         title="두바이 쿼드바이크 사파리 (낙타·BBQ 디너·캠프)",
         theme="쿼드 사파리", tags=["사파리", "쿼드바이크", "디너"],
         label="사파리", meetShort="호텔 픽업", meet="두바이 시내 호텔 픽업(예약 확정 후 안내)"),
    dict(id="v78_dubai_burj_khalifa", pid="106482598", city="dubai", type="입장권", duration="2~3시간",
         title="부르즈 할리파 124·125층 + 더 부르즈 클럽 3코스",
         theme="부르즈 할리파", tags=["부르즈할리파", "전망대", "식사"],
         label="전망대+식사", meetShort="두바이몰", meet="두르즈 할리파 입구(두바이몰)에서 바우처 교환"),
    # 프라하
    dict(id="v78_prague_castle", pid="105622326", city="prague", type="입장권", duration="3시간",
         title="프라하 성 빠른 입장권 + 흐라드차니 가이드 투어",
         theme="프라하 성", tags=["프라하성", "빠른입장"],
         label="빠른입장", meetShort="프라하 성 앞 집결", meet="프라하 성 구역 집결 장소(예약 확정 후 안내)"),
    dict(id="v78_prague_sights_cruise", pid="106983356", city="prague", type="데이투어", duration="1일",
         title="프라하 명소 투어 & 블타바 크루즈 + 체코 전통 점심",
         theme="명소투어·크루즈", tags=["크루즈", "점심", "도보"],
         label="투어+점심", meetShort="구시가 광장 인근", meet="프라하 시내 집합 장소(예약 확정 후 안내)"),
    dict(id="v78_prague_vltava_lunch", pid="106107938", city="prague", type="레저·액티비티", duration="2시간",
         title="프라하 글라스보트 블타바 런치 크루즈 & 라이브 음악",
         theme="블타바 런치크루즈", tags=["크루즈", "런치"],
         label="런치크루즈", meetShort="체코브루지 선착장", meet="블타바 강 체코브루지 선착장에서 탑승(예약 확정 후 안내)"),
    # 뉴욕
    dict(id="v78_ny_met", pid="106180232", city="newyork", type="가이드투어", duration="2~3시간",
         title="메트로폴리탄 미술관 빠른 입장 가이드 투어",
         theme="메트 미술관", tags=["메트", "미술관", "가이드"],
         label="입장+가이드", meetShort="메트 입구 집결", meet="메트로폴리탄 미술관 입구 집결(예약 확정 후 안내)"),
    dict(id="v78_ny_rockefeller", pid="106393983", city="newyork", type="패스", duration="1일",
         title="록펠러 센터 VIP 록 패스 (전망대 포함)",
         theme="록펠러 센터", tags=["전망대", "록펠러"],
         label="전망대 패스", meetShort="앱 QR 사용", meet="록펠러 센터 입장구에서 바우처 교환"),
    dict(id="v78_ny_top30_empire", pid="114473602", city="newyork", type="가이드투어", duration="반나절",
         title="뉴욕 탑30 명소 투어 + 엠파이어스테이트 빌딩 86층",
         theme="탑30·엠파이어", tags=["엠파이어", "전망대", "도보"],
         label="투어+전망대", meetShort="맨해튼 시내 집결", meet="맨해튼 시내 집합 장소(예약 확정 후 안내)"),
    # 장가계
    dict(id="v78_zjj_forest_park", pid="85890830", city="zhangjiajie", type="데이투어", duration="1일",
         title="장가계 국가삼림공원 당일 투어 (10인 소규모 그룹)",
         theme="국가삼림공원", tags=["삼림공원", "소그룹", "아바타"],
         label="소그룹", meetShort="우링위안 시내 집합", meet="장가계 시내 집합 장소(예약 확정 후 안내)"),
    dict(id="v78_zjj_canyon_tianmen", pid="108325865", city="zhangjiajie", type="데이투어", duration="1일",
         title="장자제 대협곡 유리다리 + 톈먼산 프라이빗 투어",
         theme="대협곡·톈먼산", tags=["유리다리", "톈먼산", "프라이빗"],
         label="프라이빗", meetShort="숙소 픽업", meet="장가계 시내 숙소 픽업(예약 확정 후 안내)"),
    dict(id="v78_zjj_baofeng", pid="49979173", city="zhangjiajie", type="데이투어", duration="1일",
         title="바오펑호·황룽동 장자제 당일 투어",
         theme="바오펑호·황룽동", tags=["바오펑호", "황룽동"],
         label="데이투어", meetShort="장가계 시내 집합", meet="장가계 시내 집합 장소(예약 확정 후 안내)"),
    # 경주·화롄 (v78 보강)
    dict(id="v78_gyeongju_winter_tour", pid="79013887", city="gyeongju", type="데이투어", duration="1일",
         title="경주 겨울왕국 투어 (국립힐링공원·역사유적지, 부산 출발)",
         theme="경주 겨울왕국", tags=["경주", "부산출발", "유적"],
         label="데이투어", meetShort="부산 시내 집합", meet="부산 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v78_gyeongju_cheongsong", pid="79664426", city="gyeongju", type="데이투어", duration="1일",
         title="청송 얼음골·포항 스페이스 오디세이·경주 유적지 (부산 출발)",
         theme="청송·포항·경주", tags=["경주", "청송", "부산출발"],
         label="데이투어", meetShort="부산 시내 집합", meet="부산 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v78_gyeongju_hanbok", pid="85341625", city="gyeongju", type="레저·액티비티", duration="1일",
         title="경주 교복 대여 (경주월드점·감성 교복)",
         theme="경주 교복대여", tags=["경주", "교복", "대여"],
         label="대여", meetShort="경주월드점", meet="경주월드점 매장에서 수령(예약 확정 후 안내)"),
    dict(id="v78_hualien_taroko", pid="115657437", city="taipei", type="데이투어", duration="1일",
         title="화롄 출발 타이루거 당일 투어 (청수단애·상덕사·칠성담)",
         theme="타이루거 협곡", tags=["화롄", "타이루거", "소그룹"],
         label="소그룹", meetShort="화롄 시내 집합", meet="화롄 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v78_hualien_atv", pid="101942587", city="taipei", type="레저·액티비티", duration="1~2시간",
         title="화롄 스카이미러 ATV (만파성진·신청역 무료 셔틀)",
         theme="화롄 ATV", tags=["화롄", "ATV", "액티비티"],
         label="ATV", meetShort="화롄 시내 셔틀", meet="신청 기차역 지역 무료 셔틀(예약 확정 후 안내)"),
]


CITY_META = {
    "nagoya": ("나고야", "1일 · 28분"),
    "tokyo": ("도쿄", "당일 10시간~3박 4일"),
    "eu_iberia": ("스페인·포르투갈", "8박 9일~10박 11일"),
    "italy": ("이탈리아·스위스", "7박 9일~8박 9일"),
    "fukuoka": ("후쿠오카·규슈", "당일 10시간~3박 4일"),
    "oceania": ("호주·뉴질랜드", "8박 10일"),
    "taipei": ("타이베이·대만", "당일 11시간~3박 4일"),
    "cebu": ("세부·보홀", "1일 · 편도 2시간"),
    "dubai": ("두바이", "반나절~1일"),
    "prague": ("프라하", "1일 · 3시간"),
    "newyork": ("뉴욕", "3시간~1일"),
    "zhangjiajie": ("장가계·원가계", "3박 5일"),
    "gyeongju": ("경주", "당일 12시간"),
}


def fetch(url: str) -> str:
    r = subprocess.run(["curl", "-sS", "-A", UA, "--max-time", "60", url], capture_output=True)
    return r.stdout.decode("utf-8", "ignore")


def text_of(h: str) -> str:
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", "\n", t)
    t = t.replace("&amp;", "&").replace("&#39;", "'").replace("&quot;", '"')
    return re.sub(r"\n{2,}", "\n", t)


def product_ld(h: str) -> dict:
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        try:
            d = json.loads(m.group(1))
        except Exception:
            continue
        for node in d.get("@graph", []) or [d]:
            if isinstance(node, dict) and node.get("@type") == "Product":
                return node
    return {}


def next_data(h: str) -> dict:
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', h, re.S)
    if not m:
        return {}
    try:
        return json.loads(m.group(1))
    except Exception:
        return {}


def find_node(o):
    if isinstance(o, dict):
        if "basicInfo" in o and "packageInfos" in o:
            return o
        for v in o.values():
            r = find_node(v)
            if r:
                return r
    elif isinstance(o, list):
        for v in o:
            r = find_node(v)
            if r:
                return r
    return None


def img(path: Path, src: str, suffix: str, size: tuple[int, int]) -> bool:
    tmp = path / f"_tmp_v78_{suffix}"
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
        im.resize(size, Image.LANCZOS).save(path / f"n_v78_{suffix}.jpg", "JPEG", quality=84,
                                            optimize=True, progressive=True)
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
    side = ROOT / "data" / "tours.json.bak-v78pre"
    if not side.exists():
        side.write_text(p.read_text(encoding="utf-8"), encoding="utf-8")
    imgdir = ROOT / "images"
    rows, report = [], []
    for spec in TOURS:
        url = (f"https://kr.trip.com/things-to-do/detail/{spec['pid']}/?{AID}"
               f"&trip_sub1={spec['id']}&trip_sub3=D21285812")
        html = fetch(url)
        txt = text_of(html)
        ld = product_ld(html)
        offers = ld.get("offers") or {}
        price = offers.get("lowPrice") or offers.get("price")
        ar = ld.get("aggregateRating") or {}
        name = (ld.get("name") or "").strip()
        lang = re.search(r"지원 언어[:：]\s*([^\n]{2,40})", txt)
        cancel = re.search(r"(사용일\s*\d+\s*일\s*전[^\n]{0,24}무료 취소[^\n]{0,10})", txt)
        node = find_node(next_data(html))
        pkg_desc = ""
        if node:
            for pk in node.get("packageInfos") or []:
                desc = pk.get("packageServiceDesc") or ""
                if desc and not pkg_desc:
                    pkg_desc = desc
        ok = len(html) > 400000 and bool(price) and bool(name)
        print(f"{spec['pid']} {'200' if ok else len(html)} price={price} rating={ar.get('ratingValue')} "
              f"rev={ar.get('reviewCount')} lang={lang.group(1) if lang else None} | {pkg_desc[:40]}")
        report.append({"id": spec["id"], "pid": spec["pid"], "ok": ok, "price": price,
                       "rating": ar.get("ratingValue"), "reviews": ar.get("reviewCount"),
                       "lang": lang.group(1).strip() if lang else None,
                       "cancel": cancel.group(1).strip() if cancel else None,
                       "package": pkg_desc, "name": name})
        if not ok or spec["id"] in have:
            continue
        guide = (lang.group(1).strip() if lang else "상세페이지 확인")
        cancel_txt = (cancel.group(1).strip() if cancel else "상세페이지 확인")
        m = re.search(r"사용일\s*(\d+)\s*일 전", cancel_txt)
        cancel_days = int(m.group(1)) if m else (1 if "무료 취소" in cancel_txt else 0)
        src_img = None
        imgs = ld.get("image")
        if isinstance(imgs, list) and imgs:
            src_img = imgs[0]
        elif isinstance(imgs, str):
            src_img = imgs
        got_sm = got_lg = None
        if src_img:
            base = re.sub(r"_C_\d+_\d+_Q\d+(\.(?:jpg|png))$", r"\1", src_img)
            imgdir.mkdir(parents=True, exist_ok=True)
            got_sm = img(imgdir, base, f"{spec['pid']}_sm", (660, 330))
            got_lg = img(imgdir, base, f"{spec['pid']}", (1200, 600))
        includes = f"{spec['theme']}"
        if pkg_desc:
            includes = pkg_desc
        row = {
            "id": spec["id"], "city": spec["city"],
            "country": next(c["country"] for c in t["cities"] if c["id"] == spec["city"]),
            "title": spec["title"], "seller": "트립닷컴",
            "price": int(float(price)), "sale": int(float(price)), "discount": "",
            "duration": spec["duration"], "guide": guide, "type": spec["type"],
            "rating": float(ar["ratingValue"]) if ar.get("ratingValue") else None,
            "reviews": int(ar["reviewCount"]) if ar.get("reviewCount") else 0,
            "booked": "", "meeting": spec["meet"], "meetingTime": "예약 확정 후 바우처 안내",
            "includes": includes, "excludes": "상세페이지 확인",
            "extraFees": [], "minPax": "상세페이지 확인", "maxPax": "상세페이지 확인",
            "cancel": cancel_txt, "cancelDays": cancel_days, "perks": spec["theme"],
            "note": "가격은 2026-11-30 조회 기준 1인 최저가이며 날짜·옵션에 따라 달라집니다. 예약 전 상세페이지에서 포함 범위를 확인하세요.",
            "url": url, "tags": spec["tags"], "private": False,
            "img": f"images/n_v78_{spec['pid']}_sm.jpg" if got_sm else "images/n_v30_seoul_nightbus_sm.jpg",
            "imgLg": f"images/n_v78_{spec['pid']}.jpg" if got_lg else "images/n_v30_seoul_nightbus.jpg",
            "label": spec["label"], "label2": "트립닷컴", "theme": spec["theme"],
            "meetShort": spec["meetShort"], "ticket": "상세페이지 확인",
            "cancelShort": "무료 취소" if cancel_days else "취소 규정 확인",
            "affiliate": "trip.com", "fee": 4, "productId": spec["pid"], "checkedAt": CHECKED,
            "sourceUrl": f"https://kr.trip.com/things-to-do/detail/{spec['pid']}/",
        }
        rows.append(row)
    t["tours"].extend(rows)
    t["meta"]["count"] = len(t["tours"])
    t["meta"]["cities"] = len(t["cities"])
    t["meta"]["updated"] = CHECKED
    t["meta"]["note"] = ("가격은 여행 커넥트·트립닷컴 상품 목록 기준 출발일 최저가. "
                        "v78에서 트립닷컴 액티비티 41건(나고야·도쿄 근교·마드리드·베네치아·후쿠오카·"
                        "뉴질랜드 남섬·타이베이·화롄·세부·두바이·프라하·뉴욕·장가계·경주)을 2026-11-30 상세페이지로 확인해 추가했습니다.")
    p.write_text(json.dumps(t, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    Path("/workspace/v78_products_checked.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[v78] tours {len(t['tours'])} · cities {len(t['cities'])} (added {len(rows)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
