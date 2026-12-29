#!/usr/bin/env python3
"""An fx bid that earns more AND loses less than today's? (29 Dec 2026, Jan: "Hitta någon strategi där vi helt enkelt
tjänar mer och förlorar mindre")

PAPER ONLY, reads history, no orders.

    python3 store.py pull bt_cache/nf/k15x
    python3 fxhold.py [log]        # under a minute, writes the tables of backtest/fxhold.md; log = add the exam line

Copies the real loop: a look every 15 seconds (three different starting moments, averaged), Kalshi's own number by the
second, the order book from the minute candle refreshed with every real trade since, $10 bids 1c in front, one bid a
round. A bid counts only for contracts really sold BELOW our price more than a second later (hard fills), so the
dollars are lower than in fxjump.py on purpose.

THE RULE (chosen on rounds up to 18 Dec, written down before later rounds were read), currency pairs only:
  - from 6 to 1.5 minutes left (today 5.5), best bid 85c or more (today 95c)
  - a usual move = the larger of the last hour's and the last 4 hours' (today: last hour)
  - cushion 2.3, but 2.6 when the best bid is 98c or more (today 2.3 always)
  - the cushion must also have passed 15 and 30 seconds earlier (today: one look is enough)
Gold and silver keep today's rule: there the new one earned less.
"""
import bisect
import collections
import datetime as dt
import math
import os
import random
import sys
from concurrent.futures import ProcessPoolExecutor

import k15x
import kcrypto as kc

UTC, USD, EPS, STARTS = dt.timezone.utc, 10.0, 1e-9, 3
ts = lambda m, d: dt.datetime(2026, m, d, tzinfo=UTC).timestamp()
usd = lambda x: f"-${-x:,.2f}" if x < 0 else f"+${x:,.2f}"
FX = ["KXEURUSD15M", "KXGBPUSD15M", "KXUSDJPY15M", "KXUSDCAD15M", "KXAUDUSD15M"]
METAL = ["KXGOLD15M", "KXSILVER15M"]
OTHER = ["KXBRENT15M", "KXWTI15M", "KXNATGAS15M", "KXCOPPER15M", "KXPLATINUM15M", "KXPALLADIUM15M"]
FRESH = {**{s: ts(12, 19) for s in FX}, **{s: ts(11, 28) for s in METAL}}     # rounds nobody had looked at on 29 Dec
CUTS = [("to 31 Oct", 0, ts(11, 1)), ("Nov", ts(11, 1), ts(12, 1)), ("1-18 Dec", ts(12, 1), ts(12, 19))]
# seconds left first / last, lowest bid, cushion, cushion at 98c+, 4-hour stretch too, seconds the cushion must have held
RULES = {"today's rule": (330, 90, 0.95, 2.3, 2.3, False, 0),
         "today + held 30 s": (330, 90, 0.95, 2.3, 2.3, False, 30),
         "new without the 30 s": (360, 90, 0.85, 2.3, 2.6, True, 0),
         "NEW RULE": (360, 90, 0.85, 2.3, 2.6, True, 30),
         "new, held 15 s": (360, 90, 0.85, 2.3, 2.6, True, 15),
         "new, held 60 s": (360, 90, 0.85, 2.3, 2.6, True, 60)}


def book(w, tt, t):
    """(side, bid, ask) at second t: the minute candle, moved by the real trades since that minute."""
    q = int(t - t % 60)
    row = w["c"].get(q)
    side = k15x.leader(row) if row else None
    if not side:
        return None
    bid, ask, _, _ = kc.side_view(row, side)
    i, sb, sa = bisect.bisect_right(tt, t) - 1, False, False
    while i >= 0 and tt[i] > q and not (sb and sa):
        _, yp, _, tk = w["tr"][i]
        px = yp if side == "yes" else 1 - yp
        if tk == ("n" if side == "yes" else "y"):
            if not sb:
                bid, sb = px, True
        elif not sa:
            ask, sa = px, True
        i -= 1
    if sb and not sa and ask <= bid:
        ask = bid + 0.01
    if bid >= ask and not sb:
        bid = ask - 0.01
    return side, round(min(bid, ask), 2), round(ask, 2)


def replay(s):
    ws, allm, out = k15x.load(s), {}, []
    for w in ws:
        allm.update({k: v for k, v in w["kv"].items() if k % 60 == 0 and v})
    r2 = {b + 60: math.log(allm[b + 60] / allm[b]) ** 2 for b in allm if b + 60 in allm}

    def move(t0, n):
        x = [r2[t0 - 60 * i] for i in range(n) if t0 - 60 * i in r2]
        return math.sqrt(sum(x) / len(x)) if len(x) >= n // 2 else None

    for w in ws:
        C, kv, tr = w["close"], w["kv"], w["tr"] or []
        tt, h1, h4 = [x[0] for x in tr], {}, {}
        for t0 in range(C - 420, C - 60, 60):
            h1[t0] = move(t0, 60)
            h4[t0] = max(h1[t0], move(t0, 240) or 0) if h1[t0] else None
        for start in range(STARTS):
            ph = random.Random(f"{w['t']}|{start}").random() * 15
            seen = {}
            for name, (first, last, low, bar, bar98, slow, hold) in RULES.items():
                for k in range(24):
                    t = C - 360 + ph + 15 * k
                    if t < C - first or t > C - last:
                        continue
                    if t not in seen:
                        seen[t] = book(w, tt, t)
                    if not seen[t] or not low - EPS <= seen[t][1] < 1 - EPS:
                        continue
                    side, bid, ask = seen[t]
                    v, need = (h4 if slow else h1)[int(t - t % 60)], bar98 if bid >= 0.98 - EPS else bar
                    if not v:
                        continue
                    ok = True
                    for h in range(0, hold + 1, 15):              # now, and at each look back in time
                        x = kv.get(int(t) - 1 - h) or kv.get(int(t) - 2 - h)
                        z = math.log(x / w["strike"]) * (1 if side == "yes" else -1) / (v * math.sqrt((C - t + h) / 60)) if x else -9
                        ok = ok and z >= need
                    if not ok:
                        continue
                    price = round(bid + 0.01, 2) if round(bid + 0.01, 2) < ask - EPS else bid
                    got = min(int(USD / price + EPS), int(k15x.tape_fill(tr, t + 1, side, price, False)))
                    if got:
                        won = w["res"] == side
                        out.append({"rule": name, "start": start, "tk": w["t"], "s": s, "close": C, "won": won, "price": price,
                                    "got": got, "pnl": got * (won - price), "left": C - t})
                    break
    return out


