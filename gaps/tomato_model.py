#!/usr/bin/env python3
"""Chance for each rung from the review count so far (Wikipedia edits, time of the edit). Local. python3 gaps/tomato_model.py fit|taker|cushion"""
import bisect, collections, math, os, re, sys, time
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import tomato_wait as W, tomato_test as X, tomato as T
H = 3600
PAR = {"grow": {}, "drift": 0.0, "sd": 0.06}


def val(m):
    x = re.match(r"\s*(\d+)", str(m["val"] or ""))
    return int(x.group(1)) if x else None


def load(F):
    """Adds f['cnt'] = [[time, score, reviews], ...] (jumps back or nonsense dropped) from the edit histories."""
    src = {}
    for n in ("wiki", "wiki0", "wiki1"):
        src.update({k: v for k, v in (T.rj(n) or {}).items() if v.get("snaps") or k not in src})
    for f in F:
        s = sorted({tuple(x) for e in f["evs"] for x in (src.get(e) or {}).get("snaps") or []})
        out = []
        for t, sc, n in s:
            if sc > 100 or n < 5 or (out and n < out[-1][2] * .9) or (out and n > 6 * out[-1][2] + 60):
                continue
            out.append([t, sc, n])
        f["cnt"] = out
        f["cts"] = [x[0] for x in out]
    return F


def state(f, t, old=48 * H):
    i = bisect.bisect_right(f["cts"], t) - 1
    return None if i < 0 or t - f["cts"][i] > old else f["cnt"][i]


