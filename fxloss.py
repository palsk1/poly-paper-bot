#!/usr/bin/env python3
"""One-off look at a single Kalshi 15-minute market (30 Nov 2026, kc_maker_fxmetal's first loss). PAPER ONLY, reads
public Kalshi data. python3 fxloss.py <market_ticker> [placed_iso]   (probe nfx_fxloss_<TICKER>)"""
import datetime as dt
import json
import math
import sys

import bot
import yesno

kget = yesno.kget
tk = sys.argv[1].upper()
m = kget(f"/markets/{tk}").get("market") or {}
keep = {k: v for k, v in m.items() if not isinstance(v, (dict, list)) or k in ("custom_strike",)}
print(json.dumps(keep, indent=1)[:6000])
ev = m.get("event_ticker")
close = bot.parse_iso(m.get("close_time")).timestamp()
try:
    s = kget(f"/series/{ev.split('-')[0]}").get("series") or {}
    print("SERIES", json.dumps({k: s.get(k) for k in ("settlement_sources", "contract_url", "fee_type", "fee_multiplier")}))
except Exception as e:
    print("series failed", e)
try:
    print("RULES", (kget(f"/events/{ev}").get("event") or {}).get("title"))
except Exception as e:
    print(e)
d = (kget(f"/live_data/events/{ev}").get("live_data") or {}).get("details") or {}
print("LIVE keys", list(d.keys()))
ts = d.get("timeseries") or []
kv = {int(bot.fnum(p.get("t"))) // 1000: bot.fnum(p.get("v"), None) for p in ts if p.get("v") is not None}
print("live points", len(kv), "first", min(kv) if kv else None, "last", max(kv) if kv else None, "close", close)
for t in sorted(kv):
    if close - 960 <= t <= close + 120 and (t % 15 == 0 or t >= close - 200):
        print(dt.datetime.utcfromtimestamp(t).strftime("%H:%M:%S"), kv[t])
# the bot's own z at the time it bid, rebuilt from what was known then
if len(sys.argv) > 2:
    tp = int(bot.parse_iso(sys.argv[2]).timestamp())
    strike = bot.fnum(m.get("floor_strike") or m.get("cap_strike"), None)
    for lag in (0, 5, 15, 30, 60, 120):
        sub = {t: v for t, v in kv.items() if t <= tp - lag}
        if not sub:
            continue
        last = max(sub)
        px = sub[last]
        t0 = last - last % 60
        rets = [math.log(sub[t0 - 60 * i] / sub[t0 - 60 * (i + 1)]) for i in range(60)
                if sub.get(t0 - 60 * (i + 1)) and sub.get(t0 - 60 * i)]
        sd = math.sqrt(sum(r * r for r in rets) / len(rets)) * px * math.sqrt(max((close - tp) / 60, 0.5))
        print(f"data age {tp-last}s px {px} strike {strike} n {len(rets)} 1-min sd {sd/px/math.sqrt(max((close-tp)/60,.5)):.2e} z_no {-(px-strike)/sd:.2f}")
tr = []
cur = None
for _ in range(20):
    q = {"ticker": tk, "min_ts": int(close) - 900, "max_ts": int(close) + 5, "limit": 1000}
    if cur:
        q["cursor"] = cur
    res = kget("/markets/trades", q)
    tr += res.get("trades") or []
    cur = res.get("cursor")
    if not cur:
        break
print("TRADES", len(tr))
for x in sorted(tr, key=lambda x: x.get("created_time")):
    print(x.get("created_time"), x.get("yes_price_dollars") or x.get("yes_price"), x.get("count_fp") or x.get("count"), x.get("taker_side"))
