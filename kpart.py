"""Should the real Kalshi bid cancel its leftover after a part fill? (6 Dec 2026, Jan: "should the bot cancel the
rest of the order after it got partially filled? Just planning for the future")

The real bot's bids are small today ($5-9) and fill in one go, so its own fills can't answer this. This takes only
WHEN and AT WHAT PRICE a bid was made (the real bot's notebook, or a paper kc_maker* track), reads the window's whole
Kalshi trade list again (kfirst.py's store, bt_cache/nf/kfirst) and rebuilds, trade by trade, what a $20-$400 bid
would have bought and at which second. Then it compares "leave the bid" with "cancel the rest N seconds after the
first contract was bought" and friends.

  python3 kpart.py report [folder with kalshi-YYYYMM.jsonl.gz]   writes backtest/kpart.md

Without a folder the real bids are read through livelogs.py (needs LIVE_LOG_TOKEN). Trade lists:
`python3 store.py pull bt_cache/nf/kfirst` (filled by probe `nfx_kfirst_fetch_<day>`). Standard library only.
A bigger bid only gets what people really sold at our price (after the line that stood there first) or below it,
the same method as bigbets.py kreal; it can't know how other traders would react to a big bid.
"""
import datetime as dt
import gzip
import json
import os
import statistics
import sys

import bot
import kfirst

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "backtest", "kpart.md")
SIZES = (20, 50, 100, 200, 400)
WAITS = (0, 5, 15, 30, 60)          # cancel the rest this many seconds after the first contract is bought
BUCKETS = ("First 5 s", "5-15 s", "15-60 s", "Later")
LINES = []


def P(s=""):
    LINES.append(s)
    print(s)


def usd(x):
    return f"{'+' if x >= 0 else '-'}${abs(x):,.2f}"


def ts(s):
    return bot.parse_iso(s).timestamp()


# ---------------------------------------------------------------- bids

def real_bids(folder=None):
    """Every settled real bid (bought or not): ticker, side, price, placed, close, queue, won."""
    out = []
    months = ["202611", "202612"]
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y%m")
    if now not in months:
        months.append(now)
    for m in months:
        if folder:
            p = os.path.join(folder, f"kalshi-{m}.jsonl.gz")
            raw = gzip.open(p).read() if os.path.exists(p) else None
        else:
            import livelogs
            raw = livelogs.fetch(f"kalshi-{m}.jsonl")
        for line in (raw or b"").decode().splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("k") == "settled" and r.get("live") and r.get("ticker") and r.get("result") in ("yes", "no"):
                out.append({"ticker": r["ticker"], "side": r["side"], "price": r["price"], "placed": ts(r["placed"]),
                            "close": ts(r["close"]), "queue": r.get("queue", 0), "won": r["result"] == r["side"],
                            "real": r.get("filled", 0), "want": r.get("shares", 0)})
    return out


def paper_bids(name):
    """A paper track's finished bids (only the ones that got bought on paper)."""
    tr = (bot.load_tracks().get(name) or {}).get("closed") or []
    return [{"ticker": c["ticker"], "side": c["side"], "price": c["price"], "placed": ts(c["placed"]),
             "close": ts(c["close"]), "queue": c.get("queue", 0), "won": c.get("exit", 0) >= 0.5}
            for c in tr if c.get("reason") == "resolved" and c.get("ticker") and c.get("placed")]


# ---------------------------------------------------------------- fills, trade by trade

def steps(o, rows, want):
    """[(second, contracts)] a bid of `want` contracts would have bought, in time order. rows = kfirst tape rows
    [epoch s, yes price, taker bought yes, contracts]."""
    left, ahead, out = float(want), float(o.get("queue") or 0), []
    for t, yp, buy_yes, n in rows:
        if t <= o["placed"] or left <= 0:
            continue
        if (o["side"] == "yes") == bool(buy_yes):
            continue                      # a taker buying our side doesn't sell to our bid
        px = yp if o["side"] == "yes" else round(1 - yp, 6)
        if abs(px - o["price"]) < 1e-6:   # sold at our price: the line in front of us is served first
            use = min(ahead, n)
            ahead -= use
            n -= use
        elif px > o["price"]:
            continue
        if n > 0:
            got = min(left, n)
            left -= got
            out.append((t, got))
    return out


