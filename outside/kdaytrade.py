#!/usr/bin/env python3
"""Day-trading on price levels with Kraken price bets (perps), history test (21 Dec 2026, Jan: "Could this work
for a kraken bot too?" about a QQQ trader who trades bounces and breaks of yesterday's / pre-market / day highs
and lows, quick profit + a small runner).

Rules were written down first: backtest/kdaytrade_prereg.md (51 versions, picking years 2023-2024, check year
2025, locked 1 Jan - 6 Dec 2026). Report: backtest/kdaytrade.md.

Data: the Freqtrade 5-minute download of krakenbot.py dl (bt_cache/out_krakenbot/ftdata.tar, in the price store),
so this runs locally, no Kraken access needed:
    python3 store.py pull bt_cache/out_krakenbot
    pip install pandas pyarrow
    python3 outside/kdaytrade.py run          # all 51 versions, picking + check years, writes the pick
    python3 outside/kdaytrade.py lock         # the locked months, once, for the picked versions (+ exam)
    python3 outside/kdaytrade.py selftest     # checks the fill rules on made-up candles
Public prices only, no key, no orders.
"""
import calendar, datetime, json, os, sys, tarfile
import numpy as np

D = "bt_cache/out_krakenbot"
TMP = "/tmp/kdaytrade_ft"
COINS = ["BTC", "ETH", "SOL", "XRP", "DOGE"]
STAKE, BANK, COST = 400.0, 2000.0, 0.0008


def ts(s):
    return calendar.timegm(time_struct(s))


def time_struct(s):
    return datetime.datetime.strptime(s, "%Y%m%d").timetuple()


STRETCH = {"pick": (ts("20230101"), ts("20250101")), "check": (ts("20250101"), ts("20260101")),
           "lock": (ts("20260101"), ts("20261207"))}
OUT = "backtest/kdaytrade_out.json"


# ------------------------------------------------------------------ candles
def candles(coin, tf=5):
    import pandas as pd
    f = f"{TMP}/data/krakenfutures/futures/{coin}_USD_USD-5m-futures.feather"
    if not os.path.exists(f):
        os.makedirs(TMP, exist_ok=True)
        with tarfile.open(f"{D}/ftdata.tar") as t:
            t.extractall(TMP, members=[m for m in t.getmembers() if m.name.endswith("-5m-futures.feather")])
    d = pd.read_feather(f)
    t = (d.date.dt.tz_convert("UTC").dt.tz_localize(None).astype("datetime64[s]").astype("int64")).to_numpy()
    o, h, l, c, v = (d[k].to_numpy(float) for k in ("open", "high", "low", "close", "volume"))
    if tf == 15:
        g = t // 900
        _, first = np.unique(g, return_index=True)
        last = np.r_[first[1:], len(g)] - 1
        t, o, c = g[first] * 900, o[first], c[last]
        h = np.maximum.reduceat(h, first)
        l = np.minimum.reduceat(l, first)
        v = np.add.reduceat(v, first)
    return {"t": t, "o": o, "h": h, "l": l, "c": c, "v": v, "tf": tf * 60}


def atr(b, n=14, shift=0):
    r = b["h"] - b["l"]
    cs = np.r_[0, np.cumsum(r)]
    out = np.full(len(r), np.nan)
    i = np.arange(n + shift - 1, len(r))
    out[i] = (cs[i + 1 - shift] - cs[i + 1 - shift - n]) / n
    return out


def prev_max(x, k):
    """max of x[i-k:i] (the k candles before i)."""
    out = np.full(len(x), np.nan)
    w = np.lib.stride_tricks.sliding_window_view(x, k).max(axis=1)
    out[k:] = w[:-1]
    return out


def prev_min(x, k):
    return -prev_max(-x, k)


def ny_open_utc(day):
    """9:30 New York time on that UTC day, in UTC seconds; None on weekends."""
    from zoneinfo import ZoneInfo
    dt = datetime.datetime.fromtimestamp(day * 86400, datetime.timezone.utc)
    if dt.weekday() >= 5:
        return None
    loc = datetime.datetime(dt.year, dt.month, dt.day, 9, 30, tzinfo=ZoneInfo("America/New_York"))
    return int(loc.timestamp())


