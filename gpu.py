#!/usr/bin/env python3
"""Kalshi's GPU rental price bets (16 Dec 2026, Jan: "Research this extensively"). PAPER ONLY, reads public data.

Kalshi lists yes/no bets on what renting one Nvidia chip for an hour costs (A100, H100, H200, B200, RTX 5090 ...),
settled on the Ornn Compute Price Index (OCPI): weekly, monthly, quarterly rungs ("above $2.90?"). Ornn publishes a
daily settle value for free (data.ornn.com public API, no key, last ~3 months); hourly values are paid only.

    python3 gpu.py look     # probe nfx_gpu_look: every compute series, rules, settled / open markets, volume,
                            # order books, a sample event, and what Ornn's free API gives
    python3 gpu.py fetch    # probe nfx_gpu_fetch: every settled market + hourly bid / ask + every trade,
                            # Ornn daily history of every chip -> bt_cache/nf/gpu/k*.json.gz (gpurent.py owns the other files there)
    python3 gpu.py run      # offline: the tables in backtest/gpu.md
"""
import collections
import datetime as dt
import json
import math
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import backtest as bt
import bot
import khouse
import yesno

kget = yesno.kget
CACHE = os.path.join("bt_cache", "nf", "gpu")
MK = os.path.join(CACHE, "kmarkets.json.gz")
ORNN = os.path.join(CACHE, "kornn.json.gz")
WORDS = re.compile(r"GPU|H100|H200|B200|B300|A100|5090|RTX|COMPUTE|ORNN|BLACKWELL|HOPPER", re.I)
ORNN_API = "https://data.ornn.com/api/public-index/gpu/{}/index-history"
CHIPS = ["H100 SXM", "H100", "H200", "H200 SXM", "B200", "B300", "A100 SXM4", "A100", "RTX 5090", "RTX PRO 6000", "5090"]
LIFE = 120 * 86400


def P(*a):
    print(*a, flush=True)


def cut(x, n=2500):
    s = json.dumps(x, indent=1, default=str)
    return s[:n] + (" ...(cut)" if len(s) > n else "")


def its(s):
    return yesno.iso_ts(s)


def rj(p, d=None):
    return bt.rjson(p, d)


def wj(p, o):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    bt.wjson(p, o)


def ornn(chip):
    import urllib.parse
    import urllib.request
    url = ORNN_API.format(urllib.parse.quote(chip))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def gpu_series():
    res = kget("/series", {"include_volume": "true"})
    rows = []
    for s in res.get("series") or []:
        txt = f"{s.get('ticker')} {s.get('title')} {' '.join(map(str, s.get('tags') or []))}"
        if WORDS.search(txt) or str(s.get("category")) == "Commodities" and "comput" in txt.lower():
            rows.append(s)
    return sorted(rows, key=lambda s: str(s.get("ticker")))