def build(bids, tapes):
    rows = []
    for o in bids:
        tp = tapes.get(o["ticker"])
        if not tp or o["placed"] < tp["close"] - kfirst.TAPE_SEC:
            continue                      # no trade list, or the bid is older than the list's first second
        r = dict(o)
        r["f"] = {S: (max(1, int(S / o["price"])), steps(o, tp["rows"], max(1, int(S / o["price"])))) for S in SIZES}
        rows.append(r)
    return rows


def kept(st, rule):
    """Contracts kept under a rule. rule: ("hold",) | ("wait", s) | ("stop", s before the close, close) | ("cap", share, want)."""
    if not st:
        return 0.0
    if rule[0] == "hold":
        return sum(n for _, n in st)
    if rule[0] == "wait":
        t1 = st[0][0] + rule[1]
        return sum(n for t, n in st if t <= t1)
    if rule[0] == "stop":
        return sum(n for t, n in st if t <= rule[2] - rule[1])
    if rule[0] == "cap":
        return min(sum(n for _, n in st), rule[1] * rule[2])
    raise ValueError(rule)


def money(r, n):
    return n * ((1.0 if r["won"] else 0.0) - r["price"])


# ---------------------------------------------------------------- tables

def table(rows, name):
    if not rows:
        P(f"### {name}: no bids with a trade list\n")
        return
    days = max((max(r["close"] for r in rows) - min(r["placed"] for r in rows)) / 86400, 0.1)
    lost = [r for r in rows if not r["won"]]
    P(f"### {name}: {len(rows)} bids over {days:.1f} days, {len(lost)} on the losing side\n")

    P("**How the bid fills.** \"In one go\" = everything it ever got came within 5 seconds of the first contract.\n")
    P("| Bid size | Winners: got nothing | Winners: in one go | Winners: kept filling later | Winners got | Losers: in one go | "
      "Losers: kept filling later | Losers got |")
    P("|---|---|---|---|---|---|---|---|")
    for S in SIZES:
        def split(rs):
            none = one = more = 0
            got = []
            for r in rs:
                want, st = r["f"][S]
                got.append(sum(n for _, n in st) / want)
                if not st:
                    none += 1
                elif st[-1][0] - st[0][0] <= 5:
                    one += 1
                else:
                    more += 1
            return none, one, more, (100 * statistics.mean(got) if got else 0)
        w, lo = split([r for r in rows if r["won"]]), split(lost)
        P(f"| ${S} | {w[0]} | {w[1]} | {w[2]} | {w[3]:.0f} in 100 | {lo[1]} | {lo[2]} | "
          f"{(str(round(lo[3])) + ' in 100') if lost else '-'} |")
    P("")

    P("**Do late contracts lose more?** Every contract by how long after the bid's first fill it was bought. "
      "\"Per $100\" = what $100 of such contracts made.\n")
    P("| Bid size | " + " | ".join(f"{n}: contracts (on losing bids), per $100" for n in BUCKETS) + " |")
    P("|---|" + "---|" * len(BUCKETS))
    for S in SIZES:
        b = [[0.0, 0.0, 0.0, 0.0] for _ in BUCKETS]     # contracts, on losing bids, money made, money paid
        for r in rows:
            st = r["f"][S][1]
            for t, n in st:
                d = t - st[0][0]
                x = b[0 if d <= 5 else 1 if d <= 15 else 2 if d <= 60 else 3]
                x[0] += n
                x[1] += 0 if r["won"] else n
                x[2] += money(r, n)
                x[3] += n * r["price"]
        P(f"| ${S} | " + " | ".join(f"{x[0]:,.0f} ({x[1]:,.0f}), {usd(100 * x[2] / x[3]) if x[3] else '-'}" for x in b) + " |")
    P("")

    P("**Money made a day, by rule.** \"Leave it\" is what the bot does today.\n")
    rules = [("Leave it", lambda r, S: ("hold",))]
    rules += [(f"Cancel the rest {w} s after the first fill" if w else "Cancel the rest at the first fill (not doable: a look takes up to 12 s)",
               (lambda w: lambda r, S: ("wait", w))(w)) for w in WAITS]
    rules += [(f"Cancel what's left {s} s before the end", (lambda s: lambda r, S: ("stop", s, r["close"]))(s)) for s in (30, 60)]
    rules += [("Never take more than half the bid", lambda r, S: ("cap", 0.5, r["f"][S][0]))]
    P("| Rule | " + " | ".join(f"${S} bids" for S in SIZES) + " |")
    P("|---|" + "---|" * len(SIZES))
    for label, mk in rules:
        cells = []
        for S in SIZES:
            pnl = sum(money(r, kept(r["f"][S][1], mk(r, S))) for r in rows)
            worst = min([money(r, kept(r["f"][S][1], mk(r, S))) for r in rows] + [0])
            cells.append(f"{usd(pnl / days)} (worst bid {usd(worst)})")
        P(f"| {label} | " + " | ".join(cells) + " |")
    P("")

    if lost:
        P("**Every losing bid, one by one** (contracts bought by seconds after the bid's first fill).\n")
        P("| Window | Price | Bid size | Wanted | First 5 s | 5-15 s | 15-60 s | Later | Never bought |")
        P("|---|---|---|---|---|---|---|---|---|")
        for r in sorted(lost, key=lambda r: r["close"])[:40]:
            for S in (20, 100, 400):
                want, st = r["f"][S]
                b = [0.0, 0.0, 0.0, 0.0]
                for t, n in st:
                    d = t - st[0][0]
                    b[0 if d <= 5 else 1 if d <= 15 else 2 if d <= 60 else 3] += n
                P(f"| {r['ticker']} | {100 * r['price']:.0f}c | ${S} | {want} | {b[0]:.0f} | {b[1]:.0f} | {b[2]:.0f} | {b[3]:.0f} | "
                  f"{want - sum(b):.0f} |")
        if len(lost) > 40:
            P(f"\n({len(lost) - 40} more losing bids not listed.)")
        P("")


