#!/usr/bin/env python3
"""Crypto bot ideas on Kraken's price bets (perps), history test (6 Dec 2026, Jan: "Run some tests").

Plan and rules written down first: backtest/kraken_plan.md, backtest/kraken_prereg.md.
Run on Actions with probe out_krakenbot_<mode> (Kraken answers there, not from Claude's workspace):

  fetch            everything below in one go
  raw              our own files: 1h candles + hourly holding fees (funding) of every Kraken linear perp since
                   2023 -> bt_cache/out_krakenbot/{inst,funding,candles_<n>}.json.gz
  bt_<pick|lock>_<i>_<n>[_names]  run the public chart-signal bots in Freqtrade on the picking months (to 31 May
                   2026) or the locked months (1 Jun-30 Nov 2026); shard i of n; for lock give the picked names
                   joined by "-" -> bt_cache/out_krakenbot/bt_<period>/<Strategy>.{zip,txt}
  dl               Freqtrade's own download (candles 5m/15m/1h/4h/1d, mark price, funding) for the fixed coin
                   list -> bt_cache/out_krakenbot/ftdata.tar
Public prices only, no key, no orders.
"""
import calendar, gzip, json, os, subprocess, sys, tarfile, time, urllib.error, urllib.request

D = "bt_cache/out_krakenbot"
UA = {"User-Agent": "Mozilla/5.0 (research; public data)"}
FT_VERSION = "2026.11"
# fixed before any result (backtest/kraken_prereg.md): big, long-listed coins
COINS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "ADA", "LINK", "LTC", "BCH", "DOT", "AVAX", "ATOM", "UNI", "AAVE",
         "XLM", "TRX", "NEAR", "APT", "ARB", "OP", "SUI", "FIL", "ETC"]
START = "20230101"


def get(url, tries=4, timeout=40):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (400, 403, 404, 451):
                return None
            time.sleep(2 + 4 * i)
        except Exception:
            time.sleep(2 + 4 * i)
    return None


def save(name, obj):
    os.makedirs(D, exist_ok=True)
    with gzip.open(f"{D}/{name}.json.gz", "wt") as f:
        json.dump(obj, f, separators=(",", ":"))


def load(name, default=None):
    p = f"{D}/{name}.json.gz"
    if not os.path.exists(p):
        return default
    with gzip.open(p, "rt") as f:
        return json.load(f)


def candles(sym, start_s, tf="1h", step=3600):
    out, t, now = {}, start_s, int(time.time())
    for _ in range(400):
        r = get(f"https://futures.kraken.com/api/charts/v1/trade/{sym}/{tf}?from={t}&to={now}")
        cs = (r or {}).get("candles") or []
        if not cs:
            break
        for x in cs:
            c = float(x["close"])
            out[int(x["time"]) // 1000] = [int(x["time"]) // 1000, float(x["open"]), float(x["high"]), float(x["low"]), c,
                                           round(float(x.get("volume") or 0) * c)]
        nt = int(cs[-1]["time"]) // 1000 + step
        if nt <= t or not r.get("more_candles"):
            break
        t = nt
        time.sleep(0.25)
    return [out[k] for k in sorted(out)]


def raw():
    r = get("https://futures.kraken.com/derivatives/api/v3/instruments") or {}
    inst = [i for i in r.get("instruments", []) if str(i.get("symbol", "")).startswith("PF_") and str(i.get("symbol")).endswith("USD")]
    keep = ("symbol", "tradeable", "tickSize", "contractSize", "maxPositionSize", "openingDate", "marginLevels",
            "fundingRateCoefficient", "category", "tags", "base", "quote", "pair", "contractValueTradePrecision")
    save("inst", [{k: i.get(k) for k in keep} for i in inst])
    syms = sorted(i["symbol"] for i in inst)
    print("linear perps", len(syms), syms[:8])
    start = calendar.timegm(time.strptime(START, "%Y%m%d"))
    fund = load("funding", {})
    for n, s in enumerate(syms):
        if s in fund:
            continue
        f = get(f"https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol={s}") or {}
        rows = []
        for x in f.get("rates", []):
            try:
                rows.append([calendar.timegm(time.strptime(x["timestamp"][:19], "%Y-%m-%dT%H:%M:%S")),
                             float(x.get("relativeFundingRate") or 0), float(x.get("fundingRate") or 0)])
            except Exception:
                pass
        fund[s] = rows
        if n % 40 == 0:
            print("funding", n, s, len(rows), rows[:1], rows[-1:], flush=True)
        time.sleep(0.15)
    save("funding", fund)
    done = set()
    parts = sorted(f for f in os.listdir(D) if f.startswith("candles_")) if os.path.isdir(D) else []
    for p in parts:
        done |= set(load(p[:-8], {}))
    todo = [s for s in syms if s not in done]
    print("candles: done", len(done), "todo", len(todo), flush=True)
    n0, t0 = len(parts), time.time()
    for i in range(0, len(todo), 40):
        if time.time() - t0 > 150 * 60:
            print("time is up, run again to go on")
            break
        chunk = {}
        for s in todo[i:i + 40]:
            chunk[s] = candles(s, start)
        save(f"candles_{n0 + i // 40:02d}", chunk)
        ex = todo[i]
        print("candles part", n0 + i // 40, {k: len(v) for k, v in list(chunk.items())[:3]},
              "first", chunk[ex][:1], "last", chunk[ex][-1:], flush=True)


