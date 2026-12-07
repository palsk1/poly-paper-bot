#!/usr/bin/env python3
"""Kalshi's hourly temperature rounds (7 Dec 2026, Jan: "do the weather dig"): KXTEMPNYCHS and friends.
PAPER ONLY. Reads public Kalshi data and public weather readings, never trades.

    python3 wxhour.py look     # probe nfx_wxhour_look: what these rounds are (series, rules, one event in full,
                               # the live number's shape, an order book, how much trades)
    python3 wxhour.py fetch S  # probe nfx_wxhour_fetch_<series>: every settled hour since 1 Oct: the rungs, 1-minute
                               # bid / ask of the whole hour, every trade, Kalshi's temperature index by the minute
                               # (resumable, saves as it goes) -> bt_cache/nf/wxhour/

How they work (contract terms NYCWINDEX.pdf): every hour one event, about 10 rungs one degree apart ("47 or above").
It settles on the Kalshi Weather Index at the full hour: the average of 8 airport stations' one-minute readings
(Synoptic Data), one value a minute, each PUBLISHED 5 MINUTES AFTER ITS MINUTE. So at the close the newest number
anyone sees on Kalshi is 5-6 minutes old, and whoever reads the stations directly is 5 minutes ahead.
"""
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import k15x
import kcrypto as kc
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


SERIES = ["KXTEMPNYCHS", "KXTEMPMIAH", "KXTEMPLAXHS", "KXTEMPCHIHS"]   # the four that trade (7 Dec 2026)
CACHE = os.path.join(k15x.ROOT, "bt_cache", "nf", "wxhour")
MIN_VOL = 20       # prices and trades only for rungs that traded at least this many contracts


def wp(series, kind):
    os.makedirs(CACHE, exist_ok=True)
    return os.path.join(CACHE, f"{kind}_{series}.json.gz")


def wx_idx(ev):
    """Kalshi's temperature index for one hour's event: {second: [temp_f, 1 if status normal else 0]} (None = failed)."""
    try:
        d = (kget(f"/live_data/events/{ev}").get("live_data") or {}).get("details") or {}
    except Exception:
        return None
    out = {}
    for q in d.get("timeseries") or []:
        v = q.get("v")
        if isinstance(v, dict) and v.get("temp_f") is not None:
            out[str(int(q.get("t") or 0) // 1000)] = [float(v["temp_f"]), 1 if v.get("status") == "normal" else 0]
    return out


def fetch(arg=None):
    t_go = time.time()
    budget = float(os.environ.get("WX_MIN", "200")) * 60
    kc.LOOKBACK_MIN = 61
    k15x.TAPE_SEC = 3700
    t1 = int(time.time()) - 2400
    for series in (arg.split(",") if arg else SERIES):
        t_s = time.time()
        old = {m["t"]: m for m in (k15x.rj(wp(series, "markets"), []) or [])}
        for m in k15x.list_all(series, k15x.START, t1):
            old[m["t"]] = m
        ms = sorted(old.values(), key=lambda m: m["close"])
        k15x.wj(wp(series, "markets"), ms)
        P(f"{series}: {len(ms)} settled rungs in {len({m['ev'] for m in ms})} hours, "
          f"{k15x.iso(ms[0]['close']) if ms else '-'} to {k15x.iso(ms[-1]['close']) if ms else '-'}, "
          f"{sum(m['vol'] for m in ms):,.0f} contracts ({time.time() - t_s:.0f}s)")
        if not ms:
            continue
        ix = k15x.rj(wp(series, "idx"), {}) or {}
        evs = sorted({m["ev"] for m in ms if m["ev"] not in ix}, reverse=True)
        bad = 0
        with ThreadPoolExecutor(4) as ex:
            for c0 in range(0, len(evs), 400):
                part = evs[c0:c0 + 400]
                for e, kv in zip(part, ex.map(wx_idx, part)):
                    if kv is None:
                        bad += 1
                    else:
                        ix[e] = kv
                k15x.wj(wp(series, "idx"), ix)
                P(f"   index {c0 + len(part)}/{len(evs)} ({time.time() - t_s:.0f}s)")
        P(f"  index: {len(evs)} asked, {bad} failed, {sum(1 for v in ix.values() if v)} hours with numbers ({time.time() - t_s:.0f}s)")
        act = [m for m in ms if m["vol"] >= MIN_VOL]
        cs = k15x.rj(wp(series, "candles"), {}) or {}
        kc._SAVE[0] = lambda: k15x.wj(wp(series, "candles"), cs)
        kc._BATCH_OK[0] = None
        kc.fetch_candles(act, cs)
        kc._SAVE[0] = None
        k15x.wj(wp(series, "candles"), cs)
        P(f"  prices: {sum(1 for m in act if cs.get(m['t']))} of {len(act)} rungs ({time.time() - t_s:.0f}s)")
        tr = k15x.rj(wp(series, "trades"), {}) or {}
        want = [m for m in sorted(act, key=lambda m: -m["close"]) if m["t"] not in tr]
        bad = 0
        with ThreadPoolExecutor(kc.WORKERS) as ex:
            for c0 in range(0, len(want), 400):
                part = want[c0:c0 + 400]
                for m, out in zip(part, ex.map(k15x.tape, part)):
                    if out is None:
                        bad += 1
                    else:
                        tr[m["t"]] = out
                k15x.wj(wp(series, "trades"), tr)
                P(f"   trades {c0 + len(part)}/{len(want)} ({time.time() - t_s:.0f}s)")
                if time.time() - t_go > budget:
                    break
        P(f"  trade lists: {len(want)} asked, {bad} failed, {len(tr)} kept, {sum(len(v) for v in tr.values()):,} trades, "
          f"empty lists {sum(1 for v in tr.values() if not v)} ({time.time() - t_s:.0f}s)")
        if time.time() - t_go > budget:
            P("time budget used up; run again to continue")
            break


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "look"
    {"look": look, "fetch": fetch}[cmd](*sys.argv[2:3])