# ------------------------------------------------------------------ levels: (high-level array, low-level array)
def levels(b, kind):
    t, h, l = b["t"], b["h"], b["l"]
    n, step = len(t), b["tf"]
    day = t // 86400
    sod = t % 86400
    hi, lo = np.full(n, np.nan), np.full(n, np.nan)
    days, first = np.unique(day, return_index=True)
    last = np.r_[first[1:], n]
    if kind == "yday":
        for k in range(1, len(days)):
            if days[k] - days[k - 1] != 1 or last[k - 1] - first[k - 1] < 0.9 * 86400 / step:
                continue
            a, z = first[k - 1], last[k - 1]
            hi[first[k]:last[k]] = h[a:z].max()
            lo[first[k]:last[k]] = l[a:z].min()
    elif kind == "asia":
        for k in range(len(days)):
            a, z = first[k], last[k]
            m = sod[a:z] < 8 * 3600
            if m.sum() < 0.9 * 8 * 3600 / step:
                continue
            use = np.arange(a, z)[~m]
            hi[use] = h[a:z][m].max()
            lo[use] = l[a:z][m].min()
    elif kind == "usopen":
        for k in range(len(days)):
            op = ny_open_utc(int(days[k]))
            if op is None:
                continue
            a, z = first[k], last[k]
            rng = np.arange(a, z)[(t[a:z] >= op) & (t[a:z] < op + 1800)]
            if len(rng) < 1800 / step:
                continue
            use = np.arange(a, z)[(t[a:z] >= op + 1800) & (t[a:z] < op + 1800 + 6 * 3600)]
            hi[use] = h[rng].max()
            lo[use] = l[rng].min()
    elif kind == "today":
        k1h = 3600 // step
        for k in range(len(days)):
            a, z = first[k], last[k]
            rh = np.maximum.accumulate(h[a:z])
            rl = np.minimum.accumulate(l[a:z])
            for j in range(a + k1h + 1, z):
                if sod[j] < 2 * 3600:
                    continue
                hi[j] = rh[j - 1 - a]          # running high up to the candle before; first-touch rule makes it >= 1 h old
                lo[j] = rl[j - 1 - a]
    return hi, lo


# ------------------------------------------------------------------ fills
def run_exit(o, h, l, c, i, R, ex, n):
    """Long bet signalled at candle i's close (shorts pass negated prices). Returns (gross return, exit candle)."""
    if i + 1 >= n:
        return None
    E = o[i + 1]
    if not (R > 0) or E == 0:
        return None
    sR, tpR, frac, runR, N = ex["stop"], ex.get("tp"), ex.get("part", 1.0), ex.get("run"), ex["bars"]
    S = E - sR * R
    T = E + tpR * R if tpR else None
    end = min(i + N, n - 1) if N else ex["end_idx"]
    got, left, phase = 0.0, 1.0, 0
    for j in range(i + 1, end + 1):
        if phase == 0:
            if l[j] <= S:
                return got + left * (min(S, o[j]) - E) / abs(E), j
            if T is not None and h[j] > T:
                if frac >= 1.0:
                    return (T - E) / abs(E), j
                got, left, phase = frac * (T - E) / abs(E), 1.0 - frac, 1
                continue
        else:
            if l[j] <= E:
                return got + left * (min(E, o[j]) - E) / abs(E), j
            if h[j] > E + runR * R:
                return got + left * runR * R / abs(E), j
    return got + left * (c[end] - E) / abs(E), end


EXITS = {"scalp": {"stop": 1, "tp": 1, "bars": 12},
         "runner": {"stop": 1, "tp": 1, "part": 0.75, "run": 3, "bars": 48},
         "wide": {"stop": 1, "tp": 2, "bars": 48}}


def versions():
    v = []
    for tf in (5, 15):
        for lv in ("yday", "asia", "usopen", "today"):
            for st in ("break", "bounce"):
                for ex in EXITS:
                    v.append({"name": f"{lv}-{st}-{ex}-{tf}m", "kind": "level", "tf": tf, "level": lv, "setup": st, "exit": ex})
    v += [{"name": "lateday-follow-5m", "kind": "lateday", "tf": 5},
          {"name": "jump-fade-5m", "kind": "jump", "tf": 5, "dir": -1},
          {"name": "jump-follow-5m", "kind": "jump", "tf": 5, "dir": 1}]
    return v