def look(arg=None):
    rows = gpu_series()
    P(f"compute-looking series: {len(rows)}")
    for s in rows:
        P(f"  {s.get('ticker')} | {s.get('title')} | {s.get('category')} | {s.get('frequency')} | fee {s.get('fee_type')} x{s.get('fee_multiplier')} | vol {s.get('volume') or s.get('volume_fp')}")
    now = int(time.time())
    for s in rows:
        tk = s["ticker"]
        P(f"\n===== {tk}")
        try:
            P(cut(kget(f"/series/{tk}").get("series"), 2500))
            ms = []
            for path in ("/markets", "/historical/markets"):
                p = {"series_ticker": tk, "limit": 1000}
                if path == "/markets":
                    p["status"] = "settled"
                try:
                    ms += kget(path, p).get("markets") or []
                except Exception as e:
                    P(f"{path} failed {e}")
            evs = collections.defaultdict(list)
            for m in ms:
                evs[m.get("event_ticker")].append(m)
            vol = sum(float(m.get("volume_fp") or m.get("volume") or 0) for m in ms)
            P(f"settled: {len(ms)} markets in {len(evs)} events, {vol:.0f} contracts")
            for e, mm in list(sorted(evs.items()))[-2:]:
                P(f" event {e}: " + "; ".join(f"{m.get('yes_sub_title')} res={m.get('result')} vol={m.get('volume_fp') or m.get('volume')} exp={m.get('expiration_value')}" for m in sorted(mm, key=lambda m: str(m.get('ticker')))))
            if ms:
                m0 = sorted(ms, key=lambda m: str(m.get("close_time")))[-1]
                P("newest settled market in full:", cut(m0, 3500))
            op = kget("/markets", {"series_ticker": tk, "status": "open", "limit": 200}).get("markets") or []
            ovol = sum(float(m.get("volume_fp") or m.get("volume") or 0) for m in op)
            oi = sum(float(m.get("open_interest_fp") or m.get("open_interest") or 0) for m in op)
            P(f"open now: {len(op)} markets, {ovol:.0f} contracts traded, open interest {oi:.0f}")
            for m in sorted(op, key=lambda m: (str(m.get("close_time")), str(m.get("ticker"))))[:25]:
                P(f"  {m.get('ticker')} {m.get('yes_sub_title')} bid {m.get('yes_bid_dollars')} ask {m.get('yes_ask_dollars')} last {m.get('last_price_dollars')} vol {m.get('volume_fp')} oi {m.get('open_interest_fp')} close {m.get('close_time')}")
            if op:
                busiest = max(op, key=lambda m: float(m.get("volume_fp") or 0))
                P("book of the busiest open market:", busiest.get("ticker"), cut(kget(f"/markets/{busiest['ticker']}/orderbook"), 1500))
                P("its trades (newest 30):", cut((kget("/markets/trades", {"ticker": busiest["ticker"], "limit": 30}).get("trades") or []), 2500))
                ev = busiest.get("event_ticker")
                try:
                    P(f"event {ev}:", cut(kget(f"/events/{ev}").get("event"), 1500))
                    ld = kget(f"/live_data/events/{ev}")
                    P("live_data:", cut(ld, 2000))
                except Exception as e:
                    P(f"event/live_data {ev} failed: {e}")
        except Exception as e:
            P(f"{tk} failed: {e}")
    P("\n===== Ornn free API")
    for c in CHIPS:
        try:
            d = ornn(c)
            P(f"{c}: type {type(d).__name__}, size {len(d) if hasattr(d, '__len__') else '?'}: {cut(d, 900)}")
        except Exception as e:
            P(f"{c}: failed {str(e)[:150]}")


def series_markets(s):
    rows = []
    for path in ("/markets", "/historical/markets"):
        cur = None
        for _ in range(60):
            p = {"series_ticker": s, "limit": 1000}
            if path == "/markets":
                p["status"] = "settled"
            if cur:
                p["cursor"] = cur
            try:
                r = kget(path, p)
            except Exception as e:
                P(f"  {s} {path} failed: {str(e)[:100]}")
                break
            got = r.get("markets") or []
            rows += got
            cur = r.get("cursor")
            if not cur or not got:
                break
    ok = {}
    for m in rows:
        tk = str(m.get("ticker") or "")
        res = str(m.get("result") or "").lower()
        o, c = its(m.get("open_time")), its(m.get("close_time"))
        if not tk or tk in ok or res not in ("yes", "no") or not o or not c or not str(m.get("event_ticker") or "").startswith(s):
            continue
        ok[tk] = {"t": tk, "s": s, "ev": str(m.get("event_ticker") or ""), "q": str(m.get("title") or "")[:160],
                  "w": str(m.get("yes_sub_title") or "")[:80], "st": m.get("strike_type"),
                  "fl": bot.fnum(m.get("floor_strike"), None), "cap": bot.fnum(m.get("cap_strike"), None),
                  "open": o, "close": c, "exp": its(m.get("expected_expiration_time")) or its(m.get("expiration_time")),
                  "set": its(m.get("settlement_ts")) if m.get("settlement_ts") else None,
                  "ev_val": m.get("expiration_value"), "res": res,
                  "vol": bot.fnum(m.get("volume_fp") or m.get("volume"), 0),
                  "oi": bot.fnum(m.get("open_interest_fp") or m.get("open_interest"), 0),
                  "rule": str(m.get("rules_primary") or "")[:500], "rule2": str(m.get("rules_secondary") or "")[:500]}
    return ok


