#!/usr/bin/env python3
"""Would the real bots have done better on their bad days if they looked less often? (18 Dec 2026, Jan: "Check if
longer time between checks would have made these 2 past bad crypto and fx days better or worse: losses vs increased wins")

PAPER ONLY. Reads saved public data, never trades, no key.

Both real Kalshi bots look every 15 s and bid once a window, at the first look where the rule passes. This replays
that loop with a look every 15 s, 30 s, 1 min, 2 min and 5 min, each with 12 random starting moments (the bot's
looks do not sit on fixed seconds), and counts per day: windows bought, lost, money won, money lost.

  crypto (kalshi-live, rule kc_maker_safe_usd + 2.3 bar): kfirst.replay on the speed box's books by the second,
          Binance by the second and Kalshi's whole trade lists (python3 store.py pull bt_cache/nf/kfirst +
          python3 kfirst.py extract <speed-YYYYMMDD files>)
  fx      (kfx-live, rule kc_maker_fxmetal_core): Kalshi's own settle number by the second (last 16 min), the book
          from 1-minute candles (the last finished minute, so up to a minute old: rough), trade lists of the last
          6 minutes (python3 store.py pull bt_cache/nf/k15x). Pairs closing 21:00-22:30 UTC skipped from 16 Dec.

Bids $5. With "pause": like the real bots, no new bids for the rest of the UTC day after 2 lost bids.

    python3 slowlook.py [YYYY-MM-DD,...]      # tables to stdout; default: every day since 11 Dec in the data
"""
import collections
import datetime as dt
import math
import os
import random
import sys

import k15x
import kfirst

UTC = dt.timezone.utc
PERIODS = [15, 30, 60, 120, 300]
SEEDS = 12
USD = 5.0
FX = ["KXEURUSD15M", "KXGBPUSD15M", "KXUSDJPY15M", "KXUSDCAD15M", "KXAUDUSD15M", "KXGOLD15M", "KXSILVER15M"]
PAIRS = FX[:5]
EPS = 1e-9


def day_of(close):
    return dt.datetime.fromtimestamp(close, UTC).strftime("%Y-%m-%d")


def phase(tk, seed, period):
    return random.Random(f"{tk}|{seed}|{period}").random() * period


# ---------------------------------------------------------------- fx loop on one window

def fx_prep(w):
    import bisect
    c = sorted((t, r) for t, r in w["c"].items())
    w["_ct"] = [t for t, _ in c]
    w["_cr"] = [r for _, r in c]
    w["_kt"] = sorted(w["kv"])
    w["_bis"] = bisect
    return w


def fx_book(w, t):
    i = w["_bis"].bisect_right(w["_ct"], t) - 1
    if i < 0 or t - w["_ct"][i] > 120:
        return None
    row = w["_cr"][i]
    side = k15x.leader(row)
    if not side:
        return None
    import kcrypto as kc
    bid, ask, _, _ = kc.side_view(row, side)
    if bid is None or ask is None:
        return None
    return side, round(bid, 4), round(ask, 4)


def fx_z(w, t, side):
    """bot.kmaker_kz at second t: newest value at or before t, last hour's 1-minute moves, fix 1.0."""
    kt = w["_kt"]
    i = w["_bis"].bisect_right(kt, t) - 1
    if i < 0 or t - kt[i] > 30:
        return None
    last = kt[i]
    px = w["kv"][last]
    t0 = last - last % 60
    rets = []
    for k in range(60):
        a, b = w["kv"].get(t0 - 60 * (k + 1)), w["kv"].get(t0 - 60 * k)
        if a and b:
            rets.append(math.log(b / a))
    if len(rets) < 30 or not px or not w.get("strike"):
        return None
    sd = math.sqrt(sum(r * r for r in rets) / len(rets)) * px * math.sqrt(max((w["close"] - t) / 60, 0.5))
    if sd <= 0:
        return None
    z = (px - w["strike"]) / sd
    return z if side == "yes" else -z


def fx_rollover(w):
    if w["s"] not in PAIRS or w["close"] < dt.datetime(2026, 12, 16, 15, 40, tzinfo=UTC).timestamp():
        return False
    h = dt.datetime.fromtimestamp(w["close"], UTC)
    m = h.hour * 60 + h.minute
    return 21 * 60 <= m <= 22 * 60 + 30


