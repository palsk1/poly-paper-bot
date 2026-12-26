#!/usr/bin/env python3
"""Rebuild the live FX bot's lost bids by the second (14 Dec, Jan: "Check the losses and see if something is up").

PAPER ONLY. Reads public Kalshi data, never trades, no key.

    python3 fxlive.py <TICKER>:<side>:<placed unix s>[,...]     # probe nfx_fxlive_<...> (one arg per loss)

For each lost window: the market's result and settle value, Kalshi's own settle number every 15 s from 7 minutes
before the close (distance to the target and the cushion the bot's formula gives at that second), how long the
number had stood still before the bid (stale feed?), how jumpy the last hour was against the 3 hours before it
(quiet hour = cushion too big?), every trade at or under our price after the bid (when and how we were filled),
and how the other 6 fx / metals rounds with the same close moved in the same minutes (one big dollar move = news).
"""
import datetime as dt
import math
import sys

import bot
import k15x

SERIES = ["KXEURUSD15M", "KXGBPUSD15M", "KXUSDJPY15M", "KXUSDCAD15M", "KXAUDUSD15M", "KXGOLD15M", "KXSILVER15M"]
UTC = dt.timezone.utc


def ev_of(tk):
    return tk.rsplit("-", 1)[0]


def series_of(tk):
    return tk.split("-", 1)[0]


def hours_back(series, ev_suffix, close, n):
    """Kalshi's number for n earlier 15-minute events of the same series, merged {sec: v}."""
    out = {}
    for k in range(n):
        c = close - dt.timedelta(minutes=15 * k)
        et = c.astimezone(dt.timezone(dt.timedelta(hours=-5)))   # tickers carry New York time (EST in December)
        ev = f"{series}-{et.strftime('%y%b%d%H%M').upper()}"
        d = k15x.live_idx(ev) or {}
        for s, v in d.items():
            out[int(s)] = v
    return out


def sd_min(kv, t_end, minutes):
    mins = {k: v for k, v in kv.items() if k % 60 == 0 and t_end - 60 * minutes <= k <= t_end}
    ks = sorted(mins)
    rets = [math.log(mins[b] / mins[a]) for a, b in zip(ks, ks[1:]) if b - a == 60 and mins[a] and mins[b]]
    zero = sum(1 for r in rets if r == 0)
    if len(rets) < 10:
        return None, len(rets), zero
    return math.sqrt(sum(r * r for r in rets) / len(rets)), len(rets), zero


def one(arg):
    tk, side, placed = arg.split(":")
    placed = int(float(placed))
    m = (k15x.kget(f"/markets/{tk}") or {}).get("market") or {}
    close = bot.parse_iso(m.get("close_time"))
    strike = bot.fnum(m.get("floor_strike"), None)
    print(f"\n===== {tk}  our side {side.upper()}  result {m.get('result')}  settle value {m.get('expiration_value')}"
          f"  target {strike}")
    if not close:
        print("no close time")
        return
    ct = int(close.timestamp())
    kv = k15x.live_idx(ev_of(tk)) or {}
    kv = {int(k): v for k, v in kv.items()}
    print(f"close {close.isoformat()}  placed {dt.datetime.fromtimestamp(placed, UTC).isoformat()} "
          f"({(ct - placed) / 60:.2f} min left)  number points {len(kv)}")
    if not kv:
        return
    # how long the number stood still before our bid
    ks = sorted(k for k in kv if k <= placed)
    if ks:
        last = kv[ks[-1]]
        still = 0
        for k in reversed(ks):
            if kv[k] != last:
                break
            still = placed - k
        print(f"number at the bid {last} (newest point {placed - ks[-1]} s old), unchanged for {still} s before it")
    # path every 15 s
    w = {"strike": strike}
    mins = {k: v for k, v in kv.items() if k % 60 == 0}
    print("sec_to_close  number      dist_to_target  cushion(bot formula)")
    for t in range(ct - 420, ct + 1, 15):
        v = kv.get(t) or kv.get(t - 1) or kv.get(t + 1)
        if v is None:
            continue
        tm = t - t % 60
        z = k15x.zk(dict(w, kv=mins), tm, (ct - t) / 60, side) if tm in mins else None
        dist = (v - strike) * (1 if side == "yes" else -1)
        mark = "  <- bid" if abs(t - placed) < 8 else ""
        print(f"{ct - t:>5}  {v:<12} {dist:+.6f}  {'' if z is None else f'{z:+.2f}'}{mark}")
    # jumpiness: last hour vs the 3 hours before
    long = hours_back(series_of(tk), None, close, 16)
    long.update(kv)
    a, n1, z1 = sd_min(long, placed - placed % 60, 60)
    b, n2, z2 = sd_min(long, placed - placed % 60 - 3600, 180)
    print(f"1-min moves, last hour: {a and a * 1e4:.3f} bp ({n1} moves, {z1} flat) | 3 h before: "
          f"{b and b * 1e4:.3f} bp ({n2} moves, {z2} flat) | ratio {a / b if a and b else float('nan'):.2f}")
    if a and b:
        z_used = (last - strike) / (a * last * math.sqrt((ct - placed) / 60)) * (1 if side == 'yes' else -1)
        z_long = (last - strike) / (b * last * math.sqrt((ct - placed) / 60)) * (1 if side == 'yes' else -1)
        print(f"cushion with last-hour moves {z_used:+.2f}, with the 3 hours before {z_long:+.2f}")
    # path after the bid, biggest move against us
    after = [(k, v) for k, v in sorted(kv.items()) if placed <= k <= ct]
    if after:
        worst = min(after, key=lambda kv_: (kv_[1] - strike) * (1 if side == "yes" else -1))
        print(f"crossed the target first at {ct - next((k for k, v in after if (v - strike) * (1 if side == 'yes' else -1) <= 0), ct)} s "
              f"before the close; worst point {worst[1]} at {ct - worst[0]} s before")
    # fills
    tr = k15x.tape({"t": tk, "close": ct}) or []
    ours = "n" if side == "yes" else "y"   # sellers of our side = takers of the other side
    print(f"trades in the last 6 min: {len(tr)}; sales into our side after the bid:")
    for ts, yp, n, taker in tr:
        if ts >= placed and taker == ours:
            px = yp if side == "yes" else 1 - yp
            print(f"   {ct - ts:7.1f} s before close  {n:g} at {px * 100:.1f}c")
    # the other rounds with the same close
    print("other rounds with the same close (move from the bid to the close, in usual 1-min moves of the last hour):")
    et = close.astimezone(dt.timezone(dt.timedelta(hours=-5))).strftime('%y%b%d%H%M').upper()
    for s in SERIES:
        d = {int(k): v for k, v in (k15x.live_idx(f"{s}-{et}") or {}).items()}
        if not d:
            print(f"   {s}: no data")
            continue
        p0 = d.get(placed) or d.get(max([k for k in d if k <= placed], default=0))
        p1 = d.get(ct) or d[max(d)]
        sd, _, _ = sd_min(d, placed - placed % 60, 60)
        mv = math.log(p1 / p0) / sd if sd and p0 and p1 else float('nan')
        print(f"   {s:<13} {p0} -> {p1}  move {mv:+.1f} usual 1-min moves")


def main():
    for a in sys.argv[1:]:
        try:
            one(a)
        except Exception as e:
            print(f"{a}: failed {e!r}")


if __name__ == "__main__":
    main()
