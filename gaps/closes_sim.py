#!/usr/bin/env python3
"""Gap 3: minute-by-minute replay of a waiting (or buying) rule on closing-price ladders. Offline; needs quotes_<S> + tapes_<S>.
Only closes before closes_run.CUT unless SEALED=1 (sealed only) or SEALED=all."""
import bisect, collections, glob, math, os, pickle, sys, time
sys.path.insert(0, os.getcwd())
from gaps import closes_run as c

CUT = c.CUT
MODE = os.environ.get("SEALED", "")
ABOVE = ("greater", "greater_or_equal")


def load(s):
    """-> [(event, close, [market...])], each market with c = right-scaled quotes and tr."""
    mk = {}
    for p in glob.glob(f"{c.DIR}/markets_*.json.gz"):
        mk.update({k: v for k, v in c.rj(p).items() if k == s})
    T = c.rj(f"{c.DIR}/tapes_{s}.json.gz")
    qp = f"{c.DIR}/quotes_{s}.json.gz"
    Q = c.rj(qp) if os.path.exists(qp) else None
    ev = collections.defaultdict(list)
    for m in mk.get(s, []):
        if m["t"] not in T or not m["close"]:
            continue
        if MODE != "all" and (m["close"] >= CUT) != (MODE == "1"):
            continue
        q = Q.get(m["t"]) if Q is not None else T[m["t"]]["c"]
        if q:
            ev[m["ev"]].append({**m, "s": s, "c": q, "tr": T[m["t"]]["tr"]})
    return sorted(((e, max(m["close"] for m in g), g) for e, g in ev.items()), key=lambda x: x[1])


def rows(s, back=60, lo=800, hi=985):
    """Every minute and rung where the likely side's best bid is lo..hi: what was known, and what was then sold / bought in 60 s."""
    out = []
    for e, close, g in load(s):
        lad = [m for m in g if m["st"] in ABOVE and m["lo"] is not None]
        sp = c.spots(lad, close, back * 60 + 3700) if len(lad) >= 3 else {}
        for m in g:
            ts = [x[0] for x in m["tr"]]
            for mn in range(back, 0, -1):
                t = close - 60 * mn
                q = c.quote_at(m["c"], t)
                if not q or q[0] is None or q[1] is None or not 0 <= q[0] < q[1] <= 1000:
                    continue
                b, a = q
                yes = b + a > 1000
                if not yes:
                    b, a = 1000 - a, 1000 - b
                if not lo <= b <= hi:
                    continue
                front = a - b > 10
                px = b + 10 if front else b
                blw = at = tk = 0.0
                for i in range(bisect.bisect_left(ts, t + 3), len(ts)):
                    u, k, n, ty = m["tr"][i]
                    if u > t + 60:
                        break
                    p = k if yes else 1000 - k
                    if bool(ty) != yes:            # someone sold our side into a waiting buyer
                        if p < px: blw += n
                        elif p == px: at += n
                    elif p <= a: tk += n           # someone bought our side at the offer we saw, or better
                z = zi = None
                x = sp.get(t)
                if x and m in lad:
                    d = (x[0] - m["lo"]) * (1 if yes else -1)
                    r = c.realized(sp, t)
                    z = d / (r * math.sqrt(mn)) if r else None
                    zi = d / x[1] if x[1] else None
                    d = d / x[0] * 1e4
                else:
                    d = None
                out.append((s, e, m["t"], close, mn, yes, b, a, px, front, blw, at, tk, z, zi, d, (m["res"] == "yes") == yes))
    return out


K = "s ev tk close mn yes bid ask px front below at taken z zi bp won".split()


def play(R, ok, usd=25, how="wait", worse=0, strict=False, cap=1e9, share=1.0):
    """Bets under filter ok(row dict); usd a rung, cap an event. One bet = one rung (first side bought is kept)."""
    pos, spent = {}, collections.Counter()
    for r in sorted(R, key=lambda r: (r["close"] - 60 * r["mn"], r["tk"])):
        p = pos.get(r["tk"])
        if p and p["yes"] != r["yes"] or not ok(r):
            continue
        if how == "wait":
            px, n = r["px"] / 1000, r["below"] + (r["at"] if r["front"] and not strict else 0)
            pay = px + worse / 100
        else:
            px, n = r["ask"] / 1000, r["taken"]
            pay = px + worse / 100 + 0.07 * px * (1 - px)
        room = min(usd - (p["raw"] if p else 0), cap - spent[r["ev"]])
        n = min(int(n * share), int(room / px))
        if n < 1:
            continue
        p = p or pos.setdefault(r["tk"], {"s": r["s"], "event": r["ev"], "tk": r["tk"], "t": r["close"] - 60 * r["mn"], "close": r["close"], "yes": r["yes"], "raw": 0.0, "cost": 0.0, "sh": 0, "won": r["won"], "mn": r["mn"], "bid": r["bid"], "z": r["z"]})
        p["raw"] += n * px; p["cost"] += n * pay; p["sh"] += n
        spent[r["ev"]] += n * px
    out = list(pos.values())
    for p in out:
        p["pay"] = p["sh"] * (1.0 if p["won"] else 0.0)
    return out


def score(b, key=lambda x: time.strftime("%F", time.gmtime(x["close"]))):
    C, W = sum(x["cost"] for x in b), sum(x["pay"] - x["cost"] for x in b)
    if not C:
        return "no bets"
    g = collections.defaultdict(lambda: [0.0, 0.0])
    for x in b:
        a = g[key(x)]; a[0] += x["cost"]; a[1] += x["pay"] - x["cost"]
    r = W / C
    se = math.sqrt(sum((v[1] - r * v[0]) ** 2 for v in g.values())) / C
    return f"{100*r:+6.2f} ({100*(r-1.645*se):+.2f}) rungs {len(b):4d} lost {sum(not x['won'] for x in b):3d} days {len(g):3d} P&L {W:+7.1f} worst day {min(v[1] for v in g.values()):+.0f}"


def cached(s, **kw):
    os.makedirs("/tmp/closes", exist_ok=True)
    p = f"/tmp/closes/rows_{s}_{MODE or 'pick'}.pkl"
    if os.path.exists(p):
        return pickle.load(open(p, "rb"))
    R = [dict(zip(K, r)) for r in rows(s, **kw)]
    pickle.dump(R, open(p, "wb"))
    return R
