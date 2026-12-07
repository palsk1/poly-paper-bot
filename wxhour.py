#!/usr/bin/env python3
"""Kalshi's hourly temperature rounds (7 Dec 2026, Jan: "do the weather dig"): KXTEMPNYCHS and friends.
PAPER ONLY. Reads public Kalshi data and public weather readings, never trades.

    python3 wxhour.py look     # probe nfx_wxhour_look: what these rounds are (series, rules, one event in full,
                               # the live number's shape, an order book, how much trades)
"""
import json
import sys
import time

import yesno

kget = yesno.kget


def P(*a):
    print(*a, flush=True)


def cut(x, n=2500):
    s = json.dumps(x, indent=1, default=str)
    return s[:n] + (" ...(cut)" if len(s) > n else "")


def look(arg=None):
    res = kget("/series", {"include_volume": "true"})
    rows = [s for s in (res.get("series") or []) if "TEMP" in str(s.get("ticker")) or "temperature" in str(s.get("title")).lower()]
    P(f"series with TEMP / temperature in the name: {len(rows)}")
    for s in sorted(rows, key=lambda s: str(s.get("ticker"))):
        P(f"  {s.get('ticker')} | {s.get('title')} | {s.get('frequency')} | fee {s.get('fee_type')} x{s.get('fee_multiplier')} | vol {s.get('volume') or s.get('volume_fp')}")
    hourly = [s for s in rows if str(s.get("frequency")).lower() in ("hourly", "one_off", "custom") or str(s.get("ticker")).endswith(("H", "HS"))]
    now = int(time.time())
    for s in hourly:
        tk = s["ticker"]
        P(f"\n===== {tk}")
        try:
            P(cut(kget(f"/series/{tk}").get("series"), 3000))
            ms = kget("/markets", {"series_ticker": tk, "status": "settled", "limit": 1000, "min_close_ts": now - 2 * 86400}).get("markets") or []
            evs = {}
            for m in ms:
                evs.setdefault(m.get("event_ticker"), []).append(m)
            vol = sum(float(m.get("volume_fp") or m.get("volume") or 0) for m in ms)
            P(f"settled in the last 2 days: {len(ms)} markets in {len(evs)} events, {vol:.0f} contracts")
            for e, mm in list(sorted(evs.items()))[-3:]:
                P(f" event {e}: " + "; ".join(f"{m.get('ticker').split('-')[-1]} {m.get('yes_sub_title')} res={m.get('result')} vol={m.get('volume_fp') or m.get('volume')} open={m.get('open_time')} close={m.get('close_time')} exp={m.get('expiration_value')}" for m in sorted(mm, key=lambda m: str(m.get('ticker')))))
            if ms:
                P("one settled market in full:", cut(ms[0], 4000))
                tr = kget("/markets/trades", {"ticker": ms[0]["ticker"], "limit": 1000}).get("trades") or []
                P(f"its trades: {len(tr)}; first rows:", cut(tr[:3], 1200))
            op = kget("/markets", {"series_ticker": tk, "status": "open", "limit": 100}).get("markets") or []
            P(f"open now: {len(op)} markets: " + "; ".join(f"{m.get('ticker')} bid {m.get('yes_bid_dollars')} ask {m.get('yes_ask_dollars')} close {m.get('close_time')}" for m in op[:30]))
            for ev in sorted({m.get("event_ticker") for m in op})[:2] + sorted(evs)[-1:]:
                try:
                    P(f"event {ev}:", cut(kget(f"/events/{ev}").get("event"), 1500))
                    ld = kget(f"/live_data/events/{ev}")
                    d = (ld.get("live_data") or {}).get("details") or {}
                    ts = d.get("timeseries") or []
                    P(f"live_data keys {list((ld.get('live_data') or {}).keys())}, details keys {list(d.keys())}, timeseries {len(ts)} points")
                    P("details without the series:", cut({k: v for k, v in d.items() if k != "timeseries"}, 2500))
                    P("first 2 / last 3 points:", cut(ts[:2] + ts[-3:], 2500))
                except Exception as e:
                    P(f"event {ev} failed: {e}")
            if op:
                P("book of the first open market:", cut(kget(f"/markets/{op[0]['ticker']}/orderbook"), 1500))
        except Exception as e:
            P(f"{tk} failed: {e}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "look"
    {"look": look}[cmd](*sys.argv[2:3])
