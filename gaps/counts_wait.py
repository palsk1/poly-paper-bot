#!/usr/bin/env python3
"""Gap 8, rule W: wait in line on the nearly sure side of number ladders (pump prices etc). Paper only, no keys.
Every full hour after opening: a rung whose likely side has its best buy order at 85c to under 98c (last finished hourly
quote). Bid 1c in front if the gap is 2c+, else join (then only sales BELOW our price count). Stands one hour. Held.
Cushion = how far the rung is from (last published number + a share of its last change), in usual misses of that guess.
  python3 gaps/counts_wait.py KXAAAGASD [open|sealed|all]"""
import collections
import datetime as dt
import re
import sys

sys.path[:0] = [".", "gaps"]
import counts_lib as L

MON = {m: i + 1 for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}


def evday(ev):
    g = re.search(r"-(\d\d)([A-Z]{3})(\d\d)", ev)
    return dt.date(2000 + int(g[1]), MON[g[2]], int(g[3])) if g else None


def num(v):
    try:
        return float(re.sub(r"[^\d.]", "", str(v)))
    except ValueError:
        return None


def values(*series):
    """day -> published number, from every market list row (settled values)"""
    import khouse
    out = {}
    for m in khouse.rj(f"{L.DIR}/list.json.gz")["markets"].values():
        if m["s"] in series and m["res"] in ("yes", "no"):
            v, d = num(m["v"]), evday(m["ev"])
            if v and d and "Above" not in str(m["v"]) and "elow" not in str(m["v"]):
                out[d] = v
    return out


def guess(V, day, now, pub=9):
    """(guess for `day`, usual miss) from numbers public at unix time now (the number of day X is out X pub:00 UTC)"""
    known = [d for d in V if dt.datetime(d.year, d.month, d.day, pub, tzinfo=dt.timezone.utc).timestamp() <= now]
    if len(known) < 15:
        return None
    known.sort()
    last = known[-1]
    h = (day - last).days
    if h < 1 or (day - last).days > 14:
        return None

    def g(x):
        a, b = V.get(x), V.get(x - dt.timedelta(1))
        if a is None or b is None:
            return None
        return a + (a - b) * sum(.6 ** i for i in range(1, h + 1))
    miss = []
    for x in known[-40:]:
        y = x + dt.timedelta(h)
        if y <= last and V.get(y) is not None and g(x) is not None:
            miss.append(abs(V[y] - g(x)))
    p = g(last)
    if p is None or len(miss) < 8:
        return None
    return p, max(1e-4, sum(miss) / len(miss))


def run(s, V, usd=10, pub=9, step=3600, until=None, since=None, lo=.85, hi=.98, strict=False):
    out = []
    ms = L.load(s)
    G = {}
    for m in ms:
        day = evday(m["ev"])
        if day is None or (since and day < since) or (until and day >= until) or not m["k"]:
            continue
        plan = min(m["close"], int(dt.datetime(day.year, day.month, day.day, 3, 59, tzinfo=dt.timezone.utc).timestamp()) + 3600)
        t = (m["open"] // step + 1) * step
        left = {}
        while t < plan:
            q = L.quote(m, t)
            if q:
                for side, b, a in (("yes", q[0], q[1]), ("no", round(1 - q[1], 4), round(1 - q[0], 4))):
                    if lo <= b < hi:
                        front = a - b >= .0199
                        p = round(b + .01, 2) if front else b
                        if (day, t) not in G:
                            G[day, t] = guess(V, day, t, pub) if V else None
                        g = G[day, t]
                        z = None
                        if g:
                            z = (g[0] - m["k"]) / g[1] * (1 if side == "yes" else -1)
                        got, _ = L.wait_fill(m, side, p, t, min(t + step, plan), usd / p, front and not strict)
                        if got > 0:
                            x = L.bet(m, side, p, got, t)
                            x.update(z=z, left=(plan - t) / 3600, front=front, day=str(day))
                            out.append(x)
            t += step
    return out


def capped(b, usd=10, evcap=50):
    """first fills first: at most usd a rung and evcap an event"""
    u, e, out = collections.Counter(), collections.Counter(), []
    for x in sorted(b, key=lambda x: (x["t"], x["m"])):
        r = min(usd - u[x["m"]], evcap - e[x["ev"]])
        if r < .5:
            continue
        k = min(1, r / x["cost"])
        y = dict(x, cost=x["cost"] * k, pay=x["pay"] * k, sh=x["sh"] * k)
        u[x["m"]] += y["cost"]
        e[x["ev"]] += y["cost"]
        out.append(y)
    return out


# rule G as written in backtest/gaps/counts_rule.md
FAM = {"KXAAAGASD": ("KXAAAGASD", "KXAAAGASW"), "KXAAAGASW": ("KXAAAGASD", "KXAAAGASW"), "KXAAAGASM": ("KXAAAGASD", "KXAAAGASW"),
       "KXDIESELD": ("KXDIESELD", "KXDIESELW"), "KXDIESELW": ("KXDIESELD", "KXDIESELW"), "KXDIESELMON": ("KXDIESELD",)}


def seal(s):
    d = sorted({evday(m["ev"]) for m in L.load(s) if evday(m["ev"])})
    return d[len(d) * 2 // 3], len(d)


if __name__ == "__main__":
    for s in sys.argv[1:]:
        cut, n = seal(s)
        V = values(*FAM.get(s, (s,)))
        b = run(s, V, until=cut)
        print(f"== {s}: {n} days, sealed from {cut}, picking dates only, numbers {len(V)}")
        print(L.line("all 85-98c", capped(b)))
        for a, c in ((.85, .90), (.90, .95), (.95, .98)):
            print(L.line(f" bid {a}-{c}", capped([x for x in b if a <= x["p"] - .01 * x["front"] < c])))
        for a, c in ((-99, 0), (0, 1), (1, 2), (2, 3), (3, 5), (5, 999)):
            print(L.line(f" cushion {a}..{c}", capped([x for x in b if x["z"] is not None and a <= x["z"] < c])))
        for a, c in ((0, 3), (3, 6), (6, 12), (12, 24), (24, 72), (72, 9999)):
            print(L.line(f" hours left {a}-{c}", capped([x for x in b if a <= x["left"] < c])))