def fx_replay(w, period, ph, max_left=330, min_left=90, lvl=0.95, zbar=2.3):
    if fx_rollover(w):
        return []
    t = w["close"] - max_left + ph
    while t <= w["close"] - min_left:
        b = fx_book(w, t)
        if b:
            side, bid, ask = b
            if lvl - EPS <= bid < 1 - EPS:
                p = round(bid + 0.01, 2)
                front = p < ask - EPS
                price = p if front else bid
                z = fx_z(w, t, side)
                if z is not None and z >= zbar:
                    shares = max(1, int(USD / price + EPS))
                    sold = k15x.tape_fill(w["tr"], t + 0.5, side, price, front)
                    got = min(shares, sold)
                    won = w["res"] == side
                    return [{"tk": w["t"], "close": w["close"], "side": side, "price": price, "filled": got,
                             "won": won, "pnl": got * ((1.0 if won else 0.0) - price), "left": w["close"] - t}]
        t += period
    return []


# ---------------------------------------------------------------- crypto loop (kfirst.replay, $5, rule as the real bot)

def crypto_replay(w, period, ph):
    out = []
    for b in kfirst.replay(w, period=period, phase=ph, usd=USD):
        b = dict(b, tk=w.tk, close=w.close)
        out.append(b)
    return out


# ---------------------------------------------------------------- scoring

def pause(bids):
    """No new bids after the 2nd lost bid of a UTC day (a loss is known when its window closes)."""
    out, lost_at = [], collections.defaultdict(list)
    for b in sorted(bids, key=lambda x: x["close"] - x["left"]):
        d = day_of(b["close"])
        t_bid = b["close"] - b["left"]
        if sum(1 for c in lost_at[d] if c <= t_bid) >= 2:
            continue
        out.append(b)
        if b["filled"] > 0 and not b["won"]:
            lost_at[d].append(b["close"])
    return out


def score(runs):
    """runs: list (seeds) of bid lists -> per day averages {day: [bought, lost, won $, lost $, net]}."""
    acc = collections.defaultdict(lambda: [0.0] * 5)
    for r in runs:
        for b in r:
            if b["filled"] <= 0:
                continue
            a = acc[day_of(b["close"])]
            a[0] += 1
            if b["won"]:
                a[2] += b["pnl"]
            else:
                a[1] += 1
                a[3] += b["pnl"]
            a[4] += b["pnl"]
    k = len(runs)
    return {d: [x / k for x in v] for d, v in acc.items()}


def table(name, W, fn, days, use_pause):
    print(f"\n### {name}{' (with the 2-loss day pause)' if use_pause else ''}\n")
    res = {}
    for P in PERIODS:
        runs = []
        for s in range(SEEDS):
            bids = [b for w in W for b in fn(w, P, phase(w["t"] if isinstance(w, dict) else w.tk, s, P))]
            runs.append(pause(bids) if use_pause else bids)
        res[P] = score(runs)
    hdr = "| Day | " + " | ".join(f"every {p} s" if p < 60 else f"every {p // 60} min" for p in PERIODS) + " |"
    print(hdr)
    print("|" + "---|" * (len(PERIODS) + 1))
    for d in days + ["all"]:
        cells = []
        for P in PERIODS:
            v = [sum(res[P].get(x, [0] * 5)[i] for x in days) for i in range(5)] if d == "all" else res[P].get(d, [0] * 5)
            cells.append(f"{v[0]:.0f} bought, {v[1]:.1f} lost: +${v[2]:.2f} / -${-v[3]:.2f} = **{v[4]:+.2f}**")
        print(f"| {d} | " + " | ".join(cells) + " |")
    return res


def main():
    want = sys.argv[1].split(",") if len(sys.argv) > 1 else None
    part = os.environ.get("SLOW_PART", "both")
    if part != "fx":
        crypto(want)
    if part != "crypto":
        fx(want)


def crypto(want):
    W = kfirst.load()
    W = [w for w in W if day_of(w.close) >= "2026-12-11" and (not want or day_of(w.close) in want)]
    cd = sorted({day_of(w.close) for w in W})
    print(f"crypto: {len(W)} windows, days {cd}")
    for p in (False, True):
        table("Crypto bot (kalshi-live rule)", W, crypto_replay, cd, p)


def fx(want):
    F = []
    for s in FX:
        F += [fx_prep(w) for w in k15x.load(s) if day_of(w["close"]) >= os.environ.get("SLOW_FROM", "2026-12-11")
              and (not want or day_of(w["close"]) in want) and w["kv"]]
    fd = sorted({day_of(w["close"]) for w in F})
    print(f"\nfx: {len(F)} windows, days {fd}")
    for p in (False, True):
        table("FX bot (kfx-live rule)", F, fx_replay, fd, p)


if __name__ == "__main__":
    main()
