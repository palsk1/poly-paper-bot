#!/usr/bin/env python3
"""A bot that re-learns every week (13 Dec 2026, Jan: "it doesn't have to hold up for a decade... if it works for a
quarter, then we see what changes. We can change it again", "there's so many different markets", "don't do the slow
stuff"). Research only, PAPER ONLY: reads public Kalshi history, never trades.

Every old dig tested ONE fixed rule and then checked it months later, when markets had moved on. This tests the
opposite: a rule that is allowed to change every week. Each Monday it looks at the last few weeks of settled Kalshi
markets that close within 2 days (every category: sports, crypto, weather, economics, mentions, politics, ...),
finds the corners (category x price band x hours left x Yes/No) that made money at the real price + fee, and bets
only those corners the NEXT week. Scored only on the weeks it had not seen. If markets have short-lived mistakes, this
catches them; if they don't, it loses the fee like every blind rule.

    python3 kroll.py fetch [days]   # probe kr_fetch_120: settled markets + hourly bid/ask of their last 48 h
    python3 kroll.py report         # offline after `python3 store.py pull bt_cache/kr`: backtest/kroll.md tables

Data: bt_cache/kr/ (own folder of the shared price store).
"""
import collections
import datetime as dt
import gzip
import json
import math
import os
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import bot
import yesno

ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, "bt_cache", "kr")
OUT = os.path.join(ROOT, "backtest", "kroll.md")
kget = yesno.kget
DAY = 86400
T0 = time.time()
LOOK = 48             # hours of hourly candles before the close
PER_SERIES_DAY = 8    # at most this many markets of one series a day (keeps one huge family from filling the sample)
PER_DAY = 600         # at most this many markets a day
MIN_VOL = 500         # contracts traded in the market's life


