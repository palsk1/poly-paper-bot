#!/usr/bin/env python3
"""Gap 4 (b, c): Kalshi's hourly rungs priced off the 15-minute round that ends the same second, on real trade lists.

  python3 gaps/linked_sim.py pick        # picking dates only (before 24 Nov 2026)
Fair price of a rung: the 15-minute round's last traded prices (buyers' and sellers', middle) turned into a cushion,
moved from its start price to the rung with the usual move of the last 60 Binance minutes.
wait: we keep a free bid at fair - margin (whole cents), re-set every second, LAG seconds behind; it only fills when
      somebody really sold into a LOWER bid than ours, and only as many contracts as were sold there.
take: only offers somebody else really bought at that moment, when our price said the same LAG seconds earlier.
"""
import bisect
import collections
import glob
import gzip
import json
import math
import sys
from statistics import NormalDist

import kcrypto as kc

N = NormalDist()
SEAL = 1795478400          # 24 Nov 2026 00:00 UTC: later dates are sealed
fee = lambda p: 0.07 * p * (1 - p)


def hours(coin, sealed=False):
    for f in sorted(glob.glob(f"bt_cache/gap_linked/ht_{coin}_*.json.gz")):
        with gzip.open(f, "rt") as h:
            for c, v in json.load(h).items():
                c = int(c)
                if (c >= SEAL) == sealed:
                    yield c, v


class Fair:
    def __init__(self, c, v, spot):
        self.c, self.s = c, v["s"]
        self.y = [(t, p) for t, p, s in v["q"] if s == "y"]
        self.n = [(t, p) for t, p, s in v["q"] if s == "n"]
        self.yt, self.nt = [a[0] for a in self.y], [a[0] for a in self.n]
        ps = [spot.get(c - 900 - 60 * i) for i in range(61)]        # known when the last 15 minutes start
        r = [math.log(ps[i] / ps[i + 1]) for i in range(60) if ps[i] and ps[i + 1]]
        self.sg = max(math.sqrt(sum(a * a for a in r) / len(r)), 1.5e-4) if len(r) > 30 else None

    def p15(self, t):
        i, j = bisect.bisect_right(self.yt, t) - 1, bisect.bisect_right(self.nt, t) - 1
        if i < 0 or j < 0:
            return None
        a, b = self.y[i][1], self.n[j][1]
        if a < b - 0.03 or a > b + 0.06:
            return None
        return min(max((a + b) / 2, 0.004), 0.996)

    def at(self, t, K):
        """(fair price of the rung, distance rung - start price in usual moves)"""
        p = self.p15(t)
        if p is None or not self.sg:
            return None
        T = max(self.c - t - 40, 12) / 60
        d = math.log(self.s / K) / (self.sg * math.sqrt(T))
        return N.cdf(N.inv_cdf(p) + d), d


def sim(coin, lag=2, margins=(0.01, 0.02, 0.03, 0.05), sealed=False, size=10, first=870, last=20):
    spot = {int(k): x for k, x in (kc.rjson(f"bt_cache/kc/spot_KX{coin}15M.json.gz") or {}).items()}
    out = []
    for c, v in hours(coin, sealed):
        F = Fair(c, v, spot)
        if not F.sg:
            continue
        for tk, K, res, op, tr in v["r"]:
            for t, yp, n, s in tr:
                left = c - t
                if not last <= left <= first:
                    continue
                g = F.at(t - lag, K)
                if not g:
                    continue
                fair, d = g
                # wait: s == "n" -> somebody sold Yes into bids at yp; s == "y" -> somebody bought Yes = sold No at 1 - yp
                side, low, fr, won = ("yes", yp, fair, res == "yes") if s == "n" else ("no", 1 - yp, 1 - fair, res == "no")
                for m in margins:
                    P = math.floor((fr - m) * 100 + 1e-6) / 100
                    if 0.02 <= P <= 0.98 and low < P - 1e-9:
                        out.append(("wait", m, coin, c, tk, side, left, abs(d), P, min(n, size), won, fr, n, low, t))
                # take: the taker's own trade, had we been him
                side, p, fr, won = ("yes", yp, fair, res == "yes") if s == "y" else ("no", 1 - yp, 1 - fair, res == "no")
                e = fr - p - fee(p)
                for m in margins:
                    if e > m and 0.02 <= p <= 0.98:
                        out.append(("take", m, coin, c, tk, side, left, abs(d), p, min(n, size), won, fr, n, p, t))
    return out


def cap(rows, most=10):
    """At most `most` contracts per rung and side."""
    have, out = collections.Counter(), []
    for r in sorted(rows, key=lambda r: r[14]):
        k = (r[4], r[5])
        q = min(r[9], most - have[k])
        if q >= 1:
            have[k] += q
            out.append(r[:9] + (q,) + r[10:])
    return out


def card(rows, label, days):
    if not rows:
        print(f"{label:46s} none")
        return
    by, cost, pnl = collections.defaultdict(float), 0, 0
    for r in rows:
        q, P = r[9], r[8]
        x = q * ((1 if r[10] else 0) - P - (fee(P) if r[0] == "take" else 0))
        by[r[3]] += x
        cost += q * P
        pnl += x
    v = list(by.values())
    m = pnl / len(v)
    sd = math.sqrt(sum((a - m) ** 2 for a in v) / max(1, len(v) - 1)) or 1
    print(f"{label:46s} fills {len(rows):6d} hours {len(v):5d} in ${cost:9.0f} P&L ${pnl:8.2f} per $100 {100 * pnl / cost:+6.2f}  t {m / (sd / math.sqrt(len(v))):+5.2f}  $/day {pnl / days:+.2f}")


if __name__ == "__main__":
    coins = sys.argv[2].split(",") if len(sys.argv) > 2 else ["ETH"]
    for coin in coins:
        for lag in (0, 1, 2, 5):
            R = sim(coin, lag)
            days = len({r[3] // 86400 for r in R}) or 1
            for kind in ("wait", "take"):
                for m in (0.01, 0.02, 0.03, 0.05):
                    X = [r for r in R if r[0] == kind and r[1] == m]
                    card(cap(X), f"{coin} lag {lag}s {kind} margin {m} all", days)
                    card(cap([r for r in X if r[7] < 0.3]), f"{coin} lag {lag}s {kind} margin {m} near start price", days)
