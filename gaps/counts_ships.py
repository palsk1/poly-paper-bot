#!/usr/bin/env python3
"""Gap 8, rule S: ship counts (IMF PortWatch) come out on Tuesday, often 30-60 minutes BEFORE Kalshi stops trading.
Buy the side the fresh number already decides, some seconds after the first robots did. Paper only, no keys.
Publish moment: dated by the robots' sweep (see trigger). Fills: real buy-now trades on the decided side after trigger + delay.
  python3 gaps/counts_ships.py"""
import collections
import datetime as dt
import sys

sys.path[:0] = ["/home/user/wt/counts", "/home/user/wt/counts/gaps", ".", "gaps"]
import counts_lib as L
import exam

S = "KXHORMUZWEEKLY KXSUEZWEEKLY KXBABELMANDEBWEEKLY KXPANAMAWEEKLY KXHORMUZPEAK KXHORMUZMAX".split()


def d(t, f="%m-%d %H:%M:%S"):
    return dt.datetime.utcfromtimestamp(t).strftime(f)


def weeks():
    wk = collections.defaultdict(list)
    for s in S:
        for m in L.load(s):
            wk[d(m["close"], "%y-%m-%d")].append(m)
    return dict(sorted(wk.items()))


def trigger(ms, n=4, span=10):
    """the sweep: the 10 seconds after 12:00 UTC with the most money made by buy-now orders, if they hit n+ markets, 97 of 100
    contracts bought the side that later paid, and no earlier such sweep of a third the size exists. A stand-in for the publish time
    (it uses the results, but only to date the publication, which a reader of the page would see for himself)."""
    c = max(m["close"] for m in ms)
    a = c - c % 86400 + 12 * 3600
    tr = sorted((x[0], m["t"], x[2], (x[3] == 1) == (m["res"] == "yes"), x[1] / 1000 if m["res"] == "yes" else 1 - x[1] / 1000) for m in ms for x in m["tr"] if a <= x[0] <= m["close"])
    best, j = [], 0
    for i in range(len(tr)):
        while tr[i][0] - tr[j][0] > span:
            j += 1
        w = tr[j:i + 1]
        win, tot = sum(x[2] for x in w if x[3]), sum(x[2] for x in w)
        if len({x[1] for x in w if x[3]}) >= n and win >= .97 * tot:
            best.append((sum(x[2] * (1 - x[4]) for x in w if x[3]), tr[j][0], tr[i][0]))
    if not best:
        return None
    top = max(best)
    return min((b for b in best if b[0] >= top[0] / 3), key=lambda b: b[1])[1:] + (round(top[0]),) if top[0] >= 30 else None


def buys(ms, t0, delay, hi=0.97, per=25, pot=300, share=1.0, lo=0.0):
    """decided-side buy-now trades after t0+delay at up to hi: we stand in for (a share of) those buyers"""
    ev = []
    for m in ms:
        for ts, y, n, ty in m["tr"]:
            if ts >= t0 + delay and ts <= m["close"]:
                side = "yes" if ty == 1 else "no"
                p = y / 1000 if side == "yes" else 1 - y / 1000
                if side == m["res"] and lo <= p <= hi:
                    ev.append((ts, m["t"], p, n * share, m))
    ev.sort(key=lambda x: x[:2])
    used, tot, out = collections.Counter(), 0, []
    for ts, t, p, n, m in ev:
        f = 0.07 * p * (1 - p)
        q = min(n, (per - used[t]) / (p + f), (pot - tot) / (p + f))
        if q < 1:
            continue
        b = L.bet(m, m["res"], p, q, ts, f)
        b["ev"] = d(m["close"], "%y-%m-%d")
        used[t] += b["cost"]
        tot += b["cost"]
        out.append(b)
    return out


if __name__ == "__main__":
    W = weeks()
    T = {}
    for w, ms in W.items():
        T[w] = trigger(ms)
        wrong = right = 0
        if T[w]:
            for m in ms:
                for ts, y, n, ty in m["tr"]:
                    if T[w][0] + 60 <= ts <= m["close"]:
                        p = y / 1000 if m["res"] == "yes" else 1 - y / 1000
                        if p >= .9:
                            right += n
                        if p <= .1:
                            wrong += n
        print(w, "close", d(max(m["close"] for m in ms))[6:], "straits", len({m["s"] for m in ms}), "trigger", ([d(x)[6:] for x in T[w][:2]], T[w][2]) if T[w] else None,
              "| after a minute: traded at 90c+ on the right side", int(right), "on the wrong side", int(wrong))
    for hi in (.97, .985):
        for share in (1.0, .25):
            for dl in (0, 5, 15, 30, 60, 120, 300, 900):
                b = [x for w, ms in W.items() if T[w] for x in buys(ms, T[w][0], dl, hi, share=share)]
                print(L.line(f"hi {hi} share {share} delay {dl}", b), "| most out", round(max(collections.Counter({w: sum(x['cost'] for x in b if x['ev'] == w) for w in W}).values())))
