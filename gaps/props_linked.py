#!/usr/bin/env python3
"""Second half of idea 5: price team totals, halves from the main total + spread ladders and wait 2c+ inside that price.
Research only. Data: probe gap_props_multi_games-<kind>-<n>-<minutes>. See backtest/gaps/props.md."""
import collections, glob, math, os, re, sys
from statistics import NormalDist
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import khouse, props, exam  # noqa: E402

N = NormalDist()
DIR = "bt_cache/gap_props"


def games(kind):
    out = {}
    for f in sorted(glob.glob(f"{DIR}/g_{kind}_*.json.gz")):
        out.update(khouse.rj(f))
    for g in out.values():
        for t, m in g["m"].items():
            d = {"c": m["c"], "tr": m["tr"] or []}
            props.fix_quotes(d)
            m["q"] = {c[0]: (c[1], c[2]) for c in d["c"] if c[1] is not None and c[2] is not None and 0 < c[1] < c[2] < 1}
            m["tr"] = d["tr"]
            w = m["w"]
            x = re.search(r"(\d+(?:\.\d+)?)", w.split(" over ")[-1] if " over " in w else w[5:])
            m["line"] = float(x.group(1)) if x else None
            if m["line"] is not None and m["line"] == int(m["line"]):
                m["line"] -= 0.5
            m["team"] = re.sub(r" (over|wins).*$", "", w).strip() if not w.lower().startswith("over") else None
    return out


def ladder(ms, t, sign=lambda m: 1):
    """Fit a bell curve to a ladder's middle prices: -> (mean, sd) or None. Only rungs with a gap of 4c or less."""
    pts = []
    for m in ms:
        q = m["q"].get(t)
        if q and q[1] - q[0] <= 0.0401 and 0.12 < sum(q) / 2 < 0.88 and m["line"] is not None:
            pts.append((sign(m) * m["line"], N.inv_cdf(1 - sum(q) / 2) * sign(m)))
    if len({p[0] for p in pts}) < 4:
        return None
    n = len(pts)
    mx, my = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    b = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    return (mx - my / b, 1 / b) if b > 0.01 else None


TOT = ("KXNBATOTAL", "KXNFLTOTAL", "KXNCAAFTOTAL")
SPR = ("KXNBASPREAD", "KXNFLSPREAD", "KXNCAAFSPREAD")


def z_rows(gs):
    """One row per linked market and hour: how the main lines place it. mu/sd parts; the constants come from fit()."""
    out = []
    for gk, g in gs.items():
        ms = list(g["m"].items())
        tot = [m for _, m in ms if m["s"] in TOT]
        spr = [m for _, m in ms if m["s"] in SPR]
        teams = sorted({m["team"] for m in spr if m["team"]})
        if len(teams) != 2:
            continue
        A = teams[0]
        hrs = sorted({t for m in tot for t in m["q"] if t <= g["S"]})
        L = {}
        for t in hrs:
            a, b = ladder(tot, t), ladder(spr, t, lambda m: 1 if m["team"] == A else -1)
            if a and b:
                L[t] = (a, b)
        for tk, m in ms:
            if m["s"] in TOT + SPR or m["line"] is None:
                continue
            for t, q in m["q"].items():
                if t not in L:
                    continue
                (T, sT), (M, sM) = L[t]
                side = 1 if m["team"] == A else -1
                out.append({"g": gk, "tk": tk, "s": m["s"], "t": t, "S": g["S"], "bid": q[0], "ask": q[1], "line": m["line"],
                            "T": T, "sT": sT, "M": side * M, "sM": sM, "res": m["res"] == "yes", "tr": m["tr"], "w": m["w"],
                            "tie": m["team"]})
    return out


def kindof(s):
    return "TT" if s.endswith("TEAMTOTAL") and "1H" not in s else "1HTT" if "1HTEAM" in s else "1HS" if "1HSPREAD" in s \
        else "2H" if "2HTOTAL" in s else "1H"


def base(r):
    """(what the main line says the middle is before scaling, spread of it)"""
    k = kindof(r["s"])
    if k in ("TT", "1HTT"):
        return (r["T"] + r["M"]) / 2, math.sqrt(r["sT"] ** 2 + r["sM"] ** 2) / 2
    if k == "1HS":
        return r["M"], r["sM"]
    return r["T"], r["sT"]


def fit(rows):
    """Per series: middle = a * main middle + b, spread = c * main spread, fitted on tight quotes (gap 4c or less)."""
    con = {}
    for s in sorted({r["s"] for r in rows}):
        X = []
        for r in rows:
            p = (r["bid"] + r["ask"]) / 2
            if r["s"] == s and r["ask"] - r["bid"] <= 0.0401 and 0.15 < p < 0.85:
                mu, sd = base(r)
                X.append((mu, sd, N.inv_cdf(p), r["line"]))        # line = a*mu + b - c*sd*z
        if len(X) < 300:
            continue
        import numpy as np
        A = np.array([[x[0], 1, -x[1] * x[2]] for x in X])
        y = np.array([x[3] for x in X])
        sol = np.linalg.lstsq(A, y, rcond=None)[0]
        con[s] = tuple(float(v) for v in sol)
    return con


def fair(r, con):
    if r["s"] not in con:
        return None
    a, b, c = con[r["s"]]
    mu, sd = base(r)
    return N.cdf((a * mu + b - r["line"]) / (c * sd))


def quote(rows, con, edge=0.02, h0=24, h1=1, sides=("no", "yes"), usd=10.0, better=0.01, lo=0.10, hi=0.90, stale=3600, lag=60, gmax=0.15):
    """Every hour: offer Yes at least `edge` above the fair price and `better` under the best offer (side "no" = we
    sell Yes), and the mirror bid. Resting one hour, real trades only. First fill per market and side."""
    done, out = set(), []
    for r in sorted(rows, key=lambda r: r["t"]):
        left = (r["S"] - r["t"]) / 3600
        if not h1 < left <= h0 or r["ask"] - r["bid"] > gmax + 1e-9:
            continue
        f = fair(r, con)
        if f is None:
            continue
        for side in sides:
            if (r["tk"], side) in done:
                continue
            b, a, ff = (r["bid"], r["ask"], f) if side == "no" else (1 - r["ask"], 1 - r["bid"], 1 - f)
            y = round(a - better, 2)
            if y <= b + 1e-9 or y < ff + edge - 1e-9 or not lo <= y <= hi:
                continue
            want, got, tf = max(1, int(usd / (1 - y))), 0.0, None
            end = min(r["t"] + stale, r["S"] - h1 * 3600)
            for ts, yp, n, ty in r["tr"]:
                if ts <= r["t"] + lag or ts > end or bool(ty) != (side == "no"):
                    continue
                px = yp / 1000 if side == "no" else 1 - yp / 1000
                if px >= y - 1e-6:
                    got, tf = got + n, tf or ts
            if got <= 0:
                continue
            n = min(want, got)
            done.add((r["tk"], side))
            win = r["res"] == (side == "yes")
            out.append({"ev": r["g"], "t": tf, "cost": n * (1 - y), "pay": n * win, "sh": n, "y": y, "gap": a - b, "s": r["s"],
                        "tk": r["tk"], "side": side, "edge": y - ff, "left": left, "mark": None, "w": r["w"], "seen": got})
    return out