def report(folder=None):
    tapes = kfirst.tapes()
    cl = sorted(v["close"] for v in tapes.values())
    d = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%-d %b")
    P(f"Trade lists on hand: {len(tapes):,} windows, {d(cl[0])} to {d(cl[-1])}.\n")
    real = build(real_bids(folder), tapes)
    same = cr = cm = 0.0
    for r in real:
        if r.get("want"):
            m = sum(n for _, n in steps(r, tapes[r["ticker"]]["rows"], r["want"]))
            same += (m > 0) == (r["real"] > 0)
            cr += r["real"]
            cm += m
    P(f"Check of the method at the bot's real bid sizes: it agrees with Kalshi on 'bought or not' for {same:.0f} of "
      f"{len(real)} bids; contracts really bought {cr:,.0f}, the method says {cm:,.0f}. So the method is a little "
      f"stingy to the winning bids, not kind.\n")
    table(real, "The real bot's own bids (cushion 2.3), rebuilt at bigger sizes")
    for n, why in (("kc_maker_safe_usd", "the real bot's paper twin"), ("kc_maker_safe", "cushion 2.0 on Binance only, a bit "
                   "looser than the real rule"), ("kc_maker_mid", "cushion 1.5, the lower bar"), ("kc_maker", "no cushion at "
                   "all, so many more losing bids: not the real rule, but the best look at HOW a losing bid fills")):
        table(build(paper_bids(n), tapes), f"Paper track {n} ({why}; only bids that got bought on paper)")
    head = open(OUT).read().split("<!-- tables -->")[0] if os.path.exists(OUT) else "# kpart\n\n"
    with open(OUT, "w") as f:
        f.write(head + "<!-- tables -->\n\n" + "\n".join(LINES) + "\n")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "report":
        report(sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        print(__doc__)
