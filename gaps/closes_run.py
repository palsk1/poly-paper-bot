#!/usr/bin/env python3
"""Gap 3, offline part: python3 gaps/closes_run.py who | rule ...   (needs bt_cache/gap_closes, see closes.py)
Only the picking dates (closes before CUT) are read unless SEALED=1 is set in the environment."""
import collections
import glob
import gzip
import json
import math
import os
import sys
import time

DIR = "bt_cache/gap_closes"
T0 = 1782864000          # 1 Jul 2026 00:00 UTC
CUT = 1792972800         # 26 Oct 2026 00:00 UTC: closes from here on are sealed
SEALED = os.environ.get("SEALED") == "1"
FAM = {"KXINXU": "index hourly", "KXNASDAQ100U": "index hourly", "KXDJI": "index hourly", "KXINX": "index daily", "KXNASDAQ100": "index daily",
       "KXINXW": "index weekly", "KXNASDAQ100W": "index weekly",
       "KXGOLDD": "metal daily", "KXSILVERD": "metal daily", "KXCOPPERD": "metal daily", "KXWTI": "energy daily", "KXBRENTD": "energy daily",
       "KXNATGASD": "energy daily", "KXGOLDW": "metal weekly", "KXSILVERW": "metal weekly", "KXCOPPERW": "metal weekly", "KXWTIW": "energy weekly",
       "KXBRENTW": "energy weekly", "KXNATGASW": "energy weekly", "KXGOLDH": "metal hourly", "KXSILVERH": "metal hourly", "KXWTIH": "energy hourly",
       "KXUST10AD": "yield daily", "KXUST2AD": "yield daily", "KXUST5AD": "yield daily", "KXUST7AD": "yield daily", "KXUST30AD": "yield daily"}


def rj(p):
    with gzip.open(p, "rt") as h:
        return json.load(h)


def load(names=None, since=T0):
    """-> {series: [market dict + c, tr]} for the allowed dates only."""
    mk, out = {}, {}
    for p in glob.glob(f"{DIR}/markets_*.json.gz"):
        mk.update(rj(p))
    for p in sorted(glob.glob(f"{DIR}/tapes_*.json.gz")):
        s = os.path.basename(p)[6:-8]
        if names and s not in names:
            continue
        T = rj(p)
        rows = []
        for m in mk.get(s, []):
            if m["t"] in T and since <= m["close"] and (m["close"] >= CUT) == SEALED:
                rows.append({**m, "s": s, "c": T[m["t"]]["c"], "tr": T[m["t"]]["tr"]})
        out[s] = rows
    return out


def tb(sec):
    for hi, n in ((300, "0-5m"), (900, "5-15m"), (3600, "15-60m"), (7200, "1-2h"), (14400, "2-4h"), (1e9, "4-6h")):
        if sec <= hi:
            return n


def pb(k):
    return "99" if k >= 985 else "97-98" if k >= 965 else "95-96" if k >= 945 else "90-94" if k >= 895 else "80-89" if k >= 795 else "50-79" if k >= 500 else \
        "20-49" if k > 205 else "11-20" if k > 105 else "6-10" if k > 55 else "2-5" if k > 15 else "1"


PO = ["99", "97-98", "95-96", "90-94", "80-89", "50-79", "20-49", "11-20", "6-10", "2-5", "1"]