def wj(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with gzip.open(tmp, "wt") as f:
        json.dump(obj, f)
    os.replace(tmp, path)


def rj(path, default=None):
    try:
        with gzip.open(path, "rt") as f:
            return json.load(f)
    except Exception:
        return default


def its(x):
    if not x:
        return 0
    try:
        return int(bot.parse_iso(x).timestamp())
    except Exception:
        return 0


# ================================================================ fetch
def categories():
    p = os.path.join(CACHE, "series.json.gz")
    have = rj(p)
    if have:
        return have
    out, cur = {}, None
    for _ in range(100):
        prm = {"limit": 1000}
        if cur:
            prm["cursor"] = cur
        r = kget("/series", prm)
        got = r.get("series") or []
        for s in got:
            out[s.get("ticker")] = [s.get("category"), s.get("frequency"), s.get("fee_type"), s.get("fee_multiplier")]
        cur = r.get("cursor")
        if not cur or not got:
            break
    wj(p, out)
    print(f"series: {len(out)}; categories {collections.Counter(v[0] for v in out.values()).most_common(20)}", flush=True)
    return out


def day_markets(d0):
    rows = []
    for path in ("/markets", "/historical/markets"):
        cur = None
        for _ in range(300):
            p = {"limit": 1000, "min_close_ts": d0, "max_close_ts": d0 + DAY - 1, "mve_filter": "exclude"}
            if path == "/markets":
                p["status"] = "settled"
            if cur:
                p["cursor"] = cur
            try:
                r = kget(path, p)
            except Exception as e:
                print(f"  {path} {time.strftime('%m-%d', time.gmtime(d0))}: {str(e)[:100]}", flush=True)
                break
            got = r.get("markets") or []
            rows += got
            cur = r.get("cursor")
            if not cur or not got:
                break
    out = {}
    for m in rows:
        tk = str(m.get("ticker") or "")
        if not tk or tk in out or m.get("result") not in ("yes", "no") or tk.startswith("KXMVE"):
            continue
        vol = bot.fnum(m.get("volume_fp") or m.get("volume"), 0)
        if vol < MIN_VOL:
            continue
        out[tk] = {"t": tk, "ev": m.get("event_ticker"), "s": str(m.get("event_ticker") or tk).split("-")[0],
                   "res": 1 if m.get("result") == "yes" else 0, "open": its(m.get("open_time")), "close": its(m.get("close_time")),
                   "vol": vol}
    return out


def crow(c):
    def px(b, k="close"):
        d = c.get(b) or {}
        v = d.get(k + "_dollars")
        return None if v in (None, "") else round(float(v) * 100, 2)
    pr = c.get("price") or {}
    lo = pr.get("low_dollars")
    return [int(c.get("end_period_ts") or 0), px("yes_bid"), px("yes_ask"), round(bot.fnum(c.get("volume_fp") or c.get("volume"), 0)),
            None if lo in (None, "") else round(float(lo) * 100, 2),
            None if pr.get("high_dollars") in (None, "") else round(float(pr["high_dollars"]) * 100, 2)]


def fixq(rows):
    vals = [x for r in rows for x in (r[1], r[2]) if x is not None]
    if vals and any(0 < x < 0.99 for x in vals) and max(vals) <= 1.01:
        for r in rows:
            for i in (1, 2, 4, 5):
                if r[i] is not None:
                    r[i] = round(r[i] * 100, 2)


def fetch(days=120):
    cats = categories()
    cut = its(kget("/historical/cutoff").get("market_settled_ts")) or 0
    print("historical cutoff", time.strftime("%Y-%m-%d", time.gmtime(cut)), flush=True)
    today = int(time.time()) // DAY * DAY
    rnd = random.Random(13)
    for d0 in range(today - days * DAY, today, DAY):
        name = os.path.join(CACHE, f"day_{time.strftime('%Y%m%d', time.gmtime(d0))}.json.gz")
        if os.path.exists(name):
            continue
        ms = day_markets(d0)
        # fast markets only: open at most 7 days; sample a mix of series
        fast = [m for m in ms.values() if m["close"] - m["open"] <= 7 * DAY]
        by = collections.defaultdict(list)
        for m in fast:
            by[m["s"]].append(m)
        pick = []
        for s, lst in by.items():
            rnd.shuffle(lst)
            pick += lst[:PER_SERIES_DAY]
        rnd.shuffle(pick)
        pick = pick[:PER_DAY]
        live = [m for m in pick if m["close"] >= cut]
        old = [m for m in pick if m["close"] < cut]
        groups = [live[i:i + 20] for i in range(0, len(live), 20)]

        def one(g):
            a = min(m["close"] for m in g) - LOOK * 3600 - 3600
            b = max(m["close"] for m in g) + 60
            for _ in range(3):
                try:
                    r = kget("/markets/candlesticks", {"market_tickers": ",".join(m["t"] for m in g), "start_ts": a, "end_ts": b, "period_interval": 60})
                    return g, {x.get("market_ticker"): [crow(c) for c in x.get("candlesticks") or []] for x in r.get("markets") or []}
                except Exception as e:
                    err = e
                    time.sleep(3)
            return g, {}

        def one_old(m):
            a, b = m["close"] - LOOK * 3600 - 3600, m["close"] + 60
            for path in (f"/historical/markets/{m['t']}/candlesticks", f"/series/{m['s']}/markets/{m['t']}/candlesticks"):
                try:
                    r = kget(path, {"start_ts": a, "end_ts": b, "period_interval": 60})
                except Exception:
                    continue
                rows = [crow(c) for c in r.get("candlesticks") or []]
                if rows:
                    return [m], {m["t"]: rows}
            return [m], {}
        out = {}
        with ThreadPoolExecutor(6) as ex:
            for g, got in list(ex.map(one, groups)) + list(ex.map(one_old, old)):
                for m in g:
                    rows = [r for r in got.get(m["t"]) or [] if m["close"] - LOOK * 3600 - 3600 <= r[0] <= m["close"] + 60]
                    if rows:
                        fixq(rows)
                        m["cat"] = (cats.get(m["s"]) or [None])[0]
                        m["c"] = rows
                        out[m["t"]] = m
        wj(name, out)
        print(f"{time.strftime('%Y-%m-%d', time.gmtime(d0))}: {len(ms)} settled ({len(fast)} fast) -> {len(pick)} picked, "
              f"{len(out)} with prices; categories {dict(collections.Counter(m['cat'] for m in out.values()).most_common(6))} "
              f"({time.time() - T0:.0f}s)", flush=True)
        if time.time() - T0 > 270 * 60:
            print("out of time, run again", flush=True)
            return


# ================================================================ analysis
HOURS = (1, 2, 4, 8, 16, 24, 36)
BANDS = [(1, 10), (10, 25), (25, 40), (40, 60), (60, 75), (75, 90), (90, 99)]


def kfee(p):              # cents a contract, Kalshi's taker fee (rounded up per order; ignored here)
    return 7.0 * (p / 100) * (1 - p / 100)


def snaps():
    """One row per (market, hours before close): the real ask of Yes and of No (100 - bid) at that hour, and what
    buying each paid. Hour h = the last candle ending at or before close - h hours, at most 2 hours old."""
    out = []
    import glob
    for f in sorted(glob.glob(os.path.join(CACHE, "day_*.json.gz"))):
        for m in (rj(f, {}) or {}).values():
            rows = m["c"]
            for h in HOURS:
                T = m["close"] - h * 3600
                if T < m["open"] + 600:
                    continue
                q = None
                for r in rows:
                    if r[0] > T:
                        break
                    if r[1] is not None and r[2] is not None and 0 < r[1] < r[2] < 100:
                        q = r
                if not q or T - q[0] > 2 * 3600:
                    continue
                bid, ask = q[1], q[2]
                if ask - bid > 10:
                    continue
                out.append({"t": T, "ev": m["ev"], "s": m["s"], "cat": m.get("cat") or "?", "h": h, "bid": bid, "ask": ask,
                            "res": m["res"], "wk": (T - 4 * DAY) // (7 * DAY)})     # weeks start Monday 00:00 UTC
    return out


def band(p):
    for lo, hi in BANDS:
        if lo <= p < hi:
            return f"{lo}-{hi}"
    return None


def cells(s):
    """The two bets one snapshot offers: Yes at the ask, No at 100 - bid. -> [(cell key, price, won)]"""
    out = []
    for side, px, won in (("Y", s["ask"], s["res"]), ("N", 100 - s["bid"], 1 - s["res"])):
        b = band(px)
        if b:
            out.append(((s["cat"], side, b, s["h"]), px, won))
    return out


def roll(S, train_wks=6, min_ev=25, edge=2.0, both_halves=True, level="cat", stake=10.0):
    """Walk forward week by week. Train: the last `train_wks` weeks. A cell is picked if buying it made `edge`+ cents a
    contract after the fee, over `min_ev`+ separate events, and (both_halves) in both halves of the training weeks.
    Test: the next week, every snapshot in a picked cell, one bet per (event, cell). Returns the test bets."""
    wks = sorted(set(s["wk"] for s in S))
    byw = collections.defaultdict(list)
    for s in S:
        byw[s["wk"]].append(s)
    bets = []
    for i, w in enumerate(wks):
        if i < train_wks:
            continue
        tr = [s for x in wks[i - train_wks:i] for s in byw[x]]
        mid = wks[i - train_wks // 2]
        acc = collections.defaultdict(lambda: [[], [], set()])
        for s in tr:
            for key, px, won in cells(s):
                k = key if level == "cat" else key[1:]
                v = won * 100 - px - kfee(px)
                acc[k][0 if s["wk"] < mid else 1].append(v)
                acc[k][2].add(s["ev"])
        good = set()
        for k, (a, b, evs) in acc.items():
            n = len(a) + len(b)
            if len(evs) < min_ev or not n:
                continue
            avg = (sum(a) + sum(b)) / n
            if avg < edge:
                continue
            if both_halves and (not a or not b or sum(a) / len(a) <= 0 or sum(b) / len(b) <= 0):
                continue
            good.add(k)
        seen = set()
        for s in byw[w]:
            for key, px, won in cells(s):
                k = key if level == "cat" else key[1:]
                if k not in good or (s["ev"], k) in seen:
                    continue
                seen.add((s["ev"], k))
                n = stake / ((px + kfee(px)) / 100)
                bets.append({"ev": s["ev"], "t": s["t"], "cost": stake, "pay": n * won, "cell": k, "wk": w, "px": px, "cat": s["cat"]})
    return bets


def p100(b):
    c = sum(x["cost"] for x in b)
    return 100 * (sum(x["pay"] for x in b) - c) / c if c else 0.0


def gband(bets, B=400, seed=5):
    by = collections.defaultdict(lambda: [0.0, 0.0])
    for b in bets:
        by[b["ev"]][0] += b["cost"]
        by[b["ev"]][1] += b["pay"]
    gs = list(by.values())
    if len(gs) < 10:
        return None, None
    rnd = random.Random(seed)
    v = []
    for _ in range(B):
        c = p = 0.0
        for _ in range(len(gs)):
            x = gs[rnd.randrange(len(gs))]
            c += x[0]
            p += x[1]
        v.append(100 * (p - c) / c)
    v.sort()
    return v[int(0.05 * B)], v[int(0.95 * B)]


def report():
    S = snaps()
    wks = sorted(set(s["wk"] for s in S))
    print(f"snapshots {len(S)}, events {len(set(s['ev'] for s in S))}, weeks {len(wks)}; categories "
          f"{collections.Counter(s['cat'] for s in S).most_common(12)}")
    # blind baselines
    allb = []
    for s in S:
        for key, px, won in cells(s):
            n = 10 / ((px + kfee(px)) / 100)
            allb.append({"ev": s["ev"], "cost": 10.0, "pay": n * won, "side": key[1]})
    print(f"blind: every Yes {p100([b for b in allb if b['side'] == 'Y']):+.2f}, every No {p100([b for b in allb if b['side'] == 'N']):+.2f} per $100")
    rows = []
    print("\n| Learner | Bets | Events | Weeks bet | Per $100 (unseen weeks) | Luck range | Weeks ahead |\n|---|---|---|---|---|---|---|")
    for level in ("cat", "all"):
        for tw in (2, 3, 4, 6):
            for edge in (1.0, 3.0):
                for bh in (True, False):
                    b = roll(S, tw, 25, edge, bh, level)
                    if not b:
                        continue
                    lo, hi = gband(b)
                    wk = collections.defaultdict(list)
                    for x in b:
                        wk[x["wk"]].append(x)
                    ahead = sum(1 for v in wk.values() if p100(v) > 0)
                    rows.append((level, tw, edge, bh, b))
                    print(f"| {level}, last {tw} wk, {edge:.0f}c+, {'both halves' if bh else 'any'} | {len(b)} | {len(set(x['ev'] for x in b))} | "
                          f"{len(wk)} | {p100(b):+.2f} | {lo if lo is None else round(lo, 2)} to {hi if hi is None else round(hi, 2)} | {ahead} of {len(wk)} |")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "fetch":
        fetch(int(sys.argv[2]) if len(sys.argv) > 2 else 120)
    elif cmd == "weeks":
        weeks(sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), sys.argv[5] == "1")
    elif cmd == "report":
        report()
    else:
        print(__doc__)


def weeks(level="cat", tw=3, edge=1.0, bh=False):
    S = snaps()
    b = roll(S, tw, 25, edge, bh, level)
    wk = collections.defaultdict(list)
    for x in b:
        wk[x["wk"]].append(x)
    for w in sorted(wk):
        v = wk[w]
        print(time.strftime("%Y-%m-%d", time.gmtime(w * 7 * DAY + 4 * DAY)), len(v), f"{p100(v):+.2f}",
              collections.Counter(x["cat"] for x in v).most_common(3), collections.Counter(x["cell"][1:3] if level == "cat" else x["cell"][:2] for x in v).most_common(4))
    by = collections.defaultdict(list)
    for x in b:
        by[x["cat"]].append(x)
    for c, v in sorted(by.items(), key=lambda kv: -len(kv[1])):
        print(" ", c, len(v), f"{p100(v):+.2f}")


if __name__ == "__main__":
    main()
