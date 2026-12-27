"""Turns forecasts into the exact shapes Metaculus accepts. No network, no AI: plain sums.

A number question is answered with a "cdf": for each point on the question's scale, the chance that the result is at
or below that point. Metaculus wants 201 points (fewer for whole-number questions), always rising a little, never
jumping too much in one step, and with a little chance left outside an open end of the scale."""
import math
import statistics

PERCENTILES = [1, 5, 10, 25, 50, 75, 90, 95, 99]


def clamp_binary(p):
    return min(0.99, max(0.01, p))


def binary(samples):
    """Middle one of several yes chances (0-1)."""
    for p in samples:
        if not 0 <= p <= 1:
            raise ValueError(f"chance outside 0-1: {p}")
    return round(clamp_binary(statistics.median(samples)), 4)


def shares(samples, names):
    """Several {name: chance} answers -> one that adds up to 1, nobody at zero."""
    for s in samples:
        if set(s) != set(names):
            raise ValueError("the answer's options don't match the question's")
        if any(v < 0 for v in s.values()) or sum(s.values()) <= 0:
            raise ValueError("bad chances")
    mids = [statistics.median(s[n] / sum(s.values()) for s in samples) for n in names]
    floor = min(0.01, 0.2 / len(names))
    total = sum(mids)
    out = [floor + (1 - floor * len(names)) * m / total for m in mids]
    return dict(zip(names, out))


def place(value, lo, hi, zero):
    """Where a value sits on the question's scale: 0 = left end, 1 = right end (can be outside)."""
    if zero is None:
        return (value - lo) / (hi - lo)
    ratio = (hi - zero) / (lo - zero)
    inside = 1 + (value - lo) * (ratio - 1) / (hi - lo)
    if inside <= 0:                       # at or below the scale's zero point: far left
        return -1.0
    return math.log(inside) / math.log(ratio)


def merge_percentiles(samples):
    """Several {percentile: value} answers -> the middle value at each percentile."""
    for s in samples:
        if sorted(s) != PERCENTILES:
            raise ValueError("percentiles missing")
        vals = [s[p] for p in PERCENTILES]
        if any(not math.isfinite(v) for v in vals) or any(b < a for a, b in zip(vals, vals[1:])):
            raise ValueError("percentile values must not go down")
    return {p: statistics.median(s[p] for s in samples) for p in PERCENTILES}


def cdf_from_percentiles(pct, lo, hi, zero, open_lo, open_hi, size=201):
    pts = [(place(pct[p], lo, hi, zero), p / 100) for p in PERCENTILES]
    if pts[-1][0] < -2 or pts[0][0] > 3:
        raise ValueError("the whole answer is far outside the question's scale (wrong unit?)")
    # the last 1 in 100 at each side: spread one more step out, or up to a closed end
    left = pts[0][0] - max(pts[1][0] - pts[0][0], 1e-6)
    right = pts[-1][0] + max(pts[-1][0] - pts[-2][0], 1e-6)
    pts = [(left, 0.0)] + pts + [(right, 1.0)]

    def at(x):
        if x < pts[0][0]:
            return 0.0
        done = 0.0
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if x >= x1:
                done = y1
                continue
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        return done

    raw = [at(i / (size - 1)) for i in range(size)]
    return _legal(raw[0], [b - a for a, b in zip(raw, raw[1:])], 1 - raw[-1], open_lo, open_hi)


def cdf_from_outcomes(below, probs, above, open_lo, open_hi):
    """Whole-number questions: the chance of each outcome -> cdf with one more point than outcomes."""
    if min([below, above] + list(probs)) < 0 or sum(probs) + below + above <= 0:
        raise ValueError("bad chances")
    return _legal(below, list(probs), above, open_lo, open_hi)


def _legal(below, steps, above, open_lo, open_hi):
    n = len(steps)
    total = below + sum(steps) + above
    below, above, steps = below / total, above / total, [s / total for s in steps]
    below = max(below, 0.001) if open_lo else 0.0
    above = max(above, 0.001) if open_hi else 0.0
    if below + above > 0.98:              # keep 2 in 100 on the scale itself
        lo_min, hi_min = 0.001 * open_lo, 0.001 * open_hi
        k = (0.98 - lo_min - hi_min) / (below + above - lo_min - hi_min)
        below, above = lo_min + (below - lo_min) * k, hi_min + (above - hi_min) * k
    inner = 1 - below - above
    floor = 0.01 / n * 1.01               # smallest step Metaculus allows (0.01 spread over the scale), plus a hair
    cap = 0.2 * 200 / n * 0.95            # biggest step allowed, with some room
    weight = steps if sum(steps) > 0 else [1.0] * n
    s = sum(weight)
    steps = [floor + (inner - floor * n) * w / s for w in weight]
    for _ in range(5000):                 # a step that is too tall spills over to its nearest neighbours
        tall = [i for i, x in enumerate(steps) if x > cap + 1e-13]
        if not tall:
            break
        spill = [(i, steps[i] - cap) for i in tall]
        for i, extra in spill:
            steps[i] -= extra
            near = [j for j in (i - 1, i + 1) if 0 <= j < n]
            for j in near:
                steps[j] += extra / len(near)
    out, y = [below], below
    for x in steps:
        y += x
        out.append(y)
    out[-1] = 1 - above
    out = [round(v, 10) for v in out]
    check_cdf(out, open_lo, open_hi)
    return out


def check_cdf(cdf, open_lo, open_hi):
    """Metaculus' own rules, so a bad answer stops here instead of being refused there."""
    n = len(cdf) - 1
    steps = [b - a for a, b in zip(cdf, cdf[1:])]
    if min(steps) < 0.01 / n - 1e-9:
        raise ValueError("cdf rises too little somewhere")
    if max(steps) > 0.2 * 200 / n + 1e-9:
        raise ValueError("cdf jumps too much somewhere")
    if (cdf[0] < 0.001 - 1e-9) if open_lo else (cdf[0] != 0):
        raise ValueError("wrong left end")
    if (cdf[-1] > 0.999 + 1e-9) if open_hi else (cdf[-1] != 1):
        raise ValueError("wrong right end")
