#!/usr/bin/env python3
"""Combo house, "what have we missed?" (Jan, 25 Dec 2026). Report: backtest/combomiss.md. Research only: reads the
listener's logs, sends nothing, no key.

    python3 store.py pull bt_cache/cmbq     # sold parlays with leg results (combolosses.py fetch / buyers)
    python3 combomiss.py luck               # the house result with the luck of the single games taken out
    python3 combomiss.py trips [dir]        # round trips: the same combo bought from one pro and sold to another
                                            # seconds later. dir = the listener's day files (release `quoter-data`);
                                            # left out = downloads them (about 650 MB, needs gh)
    python3 combomiss.py who                # the same trips seen from the public trade list: one wallet on both sides?
                                            # (needs buyers.jsonl.gz, probe `cl_buyers`; wallets are short hashes)
    python3 combomiss.py selftest

Luck taken out: a parlay's worth moves by worth / leg price for each leg. Each leg's surprise (1 or 0 minus its price at
the quote) times that is taken off the result. Single prices are fair on average, so the mean should stay the same while
most of the noise goes. The part taken off is shown too ("from legs"): if it stays below $0 for months, it is not luck but
pros knowing that a leg's price is wrong.
"""
import bisect
import collections
import glob
import gzip
import json
import math
import os
import subprocess
import sys

FEE = 0.05            # combo taker fee: 0.05 x price x (1 - price) a share, on the buy and on the sell


def fee(p):
    return FEE * p * (1 - p)


def leg_luck(fair, mids, res):
    """How much of the parlay's result came from single legs beating or missing their own price (first order)."""
    return fair * sum((r - m) / m for r, m in zip(res, mids))


def mean_days(rows):
    """rows [(day, x)] -> (n, mean per $100, +- counted by whole days)."""
    n = len(rows)
    if n < 2:
        return n, 0.0, float("nan")
    m, by, cnt = sum(x for _, x in rows) / n, collections.defaultdict(float), collections.Counter()
    for d, x in rows:
        by[d] += x
        cnt[d] += 1
    k = len(by)
    se = math.sqrt(sum((by[d] - m * cnt[d]) ** 2 for d in by) * k / max(1, k - 1)) / n
    return n, 100 * m, 100 * se


