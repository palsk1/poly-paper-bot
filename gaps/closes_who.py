#!/usr/bin/env python3
"""Gap 3: what the waiting side earned, counted without peeking: only the FIRST $25 a market, price band and time bucket.
(closes_run.who scales the whole band down to $25 afterwards, which weighs quick movers too much: that was a fake +$10.)
python3 gaps/closes_who.py [series,series]"""
import collections, math, os, sys, time
sys.path.insert(0, os.getcwd())
from gaps import closes_run as c

COL = ["0-5m", "5-15m", "15-60m", "1-2h", "2-4h", "4-6h"]


def day(m):
    return time.strftime("%F", time.gmtime(m["close"]))


def table(D, side="wait", usd=25, since=0):
    A = collections.defaultdict(lambda: collections.defaultdict(lambda: [0.0, 0.0]))
    for s, ms in D.items():
        fam = c.FAM.get(s, "other")
        for m in ms:
            yes, room = m["res"] == "yes", {}
            for t, k, q, ty in m["tr"]:
                left = m["close"] - t
                if left < 0:
                    continue
                y = bool(ty) if side == "take" else not ty       # side we stand on: yes?
                p = k if y else 1000 - k
                key = (c.pb(p), c.tb(left))
                r = room.get(key, usd)
                if r <= 0:
                    continue
                n = min(q, r / (p / 1000)) if p else 0
                room[key] = r - n * p / 1000
                a = A[(fam,) + key][day(m)]
                a[0] += n * p / 1000
                a[1] += n * ((1 if yes == y else 0) - p / 1000)
    return A


def show(A, fams=None, bands=c.PO):
    for fam in fams or sorted({k[0] for k in A}):
        print(f"\n== {fam}: per $100 (days) [t]\n" + "price".ljust(8) + "".join(x.rjust(19) for x in COL))
        for b in bands:
            r = b.ljust(8)
            for x in COL:
                ev = list(A.get((fam, b, x), {}).values())
                C, W = sum(e[0] for e in ev), sum(e[1] for e in ev)
                if len(ev) < 8 or not C:
                    r += "-".rjust(19); continue
                rt = W / C
                se = math.sqrt(sum((e[1] - rt * e[0]) ** 2 for e in ev)) / C
                r += f"{100 * rt:+.2f} ({len(ev)}) [{min(99, rt / se) if se > 1e-9 else 99:+.1f}]".rjust(19)
            print(r)


if __name__ == "__main__":
    names = sys.argv[1].split(",") if len(sys.argv) > 1 else None
    D = c.load(names, since=int(os.environ.get("SINCE", c.T0)))
    show(table(D))
