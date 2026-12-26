#!/usr/bin/env python3
"""Gap 8 (24 Dec 2026): bets on a public number that can be read or worked out before the betting stops.
Ships (IMF PortWatch), pump prices (AAA), measles (CDC), Truth Social posts, airport passengers, power, approval...

  probe gap_counts_list            every settled + open market of the series in SER, with full rules -> list.json.gz
  probe gap_counts_ships           PortWatch daily transit calls, all straits -> ships.json.gz
  probe gap_counts_tapes_<regex>   hourly quotes + every trade of the matching series -> tapes_<series>.json.gz

Fetching only; the tests live in gaps/counts_test.py. Paper only, no keys.
"""
import collections
import datetime as dt
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import bot
import khouse
import yesno

rj, wj, its, kget = khouse.rj, khouse.wj, khouse.its, yesno.kget
DIR = "bt_cache/gap_counts"
LIST = f"{DIR}/list.json.gz"
RX = re.compile(r"HORMUZ|SUEZ|MANDEB|^KXPANAMA|DIESEL|AAAGAS|MEASLES|TRUTHSOCIAL|^KXTSA|ERCOT|KXPJM|TORNADO|TRUMPPHOTO|APRPOTUS|"
                r"TRUMPVH|KXTRUEV|KXTGA|ACTBLUE|30YMORT|15YMORT|KXFEAR|TRANSIT|PORTWATCH|EGG|KXHMONTH|WINDSPEED|NATGASSTOR|"
                r"TRUMPAPPROVE|SOFR|ECONSTAT|DOGE$|NATDEBT|KXDEBT|USDEBT|KXBILLSSIGNED|ICEDET|BIRDFLU|KXFLU|DROUGHT|SNOWPACK|KXHURR|MUSKNW|HUANGNW|"
                r"HOME$|KXTRUMPNOMNUM|KXSTEAM|TWITCH|KXGAS|KXEVPRICE|KXUSED|BORDER|KXELONTWEET")


def d8(t):
    return dt.datetime.utcfromtimestamp(t).strftime("%Y-%m-%d %H:%M") if t else None


def one(s):
    rows = []
    for path, st in (("/markets", "settled"), ("/markets", "open"), ("/historical/markets", None)):
        cur = None
        for _ in range(60):
            p = {"series_ticker": s, "limit": 1000}
            if st:
                p["status"] = st
            if cur:
                p["cursor"] = cur
            try:
                r = kget(path, p)
            except Exception as e:
                print(f"  {s} {path} failed: {str(e)[:100]}")
                break
            got = r.get("markets") or []
            rows += got
            cur = r.get("cursor")
            if not cur or not got:
                break
    out = {}
    for m in rows:
        tk, ev = str(m.get("ticker") or ""), str(m.get("event_ticker") or "")
        if not tk or tk in out or not ev.startswith(s):
            continue
        out[tk] = {"t": tk, "s": s, "ev": ev, "q": str(m.get("title") or "")[:200], "w": str(m.get("yes_sub_title") or "")[:80],
                   "open": its(m.get("open_time")), "close": its(m.get("close_time")), "exp": its(m.get("expected_expiration_time")),
                   "lexp": its(m.get("latest_expiration_time") or m.get("expiration_time")), "set": its(m.get("settlement_ts")),
                   "res": str(m.get("result") or "").lower(), "v": m.get("expiration_value"), "k": m.get("floor_strike"),
                   "cap": m.get("cap_strike"), "st": m.get("strike_type"), "early": m.get("can_close_early"),
                   "vol": bot.fnum(m.get("volume_fp") or m.get("volume"), 0),
                   "r1": str(m.get("rules_primary") or ""), "r2": str(m.get("rules_secondary") or "")}
    return s, out


def do_list():
    os.makedirs(DIR, exist_ok=True)
    allser = kget("/series", {}).get("series") or []
    ser = {x["ticker"]: x for x in allser if x.get("ticker") and RX.search(x["ticker"]) and x.get("category") not in ("Sports", "Crypto", "Mentions")}
    print("series:", len(ser), flush=True)
    have = {"series": {}, "markets": {}}
    for t, x in ser.items():
        have["series"][t] = {"title": x.get("title"), "freq": x.get("frequency"), "cat": x.get("category"), "fee": [x.get("fee_type"), x.get("fee_multiplier")],
                             "src": x.get("settlement_sources"), "terms": x.get("contract_terms_url")}
    with ThreadPoolExecutor(4) as ex:
        for s, out in ex.map(one, sorted(ser)):
            have["markets"].update(out)
    wj(LIST, have)
    by = collections.defaultdict(list)
    for m in have["markets"].values():
        by[m["s"]].append(m)
    for s, v in sorted(by.items(), key=lambda kv: -sum(m["vol"] for m in kv[1])):
        ev = {m["ev"] for m in v if m["res"]}
        print(f"{s} | {have['series'][s]['title']} | {have['series'][s]['freq']} | {len(v)} mk | {len(ev)} settled ev | {d8(min(m['open'] for m in v))} .. {d8(max(m['close'] for m in v))} | vol {sum(m['vol'] for m in v):,.0f}", flush=True)


