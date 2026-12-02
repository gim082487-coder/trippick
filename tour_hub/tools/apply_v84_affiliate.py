#!/usr/bin/env python3
"""v84: 가이드 258편 전수 제휴 세팅 — 빈 tours[]·essentials[] 채우기.

    python3 tools/apply_v84_affiliate.py            # 적용
    python3 tools/apply_v84_affiliate.py --dry-run  # 확인만

- tours.json 179건 안에서만 매핑한다(상품 추가 없음 → 기존 검증 기대값 유지).
- 기존 tours[]·essentials[] 는 지우지 않고 뒤에 덧붙인다(첫 상품 = 사이드 카드 1번).
- 목표: 258편 전부 tours >= 2 · essentials >= 2.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# slug -> 덧붙일 tours id (앞에 있던 상품은 그대로 둔다)
TOUR_ADD: dict[str, list[str]] = {
    # ── 국내 ────────────────────────────────────────────────
    "yeosu-night-sea-2d": ["busan_sunset_night", "busan_rivercruise"],
    "jeonju-hanok-food-2d": ["gyeongju_day_busan", "v78_gyeongju_hanbok"],
    "tongyeong-geoje-2d": ["busan_sunset_night", "busan_withyacht"],
    "incheon-yeongjongdo-2d": ["seoul_night_citybus", "seoul_nami_garden"],
    "daebudo-daytrip-1n2d-course": ["seoul_nami_garden", "seoul_night_citybus"],
    "seoul-lotteworld-everland-ticket-transfer-guide": ["seoul_night_citybus", "seoul_nami_garden"],
    "ulleung-2n3d": ["gangwon_bustour"],
    "sokcho-yangyang-2d": ["gangwon_gariwangsan"],
    "gyeongju-hwangridangil-2d": ["v78_gyeongju_hanbok", "v78_gyeongju_winter_tour"],
    # ── 일본 ────────────────────────────────────────────────
    "japan-esim": ["tk_g", "os_g"],
    "vietnam-esim": ["dn_p1"],
    "zhangjiajie-special-terms": ["v78_zjj_forest_park"],
    "osaka-hankyu-hanshin-pass-vs-icoca-guide": ["osaka_kyoto_nara_small", "os_g"],
    "japan-convenience-store-must-buy": ["os_g", "tk_g"],
    "japan-souvenir-list": ["tk_g"],
    "japan-shopping-gift-list": ["tk_g"],
    "japan-drugstore-matsukiyo-donki-shopping-guide": ["os_g", "tk_g"],
    "japan-rental-car-etc-guide": ["v73_jr_kyushu_pass", "v74_okinawa_monorail"],
    "japan-shinkansen-jr-pass-guide": ["v73_jr_kyushu_pass", "v78_nagoya_takayama_ticket"],
    "japan-restaurant-reservation-guide": ["v73_karato_mojiko", "osaka_kyoto_nara_small"],
    "japan-small-cities-comparison": ["v74_nagoya_takayama", "v78_fukuoka_dazaifu_yufuin"],
    "japan-mobile-suica-pasmo-icoca-guide": ["v73_kamakura_enoden", "tokyo_kamakura_enoshima"],
    "japan-mounjaro-travel-destinations": ["sp_otaru_trip", "v78_fukuoka_dazaifu_yufuin"],
    "japan-mounjaro-injection-guide": ["v73_fuk_airport_bus", "v74_nagoya_airport"],
    "japan-ski-niseko-hakuba-gala-yuzawa-guide": ["sp_biei_trip", "sp_jozankei_trip"],
    "tokyo-kamakura-enoshima-daytrip": ["tokyo_kamakura_enoshima"],
    "tokyo-subway-pass-vs-suica-guide": ["tokyo_kamakura_enoshima", "v73_kamakura_enoden"],
    "okinawa-churaumi-northern-course": ["v74_okinawa_north_bus", "v74_okinawa_north_group", "v74_okinawa_monorail"],
    "sapporo-otaru-biei-summer-course": ["sp_biei_trip", "sp_otaru_trip", "sp_jozankei_trip"],
    "takamatsu-naoshima-art-island-course": ["os_g", "tk_g"],
    "sendai-zao-snow-monster-ginzan-onsen-course": ["tk_g", "v73_kamakura_enoden"],
    "matsuyama-dogo-onsen-shimanami-course": ["os_g", "osaka_kyoto_nara_small"],
    "kanazawa-shirakawago-toyama-alpine-course": ["v74_nagoya_takayama", "v78_nagoya_shirakawago_bus"],
    "aomori-hakodate-tohoku-winter-course": ["sp_otaru_trip", "sp_biei_trip"],
    # ── 중국·대만 ───────────────────────────────────────────
    "shanghai-2n3d-3n4d-course": ["zgj5", "v78_zjj_forest_park"],
    "beijing-3n4d-course": ["zgj5", "v78_zjj_canyon_tianmen"],
    "qingdao-2n3d-course": ["zgj5", "v78_zjj_baofeng"],
    "china-visa-free-alipay-wechat-pay-guide": ["v74_hongkong_airport_express", "zgj5"],
    "macau-1n2d-ferry-bus-guide": ["v74_hongkong_peak428", "v74_hongkong_airport_express"],
    "hongkong-macau-ferry-turbojet-cotai-guide": ["v74_hongkong_airport_express", "v74_hongkong_peak428", "hongkong_peak_night"],
    "kaohsiung-tainan-3n4d-course": ["tw_g", "v78_taipei_101_palace"],
    "taiwan-transport-thsr-guide": ["v78_hualien_taroko", "v78_taipei_yehliu_jiufen"],
    "taiwan-souvenir-list": ["v78_taipei_101_palace"],
    # ── 동남아 ──────────────────────────────────────────────
    "vietnam-4cities-comparison-guide": ["dn_p2", "na_p1"],
    "vietnam-souvenir-list": ["dn_p1"],
    "vietnam-sapa-fansipan-sleeper-train-guide": ["dn_p2", "na_p1"],
    "vietnam-danang-bana-hills-cablecar-guide": ["danang_marble_hoian", "dn_p2"],
    "nha-trang-dalat-3n4d-course": ["nt_g", "na_p1", "na_p2"],
    "thailand-cities-comparison-guide": ["bk_p2", "v74_chiangmai_chiangrai"],
    "phuket-3n4d-budget": ["bk_p2", "bk_p1"],
    "thailand-souvenir-list": ["bk_p2"],
    "southeast-asia-gift-list": ["bk_p2"],
    "palawan-el-nido-coron-course": ["v74_cebu_bohol_day", "v74_cebu_oslob_whale"],
    "malaysia-penang-ipoh-langkawi-course": ["sg_lion_city", "singapore_halfday"],
    "singapore-sentosa-universal-studios-guide": ["sg_uss", "sg_gardens", "sg_night_bus"],
    "southeast-asia-rental-car-license-guide": ["v74_bali_private_car", "v74_cebu_bohol_ferry"],
    "southeast-asia-injection-guide": ["dn_p2", "v74_cebu_oslob_whale"],
    # ── 유럽·장거리 ─────────────────────────────────────────
    "switzerland-jungfrau-zermatt-pass": ["it_p1", "sw_it9_noshop"],
    "swiss-travel-pass-vs-half-fare-guide": ["it_p1", "sw_it9_noshop"],
    "europe-shopping-tax-refund": ["v74_london_pass", "v73_lisboa_card"],
    "europe-ees-etias-guide": ["v73_munich_airport_bus", "v74_london_pass"],
    "europe-night-train-ryanair-guide": ["v73_bne_airtrain", "v73_munich_airport_bus"],
    "paris-museum-pass-vs-individual-tickets-guide": ["fr_louvre", "fr_seine_cruise", "v73_msm_daytour"],
    "paris-mont-saint-michel-giverny": ["fr_montsm", "fr_seine_cruise"],
    "london-oyster-vs-contactless-card-guide": ["v74_london_pass", "uk_cotswolds", "v74_london_windsor"],
    "dubrovnik-split-plitvice-croatia-course": ["v78_venice_murano_burano", "v78_venice_doges_palace"],
    "norway-fjords-flam-bergen-oslo-course": ["v73_reykjavik_aurora_en", "v73_blue_lagoon_transfer"],
    "nordic-iceland-aurora-ringroad": ["v73_reykjavik_aurora", "v73_blue_lagoon_transfer", "v73_reykjavik_aurora_en"],
    "egypt-cairo-luxor-tour-guide": ["v73_giza_saqqara", "v73_cairo_museum"],
    "la-las-vegas-grand-canyon-course": ["usw9", "use_ca10_ke"],
    "melbourne-sydney-6n7d-guide": ["v74_sydney_bluemountain", "v74_sydney_skypoint", "au_nz10"],
    "hawaii-island-hopping-guide": ["hi_hyatt8", "hi_sheraton7"],
    "usa-rental-car-insurance-guide": ["use_ca10_ke", "usw9"],
    "usa-sanfrancisco-yosemite-monterey-course": ["usw9", "use_ca10_ke"],
    "us-esta-application-guide": ["use_ca10_ke", "v74_newyork_gocity"],
    "uk-eta-application-guide": ["v74_london_pass", "uk_cotswolds"],
    "newzealand-south-island-queenstown-milford": ["v78_nz_milford_coach", "v78_nz_cook_tekapo"],
    "guam-saipan-rental-car-license-guide": ["gu_p2", "gu_p3"],
    "saipan-3n4d-course-budget": ["gu_p1", "gu_p3"],
    "maldives-resort-transfer-budget": ["v74_dubai_marina_yacht", "v74_dubai_desert_safari"],
    # ── 준비물·경비(도시 무관) ───────────────────────────────
    "packing-powerbank-liquid": ["v74_hongkong_airport_express", "v73_fuk_airport_bus"],
    "travel-card-packing-guide": ["v74_london_pass", "v73_lisboa_card"],
    "passport-application-guide": ["v74_hongkong_airport_express", "v73_munich_airport_bus"],
    "entry-immigration-guide": ["v74_hongkong_airport_express", "v74_nagoya_airport"],
    "airport-checkin-customs-guide": ["v73_fuk_airport_bus", "v74_hongkong_airport_express"],
    "esim-roaming-insurance-guide": ["v74_okinawa_monorail", "v73_fuk_airport_bus"],
    "incheon-airport-smartpass-lounge": ["v74_hongkong_airport_express", "v74_nagoya_airport"],
    "flight-cheap-booking-baggage": ["v73_bne_airtrain", "v73_munich_airport_bus"],
    "hotel-booking-timing-refund-tips": ["v74_london_pass", "v74_newyork_gocity"],
    "luggage-size-weight-airline-guide": ["v73_bne_airtrain", "v73_fuk_airport_bus"],
    "airport-arrival-city-transfer-guide": ["v74_hongkong_airport_express", "v73_fuk_airport_bus", "v74_nagoya_airport"],
    "overseas-roaming-esim-install-troubleshooting": ["v74_okinawa_monorail", "v73_fuk_airport_bus"],
    "passport-phone-lost-emergency": ["v74_hongkong_airport_express", "v73_fuk_airport_bus"],
    "overseas-sick-hospital-insurance-claim": ["v73_fuk_airport_bus", "v74_okinawa_monorail"],
    "travel-hacks-hotel-flight-restaurant": ["v74_london_pass", "tk_g"],
    "currency-payment-fees": ["v74_london_pass", "v73_lisboa_card"],
    "travel-card-fees-comparison": ["v74_london_pass", "v74_newyork_gocity"],
    "travel-insurance-guide": ["v73_fuk_airport_bus", "v74_hongkong_airport_express"],
    "incheon-airport-parking-bus": ["v74_hongkong_airport_express", "v74_nagoya_airport"],
    "travel-medication-rules-guide": ["v73_fuk_airport_bus", "v74_okinawa_monorail"],
    "airport-lounge-card-guide": ["v73_fuk_airport_bus", "v74_hongkong_airport_express", "v74_nagoya_airport"],
    "visa-free-stay-duration-guide": ["v74_hongkong_airport_express", "v73_fuk_airport_bus"],
    "airplane-seat-upgrade-mileage-lounge-guide": ["v73_fuk_airport_bus", "v74_hongkong_airport_express"],
    "travel-adapter-voltage-world-guide": ["v73_munich_airport_bus", "v74_hongkong_airport_express"],
    "international-driving-permit-guide": ["v73_bne_airtrain", "v73_munich_airport_bus"],
    "korea-customs-duty-free-limit-guide": ["v74_hongkong_airport_express", "v73_fuk_airport_bus"],
    "korea-tax-free-overseas-card-dcc-guide": ["v74_london_pass", "v73_lisboa_card"],
}

# slug -> 덧붙일 essentials id
ESS_ADD: dict[str, list[str]] = {
    # 비어 있던 26편
    "jeju-3n4d": ["cp-powerbank-spidy", "cp-umbrella-crocodile"],
    "busan-yacht": ["cp-powerbank-spidy", "cp-waterproof-sinji"],
    "gangwon-ski": ["cp-powerbank-spidy", "cp-compress-urbantrip"],
    "bangkok-airport": ["th-esim-usimsa-3d", "cp-luggagescale-homeplanet"],
    "gangwon-bustour": ["cp-powerbank-spidy", "cp-umbrella-crocodile"],
    "bangkok-3-packages": ["th-esim-usimsa-3d", "cp-adapter-nemotab"],
    "taipei-yehliu": ["tw-esim-usimsa-3d", "cp-umbrella-crocodile"],
    "guam-resorts": ["gu-esim-trip-101949204", "cp-adapter-nemotab"],
    "italy-9d-packages": ["cp-adapter-nemotab", "cp-neckpillow-rango"],
    "seoul-seongsu-bukchon-1d": ["cp-powerbank-spidy", "cp-umbrella-crocodile"],
    "busan-haeundae-gwangalli-2d": ["cp-powerbank-spidy", "cp-waterproof-sinji"],
    "gangwon-gangneung-winter-sea-2d": ["cp-powerbank-spidy", "cp-umbrella-crocodile"],
    "yeosu-night-sea-2d": ["cp-powerbank-spidy", "cp-umbrella-crocodile"],
    "gyeongju-hwangridangil-2d": ["cp-powerbank-spidy", "cp-compress-urbantrip"],
    "sokcho-yangyang-2d": ["cp-powerbank-spidy", "cp-umbrella-crocodile"],
    "jeonju-hanok-food-2d": ["cp-powerbank-spidy", "cp-compress-urbantrip"],
    "tongyeong-geoje-2d": ["cp-waterproof-sinji", "cp-powerbank-spidy"],
    "entry-immigration-guide": ["cp-passport-reindeer", "cp-compress-urbantrip"],
    "jeju-3n4d-course-budget": ["cp-waterproof-sinji", "cp-neckpillow-rango"],
    "travel-card-fees-comparison": ["cp-passport-reindeer", "cp-compress-urbantrip"],
    "travel-insurance-guide": ["cp-passport-reindeer", "cp-washbag-bromi"],
    "airport-lounge-card-guide": ["cp-neckpillow-rango", "cp-powerbank-spidy"],
    "hongkong-macau-3n4d-course": ["hk-esim-trip-93409303", "mo-esim-trip-100451304"],
    "chiang-mai-3n4d-course": ["th-esim-usimsa-3d", "cp-umbrella-crocodile"],
    "bali-ubud-seminyak-3n4d-course": ["id-esim-trip-46278708", "cp-waterproof-sinji"],
    "shanghai-2n3d-3n4d-course": ["cp-adapter-nemotab", "cp-powerbank-spidy"],
    # 1건이던 40편에 1건씩 보강
    "winter-warm-resorts5": ["cp-showerfilter-duvel", "cp-waterproof-sinji"],
    "osaka-food-route": ["jp-esim-usimsa-3d"],
    "tokyo-food-route": ["jp-esim-usimsa-3d"],
    "danang-food-route": ["vn-esim-usimsa-3d"],
    "taipei-food-route": ["tw-esim-usimsa-3d"],
    "tokyo-fuji-tour": ["jp-esim-usimsa-3d"],
    "fukuoka-yufuin": ["cp-adapter-nemotab"],
    "sapporo-winter": ["cp-adapter-nemotab"],
    "kyoto-bustour-vs-diy": ["jp-esim-usimsa-3d"],
    "sapporo-biei-winter": ["sp-esim-trip-45999298"],
    "osaka-3d-package": ["jp-esim-usimsa-3d"],
    "ulleung-2n3d": ["cp-compress-urbantrip"],
    "taiwan-souvenir-list": ["tw-esim-usimsa-3d"],
    "thailand-souvenir-list": ["th-esim-usimsa-3d"],
    "incheon-yeongjongdo-2d": ["cp-compress-urbantrip"],
    "nhatrang-3n4d-food-resort": ["cp-showerfilter-duvel"],
    "passport-application-guide": ["cp-compress-urbantrip"],
    "singapore-3n4d-course-budget": ["sg-esim-trip-46011732"],
    "sapporo-hokkaido-3n4d-winter": ["sp-esim-trip-45999298"],
    "hotel-booking-timing-refund-tips": ["cp-compress-urbantrip"],
    "japan-ryokan-onsen-etiquette-budget": ["cp-washbag-bromi"],
    "overseas-sick-hospital-insurance-claim": ["cp-washbag-bromi"],
    "danang-hoian-3n5d": ["danang-bana-hills"],
    "taipei-3n4d-course-budget": ["cp-adapter-nemotab"],
    "guam-vs-saipan-comparison": ["cp-adapter-nemotab"],
    "osaka-vs-fukuoka-comparison": ["jp-esim-usimsa-kddi-1d"],
    "danang-vs-nhatrang-comparison": ["vn-esim-lingsim-1d"],
    "incheon-airport-parking-bus": ["cp-neckpillow-rango"],
    "travel-medication-rules-guide": ["cp-compress-urbantrip"],
    "europe-ees-etias-guide": ["cp-compress-urbantrip"],
    "fukuoka-yufuin-3n4d-course": ["cp-adapter-nemotab"],
    "japan-rental-car-etc-guide": ["cp-gan65w-homeplanet"],
    "japan-mounjaro-injection-guide": ["cp-compress-urbantrip"],
    "guam-4n5d-course": ["cp-adapter-nemotab"],
    "hawaii-oahu-5n7d-course": ["cp-sleepmask-slipfit"],
    "okinawa-3n4d-course": ["cp-adapter-nemotab"],
    "southeast-asia-injection-guide": ["cp-compress-urbantrip"],
    "bangkok-3n4d-course": ["cp-waterproof-sinji"],
    "europe-christmas-market-winter-course": ["cp-compress-urbantrip"],
    "paris-disneyland-ticket-transfer-guide": ["cp-powerbank-spidy"],
}


# v84 점검 중 발견한 끊어진 상품 ID 교정(tours.json·essentials.json 에 없는 id → 카드가 안 떴음)
FIX_DANGLING = {
    "sapporo-winter": ("tours", "sp_p2", "sp_p3"),              # sp_p2 없음 → 인천 출발 삿포로 자유 4일
    "incheon-airport-parking-bus": ("essentials", "cp-luggagescale", "cp-luggagescale-homeplanet"),
}


# slug -> toolHub (None = 도시 프리셋 없이 중립 도구 바)
# v84: 제휴 카드를 붙인 뒤 첫 투어 도시가 도구 바 프리셋으로 잡히는데, 목적지가 없는
# 글(여권·보험·카드·수하물)에 '홍콩/뮌휀' 같은 도시가 박히면 어색하다.
#  - None  : 목적지 없는 글 → 중립 도구 바(12개 통화)
#  - seoul : 인천공항·국내 출국 절차 글 → 서울 프리셋
#  - 값    : 기존에 투어에서 도시를 끌어오던 글을 그대로 유지(명시 고정)
TOOLHUB: dict[str, str | None] = {
    # 목적지 없는 준비물·경비
    "packing-powerbank-liquid": None,
    "travel-card-packing-guide": None,
    "passport-application-guide": None,
    "entry-immigration-guide": None,
    "esim-roaming-insurance-guide": None,
    "hotel-booking-timing-refund-tips": None,
    "overseas-roaming-esim-install-troubleshooting": None,
    "passport-phone-lost-emergency": None,
    "overseas-sick-hospital-insurance-claim": None,
    "travel-hacks-hotel-flight-restaurant": None,
    "currency-payment-fees": None,
    "travel-card-fees-comparison": None,
    "travel-insurance-guide": None,
    "travel-medication-rules-guide": None,
    "visa-free-stay-duration-guide": None,
    "travel-adapter-voltage-world-guide": None,
    "korea-customs-duty-free-limit-guide": None,
    "korea-tax-free-overseas-card-dcc-guide": None,
    "europe-shopping-tax-refund": None,
    "europe-ees-etias-guide": None,
    "jeonju-hanok-food-2d": None,
    "yeosu-night-sea-2d": None,
    "tongyeong-geoje-2d": None,
    # 목적지가 여러 나라/지역인 글(통화가 틀리게 잡힘)
    "southeast-asia-rental-car-license-guide": None,
    "southeast-asia-injection-guide": None,
    "malaysia-penang-ipoh-langkawi-course": None,
    "maldives-resort-transfer-budget": None,
    "china-visa-free-alipay-wechat-pay-guide": None,
    "switzerland-jungfrau-zermatt-pass": None,
    "swiss-travel-pass-vs-half-fare-guide": None,
    # 인천공항·출국 절차
    "airport-checkin-customs-guide": "seoul",
    "luggage-size-weight-airline-guide": "seoul",
    "airport-lounge-card-guide": "seoul",
    "airport-arrival-city-transfer-guide": "seoul",
    "incheon-airport-smartpass-lounge": "seoul",
    "incheon-airport-parking-bus": "seoul",
    # 기존에 투어에서 도시를 끌어오던 글 — 화면을 그대로 두려고 명시 고정
    "europe-switzerland-italy-rail-luggage-guide": "rome",
    "sendai-zao-snow-monster-ginzan-onsen-course": "tokyo",
    "matsuyama-dogo-onsen-shimanami-course": "osaka",
    "vietnam-sapa-fansipan-sleeper-train-guide": "danang",
    "japan-ski-niseko-hakuba-gala-yuzawa-guide": "sapporo",
    "kanazawa-shirakawago-toyama-alpine-course": "nagoya",
    "aomori-hakodate-tohoku-winter-course": "sapporo",
    "dubrovnik-split-plitvice-croatia-course": "rome",
    "airplane-seat-upgrade-mileage-lounge-guide": "fukuoka",
}


def pool_for(field: str) -> set[str]:
    name = "tours.json" if field == "tours" else "essentials.json"
    doc = json.loads((DATA / name).read_text(encoding="utf-8"))
    rows = doc["tours"] if field == "tours" else doc["products"]
    return {r["id"] for r in rows}


def main() -> None:
    dry = "--dry-run" in sys.argv
    guides = json.loads((DATA / "guides.json").read_text(encoding="utf-8"))["guides"]
    tours = {t["id"] for t in json.loads((DATA / "tours.json").read_text(encoding="utf-8"))["tours"]}
    ess = {e["id"] for e in json.loads((DATA / "essentials.json").read_text(encoding="utf-8"))["products"]}
    by_slug = {g["slug"]: g for g in guides}

    bad = []
    for m, pool, field in ((TOUR_ADD, tours, "tours"), (ESS_ADD, ess, "essentials")):
        for slug, ids in m.items():
            if slug not in by_slug:
                bad.append(f"{field}: 없는 슬러그 {slug}")
            for i in ids:
                if i not in pool:
                    bad.append(f"{field}: 없는 상품 {i} ({slug})")
    if bad:
        print("\n".join(bad))
        raise SystemExit(1)

    fixed = []
    for slug, (field, old, new) in FIX_DANGLING.items():
        cur = by_slug[slug].get(field) or []
        if old in cur and new in pool_for(field):
            by_slug[slug][field] = [new if i == old else i for i in cur]
            fixed.append(f"{slug}:{old}→{new}")
    if fixed:
        print("끊어진 상품 ID 교정 —", ", ".join(fixed))

    hubs = {c["slug"] for c in json.loads((DATA / "city_hubs.json").read_text(encoding="utf-8"))["cities"]}
    for slug, hub in TOOLHUB.items():
        if slug not in by_slug:
            raise SystemExit(f"toolHub: 없는 슬러그 {slug}")
        if hub is not None and hub not in hubs:
            raise SystemExit(f"toolHub: 없는 허브 {hub} ({slug})")
        by_slug[slug]["toolHub"] = hub

    added_t = added_e = 0
    for slug, ids in TOUR_ADD.items():
        g = by_slug[slug]
        cur = list(g.get("tours") or [])
        for i in ids:
            if i not in cur:
                cur.append(i)
                added_t += 1
        g["tours"] = cur
    for slug, ids in ESS_ADD.items():
        g = by_slug[slug]
        cur = list(g.get("essentials") or [])
        for i in ids:
            if i not in cur:
                cur.append(i)
                added_e += 1
        g["essentials"] = cur

    short_t = [(g["slug"], len(g.get("tours") or [])) for g in guides if len(g.get("tours") or []) < 2]
    short_e = [(g["slug"], len(g.get("essentials") or [])) for g in guides if len(g.get("essentials") or []) < 2]
    print(f"tours +{added_t}건 · essentials +{added_e}건")
    print(f"tours <2: {len(short_t)} {short_t}")
    print(f"essentials <2: {len(short_e)} {short_e}")
    if short_t or short_e:
        raise SystemExit("아직 2건 미만인 가이드가 있습니다 — 매핑을 보강하세요")

    if dry:
        print("[dry-run] 파일을 쓰지 않았습니다")
        return

    gp = DATA / "guides.json"
    bak = DATA / "guides.json.bak-v84pre"
    if not bak.exists():
        shutil.copy2(gp, bak)
    doc = json.loads(gp.read_text(encoding="utf-8"))
    doc["guides"] = guides
    gp.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"저장: {gp} (백업 {bak.name})")


if __name__ == "__main__":
    main()
