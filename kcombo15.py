#!/usr/bin/env python3
"""Selling Kalshi combos made only of 15-minute crypto rounds (11 Dec 2026). Research only.

PAPER ONLY. Reads data already in the price store, never trades, no key, no login.

Jan's question: a Kalshi combo "XRP up 97c + DOGE up 93c" pays $10.70 for $10, while the two legs multiplied say
about $11.08. Can a small account be the seller (the house) of these crypto-only combos and keep the difference?

Two data sets, both already in the shared price store:
  kcb_cache/   (kcombos.py, 22 Nov): 28 days of random half-minutes of Kalshi's whole trade list, every combo trade
               in them with its legs, result and each leg's one-minute bid/ask. We keep the combos whose legs are
               all 15-minute crypto rounds.
  bt_cache/kc/ (kcrypto.py): 142 days of one-minute bid/ask and results of all 7 coins' 15-minute rounds. Used to
               measure how much the coins move together inside one round (`corr`), and to fit one number for it
               (rho, the pull between coins) per stretch of minutes left.

The fair price of a combo with coins that move together: every leg wins when its coin's hidden move stays on the
right side; the hidden moves share a common part (rho). `fair()` integrates that (one-dimensional Gauss-Hermite),
so a 97c + 93c pair "same way" is worth more than 97 x 93 = 90.2c.

    python3 store.py pull kcb_cache && python3 store.py pull bt_cache/kc
    python3 kcombo15.py corr        # do coins move together? table + fitted rho (about 1 minute)
    python3 kcombo15.py run         # crypto-only combo trades: house result, fair price check, our rule, money
    python3 kcombo15.py selftest    # offline
Report: backtest/kcombo15.md (text above the `<!-- tables -->` line is kept).
"""
import collections
import itertools
import math
import os
import statistics
import sys
import time

import numpy as np

import exam
import kcombos as kcb
import kcrypto as kc

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "backtest", "kcombo15.md")
STRETCH = [(1, 3, "1-3 min left"), (4, 7, "4-7 min left"), (8, 15, "8-15 min left")]
GH_X, GH_W = np.polynomial.hermite_e.hermegauss(40)       # E[f(Z)], Z ~ N(0,1)
GH_W = GH_W / GH_W.sum()


def stretch(mins):
    for lo, hi, name in STRETCH:
        if mins <= hi:
            return name
    return STRETCH[-1][2]


def ncdf(x):
    """Normal cdf, numpy only (Abramowitz-Stegun 7.1.26, error under 2e-7)."""
    x = np.asarray(x, dtype=float) / math.sqrt(2)
    s = np.sign(x)
    x = np.abs(x)
    t = 1 / (1 + 0.3275911 * x)
    y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * np.exp(-x * x)
    return 0.5 * (1 + s * y)


def nppf(p):
    p = min(max(p, 1e-6), 1 - 1e-6)
    lo, hi = -10.0, 10.0
    for _ in range(80):
        m = (lo + hi) / 2
        if 0.5 * (1 + math.erf(m / math.sqrt(2))) < p:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def fair(legs, rho):
    """legs = [(chance this leg wins, +1 if it needs the coin UP, -1 if DOWN)]. Chance every leg wins when the coins'
    hidden moves share a common part rho (0 = independent: legs multiplied)."""
    if rho <= 0:
        return float(np.prod([p for p, _ in legs]))
    a, b = math.sqrt(rho), math.sqrt(1 - rho)
    tot = np.ones_like(GH_X)
    for p, d in legs:
        tot = tot * ncdf((nppf(p) - d * a * GH_X) / b)
    return float((tot * GH_W).sum())


# ================================================================ do coins move together?

def rounds():
    """{close: {coin: (UP won?, {minute end: mid})}} from kcrypto's cache (with its 100x candle repair)."""
    win = collections.defaultdict(dict)
    for w in kc.load_windows():
        if w.get("res") not in ("yes", "no"):
            continue
        mids = {t: (r[0] + r[1]) / 2 for t, r in w["c"].items()
                if r[0] is not None and r[1] is not None and 0 < r[0] <= r[1] < 1}
        win[w["close"]][w["s"]] = (w["res"] == "yes", mids)
    return win


