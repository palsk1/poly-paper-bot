#!/usr/bin/env python3
"""Does pausing a real Kalshi bot after lost bids save or cost money? (29 Dec 2026, Jan's ask)

PAPER ONLY, reads history, no orders.

    python3 store.py pull bt_cache/kc bt_cache/khr/kc15 bt_cache/nf/k15x
    python3 losspause.py <folder with kalshi-YYYYMM.jsonl and kfx-YYYYMM.jsonl from poly-live-logs>   (~2 minutes)

Every rule is "N lost bids inside W hours = no new bids for P hours" (losses that caused a pause are used up), next to
"never pause" and today's rule (2 lost bids in one UTC day = pause to 00:00 UTC). A loss is known 1 minute after the
round closes; bids already placed stay. Four sets, each at $5 a bid:
  crypto history  the real crypto rule on Kalshi's rounds since July (kjump.py's replay, one look a minute)
  crypto real     the real crypto bot's own bought bids since 22 Nov (nothing in the hours it was really paused)
  fx history      the fx bot's rule on Kalshi's rounds (k15x data; no last 1.5 min, no currency pairs at rollover)
  fx paper        kc_maker_fxmetal_core, the fx bot's paper twin since 11 Dec (never pauses; same rollover skip)
Plus: what the paper twin made in the hours a real bot was paused. Report: backtest/losspause.md (text above the
<!-- tables --> line is kept).
"""
import bisect
import collections
import datetime as dt
import json
import os
import random
import sys
from concurrent.futures import ProcessPoolExecutor

import fxvol
import k15x
import kcrypto as kc
import kjump
import trackstore

UTC, H, USD = dt.timezone.utc, 3600.0, 5.0
PAIRS = {"KXEURUSD15M", "KXGBPUSD15M", "KXUSDJPY15M", "KXUSDCAD15M", "KXAUDUSD15M"}
ROOT = os.path.dirname(os.path.abspath(__file__))
sec = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
usd = lambda x: f"-${-x:,.2f}" if x < 0 else f"+${x:,.2f}"


def bet(placed, close, price, won, usd_bid=USD):
    return {"t": placed, "known": close + 60, "close": close, "won": won,
            "pnl": ((1.0 if won else 0.0) - price) / price * usd_bid}


def rollover(series, close):
    m = (close % 86400) / 60
    return series in PAIRS and 21 * 60 <= m <= 22 * 60 + 30


def fx_series(s):
    ws, out = k15x.load(s), []
    for r in k15x.loop_rows(ws, 2.3, 0.95, (5, 4, 3, 2)):
        if (r["sold"] or 0) >= 1 and not rollover(s, r["close"]):
            out.append(bet(r["t"], r["close"], r["price"], r["won"]))
    return out


def crypto_series(s):
    return [bet(r["close"] - 60 * r["m"], r["close"], r["price"], r["won"]) for r in kjump.bids(kjump.looks(s), kjump.today)]


def job(a):
    return a[0], (crypto_series if a[0] == "crypto history" else fx_series)(a[1])


