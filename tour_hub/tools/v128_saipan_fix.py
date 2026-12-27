#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v128 — 41호 사이판 백로그 정비.
① /saipan 허브 tips·foodFallback·giftFallback·metaDesc·updated
② saipan-3n4d-course-budget 환율 1,335.11원 재계산·계단 110단·환경세 5달러·공항 12km/20분·팁 15~20%
③ guam-vs-saipan-comparison 환율 표기·거리·계단 통일
④ guam-saipan-rental-car-license-guide 알라모 사이판 면책보험 별도 문장
⑤ guides.json / guide_extra.json 갱신 + verify_v68·verify_v125 기대값 패치
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # tour_hub
DATA = ROOT / "data"
CG = ROOT / "content" / "guides"
TOOLS = ROOT / "tools"

USD = 1335.1135
def w(n: int) -> str:
    return f"{n:,}"

# ---------- ① 허브 ----------
hubs_path = DATA / "city_hubs.json"
hubs = json.loads(hubs_path.read_text(encoding="utf-8"))
hub = next(c for c in hubs["cities"] if c.get("slug") == "saipan")

hub["updated"] = "2026-12-27"
hub["metaDesc"] = (
    "사이판 여행 숙소·리조트·렌터카 총정리. 무료 G-CNMI ETA(45일·유효 2년·전자여권), "
    "공항→가라판 택시 25~30달러, 마나가하 1인 63달러(84,112원), 숙소 3곳 1박 14만 1,439원~24만 293원(2인), "
    "eSIM 1일 1,050원부터. 2026년 12월 27일 확인."
)
tips = hub.get("tips") or []
new_tips = []
for t in tips:
    if t.get("k") == "입국 서류":
        t["v"] = "사이판만 가면 무료 G-CNMI ETA(최대 45일·유효 2년). 출발 5일 전까지·전자여권 (하와이·미국 본토 이어갈 때만 ESTA)"
    new_tips.append(t)
if not any(t.get("k") == "사이판 3숫자" for t in new_tips):
    new_tips.insert(1, {
        "k": "사이판 3숫자",
        "v": "무료 G-CNMI ETA 45일 · 마나가하섬 1인 63달러(84,112원) · 공항→가라판 택시 25~30달러(33,378~40,053원)",
    })
if not any(t.get("k") == "렌터카 안전운전" for t in new_tips):
    new_tips.append({
        "k": "렌터카 안전운전",
        "v": "운전 중 휴대전화 벌금 첫 300달러·재범 500달러(9 CMC §5952), 스쿨버스 양방향 정지, 최소 21세(토요타)/18세(내셔널), 추가 운전자 등록",
    })
hub["tips"] = new_tips
hub["foodFallback"] = (
    "사이판 식당 실확인 값(2026-12-27 · 1달러=1,335.11원): "
    "① 참모로 플레이트 런치(레드라이스+켈라구엔·구이) 현지 10~15달러(13,351~20,027원), 관광지·리조트 앞 18~25달러(24,032~33,378원) — 가라판·차란카 로컬 식당 "
    "② Ben Ki 푸드트럭 BBQ 플레이트(레드라이스·마카로니샐러드·폭립 2조각·소시지) 11달러(14,686원) — 가라판 피싱베이스, 11:00~15:00 "
    "③ Kanto Diyes(Kanto 10) 돼지갈비 BBQ 18달러(24,032원)·LA 숏립 18달러·치킨 BBQ 15달러(20,027원)·꼬치 13달러(17,357원)·망고 아이스티 3달러(4,005원) — 가라판, 11:00~14:00·17:00~21:00 "
    "④ Shirley's Coffee Shop(가라판 센추리호텔 1층) 1인 12~20달러(16,021~26,702원) — 24시간, 비프 숏립+마늘밥 16달러 "
    "⑤ 목요일 밤 스트리트 마켓(가라판) 꼬치·스낵 2~8달러(2,670~10,681원) — 목요일 저녁 한정. "
    "리조트 레스토랑 저녁은 1인 25~40달러, 뷔페는 46.50~76달러입니다."
)
hub["giftFallback"] = (
    "사이판 선물 실확인 값(2026-12-27 · 1달러=1,335.11원): "
    "① 마리아나스 커피(타포초산 원두, 캐러멜·코코넛 향) 13.99달러(18,678원) — 조텐 하파다이·I♥SAIPAN "
    "② 테니안 핫페퍼(테니안섬 고추 페이스트) 22달러(29,372원) — 마리아나 크리에이션스·ABC스토어 "
    "③ 논니·코코넛 제품 1.99달러~(2,657원~) — I♥SAIPAN "
    "④ 사이판산 논니·파파야·코코넛 비누 2달러~(2,670원~) — MADE IN SAIPAN(10:00~17:00, 일 휴무) "
    "⑤ 허먼스 베이커리 구즈리아 쿠키·사이판 한정 캐릭터 굿즈 — ABC스토어(8:00~22:00) "
    "⑥ I♥SAIPAN 로고 자석·T셔츠 — I♥SAIPAN(10:00~22:00). 조텐 하파다이는 8:00~21:00, 사이판은 소비세 없음."
)
hubs_path.write_text(json.dumps(hubs, ensure_ascii=False, indent=1), encoding="utf-8")
print("hub ok:", len(hub["tips"]), "tips", len(hub["metaDesc"]), "metaDesc")

