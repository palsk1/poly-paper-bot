#!/usr/bin/env python3
"""Why did the real Kalshi crypto bid go flat after 7 Dec, and what would have helped? (23 Dec 2026, Jan's ask)

    python3 store.py pull bt_cache/kc bt_cache/khr/kc15
    python3 kjump.py [folder with kalshi-YYYYMM.jsonl.gz from poly-live-logs]     (~2 minutes)

Replays the real bot's rule once a minute (5 to 1 minutes left) on every Kalshi 15-minute crypto round since July
and compares it with a "jumpiest stretch" cushion: the same cushion, but the size of a usual move is the largest of
the last 10 minutes, the last hour (today's rule) and the last 4 hours, so a calm hour can't make a bid look safe.
`coins` part: the rule per coin on real trade lists (khourly.grow_rows), NEAR and Zcash included.
`live` (needs the internet, so run it as probe nfx_kjump_live): which part of a Kalshi account pays for each coin's
bids and its price steps, then kc_maker_jump's looks through the next round. Saves nothing, sends nothing.
Paper research only. Report: backtest/kjump.md (text above the <!-- tables --> line is kept).
"""
import collections
import datetime as dt
import gzip
import json
import math
import os
import random
import sys
from concurrent.futures import ProcessPoolExecutor

import kcrypto as kc

UTC = dt.timezone.utc
ts = lambda *a: dt.datetime(*a, tzinfo=UTC).timestamp()
PERIODS = (("11 Jul-19 Sep", 0, ts(2026, 9, 20)), ("20 Sep-22 Nov", ts(2026, 9, 20), ts(2026, 11, 23)),
           ("23 Nov-6 Dec", ts(2026, 11, 23), ts(2026, 12, 7)), ("7-23 Dec", ts(2026, 12, 7), 9e12))
USD = 6.0
STRETCH = {"10 min + 4 h": (10, 240), "4 h": (240,), "10 min": (10,)}


def usual(sp, t, n):
    """Size of a usual one-minute move over the n minutes before t (same formula as kcrypto.zscore)."""
    r = []
    for i in range(n):
        a, b = sp.get(str(t - 60 * (i + 1))), sp.get(str(t - 60 * i))
        if a and b:
            r.append(math.log(b / a))
    return math.sqrt(sum(x * x for x in r) / len(r)) if len(r) >= n / 2 else None


def looks(series):
    """One row per round and minute where a bid of 95c+ was possible."""
    out, windows = [], kc.load_windows([series])
    for m in (5, 4, 3, 2, 1):
        sigs = kc.signals(windows, m)
        by = {s["w"]["t"]: s for s in sigs}
        for r in kc.variant_trades(sigs, "improve", 0.95, None):
            s = by[r["tk"]]
            z, zu = kc.zscore(s["w"], s["t"], m, s["side"]), kc.zscore_usd(s["w"], s["t"], m, s["side"])
            if z is None or zu is None:
                continue
            v = {n: usual(s["w"]["spot"], s["t"], n) for n in (10, 60, 240)}
            out.append({"tk": r["tk"], "close": s["w"]["close"], "m": m, "price": r["price"], "fill": r["fills"][1],
                        "won": r["won"], "z": z, "zu": zu, "v": v})
    return out


def shrink(v, stretches):
    return v[60] / max([v[60]] + [v[n] for n in stretches if v[n]])


def today(r):
    return r["z"] >= 2 and r["zu"] >= 2.3


def jumpiest(bar, stretches):
    return lambda r: min(r["z"], r["zu"]) * shrink(r["v"], stretches) >= bar


def bids(rows, ok):
    """First look that passes in each round, bids that got filled only."""
    seen, out = set(), []
    for r in rows:
        if r["tk"] not in seen and ok(r):
            seen.add(r["tk"])
            if r["fill"]:
                out.append(r)
    return out


def gain(r):
    return ((1.0 if r["won"] else 0.0) - r["price"]) / r["price"] * USD


def span(rows, a, b):
    c = [r["close"] for r in rows if a < r["close"] <= b]
    return (max(c) - min(c)) / 86400


