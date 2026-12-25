#!/usr/bin/env python3
"""Gap 4 (b): Polymarket's hourly "Bitcoin above X at 3 PM" ladder against Kalshi's hourly ladder that ends the same
second, on our recorder's real books. Polymarket settles on Binance's price, Kalshi on its own 60-second average, so the
Kalshi price is moved by the usual Binance-Kalshi gap of the last 3 hours.
TRAP (cost us an hour): taking the worst of Kalshi's read before AND after the Polymarket read looks careful but peeks: it
keeps the bets where the price came back. +$17 per $100 with it, -$5 with the earlier read alone. So the fair price here
uses only Kalshi's read before, moved with Binance's second-by-second price up to LAG seconds before the Polymarket read.
  python3 gaps/linked_poly.py build <from> <to> <out.pkl>
"""
import collections
import datetime as dt
import glob
import gzip
import json
import math
import pickle
import re
import sys
from statistics import NormalDist, median

import kcrypto as kc
from gaps.linked_books import parse

N = NormalDist()
MO = {m: i + 1 for i, m in enumerate("january february march april may june july august september october november december".split())}
C = {"bitcoin": "BTC", "ethereum": "ETH", "solana": "SOL", "xrp": "XRP"}
R = re.compile(r"^(bitcoin|ethereum|solana|xrp)-above-(\d+)(?:pt(\d+))?(k?)-on-(\w+)-(\d+)(?:-(20\d\d))?(?:-(\d+)([ap]m)-et)?$")


def pslug(s):
    m = R.match(s)
    if not m:
        return None
    k = float(m[2] + ("." + m[3] if m[3] else "")) * (1000 if m[4] else 1)
    h = 12 if not m[8] else int(m[8]) % 12 + (12 if m[9] == "pm" else 0)
    cl = int(dt.datetime(int(m[7] or 2026), MO[m[5]], int(m[6]), h, tzinfo=dt.timezone.utc).timestamp()) + 5 * 3600
    return C[m[1]], k, cl, "hour" if m[8] else "day"


UD = re.compile(r"^(btc|eth|sol|xrp|doge|bnb|hype)-updown-(1h|4h|15m)-(\d{10})$")
UDL = {"1h": 3600, "4h": 14400, "15m": 900}


def fair(rungs, k):
    """Kalshi's chance of ending above k from [(strike, bid, ask)], straight line between the two rungs in moves."""
    lo = [r for r in rungs if r[0] <= k]
    hi = [r for r in rungs if r[0] >= k]
    if not lo or not hi:
        return None
    a, b = max(lo), min(hi)
    if b[2] - b[1] > 0.12 or a[2] - a[1] > 0.12 or b[0] / a[0] > 1.012:
        return None
    ma, mb = (min(max((x[1] + x[2]) / 2, 0.004), 0.996) for x in (a, b))
    if a[0] == b[0]:
        return ma
    za, zb = N.inv_cdf(ma), N.inv_cdf(mb)
    return N.cdf(za + (zb - za) * (k - a[0]) / (b[0] - a[0]))


LAGS = (1, 3, 10)
_NP = {}


def sec(c, t):
    """Binance's price at the end of the second before t (needs bt_cache/nf/kwarn or bt_cache/gap_linked/sec)."""
    import numpy as np
    t = int(t) - 1
    d = dt.datetime.fromtimestamp(t, dt.timezone.utc)
    k = (c, d.strftime("%Y%m%d"))
    if k not in _NP:
        _NP[k] = None
        for f in (f"bt_cache/nf/kwarn/spot_{c}USDT_{k[1][:6]}.npz", f"bt_cache/gap_linked/sec_{c}USDT_{k[1][:6]}.npz"):
            try:
                z = np.load(f)
                if k[1] in z.files:
                    _NP[k] = z[k[1]][0].astype(float)
                    break
            except FileNotFoundError:
                pass
    x = _NP[k]
    v = float(x[t % 86400]) if x is not None else 0.0
    return v if v > 0 else None


