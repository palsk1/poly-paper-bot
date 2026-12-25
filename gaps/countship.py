#!/usr/bin/env python3
"""Gap 8, rule S recorder: how long after IMF PortWatch prints the week do cheap offers stay up on Kalshi's ship ladders?
Reads two public pages, no key, no orders. Start it on a closing Tuesday (next: 29 Dec 2026, 12:00 UTC; Kalshi stops 15:00 UTC).
  probe gap_countship_rec_200     (minutes) -> bt_cache/gap_countship/rec_<start>.json.gz
  python3 gaps/countship.py score      which offers were still open N seconds after the number"""
import glob
import json
import os
import sys
import time

sys.path[:0] = [".", "gaps"]
import bot
import khouse
import yesno

DIR = "bt_cache/gap_countship"
ARC = "https://services9.arcgis.com/weJ1QsnbMYJlCHdG/arcgis/rest/services/Daily_Chokepoints_Data/FeatureServer/0"
SER = "KXHORMUZWEEKLY KXSUEZWEEKLY KXBABELMANDEBWEEKLY KXPANAMAWEEKLY KXHORMUZPEAK KXHORMUZMAX".split()
PORTS = {"chokepoint1": "suez", "chokepoint2": "panama", "chokepoint4": "bab", "chokepoint6": "hormuz"}


def number():
    r = bot.http_json(ARC + "/query", {"where": "portid IN ('chokepoint1','chokepoint2','chokepoint4','chokepoint6')", "outFields": "date,portid,n_total",
                                       "orderByFields": "date DESC,portid", "resultRecordCount": 36, "f": "json", "_": int(time.time())})
    return [[str(x["attributes"]["date"])[:10], PORTS[x["attributes"]["portid"]], x["attributes"]["n_total"]] for x in r.get("features") or []]


def books():
    out = {}
    for s in SER:
        try:
            for m in yesno.kget("/markets", {"series_ticker": s, "status": "open", "limit": 200}).get("markets") or []:
                f = lambda *k: next((bot.fnum(m[x], None) for x in k if m.get(x) not in (None, "")), None)
                out[m["ticker"]] = [f("yes_bid_dollars"), f("yes_ask_dollars"), f("yes_bid_size_fp"), f("yes_ask_size_fp"), f("volume_fp"), m.get("close_time")]
        except Exception as e:
            out["error " + s] = str(e)[:80]
    return out


def rec(minutes):
    os.makedirs(DIR, exist_ok=True)
    t0, last, prev, L = time.time(), None, {}, []
    path = f"{DIR}/rec_{int(t0)}.json.gz"
    n = 0
    while time.time() < t0 + minutes * 60:
        a = time.time()
        try:
            x = number()
            if x != last:
                L.append([round(time.time(), 2), "number", x])
                print(time.strftime("%H:%M:%S", time.gmtime()), "number changed", x[:8], flush=True)
                last = x
        except Exception as e:
            L.append([round(time.time(), 2), "miss", str(e)[:80]])
        if n % 2 == 0:
            b = books()
            d = {k: v for k, v in b.items() if prev.get(k) != v}
            prev.update(b)
            if d:
                L.append([round(time.time(), 2), "books", d])
        n += 1
        if n % 200 == 0:
            khouse.wj(path, L)
        time.sleep(max(0, 2.5 - (time.time() - a)))
    khouse.wj(path, L)
    print("looks", n, "lines", len(L), "books", len(prev), "misses", sum(x[1] == "miss" for x in L), "sample", list(prev.items())[:3])


def score():
    for p in sorted(glob.glob(DIR + "/rec_*.gz")):
        L = khouse.rj(p)
        nums = [x for x in L if x[1] == "number"]
        print(p, [(time.strftime("%d %b %H:%M:%S", time.gmtime(x[0])), x[2][0][0]) for x in nums])
        for t, _, x in nums[1:]:
            for after in (0, 5, 15, 30, 60, 300, 900):
                now = {}
                for y in L:
                    if y[0] <= t + after and y[1] == "books":
                        now.update(y[2])
                print("  +", after, "s", {k: v[:4] for k, v in now.items() if not k.startswith("error") and v[0] is not None and .05 < v[0] < .95})


if __name__ == "__main__":
    rec(float(sys.argv[2]) if len(sys.argv) > 2 else 3) if (sys.argv[1:] or ["score"])[0] == "rec" else score()
