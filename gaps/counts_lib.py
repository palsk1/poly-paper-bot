"""Gap 8 helpers: load the saved markets, quotes at a time, honest buys and honest waiting fills. Paper only."""
import bisect
import collections
import math

import khouse

DIR = "bt_cache/gap_counts"
SEALED = {}                       # series regex -> unix time; load() hides everything closing after it unless sealed=True


def fee(p):                       # Kalshi's buy-now fee per share (rounded up over 10 shares, as a $5-10 order pays it)
    return math.ceil(0.07 * 10 * p * (1 - p) * 100 - 1e-9) / 1000


class M(dict):
    __getattr__ = dict.get


def load(s, until=None):
    """[markets of a series with tapes], only those whose planned last day is before `until`"""
    ms = khouse.rj(f"{DIR}/list.json.gz")["markets"]
    tp = khouse.rj(f"{DIR}/tapes_{s}.json.gz", {}) or {}
    out = []
    for t, d in tp.items():
        m = ms.get(t)
        if not m or m["res"] not in ("yes", "no") or (until and m["close"] >= until):
            continue
        c = sorted(d["c"])
        lo = [x[1] for x in c if x[1]] + [x[2] for x in c if x[2]]
        # some series' hourly quotes come 100 times too small
        px = [x[1] / 1000 for x in d["tr"]]
        k = 1
        if lo and px and max(lo) < 0.0101 and max(px) > 0.03:
            k = 100
        c = [[x[0], None if x[1] is None else round(x[1] * k, 4), None if x[2] is None else round(x[2] * k, 4), x[3]] for x in c]
        out.append(M(m, c=c, ct=[x[0] for x in c], tr=d["tr"], tt=[x[0] for x in d["tr"]], full=d["full"], fix=k))
    return out


def events(ms):
    ev = collections.defaultdict(list)
    for m in ms:
        ev[m["ev"]].append(m)
    return dict(sorted(ev.items(), key=lambda kv: max(m["close"] for m in kv[1])))


def quote(m, t, fresh=6 * 3600):
    """(yes bid, yes ask) of the last finished hour at time t; None when there is none"""
    i = bisect.bisect_right(m["ct"], t) - 1
    if i < 0 or t - m["ct"][i] > fresh:
        return None
    b, a = m["c"][i][1], m["c"][i][2]
    b, a = (b or 0.0), (a if a else 1.0)
    return (b, a) if a > b else None


def last_trade(m, t):
    i = bisect.bisect_left(m["tt"], t) - 1
    return m["tr"][i][1] / 1000 if i >= 0 else None


def wait_fill(m, side, price, t0, t1, want, first=True):
    """shares bought by a waiting order for `side` at `price`, standing t0..t1. first=True: our price is better than every
    waiting order, so we are first at it. first=False: others wait there too, so only sales BELOW our price count."""
    got = 0.0
    i = bisect.bisect_left(m["tt"], t0)
    while i < len(m["tr"]) and m["tr"][i][0] <= t1:
        ts, y, n, ty = m["tr"][i]
        i += 1
        if side == "yes" and ty == 0:
            q = y / 1000
        elif side == "no" and ty == 1:
            q = 1 - y / 1000
        else:
            continue
        if q < price - 1e-6 or (first and q <= price + 1e-6):
            got += n
            if got >= want:
                return want, ts
    return got, None


def pay(m, side):
    return 1.0 if m["res"] == side else 0.0


def bet(m, side, price, sh, t, f=0.0):
    return {"ev": m["ev"], "t": t, "cost": sh * (price + f), "pay": sh * pay(m, side), "sh": sh, "m": m["t"], "side": side, "p": price}


def line(name, b):
    import exam
    if not b:
        return f"{name}: no bets"
    g = exam._groups(b, lambda x, i: x["ev"])
    rate, se = exam._rate_se(list(g.values()))
    C = sum(x["cost"] for x in b)
    P = sum(x["pay"] - x["cost"] for x in b)
    gs = sorted(g.values(), key=lambda r: r[2])
    h = len(gs) // 2
    hv = [100 * sum(r[0] for r in q) / max(1e-9, sum(r[1] for r in q)) for q in (gs[:h], gs[h:])]
    w = sorted(gs, key=lambda r: -r[0])[5:]
    n5 = 100 * sum(r[0] for r in w) / max(1e-9, sum(r[1] for r in w))
    worse = 100 * sum(x["pay"] - x["cost"] - 0.01 * x["sh"] for x in b) / C
    won = sum(x["pay"] > 0 for x in b)
    return (f"{name}: {len(b)} bets/{len(gs)} ev, won {won}, avg {C / sum(x['sh'] for x in b):.3f}, staked ${C:.0f}, P&L ${P:+.2f}, per $100 {100 * rate:+.2f} "
            f"[{100 * (rate - 1.645 * se):+.2f},{100 * (rate + 1.645 * se):+.2f}] halves {hv[0]:+.1f}/{hv[1]:+.1f} 1c worse {worse:+.2f} w/o best5 {n5:+.2f}")