def signals(b, ver, R):
    """[(i, dir, exit spec)] in time order."""
    t, o, h, l, c, v = b["t"], b["o"], b["h"], b["l"], b["c"], b["v"]
    n = len(t)
    out = []
    if ver["kind"] == "level":
        hi, lo = levels(b, ver["level"])
        k = 3600 // b["tf"]
        ph, pl = prev_max(h, k), prev_min(l, k)
        day = t // 86400
        ex = EXITS[ver["exit"]]
        up = (ph < hi) & (h > hi) & (v > 0)        # first touch from below, poked above
        dn = (pl > lo) & (l < lo) & (v > 0)
        used = set()
        for i in np.where(up | dn)[0]:
            for side, hit in ((1, up[i]), (-1, dn[i])):
                if not hit:
                    continue
                L = hi[i] if side == 1 else lo[i]
                closed_beyond = c[i] > L if side == 1 else c[i] < L
                key = (day[i], side)
                if key in used:
                    continue
                if ver["setup"] == "break" and closed_beyond:
                    out.append((i, side, ex)); used.add(key)
                elif ver["setup"] == "bounce" and not closed_beyond:
                    out.append((i, -side, ex)); used.add(key)
    elif ver["kind"] == "lateday":
        day, sod = t // 86400, t % 86400
        days, first = np.unique(day, return_index=True)
        last = np.r_[first[1:], n] - 1
        for k in range(len(days)):
            a, z = first[k], last[k]
            idx = np.where(sod[a:z + 1] == 22 * 3600 - b["tf"])[0]
            if len(idx) == 0 or sod[z] != 86400 - b["tf"]:
                continue
            i = a + idx[0]
            d = np.sign(c[i] - o[a])
            if d and v[i] > 0:
                out.append((i, int(d), {"stop": 1e9, "bars": 0, "end_idx": z}))
    elif ver["kind"] == "jump":
        Rp = atr(b, 14, shift=1)                    # usual size of the 14 candles BEFORE the jump
        mv = c - o
        for i in np.where((np.abs(mv) >= 3 * Rp) & (v > 0))[0]:
            out.append((i, int(np.sign(mv[i])) * ver["dir"], {"stop": 2, "bars": 6, "Rp": True}))
    return out


def run_version(ver, cache):
    bets = []
    for coin in COINS:
        b = cache[(coin, ver["tf"])]
        R = atr(b)
        Rp = atr(b, 14, shift=1)
        n = len(b["t"])
        neg = (-b["o"], -b["l"], -b["h"], -b["c"])
        busy = -1
        for i, d, ex in signals(b, ver, R):
            if i <= busy:
                continue
            r = Rp[i] if ex.get("Rp") else R[i]
            arr = (b["o"], b["h"], b["l"], b["c"]) if d == 1 else neg
            res = run_exit(*arr, i, r, ex, n)
            if res is None:
                continue
            g, j = res
            busy = j
            bets.append((int(b["t"][i]) + b["tf"], coin, d, round(float(g), 6), int(b["t"][j]) + b["tf"]))
    bets.sort()
    return bets


def stats(bets, a, z, cost=COST):
    s = [x for x in bets if a <= x[0] < z]
    if not s:
        return {"n": 0, "usd": 0.0, "per100": 0.0, "won": 0, "per_day": 0.0}
    net = np.array([x[3] - 2 * cost for x in s])
    return {"n": len(s), "usd": round(float(net.sum() * STAKE), 2), "per100": round(float(net.mean() * 100), 3),
            "won": int((net > 0).sum()), "per_day": round(float(net.sum() * STAKE) / ((z - a) / 86400), 2)}


def load_all():
    cache = {}
    for coin in COINS:
        cache[(coin, 5)] = candles(coin, 5)
        cache[(coin, 15)] = candles(coin, 15)
    return cache