def looks(win, mins=range(1, 15)):
    """One row per round and minute: [(chance, direction, won)] of every coin's likely side, plus the stretch."""
    out = []
    for close, coins in win.items():
        for L in mins:
            t = close - 60 * L
            favs = []
            for s, (up_won, mids) in coins.items():
                m = mids.get(t)
                if m is None:
                    continue
                up = m >= 0.5
                favs.append((m if up else 1 - m, 1 if up else -1, up_won if up else not up_won))
            if len(favs) >= 2:
                out.append((close, L, favs))
    return out


def fit_rho(lk, lo_p=0.6):
    """Per stretch: the rho that makes pairs of likely sides (both lo_p+) win together as often as they really did."""
    res = {}
    for lo, hi, name in STRETCH:
        pairs = [(a, b) for _, L, f in lk if lo <= L <= hi for a, b in itertools.combinations(f, 2)
                 if a[0] >= lo_p and b[0] >= lo_p]
        rng = np.random.default_rng(7)
        if len(pairs) > 60000:
            pairs = [pairs[i] for i in rng.choice(len(pairs), 60000, replace=False)]
        z1 = np.array([nppf(a[0]) for a, b in pairs])[:, None]
        z2 = np.array([nppf(b[0]) for a, b in pairs])[:, None]
        d1 = np.array([a[1] for a, b in pairs])[:, None]
        d2 = np.array([b[1] for a, b in pairs])[:, None]
        hit = np.array([bool(a[2] and b[2]) for a, b in pairs])
        best = None
        for rho in np.arange(0.0, 0.951, 0.05):
            a_, b_ = math.sqrt(rho), math.sqrt(1 - rho)
            q = (ncdf((z1 - d1 * a_ * GH_X) / b_) * ncdf((z2 - d2 * a_ * GH_X) / b_) * GH_W).sum(axis=1)
            q = np.clip(q, 1e-6, 1 - 1e-6)
            ll = float(np.where(hit, np.log(q), np.log(1 - q)).sum())
            if best is None or ll > best[1]:
                best = (round(float(rho), 2), ll)
        res[name] = best[0]
    return res