def who(names=None):
    """What the waiting side earned, per price it paid and time left. Capped at $25 per market+band+time so one whale does not decide."""
    A = collections.defaultdict(lambda: collections.defaultdict(lambda: [0.0, 0.0]))
    for s, ms in load(names).items():
        n = 0
        for m in ms:
            yes = m["res"] == "yes"
            got = collections.defaultdict(lambda: [0.0, 0.0])
            for t, k, q, tyes in m["tr"]:
                left = m["close"] - t
                if left < 0:
                    continue
                p = 1000 - k if tyes else k          # the waiting side bought this price
                won = (not yes) if tyes else yes
                g = got[(pb(p), tb(left))]
                g[0] += q * p / 1000
                g[1] += q * ((1 if won else 0) - p / 1000)
                n += 1
            for key, (c, w) in got.items():
                f = min(1, 25 / c)
                for fam in (FAM.get(s, "other"), "all"):
                    a = A[(fam,) + key][m["ev"]]
                    a[0] += c * f
                    a[1] += w * f
        print(s, len(ms), "markets", len({m['ev'] for m in ms}), "events", n, "trades")
    fams = sorted({k[0] for k in A})
    for fam in fams:
        print(f"\n== {fam}: waiting side, per $100 (events) [t]")
        cols = ["0-5m", "5-15m", "15-60m", "1-2h", "2-4h", "4-6h"]
        print("price".ljust(8) + "".join(c.rjust(20) for c in cols))
        for b in PO:
            r = b.ljust(8)
            for c in cols:
                ev = list(A.get((fam, b, c), {}).values())
                if len(ev) < 8:
                    r += "-".rjust(20)
                    continue
                C, W = sum(e[0] for e in ev), sum(e[1] for e in ev)
                rt = W / C
                se = math.sqrt(sum((e[1] - rt * e[0]) ** 2 for e in ev)) / C
                r += f"{100 * rt:+.2f} ({len(ev)}) [{rt / se if se else 0:+.1f}]".rjust(20)
            print(r)


# ================================================================ the bid, minute by minute
def quote_at(c, t):
    """Last known [bid, ask] of Yes (tenths of a cent) at time t; None when nothing is known."""
    lo, hi = 0, len(c)
    while lo < hi:
        mid = (lo + hi) // 2
        if c[mid][0] <= t:
            lo = mid + 1
        else:
            hi = mid
    return c[lo - 1][1:] if lo else None


def implied(ms, t):
    """(price where Yes is 50c, half the 16c-84c width) read off the 'above' rungs of one event at time t."""
    pts = []
    for m in ms:
        q = quote_at(m["c"], t)
        if not q or q[0] is None or q[1] is None or q[1] - q[0] > 150 or m["lo"] is None:
            continue
        pts.append((m["lo"], (q[0] + q[1]) / 2))
    pts.sort()
    if len(pts) < 3:
        return None, None

    def cross(v):
        for (k0, p0), (k1, p1) in zip(pts, pts[1:]):
            if p0 >= v >= p1 and p0 > p1:
                return k0 + (p0 - v) / (p0 - p1) * (k1 - k0)
        return None
    mid, a, b = cross(500), cross(840), cross(160)
    return mid, (b - a) / 2 if a is not None and b is not None else None


def spots(ms, close, back, step=60):
    """{minute: (implied price, implied width)} for one event."""
    out = {}
    for t in range(close - back, close, step):
        x = implied(ms, t)
        if x[0] is not None:
            out[t] = x
    return out


def realized(sp, t, look=3600):
    """Usual one-minute move of the ladder's own price: 5-minute changes over the last hour, divided by sqrt(5)."""
    d = []
    for u in range(t - look + 300, t + 1, 300):
        a, b = sp.get(u - 300), sp.get(u)
        if a and b:
            d.append((b[0] - a[0]) ** 2)
    return math.sqrt(sum(d) / len(d) / 5) if len(d) >= 6 else None


def fills(m, side, t, px, front, until):
    """(contracts sold below our price, contracts sold at our price) to waiting buyers of our side after t."""
    below = at = 0.0
    for u, k, q, tyes in m["tr"]:
        if u <= t + 2 or u > until or (tyes == 1) == (side == "yes"):
            continue
        p = k if side == "yes" else 1000 - k
        if p < px:
            below += q
        elif p == px:
            at += q
    return below, at


