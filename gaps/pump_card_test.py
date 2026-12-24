#!/usr/bin/env python3
"""Offline test of the paper card pump_wait: runs bot.py's own code (kpump_place + kpatient_settle) through every past night,
with the saved quotes and trade lists as a fake Kalshi. Should land near the replay in backtest/gaps/killg.md.
  python3 gaps/pump_card_test.py [minutes past the hour, default 3]    (needs bt_cache/gap_counts from release gap-store)"""
import collections, datetime as dt, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(H)]
import killg as K
import bot

OFF = int(sys.argv[1]) if len(sys.argv) > 1 else 3
clock = [None]
bot.now = lambda: clock[0]
_iso = bot.iso
bot.iso = lambda t=None: _iso(t or clock[0])
bot.log_event = bot.push = lambda *a, **k: None
bot.push_allowed = lambda n: False
bot.kpatient_maker_fee = lambda *a: 0.0
U = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc)
M = {m["tk"]: m for m in K.load()}


def trades(tk, t0, t1, max_pages=40):
    return [{"created_time": _iso(U(ts)), "taker_side": "yes" if side else "no", "yes_price_dollars": yp / 1000, "count": n}
            for ts, yp, n, side in M[tk]["tr"] if t0 <= ts <= t1 + 1], True


bot.kalshi_trades = trades
bot.kalshi_market = lambda tk: {"result": M[tk]["res"]}
nights = collections.defaultdict(list)
for m in M.values():
    nights[K.looks(m["close"], "clock")[0]].append(m)
n = "pump_wait"
tr = {"cash": 1e6, "peak_open_cost": 0, "skipped_no_cash": 0, "orders": {}, "done": [], "closed": [], "realized": 0.0, "last_check": {}}
import builtins
say, builtins.print = builtins.print, lambda *a, **k: None
for t0, ms in sorted(nights.items()):
    for h in range(4):                                   # the watch bot's runs: 3 looks, then one more to count the last hour
        for mm in (OFF, OFF + 5):
            t = t0 + h * 3600 + mm * 60
            clock[0] = U(t)
            by = collections.defaultdict(list)
            for m in ms:
                q = K.quote(m["c"], t)
                if q and m["open"] <= t < m["close"] and q[1] is not None and q[2] is not None:
                    by[m["s"]].append({"ticker": m["tk"], "event_ticker": m["ev"], "title": "", "close_time": _iso(U(m["close"])),
                                       "yes_bid_dollars": q[1], "yes_ask_dollars": q[2]})
            bot.kpatient_settle({n: tr}, [n])
            bot.kpump_place({n: tr}, [n], markets=by)
    clock[0] = U(t0 + 12 * 3600)
    bot.kpatient_settle({n: tr}, [n])
    assert not tr["orders"], tr["orders"]
builtins.print = say
g = collections.defaultdict(lambda: [0.0, 0.0, 0]); r = collections.Counter()
for c in tr["closed"]:
    x = g[c["close"][:10]]; x[0] += c["cost"]; x[1] += c["pnl"]; x[2] += 1; r[c["ticker"], c["close"][:10]] += c["cost"]
cost, pnl = sum(x[0] for x in g.values()), sum(x[1] for x in g.values())
lost = {c["ticker"] for c in tr["closed"] if c["pnl"] < 0}
late = [x for d, x in g.items() if d >= "2026-10-25"]
print(f"nights {len(g)}, rungs {len(r)}, lost {len(lost)}, put in ${cost:.0f}, P&L ${pnl:+.2f}, per $100 {100 * pnl / cost:+.2f}")
print(f"worst night ${min(x[1] for x in g.values()):+.2f}, most put in on a night ${max(x[0] for x in g.values()):.0f}, most on a rung ${max(r.values()):.2f}, "
      f"cash adds up: {abs(tr['cash'] - 1e6 - pnl) < 0.01}")
print(f"last 60 days: ${sum(x[1] for x in late) / 60:.2f} a day")
