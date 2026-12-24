#!/usr/bin/env python3
"""Gap 8, first look: rule G's bid (85c to under 98c, last hours before the planned stop) on every other downloaded number
ladder. Oldest two thirds of each series' events only.  python3 gaps/counts_other.py [series ...]"""
import collections
import datetime as dt
import glob
import re
import sys

sys.path[:0] = [".", "gaps"]
import counts_lib as L


def go(s, part="picking", hours=(0, 3), lo=.85, hi=.98, usd=25, lad=150, stop=None):
    ms = L.load(s)
    ev = L.events(ms)
    k = list(ev)
    cut = len(k) * 2 // 3
    k = k[:cut] if part == "picking" else k[cut:]
    usual = collections.Counter(dt.datetime.utcfromtimestamp(max(m["close"] for m in ev[e])).strftime("%H") for e in ev).most_common(1)
    b = []
    for e in k:
        plan = stop(ev[e]) if stop else max(m["close"] for m in ev[e])      # the latest close of the ladder (rungs may stop early)
        for m in ev[e]:
            t = (int(plan - hours[1] * 3600) + 3599) // 3600 * 3600
            while t < min(plan - hours[0] * 3600, m["close"]):
                q = L.quote(m, t)
                if q:
                    for side, bb, a in (("yes", q[0], q[1]), ("no", round(1 - q[1], 4), round(1 - q[0], 4))):
                        if lo <= bb < hi:
                            fr = a - bb >= .0199
                            p = round(bb + .01, 2) if fr else bb
                            got, _ = L.wait_fill(m, side, p, t, min(t + 3600, m["close"]), usd / p, fr)
                            if got > 0:
                                b.append(dict(L.bet(m, side, p, got, t), left=(plan - t) / 3600, front=fr))
                t += 3600
    r, l, out = collections.Counter(), collections.Counter(), []
    for x in sorted(b, key=lambda x: (x["t"], x["m"])):
        room = min(usd - r[x["m"]], lad - l[x["ev"]])
        if room >= .5:
            q = min(1, room / x["cost"])
            r[x["m"]] += x["cost"] * q
            l[x["ev"]] += x["cost"] * q
            out.append(dict(x, cost=x["cost"] * q, pay=x["pay"] * q, sh=x["sh"] * q))
    return out, len(k), usual


if __name__ == "__main__":
    ss = sys.argv[1:] or sorted(re.search(r"tapes_(\w+)\.json", f)[1] for f in glob.glob(L.DIR + "/tapes_*.gz"))
    for s in ss:
        for h in ((0, 3), (3, 12), (12, 36)):
            b, n, u = go(s, hours=h)
            if len({x["ev"] for x in b}) >= 5:
                print(L.line(f"{s} {n}ev close {u[0][0]}h | {h[0]}-{h[1]}h", b).replace("staked", "$"))
