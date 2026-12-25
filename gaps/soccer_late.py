#!/usr/bin/env python3
"""Soccer, idea 6c: late in a game, wait with a bid on the side the clock makes safer than the price.
rows(): one row per game, playing minute (from 65) and side (yes / no of home, away, draw) with bid, offer, the goal
model's chance and what the next minute traded. Score = ESPN stamp + 60 s. Only the older two thirds unless sealed."""
import collections, math, os, pickle, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from soccer_look import *

DLY = 60


def pois(l, n=9):
    p = [math.exp(-l)]
    for k in range(1, n):
        p.append(p[-1] * l / k)
    return p


def wdl(lh, la, d=0):
    """Chance of home win / draw / away win from here with goal difference d."""
    a, b = pois(lh), pois(la)
    w = [0.0, 0.0, 0.0]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            z = d + i - j
            w[0 if z > 0 else 1 if z == 0 else 2] += x * y
    return w


GRID = None


def lam(p):
    """Goal rates that fit the pre-game prices best."""
    global GRID
    if GRID is None:
        GRID = [(x / 10, y / 10, wdl(x / 10, y / 10)) for x in range(3, 45) for y in range(3, 45) if 1.6 <= (x + y) / 10 <= 4.6]
    s = p["h"] + p["a"] + p["d"]
    q = p["h"] / s, p["d"] / s, p["a"] / s
    return min(GRID, key=lambda g: sum((u - v) ** 2 for u, v in zip(g[2], q)))[:2]


def u_of(g, t):
    return (t - g["s2"]) / 60


def remfit(gs):
    """Share of a full game's goals still to come at second-half minute u, given the game is still going."""
    R = {}
    for u in range(0, 66):
        n = e = 0
        for g in gs:
            if "lam" in g and g["s2"] + u * 60 < g["end"]:
                n += sum(1 for x in g["goals"] if x[0] > g["s2"] + u * 60)
                e += sum(g["lam"])
        if e > 60:
            R[u] = n / e
        else:
            R[u] = R[u - 1]
    return R


def mults(gs, rem):
    """Goals really scored from here / goals the plain model expects, for the leading side, the trailing side and level games."""
    C = collections.defaultdict(lambda: [0.0, 0.0])
    for g in gs:
        for u in range(20, 54, 3):
            t = g["s2"] + u * 60
            if t >= g["end"]:
                break
            h, a = score(g, t)
            fh, fa = (sum(1 for x in g["goals"] if x[0] > t and x[1] == s) for s in "ha")
            for me, n, l in ((h - a, fh, g["lam"][0]), (a - h, fa, g["lam"][1])):
                k = max(-2, min(2, me))
                C[k][0] += n
                C[k][1] += l * rem[u]
    return {k: v[0] / v[1] for k, v in sorted(C.items())}


def prep(sealed=False):
    allg = load(sealed=True)
    c = cut(allg)
    for g in allg:
        p = pre(g)
        if p:
            g["lam"] = lam(p)
            g["pre"] = p
    rem = remfit([g for g in allg if g["ko"] < c])
    old = [g for g in allg if "lam" in g and g["ko"] < c]
    return [g for g in allg if "lam" in g and (g["ko"] >= c) == sealed], rem, mults(old, rem)