# ---------- ② saipan-3n4d ----------
p = CG / "saipan-3n4d-course-budget.html"
b = p.read_text(encoding="utf-8")
orig = b

def rep(text, old, new, must=True):
    if old not in text:
        if must:
            raise SystemExit(f"MISSING: {old[:90]!r}")
        return text
    return text.replace(old, new)

b = rep(b,
    "환율은 <b>1달러 = 1,344.09원</b>(2026-11-27)입니다.",
    "환율은 <b>1달러 = 1,335.11원</b>(2026-12-27 09:02 고시)입니다.")

nums = [
    ("1,279,300원", "1,273,593원"),
    ("1,385,011원", "1,379,304원"),
    ("1,569,610원", "1,563,903원"),
    ("169,355원", "168,224원"),
    ("134,409원", "133,511원"),
    ("80,645원", "80,107원"),
    ("94,086원", "93,458원"),
    ("376,344원", "373,832원"),
    ("33,602~47,043원", "33,378~46,729원"),
    ("13,441~20,161원", "13,351~20,027원"),
    ("0~26,882원", "0~26,702원"),
    ("26,882원", "26,702원"),
    ("33,602~53,763원", "33,378~53,405원"),
    ("47,043~67,204원", "46,729~66,756원"),
    ("5,376~6,720원", "5,340~6,676원"),
    ("60,484~73,925원", "60,080~73,431원"),
    ("67,204~107,527원", "66,756~106,809원"),
    ("80,645~120,968원", "80,107~120,160원"),
    ("20,161~33,602원", "20,027~33,378원"),
    ("161,290~241,936원", "160,214~240,320원"),
]
for old, new in nums:
    b = rep(b, old, new, must=False)

b = rep(b,
    "<tr><td>택시(공항→가라판)</td><td>25~35달러</td><td>33,378~46,729원</td><td>8km, 15분, 흥정 아닌 정액</td></tr>",
    "<tr><td>택시(공항→가라판)</td><td>25~30달러</td><td>33,378~40,053원</td><td>약 12km, 20분 안팎, 정액(크라운 플라자 공식 2026-12 확인)</td></tr>")
b = rep(b,
    "그로토는 계단 116단을 오르내려야 하므로 마나가하와 같은 날에 넣지 마세요.",
    "그로토는 계단 약 110단을 오르내려야 하고, 물에 들어갈 때 환경세 5달러를 따로 냅니다. 마나가하와 같은 날에 넣지 마세요.")
b = rep(b,
    "<tr><td>그로토 스노클링 투어</td><td>45~55달러</td><td>60,080~73,431원</td><td>장비·가이드 포함</td></tr>",
    "<tr><td>그로토 스노클링 투어</td><td>45~55달러</td><td>60,080~73,431원</td><td>장비·가이드 포함 · 그로토 환경세 5달러 별도(물에 들어갈 때·현금)</td></tr>")
b = rep(b,
    "마나가하 환경세는 부두에서 현금으로 냅니다.",
    "그로토는 내려가는 계단 위 전망대까지만 보면 무료이고, 물에 들어가 스노클링하려면 <b>그로토 환경세 5달러</b>를 따로 냅니다. 2023-12-04부터 CNMI 공원휴양국이 걷는 요금이고 카드보다 현금이 편하며 5세 미만은 무료입니다. "
    "마나가하 환경세는 부두에서 현금으로 냅니다.")
b = rep(b,
    "<tr><td>팁</td><td>10~15%</td><td>—</td><td>서비스 차지 포함 여부 확인</td></tr>",
    "<tr><td>팁</td><td>15~20%</td><td>—</td><td>서비스 차지 포함 여부 확인 · 현금</td></tr>")
b = rep(b, "<span>트립픽 계산 · 2026-11-28</span>", "<span>트립픽 계산 · 2026-12-27</span>")
b = rep(b,
    "미국 입국 서류는 <a href=\"us-esta-application-guide.html\">미국 ESTA 신청</a>",
    "하와이·미국 본토를 이어갈 때만 필요한 <a href=\"us-esta-application-guide.html\">미국 ESTA</a>")
