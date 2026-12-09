#!/usr/bin/env python3
"""Which safety bar for the real Kalshi 15-minute crypto bid? (9 Dec 2026, Jan: "as soon as we go to 9 shares we
lose", then "try it with lower cushion and 10m windows and 90 cents lowest too", "calculate in won and pulled bids").

PAPER ONLY. Reads cached public history and never trades.

Replays the real bot's bid (one tick in front of the best bid on the leading side, held to the result) on every
Kalshi 15-minute crypto window of the minute history, looking at each minute end and bidding at the first one where
the leading side's bid is at the lowest price or more and the cushion (Binance moved onto Kalshi's price scale) is at
the bar or more (Binance's own cushion at least min(bar, 2.0)). Fills from later real trades at or under the bid.
Two windows: today's (5 to 1 minutes left, 95c+) and the early one (10 to 1 minutes left, 90c+). Bars 1.5-3.0.
"Real fill rate" keeps every losing bid (they always fill) and only as many winning bids as the real bot really
gets bought (71 in 100 bids, 22 Nov-9 Dec), the rest count as bids nobody sold into.

    python3 store.py pull bt_cache/kc bt_cache/kidx
    python3 kbar.py          # writes backtest/kbar.md
"""
import datetime as dt
import os
import random
from collections import defaultdict

import bot
import kcrypto as kc

UTC = dt.timezone.utc
EPS = 1e-9
STAKE = 10.0
REAL_FILL = 2738 / 3855          # real bot: bids that got bought / all bids, 22 Nov - 9 Dec 2026
BARS = (1.5, 2.0, 2.3, 2.5, 2.7, 3.0)
RULES = (("5 to 1 min left, 95c+ (today)", 0.95, 5), ("10 to 1 min left, 90c+", 0.90, 10))
NOV = dt.datetime(2026, 11, 1, tzinfo=UTC).timestamp()


def tick(p):
    return 0.001 if p >= 0.9 - EPS else 0.01


def replay(w, bar, minp, max_m):
    for M in range(max_m, 0, -1):
        t = w["close"] - 60 * M
        r = w["c"].get(t)
        if not r:
            continue
        side = kc.leader(r)
        if not side:
            continue
        bid, ask, _, _ = kc.side_view(r, side)
        if bid is None or ask is None or bid < minp - EPS:
            continue
        price = round(bid + tick(bid), 4)
        if price >= ask - EPS:
            continue
        zu, zb = kc.zscore_usd(w, t, M, side), kc.zscore(w, t, M, side)
        if zu is None or zb is None or zu < bar or zb < min(bar, 2.0):
            continue
        filled, tt = False, t + 60
        while tt <= w["close"]:
            rr = w["c"].get(tt)
            lo = kc.side_view(rr, side)[2] if rr else None
            if lo is not None and lo <= price + EPS:
                filled = True
                break
            tt += 60
        return {"t": t, "price": price, "filled": filled, "won": w["res"] == side}
    return None


def pnl(b):
    return (1 - b["price"]) / b["price"] * STAKE if b["won"] else -STAKE


def score(bs, days):
    f = [b for b in bs if b["filled"]]
    lost = [b for b in f if not b["won"]]
    won = [b for b in f if b["won"]]
    keep = max(0.0, REAL_FILL * len(bs) - len(lost)) / max(len(won), 1)
    adj = keep * sum(map(pnl, won)) + sum(map(pnl, lost))
    dd = defaultdict(float)
    for b in f:
        dd[b["t"] // 86400] += pnl(b)
    dl = [dd.get(d, 0.0) for d in days]
    rng = random.Random(7)
    outs = sorted(sum(rng.choice(dl) for _ in dl) / len(dl) for _ in range(2000))
    return {"bids": len(bs), "filled": len(f), "lost": len(lost), "raw": sum(dl) / len(dl), "adj": adj / len(dl),
            "worst": min(dl), "lo": outs[100], "hi": outs[1900]}


def m(x):
    return f"{'+' if x >= 0 else '-'}${abs(x):,.2f}"


def main():
    W = kc.load_windows()
    out = {}
    for name, minp, mx in RULES:
        for bar in BARS:
            out[(name, bar)] = [b for b in (replay(w, bar, minp, mx) for w in W) if b]
    ts = [b["t"] for v in out.values() for b in v]
    d0, d1 = min(ts) // 86400, max(ts) // 86400
    days = list(range(d0, d1 + 1))
    late = [d for d in days if d * 86400 >= NOV]
    months = sorted({dt.datetime.fromtimestamp(d * 86400, UTC).strftime("%Y-%m") for d in days})
    L = ["# Which safety bar for the real Kalshi bid? (9 Dec 2026, `kbar.py`)", "",
         "Jan: \"as soon as we go to 9 shares we lose\", then \"try it with lower cushion and 10m windows and 90 cents "
         "lowest too\". Research only, real bot unchanged.", "",
         f"History: {len(W):,} Kalshi 15-minute crypto windows, 7 coins, "
         f"{dt.datetime.fromtimestamp(d0 * 86400, UTC):%d %b} to {dt.datetime.fromtimestamp(d1 * 86400, UTC):%d %b %Y} "
         f"({len(days)} days), looks at each minute end, $10 bids. 'Real fill' counts every losing bid (they always get "
         f"bought) and only as many winning bids as the real bot really gets bought ({REAL_FILL * 100:.0f} in 100). "
         "Check against paper on 26 Nov-2 Dec: today's rule replayed +$20.39, paper twin kc_maker_safe_usd +$20.60; "
         "the 10-minute rule replayed +$35.28, paper kc_maker_safe_usd_10m +$25.74 (the replay is a bit kind there).", "",
         "| Rule | Bar | Bids | Bought | Lost | A day (all bought) | A day (real fill) | Nov-2 Dec a day (real fill) | Worst day | Luck range a day |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for (name, bar), bs in out.items():
        s, n = score(bs, days), score([b for b in bs if b["t"] >= NOV], late)
        L.append(f"| {name} | {bar} | {s['bids']:,} | {s['filled']:,} | {s['lost']} | {m(s['raw'])} | {m(s['adj'])} | "
                 f"{m(n['adj'])} | {m(s['worst'])} | {m(s['lo'])} to {m(s['hi'])} |")
    L += ["", "**A day by month (all bought, $10 bids)**", "", "| Rule | Bar | " + " | ".join(months) + " |",
          "|---|---|" + "---|" * len(months)]
    for (name, bar), bs in out.items():
        mm, dd = defaultdict(float), defaultdict(set)
        for b in bs:
            if b["filled"]:
                k = dt.datetime.fromtimestamp(b["t"], UTC).strftime("%Y-%m")
                mm[k] += pnl(b)
                dd[k].add(b["t"] // 86400)
        L.append(f"| {name} | {bar} | " + " | ".join(m(mm[k] / max(len(dd[k]), 1)) for k in months) + " |")
    p = os.path.join(bot.ROOT, "backtest", "kbar.md")
    head = ""
    if os.path.exists(p):
        txt = open(p).read()
        if "<!-- tables -->" in txt:
            head = txt.split("<!-- tables -->")[0] + "<!-- tables -->\n\n"
    open(p, "w").write(head + "\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