def rows(sealed=False, u0=20, dly=DLY):
    fn = f"/tmp/soccer/rows_{int(sealed)}_{dly}.pkl"
    if os.path.exists(fn):
        return pickle.load(open(fn, "rb"))
    gs, rem, mu = prep(sealed)
    out = []
    for g in gs:
        for u in range(u0, 66):
            t = -(-(g["s2"] + u * 60) // 60) * 60       # whole clock minutes: quotes are the close of the minute just ended
            if t - dly >= g["end"]:
                break                       # we learn of the final whistle a feed delay late, like the score
            h, a = score(g, t - dly)
            lh, la = g["lam"]
            rh = sum(1 for x in g["red"] if x[0] <= t - dly and x[1] == "h")
            ra = sum(1 for x in g["red"] if x[0] <= t - dly and x[1] == "a")
            k = rem[u]
            mh, ma = mu[max(-2, min(2, h - a))], mu[max(-2, min(2, a - h))]
            w = wdl(lh * k * mh * 0.65 ** rh * 1.3 ** ra, la * k * ma * 0.65 ** ra * 1.3 ** rh, h - a)
            for s, pm in (("h", w[0]), ("d", w[1]), ("a", w[2])):
                r = at(g, s, t, 180)
                if not r or r[1] is None or r[4] is None or r[4] <= r[1]:
                    continue
                i = bisect.bisect_right(g["i"][s], t)
                c = g["m"][s][2]
                nx = c[i] if i < len(c) and c[i][0] <= t + 60 + 59 else None
                for yes in (True, False):
                    b, a_ = (r[1], r[4]) if yes else (100 - r[4], 100 - r[1])
                    if b < 60:
                        continue
                    lo = None
                    if nx and nx[7]:
                        lo = nx[8] if yes else (None if nx[9] is None else 100 - nx[9])
                    out.append({"ev": g["lg"] + g["code"], "lg": g["lg"], "t": t, "u": u, "s": s, "yes": yes, "b": b, "a": a_, "p": 100 * (pm if yes else 1 - pm),
                                "won": (g["win"] == s) == yes, "lo": lo, "n": nx[7] if nx else 0, "h": h, "aw": a, "red": rh - ra, "tk": g["m"][s][0],
                                "role": ("draw" if s == "d" else "lead" if (h > a) == (s == "h") and h != a else "level" if h == a else "trail")})
    pickle.dump(out, open(fn, "wb"))
    return out


def cbets(R, ok, usd=20, worse=0, need=True):
    """Candle version: bid 1c in front when there is room, else at the best bid; counts as bought when the next minute traded
    at our price or lower (in front) or lower than it (joined). One bet a game (first fill)."""
    B, done = [], set()
    for r in R:
        if r["ev"] in done or not ok(r):
            continue
        front = r["a"] - r["b"] > 1
        p = r["b"] + 1 if front else r["b"]
        if need and (r["lo"] is None or not (r["lo"] <= p + 1e-6 if front else r["lo"] < p - 1e-6)):
            continue
        done.add(r["ev"])
        P = (p + worse) / 100
        n = usd / P
        f = .0175 * n * P * (1 - P) if r["lg"] in MAKERPAY else 0
        B.append({"ev": r["ev"], "t": r["t"], "cost": n * P + f, "pay": n if r["won"] else 0.0, "n": n, "r": r})
    return B


def tapes():
    import glob
    T = {}
    for f in sorted(glob.glob("bt_cache/gap_soccer/tr_p*.json.gz")):
        T.update(S.rj(os.path.basename(f), {}))
    for v in T.values():
        v["ts"] = [x[0] for x in v["tr"]]
    return T


def tbets(R, T, ok, usd=25, worse=0, strict=False, lag=3, hold=60, half=1.0, one=True):
    """Real trades: every minute the rule holds, a bid stands for the next minute, 1c in front when there is room (then trades
    at our price or lower count), else at the best bid (then only trades below it). strict: only trades below our price.
    Counts only contracts sold into bids. One side of one market a game, biggest gap first, held to the result."""
    by = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in R:
        if ok(r):
            by[r["ev"]][r["t"]].append(r)
    B, bids = [], set()
    for ev, M in by.items():
        lock, got, cost, first, bidn, avail = None, 0.0, 0.0, None, 0, 0.0
        for t in sorted(M):
            rs = [r for r in M[t] if lock is None or (r["tk"], r["yes"]) == lock]
            if not rs or usd - cost < 1:
                continue
            r = max(rs, key=lambda x: x["p"] - x["b"])
            d = T.get(r["tk"])
            if not d or t < d["a"] - 60:
                continue
            bidn += 1
            front = r["a"] - r["b"] > 1
            p = r["b"] + 1 if front else r["b"]
            q, i = 0.0, bisect.bisect_left(d["ts"], t + lag)
            while i < len(d["ts"]) and d["ts"][i] < t + lag + hold:
                _, yp, n, ty = d["tr"][i]
                i += 1
                if bool(ty) == r["yes"]:
                    continue
                px = yp / 10 if r["yes"] else 100 - yp / 10
                if px < p - 1e-6 or front and not strict and px <= p + 1e-6:
                    q += n * half
            avail += q
            q = min(q, (usd - cost) / (p / 100))
            if q > 0:
                got += q
                cost += q * (p + worse) / 100 + (.0175 * q * p * (100 - p) / 1e4 if r["lg"] in MAKERPAY else 0)
                lock, first = (r["tk"], r["yes"]), first or r
        if bidn:
            bids.add(ev)
        if got > 0:
            B.append({"ev": ev, "t": first["t"], "cost": cost, "pay": got if first["won"] else 0.0, "n": got, "r": first, "av": avail})
    tbets.bids = bids
    return B


if __name__ == "__main__":
    R = rows()
    print(len(R), "rows", len({r["ev"] for r in R}), "games")
    gs, rem, mu = prep()
    print('mult by goal difference', {k: round(v, 2) for k, v in mu.items()})
    print("rem", {u: round(rem[u], 3) for u in (0, 20, 30, 40, 45, 48, 50, 52, 55)})
    print("model vs price, all rows with bid 60+: role, model band, n, won, model, middle")
    C = collections.defaultdict(lambda: [0, 0, 0., 0.])
    for r in R:
        for k in ((r["role"], int(r["p"] // 5 * 5)),):
            c = C[k]; c[0] += 1; c[1] += r["won"]; c[2] += r["p"]; c[3] += (r["a"] + r["b"]) / 2
    for k, c in sorted(C.items()):
        if c[0] > 600:
            print("  ", k, c[0], *(round(100 * c[1] / c[0], 1), round(c[2] / c[0], 1), round(c[3] / c[0], 1)))
    for lo, hi in ((70, 85), (85, 90), (90, 95), (95, 98), (85, 98)):
        for e in ((-99, 99), (-99, -3), (-3, 0), (0, 2), (2, 4), (4, 99)):
            print(summ(f"wait {lo}-{hi} model-bid {e}", cbets(R, lambda r: lo <= r["b"] < hi and e[0] <= r["p"] - r["b"] < e[1])))