def sh(cmd):
    print("$", cmd, flush=True)
    return subprocess.call(cmd, shell=True)


def ft_setup(ud="/tmp/ud"):
    if not os.path.exists("/tmp/ft/bin/freqtrade"):
        sh("python3 -m venv /tmp/ft && /tmp/ft/bin/pip install -q -U pip setuptools wheel && "
           f"/tmp/ft/bin/pip install -q freqtrade=={FT_VERSION}")
    os.makedirs(ud, exist_ok=True)
    cfg = {"trading_mode": "futures", "margin_mode": "isolated", "stake_currency": "USD", "dry_run": True,
           "exchange": {"name": "krakenfutures", "key": "", "secret": "",
                        "pair_whitelist": [f"{c}/USD:USD" for c in COINS], "pair_blacklist": []},
           "pairlists": [{"method": "StaticPairList"}], "dataformat_ohlcv": "feather"}
    json.dump(cfg, open(f"{ud}/dl.json", "w"))
    return ud


def dl():
    ud = ft_setup()
    sh(f"/tmp/ft/bin/freqtrade create-userdir --userdir {ud} > /dev/null")
    rc = sh(f"/tmp/ft/bin/freqtrade download-data -c {ud}/dl.json --userdir {ud} --timerange {START}- "
            f"-t 5m 15m 1h 4h 1d 2>&1 | grep -v 'Downloaded data for' | tail -150")
    sh(f"/tmp/ft/bin/freqtrade list-data -c {ud}/dl.json --userdir {ud} --show-timerange 2>&1 | tail -150")
    sh(f"du -sh {ud}/data; find {ud}/data -type f | head -30; find {ud}/data -type f | wc -l")
    os.makedirs(D, exist_ok=True)
    with tarfile.open(f"{D}/ftdata.tar", "w") as t:
        t.add(f"{ud}/data", arcname="data")
    print("tar", os.path.getsize(f"{D}/ftdata.tar") // 1_000_000, "MB", "rc", rc)


# ---------------------------------------------------------------- B. the three slow ideas (our own code)
DAY, COST = 86400, 0.0008
PICK_END = calendar.timegm(time.strptime("20260601", "%Y%m%d"))
LOCK_END = calendar.timegm(time.strptime("20261201", "%Y%m%d"))


def sym(c):
    return "PF_" + {"BTC": "XBT"}.get(c, c) + "USD"


def daily():
    """{sym: {day_start: [open at 00:00 UTC, dollars traded that day, holding fee summed over the day (long pays +)]}}"""
    out = {}
    fund = load("funding", {})
    for f in sorted(os.listdir(D)):
        if not f.startswith("candles_"):
            continue
        for s, rows in load(f[:-8], {}).items():
            d = {}
            for t, o, h, l, c, v in rows:
                day0 = t - t % DAY
                e = d.setdefault(day0, [None, 0.0, 0.0, 0])
                if t == day0:
                    e[0] = o
                e[1] += v
            for t, rel, _ in fund.get(s, []):
                e = d.get(t - t % DAY)
                if e and abs(rel) < 0.05:          # a few broken prints in the feed
                    e[2] += rel
                    e[3] += 1
            out[s] = {k: v for k, v in d.items() if v[0]}
    return out


def run_positions(dd, target, days):
    """target(day) -> {sym: dollars (+ up, - down)}. Returns [(day, pnl after costs and holding fee)]."""
    pos, res = {}, []
    for d in days:
        new = target(d, pos)
        pnl = 0.0
        for s in set(pos) | set(new):
            pnl -= COST * abs(new.get(s, 0.0) - pos.get(s, 0.0))
        for s, w in new.items():
            a, b = dd[s].get(d), dd[s].get(d + DAY)
            if a and b:
                pnl += w * (b[0] / a[0] - 1) - w * a[2]
        pos = new
        res.append((d, pnl))
    return res


def weeks(res, bank=2000.0):
    g = {}
    for d, p in res:
        w = (d // DAY + 3) // 7                     # weeks start on Monday
        g[w] = g.get(w, 0.0) + p
    return [{"cost": bank, "pay": bank + p, "t": (w * 7 - 3) * DAY, "ev": f"w{w}"} for w, p in sorted(g.items())]


def slow_versions(dd):
    coins = [sym(c) for c in COINS if sym(c) in dd]
    alld = sorted({d for s in coins for d in dd[s]})
    V = {}

    def trend(n, short):
        def f(d, pos):
            o = {}
            for s in coins:
                a, b = dd[s].get(d), dd[s].get(d - n * DAY)
                if a and b and dd[s].get(d + DAY):
                    up = a[0] > b[0]
                    if up or short:
                        o[s] = (1 if up else -1) * 2000.0 / len(COINS)
            return o
        return f
    for n in (10, 30, 60):
        V[f"trend {n}d up or down"] = trend(n, True)
        V[f"trend {n}d up or nothing"] = trend(n, False)

    def cross(n, sign):
        def f(d, pos):
            if (d // DAY + 3) % 7 != 0:             # only Mondays change the bets
                return {s: w for s, w in pos.items() if dd[s].get(d + DAY)}
            r = []
            for s in coins:
                a, b = dd[s].get(d), dd[s].get(d - n * DAY)
                if a and b and dd[s].get(d + DAY):
                    r.append((a[0] / b[0], s))
            r.sort()
            if len(r) < 12:
                return {}
            o = {s: -200.0 * sign for _, s in r[:5]}
            o.update({s: 200.0 * sign for _, s in r[-5:]})
            return o
        return f
    for n in (7, 30):
        V[f"strong vs weak {n}d follow"] = cross(n, 1)
        V[f"strong vs weak {n}d fade"] = cross(n, -1)

    def fundsig(sign):
        age = {}

        def f(d, pos):
            o = {}
            for s, w in pos.items():                 # hold 3 days
                if d - age.get(s, d) < 3 * DAY and dd[s].get(d + DAY):
                    o[s] = w
            for s in sorted(dd):
                if len(o) >= 10:
                    break
                if s in o or not dd[s].get(d) or not dd[s].get(d + DAY):
                    continue
                past = [dd[s][x] for x in range(d - 90 * DAY, d, DAY) if x in dd[s] and dd[s][x][3]]   # days with a real fee
                if len(past) < 60 or sum(x[1] for x in past[-30:]) / 30 < 1e6:
                    continue
                fs = sorted(x[2] for x in past[:-1])
                if past[-1][2] > 0 and past[-1][2] >= fs[int(len(fs) * 0.9)]:
                    o[s] = sign * 200.0
                    age[s] = d
            return o
        return f
    V["holding fee high, bet against the crowd"] = fundsig(-1)
    V["holding fee high, bet with the crowd"] = fundsig(1)
    return V, alld


def slow(period="pick"):
    """Prints one line per version for the picking months; with 'lock' also the locked months for the picked ones."""
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import exam
    dd = daily()
    V, alld = slow_versions(dd)
    alld = [d for d in alld if d < LOCK_END - DAY]
    print("coins", len([c for c in COINS if sym(c) in dd]), "of", len(COINS), "days", len(alld),
          time.strftime("%Y-%m-%d", time.gmtime(alld[0])), "to", time.strftime("%Y-%m-%d", time.gmtime(alld[-1])))
    # plain holding of the same coins, $2,000 spread evenly, for scale
    V["(for scale) just hold all the coins"] = lambda d, pos: {
        sym(c): 2000.0 / len(COINS) for c in COINS if sym(c) in dd and dd[sym(c)].get(d) and dd[sym(c)].get(d + DAY)}
    out = {}
    for name, f in V.items():
        res = run_positions(dd, f, alld)             # one pass over all days; the split is only in what we print
        pick = [(d, p) for d, p in res if d < PICK_END]
        lock = [(d, p) for d, p in res if d >= PICK_END]
        h = len(pick) // 2
        a, b = sum(p for _, p in pick[:h]), sum(p for _, p in pick[h:])
        wk = weeks(pick)
        ok = a + b > 0 and a > 0 and b > 0 and len(wk) >= min(100, len(weeks([(d, 0) for d in alld if d < PICK_END])))
        worst = min((x["pay"] - x["cost"] for x in wk), default=0)
        line = (f"{name:44s} picking months: ${a + b:+9.2f} (first half ${a:+.2f}, second ${b:+.2f}), "
                f"{len(wk)} weeks, per year ${(a + b) / max(1, len(pick)) * 365:+.0f} on $2,000, worst week ${worst:+.0f}"
                f"  -> {'PICKED' if ok else 'not picked'}")
        print(line, flush=True)
        out[name] = {"pick": a + b, "h1": a, "h2": b, "weeks": len(wk), "picked": bool(ok)}
        if period == "lock" and (ok or name.startswith("(for scale)")):
            lw = weeks(lock)
            tot = sum(x["pay"] - x["cost"] for x in lw)
            print(f"    LOCKED months: ${tot:+.2f} on $2,000 over {len(lw)} weeks, worst week ${min(x['pay'] - x['cost'] for x in lw):+.0f}")
            out[name]["lock"] = tot
            if ok:
                c = exam.score(lw, f"Kraken perps, {name}", tries=57, src="outside/krakenbot.py slow_lock",
                               note="locked Jun-Nov 2026, one bet = one week on $2,000", status="history test only")
                out[name]["verdict"] = c.get("verdict")
    save(f"slow_{period}", out)


FTS_COMMIT = "0e5ccccd543c2b1311b6efe829f419237cb5a26f"
STRATS = """Bandtastic Diamond Heracles HourBasedStrategy MultiMa PatternRecognition PowerTower Strategy001
Strategy002 Strategy003 Strategy004 Strategy005 Supertrend SwingHighToSky TrendRiderStrategy UniversalMACD hlhb
mabStra FAdxSmaStrategy FOttStrategy FReinforcedStrategy FSupertrendStrategy TrendFollowingStrategy
VolatilitySystem ADXMomentum ASDTSRockwellTrading AdxSmas AverageStrategy AwesomeMacd BbandRsi BinHV27 CMCWinner
ClucMay72018 CofiBitStrategy CombinedBinHAndCluc EMASkipPump MACDStrategy MACDStrategy_crossed MultiRSI Quickie
ReinforcedAverageStrategy ReinforcedQuickie Simple SmoothOperator TDSequentialStrategy""".split()
RANGES = {"pick": "-20260601", "lock": "20260601-20261201"}


def bt(period, i=0, n=1, names=""):
    """Freqtrade backtests, settings as in backtest/kraken_prereg.md. One strategy at a time per worker."""
    import concurrent.futures as cf
    ud = ft_setup()
    sh("/tmp/ft/bin/pip install -q technical ta scipy 2>&1 | tail -2")
    sh(f"/tmp/ft/bin/freqtrade create-userdir --userdir {ud} > /dev/null")
    if not os.path.isdir(f"{ud}/data/krakenfutures"):
        for k in range(4):                           # GitHub sometimes answers 502 on the store listing
            if os.path.exists(f"{D}/ftdata.tar"):
                break
            time.sleep(20 * (k + 1))
            sh(f"python3 store.py pull {D}")
        with tarfile.open(f"{D}/ftdata.tar") as t:
            t.extractall(ud)
    if not os.path.isdir("/tmp/fts"):
        sh(f"git clone -q https://github.com/freqtrade/freqtrade-strategies /tmp/fts && git -C /tmp/fts checkout -q {FTS_COMMIT}")
    sp = f"{ud}/pub"
    os.makedirs(sp, exist_ok=True)
    sh(f"cp /tmp/fts/user_data/strategies/*.py /tmp/fts/user_data/strategies/futures/*.py "
       f"/tmp/fts/user_data/strategies/berlinguyinca/*.py {sp}/")
    cfg = json.load(open(f"{ud}/dl.json"))
    cfg.update(stake_amount=400, dry_run_wallet=2000, max_open_trades=5, tradable_balance_ratio=1.0,
               futures_funding_rate=0,      # Kraken gives holding fees for the last 12 months only
              
               entry_pricing={"price_side": "other"}, exit_pricing={"price_side": "other"})
    json.dump(cfg, open(f"{ud}/bt.json", "w"))
    out = f"{D}/bt_{period}"
    os.makedirs(out, exist_ok=True)
    todo = [s for s in (names.split("-") if names else STRATS) if s in STRATS]
    todo = [s for k, s in enumerate(todo) if k % int(n) == int(i) and (names or not os.path.exists(f"{out}/{s}.txt"))]
    print("to run", len(todo), todo, flush=True)
    t0 = time.time()

    def one(s):
        if time.time() - t0 > 200 * 60:
            return s, "skipped: out of time"
        rd = f"{ud}/res_{s}"
        cmd = (f"/tmp/ft/bin/freqtrade backtesting -c {ud}/bt.json --userdir {ud} --strategy-path {sp} --strategy {s} "
               f"--timerange {RANGES[period]} --fee 0.0008 --export trades --backtest-directory {rd} --cache none --breakdown month")
        try:
            r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=75 * 60)
            txt = r.stdout[-60000:] + "\n--- stderr tail ---\n" + r.stderr[-6000:]
        except subprocess.TimeoutExpired:
            txt = "TIMEOUT after 75 min"
        open(f"{out}/{s}.txt", "w").write(txt)
        import glob                                   # this Freqtrade version writes <dir>-<time>.zip beside the folder
        zs = sorted(glob.glob(f"{rd}*.zip") + glob.glob(f"{rd}/*.zip") + glob.glob(f"{rd}/**/*.zip", recursive=True))
        if zs:
            os.replace(zs[-1], f"{out}/{s}.zip")
        line = [x for x in txt.splitlines() if "TOTAL" in x][:1]
        return s, (line[0][:220] if line else "NO RESULT: " + txt.strip().splitlines()[-1][:300] if txt.strip() else "empty")

    with cf.ThreadPoolExecutor(1) as ex:   # 3 at once ran the runner out of memory
        for s, msg in ex.map(one, todo):
            print(f"{s}: {msg}  [{(time.time() - t0) / 60:.0f} min]", flush=True)


def bt_load(period, name):
    """Closed trades of one Freqtrade run: [(close time, profit $, stake $, pair, leverage, is short)]"""
    import zipfile
    p = f"{D}/bt_{period}/{name}.zip"
    if not os.path.exists(p):
        return None
    z = zipfile.ZipFile(p)
    n = [x for x in z.namelist() if x.endswith(".json") and "_config" not in x and "meta" not in x][0]
    st = json.loads(z.read(n))["strategy"][name]
    return [(t["close_timestamp"] // 1000, t["profit_abs"], t["stake_amount"], t["pair"], t.get("leverage") or 1.0,
             bool(t.get("is_short"))) for t in st["trades"] if not t.get("is_open")]


def ta(period="pick"):
    """The pick rule for the chart-signal bots (backtest/kraken_prereg.md), or with 'lock' the exam on the locked months."""
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import re
    out = {}
    t0 = calendar.timegm(time.strptime(START, "%Y%m%d"))
    mid = (t0 + PICK_END) // 2
    for name in STRATS:
        txt = f"{D}/bt_pick/{name}.txt"
        tot = None
        if os.path.exists(txt):
            m = re.search(r"TOTAL[^0-9-]+(\d+)[^0-9-]+(-?[\d.]+)[^0-9-]+(-?[\d.]+)", open(txt).read())
            tot = (int(m.group(1)), float(m.group(3))) if m else None
        tr = bt_load("pick", name)
        row = {"ran": tot is not None, "n": tot[0] if tot else 0, "pick": tot[1] if tot else None}
        if tr:
            a = sum(x[1] for x in tr if x[0] < mid)
            b = sum(x[1] for x in tr if x[0] >= mid)
            row.update(h1=a, h2=b, lev=max(x[4] for x in tr), short=sum(1 for x in tr if x[5]),
                       picked=a + b > 0 and a > 0 and b > 0 and len(tr) >= 100)
        out[name] = row
    for name, r in sorted(out.items(), key=lambda kv: -(kv[1]["pick"] if kv[1]["pick"] is not None else -1e9)):
        if not r["ran"]:
            print(f"{name:28s} did not run")
        elif "h1" in r:
            print(f"{name:28s} {r['n']:6d} bets  ${r['pick']:+9.2f}  first half ${r['h1']:+9.2f}  second ${r['h2']:+9.2f}  "
                  f"bets down {r['short']}, most borrowing {r['lev']:.0f}x  -> {'PICKED' if r['picked'] else 'not picked'}")
        else:
            print(f"{name:28s} {r['n']:6d} bets  ${r['pick']:+9.2f}  -> not picked (lost money)")
    if period == "lock":
        import exam
        for name, r in out.items():
            if not r.get("picked"):
                continue
            tr = bt_load("lock", name)
            if tr is None:
                print(name, "no locked-months run yet")
                continue
            bets = [{"cost": x[2], "pay": x[2] + x[1], "t": x[0], "ev": f"{x[3]}@{x[0] // 3600}"} for x in tr]
            tot = sum(x[1] for x in tr)
            print(f"\n== {name}: LOCKED months {len(tr)} bets, ${tot:+.2f} on the $2,000 bank")
            c = exam.score(bets, f"Kraken perps, Freqtrade {name}", tries=57, src="outside/krakenbot.py ta_lock",
                           note="locked Jun-Nov 2026, public strategy as published, 8c per $100 each way",
                           status="history test only")
            r["lock"], r["lock_n"], r["verdict"] = tot, len(tr), c.get("verdict")
    save(f"ta_{period}", out)

# ---------------------------------------------------------------- own chart bots (6 Dec, Jan: "create your own")
OWN_PICKED = ["quiet week then a break, hold 3 days"]   # written down in kraken_prereg.md before the locked months
OWN_MIN_USD = 20000                # dollars traded in the signal hour, at least
OWN_CHECK = calendar.timegm(time.strptime("20250101", "%Y%m%d"))   # design months before, check months after


def hourly(end):
    """Hourly open / high / low / close tables for the 23 coins, cut at `end` (so design code never sees later hours)."""
    import numpy as np
    import pandas as pd
    t0 = calendar.timegm(time.strptime(START, "%Y%m%d"))
    cols = {}
    for f in sorted(os.listdir(D)):
        if f.startswith("candles_"):
            for s, rows in load(f[:-8], {}).items():
                if s in [sym(c) for c in COINS]:
                    cols[s] = {r[0]: r[1:6] for r in rows if t0 <= r[0] < end}
    idx = list(range(t0, end, 3600))
    out = {}
    for k, name in enumerate(("o", "h", "l", "c", "v")):
        out[name] = pd.DataFrame({s: [cols[s].get(t, (np.nan,) * 5)[k] for t in idx] for s in sorted(cols)}, index=idx)
    out["c"] = out["c"].ffill(limit=6)
    return out


def own_versions(P):
    """{name: (enter, exit, strength, max hold hours, trailing stop)}; enter is +1 up / -1 down / 0, decided at the hour's close."""
    import numpy as np
    c, h, l = P["c"], P["h"], P["l"]
    btc = c[sym("BTC")]
    mood = (btc > btc.rolling(1200).mean()).astype(float) * 2 - 1          # +1 Bitcoin above its 50-day average
    mood[btc.rolling(1200).mean().isna()] = 0
    M = np.repeat(mood.values[:, None], c.shape[1], 1)
    up30 = (c > c.rolling(720).mean()).values
    dn30 = (c < c.rolling(720).mean()).values
    mom30 = (c / c.shift(720) - 1).fillna(0).values
    V = {}
    Z = np.zeros(c.shape)
    for n in (480, 1320):                                                  # F1 breakout with the mood
        hi, lo = h.shift(1).rolling(n).max(), l.shift(1).rolling(n).min()
        xh, xl = h.shift(1).rolling(n // 2).max(), l.shift(1).rolling(n // 2).min()
        el, es = ((c > hi).values & (M > 0)), ((c < lo).values & (M < 0))
        ex = np.where((c < xl).values, 1, 0) + np.where((c > xh).values, -1, 0)   # 1 closes ups, -1 closes downs
        for both in (0, 1):
            V[f"breakout {n // 24}d, {'up and down' if both else 'up only'}"] = (
                el * 1.0 - es * 1.0 * both, ex, np.abs(mom30), 0, 0)
    for zt in (2.0, 2.5):                                                  # F2 dip in an uptrend
        m, sd = c.rolling(48).mean(), c.rolling(48).std()
        z = ((c - m) / sd).values
        el, es = (z < -zt) & up30 & (M > 0), (z > zt) & dn30 & (M < 0)
        ex = np.where((c > m).values, 1, 0) + np.where((c < m).values, -1, 0)
        for both in (0, 1):
            V[f"dip in a trend {zt}, {'up and down' if both else 'up only'}"] = (
                el * 1.0 - es * 1.0 * both, ex, np.abs(np.nan_to_num(z)), 72, 0)
    week = np.array([(t // 3600) % 168 == 96 for t in c.index])            # Monday 00:00 UTC
    for n in (168, 720):                                                   # F3 strongest coins, only with the mood
        r = (c / c.shift(n) - 1)
        rk = r.rank(axis=1, ascending=False).values
        rkl = r.rank(axis=1, ascending=True).values
        el, es = (rk <= 5) & (M > 0) & week[:, None], (rkl <= 5) & (M < 0) & week[:, None]
        ex = np.repeat(np.roll(week, 167)[:, None], c.shape[1], 1) * 2      # 2 = close everything (Sunday 23:00)
        for both in (0, 1):
            V[f"strongest coins {n // 24}d with the mood, {'up and down' if both else 'up only'}"] = (
                el * 1.0 - es * 1.0 * both, ex, np.abs(r.fillna(0).values), 0, 0)
    m5, m10 = c.rolling(120).mean(), c.rolling(240).mean()                  # F4 pullback, then back up
    was_under = (c < m5).rolling(48).max().shift(1).fillna(0).values > 0
    was_over = (c > m5).rolling(48).max().shift(1).fillna(0).values > 0
    el = (c > m5).values & was_under & up30 & (M > 0) & (c.shift(1) <= m5.shift(1)).values
    es = (c < m5).values & was_over & dn30 & (M < 0) & (c.shift(1) >= m5.shift(1)).values
    ex = np.where((c < m10).values, 1, 0) + np.where((c > m10).values, -1, 0)
    for both in (0, 1):
        V[f"pullback then back, {'up and down' if both else 'up only'}"] = (el * 1.0 - es * 1.0 * both, ex, np.abs(mom30), 0, 0.10)
    big = np.array([s in [sym(x) for x in ("BTC", "ETH", "SOL", "XRP", "DOGE")] for s in c.columns])   # F5 mood only
    ex = Z + 3                                                             # 3 = close when the signal is no longer there
    for both in (0, 1):
        e = np.where(M > 0, 1.0, -1.0 * both) * big[None, :] * (M != 0)
        V[f"mood only, 5 biggest coins, {'up and down' if both else 'up only'}"] = (e, ex, Z + 1, 0, 0)
    # ---- second batch: rules that don't lean on coins going up
    r1 = (c / c.shift(1) - 1)
    sd = r1.rolling(720).std()
    shock = (r1 / sd).values                                                # this hour's move against its usual size
    shock = np.nan_to_num(shock)
    for thr in (3.0, 4.0):                                                  # G2 fade a sudden move
        for hold in (6, 24):
            for both in (0, 1):
                e = (shock < -thr) * 1.0 - (shock > thr) * 1.0 * both
                V[f"fade a sudden move {thr:.0f}x, hold {hold}h, {'both ways' if both else 'drops only'}"] = (
                    e, Z, np.abs(shock), hold, 0)
    bs = np.nan_to_num((r1[sym("BTC")] / sd[sym("BTC")]).values)             # G4 Bitcoin moves first, the others follow
    lag = np.abs(r1.values) < 0.5 * np.abs(r1[sym("BTC")].values)[:, None]
    notbtc = np.array([s != sym("BTC") for s in c.columns])
    for hold in (4, 12):
        e = np.sign(bs)[:, None] * (np.abs(bs)[:, None] > 3) * lag * notbtc[None, :]
        V[f"follow Bitcoin's jump, hold {hold}h"] = (np.nan_to_num(e), Z, -np.abs(np.nan_to_num(r1.values)), hold, 0)
    rng = (h.rolling(168).max() / l.rolling(168).min() - 1)                  # G5 quiet week, then a break
    quiet = (rng <= rng.rolling(1440).quantile(0.1)).shift(1).fillna(False).values
    hi1, lo1 = h.shift(1).rolling(168).max(), l.shift(1).rolling(168).min()
    e = ((c > hi1).values & quiet) * 1.0 - ((c < lo1).values & quiet) * 1.0
    m3 = c.rolling(72).mean()
    ex5 = np.where((c < m3).values, 1, 0) + np.where((c > m3).values, -1, 0)
    V["quiet week then a break, out at the 3-day average"] = (e, ex5, 1 / (rng.fillna(9).values + 1e-9), 0, 0)
    V["quiet week then a break, hold 3 days"] = (e, Z, 1 / (rng.fillna(9).values + 1e-9), 72, 0)
    ratio = c.div(c[sym("BTC")], axis=0)                                     # G1 coin cheap or dear against Bitcoin
    zr = np.nan_to_num(((ratio - ratio.rolling(168).mean()) / ratio.rolling(168).std()).values) * notbtc[None, :]
    mr = ratio.rolling(168).mean()
    exr = np.where((ratio > mr).values, 1, 0) + np.where((ratio < mr).values, -1, 0)
    for thr in (2.5, 3.0):
        V[f"coin against Bitcoin {thr}, back to usual"] = ((zr < -thr) * 1.0 - (zr > thr) * 1.0, exr, np.abs(zr), 168, 0)
    return V


def own_run(P, spec, stake=400.0, slots=5):
    """Signals at an hour's close, orders at the next hour's open, 8c per $100 each way. Returns closed bets."""
    import numpy as np
    ent, ex, strength, maxh, trail = spec
    o, c, h, l = (P[k].values for k in "ochl")
    T, N = c.shape
    v = P["v"].fillna(0).values      # no entry on a quiet hour: a price nobody traded at is not a price we could get
    idx = P["c"].index
    pos, bets = {}, []                                # coin -> [dir, entry price, entry hour, best price]
    for t in range(T - 1):
        nxt = o[t + 1]
        for j in list(pos):
            d, ep, et, best = pos[j]
            px = c[t, j] if c[t, j] == c[t, j] else best
            best = max(best, px) if d > 0 else min(best, px)
            pos[j][3] = best
            out = ex[t, j] == 2 or ex[t, j] == d or (ex[t, j] == 3 and ent[t, j] != d) or (maxh and t - et >= maxh) \
                or (trail and ((d > 0 and px < best * (1 - trail)) or (d < 0 and px > best * (1 + trail)))) \
                or (ent[t, j] == -d)
            if out and nxt[j] == nxt[j]:
                bets.append((idx[t + 1], stake * d * (nxt[j] / ep - 1) - 2 * COST * stake, P["c"].columns[j], d, t + 1 - et))
                del pos[j]
        if len(pos) < slots:
            cand = [j for j in np.nonzero(ent[t])[0] if j not in pos and nxt[j] == nxt[j] and v[t, j] >= OWN_MIN_USD and ex[t, j] not in (2, ent[t, j])]
            cand.sort(key=lambda j: -strength[t, j])
            for j in cand[:slots - len(pos)]:
                pos[j] = [ent[t, j], nxt[j], t + 1, nxt[j]]
    return bets


def own(period="pick"):
    """My own chart bots. 'pick': design + check months only (data cut at 1 Jun 2026). 'lock': the picked ones, locked months."""
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    P = hourly(PICK_END if period == "pick" else LOCK_END)
    V = own_versions(P)
    res = {}
    for name, spec in V.items():
        bets = own_run(P, spec)
        a = [b for b in bets if b[0] < OWN_CHECK]
        b2 = [b for b in bets if OWN_CHECK <= b[0] < PICK_END]
        lk = [b for b in bets if b[0] >= PICK_END]
        sa, sb = sum(x[1] for x in a), sum(x[1] for x in b2)
        ok = sa > 0 and sb > 0 and len(a) + len(b2) >= 100
        print(f"{name:52s} design 2023-24: {len(a):5d} bets ${sa:+9.2f} | check 2025-May 26: {len(b2):5d} bets ${sb:+9.2f}"
              f"  -> {'PICKED' if ok else 'not picked'}", flush=True)
        res[name] = {"design": sa, "check": sb, "n": len(a) + len(b2), "picked": bool(ok)}
        if period == "lock" and name in OWN_PICKED:          # the five written down in kraken_prereg.md
            import exam
            tot = sum(x[1] for x in lk)
            print(f"    LOCKED months: {len(lk)} bets, ${tot:+.2f} on the $2,000 bank")
            res[name]["lock"] = tot
            res[name]["bets"] = [[int(x[0]), round(x[1], 2), x[2], int(x[3]), int(x[4])] for x in lk]
            if lk:
                cd = exam.score([{"cost": 400.0, "pay": 400.0 + x[1], "t": int(x[0]), "ev": f"{x[2]}@{x[0]}"} for x in lk],
                                f"Kraken perps, own bot: {name}", tries=57 + len(V), src="outside/krakenbot.py own_lock",
                                note="locked Jun-Nov 2026, $400 a bet, next-hour-open fills", status="history test only")
                res[name]["verdict"] = cd.get("verdict")
    save(f"own_{period}", res)


def gaps():
    """One look at every price bet's best buy and sell price right now, to size the buyer-seller gap by how much a coin trades."""
    r = get("https://futures.kraken.com/derivatives/api/v3/tickers") or {}
    out = []
    for t in r.get("tickers", []):
        if str(t.get("symbol", "")).startswith("PF_") and t.get("bid") and t.get("ask"):
            mid = (t["bid"] + t["ask"]) / 2
            out.append([t["symbol"], t["bid"], t["ask"], round((t["ask"] - t["bid"]) / mid * 1e4, 2),
                        round(float(t.get("volumeQuote") or 0)), t.get("bidSize"), t.get("askSize"), int(time.time())])
    prev = load("gaps", [])
    save("gaps", prev + [out])
    print("gaps saved for", len(out), "bets; looks so far:", len(prev) + 1)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "gaps":
        gaps()
        sys.exit(0)
    mode = sys.argv[1] if len(sys.argv) > 1 else "fetch"
    if mode in ("raw", "fetch"):
        raw()
    if mode in ("dl", "fetch"):
        dl()
    if mode == "slow":
        slow(*sys.argv[2:])
    if mode == "ta":
        ta(*sys.argv[2:])
    if mode == "bt":
        bt(*sys.argv[2:])
    if mode == "own":
        own(*sys.argv[2:])
