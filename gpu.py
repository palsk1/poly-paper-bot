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


# ---------------------------------------------------------------- the test (offline)
CHIP = {"KXH100": "H100 SXM", "KXH200": "H200", "KXB200": "B200", "KXA100": "A100 SXM4", "KXRTX5090": "RTX 5090"}
KINDS = {"WS": "weekly rungs", "W": "weekly (old)", "MON": "month-end value", "MS": "monthly average", "Q": "hit by quarter end",
         "MAX": "hit by year end"}
DAY = 86400
LOOK_H = (14 * 24, 7 * 24, 3 * 24, 24, 6)      # looks: hours before the close


def chip_kind(series):
    for pre, c in CHIP.items():
        if series.startswith(pre):
            return c, series[len(pre):]
    return None, None


def k_fee(p):
    return math.ceil(7 * p * (1 - p) * 100 - 1e-9) / 10000 if 0 < p < 1 else 0.0   # per contract, at 100 contracts


def index_all():
    """{chip: {day: value}}: gpurent's free window + web copies, plus the window saved by gpu.py fetch."""
    import gpurent
    idx = gpurent.index_days()
    od = rj(ORNN, {}) or {}
    for c, v in od.items():
        for r in ((v.get("data") or {}).get("data") or []):
            idx[c][r["timestamp"][:10]] = float(r["index_value"])
    lv = rj(os.path.join(CACHE, "klive.json.gz"), {}) or {}
    kl = collections.defaultdict(dict)
    for e, d in lv.items():
        det = ((d or {}).get("live_data") or {}).get("details") or {}
        c, _ = chip_kind(e.split("-")[0])
        if not c or det.get("interval") != "1d":
            continue
        for x in det.get("timeseries") or []:
            day = str(dt.datetime.fromtimestamp(x["t"] / 1000, dt.timezone.utc).date())
            kl[c][day] = float(x["v"])
    for c, dd in kl.items():
        for day, v in dd.items():
            idx[c].setdefault(day, v)        # Ornn's own file wins; Kalshi's copy fills older days
    return idx


def load_k():
    have = rj(MK, {}) or {}
    tp = rj(os.path.join(CACHE, "ktapes.json.gz"), {}) or {}
    ms = {}
    for t, m in (have.get("markets") or {}).items():
        c, k = chip_kind(m["s"])
        if c and k in KINDS:
            m["chip"], m["kind"] = c, k
            ms[t] = m
    # quotes 100 times too small (seen on other Kalshi series): repair as aim.k_load does
    for tk, v in tp.items():
        vals = [x for c in v["c"] for x in c[1:3] if x is not None]
        if vals and max(vals) <= 0.0101 and v["tr"] and max(t[1] for t in v["tr"]) > 20:
            for c in v["c"]:
                c[1] = None if c[1] is None else round(c[1] * 100, 4)
                c[2] = None if c[2] is None else round(c[2] * 100, 4)
    return ms, tp


def quote_at(v, t):
    """Newest hourly candle ending at or before t with both sides quoted -> (bid, ask) or None."""
    best = None
    for c in v.get("c") or []:
        if c[0] <= t and c[1] is not None and c[2] is not None and 0 < c[2] <= 1:
            best = c
    return (best[1], best[2]) if best and t - best[0] <= 6 * 3600 else None


def traded(v, t, w=DAY):
    return sum(r[2] for r in v.get("tr") or [] if t - w <= r[0] <= t + w)


def walk_known(idx, chip, t):
    """Last daily value public at t (a day's value counted from the next day 06:00 UTC, like gpurent)."""
    import gpurent
    kn = gpurent.known(idx.get(chip, {}), t)
    return kn[-1] if kn else None


def moves(idx, t, h):
    """Log changes over h days of every chip's daily index, only days public before t."""
    import gpurent
    out = []
    for c, s in idx.items():
        kn = gpurent.known(s, t)
        v = [math.log(x) for _, x in kn]
        out += [v[i + h] - v[i] for i in range(len(v) - h)]
    return out


def chance(idx, m, t):
    if m["kind"] not in ("WS", "W", "MON") or m.get("fl") is None:
        return None
    lk = walk_known(idx, m["chip"], t)
    if not lk:
        return None
    h = max(1, round((m["close"] - t) / DAY))
    mv = moves(idx, t, h)
    if len(mv) < 30:
        return None
    x = lk[1]
    return sum(1 for d in mv if x * math.exp(d) > m["fl"] + 1e-9) / len(mv)