def build(a, b, out):
    coins = ("BTC", "ETH", "SOL", "XRP", "DOGE", "BNB", "HYPE")
    spot = {c: {int(k): v for k, v in kc.rjson(f"bt_cache/kc/spot_KX{c}15M.json.gz").items()} for c in coins}
    start = {c: {m["open"]: m["strike"] for m in kc.rjson(f"bt_cache/kc/markets_KX{c}15M.json.gz") if m["strike"]} for c in coins}
    basis = {}
    for c in C.values():
        g = {}
        for m in kc.rjson(f"bt_cache/kc/markets_KX{c}15M.json.gz"):
            x = [spot[c].get(m["open"] - 60 * i) for i in (0, 1)]
            if None not in x and m["strike"]:
                g[m["open"]] = m["strike"] / (sum(x) / 2)
        ks = sorted(g)
        basis[c] = {k: median(g[x] for x in ks[max(0, i - 11):i + 1]) for i, k in enumerate(ks)}
    kb, rows, lastk = {}, [], {}       # lastk: second of the last Kalshi read of a round = before Polymarket's books were asked for
    files = [f for f in sorted(glob.glob("bt_cache/rec_linked/*.gz")) if a <= f.split("rec-")[1][:8] <= b]
    for f in files:
        pol = []
        for ln in gzip.open(f, "rt"):
            x = json.loads(ln)
            if x["k"] == "kbook":
                if x.get("rt") is not None:
                    lastk[x["t"]] = max(lastk.get(x["t"], 0), x["t"] + x["rt"])
                p = parse(x["tk"])
                if p and p[1] == "D" and p[3][0] == "T":
                    kb.setdefault((p[0], p[2]), collections.defaultdict(dict))[float(p[3][1:])][x["t"]] = (
                        x["yb"][0][0] if x["yb"] else 0.0, 1 - x["nb"][0][0] if x["nb"] else 1.0, x["t"] + (x.get("rt") or 0))
            elif x["k"] == "pbook":
                p = pslug(x["s"])
                if p:
                    pol.append((x, p))
                u = UD.match(x["s"])
                if u:                      # up / down round: the line is Kalshi's own number at the round's start
                    c, w = u[1].upper(), int(u[3])
                    if start[c].get(w):
                        pol.append((x, (c, start[c][w], w + UDL[u[2]], "ud" + u[2])))
        for x, (c, k, cl, kind) in pol:
            t = x["t"]
            if not 60 <= cl - t <= 3 * 3600 or (c, cl) not in kb:
                continue
            ud = kind.startswith("ud")
            bs = 1.0 if ud else basis[c].get(t // 900 * 900)
            end = start[c].get(cl) if ud else spot[c].get(cl)
            if not bs or end is None:
                continue
            tp = t + (x.get("rt") if x.get("rt") is not None else 20)
            if not 0 <= tp - t <= 58:
                continue
            fs = []
            # TRAP (second helper): the recorder stamps a Polymarket book when the whole batch is back, up to 23 s after it was
            # really read (middle 4 s). Binance "3 s before the stamp" can be later than the book = a peek at the future.
            # The last entry uses only what was known before the batch was asked for.
            safe = lastk.get(t)
            for lag in LAGS + ((tp - safe,) if safe and safe <= tp else ()):
                now = sec(c, tp - lag + 1)
                rs = []
                for s, h in kb[c, cl].items():
                    q = [u for u in h if u <= t + 2 and u >= t - 200 and h[u][2] < tp]
                    if q and now:
                        bid, ask, tk = h[max(q)]
                        old = sec(c, tk + 1)
                        if old:
                            rs.append((s * now / old, bid, ask))
                v = fair(rs, k * bs)
                if v is not None:
                    fs.append(v)
            if len(fs) < len(LAGS) + (1 if safe and safe <= tp else 0):
                continue
            rows.append((c, cl, t, kind, k, fs[0], fs[0], x["b"][:3], x["a"][:3], end >= k if ud else end > k, x["s"], x.get("rt"), fs, tp - safe if safe and safe <= tp else None))
        for key in [q for q in kb if q[1] < int(dt.datetime.strptime(f.split("rec-")[1][:11], "%Y%m%d-%H").replace(tzinfo=dt.timezone.utc).timestamp())]:
            del kb[key]
    pickle.dump(rows, open(out, "wb"))
    print(len(files), "files", len(rows), "looks with a Kalshi price", len({r[10] for r in rows}), "markets", len({(r[0], r[1]) for r in rows}), "coin-hours")


if __name__ == "__main__":
    build(*sys.argv[2:5])
