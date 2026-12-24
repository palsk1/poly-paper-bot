#!/usr/bin/env python3
"""Soccer during the game, offline part (gap hunt, idea 6): loads what gaps/soccer.py fetched and tests rules.
The newest third of the games is sealed: load() leaves it out unless sealed=True (used once, for the written rule)."""
import bisect, collections, glob, math, os, pickle, random, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [os.getcwd(), os.path.join(os.getcwd(), "gaps")]
import soccer as S

MAKERPAY = {"EPL", "LALIGA", "SERIEA", "BUNDESLIGA", "LIGUE1", "UCL", "WC"}    # winner markets there charge waiting orders


def goals_of(v):
    """(kick-off, half-time, second half, end, [(t, 'h'|'a')]) or None when the clock or the score doesn't add up."""
    c = {}
    for e in v["ev"]:
        if e[0] in ("kickoff", "halftime", "start-2nd-half", "end-regular-time") and e[3]:
            c.setdefault(e[0], e[3])
    if len(c) < 4:
        return None
    gs = []
    for e in v["ev"]:
        if e[5] and (e[1] or 9) <= 2:
            if not e[3]:
                return None
            gs.append((e[3], "h" if e[4] == v["hid"] else "a", e[0], e[2]))
    gs.sort()
    try:
        fin = int(v["h"][3]), int(v["a"][3])
    except (TypeError, ValueError):
        return None
    n = sum(g[1] == "h" for g in gs), sum(g[1] == "a" for g in gs)
    if n != fin:
        # own goals may carry the scorer's own team: flip them if that makes the score right
        gs = [(t, ("a" if s == "h" else "h") if k == "own-goal" else s, k, m) for t, s, k, m in gs]
        if (sum(g[1] == "h" for g in gs), sum(g[1] == "a" for g in gs)) != fin:
            return None
    return c["kickoff"], c["halftime"], c["start-2nd-half"], c["end-regular-time"], gs, fin


def build():
    out, skip = [], collections.Counter()
    for ser in S.LG:
        es, mt, mk, cs = (S.rj(f"{a}_{ser}{b}.json.gz", {}) for a, b in (("espn", ""), ("mt", ""), ("mk", "_GAME"), ("cd", "_GAME")))
        for code, (gid, hs, as_, sc) in mt.items():
            v = es.get(gid) or {}
            g = goals_of(v) if v.get("ev") else None
            if not g:
                skip["no clock / score"] += 1
                continue
            d = {}
            for s, suf in (("h", hs), ("a", as_), ("d", "TIE")):
                m = mk.get(f"KX{ser}GAME-{code}-{suf}")
                if m:
                    d[s] = (m["t"], m["res"], cs.get(m["t"]) or [], m["open"], m["close"])
            if len(d) != 3 or any(not x[2] for x in d.values()):
                skip["no candles"] += 1
                continue
            win = "h" if g[5][0] > g[5][1] else "a" if g[5][1] > g[5][0] else "d"
            if any((x[1] == "yes") != (s == win) for s, x in d.items()):
                skip["Kalshi result differs"] += 1
                continue
            out.append({"lg": ser, "code": code, "ko": g[0], "ht": g[1], "s2": g[2], "end": g[3], "goals": g[4], "fin": g[5], "win": win, "m": d,
                        "red": [(e[3], "h" if e[4] == v["hid"] else "a") for e in v["ev"] if e[0] == "red-card" and e[3]]})
    out.sort(key=lambda x: x["ko"])
    print("games", len(out), dict(skip))
    pickle.dump(out, open("/tmp/soccer_games.pkl", "wb"))


