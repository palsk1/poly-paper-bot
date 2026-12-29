#!/usr/bin/env python3
"""kc_maker_jump's cushion on currencies, gold and silver (29 Dec 2026, Jan's ask)

PAPER ONLY, reads history, no orders.

    python3 store.py pull bt_cache/nf/k15x
    python3 fxjump.py [log]        # ~1 minute, writes the tables of backtest/fxjump.md

Replays kc_maker_fxmetal_core (the live fx bot's paper twin: 5 currency pairs, gold, silver, 95c+, 5 to 2 minutes left,
first minute that passes, $10 bids, filled only by contracts really sold into the bid) and swaps the cushion: a usual
move is the larger of the last hour's and the last 10 minutes' (like kc_maker_jump), or also the last 4 hours'.
The cushion is on Kalshi's own number, as in the core card. Text above <!-- tables --> in the report is kept.
"""
import collections
import datetime as dt
import os
import random
import sys
from concurrent.futures import ProcessPoolExecutor

import fxvol
import k15x

UTC, USD = dt.timezone.utc, 10.0
ts = lambda m, d: dt.datetime(2026, m, d, tzinfo=UTC).timestamp()
CUTS = [("to 31 Oct", 0, ts(11, 1)), ("Nov", ts(11, 1), ts(12, 1)), ("1-10 Dec", ts(12, 1), ts(12, 11)), ("from 11 Dec", ts(12, 11), 9e12)]
PAIRS = {s for s in fxvol.CORE if "USD" in s}
STRETCH = {"1 h or 10 min": ("s10",), "1 h or 4 h": ("s240",), "1 h, 10 min or 4 h": ("s10", "s240")}
usd = lambda x: f"-${-x:,.2f}" if x < 0 else f"+${x:,.2f}"


def looks(s):
    """Every minute (5 to 2 left) with a 95c+ bid: cushion with the last hour's moves, plus the other stretches."""
    ws, allm, out = k15x.load(s), {}, []
    for w in ws:
        allm.update({k: v for k, v in w["kv"].items() if k % 60 == 0 and v})
    for m in (5, 4, 3, 2):
        for r in k15x.maker_rows(ws, m, 0.95):
            if r["z"] is None:
                continue
            got = min(int(USD / r["price"] + 1e-9), int(r["sold"] or 0))
            out.append({"tk": r["tk"], "s": s, "close": r["close"], "m": m, "won": r["won"], "price": r["price"], "z": r["z"],
                        "s60": fxvol.sd(allm, r["t"], 60), "s10": fxvol.sd(allm, r["t"], 10), "s240": fxvol.sd(allm, r["t"], 240),
                        "got": got, "pnl": got * ((1.0 if r["won"] else 0.0) - r["price"])})
    return out


def rule(bar, keys=()):
    def ok(r):
        if not r["s60"]:
            return False
        if keys and not r["s10"]:
            return False
        return r["z"] * r["s60"] / max([r["s60"]] + [r[k] for k in keys if r[k]]) >= bar
    return ok


def bids(rows, ok):
    seen, out = set(), []
    for r in rows:                       # sorted by round, most minutes left first
        if r["tk"] not in seen and ok(r):
            seen.add(r["tk"])
            if r["got"]:
                out.append(r)
    return out


def cell(g):
    return f"{len(g)} / {sum(not r['won'] for r in g)}, {usd(sum(r['pnl'] for r in g))}"


def daily(bs):
    d = collections.defaultdict(float)
    for r in bs:
        d[int((r["close"] - 1) // 86400)] += r["pnl"]
    return d


def main():
    with ProcessPoolExecutor(4) as ex:
        rows = [r for part in ex.map(looks, fxvol.CORE) for r in part]
    rows.sort(key=lambda r: (r["close"], r["tk"], -r["m"]))
    days = len({int((r["close"] - 1) // 86400) for r in rows})
    L = ["### How far the history reaches", ""]
    for s in fxvol.CORE:
        c = [r["close"] for r in rows if r["s"] == s]
        L.append(f"- {k15x.NAMES[s]}: {dt.datetime.fromtimestamp(min(c), UTC):%d %b} to {dt.datetime.fromtimestamp(max(c), UTC):%d %b}")
    rules = [("today's rule (last hour, bar 2.3)", rule(2.3))]
    rules += [(f"last hour only, bar {b}", rule(b)) for b in (1.8, 2.0, 2.6)]
    rules += [(f"{n}, bar {b}", rule(b, k)) for n, k in STRETCH.items() for b in (1.6, 1.8, 2.0, 2.3)]
    got = {n: bids(rows, ok) for n, ok in rules}
    L += ["", f"### Bought bids / lost, P&L at ${USD:.0f} bids", "",
          "| A usual move is the larger of | " + " | ".join(c[0] for c in CUTS) + " | All | Pairs | Gold + silver | Worst day |", "|" + "---|" * (len(CUTS) + 5)]
    for n, bs in got.items():
        L.append(f"| {n} | " + " | ".join(cell([r for r in bs if a <= r["close"] - 1 < b]) for _, a, b in CUTS) + f" | {cell(bs)} | "
                 + f"{cell([r for r in bs if r['s'] in PAIRS])} | {cell([r for r in bs if r['s'] not in PAIRS])} | {usd(min(daily(bs).values()))} |")
    # The card's rule (10 minutes, bar 2.3) was picked and committed on data to 18 Dec (pairs) / 27 Nov (gold, silver).
    # Everything after that came later, so it is a fresh check.
    fresh = lambda r: r["close"] > (ts(12, 19) if r["s"] in PAIRS else ts(11, 28))
    L += ["", "### Fresh days only (pairs from 19 Dec, gold and silver from 28 Nov)", "", "| Rule | Pairs | Gold + silver | Together |", "|---|---|---|---|"]
    for n in (rules[0][0], "1 h or 10 min, bar 2.3", "1 h or 10 min, bar 1.8"):
        g = [r for r in got[n] if fresh(r)]
        L.append(f"| {n} | {cell([r for r in g if r['s'] in PAIRS])} | {cell([r for r in g if r['s'] not in PAIRS])} | {cell(g)} |")
    base = daily(got[rules[0][0]])
    random.seed(4)
    L += ["", f"### Difference a day against today's rule ({days} days, whole days re-drawn 4,000 times)", ""]
    for n in got:
        d = daily(got[n])
        x = [d.get(k, 0) - base.get(k, 0) for k in sorted(set(d) | set(base))]
        z = sorted(sum(random.choices(x, k=len(x))) / len(x) for _ in range(4000))
        if n != rules[0][0]:
            L.append(f"- {n}: {usd(sum(x) / len(x))}, luck range {usd(z[200])} to {usd(z[3800])}")
    print("\n".join(L))
    import exam
    for n in ("1 h or 10 min, bar 2.3",):
        exam.score([{"cost": r["got"] * r["price"], "pay": r["got"] * (1.0 if r["won"] else 0.0), "t": r["close"], "ev": r["close"]} for r in got[n]],
                   f"fx + gold + silver bid with kc_maker_jump's cushion ({n})", tries=len(rules), src="fxjump.py",
                   note="Kalshi 15-minute rounds, real trade lists, one look a minute.", log="log" in sys.argv)
    path = os.path.join(k15x.OUT, "fxjump.md")
    head = open(path).read().split("<!-- tables -->")[0] if os.path.exists(path) else ""
    open(path, "w").write(head + "<!-- tables -->\n\n" + "\n".join(L) + "\n")


if __name__ == "__main__":
    main()