def looks(ms, tp, idx):
    rows = []
    for tk, m in ms.items():
        v = tp.get(tk)
        if not v:
            continue
        for hrs in LOOK_H:
            t = m["close"] - hrs * 3600
            if t < m["open"] + 3600:
                continue
            q = quote_at(v, t)
            if not q:
                continue
            bid, ask = q
            rows.append({"t": t, "tk": tk, "m": m, "h": hrs, "bid": bid, "ask": ask, "mid": (bid + ask) / 2,
                         "gap": ask - bid, "vol": traded(v, t), "ch": chance(idx, m, t), "y": 1 if m["res"] == "yes" else 0})
    return rows


def bet(r, yes, extra=0.01, usd=10.0):
    p = (r["ask"] if yes else 1 - r["bid"]) + extra
    if not 0.02 <= p <= 0.98:
        return None
    p += k_fee(p)
    sh = usd / p
    win = r["y"] == 1 if yes else r["y"] == 0
    return {"ev": r["m"]["ev"], "t": r["t"], "cost": usd, "pay": sh if win else 0.0, "tk": r["tk"], "p": p, "yes": yes}


def show(name, bs, tries=1, log=False):
    import exam
    bs = [b for b in bs if b]
    if not bs:
        P(f"| {name} | 0 | | | | |")
        return None
    pnl = sum(b["pay"] - b["cost"] for b in bs)
    card = exam.score(bs, f"Kalshi GPU bets: {name}", tries=tries, log=log, quiet=True, src="gpu.py, backtest/gpu.md")
    won = sum(1 for b in bs if b["pay"] > 0)
    P(f"| {name} | {len(bs)} | {won} | {len({b['ev'] for b in bs})} | ${pnl:+.2f} | ${pnl / sum(b['cost'] for b in bs) * 100:+.2f} | {card.get('verdict')} |")
    return card


