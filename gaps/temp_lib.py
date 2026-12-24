"""Thermometer state from METAR reports as they were public, for gaps/temp.py. Research only."""
import bisect
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import temp

LAG = 300            # a report counts 5 minutes after its own time
_C = {}


def parse(raw):
    """(temp C, 6-hour max C, 6-hour min C) out of one raw report."""
    body, _, rmk = raw.partition(" RMK")
    m = re.search(r"\bT([01])(\d{3})([01])\d{3}\b", rmk)
    c = None
    if m:
        c = int(m.group(2)) / 10 * (-1 if m.group(1) == "1" else 1)
    else:
        m = re.search(r" (M?\d\d)/(M?\d\d|//)?(?= |$)", body)
        if m:
            c = float(m.group(1).replace("M", "-"))
    hi = lo = None
    for g in re.findall(r" ([12][01]\d{3})(?= |$)", rmk):
        v = int(g[2:]) / 10 * (-1 if g[1] == "1" else 1)
        if g[0] == "1":
            hi = v
        else:
            lo = v
    return c, hi, lo


def f(c):
    return int(round(c * 1.8 + 32 + 1e-6))


def station(st, tag="2025-12-27"):
    if (st, tag) not in _C:
        o = temp.load(f"obs_{st}_{tag}") or {"m": [], "s": []}
        rows = sorted({t: parse(r) + (k,) for k in "sm" for t, r in o[k]}.items())
        _C[(st, tag)] = ([r[0] for r in rows], [r[1] for r in rows])
    return _C[(st, tag)]


def state(st, kind, S, t, tag="2025-12-27", unit="F", specials=True, groups=True, lag=LAG):
    """What was public at t about the day that started at S: extreme so far, temperature now, its age, number of reports."""
    ts, v = station(st, tag)
    i, j = bisect.bisect_left(ts, S), bisect.bisect_right(ts, t - lag)
    g = (lambda c: f(c)) if unit == "F" else (lambda c: int(c + 0.5 if c >= 0 else -int(-c + 0.5)))
    best = now = None
    n = 0
    tn = None
    pick = max if kind == "high" else min
    for k in range(i, j):
        c, hi, lo, typ = v[k]
        if not specials and typ == "s":
            continue
        if c is not None:
            x = g(c)
            best = x if best is None else pick(best, x)
            now, tn = x, ts[k]
            n += 1
        z = hi if kind == "high" else lo
        if groups and z is not None and ts[k] - 6 * 3600 >= S - 600:
            best = g(z) if best is None else pick(best, g(z))
    return best, now, (t - tn if tn else None), n


def side_state(m, kind, side, best):
    """How a side of a Kalshi market stands, given the extreme so far (whole degrees F).
    -> ("locked" | "dead" | "slack" | "need", degrees). slack k: loses only if the day goes MORE than k degrees further."""
    sg = 1 if kind == "high" else -1            # turn lows into highs by flipping the sign
    lo, hi = m["lo"], m["hi"]
    if m["st"] == "between":
        a, b = lo, hi
    elif m["st"] == "greater":
        a, b = lo + 1, 999
    else:
        a, b = -999, hi - 1
    if sg < 0:
        a, b = -b, -a
    x = sg * best                                # final flipped value will be >= x
    if side:                                     # we win if a <= final <= b
        if x > b:
            return "dead", 0
        if x >= a:
            return ("locked", 99) if b >= 900 else ("slack", b - x)
        return "need", a - x
    if x > b:
        return "locked", 99
    if x >= a:
        return ("dead", 0) if b >= 900 else ("need", b + 1 - x)
    return "slack", a - 1 - x