def cut(gs):
    return gs[len(gs) * 2 // 3]["ko"] // 86400 * 86400


def load(sealed=False):
    gs = pickle.load(open("/tmp/soccer_games.pkl", "rb"))
    c = cut(gs)
    gs = gs if sealed else [g for g in gs if g["ko"] < c]
    for g in gs:
        g["i"] = {s: [r[0] for r in x[2]] for s, x in g["m"].items()}
    return gs


def at(g, s, t, age=600):
    """Last finished minute candle at or before t: [ts, bid, bid low, bid high, ask, ask low, ask high, n, low, high]"""
    i = bisect.bisect_right(g["i"][s], t) - 1
    if i < 0:
        return None
    r = g["m"][s][2][i]
    return r if t - r[0] <= age else None


def score(g, t):
    h = sum(1 for x in g["goals"] if x[0] <= t and x[1] == "h")
    return h, sum(1 for x in g["goals"] if x[0] <= t and x[1] == "a")


def minute(g, t):
    return (t - g["ko"]) / 60 if t < g["s2"] else 45 + (t - g["s2"]) / 60


def fee(p, n, mult=1.0):
    return math.ceil(0.07 * mult * n * p * (1 - p) * 100 - 1e-9) / 100


def buy(g, t, price_c, won, stake=20.0, maker=False, extra=0.0):
    p = min(0.995, (price_c + extra) / 100)
    n = max(1, int(stake / p))
    f = fee(p, n, 0.25 if g["lg"] in MAKERPAY else 0.0) if maker else fee(p, n)
    return {"ev": g["lg"] + g["code"], "t": t, "cost": n * p + f, "pay": float(n if won else 0), "n": n, "lg": g["lg"]}


def summ(name, bets, B=300):
    if not bets:
        return f"{name:44s} none"
    ev = collections.defaultdict(lambda: [0.0, 0.0, 9e18])
    for b in bets:
        e = ev[b["ev"]]
        e[0] += b["pay"] - b["cost"]; e[1] += b["cost"]; e[2] = min(e[2], b["t"])
    R = sorted(ev.values(), key=lambda x: x[2])
    f = lambda rs: 100 * sum(r[0] for r in rs) / max(1e-9, sum(r[1] for r in rs))
    m = f(R) / 100
    se = 100 * math.sqrt(sum((r[0] - m * r[1]) ** 2 for r in R)) / sum(r[1] for r in R)
    h = len(R) // 2
    return (f"{name:44s} n={len(bets):6d} ev={len(R):5d} won={sum(b['pay'] > 0 for b in bets) / len(bets):.3f} avg={sum(b['cost'] for b in bets) / max(1e-9, sum(b.get('n', 0) or 1 for b in bets)):5.2f} "
            f"per100={f(R):+6.2f} [{f(R) - 1.645 * se:+6.2f},{f(R) + 1.645 * se:+6.2f}] halves {f(R[:h]):+6.2f} {f(R[h:]):+6.2f}")


# ---------------------------------------------------------------- first cheap look (older two thirds only)
DELAY = 90          # seconds after ESPN's own time stamp before we may act


def jump():
    """Is ESPN's goal time right? Minutes between its stamp and the biggest price move around it."""
    gs = load()
    c = collections.Counter()
    for g in gs:
        for t, sd, k, m in g["goals"]:
            rows = [r for r in g["m"][sd][2] if t - 420 <= r[0] <= t + 420 and r[1] is not None and r[4] is not None]
            best = None
            for a, b in zip(rows, rows[1:]):
                d = (b[1] + b[4] - a[1] - a[4]) / 2
                if best is None or d > best[0]:
                    best = (d, b[0] - t)
            if best and best[0] >= 5:
                c[math.floor(best[1] / 60)] += 1
    n = sum(c.values())
    print("minute candle (end) of the biggest jump minus ESPN goal time:", {k: round(v / n, 3) for k, v in sorted(c.items())}, n)


def pre(g):
    """Prices just before kick-off: {side: middle}"""
    out = {}
    for s in "had":
        r = at(g, s, g["ko"], 1200)
        if not r or r[1] is None or r[4] is None:
            return None
        out[s] = (r[1] + r[4]) / 2
    return out


def goal(delay=DELAY):
    """(a) after a goal: price drift and buy / hold / sell."""
    gs, delay = load(), int(delay)
    drift, B = collections.defaultdict(list), collections.defaultdict(list)
    for g in gs:
        p = pre(g)
        if not p:
            continue
        for i, (t, sd, k, m) in enumerate(g["goals"]):
            h, a = score(g, t)
            lead = (h - a) if sd == "h" else (a - h)              # scorer's lead after the goal
            role = "fav" if p[sd] > p["a" if sd == "h" else "h"] else "dog"
            mn = minute(g, t)
            nxt = min([x[0] for x in g["goals"][i + 1:]] + [g["end"]])
            tag = f"{role} {'level' if lead == 0 else 'behind' if lead < 0 else 'lead1' if lead == 1 else 'lead2+'} {'1st' if mn < 45 else '45-70' if mn < 70 else '70+'}"
            op = "a" if sd == "h" else "h"
            t0 = t + delay
            for who, s in (("scorer", sd), ("draw", "d"), ("other", op)):
                r = at(g, s, t0 + 59, 300)
                if not r or r[0] < t0 or r[1] is None or r[4] is None or r[4] - r[1] > 12:
                    continue
                mid0 = (r[1] + r[4]) / 2
                for w in (120, 300, 600, 900):
                    q = at(g, s, r[0] + w, 120)
                    if q and q[1] is not None and q[4] is not None:
                        drift[(who, tag, w)].append((q[1] + q[4]) / 2 - mid0)         # new goals included: that is the fair test
                won = g["win"] == s
                if 3 <= r[4] <= 97:
                    B[(who, tag, "yes")].append(buy(g, r[0], r[4], won))
                if 3 <= r[1] <= 97:
                    B[(who, tag, "no")].append(buy(g, r[0], 100 - r[1], not won))
    print("drift of the middle price (cents) after we may act: n, 2, 5, 10, 15 min, and standard error at 15")
    keys = sorted({k[:2] for k in drift})
    for k in keys:
        x = [drift[k + (w,)] for w in (120, 300, 600, 900)]
        if len(x[3]) >= 100:
            sd_ = (sum(v * v for v in x[3]) / len(x[3])) ** .5 / len(x[3]) ** .5
            print(f"{k[0]:7s}{k[1]:20s} {len(x[3]):5d} " + " ".join(f"{sum(v) / max(1, len(v)):+6.2f}" for v in x) + f"  +-{sd_:.2f}")
    print("held to the result, bought at the offer + fee")
    for k, b in sorted(B.items()):
        if len(b) >= 100:
            print(summ(" ".join(k), b))


def level(delay=60):
    """(b) level game: draw Yes / No at the offer by minute and score."""
    gs = load()
    B, C = collections.defaultdict(list), collections.defaultdict(lambda: [0, 0, 0.0, 0.0])
    for g in gs:
        for mn in range(5, 95, 5):
            t = g["ko"] + mn * 60 if mn <= 45 else g["s2"] + (mn - 45) * 60
            if t >= g["end"] or mn == 45:
                continue
            h, a = score(g, t)
            if h != a or any(t - 180 < x[0] <= t for x in g["goals"]) or any(t < x[0] <= t for x in g["goals"]):
                continue
            r = at(g, "d", t, 180)
            if not r or r[1] is None or r[4] is None or r[4] - r[1] > 10:
                continue
            won = g["win"] == "d"
            k = (f"{h}-{a}" if h < 2 else "2-2+", mn)
            x = C[k]
            x[0] += 1; x[1] += won; x[2] += (r[1] + r[4]) / 2; x[3] += r[4] - r[1]
            if r[4] <= 99:
                B[k + ("yes",)].append(buy(g, t, r[4], won))
            if r[1] >= 1:
                B[k + ("no",)].append(buy(g, t, 100 - r[1], not won))
    for k, x in sorted(C.items()):
        if x[0] >= 80:
            f = lambda b: 100 * sum(q["pay"] - q["cost"] for q in b) / max(1, sum(q["cost"] for q in b))
            print(f"{k[0]:5s} min {k[1]:2d} n={x[0]:5d} draw won {100 * x[1] / x[0]:5.1f} middle {x[2] / x[0]:5.1f} gap {x[3] / x[0]:4.1f}  yes {f(B[k + ('yes',)]):+6.1f}  no {f(B[k + ('no',)]):+6.1f} per $100")
    for w in ("yes", "no"):
        for lo, hi in ((5, 40), (50, 70), (75, 90)):
            for sc in ("0-0", "1-1", "2-2+"):
                b = [q for k, v in B.items() if k[2] == w and k[0] == sc and lo <= k[1] <= hi for q in v]
                print(summ(f"draw {w} {sc} min {lo}-{hi}", b))


def late():
    """(c) late sure side at the offer + fee, by minute, lead and price."""
    gs = load()
    B = collections.defaultdict(list)
    for g in gs:
        for mn in (75, 80, 85, 90):
            t = g["s2"] + (mn - 45) * 60
            if t >= g["end"]:
                continue
            h, a = score(g, t - DELAY)
            ld = abs(h - a)
            s = "d" if ld == 0 else "h" if h > a else "a"
            for side, who, won in ((s, "sure yes", g["win"] == s), ("d", "draw no", g["win"] != "d"), ("a" if s == "h" else "h", "loser no", None)):
                if side == s and who != "sure yes" or ld == 0 and who == "loser no":
                    continue
                if won is None:
                    won = g["win"] != side
                r = at(g, side, t, 180)
                if not r or r[1] is None or r[4] is None:
                    continue
                px = r[4] if who == "sure yes" else 100 - r[1]
                bd = r[1] if who == "sure yes" else 100 - r[4]
                for lo, hi in ((80, 90), (90, 95), (95, 98), (98, 99.5)):
                    if lo <= px < hi:
                        B[(who, min(ld, 3), mn, f"{lo}-{hi}")].append(buy(g, t, px, won))
                    if lo <= bd + 1 < hi and px > bd + 1:
                        B[("BID+1 " + who, min(ld, 3), mn, f"{lo}-{hi}")].append(buy(g, t, bd + 1, won, maker=True))
    for k, b in sorted(B.items(), key=str):
        if len(b) >= 60:
            print(summ(" ".join(map(str, k)), b))



if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