def simulate(bets, rule):
    """rule: None, "day", or (n, window hours, pause hours). Returns the bets that would still be made, pauses."""
    if rule is None:
        return bets, 0
    keep, ev, until, pauses, waiting = [], [], 0.0, 0, []
    for b in sorted(bets, key=lambda b: b["t"]):
        for l in sorted(x for x in waiting if x <= b["t"]):       # losses that are known by now
            waiting.remove(l)
            ev.append(l)
            if rule == "day":
                hit = sum(x // 86400 == l // 86400 for x in ev) >= 2
                end = (l // 86400 + 1) * 86400
            else:
                hit = sum(x > l - rule[1] * H for x in ev) >= rule[0]
                end = l + rule[2] * H
            if hit:
                pauses += end > until
                until, ev = max(until, end), []
        if b["t"] >= until:
            keep.append(b)
            if not b["won"]:
                waiting.append(b["known"])
    return keep, pauses


RULES = [("never pause", None), ("today: 2 in a day, rest of the day off", "day"),
         ("**Jan's: 2 in 2 h, off 4 h**", (2, 2, 4)), ("2 in 2 h, off 1 h", (2, 2, 1)), ("2 in 2 h, off 2 h", (2, 2, 2)),
         ("2 in 2 h, off 8 h", (2, 2, 8)), ("2 in 1 h, off 4 h", (2, 1, 4)), ("2 in 4 h, off 4 h", (2, 4, 4)),
         ("2 in 6 h, off 4 h", (2, 6, 4)), ("3 in 2 h, off 4 h", (3, 2, 4)), ("3 in 6 h, off 4 h", (3, 6, 4)),
         ("3 in 24 h, off 12 h", (3, 24, 12)), ("1 loss, off 1 h", (1, 1, 1)), ("1 loss, off 4 h", (1, 1, 4))]


def worst(bs):
    d = collections.defaultdict(float)
    for b in bs:
        d[b["known"] // 86400] += b["pnl"]
    return min(d.values())


def drop(bs):
    c = top = low = 0.0
    for b in sorted(bs, key=lambda b: b["known"]):
        c += b["pnl"]
        top = max(top, c)
        low = max(low, top - c)
    return low


def after_loss(bets):
    """How often a bid placed 0-2, 2-4, 4-8 h after a lost bid (or two within 2 h) loses, against all bids."""
    L = sorted(b["known"] for b in bets if not b["won"])
    two = [b for a, b in zip(L, L[1:]) if b - a <= 2 * H]
    rows = []
    for name, marks in (("one lost bid", L), ("two lost bids inside 2 h", two)):
        for a, z in ((0, 2), (2, 4), (0, 4), (4, 8)):
            g = []
            for b in bets:
                i = bisect.bisect_right(marks, b["t"] - a * H) - 1
                if i >= 0 and b["t"] - marks[i] < z * H:
                    g.append(b)
            n = sum(not b["won"] for b in g)
            rows.append((name, f"{a}-{z} h after", len(g), n, sum(b["pnl"] for b in g)))
    return rows


def holes(rows, twin):
    """(from, to, why, twin's bets placed in it) for each time a real bot was paused by its lost-bids rule."""
    out, start = [], None
    for r in rows:
        if r["k"] == "paused" and "lost bets" in r.get("why", "") and start is None:
            start = sec(r["t"])
        elif r["k"] == "running" and start:
            out.append((start, sec(r["t"]), [b for b in twin if start <= b["t"] < sec(r["t"])]))
            start = None
    return out


def twin(name):
    t = trackstore.load(os.path.join(ROOT, "state"))
    t = t.get("tracks", t)[name]["closed"]
    return [bet(sec(c["placed"]), sec(c["close"]), c["price"], c["exit"] > 0.5) for c in t
            if not (name.endswith("core") and rollover(c["series"], sec(c["close"])))]


def main(folder):
    logs = collections.defaultdict(list)
    for f in sorted(os.listdir(folder)):
        if f.endswith(".jsonl") and f.split("-")[0] in ("kalshi", "kfx"):
            logs[f.split("-")[0]] += [json.loads(x) for x in open(os.path.join(folder, f))]
    sets = collections.defaultdict(list)
    jobs = [("crypto history", s) for s in kc.SERIES] + [("fx history", s) for s in fxvol.CORE]
    with ProcessPoolExecutor(4) as ex:
        for name, b in ex.map(job, jobs):
            sets[name] += b
    sets["crypto real"] = [bet(sec(r["placed"]), sec(r["close"]), r["price"], r["pnl"] >= 0) for r in logs["kalshi"]
                           if r["k"] == "settled" and r.get("live") and r.get("filled", 1) > 0]
    fxtwin = twin("kc_maker_fxmetal_core")
    sets["fx paper"] = fxtwin
    order = ["crypto history", "crypto real", "fx history", "fx paper"]
    L = [f"### What each pause rule would have made (${USD:.0f} bids)", "",
         "Each cell: total P&L, lost bids, worst day, deepest fall from a top, number of pauses.", "",
         "| Rule | " + " | ".join(order) + " |", "|---|" + "---|" * len(order)]
    for name, rule in RULES:
        cells = []
        for s in order:
            k, p = simulate(sets[s], rule)
            cells.append(f"{usd(sum(b['pnl'] for b in k))}, {sum(not b['won'] for b in k)} lost, worst {usd(worst(k))}, "
                         f"fall ${drop(k):.0f}, {p} pauses")
        L.append(f"| {name} | " + " | ".join(cells) + " |")
    L += [""]
    for s in order:
        b = sets[s]
        L.append(f"- {s}: {dt.datetime.fromtimestamp(min(x['t'] for x in b), UTC):%d %b} to "
                 f"{dt.datetime.fromtimestamp(max(x['t'] for x in b), UTC):%d %b}, {len(b)} bought bids, {sum(not x['won'] for x in b)} lost")
    L += ["", "### Difference a day against today's rule (whole days re-drawn 4,000 times)", ""]
    random.seed(4)
    for s in order:
        base = collections.defaultdict(float)
        for b in simulate(sets[s], "day")[0]:
            base[b["t"] // 86400] += b["pnl"]
        days = sorted({b["t"] // 86400 for b in sets[s]})
        for name, rule in (("Jan's", (2, 2, 4)), ("never pause", None)):
            d = collections.defaultdict(float)
            for b in simulate(sets[s], rule)[0]:
                d[b["t"] // 86400] += b["pnl"]
            v = [d[x] - base[x] for x in days]
            q = sorted(sum(random.choices(v, k=len(v))) / len(v) for _ in range(4000))
            L.append(f"- {s}, {name}: {usd(sum(v) / len(v))} a day, luck range {usd(q[200])} to {usd(q[3800])}")
    L += ["", "### Do lost bids come in clusters?", "", "| Set | After | When | Bids | Lost | One in | P&L |", "|---|---|---|---|---|---|---|"]
    for s in order:
        b = sets[s]
        n = sum(not x["won"] for x in b)
        L.append(f"| {s} | any time | all | {len(b)} | {n} | {len(b) / max(1, n):.0f} | {usd(sum(x['pnl'] for x in b))} |")
        for name, w, k, lost, p in after_loss(b):
            L.append(f"| {s} | {name} | {w} | {k} | {lost} | {k / lost:.0f} | {usd(p)} |" if lost else
                     f"| {s} | {name} | {w} | {k} | 0 | - | {usd(p)} |")
    for bot_, tw, label in (("kalshi", twin("kc_maker_safe_usd"), "crypto bot, twin kc_maker_safe_usd (looks every 5 min, so fewer bids)"),
                            ("kfx", fxtwin, "fx bot, twin kc_maker_fxmetal_core")):
        L += ["", f"### What the paper twin did while the real bot was paused: {label}", "",
              "| Paused (UTC) | Hours | Twin's bids | Lost | P&L at $5 |", "|---|---|---|---|---|"]
        hs, tot = holes(logs[bot_], tw), [0, 0, 0, 0]
        for a, z, g in hs:
            v = [(z - a) / H, len(g), sum(not b["won"] for b in g), sum(b["pnl"] for b in g)]
            tot = [x + y for x, y in zip(tot, v)]
            f = lambda t: dt.datetime.fromtimestamp(t, UTC).strftime("%d %b %H:%M")
            L.append(f"| {f(a)} to {f(z)} | {v[0]:.1f} | {v[1]} | {v[2]} | {usd(v[3])} |")
        L.append(f"| **All** | {tot[0]:.1f} | {tot[1]} | {tot[2]} | **{usd(tot[3])}** |")
    print("\n".join(L))
    path = os.path.join(ROOT, "backtest", "losspause.md")
    head = open(path).read().split("<!-- tables -->")[0] if os.path.exists(path) else ""
    open(path, "w").write(head + "<!-- tables -->\n\n" + "\n".join(L) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
