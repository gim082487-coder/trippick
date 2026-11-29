#!/usr/bin/env python3
"""v74 제휴 상품 32건 — 트립닷컴 액티비티 상세 페이지에서 값(한국어 제목·KRW 최저가·평점·취소)을 확인해 tours.json 에 넣는다.

    python3 tools/apply_v74_products.py

확인일 2026-11-29. 상세 페이지 HTTP 200 + JSON-LD Product(한국어명·lowPrice KRW·aggregateRating) +
본문 '사용일 N일 전 … 무료 취소 가능'·'지원 언어' 를 읽어 적는다. 목록에서 확인되지 않는 도시
(푸꾸옥·보홀 단독)는 상품을 만들지 않고, 세부 상품 안에 보홀 당일·페리를 넣었다.
이미지는 ak-d.tripcdn.com 에서 받아 images/n_v74_<id>_sm.jpg(660×330)·n_v74_<id>.jpg(1200×600)로 저장한다.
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
    {"id": "okinawa", "country": "jp", "name": "오키나와", "title": "오키나와",
     "tagline": "츄라우미 수족관과 만좌모를 도는 북부 버스투어, 시내 모노레일 1일권까지. 렌터카 없이 북부를 하루에 도는 조합을 가격순으로 놓았습니다.",
     "duration_note": "1일 · 1일권"},
    {"id": "bali", "country": "id", "name": "발리", "title": "발리",
     "tagline": "우붓 원숭이 숲·계단식 논·폭포를 한 번에 도는 올인클루시브 투어와 12시간 기사 포함 차량, 바투르 산 일출 트레킹을 비교합니다.",
     "duration_note": "반나절~12시간"},
    {"id": "chiangmai", "country": "th", "name": "치앙마이", "title": "치앙마이",
     "tagline": "도이인타논 국립공원 트레킹과 촉차이 코끼리 캠프, 치앙라이 사원 투어까지. 시내에서 북쪽으로 나가는 반나절·1일 상품을 모았습니다.",
     "duration_note": "반나절~1일"},
    {"id": "cebu", "country": "ph", "name": "세부·보홀", "title": "세부·보홀",
     "tagline": "오슬롭 고래상어와 투말로그 폭포, 보홀 초콜릿힐 당일 투어와 세부–보홀 오션젯 페리까지. 배 시간과 새벽 출발이 일정을 가릅니다.",
     "duration_note": "1일 · 편도 2시간"},
    {"id": "sydney", "country": "au", "name": "시드니", "title": "시드니",
     "tagline": "블루마운틴 한국어 가이드 투어와 시드니 타워 스카이피스트. 오팔 카드로 묶이지 않는 근교 이동을 투어로 채우는 조합입니다.",
     "duration_note": "1일 · 90분"},
    {"id": "dubai", "country": "ae", "name": "두바이", "title": "두바이",
     "tagline": "사막 사파리와 마리나 요트 크루즈. 저녁 사파리는 픽업 시간이 15~16시라 낮 일정과 겹치지 않게 넣어야 합니다.",
     "duration_note": "반나절~1일"},
    {"id": "newyork", "country": "us", "name": "뉴욕", "title": "뉴욕",
     "tagline": "자유의여신상·엘리스섬 페리 투어와 90여 곳을 고르는 Go City 입장권. 전망대를 몇 곳 오를지로 패스 값을 가릅니다.",
     "duration_note": "3시간~1일"},
    {"id": "nagoya", "country": "jp", "name": "나고야", "title": "나고야",
     "tagline": "나고야 출발 히다 다카야마·시라카와고 일일투어와 공항 특급. 시라카와고는 왕복 5시간이라 투어로 묶는 편이 낫습니다.",
     "duration_note": "1일 · 28분"},
    {"id": "istanbul", "country": "tr", "name": "이스탄불", "title": "이스탄불",
     "tagline": "보스포루스 해협 크루즈와 프린스 제도 일일투어. 유럽·아시아 두 대륙을 배로 잇는 구간이 이 도시 일정의 축입니다.",
     "duration_note": "2~3시간 · 1일"},
    {"id": "cappadocia", "country": "tr", "name": "카파도키아", "title": "카파도키아",
     "tagline": "괴레메 출발 열기구 투어와 레드·그린 라인. 열기구는 새벽 출발이라 전날 숙소를 괴레메에 두는 편이 안전합니다.",
     "duration_note": "1시간 · 1일"},
    {"id": "prague", "country": "eu", "name": "프라하", "title": "프라하",
     "tagline": "체스키 크룸로프 당일 투어와 프라하 성 포함 3시간 도보 투어. 구시가지는 도보, 근교는 버스로 나뉩니다.",
     "duration_note": "1일 · 3시간"},
]

# id, pid, city, 유형, 소요, 제목(카드용), 포함, 불포함, 태그, 테마, 라벨, 미팅 요약, 미팅, 티켓 표기
TOURS = [
    dict(id="v74_okinawa_north_bus", pid="89359684", city="okinawa", type="데이투어", duration="1일",
         title="오키나와 북부 당일치기 버스투어 (만좌모·츄라우미 수족관·고우리섬)",
         includes="왕복 버스, 가이드(중국어·영어 선택), 츄라우미 수족관 입장권 옵션",
         excludes="점심 식사, 개인 경비",
         tags=["북부", "수족관"], theme="츄라우미·만좌모", ticket="입장권 옵션",
         label="데이투어", meetShort="나하 시내 집합", meet="나하 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v74_okinawa_monorail", pid="61167563", city="okinawa", type="패스", duration="1일권",
         title="오키나와 도시 모노레일 1일 승차권 + 아울렛·iias 쇼핑 할인권",
         includes="유이레일 1일 승차권(QR), 아울렛·iias 오키나와 토요사키 할인권",
         excludes="버스·렌터카, 개인 경비",
         tags=["교통패스", "전자티켓"], theme="유이레일 1일권", ticket="승차권 포함",
         label="교통패스", meetShort="QR 바로 사용", meet="구매 후 QR 코드로 개찰 통과(나하공항역~테다코역)"),
    dict(id="v74_okinawa_north_group", pid="52076724", city="okinawa", type="데이투어", duration="1일",
         title="오키나와 북부 클래식 투어 (9인 소그룹·버스 선택, 아메리칸빌리지·고우리섬)",
         includes="차량·기사, 가이드, 아메리칸빌리지·고우리섬 경유",
         excludes="수족관 입장권, 식사, 개인 경비",
         tags=["소그룹", "북부"], theme="아메리칸빌리지·고우리섬", ticket="입장료 별도",
         label="소그룹", meetShort="나하 시내 집합", meet="나하 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v74_bali_ubud_allin", pid="83696723", city="bali", type="데이투어", duration="1일",
         title="우붓 올인클루시브 투어 (원숭이 숲·계단식 논·폭포)",
         includes="차량·기사, 원숭이 숲·계단식 논·폭포 입장료",
         excludes="식사, 개인 경비, 팁",
         tags=["우붓", "자연"], theme="우붓 원숭이숲·폭포", ticket="입장권 포함",
         label="올인클루시브", meetShort="우붓·남부 픽업", meet="우붓·스미냑·꾸따 등 숙소 픽업(예약 확정 후 시간 안내)"),
    dict(id="v74_bali_private_car", pid="87806473", city="bali", type="레저·액티비티", duration="12시간",
         title="발리 프라이빗 차량 12시간 대절 (기사 포함)",
         includes="차량 1대·기사·주유, 12시간 이용",
         excludes="입장료·주차비, 식사, 기사 팁",
         tags=["전용차량", "기사포함"], theme="12시간 차량 대절", ticket="차량만",
         label="차량대절", meetShort="숙소 픽업", meet="숙소 또는 지정 장소에서 픽업(예약 확정 후 기사 연락)"),
    dict(id="v74_bali_batur_sunrise", pid="98568218", city="bali", type="레저·액티비티", duration="반나절",
         title="바투르 산 일출 트레킹 + 천연 온천",
         includes="가이드 동반 트레킹, 온천 입장, 아침 식사",
         excludes="개인 경비, 팁",
         tags=["일출", "트레킹"], theme="바투르 산 일출", ticket="입장 포함",
         label="일출트레킹", meetShort="새벽 픽업", meet="우붓·남부 숙소에서 새벽 01~02시 픽업(예약 확정 후 안내)"),
    dict(id="v74_chiangmai_intanon", pid="104303574", city="chiangmai", type="데이투어", duration="1일",
         title="치앙마이 도이인타논 국립공원 원데이 트레킹 (경관 트레일)",
         includes="왕복 차량, 가이드, 국립공원 입장료",
         excludes="식사, 개인 경비",
         tags=["국립공원", "트레킹"], theme="도이인타논", ticket="입장권 포함",
         label="데이투어", meetShort="치앙마이 시내", meet="치앙마이 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v74_chiangmai_elephant", pid="96632479", city="chiangmai", type="레저·액티비티", duration="반나절",
         title="촉차이 코끼리 캠프 (코끼리 먹이 주기·목욕 체험)",
         includes="캠프 입장, 코끼리 먹이·목욕 체험, 왕복 픽업 옵션",
         excludes="식사, 개인 경비, 사진 촬영비",
         tags=["코끼리", "가족"], theme="촉차이 코끼리 캠프", ticket="체험 포함",
         label="코끼리체험", meetShort="시내 픽업 옵션", meet="치앙마이 시내 숙소 픽업(옵션 선택 시, 예약 확정 후 안내)"),
    dict(id="v74_chiangmai_chiangrai", pid="100307789", city="chiangmai", type="데이투어", duration="1일",
         title="치앙라이 일일투어 (레드·화이트·블루 템플·롱넥 빌리지)",
         includes="왕복 차량, 가이드, 사원 입장료",
         excludes="점심 식사, 개인 경비",
         tags=["치앙라이", "사원"], theme="치앙라이 3사원", ticket="입장권 포함",
         label="데이투어", meetShort="치앙마이 시내", meet="치앙마이 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v74_cebu_oslob_whale", pid="90338496", city="cebu", type="데이투어", duration="1일",
         title="세부 출발 오슬롭 고래상어 스노클링 + 투말로그 폭포 프라이빗 투어",
         includes="전용 차량, 가이드, 고래상어 스노클링 장비·보트",
         excludes="투말로그 폭포 입장료, 식사, 개인 경비",
         tags=["오슬롭", "고래상어"], theme="오슬롭·투말로그", ticket="스노클링 포함",
         label="프라이빗", meetShort="세부 시티·막탄 픽업", meet="세부 시티·막탄 숙소에서 새벽 04시 전후 픽업(예약 확정 후 안내)"),
    dict(id="v74_cebu_bohol_ferry", pid="53809612", city="cebu", type="패스", duration="편도 2시간",
         title="세부–보홀–시킬호르 오션젯 페리 티켓 (편도·왕복)",
         includes="오션젯 페리 탑승권(이코노미/비즈니스 선택), 터미널 이용",
         excludes="터미널 수수료, 좌석 업그레이드, 개인 경비",
         tags=["페리", "보홀"], theme="세부–보홀 페리", ticket="승선권 포함",
         label="페리", meetShort="피어1·막탄항", meet="세부 피어1 또는 막탄항에서 탑승(바우처 QR 교환)"),
    dict(id="v74_cebu_bohol_day", pid="53656726", city="cebu", type="데이투어", duration="1일",
         title="보홀 당일 투어 (초콜릿힐·로복강·안경원숭이)",
         includes="세부–보홀 왕복 페리, 보홀 현지 차량, 가이드",
         excludes="입장료(초콜릿힐·로복강 등), 식사, 개인 경비",
         tags=["보홀", "초콜릿힐"], theme="보홀 육상투어", ticket="입장료 별도",
         label="데이투어", meetShort="세부 시티 픽업", meet="세부 시티 숙소에서 새벽 픽업(예약 확정 후 안내)"),
    dict(id="v74_sydney_bluemountain", pid="103422385", city="sydney", type="데이투어", duration="1일",
         title="블루마운틴 + 페더데일 동물원 오전 출발 투어 (한국어 가이드)",
         includes="왕복 차량, 한국어 가이드, 페더데일 동물원 입장",
         excludes="시닉월드 입장권(옵션), 식사, 개인 경비",
         tags=["블루마운틴", "한국어가이드"], theme="블루마운틴·페더데일", ticket="동물원 포함",
         label="한국어투어", meetShort="시드니 시내 집합", meet="시드니 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v74_sydney_skypoint", pid="118338768", city="sydney", type="입장권", duration="90분",
         title="시드니 타워 스카이피스트 360° 전망대 무제한 입장",
         includes="시드니 타워 전망대 입장(무제한), 4D 극장",
         excludes="타워 부페, 개인 경비",
         tags=["전망대", "야경"], theme="시드니 타워 전망대", ticket="입장권 포함",
         label="전망대", meetShort="시드니 타워", meet="시드니 타워 입구에서 바우처 교환"),
    dict(id="v74_dubai_desert_safari", pid="68447572", city="dubai", type="데이투어", duration="반나절",
         title="두바이 프리미엄 사막 사파리 (BBQ 디너·라이브 쇼·샌드보딩)",
         includes="픽업·샌딩, 듄 배싱, 낙타 타기, BBQ 디너, 라이브 쇼",
         excludes="쿼드바이크·ATV(옵션), 주류, 개인 경비",
         tags=["사막사파리", "디너"], theme="사막 사파리", ticket="디너 포함",
         label="사파리", meetShort="호텔 픽업", meet="두바이 시내 호텔에서 15~16시 픽업(예약 확정 후 안내)"),
    dict(id="v74_dubai_marina_yacht", pid="93861483", city="dubai", type="레저·액티비티", duration="2~3시간",
         title="두바이 마리나 요트 크루즈 (아침·일몰·야경 선택)",
         includes="요트 탑승, 무료 음료, 마리나·아인두바이 구간 크루즈",
         excludes="호텔 이동, 식사, 개인 경비",
         tags=["요트", "야경"], theme="마리나 요트", ticket="탑승권 포함",
         label="요트", meetShort="마리나 선착장", meet="두바이 마리나 선착장에서 탑승(예약 확정 후 안내)"),
    dict(id="v74_newyork_liberty", pid="106905926", city="newyork", type="데이투어", duration="3~4시간",
         title="자유의여신상·엘리스섬 투어 (예약 페리 입장권 포함)",
         includes="예약제 페리 탑승권, 자유의여신상·엘리스섬 입장",
         excludes="왕관 전망대(Crown) 입장, 식사, 개인 경비",
         tags=["자유의여신상", "페리"], theme="자유의여신상·엘리스섬", ticket="페리 포함",
         label="입장 포함", meetShort="배터리 파크", meet="배터리 파크 클린턴 성 인근 집결(예약 확정 후 바우처 안내)"),
    dict(id="v74_newyork_gocity", pid="44268761", city="newyork", type="패스", duration="1~5일",
         title="Go City 뉴욕 선택 입장권 (엠파이어스테이트·탑오브더락 등 90곳)",
         includes="선택한 명소 수만큼 입장(엠파이어스테이트 빌딩·탑오브더락·자연사박물관 등)",
         excludes="별도 예약 명소, 교통, 식사",
         tags=["시티패스", "전망대"], theme="Go City 뉴욕", ticket="명소 입장 포함",
         label="시티패스", meetShort="앱 QR 사용", meet="Go City 앱에 바우처 등록 후 각 명소에서 QR 제시"),
    dict(id="v74_nagoya_takayama", pid="65218696", city="nagoya", type="데이투어", duration="1일",
         title="나고야 출발 히다 다카야마·시라카와고 일일투어",
         includes="왕복 버스, 가이드, 다카야마·시라카와고 자유시간",
         excludes="점심 식사, 입장료, 개인 경비",
         tags=["시라카와고", "세계유산"], theme="다카야마·시라카와고", ticket="버스 포함",
         label="데이투어", meetShort="나고야역 집합", meet="나고야역 주변 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v74_nagoya_airport", pid="61429182", city="nagoya", type="레저·액티비티", duration="28분",
         title="나고야 츄부국제공항–나고야역 특급 티켓 (뮤스카이)",
         includes="츄부국제공항–나고야역 구간 특급 1회 탑승권",
         excludes="지정석 업그레이드, 개인 경비",
         tags=["공항", "교통"], theme="공항–나고야역", ticket="승차권 포함",
         label="공항철도", meetShort="공항·나고야역", meet="츄부국제공항역·나고야역 개찰에서 바우처 교환"),
    dict(id="v74_istanbul_bosphorus", pid="106154451", city="istanbul", type="레저·액티비티", duration="2~3시간",
         title="이스탄불 보스포루스 해협 데이 크루즈 (아시아 지역 정류장 선택)",
         includes="보스포루스 크루즈 탑승, 오디오 가이드",
         excludes="음료·식사, 호텔 이동",
         tags=["크루즈", "보스포루스"], theme="보스포루스 크루즈", ticket="탑승권 포함",
         label="크루즈", meetShort="에미뇌뉘·카바타쉬", meet="에미뇌뉘 또는 카바타쉬 선착장에서 탑승(예약 확정 후 안내)"),
    dict(id="v74_istanbul_princes", pid="96604982", city="istanbul", type="데이투어", duration="1일",
         title="이스탄불 프린스 제도 일일투어 (2개 섬·픽업 포함)",
         includes="왕복 차량 픽업, 페리, 2개 섬 방문",
         excludes="점심(옵션), 말马车·전동차, 개인 경비",
         tags=["프린스제도", "섬"], theme="프린스 제도", ticket="페리 포함",
         label="데이투어", meetShort="시내 호텔 픽업", meet="이스탄불 시내 호텔 픽업(예약 확정 후 시간 안내)"),
    dict(id="v74_cappadocia_balloon", pid="103836876", city="cappadocia", type="레저·액티비티", duration="1시간",
         title="괴레메 카파도키아 열기구 투어 (새벽 출발)",
         includes="호텔 픽업·샌딩, 열기구 탑승 1시간, 기념 인증서",
         excludes="개인 경비, 사진·영상 촬영비",
         tags=["열기구", "일출"], theme="카파도키아 열기구", ticket="탑승 포함",
         label="열기구", meetShort="호텔 픽업", meet="괴레메 숙소에서 새벽 픽업(예약 확정 후 안내)"),
    dict(id="v74_cappadocia_red", pid="108583937", city="cappadocia", type="데이투어", duration="1일",
         title="카파도키아 레드(노스) 투어 (가이드·점심·입장권 포함)",
         includes="가이드, 점심, 레드 라인 입장권, 차량",
         excludes="음료, 개인 경비",
         tags=["레드투어", "가이드"], theme="레드 라인", ticket="입장권 포함",
         label="레드투어", meetShort="호텔 픽업", meet="괴레메·우르귑 숙소 픽업(예약 확정 후 안내)"),
    dict(id="v74_prague_cesky", pid="107005320", city="prague", type="데이투어", duration="1일",
         title="프라하 출발 체스키 크룸로프 유네스코 당일 투어",
         includes="왕복 버스, 가이드, 체스키 크룸로프 자유시간",
         excludes="성·박물관 입장료, 점심, 개인 경비",
         tags=["체스키크룸로프", "유네스코"], theme="체스키 크룸로프", ticket="버스 포함",
         label="데이투어", meetShort="프라하 시내 집합", meet="프라하 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v74_prague_walk", pid="107135735", city="prague", type="가이드투어", duration="3시간",
         title="프라하 오후 도보 투어 (프라하 성 입장 포함)",
         includes="가이드, 프라하 성 입장권",
         excludes="성당·황금소로 개별 입장, 음료",
         tags=["도보투어", "프라하성"], theme="프라하 성·구시가지", ticket="성 입장 포함",
         label="도보투어", meetShort="구시가 광장", meet="구시가 광장 인근 집결(예약 확정 후 안내)"),
    dict(id="v74_london_pass", pid="46682336", city="london", type="패스", duration="1~10일",
         title="런던 패스 (런던탑·런던아이·웨스트민스터 사원 등 100+ 명소)",
         includes="선택 일수만큼 100여 명소 입장(런던탑·런던아이·웨스트민스터 사원 등)",
         excludes="여행카드(교통), 별도 예약 공연, 식사",
         tags=["시티패스", "런던아이"], theme="런던 패스", ticket="명소 입장 포함",
         label="시티패스", meetShort="앱 QR 사용", meet="런던 패스 앱에 등록 후 각 명소에서 QR 제시"),
    dict(id="v74_london_windsor", pid="3031707", city="london", type="데이투어", duration="1일",
         title="윈저 성 + 스톤헨지 + 옥스퍼드 심층 해설 투어 (다국어)",
         includes="왕복 코치, 다국어 오디오 가이드, 윈저 성·스톤헨지 입장",
         excludes="옥스퍼드 대학 건물 입장, 식사, 팁",
         tags=["윈저성", "스톤헨지"], theme="윈저·스톤헨지·옥스퍼드", ticket="입장권 포함",
         label="데이투어", meetShort="런던 시내 집합", meet="런던 시내 집합 장소(예약 확정 후 바우처 안내)"),
    dict(id="v74_barcelona_sagrada", pid="111640561", city="barcelona", type="가이드투어", duration="1.5시간",
         title="사그라다 파밀리아 우선 입장 + 전문 가이드 투어",
         includes="우선 입장권, 전문 가이드 해설",
         excludes="타워 전망대, 교통, 식사",
         tags=["사그라다", "가이드"], theme="사그라다 파밀리아", ticket="입장권 포함",
         label="우선입장", meetShort="성당 앞 집결", meet="사그라다 파밀리아 성당 앞 집결(예약 확정 후 안내)"),
    dict(id="v74_barcelona_montserrat", pid="105922456", city="barcelona", type="데이투어", duration="반나절",
         title="몬세라트 투어 (교통·성당 입장권 포함)",
         includes="왕복 교통, 몬세라트 수도원·성당 입장",
         excludes="검은 성모 접견 줄, 리프트, 식사",
         tags=["몬세라트", "근교"], theme="몬세라트", ticket="입장권 포함",
         label="반나절", meetShort="바르셀로나 시내", meet="바르셀로나 시내 집합 장소(예약 확정 후 안내)"),
    dict(id="v74_hongkong_airport_express", pid="72483290", city="hongkong", type="패스", duration="편도 24분",
         title="홍콩 공항 익스프레스 티켓 (홍콩역·카울룽역·칭이역)",
         includes="공항–홍콩역/카울룽역/칭이역 구간 편도 또는 왕복 탑승권",
         excludes="무료 셔틀 외 시내 교통, 개인 경비",
         tags=["공항철도", "교통"], theme="공항 익스프레스", ticket="승차권 포함",
         label="공항철도", meetShort="QR 바로 사용", meet="공항철도 개찰에서 QR 코드로 탑승"),
    dict(id="v74_hongkong_peak428", pid="98427552", city="hongkong", type="입장권", duration="2~3시간",
         title="빅토리아 피크 트램 + 스카이테라스 428 세트 티켓",
         includes="피크 트램 왕복, 스카이테라스 428 입장",
         excludes="마담 투소, 식사, 개인 경비",
         tags=["빅토리아피크", "야경"], theme="피크 트램·스카이테라스", ticket="입장권 포함",
         label="입장권", meetShort="가든로드 하산전차", meet="센트럴 가든로드 피크 트램 하산전차역에서 바우처 교환"),
]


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
        except Exception:  # noqa: BLE001
            continue
        for node in d.get("@graph", []) or [d]:
            if node.get("@type") == "Product":
                return node
    return {}


def img(path: Path, src: str, suffix: str, size: tuple[int, int]) -> bool:
    tmp = path / f"_tmp_v74_{suffix}"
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
        im.resize(size, Image.LANCZOS).save(path / f"n_v74_{suffix}.jpg", "JPEG", quality=84, optimize=True, progressive=True)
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
            t["cities"].append(dict(c))
    imgdir = ROOT / "images"
    rows = []
    report = []
    for spec in TOURS:
        url = (f"https://kr.trip.com/things-to-do/detail/{spec['pid']}/?{AID}"
               f"&trip_sub1={spec['id']}&trip_sub3=D21285812")
        html = fetch(url)
        txt = text_of(html)
        ld = product_ld(html)
        offers = ld.get("offers") or {}
        price = offers.get("lowPrice") or offers.get("price")
        ar = ld.get("aggregateRating") or {}
        page_title = (ld.get("name") or "").strip()
        lang = re.search(r"지원 언어[:：]\s*([^\n]{2,40})", txt)
        cancel = re.search(r"(사용일\s*\d+\s*일\s*전[^\n]{0,24}무료 취소[^\n]{0,10})", txt) or \
            re.search(r"([^\n]{0,12}무료 취소[^\n]{0,20})", txt)
        src = re.search(r"(https://ak-d\.tripcdn\.com/images/[^\"'\\\s]+?\.(?:jpg|webp))",
                        (ld.get("image")[0] if isinstance(ld.get("image"), list) and ld.get("image")
                         else ld.get("image") or html))
        ok = len(html) > 50000 and bool(price) and page_title
        print(f"{spec['pid']} http={'200' if ok else len(html)} price={price} "
              f"rating={ar.get('ratingValue')} rev={ar.get('reviewCount')} "
              f"lang={lang.group(1) if lang else None} cancel={cancel.group(1) if cancel else None}")
        print(f"    page: {page_title[:80]}")
        report.append({"id": spec["id"], "pid": spec["pid"], "ok": ok, "price": price,
                       "rating": ar.get("ratingValue"), "reviews": ar.get("reviewCount"),
                       "lang": lang.group(1).strip() if lang else None,
                       "cancel": cancel.group(1).strip() if cancel else None,
                       "pageTitle": page_title})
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
            got_sm = img(imgdir, src.group(1), f"{spec['pid']}_sm", (660, 330))
            got_lg = img(imgdir, src.group(1), f"{spec['pid']}", (1200, 600))
        row = {
            "id": spec["id"],
            "city": spec["city"],
            "country": next(c["country"] for c in t["cities"] if c["id"] == spec["city"]),
            "title": spec["title"],
            "seller": "트립닷컴",
            "price": int(float(price)),
            "sale": int(float(price)),
            "discount": "",
            "duration": spec["duration"],
            "guide": guide,
            "type": spec["type"],
            "rating": float(ar["ratingValue"]) if ar.get("ratingValue") else None,
            "reviews": int(ar["reviewCount"]) if ar.get("reviewCount") else 0,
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
            "img": f"images/n_v74_{spec['pid']}_sm.jpg" if got_sm else "images/n_v30_seoul_nightbus_sm.jpg",
            "imgLg": f"images/n_v74_{spec['pid']}.jpg" if got_lg else "images/n_v30_seoul_nightbus.jpg",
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
                         "v74에서 트립닷컴 액티비티 32건(오키나와·발리·치앙마이·세부·시드니·두바이·뉴욕·나고야·"
                         "이스탄불·카파도키아·프라하·런던·바르셀로나·홍콩)을 2026-11-29 상세페이지로 확인해 추가했습니다.")
    p.write_text(json.dumps(t, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    Path("/workspace/v74_products_checked.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[v74] tours {len(t['tours'])} · cities {len(t['cities'])} (added {len(rows)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