def cell(g):
    return f"{len(g) / STARTS:,.0f} / {sum(not r['won'] for r in g) / STARTS:.0f}, {usd(sum(r['pnl'] for r in g) / STARTS)}" if g else "-"


def daily(g):
    d = collections.defaultdict(float)
    for r in g:
        d[int((r["close"] - 1) // 86400)] += r["pnl"] / STARTS
    return d


def luck(x):
    random.seed(4)
    z = sorted(sum(random.choices(x, k=len(x))) / len(x) for _ in range(4000))
    return f"{usd(sum(x) / len(x))} a day, luck range {usd(z[200])} to {usd(z[3800])}"


def compare(rows, a="today's rule", b="NEW RULE"):
    da, db = daily([r for r in rows if r["rule"] == a]), daily([r for r in rows if r["rule"] == b])
    days = sorted(set(da) | set(db))
    return [f"- {b}: {luck([db.get(k, 0) for k in days])} ({len(days)} days), worst day {usd(min(db.values()))}",
            f"- {a}: {luck([da.get(k, 0) for k in days])}, worst day {usd(min(da.values()))}",
            f"- Difference: {luck([db.get(k, 0) - da.get(k, 0) for k in days])}"]


def main():
    with ProcessPoolExecutor(4) as ex:
        rows = [r for part in ex.map(replay, FX + METAL + OTHER) for r in part]
    old = [r for r in rows if r["close"] <= FRESH.get(r["s"], ts(12, 19))]
    new = [r for r in rows if r["s"] in FRESH and r["close"] > FRESH[r["s"]]]
    L = ["Each cell: bought bids / lost, P&L at $10 a bid.", "", "### Currency pairs, old rounds (where the rule was chosen)", "",
         "| Rule | " + " | ".join(c[0] for c in CUTS) + " | All |", "|" + "---|" * (len(CUTS) + 2)]
    fx = [r for r in old if r["s"] in FX]
    for n in RULES:
        g = [r for r in fx if r["rule"] == n]
        L.append(f"| {n} | " + " | ".join(cell([r for r in g if a < r["close"] <= b]) for _, a, b in CUTS) + f" | {cell(g)} |")
    L += [""] + compare(fx) + ["", "### Pair by pair, and on other rounds the rule was not chosen on (metals, oil, gas)", "",
                               "| | today's rule | today + held 30 s | NEW RULE |", "|---|---|---|---|"]
    for name, ss in [(k15x.NAMES[s], [s]) for s in FX] + [("Gold + silver", METAL), ("Oil", OTHER[:2]), ("Natural gas", OTHER[2:3]), ("Copper, platinum, palladium", OTHER[3:])]:
        L.append(f"| {name} | " + " | ".join(cell([r for r in old if r["s"] in ss and r["rule"] == n]) for n in ("today's rule", "today + held 30 s", "NEW RULE")) + " |")
    L += ["", "### Fresh rounds (currency pairs from 19 Dec, gold and silver from 28 Nov)", ""]
    if new:
        L += ["| Rule | Currency pairs | Gold + silver |", "|---|---|---|"]
        for n in RULES:
            g = [r for r in new if r["rule"] == n]
            L.append(f"| {n} | {cell([r for r in g if r['s'] in FX])} | {cell([r for r in g if r['s'] in METAL])} |")
        if any(r["s"] in FX for r in new):
            L += [""] + compare([r for r in new if r["s"] in FX])
    else:
        L.append("Not downloaded yet.")
    print("\n".join(L))
    import exam
    for name, g, tries, pre in (("old rounds", fx, 1150, False), ("fresh rounds", [r for r in new if r["s"] in FX], 1, True)):
        b = [{"cost": r["got"] * r["price"], "pay": float(r["got"] * r["won"]), "t": r["close"], "ev": r["close"]} for r in g if r["rule"] == "NEW RULE" and r["start"] == 0]
        if b:
            exam.score(b, f"fx pairs bid, cushion held 30 s + last 4 hours + 85c+ ({name})", tries=tries, prereg=pre, src="fxhold.py, backtest/fxhold.md",
                       note="Kalshi 15-minute rounds, 15-second looks, hard fills.", log="log" in sys.argv)
    path = os.path.join(k15x.OUT, "fxhold.md")
    head = open(path).read().split("<!-- tables -->")[0] if os.path.exists(path) else ""
    open(path, "w").write(head + "<!-- tables -->\n\n" + "\n".join(L) + "\n")


if __name__ == "__main__":
    main()