ARC = "https://services9.arcgis.com/weJ1QsnbMYJlCHdG/arcgis/rest/services/Daily_Chokepoints_Data/FeatureServer/0"


def ships():
    os.makedirs(DIR, exist_ok=True)
    info = bot.http_json(ARC, {"f": "json"})
    print("last edit", info.get("editingInfo"), str(info.get("description"))[:1500])
    rows, off = [], 0
    while True:
        r = bot.http_json(ARC + "/query", {"where": "date >= DATE '2025-06-01'", "outFields": "*", "orderByFields": "date,portid",
                                           "resultOffset": off, "resultRecordCount": 1000, "f": "json"})
        got = [x["attributes"] for x in r.get("features") or []]
        rows += got
        off += len(got)
        if not got or (len(got) < 1000 and not r.get("exceededTransferLimit")):
            break
    old = rj(f"{DIR}/ships.json.gz", {}) or {}
    old[str(int(time.time()))] = {"edit": info.get("editingInfo"), "rows": rows}      # each run is a dated snapshot: shows revisions
    wj(f"{DIR}/ships.json.gz", old)
    print("rows", len(rows), "first", rows[:1], "last", rows[-1:])


def tape_one(m):
    a, b = m["open"], min(m["close"], int(time.time()))
    cs, x = [], a - 3600
    while x < b:                                     # an answer holds at most 5,000 bars
        y = min(b, x + 190 * 86400)
        for path in (f"/series/{m['s']}/markets/{m['t']}/candlesticks", f"/historical/markets/{m['t']}/candlesticks"):
            try:
                r = kget(path, {"start_ts": x, "end_ts": y, "period_interval": 60})
            except Exception:
                continue
            got = r.get("candlesticks") if isinstance(r, dict) else None
            if got:
                for c in got:
                    t, bid, ask = yesno.k_candle(c)
                    cs.append([t, bid, ask, bot.fnum(c.get("volume_fp") or c.get("volume"), 0)])
                break
        x = y
    tr, done, path = khouse.trades_span(m["t"], a, b, 200)
    tr.sort()
    return m["t"], {"c": cs, "tr": tr, "full": done, "p": path}


def tapes(rx, budget_min=52):
    have, t0 = rj(LIST, {})["markets"], time.time()
    by = collections.defaultdict(list)
    for m in have.values():
        if re.search(rx, m["s"], re.I) and m["res"] in ("yes", "no"):
            by[m["s"]].append(m)
    for s, ms in sorted(by.items()):
        path = f"{DIR}/tapes_{s}.json.gz"
        got = rj(path, {}) or {}
        todo = [m for m in ms if m["t"] not in got or (m["vol"] > 0 and not got[m["t"]]["tr"])]
        for i in range(0, len(todo), 300):
            if time.time() - t0 > budget_min * 60:
                print("time budget used, run again")
                return
            with ThreadPoolExecutor(6) as ex:
                for tk, d in ex.map(tape_one, todo[i:i + 300]):
                    got[tk] = d
            wj(path, got)
        vol = sum(m["vol"] for m in ms)
        print(f"{s}: {len(got)} of {len(ms)} | {sum(len(x['tr']) for x in got.values())} trades, contracts {sum(y[2] for x in got.values() for y in x['tr']):,.0f} of {vol:,.0f} | "
              f"empty but traded {sum(1 for m in ms if m['vol'] > 0 and m['t'] in got and not got[m['t']]['tr'])} | no quotes {sum(1 for x in got.values() if not x['c'])} ({time.time() - t0:.0f}s)", flush=True)


def minutes(rx, budget_min=52):
    """1-minute quotes of the last 4 hours before trading stops -> min_<series>.json.gz"""
    have, t0, by = rj(LIST, {})["markets"], time.time(), collections.defaultdict(list)
    for m in have.values():
        if re.search(rx, m["s"], re.I) and m["res"] in ("yes", "no") and m["vol"] > 0:
            by[m["s"]].append(m)

    def one1(m):
        for path in (f"/series/{m['s']}/markets/{m['t']}/candlesticks", f"/historical/markets/{m['t']}/candlesticks"):
            try:
                r = kget(path, {"start_ts": m["close"] - 4 * 3600, "end_ts": m["close"], "period_interval": 1})
            except Exception:
                continue
            if isinstance(r, dict) and r.get("candlesticks"):
                return m["t"], [list(yesno.k_candle(c)) for c in r["candlesticks"]]
        return m["t"], []
    for s, ms in sorted(by.items()):
        path = f"{DIR}/min_{s}.json.gz"
        got = rj(path, {}) or {}
        todo = [m for m in ms if m["t"] not in got]
        for i in range(0, len(todo), 300):
            if time.time() - t0 > budget_min * 60:
                print("time budget used, run again")
                return
            with ThreadPoolExecutor(6) as ex:
                got.update(ex.map(one1, todo[i:i + 300]))
            wj(path, got)
        print(f"{s}: {len(got)} of {len(ms)}, empty {sum(not v for v in got.values())} ({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    a = sys.argv[1:] or ["list"]
    if a[0] == "list":
        do_list()
        ships()
    elif a[0] == "ships":
        ships()
    elif a[0] == "min":
        minutes("|".join(a[1:]))
    elif a[0] == "tapes":
        tapes("|".join(a[1:]))
