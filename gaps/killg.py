#!/usr/bin/env python3
"""Attack on rule G (waiting bids on the pump price ladders late in the evening). Own rebuild from the raw lists and tapes.
Written without reading gaps/counts_*.py. python3 gaps/killg.py"""
import collections, datetime as dt, gzip, json, os, random, sys
from zoneinfo import ZoneInfo
NY = ZoneInfo("America/New_York")
D = "bt_cache/gap_counts/"
SERIES = ["KXAAAGASD", "KXAAAGASW", "KXDIESELD", "KXDIESELW"]
CUT = {"KXAAAGASD": "2026-09-24", "KXAAAGASW": "2026-04-06", "KXDIESELD": "2026-11-06", "KXDIESELW": "2026-11-09"}


def L(f): return json.load(gzip.open(D + f, "rt"))
def ny(t): return dt.datetime.fromtimestamp(t, NY)


def load():
    li = L("list.json.gz")["markets"]
    out = []
    for s in SERIES:
        tp = L(f"tapes_{s}.json.gz")
        for tk, x in tp.items():
            m = li[tk]
            if m["res"] not in ("yes", "no") or not m["k"]: continue
            # trap: old markets' quotes come 100 times too small
            mx = max([q for c in x["c"] for q in c[1:3] if q is not None], default=0)
            fix = mx <= 0.0101 and (x["p"] == "/historical/trades" or max([y[1] for y in x["tr"]], default=0) > 30)
            if fix: x["c"] = [[c[0]] + [None if q is None else q * 100 for q in c[1:3]] + c[3:] for c in x["c"]]
            out.append(dict(scaled=fix, path=x["p"], tk=tk, s=s, ev=m["ev"], k=m["k"], open=m["open"], close=m["close"], set=m["set"], res=m["res"], v=m["v"],
                            c=sorted(x["c"]), tr=sorted(x["tr"])))
    return out


def looks(close, mode):
    """mode 'clock': 9, 10, 11 pm New York on the evening before; 'stop': the last 3 full hours before the planned stop."""
    top = close - close % 3600
    if mode == "stop": return [top - 7200, top - 3600, top]
    d = ny(close)
    if d.hour < 12: d -= dt.timedelta(days=1)
    return [int(d.replace(hour=h, minute=0, second=0).timestamp()) for h in (21, 22, 23)]


def quote(c, t, max_age=None):
    q = None
    for x in c:
        if x[0] <= t: q = x
        else: break
    if q and max_age is not None and t - q[0] > max_age: return None
    return q


def order(m, q):
    """the bid: (side, price in tenths of a cent, joining?) or None"""
    yb, ya = q[1], q[2]
    if yb is None or ya is None: return None
    yb, ya = round(yb * 1000), round(ya * 1000)
    best = None
    for side, b, a in (("yes", yb, ya), ("no", 1000 - ya, 1000 - yb)):
        if 850 <= b < 980 and (best is None or b > best[1]):
            best = (side, b, a)
    if not best: return None
    side, b, a = best
    return (side, b + 10, False) if a - b >= 20 else (side, b, True)


def sells(m, side, px, t0, t1, strict):
    """contracts sold into our bid: [(ts, contracts)]"""
    out = []
    for ts, yp, n, tk in m["tr"]:
        if not t0 <= ts < t1: continue
        if side == "yes" and tk == 0: p = yp
        elif side == "no" and tk == 1: p = 1000 - yp
        else: continue
        if p < px or (p == px and not strict): out.append((ts, n, p))
    return out


def run(ms, mode="stop", rung=25, ladder=150, night=300, fill="base", max_age=None, wait=3600, start=0, share=1.0, joinok=True, which=(0, 1, 2), qf=None, sort=None):
    by = collections.defaultdict(list)
    for m in ms:
        lk = looks(m["close"], mode)
        by[ny(lk[0]).strftime("%Y-%m-%d")].append((m, lk))
    bets = {}
    for day, v in sorted(by.items()):
        v.sort(key=sort or (lambda x: (SERIES.index(x[0]["s"]), x[0]["k"])))
        spent = collections.Counter(); 
        for i in which:
            wait_l = collections.Counter()
            for m, lk in v:
                t = lk[i]
                if t < m["open"] or t >= m["close"]: continue
                q = (qf or quote)(m["c"], t, max_age) if qf is None else qf(m, t)
                if not q: continue
                o = order(m, q)
                if not o: continue
                side, px, join = o
                if join and not joinok: continue
                used = spent[m["tk"]]
                # money: what is spent + what waits now
                room = min(rung - used, ladder - spent["L" + m["ev"]] - wait_l[m["ev"]], night - spent["N"] - wait_l["N"])
                n = int(room / (px / 1000) + 1e-9)
                if n < 1: continue
                wait_l[m["ev"]] += n * px / 1000; wait_l["N"] += n * px / 1000
                got = 0; first = None
                for ts, c, p in sells(m, side, px, t + start, min(t + wait, m["close"]), join or fill == "strict"):
                    got += c * share; first = first or ts
                    if got >= n: break
                got = min(n, got)
                m.setdefault("bids", {})[t] = (side, px, join, n, got)
                if got > 0:
                    b = bets.setdefault((m["tk"], side), dict(tk=m["tk"], s=m["s"], ev=m["ev"], day=day, side=side, cost=0, n=0, win=m["res"] == side, t=t, first=first, px=px, join=join, k=m["k"], v=m["v"]))
                    c = got * px / 1000
                    b["cost"] += c; b["n"] += got
                    wait_l["filled" + m["tk"]] += c; wait_l["Lf" + m["ev"]] += c; wait_l["Nf"] += c
            for k, x in wait_l.items():
                if k.startswith("filled"): spent[k[6:]] += x
                elif k.startswith("Lf"): spent["L" + k[2:]] += x
                elif k == "Nf": spent["N"] += x
    for b in bets.values(): b["pnl"] = (b["n"] if b["win"] else 0) - b["cost"]
    return list(bets.values())


def sealed(b): return b["day"] >= CUT[b["s"]]


def show(bs, name):
    if not bs: print(f"{name:34} nothing"); return
    c, p = sum(b["cost"] for b in bs), sum(b["pnl"] for b in bs)
    d = collections.Counter()
    for b in bs: d[b["day"]] += b["pnl"]
    lo, hi = boot(bs)
    print(f"{name:34} {len(bs):5} bets {len(d):4} nights {sum(not b['win'] for b in bs):4} lost  cost {c:8.0f}  pnl {p:+8.1f}  per100 {100*p/c:+6.2f} ({lo:+.1f} to {hi:+.1f})  worst night {min(d.values()):+.0f}")


def boot(bs, n=1000):
    d = collections.defaultdict(lambda: [0, 0])
    for b in bs: d[b["day"]][0] += b["pnl"]; d[b["day"]][1] += b["cost"]
    v = list(d.values()); r = random.Random(1); o = []
    for _ in range(n):
        s = r.choices(v, k=len(v)); o.append(100 * sum(x[0] for x in s) / sum(x[1] for x in s))
    o.sort(); return o[n // 20], o[-n // 20]


if __name__ == "__main__":
    ms = load(); print(len(ms), "rungs")
    for mode in ("stop", "clock"):
        b = run(ms, mode); show(b, mode); show([x for x in b if sealed(x)], mode + " sealed"); show([x for x in b if not sealed(x)], mode + " picking")
        for s in SERIES: show([x for x in b if x["s"] == s], "  " + s)
