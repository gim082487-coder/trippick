#!/usr/bin/env python3
"""v104 제휴 링크 상태 점검 — curl(iPhone UA)로 HTTP 상태와 <title>을 기록한다.

    python3 tools/check_v104_links.py
결과: tools/v104_links.json
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
AID = "Allianceid=11407530&SID=336341874"

FL = "https://kr.trip.com/flights/Seoul-to-{city}/tickets-SEL-{code}?flighttype=R&dcity=SEL&acity={code}&" + AID + "&trip_sub1=v104_{tag}_flight&trip_sub3=D21275837"
HT = "https://kr.trip.com/hotels/list?city={cid}&display={name}&optionId={cid}&optionType=City&optionName={name}&" + AID + "&trip_sub1=v104_{tag}_hotel&trip_sub3=D21275837"
TD = "https://kr.trip.com/things-to-do/?" + AID + "&trip_sub1=v104_{tag}_tour&trip_sub3=D21303312"

LINKS = {
    "van_flight": FL.format(city="Vancouver", code="YVR", tag="van"),
    "van_flight_back": "https://kr.trip.com/flights/Vancouver-to-Seoul/tickets-YVR-SEL?flighttype=R&dcity=YVR&acity=SEL&" + AID + "&trip_sub1=v104_van_flight_back&trip_sub3=D21275837",
    "van_hotel": HT.format(cid="476", name="%EB%B0%B4%EC%BF%A0%EB%B2%84", tag="van"),
    "van_tour": TD.format(tag="van"),
    "sin_flight": FL.format(city="Singapore", code="SIN", tag="jb"),
    "jb_hotel": "https://kr.trip.com/hotels/list?city=1376&display=%EC%A1%B0%ED%98%B8%EB%A5%B4%EB%B0%94%EB%A3%A8&optionId=1376&optionType=City&optionName=%EC%A1%B0%ED%98%B8%EB%A5%B4%EB%B0%94%EB%A3%A8&" + AID + "&trip_sub1=v104_jb_hotel&trip_sub3=D21275837",
    "sg_hotel": HT.format(cid="73", name="%EC%8B%B1%EA%B0%80%ED%8F%AC%EB%A5%B4", tag="jb"),
    "jb_tour": TD.format(tag="jb"),
    "bkk_flight": FL.format(city="Bangkok", code="BKK", tag="seollal"),
    "nrt_flight": FL.format(city="Tokyo", code="NRT", tag="seollal"),
    "dad_flight": FL.format(city="Da-Nang", code="DAD", tag="seollal"),
    "bkk_hotel": HT.format(cid="359", name="%EB%B0%A9%EC%BD%95", tag="seollal"),
    "nrt_hotel": HT.format(cid="228", name="%EB%8F%84%EC%BF%84", tag="seollal"),
    "seollal_tour": TD.format(tag="seollal"),
    "icn_tour": TD.format(tag="icn"),
    "icn_hotel": "https://kr.trip.com/hotels/?" + AID + "&trip_sub1=v104_icn_hotel&trip_sub3=D21372570",
    "klook": "https://www.klook.com/ko/?aid=144067",
    "cp_neckpillow": "https://link.coupang.com/a/iKiNv5XIMC",
    "cp_adapter": "https://link.coupang.com/a/iKiDFEr6wm",
    "cp_passport": "https://link.coupang.com/a/iKiP8FH93s",
    "cp_powerbank": "https://link.coupang.com/a/iKiLyrquui",
    "cp_sleepmask": "https://link.coupang.com/a/iKiUoBTOAm",
    "cp_washbag": "https://link.coupang.com/a/iKiSl9e5SK",
    "cp_scale": "https://link.coupang.com/a/iNuOrg1BqC",
    "cp_carrier20": "https://link.coupang.com/a/iKiHMeYyES",
    "cp_compress": "https://link.coupang.com/a/iKiJGbykx2",
    "cp_umbrella": "https://link.coupang.com/a/iNuTVziXcq",
    "cp_showerfilter": "https://link.coupang.com/a/iNuR5MZMC4",
    "sg_esim": "https://kr.trip.com/things-to-do/detail/46011732/?" + AID + "&trip_sub1=ess_sg_esim&trip_sub3=D21303312",
}


def check(url: str) -> dict:
    out = subprocess.run(["curl", "-s", "-o", "/tmp/v104link.html", "-w", "%{http_code} %{url_effective}",
                          "-L", "--max-time", "35", "-A", UA, url],
                         capture_output=True, text=True).stdout.split(" ", 1)
    code = out[0]
    eff = out[1] if len(out) > 1 else ""
    title = ""
    try:
        html = Path("/tmp/v104link.html").read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"<title>([^<]*)", html)
        title = m.group(1).strip() if m else ""
    except OSError:
        pass
    return {"status": code, "title": title[:90], "final": eff[:120]}


def main() -> int:
    res = {}
    for name, url in LINKS.items():
        r = check(url)
        r["url"] = url
        res[name] = r
        print(f"{name:16s} {r['status']} {r['title'][:60]}")
    (ROOT / "tools" / "v104_links.json").write_text(
        json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
