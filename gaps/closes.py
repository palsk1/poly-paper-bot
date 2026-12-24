#!/usr/bin/env python3
"""Gap 3 (24 Dec 2026): Kalshi's hourly / daily / weekly closing-price ladders outside crypto (index, metals, oil,
gas, currencies, yields). Paper research only: reads public history, never trades.

  probe gap_closes_list       -> bt_cache/gap_closes/markets_<n>.json.gz: every settled market with 1+ trade, per series
"""
import collections
import json
import gzip
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import bot
import yesno
import kcrypto as kc

DIR = "bt_cache/gap_closes"
kget, f = yesno.kget, bot.fnum
CATS = ("Financials", "Commodities", "Economics")
WORDS = ("daily", "weekly", "hourly", "close", "yield", "price", "s&p", "nasdaq", "dow", "usd", "eur", "gold", "silver", "oil", "treasury", "ust")
SKIP = re.compile(r"15M|PRICEINCREASE|CCD$|FTD$|^KXNBA|^KXNHL|HOMEPRICE|TICKET|ERCOT|PJM|MISO|USOPEN")


def rj(name, default=None):
    p = os.path.join(DIR, name)
    return json.load(gzip.open(p, "rt")) if os.path.exists(p) else default


def wj(name, o):
    os.makedirs(DIR, exist_ok=True)
    with gzip.open(os.path.join(DIR, name), "wt") as h:
        json.dump(o, h)


def slim(m):
    v = f(m.get("volume_fp") or m.get("volume"), 0)
    r = str(m.get("result") or "").lower()
    if v <= 0 or r not in ("yes", "no"):
        return None
    return {"t": m["ticker"], "ev": m.get("event_ticker"), "open": kc.tsec(m.get("open_time")), "close": kc.tsec(m.get("close_time")),
            "exp": kc.tsec(m.get("expected_expiration_time")), "st": m.get("strike_type"), "lo": f(m.get("floor_strike"), None),
            "hi": f(m.get("cap_strike"), None), "set": m.get("expiration_value"), "res": r, "vol": v,
            "early": m.get("can_close_early"), "pr": (m.get("price_ranges") or m.get("price_level_structure"))}


def list_series(s, max_hist=120):
    out, n, ev, note, rule = {}, 0, collections.Counter(), "", ""
    for path, q0, cap in (("/markets", {"status": "settled"}, 400), ("/historical/markets", {}, max_hist)):
        cur = None
        for pg in range(cap):
            q = dict(q0, series_ticker=s, limit=1000)
            if cur:
                q["cursor"] = cur
            try:
                r = kget(path, q)
            except Exception as e:
                note += f" {path} p{pg} {str(e)[:60]}"
                break
            got = r.get("markets") or []
            for m in got:
                n += 1
                ev[m.get("event_ticker")] += 1
                rule = rule or str(m.get("rules_primary"))[:300]
                x = slim(m)
                if x:
                    out[x["t"]] = x
            cur = r.get("cursor")
            if not cur or not got:
                break
        else:
            note += f" {path} capped"
    return s, n, ev, list(out.values()), note, rule


def cmd_list():
    ser = kget("/series", {}).get("series") or []
    todo = [s for s in ser if s.get("category") in CATS and not SKIP.search(s["ticker"]) and
            (s.get("frequency") in ("hourly", "daily", "weekly") or
             (s.get("frequency") in ("custom", "one_off") and any(w in str(s.get("title")).lower() for w in WORDS)))]
    print(len(todo), "series to list", flush=True)
    meta, buf, k = {}, {}, 0
    t0 = time.time()
    names = {s["ticker"]: s for s in todo}
    with ThreadPoolExecutor(6) as ex:
        for i, (s, n, ev, ms, note, rule) in enumerate(ex.map(list_series, sorted(names))):
            x = names[s]
            c = [m["close"] for m in ms if m["close"]]
            meta[s] = {"title": x.get("title"), "freq": x.get("frequency"), "fee": [x.get("fee_type"), x.get("fee_multiplier")],
                       "n": n, "ev": len(ev), "traded": len(ms), "vol": round(sum(m["vol"] for m in ms)),
                       "from": min(c, default=None), "to": max(c, default=None), "note": note, "rule": rule}
            if ms:
                buf[s] = ms
            if n:
                d = lambda t: time.strftime("%y-%m-%d", time.gmtime(t)) if t else "-"
                print(f"{s:18s} {x.get('frequency'):8s} {x.get('fee_type')} | mk {n} ev {len(ev)} traded {len(ms)} vol {meta[s]['vol']:,} "
                      f"{d(meta[s]['from'])}..{d(meta[s]['to'])} | {str(x.get('title'))[:40]} {note}", flush=True)
            if sum(map(len, buf.values())) > 60000:
                wj(f"markets_{k:02d}.json.gz", buf)
                buf, k = {}, k + 1
            if time.time() - t0 > 55 * 60:
                print("time is up at", i)
                break
    wj(f"markets_{k:02d}.json.gz", buf)
    wj("meta.json.gz", meta)


if __name__ == "__main__":
    a = sys.argv[1:]
    {"list": cmd_list}[a[0]](*a[1:])