def luck():
    import combolosses as C
    lr = json.load(gzip.open(os.path.join(C.DIR, "legres.json.gz"), "rt"))
    S = []
    for d in C.load():
        res = [(lr.get(t) or {}).get("r") for t in d["toks"]]
        if d["win"] is None or None in res or d["sg"] or not C.wins(d) or d["fair"] * 1.05 >= 0.97:
            continue
        q = d["fair"] * 1.05
        d["raw"] = (q - (1 - d["win"])) / (1 - q)
        d["luck"] = -leg_luck(d["fair"], d["mids"], res) / (1 - q)
        S.append(d)
    cuts = [("2-4 legs (main)", lambda d: d["n"] <= 4), ("2 legs", lambda d: d["n"] == 2), ("3-6 legs (combo_legs36)", lambda d: d["n"] > 2),
            ("3-6 legs, ticket $100+", lambda d: d["n"] > 2 and d["size"] >= 100), ("3-6 legs, ticket under $10", lambda d: d["n"] > 2 and d["size"] < 10)]
    spans = [("all days", 0, 9e12), ("before 3 Dec", 0, 1796256000), ("3-13 Dec", 1796256000, 1797206400), ("from 14 Dec", 1797206400, 9e12)]
    print("per $100 at risk: as it paid | luck taken out | the luck (from legs)")
    for nm, f in cuts:
        for sp, lo, hi in spans:
            B = [d for d in S if f(d) and lo <= d["t"] < hi]
            out = [mean_days([(int(d["t"] // 86400), g(d)) for d in B]) for g in
                   (lambda d: d["raw"], lambda d: d["raw"] - d["luck"], lambda d: d["luck"])]
            print(f"{nm:28s} {sp:13s} {len(B):6d}  " + " | ".join(f"{m:+6.2f} (+-{s:.2f})" for _, m, s in out))


def day_trades(path):
    """Every combo trade the listener heard in one day file: (combo, BUY/SELL, price, shares, seconds, legs)."""
    out = []
    with gzip.open(path, "rt") as f:
        for ln in f:
            if not ln[:14].replace(" ", "").startswith('{"k":"trade'):
                continue
            try:
                x = json.loads(ln)
                out.append((x["cid"], x["dir"], float(x["price"]) / 1e6, float(x["size"]) / 1e6, int(x["at"]) / 1000, len(x["legs"])))
            except (ValueError, KeyError, TypeError):
                continue
    return out


def round_trips(trades, window=10.0, tol=0.03):
    """Pairs of one BUY and one SELL of the same combo, the same number of shares (within tol), within window seconds.
    Each trade is used once. net = what is left a share after both fees. Same size and seconds apart = one trader who
    bought from one pro and sold to another (checked on wallets: `combolosses.py buyers`)."""
    by = collections.defaultdict(lambda: ([], []))
    for i, x in enumerate(sorted(trades, key=lambda x: x[4])):
        by[x[0]][0 if x[1] == "BUY" else 1].append(x)
    out = []
    for cid, (B, S) in by.items():
        ts, used = [b[4] for b in B], set()
        for s in S:
            best = None
            for j in range(bisect.bisect_left(ts, s[4] - window), bisect.bisect_right(ts, s[4] + window)):
                b = B[j]
                if j in used or not b[3] or abs(s[3] / b[3] - 1) > tol:
                    continue
                if best is None or abs(b[4] - s[4]) < abs(B[best][4] - s[4]):
                    best = j
            if best is None or not 0.02 < s[2] < 0.98:
                continue
            used.add(best)
            b = B[best]
            net = s[2] - fee(s[2]) - b[2] - fee(b[2])
            out.append({"cid": cid, "t": s[4], "n": s[5], "buy": b[2], "sell": s[2], "shares": min(b[3], s[3]), "gap": s[4] - b[4],
                        "net": net, "usd": net * min(b[3], s[3]), "stake": b[2] * b[3]})
    return out


def trips(d=None):
    import tempfile
    import time
    if not d:
        d = tempfile.mkdtemp()
        subprocess.run(["gh", "release", "download", "quoter-data", "-R", "palsk1/poly-paper-bot", "-D", d], check=True)
    tot = []
    print("day       trips  combos  lost  $ kept  biggest stake")
    for p in sorted(glob.glob(os.path.join(d, "quoter-*.jsonl.gz"))):
        R = round_trips(day_trades(p))
        tot += R
        if R:
            print(time.strftime("%d %b", time.gmtime(R[0]["t"])), f"{len(R):8d} {len({r['cid'] for r in R}):7d} {sum(r['net'] < 0 for r in R):5d}"
                  f" {sum(r['usd'] for r in R):8.0f} {max(r['stake'] for r in R):8.0f}", flush=True)
    st = sorted(r["stake"] for r in tot)
    print(f"all: {len(tot)} trips, {sum(r['net'] < 0 for r in tot)} lost, ${sum(r['usd'] for r in tot):.0f} kept after both fees, "
          f"middle stake ${st[len(st) // 2]:.2f}, 1 in 10 over ${st[-len(st) // 10]:.2f}")


def one_wallet_trips(rows, window=15, tol=0.03):
    """rows [combo, seconds, wallet, side, outcome, price, shares] (buyers.jsonl.gz) -> {wallet: [trip]}: the same wallet
    bought and sold the same combo, same shares, within window seconds. Each trade once."""
    g, out = collections.defaultdict(lambda: ([], [])), collections.defaultdict(list)
    for c, t, w, side, _, p, z in rows:
        if w and float(z or 0) > 0:
            g[(c, w)][0 if side == "BUY" else 1].append((float(t), float(p), float(z)))
    for (c, w), (B, S) in g.items():
        B, used = sorted(B), set()
        for t, p, z in sorted(S):
            for i, (bt, bp, bz) in enumerate(B):
                if i in used or abs(bz / z - 1) > tol or abs(t - bt) > window:
                    continue
                used.add(i)
                out[w].append({"cid": c, "t": bt, "usd": (p - fee(p) - bp - fee(bp)) * bz, "stake": bp * bz})
                break
    return out


def who():
    """Is it one person on both sides, how many share it, and do they get stuck with a combo they couldn't sell on?"""
    import time
    import combolosses as C
    with gzip.open(os.path.join(C.DIR, "buyers.jsonl.gz"), "rt") as f:
        rows = [json.loads(ln) for ln in f]
    W = one_wallet_trips(rows)
    A = [(r, w) for w, v in W.items() for r in v]
    print(f"{len(A)} trips by one and the same wallet, {len(W)} wallets, ${sum(r['usd'] for r, _ in A):.0f} kept, "
          f"{sum(r['usd'] < 0 for r, _ in A)} lost, middle stake ${sorted(r['stake'] for r, _ in A)[len(A) // 2]:.2f}")
    day = collections.defaultdict(list)
    for r, w in A:
        day[int(r["t"] // 86400)].append((r, w))
    for d in sorted(day):
        by = collections.Counter()
        for r, w in day[d]:
            by[w] += r["usd"]
        print(time.strftime("%d %b", time.gmtime(d * 86400)), f"{len(day[d]):5d} trips ${sum(by.values()):7.0f}  {len(by):4d} wallets, best one ${max(by.values()):.0f}, "
              f"{len({r['cid'] for r, _ in day[d]})} combos")
    tot = sorted(((sum(r["usd"] for r in v), len(v)) for v in W.values()), reverse=True)
    print("  best wallets:", ", ".join(f"${u:.0f} on {n}" for u, n in tot[:6]))
    # stuck? look at random sold combos that hold no known trip
    ids = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backtest", "combomiss_ids.txt")
    with open(ids) as f:
        known = set(f.read().split())
    busy = {w for w, v in W.items() if len(v) >= 5}
    rnd, held = set(), collections.defaultdict(float)
    for c, _, w, side, _, _, z in rows:
        if c not in known:
            rnd.add(c)
            if w in busy:
                held[(c, w)] += float(z) if side == "BUY" else -float(z)
    print(f"stuck: in {len(rnd)} random other combos these wallets bought {len(held)}, and never sold {sum(v > 0.05 for v in held.values())}")


def selftest():
    assert abs(leg_luck(0.25, [0.5, 0.5], [1, 0]) - 0.0) < 1e-12 and leg_luck(0.25, [0.5, 0.5], [1, 1]) == 0.5
    tr = [("a", "BUY", .20, 10, 100, 2), ("a", "SELL", .24, 10, 103, 2), ("a", "SELL", .24, 10, 104, 2),   # one buy pays for one sell
          ("b", "BUY", .20, 10, 100, 2), ("b", "SELL", .24, 5, 103, 2), ("c", "BUY", .2, 10, 100, 2), ("c", "SELL", .3, 10, 120, 2)]
    R = round_trips(tr)
    assert len(R) == 1 and R[0]["cid"] == "a" and abs(R[0]["net"] - (.04 - fee(.2) - fee(.24))) < 1e-12
    V = one_wallet_trips([["a", 100, "w", "BUY", 0, .2, 10], ["a", 103, "w", "SELL", 0, .24, 10], ["a", 103, "x", "SELL", 0, .24, 10]])
    assert list(V) == ["w"] and len(V["w"]) == 1 and abs(V["w"][0]["usd"] - 10 * (.04 - fee(.2) - fee(.24))) < 1e-9
    assert mean_days([(1, .01), (2, .03)])[:2] == (2, 2.0)
    print("combomiss selftest ok")


if __name__ == "__main__":
    c = sys.argv[1] if len(sys.argv) > 1 else "luck"
    {"luck": luck, "who": who, "trips": lambda: trips(sys.argv[2] if len(sys.argv) > 2 else None), "selftest": selftest}[c]()
