#!/usr/bin/env python3
"""Tests on the Kalshi Rotten Tomatoes data (local, no network). python3 gaps/tomato_test.py <what>"""
import bisect, collections, math, os, re, sys, time
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import tomato as T

H = 3600


def fee(p, n=25):
    return math.ceil(7 * n * p * (1 - p) - 1e-9) / 100 / n


def films(sealed=False):
    """[{key, t0, end, val, ms:[...]}] oldest first. The newest third stays out unless asked for."""
    d, tp = T.rj("markets"), T.rj("tapes_0")
    by = collections.defaultdict(list)
    for k, m in d["markets"].items():
        if m["res"] in ("yes", "no") and k in tp and m["k"] is not None:
            by[re.sub(r"\W+", " ", re.sub("Rotten Tomatoes score", "", m["q"])).strip().lower(), int(m["close"] // (7 * 86400))].append(m)
    out = []
    for (q, w), ms in by.items():
        ms.sort(key=lambda m: m["k"])
        out.append({"key": q, "evs": sorted({m["ev"] for m in ms}), "end": max(m["close"] for m in ms), "ms": ms})
    out.sort(key=lambda f: f["end"])
    cut = len(out) * 2 // 3
    keep = out if sealed == "all" else out[cut:] if sealed else out[:cut]
    for f in keep:
        for m in f["ms"]:
            x = tp[m["t"]]
            c = [[a, b, k] for a, b, k in x["c"]]
            v = [y for z in c for y in z[1:] if y is not None]
            if v and max(v) <= 0.0101:
                for z in c:
                    z[1] = None if z[1] is None else round(z[1] * 100, 4)
                    z[2] = None if z[2] is None else round(z[2] * 100, 4)
            m["c"], m["tr"] = c, x["tr"]
            m["ct"] = [z[0] for z in c]
            m["yes"] = m["res"] == "yes"
    return keep


def quote(m, t, back=3 * H):
    """(yes bid, yes ask) known at t, from the last hourly quote that had ended."""
    i = bisect.bisect_right(m["ct"], t) - 1
    if i < 0 or t - m["ct"][i] > back:
        return None
    b, a = m["c"][i][1], m["c"][i][2]
    if b is None or a is None or a <= b:
        return None
    return b, a


def bet(f, m, t, yes, extra=0.0, q=None):
    b, a = q or quote(m, t)
    p = (a if yes else 1 - b) + extra
    if p >= 1 or p <= 0:
        return None
    return {"ev": f["key"], "t": t, "end": f["end"], "px": p, "cost": 10.0, "sh": 10 / (p + fee(p)), "pay": 10 / (p + fee(p)) if yes == m["yes"] else 0.0, "m": m["t"], "win": yes == m["yes"]}


def show(name, B, n=0):
    if not B:
        print(f"{name}: no bets"); return 0
    P, S = sum(b["pay"] - b["cost"] for b in B), sum(b["cost"] for b in B)
    g = collections.defaultdict(lambda: [0, 0, 0])
    for b in B:
        g[b["ev"]][0] += b["pay"] - b["cost"]; g[b["ev"]][1] += b["cost"]; g[b["ev"]][2] = b["t"]
    v = list(g.values()); r = P / S
    se = math.sqrt(sum((a - r * s) ** 2 for a, s, _ in v) / S ** 2 * len(v) / max(1, len(v) - 1))
    v.sort(key=lambda x: x[2]); h = len(v) // 2
    hh = [100 * sum(x[0] for x in z) / max(1e-9, sum(x[1] for x in z)) for z in (v[:h], v[h:])]
    top = sorted(v, reverse=True)[5:]
    print(f"{name}: {len(B)} bets {len(v)} films won {sum(b['win'] for b in B)} | per $100 {100 * r:+.2f} [{100 * (r - 1.645 * se):+.2f} {100 * (r + 1.645 * se):+.2f}] halves {hh[0]:+.1f} {hh[1]:+.1f} | w/o best 5 {100 * sum(x[0] for x in top) / max(1e-9, sum(x[1] for x in top)):+.2f}")
    return 100 * r


def ruleC(F, yes=False, lo=.5, hi=.75, fa=0, fb=.33, extra=0.0, gap=.10):
    out = []
    for f in F:
        for m in f["ms"]:
            L = m["close"] - m["open"]
            if L < 6 * H:
                continue
            t, st = m["open"] + H, min(6 * H, max(H, L // 12))
            while t < m["close"] - 24 * H and (t - m["open"]) / L < fb:
                q = quote(m, t)
                if q and (t - m["open"]) / L >= fa and q[1] - q[0] <= gap + 1e-9 and lo <= sum(q) / 2 < hi:
                    b = bet(f, m, t, yes, extra)
                    if b:
                        out.append(b)
                    break
                t += st
    return out


def c():
    F = films()
    print(len(F), "films", time.strftime("%Y-%m-%d", time.gmtime(F[0]["end"])), "to", time.strftime("%Y-%m-%d", time.gmtime(F[-1]["end"])), sum(len(f["ms"]) for f in F), "markets")
    show("RULE C No at Yes 50-75c, first third", ruleC(F))
    show("  1c worse", ruleC(F, extra=.01))
    show("  Yes instead", ruleC(F, yes=True))


def comb():
    """Price-only table: hours before the planned end x price band, both sides, one look."""
    F = films()
    for h in (240, 168, 120, 96, 72, 48, 36, 24, 12, 6, 3, 1):
        for yes in (True, False):
            row = []
            for lo, hi in ((.02, .1), (.1, .25), (.25, .5), (.5, .75), (.75, .9), (.9, .98)):
                B = []
                for f in F:
                    for m in f["ms"]:
                        t = m["close"] - h * H
                        if t < m["open"] + H:
                            continue
                        q = quote(m, t)
                        if q and q[1] - q[0] <= .1 and lo <= sum(q) / 2 < hi:
                            b = bet(f, m, t, yes)
                            if b: B.append(b)
                S = sum(b["cost"] for b in B)
                row.append(f"{100 * sum(b['pay'] - b['cost'] for b in B) / S if S else 0:+7.1f} ({len(B):3d})")
            print(f"{h:4d}h {'Yes' if yes else 'No '}", " ".join(row))


def wait(F, h0, h1, lo, hi, usd=10.0, extra=0.0, ok=None, join=False, side=None, maxgap=.10):
    """A waiting offer to buy the likely side, one per market (hold to the result). From h0 to h1 hours before the planned
    end, renewed every hour on the quote known then: 1c in front of the best bid when the gap is 2c+ (first in line);
    when the gap is 1c only trades that went THROUGH the bid count (we do not know the line). Fee on waiting: none.
    ok(f, m, t, yes, p) can refuse. Bids for a $`usd` stake; fills only from real trades selling into us."""
    out = []
    for f in F:
        for m in f["ms"]:
            tt = m.setdefault("tt", [x[0] for x in m["tr"]])
            got = {}
            t = m["close"] - h0 * H
            while t < m["close"] - h1 * H:
                if t >= m["open"] + H:
                    q = quote(m, t, back=2 * H)
                    if q and q[1] - q[0] <= maxgap + 1e-9:
                        for yes in (True, False):
                            if side is not None and yes != side:
                                continue
                            bb = q[0] if yes else 1 - q[1]
                            g = q[1] - q[0]
                            p = round(bb + .01, 2) if g >= .02 - 1e-9 else round(bb, 2)
                            front = g >= .02 - 1e-9
                            if not (lo - 1e-9 <= p <= hi + 1e-9) or (ok and not ok(f, m, t, yes, p)):
                                continue
                            a = got.setdefault(yes, [0.0, 0.0, None])
                            left = usd - a[1]
                            if left < .5:
                                continue
                            i, j = bisect.bisect_left(tt, t + 60), bisect.bisect_left(tt, t + H)
                            for k in range(i, j):
                                _, yp, n, ty = m["tr"][k]
                                yp /= 1000
                                hit = (ty == 0 and (yp <= p + 1e-9 if front or join else yp < p - 1e-9)) if yes else (ty == 1 and (1 - yp <= p + 1e-9 if front or join else 1 - yp < p - 1e-9))
                                if hit:
                                    n = min(n, (usd - a[1]) / p)
                                    if n <= 0:
                                        break
                                    a[0] += n; a[1] += n * p
                                    a[2] = a[2] or tt[k]
                t += H
            for yes, (n, c, t1) in got.items():
                if c >= 1:
                    out.append({"ev": f["key"], "t": t1, "end": f["end"], "cost": c + n * extra, "sh": n, "px": c / n, "pay": n if yes == m["yes"] else 0.0, "win": yes == m["yes"], "m": m["t"], "yes": yes})
    return out


def waits():
    F = films()
    for h0, h1 in ((72, 48), (48, 24), (24, 6), (6, 0), (72, 0)):
        for lo, hi in ((.85, .92), (.93, .96), (.97, .99), (.90, .98)):
            for j in (False, True):
                show(f"wait {h0}-{h1}h {lo}-{hi} {'join counts' if j else 'strict'}", wait(F, h0, h1, lo, hi, join=j))


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