def run():
    cache = load_all()
    res = {}
    for ver in versions():
        bets = run_version(ver, cache)
        row = {}
        for nm in ("pick", "check"):
            a, z = STRETCH[nm]
            row[nm] = stats(bets, a, z)
            row[nm + "_5c"] = stats(bets, a, z, 0.0005)
            row[nm + "_12c"] = stats(bets, a, z, 0.0012)
            row[nm + "_0c"] = stats(bets, a, z, 0.0)
        res[ver["name"]] = row
        p, k = row["pick"], row["check"]
        print(f"{ver['name']:28s} pick {p['n']:6d} {p['per100']:+7.3f}/$100 ${p['usd']:+9.0f} | "
              f"check {k['n']:5d} {k['per100']:+7.3f} ${k['usd']:+8.0f} | no-cost {row['pick_0c']['per100']:+.3f} {row['check_0c']['per100']:+.3f}",
              flush=True)
    ok = [n for n, r in res.items() if r["pick"]["n"] >= 300 and r["check"]["n"] >= 300
          and r["pick"]["usd"] > 0 and r["check"]["usd"] > 0]
    ok.sort(key=lambda n: -(res[n]["pick"]["per100"] * res[n]["pick"]["n"] + res[n]["check"]["per100"] * res[n]["check"]["n"])
            / (res[n]["pick"]["n"] + res[n]["check"]["n"]))
    picked = ok[:5]
    print("passed pick rule:", ok, "\npicked:", picked)
    json.dump({"res": res, "passed": ok, "picked": picked}, open(OUT, "w"), indent=1)


def lock():
    sys.path.insert(0, ".")
    import exam
    cache = load_all()
    out = json.load(open(OUT))
    a, z = STRETCH["lock"]
    lockres = {}
    for ver in versions():
        bets = run_version(ver, cache)
        s = [x for x in bets if a <= x[0] < z]
        st = {c: stats(bets, a, z, c / 1e4) for c in (0, 5, 8, 12)}
        months = {}
        for x in s:
            m = datetime.datetime.fromtimestamp(x[0], datetime.timezone.utc).strftime("%Y-%m")
            months[m] = round(months.get(m, 0) + (x[3] - 2 * COST) * STAKE, 2)
        lockres[ver["name"]] = {"stats": st, "months": months}
        picked = ver["name"] in out["picked"]
        card = None
        if picked or not out["picked"]:
            card = exam.score([{"cost": STAKE, "pay": STAKE * (1 + x[3] - 2 * COST), "t": x[0], "ev": f"{x[1]}@{x[0]}"} for x in s],
                              f"Kraken day trading: {ver['name']} (locked months 2026)", tries=51,
                              src="backtest/kdaytrade.md", status="dropped" if not picked else None,
                              log=picked, quiet=True)
            lockres[ver["name"]]["verdict"] = card["verdict"]
        print(f"{'PICKED ' if picked else '       '}{ver['name']:28s} lock {st[8]['n']:5d} {st[8]['per100']:+7.3f}/$100 "
              f"${st[8]['usd']:+8.0f}  no-cost {st[0]['per100']:+.3f}  {card['verdict'] if card else ''}", flush=True)
    out["lock"] = lockres
    json.dump(out, open(OUT, "w"), indent=1)


def selftest():
    o = np.array([100, 100, 100.5, 101, 99.0])
    h = np.array([100, 100.2, 101.2, 101.5, 99.5])
    l = np.array([100, 99.8, 100.4, 100.6, 98.0])
    c = np.array([100, 100, 101, 101, 99])
    g, j = run_exit(o, h, l, c, 0, 1.0, EXITS["scalp"], 5)       # E=100, stop 99, tp 101 -> bar 2 high 101.2 > 101
    assert j == 2 and abs(g - 0.01) < 1e-9, (g, j)
    g, j = run_exit(o, h, l, c, 0, 1.0, EXITS["runner"], 5)      # 3/4 at 101, rest stop at 100: bar 4 opens 99 -> 99
    assert j == 4 and abs(g - (0.75 * 0.01 + 0.25 * -0.01)) < 1e-9, (g, j)
    g, j = run_exit(-o, -l, -h, -c, 0, 1.0, EXITS["scalp"], 5)   # short: E=100, stop 101 (bar 2 high 101.2), tp 99
    assert j == 2 and abs(g - -0.01) < 1e-9, (g, j)
    hl = np.array([100.0, 100, 100, 102, 98])                    # same candle hits both -> stop counts
    g, j = run_exit(np.array([100.0] * 5), hl, np.array([100.0, 100, 100, 98, 98]), np.array([100.0] * 5), 0, 1.0,
                    EXITS["scalp"], 5)
    assert j == 3 and abs(g + 0.01) < 1e-9, (g, j)
    print("selftest ok")


if __name__ == "__main__":
    {"run": run, "lock": lock, "selftest": selftest}[sys.argv[1] if len(sys.argv) > 1 else "run"]()