p.write_text(b, encoding="utf-8")
print("3n4d patched:", orig != b, "| 84,677 remains:", "84,677" in b, "| 1,344.09 remains:", "1,344.09" in b)

# ---------- ③ guam-vs-saipan ----------
p = CG / "guam-vs-saipan-comparison.html"
c = p.read_text(encoding="utf-8")
c = rep(c, "환율은 사이트 공통 기준 <b>1달러 = 1,335원</b>입니다(2026-11-20 고시).",
         "환율은 사이트 공통 기준 <b>1달러 = 1,335.11원</b>입니다(2026-12-27 09:02 고시).")
c = rep(c, "<td>약 11km · 20분 안팎</td><td>택시 $25~30대</td>", "<td>약 12km · 20분 안팎</td><td>택시 $25~30</td>")
c = rep(c, "그로토는 계단 110개를 내려가야 하고 환경세 $5,", "그로토는 계단 약 110단을 내려가야 하고 환경세 $5(물에 들어갈 때·현금),")
c = rep(c, "<li class=\"on\"><b>그로토</b> — 계단 110개, 만 4세 이하·임산부 입수 제한. 아쿠아슈즈 필수</li>",
         "<li class=\"on\"><b>그로토</b> — 계단 약 110단, 환경세 $5 별도(물에 들어갈 때·현금), 만 4세 이하·임산부 입수 제한. 아쿠아슈즈 필수</li>")
c = rep(c, "<li>환율: 1달러 = 1,335원(사이트 공통 기준 2026-11-20) · 카드 청구 환율·수수료 별도</li>",
         "<li>환율: 1달러 = 1,335.11원(2026-12-27 09:02 고시) · 카드 청구 환율·수수료 별도</li>")
c = rep(c, "그로토는 계단 110개, 만 4세 이하·임산부 입수 제한", "그로토는 계단 약 110단, 만 4세 이하·임산부 입수 제한", must=False)
p.write_text(c, encoding="utf-8")
print("vs patched; 110개 remains:", "110개" in c, "| 11km remains:", "11km" in c)

# ---------- ④ rental ----------
p = CG / "guam-saipan-rental-car-license-guide.html"
r = p.read_text(encoding="utf-8")
anchor = "<p>CDW는 <b>차 대 차</b> 사고만 보장하고 최대 5만 달러까지입니다."
add = (
    "<p><b>사이판 알라모는 숫자가 다릅니다.</b> 위 차종별 요금·CDW 표(자기부담 1,000달러)는 <b>괌</b> 회사(타코·원스 공식 2026-12-24) 기준입니다. "
    "알라모코리아 안내로는 괌·사이판 모두 Maxi Waiver가 아니고, 사이판 알라모 CDW 자기부담은 <b>500달러</b>, 자기부담을 없애는 면책금 보험(Deductible Protection)은 "
    "사이판 지점에서 <b>하루 7.95달러+세금</b>(괌은 하루 26.95달러+세금)에 가입합니다(지점에서 변경될 수 있음, 2026-12 확인). "
    "사이판 알라모 공식 페이지 기준 최소 나이는 18세이고 18~21세는 CDW 가입이 의무입니다. 예약 전에 사이판 지점에 면책금 보험 금액을 한 번 더 확인하세요.</p>\n\n"
)
if "사이판 알라모 CDW 자기부담은" not in r:
    r = rep(r, anchor, add + anchor)
p.write_text(r, encoding="utf-8")
print("rental patched:", "사이판 알라모 CDW 자기부담은" in r)

# ---------- ⑤ guides.json / guide_extra.json ----------
gpath = DATA / "guides.json"
gj = json.loads(gpath.read_text(encoding="utf-8"))
by = {x["slug"]: x for x in gj["guides"]}

g = by["saipan-3n4d-course-budget"]
g["navTitle"] = "사이판 3박4일 — ETA 무료·마나가하 63달러, 2인 127만~156만"
g["seoTitle"] = "사이판 3박4일 코스·경비 — G-CNMI ETA 무료, 2인 127만 (2026) | 트립픽"
g["desc"] = ("사이판 3박4일(2026-12-27). G-CNMI ETA 무료·45일·2년, 마나가하 1인 63달러(84,112원), 그로토 투어 45~55달러·환경세 5달러, "
             "택시 25~30달러, 숙소 1박 141,487~238,257원, 2인 현지 1,273,593~1,563,903원.")