def signals(D, first, last, level, top=990):
    """One row per market and side: the first minute between `first` and `last` minutes before the close where the
    leading side's best bid is level..top. Everything known then, plus what was sold to waiting buyers later."""
    out = []
    for s, ms in D.items():
        ev = collections.defaultdict(list)
        for m in ms:
            ev[m["ev"]].append(m)
        for e, g in ev.items():
            close = max(m["close"] for m in g)
            ladder = [m for m in g if m["st"] in ("greater", "greater_or_equal")]
            sp = None
            for m in g:
                for mn in range(first, last - 1, -1):
                    t = m["close"] - 60 * mn
                    q = quote_at(m["c"], t)
                    if not q or q[0] is None or q[1] is None:
                        continue
                    b, a = q
                    if b >= 500:
                        side, bid, ask = "yes", b, a
                    elif a <= 500:
                        side, bid, ask = "no", 1000 - a, 1000 - b
                    else:
                        continue
                    if not level <= bid <= top:
                        continue
                    if sp is None:
                        sp = spots(ladder, close, first * 60 + 3700) if len(ladder) >= 3 else {}
                    front = bid + 10 < ask
                    px = bid + 10 if front else bid
                    x, z, zi = sp.get(t), None, None
                    if x and m["lo"] is not None and m in ladder:
                        dist = (x[0] - m["lo"]) * (1 if side == "yes" else -1)
                        r = realized(sp, t)
                        z = dist / (r * math.sqrt(mn)) if r else None
                        zi = dist / x[1] if x[1] else None
                    bl, at = fills(m, side, t, px, front, m["close"])
                    out.append({"s": s, "ev": e, "t": t, "tk": m["t"], "mn": mn, "side": side, "bid": bid, "ask": ask, "px": px, "front": front,
                                "z": z, "zi": zi, "below": bl, "at": at, "won": m["res"] == side, "close": m["close"]})
                    break
    return out


def bets(rows, usd=10, model="careful", worse=0):
    """careful: contracts sold below our price, plus those at our price when we stood alone in front. best: all at or below."""
    out = []
    for r in rows:
        px = (r["px"] + worse * 10) / 1000
        got = r["below"] + (r["at"] if r["front"] or model == "best" else 0)
        n = min(int(usd / (r["px"] / 1000)), int(got))
        if n >= 1 and px < 1:
            out.append({"ev": time.strftime("%F", time.gmtime(r["close"])), "event": r["ev"], "t": r["t"], "cost": n * px, "pay": n * (1.0 if r["won"] else 0.0), "sh": n, "r": r})
    return out


def line(name, rows, **kw):
    b = bets(rows, **kw)
    if not b:
        return f"{name:44s} {len(rows)} signals, no fills"
    C, P = sum(x["cost"] for x in b), sum(x["pay"] - x["cost"] for x in b)
    g = collections.defaultdict(lambda: [0.0, 0.0])
    for x in b:
        g[x["ev"]][0] += x["cost"]
        g[x["ev"]][1] += x["pay"] - x["cost"]
    r = P / C
    se = math.sqrt(sum((v[1] - r * v[0]) ** 2 for v in g.values())) / C
    return (f"{name:44s} sig {len(rows):6d} fills {len(b):5d} lost {sum(not x['r']['won'] for x in b):4d} days {len(g):3d} per100 {100 * r:+6.2f} "
            f"t {r / se if se else 0:+.1f} P&L {P:+8.2f}")


def grid(names=None):
    D = load(names)
    fams = collections.defaultdict(dict)
    for s, ms in D.items():
        fams[FAM.get(s, "other")][s] = ms
    for fam, d in sorted(fams.items()):
        for first, last in ((5, 1), (15, 3), (60, 15), (180, 60)):
            R = signals(d, first, last, 900)
            print(f"\n== {fam}, {first} to {last} min before the close: {len(R)} signals")
            for lo, hi in ((900, 940), (950, 970), (980, 980), (990, 990)):
                x = [r for r in R if lo <= r["bid"] <= hi]
                if not x:
                    continue
                print(line(f"bid {lo}-{hi} careful", x))
                print(line(f"bid {lo}-{hi} best case", x, model="best"))
            for zk in ("z", "zi"):
                for bar in (1.5, 2.3, 3.0, 4.0):
                    x = [r for r in R if r[zk] is not None and r[zk] >= bar and r["bid"] <= 980]
                    if x:
                        print(line(f"bid 90-98c, {zk} >= {bar} careful", x))


if __name__ == "__main__":
    a = sys.argv[1:]
    {"who": who, "grid": grid}[a[0]](a[1].split(",") if len(a) > 1 else None)