def tape_one(m):
    a, b = max(m["open"], m["close"] - LIFE), m["close"]
    cs = []
    for path in (f"/series/{m['s']}/markets/{m['t']}/candlesticks", f"/historical/markets/{m['t']}/candlesticks"):
        try:
            r = kget(path, {"start_ts": a - 3600, "end_ts": b, "period_interval": 60})
        except Exception:
            continue
        got = r.get("candlesticks") if isinstance(r, dict) else None
        if got:
            for c in got:
                t, bid, ask = yesno.k_candle(c)
                cs.append([t, bid, ask, bot.fnum(c.get("volume_fp") or c.get("volume"), 0)])
            break
    tr, done, _ = khouse.trades_span(m["t"], a, b, 20)
    tr.sort()
    return m["t"], {"c": cs, "tr": tr, "full": done}


def fetch(arg=None):
    os.makedirs(CACHE, exist_ok=True)
    od = rj(ORNN, {}) or {}
    for c in CHIPS:
        try:
            od[c] = {"got": int(time.time()), "data": ornn(c)}
            P(f"ornn {c}: ok")
        except Exception as e:
            P(f"ornn {c}: {str(e)[:120]}")
    wj(ORNN, od)
    have = rj(MK, None) or {"series": {}, "markets": {}}
    for s in gpu_series():
        tk = s["ticker"]
        ok = series_markets(tk)
        have["series"][tk] = {"title": s.get("title"), "freq": s.get("frequency"), "vol": s.get("volume_fp") or s.get("volume"),
                              "fee": [s.get("fee_type"), s.get("fee_multiplier")]}
        have["markets"].update(ok)
        P(f"{tk}: {len(ok)} settled, {sum(m['vol'] for m in ok.values()):.0f} contracts")
    wj(MK, have)
    lpath = os.path.join(CACHE, "klive.json.gz")
    lv = rj(lpath, {}) or {}
    evs = sorted({m["ev"] for m in have["markets"].values()} - set(lv))
    def one_ev(e):
        try:
            return e, kget(f"/live_data/events/{e}")
        except Exception as ex:
            return e, {"err": str(ex)[:120]}
    with ThreadPoolExecutor(4) as ex:
        for e, d in ex.map(one_ev, evs):
            lv[e] = d
    wj(lpath, lv)
    ok_ev = [e for e, d in lv.items() if "err" not in d]
    P(f"live_data: {len(ok_ev)} of {len(lv)} events answered; sample: {cut(lv[ok_ev[-1]], 1500) if ok_ev else '-'}")
    path = os.path.join(CACHE, "ktapes.json.gz")
    got = rj(path, {}) or {}
    todo = [m for t, m in sorted(have["markets"].items()) if t not in got and m["vol"] > 0]
    t0 = time.time()
    for i in range(0, len(todo), 100):
        with ThreadPoolExecutor(6) as ex:
            for tk, dd in ex.map(tape_one, todo[i:i + 100]):
                got[tk] = dd
        wj(path, got)
        P(f"tapes {len(got)} of {len(have['markets'])} ({time.time() - t0:.0f}s)")
        if time.time() - t0 > 4 * 3600:
            P("time's up, run again")
            break


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "look"
    {"look": look, "fetch": fetch}.get(cmd, look)(" ".join(sys.argv[2:]) or None)