def rule_table(rows):
    L = [f"### The rule, once a minute, ${USD:.0f} bids (bought bids / lost, dollars a day)", "",
         "| Rule | " + " | ".join(p[0] for p in PERIODS) + " | All days | Biggest drop |", "|" + "---|" * (len(PERIODS) + 3)]
    rules = [("today's rule", today)] + [(f"jumpiest of the last hour, {n}: bar {b}", jumpiest(b, s))
                                         for n, s in STRETCH.items() for b in (1.6, 1.7, 1.8, 1.9, 2.0)]
    daily = {}
    for name, ok in rules:
        v, cum, top, drop, day = bids(rows, ok), 0.0, 0.0, 0.0, collections.defaultdict(float)
        for r in v:
            cum += gain(r)
            top = max(top, cum)
            drop = max(drop, top - cum)
            day[(r["close"] - 1) // 86400] += gain(r)
        cells = []
        for _, a, b in PERIODS:
            g = [r for r in v if a < r["close"] <= b]
            cells.append(f"{len(g)} / {sum(not r['won'] for r in g)}, {kc.money(sum(map(gain, g)) / span(rows, a, b))}")
        daily[name] = day
        L.append(f"| {name} | " + " | ".join(cells) + f" | {kc.money(cum)} | ${drop:.0f} |")
    base = daily["today's rule"]
    random.seed(4)
    L += ["", "Difference a day against today's rule (whole days re-drawn 4,000 times):", ""]
    for name in [n for n in daily if n.endswith(("bar 1.7", "bar 1.8"))]:
        d = [daily[name].get(k, 0) - base.get(k, 0) for k in sorted(set(base) | set(daily[name]))]
        s = sorted(sum(random.choices(d, k=len(d))) / len(d) for _ in range(4000))
        L.append(f"- {name}: {kc.money(sum(d) / len(d))}, luck range {kc.money(s[200])} to {kc.money(s[3800])}")
    import exam
    pick = bids(rows, jumpiest(1.8, (10,)))
    exam.score([{"cost": USD, "pay": USD + gain(r), "t": r["close"], "ev": r["close"]} for r in pick],
               "real Kalshi crypto rule with a jumpiest-stretch cushion (10 min or 1 h, bar 1.8)", tries=60, src="kjump.py",
               note="Found by looking (about 60 versions), candle fills once a minute, 7 coins.", log="log" in sys.argv)
    ks = sorted(base)
    runs = [(sum(base[k] for k in ks[i:i + 17]), ks[i]) for i in range(len(ks) - 16)]
    flat = [x for x in runs if x[0] <= 2]
    L += ["", f"17-day stretches of today's rule that made $2 or less: {len(flat)} of {len(runs)}, the first starting "
          f"{dt.datetime.fromtimestamp(min(x[1] for x in flat) * 86400, UTC).date() if flat else '-'}.", ""]
    L += ["### Today's rule by week", "", "| Week from | Bought bids | Lost | Average win per $1 bid | P&L |", "|---|---|---|---|---|"]
    wk = collections.defaultdict(list)
    for r in bids(rows, today):
        wk[(r["close"] - 1 - ts(2026, 7, 13)) // (7 * 86400)].append(r)
    for k in sorted(wk):
        w = [r for r in wk[k] if r["won"]]
        L.append(f"| {dt.datetime.fromtimestamp(ts(2026, 7, 13) + k * 7 * 86400, UTC).date()} | {len(wk[k])} | {len(wk[k]) - len(w)} | "
                 f"{100 * sum(map(gain, w)) / USD / max(1, len(w)):.2f}c | {kc.money(sum(map(gain, wk[k])))} |")
    return L


def real_table(folder):
    """The real bot's own bids: how many of its losses would the jumpiest-stretch cushion have skipped?"""
    S = {}
    for f in sorted(os.listdir(folder)):
        if f.startswith("kalshi-2") and f.endswith(".jsonl.gz"):
            for line in gzip.open(os.path.join(folder, f), "rt"):
                d = json.loads(line)
                if d.get("k") == "settled" and d.get("how") == "real" and d.get("filled") and d["close"] >= "2026-11-23T09":
                    S[d["key"]] = d
    spot = {s: kc.rjson(os.path.join(kc.CACHE, f"spot_{s}.json.gz"), {}) for s in kc.SERIES}
    g = collections.defaultdict(lambda: [0, 0, 0.0])
    for d in S.values():
        t = int(dt.datetime.fromisoformat(d["placed"].replace("Z", "+00:00")).timestamp()) // 60 * 60
        v = {n: usual(spot[d["series"]], t, n) for n in (10, 60, 240)}
        if not v[60]:
            continue
        per = "23 Nov-6 Dec" if d["close"] < "2026-12-07" else "7-23 Dec"
        usd = d["pnl"] / d["fill_cost"] * USD
        for name in ("all", *(f"{b}" for b in (1.6, 1.8, 2.0))):
            keep = name == "all" or min(d["spot_z"], d["spot_z_usd"]) * shrink(v, (10, 240)) >= float(name)
            q = g[(name, "kept" if keep else "skipped", per)]
            q[0] += 1
            q[1] += d["pnl"] < 0
            q[2] += usd
    L = ["", f"### The real bot's own bought bids, each counted as ${USD:.0f} (jumpiest of 10 min, 1 h, 4 h)", "",
         "Only shows what the bar would have skipped. It can't show the extra bids it would have made.", "",
         "| Bar | | 23 Nov-6 Dec: bids / lost, P&L | 7-23 Dec: bids / lost, P&L |", "|---|---|---|---|"]
    for name, what in [("all", "kept")] + [(b, w) for b in ("1.6", "1.8", "2.0") for w in ("kept", "skipped")]:
        L.append(f"| {'today' if name == 'all' else name} | {what} | " + " | ".join(
            f"{g[(name, what, p)][0]} / {g[(name, what, p)][1]}, {kc.money(g[(name, what, p)][2])}" for p in ("23 Nov-6 Dec", "7-23 Dec")) + " |")
    return L


def coin_table():
    """Per coin on real trade lists: 24 Sep-27 Nov (the kgrow15 days) and the days after, which nobody had seen."""
    import exam
    import khourly
    U = {}
    for f in (os.path.join(kc.OUT, "kgrow15_rows_1127.json.gz"), os.path.join(khourly.ALL15, "grow_rows.json.gz")):
        for r in kc.rjson(f, []):
            U[r["tk"]] = r
    rows = sorted(U.values(), key=lambda r: r["close"])
    cut = ts(2026, 11, 27, 14)
    P = (("24 Sep-27 Nov", 0, cut), ("27 Nov-6 Dec", cut, ts(2026, 12, 7)), ("7-23 Dec", ts(2026, 12, 7), 9e12))

    def pnl(r, S="4"):
        n = r["f"][S][0]
        return n * ((1.0 if r["won"] else 0.0) - r["price"]), n * r["price"]
    new = ("KXNEAR15M", "KXZEC15M")
    coins = sorted({r["s"] for r in rows}, key=lambda s: (s in new, s))
    groups = [(c, (c,)) for c in coins] + [("the bot's 7", [c for c in coins if c not in new]), ("NEAR + Zcash", new),
              ("all 9", coins), ("the 7 without Bitcoin", [c for c in coins if c not in new + ("KXBTC15M",)])]
    L = ["", f"### Today's rule per coin, real trade lists, scaled to ${USD:.0f} bids", "",
         "| Coins | " + " | ".join(f"{p[0]}: bought / lost, a day" for p in P) + " | Biggest drop |", "|---|---|---|---|---|"]
    for name, keep in groups:
        cells, cum, top, drop = [], 0.0, 0.0, 0.0
        for _, a, b in P:
            g = [pnl(r) + (r["won"],) for r in rows if r["s"] in keep and a < r["close"] <= b and r["f"]["4"][0] > 0]
            cells.append(f"{len(g)} / {sum(not w for *_, w in g)}, {kc.money(sum(x[0] for x in g) * USD / 4 / span(rows, a, b))}")
        for r in rows:
            if r["s"] in keep:
                cum += pnl(r)[0] * USD / 4
                top = max(top, cum)
                drop = max(drop, top - cum)
        L.append(f"| {name.replace('KX', '').replace('15M', '')} | " + " | ".join(cells) + f" | ${drop:.0f} |")
    for name, a, tries, pre in (("NEAR + Zcash, all days", 0, 4, False), ("NEAR + Zcash, only the days after the idea", cut, 1, True)):
        b = [{"cost": pnl(r, "25")[1], "pay": r["f"]["25"][0] if r["won"] else 0.0, "t": r["close"], "ev": r["close"]}
             for r in rows if r["s"] in new and r["close"] > a and r["f"]["25"][0] > 0]
        exam.score(b, f"real Kalshi rule on {name} (23 Dec re-check, $25 bids)", tries=tries, prereg=pre, src="kjump.py",
                   note="Kalshi's two 15-minute coins the real bot skips, real trade lists.", log="log" in sys.argv)
    return L


def live():
    import time
    import bot
    import kfxfast
    for s in list(kc.SERIES) + ["KXNEAR15M", "KXZEC15M"]:
        m = (bot.kmaker_open_markets(s) or [{}])[0]
        print(s, {k: v for k, v in m.items() if "exchange" in k or "price_level" in k or "price_ranges" in k or k in ("ticker", "status", "fee_type")})
    end, d = time.time() + 21 * 60, {}
    seen = bot.kmaker_jump_z

    def show(series, z, zu, minutes=10):
        j = seen(series, z, zu, minutes)
        print(f"  {bot.iso()} {series}: cushions {z and round(z, 2)} / {zu and round(zu, 2)}, with the jumpier stretch {j and round(j, 2)}")
        return j
    bot.kmaker_jump_z = show
    while time.time() < end and not (d.get("orders") and time.time() % 900 < 60):
        kfxfast.look(d, "kc_maker_jump")
        time.sleep(15)
    for tk, o in d.get("orders", {}).items():
        print("BID", tk, {k: o.get(k) for k in ("side", "price", "shares", "minutes_left", "spot_z", "spot_z_usd", "jump_z")})
    print(f"{d.get('looks', 0)} looks, {len(d.get('orders', {}))} bids")


def main():
    with ProcessPoolExecutor(3) as ex:
        rows = [r for part in ex.map(looks, list(kc.SERIES)) for r in part]
    rows.sort(key=lambda r: (r["close"], r["tk"], -r["m"]))
    L = rule_table(rows)
    folder = next((a for a in sys.argv[1:] if os.path.isdir(a)), None)
    if folder:
        L += real_table(folder)
    L += coin_table()
    print("\n".join(L))
    path = os.path.join(kc.OUT, "kjump.md")
    head = open(path).read().split("<!-- tables -->")[0] if os.path.exists(path) else ""
    open(path, "w").write(head + "<!-- tables -->\n\n" + "\n".join(L) + "\n")


if __name__ == "__main__":
    live() if sys.argv[1:2] == ["live"] else main()