def run(arg=None):
    log = arg == "log"
    ms, tp = load_k()
    idx = index_all()
    P(f"# Kalshi GPU bets: {len(ms)} settled markets with a yes/no result, tapes for {sum(1 for t in ms if t in tp)}")
    by = collections.defaultdict(lambda: [0, 0, set(), 0.0, None, None])
    for m in ms.values():
        b = by[(m["chip"], m["kind"])]
        b[0] += 1
        b[1] += m["res"] == "yes"
        b[2].add(m["ev"])
        b[3] += m["vol"]
        b[4] = min(b[4] or 9e9, m["close"])
        b[5] = max(b[5] or 0, m["close"])
    P("\n| chip | kind | markets | yes | events | contracts | first close | last close |\n|---|---|---|---|---|---|---|---|")
    for (c, k), b in sorted(by.items()):
        P(f"| {c} | {KINDS[k]} ({k}) | {b[0]} | {b[1]} | {len(b[2])} | {b[3]:,.0f} | {bot.iso(dt.datetime.fromtimestamp(b[4], dt.timezone.utc))[:10]} | {bot.iso(dt.datetime.fromtimestamp(b[5], dt.timezone.utc))[:10]} |")
    tot = sum(m["vol"] for m in ms.values())
    P(f"\ncontracts traded in all: {tot:,.0f}")
    # does our index reproduce the settle value? (weekly / month-end, value known on the close day)
    chk = []
    for m in ms.values():
        if m["kind"] in ("WS", "W", "MON") and m.get("ev_val") not in (None, ""):
            d = dt.datetime.fromtimestamp(m["close"], dt.timezone.utc).date()
            try:
                ev_v = float(re.sub(r"[^0-9.]", "", str(m["ev_val"])))
            except ValueError:
                continue
            for dd in (d, d + dt.timedelta(1)):
                v = idx.get(m["chip"], {}).get(str(dd))
                if v:
                    chk.append((m["ev"], ev_v, v, str(dd) == str(d)))
                    break
    seen = {}
    for e, a, b, same in chk:
        seen[e] = (a, b)
    if seen:
        diffs = sorted(abs(a - b) for a, b in seen.values())
        P(f"\nsettle value vs Ornn's free DAILY number on that date: {len(seen)} events, gap median ${diffs[len(diffs) // 2]:.2f}, "
          f"within 5c: {sum(d <= 0.05 for d in diffs)}, over 20c: {sum(d > 0.2 for d in diffs)}")
    rows = looks(ms, tp, idx)
    P(f"\nlooks with a two-sided quote: {len(rows)}; gap (ask - bid) median {sorted(r['gap'] for r in rows)[len(rows) // 2] if rows else 0:.2f}; "
      f"with zero contracts traded in the day around: {sum(r['vol'] == 0 for r in rows)}")
    gaps = collections.Counter(min(5, int(r["gap"] * 100 // 5)) for r in rows)
    P("gap sizes: " + ", ".join(f"{k * 5}-{k * 5 + 4}c: {v}" for k, v in sorted(gaps.items())) + " (last = 25c+)")
    # forecast score
    sc = [r for r in rows if r["ch"] is not None]
    P(f"\n## Index guess vs price ({len(sc)} looks at weekly / month-end rungs)\n\n| hours left | price score | guess score | looks |\n|---|---|---|---|")
    for h in LOOK_H:
        rr = [r for r in sc if r["h"] == h]
        if rr:
            t_ = [r for r in rr if r["gap"] <= 0.10]
            if t_:
                P(f"| {h} (gap 10c or less) | {sum((r['mid'] - r['y']) ** 2 for r in t_) / len(t_):.3f} | {sum((r['ch'] - r['y']) ** 2 for r in t_) / len(t_):.3f} | {len(t_)} |")
            P(f"| {h} | {sum((r['mid'] - r['y']) ** 2 for r in rr) / len(rr):.3f} | {sum((r['ch'] - r['y']) ** 2 for r in rr) / len(rr):.3f} | {len(rr)} |")
    P("\n## Rules ($10 a bet, taker price + 1c + Kalshi fee, one bet per market at its first look that fits)\n")
    P("| rule | bets | won | events | P&L | per $100 | exam |\n|---|---|---|---|---|---|---|")

    def first(sel, yes_fn):
        out, done = [], set()
        for r in sorted(rows, key=lambda r: r["t"]):
            if r["tk"] in done or not sel(r):
                continue
            y = yes_fn(r)
            if y is None:
                continue
            done.add(r["tk"])
            out.append(bet(r, y))
        return out
    tries = 0
    rules = [
        ("guess 10c+ above the ask: buy Yes", lambda r: r["ch"] is not None and r["ch"] - r["ask"] >= 0.10, lambda r: True),
        ("same, gap 10c or less", lambda r: r["ch"] is not None and r["gap"] <= 0.10 and r["ch"] - r["ask"] >= 0.10, lambda r: True),
        ("same, gap 10c or less, traded that day", lambda r: r["ch"] is not None and r["gap"] <= 0.10 and r["vol"] > 0 and r["ch"] - r["ask"] >= 0.10, lambda r: True),
        ("same, weekly rungs only", lambda r: r["ch"] is not None and r["gap"] <= 0.10 and r["vol"] > 0 and r["m"]["kind"] == "WS" and r["ch"] - r["ask"] >= 0.10, lambda r: True),
        ("same, month-end only", lambda r: r["ch"] is not None and r["gap"] <= 0.10 and r["vol"] > 0 and r["m"]["kind"] == "MON" and r["ch"] - r["ask"] >= 0.10, lambda r: True),
        ("same, 3+ days out", lambda r: r["ch"] is not None and r["gap"] <= 0.10 and r["vol"] > 0 and r["h"] >= 72 and r["ch"] - r["ask"] >= 0.10, lambda r: True),
        ("same, under 3 days", lambda r: r["ch"] is not None and r["gap"] <= 0.10 and r["vol"] > 0 and r["h"] < 72 and r["ch"] - r["ask"] >= 0.10, lambda r: True),
        ("guess 10c+ below the bid: buy No, gap 10c or less, traded", lambda r: r["ch"] is not None and r["gap"] <= 0.10 and r["vol"] > 0 and r["bid"] - r["ch"] >= 0.10, lambda r: False),
        ("guess 10c+ below the bid: buy No", lambda r: r["ch"] is not None and r["bid"] - r["ch"] >= 0.10, lambda r: False),
        ("guess 20c+ off, either side", lambda r: r["ch"] is not None and (r["ch"] - r["ask"] >= 0.2 or r["bid"] - r["ch"] >= 0.2), lambda r: r["ch"] > r["mid"]),
        ("guess 10c+ off, last 24 h only", lambda r: r["ch"] is not None and r["h"] <= 24 and (r["ch"] - r["ask"] >= 0.1 or r["bid"] - r["ch"] >= 0.1), lambda r: r["ch"] > r["mid"]),
        ("always Yes (first look)", lambda r: True, lambda r: True),
        ("always No (first look)", lambda r: True, lambda r: False),
    ]
    for lo, hi in ((0.02, 0.15), (0.15, 0.40), (0.40, 0.60), (0.60, 0.85), (0.85, 0.98)):
        rules.append((f"Yes at {lo * 100:.0f}-{hi * 100:.0f}c, 3 days out", lambda r, lo=lo, hi=hi: r["h"] == 72 and lo <= r["ask"] < hi, lambda r: True))
        rules.append((f"No where Yes is {lo * 100:.0f}-{hi * 100:.0f}c, 3 days out", lambda r, lo=lo, hi=hi: r["h"] == 72 and lo <= r["bid"] < hi, lambda r: False))
    for k in ("WS", "MON", "MS"):
        rules.append((f"always No, {KINDS[k]}, 3 days out", lambda r, k=k: r["h"] == 72 and r["m"]["kind"] == k, lambda r: False))
    tries = len(rules)
    keep = {}
    for name, sel, yf in rules:
        bs = first(sel, yf)
        keep[name] = bs
        show(name, bs, tries=tries, log=log and name in ("same, gap 10c or less, traded that day", "guess 10c+ below the bid: buy No, gap 10c or less, traded"))
    main = [b for b in keep["same, gap 10c or less, traded that day"] if b]
    P("\n## The lead (guess 10c+ above the ask, gap 10c or less, traded that day) split up\n")
    for lab, f in (("by chip", lambda b: ms[b["tk"]]["chip"]), ("by settle month", lambda b: dt.datetime.fromtimestamp(ms[b["tk"]]["close"], dt.timezone.utc).strftime("%Y-%m")),
                   ("by price paid", lambda b: f"{int(b['p'] * 10) * 10}-{int(b['p'] * 10) * 10 + 9}c")):
        g = collections.defaultdict(list)
        for b in main:
            g[f(b)].append(b)
        P(f"{lab}: " + "; ".join(f"{k} {len(v)} bets ${sum(x['pay'] - x['cost'] for x in v):+.0f}" for k, v in sorted(g.items())))
    ev = collections.defaultdict(float)
    for b in main:
        ev[b["ev"]] += b["pay"] - b["cost"]
    top = sorted(ev.items(), key=lambda x: -x[1])
    P("best events: " + ", ".join(f"{e} ${v:+.0f}" for e, v in top[:8]))
    P("worst events: " + ", ".join(f"{e} ${v:+.0f}" for e, v in top[-5:]))
    tot = sum(ev.values())
    P(f"total ${tot:+.0f}; without the best 5 events ${tot - sum(v for _, v in top[:5]):+.0f}")
    half = sorted(main, key=lambda b: b["t"])
    mid = half[len(half) // 2]["t"] if half else 0
    for lab, hh in (("first half", [b for b in main if b["t"] < mid]), ("second half", [b for b in main if b["t"] >= mid])):
        if hh:
            P(f"{lab}: {len(hh)} bets ${sum(b['pay'] - b['cost'] for b in hh):+.0f} (${sum(b['pay'] - b['cost'] for b in hh) / sum(b['cost'] for b in hh) * 100:+.2f} per $100)")
    # biggest moves of the index week to week: how jumpy is it?
    P("\n## How jumpy the daily index is (all chips, free history)\n")
    for h in (1, 3, 7):
        mv = sorted(abs(x) for x in moves(idx, 2 ** 40, h))
        if mv:
            P(f"- {h} day(s): middle move {(math.exp(mv[len(mv) // 2]) - 1) * 100:.1f} in 100, 1 in 10 moves bigger than {(math.exp(mv[int(len(mv) * .9)]) - 1) * 100:.1f} in 100 ({len(mv)} moves)")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "look"
    {"look": look, "fetch": fetch, "run": run}.get(cmd, look)(" ".join(sys.argv[2:]) or None)
