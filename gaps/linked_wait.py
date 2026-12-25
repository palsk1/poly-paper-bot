#!/usr/bin/env python3
"""Gap 4 (c): wait on Polymarket's hourly rounds at a price worked out from Kalshi's hourly ladder, fills from real trades.

  python3 gaps/linked_wait.py ud1h|ladder <from YYYYMMDD> <to> [lags 5,8]
Our free bid stands at (Kalshi's chance - margin), whole cents, both sides. Kalshi's ladder is our recorder's last read
(a minute old at most) moved with Binance's price by the second. A bid fills only when a taker really sold at a price
BELOW ours, for that trade's shares, at most $20 a market and side. Polymarket's trade times are about 3 s late, so the
price we quote uses only what was known LAG seconds before the printed time.
"""
import collections
import glob
import gzip
import json
import math
import sys
from statistics import median

import kcrypto as kc
from gaps.linked_books import parse
from gaps.linked_poly import C, UD, UDL, fair, pslug, sec


def ladders(a, b):
    """{(coin, close): [(read time, [(line, bid, ask)])]} from the recorder, one row a minute."""
    out = {}
    for f in sorted(glob.glob("bt_cache/rec_linked/*.gz")):
        if not a <= f.split("rec-")[1][:8] <= b:
            continue
        cur, rounds = {}, collections.defaultdict(dict)
        for ln in gzip.open(f, "rt"):
            if '"kbook"' not in ln[:14]:
                continue
            x = json.loads(ln)
            p = parse(x["tk"])
            if p and p[1] == "D" and p[3][0] == "T" and p[0] in ("BTC", "ETH", "SOL"):
                rounds[x["t"]][p[0], p[2], float(p[3][1:])] = (x["yb"][0][0] if x["yb"] else 0.0, 1 - x["nb"][0][0] if x["nb"] else 1.0, x["t"] + (x.get("rt") or 0))
        for t in sorted(rounds):
            cur.update(rounds[t])
            g = collections.defaultdict(list)
            for (c, cl, s), (bid, ask, tk) in cur.items():
                if 0 < cl - t <= 3700 and t - tk < 200:
                    g[c, cl].append((s, bid, ask, tk))
            for k, v in g.items():
                out.setdefault(k, []).append((max(x[3] for x in v), v))
    return out


def fair_at(L, c, cl, k, t):
    """Kalshi's chance of ending above k as known at second t (no later reads)."""
    rows = L.get((c, cl))
    if not rows:
        return None
    best = None
    for tk, v in rows:
        if tk < t:
            best = (tk, v)
        else:
            break
    if not best or t - best[0] > 130:
        return None
    now = sec(c, t)
    if not now:
        return None
    rs = []
    for s, bid, ask, tk in best[1]:
        old = sec(c, tk + 1)
        if old:
            rs.append((s * now / old, bid, ask))
    return fair(rs, k)


def run(what, a, b, lags=(5, 8), margins=(0.0, 0.01, 0.02, 0.03, 0.05), usd=20):
    with gzip.open(f"bt_cache/gap_linked/pres_{what}.json.gz", "rt") as h:
        res = json.load(h)
    start, basis = {}, {}
    for c in C.values():
        ms = [m for m in kc.rjson(f"bt_cache/kc/markets_KX{c}15M.json.gz") if m["strike"]]
        start[c] = {m["open"]: m["strike"] for m in ms}
        if what == "ladder":
            sp = {int(k): v for k, v in kc.rjson(f"bt_cache/kc/spot_KX{c}15M.json.gz").items()}
            g = {o: s / ((sp[o] + sp[o - 60]) / 2) for o, s in start[c].items() if o in sp and o - 60 in sp}
            ks = sorted(g)
            basis[c] = {k: median(g[x] for x in ks[max(0, i - 11):i + 1]) for i, k in enumerate(ks)}
    L = ladders(a, b)
    out = []
    for f in sorted(glob.glob(f"bt_cache/gap_linked/ptr_{what}_*.json.gz")):
        d = f.split("_")[-1][:8]
        if not a <= d <= b:
            continue
        with gzip.open(f, "rt") as h:
            tr = json.load(h)
        for slug, rows in tr.items():
            m = res[slug]
            p = [float(x) for x in m["p"]]
            if len(p) != 2 or max(p) < 0.99:
                continue
            up = p[0] > 0.5
            u = UD.match(slug)
            if u:
                c, w = u[1].upper(), int(u[3])
                k, cl, t0 = start[c].get(w), w + UDL[u[2]], w + 20
            else:
                q = pslug(slug)
                if not q:
                    continue
                c, k, cl, _ = q
                t0 = cl - 3600
            if not k or (c, cl) not in L:
                continue
            for lag in lags:
                have = collections.Counter()
                for t, px, z, s in rows:
                    if not t0 + lag < t < cl - 20:
                        continue
                    bs = basis[c].get(int(t - lag) // 900 * 900) if what == "ladder" else 1.0
                    if not bs:
                        continue
                    fr = fair_at(L, c, cl, k * bs, t - lag)
                    if fr is None:
                        continue
                    side, low, ff, won = ("up", px, fr, up) if s == "s" else ("down", 1 - px, 1 - fr, not up)
                    for mg in margins:
                        P = math.floor((ff - mg) * 100 + 1e-6) / 100
                        if 0.03 <= P <= 0.97 and low < P - 1e-9:
                            n = min(z, usd / P - have[mg, side])
                            if n >= 1:
                                have[mg, side] += n
                                out.append((lag, mg, c, cl, slug, side, P, n, won, ff, low, t))
    return out


def card(rows, label, extra=0.0):
    if not rows:
        return print(label, "none")
    by, cost, day = collections.defaultdict(float), 0, collections.defaultdict(float)
    for r in rows:
        x = r[7] * ((1 if r[8] else 0) - r[6] - extra)
        by[r[3]] += x
        day[r[3] // 86400] += x
        cost += r[7] * (r[6] + extra)
    v = sorted(by.values(), reverse=True)
    t = sum(v)
    m = t / len(v)
    sd = math.sqrt(sum((x - m) ** 2 for x in v) / max(1, len(v) - 1)) or 1
    print(f"{label:34s} fills {len(rows):5d} ends {len(v):4d} in ${cost:7.0f} P&L ${t:8.1f} (${t / len(day):6.2f} a day) per $100 {100 * t / cost:+6.2f} t {m / sd * math.sqrt(len(v)):+5.2f} "
          f"without best 5 ${sum(v[5:]):7.0f} worst day ${min(day.values()):.0f}")


if __name__ == "__main__":
    lags = tuple(int(x) for x in sys.argv[4].split(",")) if len(sys.argv) > 4 else (5, 8)
    R = run(sys.argv[1], sys.argv[2], sys.argv[3], lags)
    for lag in lags:
        for mg in (0.0, 0.01, 0.02, 0.03, 0.05):
            X = [r for r in R if r[0] == lag and r[1] == mg]
            card(X, f"{sys.argv[1]} lag {lag}s margin {mg}")
            for c in ("BTC", "ETH", "SOL"):
                card([r for r in X if r[2] == c], f"    {c}")