def fit(F, say=True):
    """How many reviews are still to come, by hours left; how far the late reviews stray. Films given only."""
    gr = collections.defaultdict(list)
    for f in F:
        if not f["cnt"]:
            continue
        e = f["cnt"][-1]
        if f["end"] - e[0] > 30 * H:
            continue
        for h in (6, 12, 24, 36, 48, 72, 96, 120, 144, 168):
            x = state(f, f["end"] - h * H, 12 * H)
            if x:
                gr[h].append(e[2] / x[2] - 1)
    med = lambda v: sorted(v)[len(v) // 2]
    PAR["grow"] = {h: max(.01, sum(v) / len(v)) for h, v in gr.items() if len(v) >= 5}
    if say:
        print("still to come, share of the count so far:", {h: (round(med(v), 3), round(sum(v) / len(v), 3), len(v)) for h, v in sorted(gr.items())})
    r = []
    for f in F:
        v = next((val(m) for m in f["ms"] if val(m) is not None), None)
        if v is None:
            continue
        for h in (24, 48, 72, 96):
            x = state(f, f["end"] - h * H)
            if x:
                m = more(x, f["end"])
                r.append((v - x[1], m / (x[2] + m), x[1], x[2], h))
    PAR["drift"] = sum(a * b for a, b, *_ in r) / 100 / max(1e-9, sum(b * b for _, b, *_ in r))
    # what is left after plain chance: the extra spread of the late reviews' fresh share
    best = None
    for sd in [i / 100 for i in range(0, 41, 2)]:
        ll = 0
        for d, w, s, n, h in r:
            p = min(.98, max(.02, s / 100))
            vv = (w * sd) ** 2 + w * w * p * (1 - p) / max(1, w / (1 - w) * n) + .004 ** 2
            ll += -.5 * math.log(vv) - .5 * (d / 100 - w * PAR["drift"]) ** 2 / vv
        if best is None or ll > best[0]:
            best = (ll, sd)
    PAR["sd"] = best[1]
    if say:
        print("films with counts", sum(bool(f["cnt"]) for f in F), "of", len(F), "| late reviews drift", round(PAR["drift"], 3), "extra spread", PAR["sd"], "| rows", len(r))
        for h in (24, 48, 72, 96):
            z = [abs(a) for a, *_, hh in r if hh == h]
            if z:
                print("  score moved from", h, "h:", "middle", med(z), "most", max(z), "n", len(z))


def more(x, end):
    """Reviews still to come after count x (from its own time to the read)."""
    g, h = PAR["grow"], max(0.0, (end - x[0]) / H)
    ks = sorted(g)
    if h <= ks[0]:
        s = g[ks[0]] * h / ks[0]
    elif h >= ks[-1]:
        s = g[ks[-1]] * h / ks[-1]
    else:
        i = bisect.bisect_right(ks, h)
        a, b = ks[i - 1], ks[i]
        s = g[a] + (g[b] - g[a]) * (h - a) / (b - a)
    return max(.5, s * x[2])


def zed(f, m, t, old=48 * H):
    """Cushion for Yes (minus = for No): fresh reviews above the bar at the end, expected, over its usual miss."""
    x = state(f, t, old)
    if not x or m["ty"] != "greater":
        return None
    _, s, n = x
    p = min(.98, max(.02, s / 100))
    thr, k = (m["k"] + .5) / 100, more(x, f["end"])
    d = n * (s / 100 - thr) + k * (p + PAR["drift"] - thr)
    return d / math.sqrt(k * p * (1 - p) + (k * PAR["sd"]) ** 2 + (n * .003) ** 2)


def chance(z):
    return .5 * (1 + math.erf(z / math.sqrt(2)))


def brier(F):
    print("hours left: rungs, films | miss of the model, miss of Kalshi's middle price (smaller = better)")
    for h in (96, 72, 48, 36, 24, 12, 6):
        a, fs = [], set()
        for f in F:
            for m in f["ms"]:
                t = m["close"] - h * H
                q, z = X.quote(m, t), zed(f, m, t)
                if q and z is not None and q[1] - q[0] <= .1 and .02 < sum(q) / 2 < .98:
                    a.append(((chance(z) - m["yes"]) ** 2, (sum(q) / 2 - m["yes"]) ** 2)); fs.add(f["key"])
        if a:
            print(f"  {h}h: {len(a)} {len(fs)} | {sum(x for x, _ in a) / len(a):.4f} {sum(x for _, x in a) / len(a):.4f}")


def taker(F):
    for h in (96, 72, 48, 24, 12):
        for gap in (.05, .10, .20):
            B = []
            for f in F:
                for m in f["ms"]:
                    t = m["close"] - h * H
                    q, z = X.quote(m, t), zed(f, m, t)
                    if not q or z is None or q[1] - q[0] > .1:
                        continue
                    c = chance(z)
                    for yes in (True, False):
                        px, pr = (q[1], c) if yes else (1 - q[0], 1 - c)
                        if pr - px - X.fee(px) >= gap:
                            b = X.bet(f, m, t, yes)
                            if b:
                                B.append(b)
            X.show(f"buy now {h}h, model {gap * 100:.0f}c+ above the offer", B)


def cushion(F, z0, side_ok=None):
    def ok(f, m, t, yes, p):
        z = zed(f, m, t)
        return z is not None and (z if yes else -z) >= z0
    return ok


def main(what="all"):
    F = load(X.films())
    fit(F)
    brier(F)
    taker(F)
    known = lambda f, m, t, yes, p: zed(f, m, t) is not None
    for h0 in (24, 48, 72, 96):
        for lo, hi in ((.90, .98), (.80, .98)):
            for nm, ok in (("counts known, no cushion", known), ("cushion 1", cushion(F, 1)), ("cushion 1.5", cushion(F, 1.5)), ("cushion 2", cushion(F, 2)), ("cushion 3", cushion(F, 3)),
                           ("cushion under 1.5", lambda f, m, t, yes, p: known(f, m, t, yes, p) and not cushion(F, 1.5)(f, m, t, yes, p)), ("no counts", lambda *a: not known(*a))):
                X.show(f"wait {h0}h {lo}-{hi} {nm}", W.bank(F, h0, 0, lo, hi, 100, 200, never=True, ok=ok)[0])


if __name__ == "__main__":
    main(*sys.argv[1:])