g["updated"] = "2026-12-27"
g["fxNote"] = "1달러 = 1,335.11원 · 2026-12-27 09:02 고시"
g["faq"][2][1] = "보트 왕복과 입도가 35~50달러이고, 환경세 10달러와 부두세 3달러가 따로 붙습니다. 1인 63달러(84,112원)로 잡으면 2인 168,224원입니다."
g["faq"][4][1] = ("항공을 빼고 숙소에 따라 1,273,593원(코럴 오션)~1,563,903원(크라운 플라자)입니다. "
                   "마나가하 168,224원, 그로토 133,511원, 공항 택시 80,107원, 렌터카·주유 93,458원, 식비 373,832원(가정)이 들어갑니다.")
if "그로토 환경세" not in g["dek"]:
    g["dek"] = g["dek"].replace("렌터카는 하루 50~80달러입니다.", "그로토는 계단 약 110단에 환경세 5달러가 따로 붙고, 렌터카는 하루 50~80달러입니다.")

gv = by["guam-vs-saipan-comparison"]
gv["updated"] = "2026-12-27"
gv["fxNote"] = "1달러 = 1,335.11원 · 2026-12-27 09:02 고시"

gr = by["guam-saipan-rental-car-license-guide"]
gr["updated"] = "2026-12-27"
gr["desc"] = "괌·사이판 렌터카를 법 조항과 실제 요금으로 정리했습니다. 한국 면허 30일, CDW·ZDW·NOC 보험, 사이판 알라모 면책보험 하루 7.95달러, 스쿨버스·속도 규칙, 5일 예산까지."
gr["fxNote"] = "1달러 = 1,338.69원 · 2026-12-24 09:02 고시"

gpath.write_text(json.dumps(gj, ensure_ascii=False, indent=1), encoding="utf-8")

epath = DATA / "guide_extra.json"
ej = json.loads(epath.read_text(encoding="utf-8"))
eg = ej["guides"]
eg["saipan-3n4d-course-budget"]["facts"] = [["G-CNMI ETA", "무료 · 45일"], ["마나가하 1인", "63달러 · 84,112원"], ["공항→가라판 택시", "25~30달러"]]
eg["saipan-3n4d-course-budget"]["takeaway"] = ("사이판은 G-CNMI ETA(무료·45일·2년)를 출발 5일 전까지 받고, 전자여권을 써야 합니다. "
                                               "마나가하는 보트 50달러에 환경세 10달러·부두세 3달러가 붙고, 그로토는 계단 약 110단·환경세 5달러, 렌터카는 하루 50~80달러입니다.")
eg["guam-vs-saipan-comparison"]["facts"] = [["1박 2인 숙소", "괌 12.5만~47.6만 / 사이판 14.1만~24.0만"], ["공항→가라판", "약 12km · 20분 · 택시 25~30달러"], ["비행·무비자", "4시간10분 vs 4시간30분 · 45일"]]
eg["guam-saipan-rental-car-license-guide"]["facts"] = [["한국 면허", "30일"], ["CDW", "소형 17·SUV 22달러"], ["사이판 알라모 면책", "하루 7.95달러"]]
eg["guam-saipan-rental-car-license-guide"]["takeaway"] = ("한국 면허로 30일 운전, 최고 45mph, 스쿨버스는 양방향 정지. CDW는 하루 17~22달러에 자기부담 1,000달러이고, "
                                                          "사이판 알라모는 자기부담 500달러·면책금 보험 하루 7.95달러입니다.")
epath.write_text(json.dumps(ej, ensure_ascii=False, indent=1), encoding="utf-8")
print("json patched")

# ---------- verify_v68 / verify_v125 패치 ----------
v68 = TOOLS / "verify_v68.py"
t = v68.read_text(encoding="utf-8")
t = t.replace('"169,355", "1,279,300"', '"168,224", "1,273,593"')
v68.write_text(t, encoding="utf-8")

v125 = TOOLS / "verify_v125.py"
t = v125.read_text(encoding="utf-8")
old = 'for s in GUAM:\n    check(by[s].get("updated") == "2026-12-24" if s != "guam-resorts" else True, f"{s} updated 12-24")'
new = ('for s in GUAM:\n    _ok = by[s].get("updated") == "2026-12-24" or (\n'
       '        s in ("guam-vs-saipan-comparison", "guam-saipan-rental-car-license-guide") and by[s].get("updated") == "2026-12-27")\n'
       '    check(_ok if s != "guam-resorts" else True, f"{s} updated 12-24/12-27")')
if old in t:
    t = t.replace(old, new)
    v125.write_text(t, encoding="utf-8")
    print("verify_v125 patched")
else:
    print("verify_v125 pattern already patched or missing")
print("done")