def corr_tables(win=None):
    win = win or rounds()
    lk = looks(win)
    rho = fit_rho(lk)
    days = (max(win) - min(win)) / 86400
    L = [f"Data: {len(win):,} rounds of 15 minutes over {days:.0f} days, 7 coins (BTC, ETH, SOL, XRP, DOGE, BNB, HYPE), "
         "the middle of bid and ask at the end of each minute.", ""]
    L += ["### Two likely sides in the same round: how often do both win?", "",
          "| both legs priced | the two coins must go | stretch | pairs | legs multiplied | both really won | fair with the pull | $100 bought at legs multiplied paid back |",
          "|---|---|---|---|---|---|---|---|"]
    for plo, phi, pname in ((0.9, 1.0, "90c+"), (0.8, 0.9, "80-90c"), (0.6, 0.8, "60-80c")):
        for same in (True, False):
            for lo, hi, name in STRETCH:
                g = [(a, b) for _, Lm, f in lk if lo <= Lm <= hi for a, b in itertools.combinations(f, 2)
                     if plo <= a[0] < phi and plo <= b[0] < phi and (a[1] == b[1]) == same]
                if len(g) < 200:
                    continue
                pm = sum(a[0] * b[0] for a, b in g) / len(g)
                won = sum(1 for a, b in g if a[2] and b[2]) / len(g)
                sm = g if len(g) <= 5000 else g[:: len(g) // 5000]
                fr = sum(fair([a[:2], b[:2]], rho[name]) for a, b in sm) / len(sm)
                L.append(f"| {pname} | {'the same way' if same else 'opposite ways'} | {name} | {len(g):,} | {100 * pm:.1f}c | "
                         f"{100 * won:.1f}c | {100 * fr:.1f}c | ${100 * won / pm:.2f} |")
    L += ["", "### Bad rounds: how many likely sides (80c+, 3 minutes left) lose in the same round", "",
          "| likely sides that lost | rounds |", "|---|---|"]
    fails = collections.Counter()
    for _, Lm, f in lk:
        if Lm == 3 and len(f) >= 5:
            fails[sum(1 for x in f if x[0] >= 0.8 and not x[2])] += 1
    for k in sorted(fails):
        L.append(f"| {k} | {fails[k]:,} |")
    L += ["", "The pull between coins (rho, 0 = they move on their own, 1 = in lockstep), fitted on pairs of 60c+ sides: " +
          ", ".join(f"{k} {v:.2f}" for k, v in rho.items()), ""]
    return L, rho


# ================================================================ the combo trades

def crypto_trades():
    """Every crypto-only combo trade in kcb_cache with each leg's chance and direction at the trade minute."""
    out = []
    for d in kcb.load():
        horizon = d["d0"] + kcb.SKIP_DAYS * kcb.DAY - kcb.DAY // 2
        for sl in d["slices"]:
            for ts, tk, yp, n, tyes, block in sl["tr"]:
                c = sl["combos"].get(tk)
                if not c or not c["legs"] or kcb.kind_of(c["legs"]) != "crypto 15-min":
                    continue
                legs = [sl["legs"].get(lg[0]) for lg in c["legs"]]
                if any(x is None for x in legs) or c["res"] not in ("yes", "no") or c["sv"] is None or not 0 < yp < 1:
                    continue
                if max((x.get("exp") or x.get("close") or 0) for x in legs) > horizon:
                    continue
                ll, ok = [], True
                for lg, x in zip(c["legs"], legs):
                    q = kcb.quote_at(sl["min"].get(lg[0]), ts)
                    if not q or not 0 < q[0] <= q[1] < 1:
                        ok = False
                        break
                    mid = (q[0] + q[1]) / 2
                    up = 1 if lg[1] else -1           # every leg is "price up in next 15 mins?"; Yes = up
                    ll.append((mid if lg[1] else 1 - mid, up, q[1] - q[0]))
                if not ok:
                    continue
                mins = max(0, (min((x.get("close") or ts) for x in legs) - ts) / 60)
                out.append({"ts": ts, "d0": d["d0"], "slice": sl["a"], "yp": yp, "n": n, "tyes": tyes, "sv": c["sv"],
                            "legs": ll, "nlegs": len(ll), "mins": mins, "lock": max(0, (c.get("set") or ts) - ts),
                            "same": len({x[1] for x in ll}) == 1, "prod": float(np.prod([x[0] for x in ll])),
                            "spread": max(x[2] for x in ll)})
    return out


def covered_seconds():
    tot = 0
    for d in kcb.load():
        for sl in d["slices"]:
            tot += sl["b"] - sl["cov"]
    return tot


def house(r, price=None):
    """The house's result on one trade at `price` (default: the price really paid), after its half fee."""
    p = r["yp"] if price is None else price
    n = r["n"]
    if r["tyes"]:
        cost, back = n * (1 - p), n * (1 - r["sv"])
    else:
        cost, back = n * p, n * r["sv"]
    return {"cost": cost, "back": back, "fee": kcb.fee(kcb.MAKER_RATE, n, p), "tix": n * p if r["tyes"] else n * (1 - p)}


def line(name, g, price=None):
    if not g:
        return None
    hs = [house(r, price(r) if price else None) for r in g]
    cost = sum(h["cost"] for h in hs)
    tix = sum(h["tix"] for h in hs)
    net = sum(h["back"] - h["cost"] - h["fee"] for h in hs)
    won = sum(1 for h in hs if h["back"] > h["cost"])
    lk = sorted(h["cost"] for h in hs)
    return (f"| {name} | {len(g):,} | {kcb.usd(lk[len(lk) // 2])} | {won:,} of {len(g):,} | {kcb.usd(net)} | "
            f"{kcb.usd(100 * net / cost if cost else 0)} | {kcb.usd(100 * net / tix if tix else 0)} |")


HEAD = ["| | trades | house money at risk (middle trade) | house won | house profit | per $100 at risk | per $100 of tickets |",
        "|---|---|---|---|---|---|---|"]


def run(score="1"):
    t0 = time.time()
    win = rounds()
    ctab, rho = corr_tables(win)
    tr = crypto_trades()
    for r in tr:
        r["fair"] = fair([x[:2] for x in r["legs"]], rho[stretch(r["mins"])])
    yes = [r for r in tr if r["tyes"]]
    cover = covered_seconds()
    allc = sum(sl["n_all"] for d in kcb.load() for sl in d["slices"])
    keptc = sum(len(sl["combos"]) for d in kcb.load() for sl in d["slices"])
    days = sorted({r["d0"] for r in tr})
    L = ["<!-- tables -->", "", "## Do the coins move together? (142 days of rounds)", ""] + ctab
    L += ["## The crypto-only combo trades (28 days, 23 Oct-19 Nov)", "",
          f"Sampled: {cover:,} seconds of Kalshi's whole trade list ({cover / 3600:.1f} hours) over {len(days)} days. In them: "
          f"{len(tr):,} crypto-only combo trades we can score ({len(yes):,} where the asker bought the combo). "
          f"Our sample kept a random {keptc:,} of the {allc:,} combos traded in those seconds, so Kalshi sells roughly "
          f"{len(yes) * 86400 / cover * allc / keptc:,.0f} crypto-only combos a day (a rough count).", ""]
    # fair check
    L += ["### Is the price fair? (asker bought the combo)", "",
          "| buyer's price | trades | buyer paid | legs multiplied | fair with the pull | combos really paid back |", "|---|---|---|---|---|---|"]
    for lo, hi, name in ((0, .05, "under 5c"), (.05, .2, "5-20c"), (.2, .5, "20-50c"), (.5, .8, "50-80c"), (.8, .9, "80-90c"), (.9, 1, "90c+"), (0, 1, "all")):
        g = [r for r in yes if lo <= r["yp"] < hi]
        if not g:
            continue
        s = lambda k: sum(r[k] * r["n"] for r in g)
        paid = s("yp")
        L.append(f"| {name} | {len(g):,} | $100 | ${100 * s('prod') / paid:.2f} | ${100 * s('fair') / paid:.2f} | ${100 * s('sv') / paid:.2f} |")
    L += ["", "### The house's real result, by kind (asker bought the combo, house sold it at the price really paid)", ""] + HEAD
    groups = [("every trade", lambda r: True), ("2 legs", lambda r: r["nlegs"] == 2), ("3-4 legs", lambda r: 3 <= r["nlegs"] <= 4),
              ("5-7 legs", lambda r: 5 <= r["nlegs"] <= 7), ("8+ legs", lambda r: r["nlegs"] >= 8),
              ("all legs the same way", lambda r: r["same"]), ("legs both ways", lambda r: not r["same"]),
              ("Jan's kind: 2-3 legs, every leg 90c+", lambda r: r["nlegs"] <= 3 and min(x[0] for x in r["legs"]) >= 0.9),
              ("combo price 80c+", lambda r: r["yp"] >= 0.8), ("combo price 50-80c", lambda r: 0.5 <= r["yp"] < 0.8),
              ("combo price under 50c", lambda r: r["yp"] < 0.5),
              ("house risks $30 or less (fits a $300 bank)", lambda r: r["n"] * (1 - r["yp"]) <= 30),
              ("house risks $5 or less", lambda r: r["n"] * (1 - r["yp"]) <= 5)]
    groups += [(f"{name} (first leg's close)", (lambda lo, hi: lambda r: lo <= max(1, math.ceil(r["mins"])) <= hi)(lo, hi)) for lo, hi, name in STRETCH]
    for name, f in groups:
        x = line(name, [r for r in yes if f(r)])
        if x:
            L.append(x)
    L += ["", "### Price against our fair price: where the house really gets paid extra", "",
          "Extra = what the buyer paid minus our fair price (with the pull), in cents per $1 the combo can pay.", ""] + HEAD
    for lo, hi, name in ((-1, -0.02, "buyer paid 2c+ under fair"), (-0.02, 0.0, "0-2c under"), (0.0, 0.02, "0-2c over"),
                         (0.02, 0.05, "2-5c over"), (0.05, 1, "5c+ over")):
        x = line(name, [r for r in yes if lo <= r["yp"] - r["fair"] < hi])
        if x:
            L.append(x)
    # our rule: quote fair + margin, get the trade only when that is cheaper than what the pro charged
    L += ["", "### Our own rule: offer fair price + a margin, win the trade only when that beats the real price", "",
          "We sell at our own price, so the house gets less than the pro did; trades where our price is above theirs go to them.", ""]
    L += ["| margin | rule | " + HEAD[0][4:], "|---|" + HEAD[1]]
    exams = []
    first_half = set(days[: len(days) // 2])
    for m in (0.01, 0.02, 0.03, 0.05):
        for rname, f in (("every crypto combo", lambda r: True), ("2-3 legs only", lambda r: r["nlegs"] <= 3),
                         ("combo price 80c+", lambda r: r["fair"] >= 0.8)):
            g = [r for r in yes if f(r) and r["fair"] + m < r["yp"]]
            x = line(f"+{round(m * 100)}c | {rname}", g, price=lambda r, m=m: r["fair"] + m)
            if x:
                L.append(x)
                hs = [house(r, r["fair"] + m) for r in g]
                halves = []
                for part in (True, False):
                    hp = [house(r, r["fair"] + m) for r in g if (r["d0"] in first_half) == part]
                    c = sum(h["cost"] for h in hp)
                    halves.append(100 * sum(h["back"] - h["cost"] - h["fee"] for h in hp) / c if c else 0)
                exams.append((m, rname, g, halves))
    L += ["", "Both halves (per $100 at risk, first 14 days / last 14 days): " +
          "; ".join(f"+{round(m * 100)}c {n}: {kcb.usd(a)} / {kcb.usd(b)}" for m, n, g, (a, b) in exams), ""]
    # money for a small bank
    L += ["### Money: what one sold combo ties up, and for how long", ""]
    for name, f in (("every trade", lambda r: True), ("combo price 80c+", lambda r: r["yp"] >= 0.8), ("2-3 legs", lambda r: r["nlegs"] <= 3)):
        g = [r for r in yes if f(r)]
        tix = sorted(r["n"] * r["yp"] for r in g)
        risk = sorted(r["n"] * (1 - r["yp"]) for r in g)
        lock = sorted(r["lock"] / 60 for r in g)
        q = lambda xs, f: xs[min(len(xs) - 1, int(f * len(xs)))]
        small = sum(1 for x in risk if x <= 30)
        L.append(f"- {name}: buyer's ticket {kcb.usd(q(tix, .5))} middle, {kcb.usd(q(tix, .9))} for the biggest 1 in 10; "
                 f"house money at risk {kcb.usd(q(risk, .25))} / {kcb.usd(q(risk, .5))} / {kcb.usd(q(risk, .75))} / {kcb.usd(q(risk, .95))} "
                 f"(quarter / middle / three quarters / 1 in 20); locked {q(lock, .5):.0f} min middle; {small:,} of {len(g):,} risk $30 or less.")
    # exam lines
    if score != "0":
        L += ["## The shared exam", "", "```"]
        bl = lambda g, price=None: [{"ev": f"{r['ts'] // 900}", "t": r["ts"], "cost": house(r, price(r) if price else None)["cost"],
                                     "pay": (lambda h: h["back"] - h["fee"])(house(r, price(r) if price else None))} for r in g]
        import io
        import contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            exam.score(bl(yes), "Kalshi crypto-only combos: house at the real price", tries=1, src="kcombo15.py")
            jk = [r for r in yes if r["nlegs"] <= 3 and min(x[0] for x in r["legs"]) >= 0.9]
            exam.score(bl(jk), "Kalshi crypto-only combos: house on Jan's kind (2-3 legs, all 90c+)", tries=12, src="kcombo15.py")
            for m, rname, g, _ in exams:
                exam.score(bl(g, lambda r, m=m: r["fair"] + m), f"Kalshi crypto-only combos: fair + {round(m * 100)}c, {rname}",
                           tries=12, src="kcombo15.py")
        L += buf.getvalue().strip().splitlines() + ["```", ""]
    L += [f"(run took {time.time() - t0:.0f} s)"]
    keep = []
    if os.path.exists(OUT):
        txt = open(OUT).read()
        if "<!-- tables -->" in txt:
            keep = [txt.split("<!-- tables -->")[0].rstrip("\n"), ""]
    with open(OUT, "w") as f:
        f.write("\n".join(keep + L) + "\n")
    print("\n".join(L))


def selftest():
    assert abs(fair([(0.97, 1), (0.93, 1)], 0) - 0.97 * 0.93) < 1e-9
    a = fair([(0.97, 1), (0.93, 1)], 0.6)
    b = fair([(0.97, 1), (0.93, -1)], 0.6)
    assert 0.97 * 0.93 < a <= 0.93 + 1e-9, a          # same way: worth more than legs multiplied, at most the weaker leg
    assert b < 0.97 * 0.93, b                          # opposite ways: worth less
    assert abs(fair([(0.9, 1)], 0.5) - 0.9) < 1e-3
    assert abs(fair([(0.97, 1), (0.93, 1)], 0.999) - 0.93) < 5e-3
    assert stretch(2) == "1-3 min left" and stretch(9) == "8-15 min left"
    r = {"yp": 0.93, "n": 10, "tyes": 1, "sv": 0.0}
    h = house(r)
    assert abs(h["cost"] - 0.7) < 1e-9 and h["back"] == 10
    print("selftest ok")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "corr":
        print("\n".join(corr_tables()[0]))
    elif cmd == "run":
        run(*sys.argv[2:])
    elif cmd == "selftest":
        selftest()
