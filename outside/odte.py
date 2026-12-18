#!/usr/bin/env python3
"""0DTE options momentum claim (Reddit, Jan 18 Dec 2026): research only, no track.

Claim: buy same-day (0DTE) options on SPX/QQQ and hot chip stocks (NVDA, AMD, MU, TSLA) in the morning
(9:30-11:00 New York) and at the very end (15:50-15:59), following MACD / RSI / VWAP momentum, sell early,
risk ~5% of the account. Author gives no levels or stops.

    python3 outside/odte.py src            # which free sources GitHub Actions can read (probe out_odte_src)
    python3 outside/odte.py peek [YYYY-MM] # one month of the Hugging Face minute file (probe out_odte_peek)
    python3 outside/odte.py fetch [a] [b]  # minute bars of SPY QQQ NVDA AMD MU TSLA + VIX/VXN (probe out_odte_fetch)
    python3 outside/odte.py run            # 40 versions + fair-price check + $300 pot (locally after
                                           #   python3 store.py pull bt_cache/out_odte); report backtest/odte.md
"""
import io
import json
import os
import sys
import time
import urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bt_cache", "out_odte")
UA = {"User-Agent": "Mozilla/5.0 (research script)"}


def get(url, n=None, timeout=60):
    h = dict(UA)
    if n:
        h["Range"] = "bytes=0-%d" % (n - 1)
    r = urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=timeout)
    return r.status, r.headers, r.read()


def head(url):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=UA, method="HEAD"), timeout=30)
        return r.status, r.headers.get("Content-Length")
    except Exception as e:
        return "ERR", str(e)[:120]


def src():
    os.makedirs(OUT, exist_ok=True)
    print("== Hugging Face minute-bar datasets")
    for ds in ["mito0o852/OHLCV-1m", "edarchimbaud/timeseries-1m-stocks", "paperswithbacktest/Stocks-1Min-Price"]:
        try:
            _, _, b = get("https://huggingface.co/api/datasets/%s/tree/main?recursive=true" % ds)
            files = json.loads(b)
            tot = sum(f.get("size", 0) for f in files)
            print(ds, len(files), "files", round(tot / 1e9, 2), "GB")
            for f in files[:5] + files[-8:]:
                print("   ", f.get("path"), f.get("size"))
        except Exception as e:
            print(ds, "ERR", str(e)[:200])
    # one month of mito0o852 to see which tickers
    try:
        import pyarrow.parquet as pq
        for m in ["2025-06", "2026-03"]:
            url = "https://huggingface.co/datasets/mito0o852/OHLCV-1m/resolve/main/ohlcv_%s.parquet" % m
            print(head(url))
            st, hd, b = get(url, timeout=600)
            t = pq.read_table(io.BytesIO(b))
            df = t.to_pandas()
            tk = sorted(df["ticker"].unique())
            print(m, len(df), "rows", len(tk), "tickers; ours:",
                  [x for x in ["SPY", "QQQ", "NVDA", "AMD", "MU", "TSLA", "SPX", "NDX"] if x in tk])
            print(df.head(3).to_string())
            for x in ["NVDA", "SPY"]:
                s = df[df.ticker == x]
                if len(s):
                    print(x, s.timestamp.min(), s.timestamp.max(), len(s), "rows")
    except Exception as e:
        print("mito parquet ERR", str(e)[:300])
    print("== philippdubach options (end of day?)")
    for tk in ["spy", "qqq", "nvda", "amd", "mu", "tsla"]:
        print(tk, head("https://static.philippdubach.com/data/options/%s/options.parquet" % tk),
              head("https://static.philippdubach.com/data/options/%s/underlying.parquet" % tk))
    try:
        import pyarrow.parquet as pq
        st, hd, b = get("https://static.philippdubach.com/data/options/nvda/options.parquet", timeout=900)
        open(os.path.join(OUT, "pd_nvda_options.parquet"), "wb").write(b)
        df = pq.read_table(io.BytesIO(b)).to_pandas()
        print(df.dtypes.to_string())
        print(df.date.min(), df.date.max(), len(df))
        d = df[df.date == df.date.max()]
        print("last day expiries:", sorted(d.expiration.unique())[:8])
        print(d.sort_values("expiration").head(10).to_string())
    except Exception as e:
        print("pd nvda ERR", str(e)[:300])
    print("== Yahoo 1m")
    for tk in ["NVDA", "SPY"]:
        try:
            st, hd, b = get("https://query1.finance.yahoo.com/v8/finance/chart/%s?interval=1m&range=7d" % tk)
            j = json.loads(b)
            print(tk, st, len(j["chart"]["result"][0]["timestamp"]), "minutes")
        except Exception as e:
            print(tk, "ERR", str(e)[:150])
    print("== CBOE VIX / VXN daily")
    for x in ["VIX", "VXN"]:
        try:
            st, hd, b = get("https://cdn.cboe.com/api/global/us_indices/daily_prices/%s_History.csv" % x)
            print(x, st, b[:80], len(b))
        except Exception as e:
            print(x, "ERR", str(e)[:150])


HF = {"mito": "https://huggingface.co/datasets/mito0o852/OHLCV-1m/resolve/main/data/ohlcv_%s.parquet",
      "pwb": "https://huggingface.co/datasets/paperswithbacktest/Stocks-1Min-Price/resolve/main/data/train-%s.parquet"}
TICKERS = ["SPY", "QQQ", "NVDA", "AMD", "MU", "TSLA"]


def peek(month="2026-03"):
    import pyarrow.parquet as pq
    for k, u in HF.items():
        url = u % month
        try:
            t0 = time.time()
            st, hd, b = get(url, timeout=900)
            print(k, month, len(b) / 1e6, "MB in", round(time.time() - t0), "s")
            f = pq.ParquetFile(io.BytesIO(b))
            print(f.schema_arrow)
            print("row groups", f.num_row_groups)
            df = f.read().to_pandas()
            tcol = [c for c in df.columns if c.lower() in ("ticker", "symbol")][0]
            tk = sorted(df[tcol].unique())
            print(len(df), "rows", len(tk), "tickers; ours:", [x for x in TICKERS if x in tk])
            print(df.head(3).to_string())
            for x in ["NVDA", "SPY"]:
                s_ = df[df[tcol] == x]
                if len(s_):
                    tc = [c for c in df.columns if "time" in c.lower() or "date" in c.lower()][0]
                    print(x, s_[tc].min(), s_[tc].max(), len(s_), "rows")
                    print(s_.sort_values(tc).head(3).to_string())
        except Exception as e:
            print(k, "ERR", str(e)[:300])


def months(a="2023-01", b="2026-03"):
    y, m = map(int, a.split("-"))
    out = []
    while "%04d-%02d" % (y, m) <= b:
        out.append("%04d-%02d" % (y, m))
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


def fetch(a="2023-01", b="2026-03"):
    """Minute bars of our 6 tickers, regular session only, one gz csv per month -> bt_cache/out_odte/min_<month>.csv.gz.
    Also CBOE VIX / VXN daily history."""
    import pyarrow.parquet as pq
    import pyarrow.compute as pc
    os.makedirs(OUT, exist_ok=True)
    for x in ["VIX", "VXN"]:
        try:
            _, _, d = get("https://cdn.cboe.com/api/global/us_indices/daily_prices/%s_History.csv" % x)
            open(os.path.join(OUT, "%s.csv" % x.lower()), "wb").write(d)
        except Exception as e:
            print(x, "ERR", e)
    for mo in months(a, b):
        fn = os.path.join(OUT, "min_%s.csv.gz" % mo)
        if os.path.exists(fn):
            continue
        for tr in range(3):
            try:
                t0 = time.time()
                _, _, d = get(HF["mito"] % mo, timeout=900)
                t = pq.read_table(io.BytesIO(d))
                t = t.filter(pc.is_in(t["ticker"], value_set=__import__("pyarrow").array(TICKERS)))
                df = t.to_pandas()
                ts = df.timestamp.dt.tz_convert("America/New_York")
                hm = ts.dt.hour * 60 + ts.dt.minute
                df = df[(hm >= 570) & (hm < 960)].copy()
                df["timestamp"] = ts[df.index].dt.strftime("%Y-%m-%d %H:%M")
                df.to_csv(fn, index=False, compression="gzip")
                print(mo, len(df), "rows", df.ticker.value_counts().to_dict(), round(time.time() - t0), "s", flush=True)
                break
            except Exception as e:
                print(mo, "try", tr, "ERR", str(e)[:200], flush=True)
                time.sleep(10)

# ---------------------------------------------------------------- the test (rules: backtest/odte_prereg.md)
MORN = (575, 650, 659)     # first entry 9:35, last entry 10:50, last sell at the close of the 10:59 bar
LATE = (950, 957, 958)     # 15:50 .. 15:57, last sell at the close of the 15:58 bar
STOCKS = {"NVDA", "AMD", "MU", "TSLA"}
SIGS = ["vwap", "macd", "rsi", "all", "coin"]


def load():
    import glob
    import numpy as np
    import pandas as pd
    fs = sorted(glob.glob(os.path.join(OUT, "min_*.csv.gz")))
    df = pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)
    df["date"] = df.timestamp.str[:10]
    df["m"] = df.timestamp.str[11:13].astype(int) * 60 + df.timestamp.str[14:16].astype(int)
    df = df.sort_values(["ticker", "timestamp"]).drop_duplicates(["ticker", "timestamp"])
    out = {}
    for tk, d in df.groupby("ticker"):
        d = d.reset_index(drop=True)
        c = d.close
        e12, e26 = c.ewm(span=12, adjust=False).mean(), c.ewm(span=26, adjust=False).mean()
        macd = e12 - e26
        d["hist"] = macd - macd.ewm(span=9, adjust=False).mean()
        dc = c.diff()
        up, dn = dc.clip(lower=0), (-dc).clip(lower=0)
        rs = up.ewm(alpha=1 / 14, adjust=False).mean() / dn.ewm(alpha=1 / 14, adjust=False).mean().replace(0, 1e-12)
        d["rsi"] = 100 - 100 / (1 + rs)
        tp = (d.high + d.low + d.close) / 3 * d.volume
        d["vwap"] = tp.groupby(d.date).cumsum() / d.volume.groupby(d.date).cumsum().replace(0, np.nan)
        d["r5"] = c / c.shift(5) - 1
        out[tk] = d
    return out


def vols(data):
    """{ticker: {date: yearly volatility to use that day}} from VIX / VXN (day before) or 20-day swing x 1.1."""
    import numpy as np
    import pandas as pd
    res = {}
    idx = {}
    for x, tk in [("vix", "SPY"), ("vxn", "QQQ")]:
        v = pd.read_csv(os.path.join(OUT, "%s.csv" % x))
        v["d"] = pd.to_datetime(v.DATE).dt.strftime("%Y-%m-%d")
        idx[tk] = dict(zip(v.d, v.CLOSE / 100))
    for tk, d in data.items():
        last = d.groupby("date").close.last()
        days = list(last.index)
        r = np.log(last).diff()
        r = r.where(r.abs() < 0.5)          # a stock split day (NVDA 10-for-1, 10 Jun 2024) is not a move
        rv = (r.rolling(20).std() * np.sqrt(252) * 1.1).shift(1)
        res[tk] = {}
        for i, day in enumerate(days):
            if tk in idx:
                prev = [k for k in days[max(0, i - 5):i]]
                val = next((idx[tk][p] for p in reversed(prev) if p in idx[tk]), None)
            else:
                val = rv.iloc[i]
            if val is not None and val == val:
                res[tk][day] = float(val)
    return res


def swing_ratio(data, vol):
    """{(ticker, window): real swing / assumed swing} over all days. Used only for the 'fair price' check (peeks at
    the whole period on purpose: it gives the option buyer the best possible price)."""
    import numpy as np
    out = {}
    for tk, d in data.items():
        for win, (a, b, end) in (("morning", MORN), ("late", LATE)):
            rr, aa = [], []
            for day, g in d.groupby("date"):
                v = vol[tk].get(day)
                if not v:
                    continue
                g = g.set_index("m")
                if a in g.index and end in g.index:
                    rr.append(np.log(g.close.loc[end] / g.open.loc[a]) ** 2)
                    aa.append((v / np.sqrt(252)) ** 2 * (end + 1 - a) / 390)
            out[(tk, win)] = float(np.sqrt(np.mean(rr) / np.mean(aa)))
    return out


def bs(S, K, sig, call):
    """Black-Scholes price, no rates. sig = volatility left until the close (not yearly); arrays welcome."""
    import numpy as np
    from scipy.special import ndtr as N
    S = np.asarray(S, float)
    sig = np.maximum(np.asarray(sig, float), 1e-9)
    d1 = (np.log(S / K) + sig * sig / 2) / sig
    d2 = d1 - sig
    p = S * N(d1) - K * N(d2) if call else K * N(-d2) - S * N(-d1)
    return np.maximum(p, np.maximum(S - K, 0) if call else np.maximum(K - S, 0))


def sig_left(vol, m):
    """volatility left from the end of minute m to the 16:00 close (session time)."""
    import numpy as np
    return vol / np.sqrt(252) * np.sqrt(max(0, 960 - (m + 1)) / 390)


def grid(tk, S):
    if tk in ("SPY", "QQQ") or S < 200:
        return 1.0
    return 2.5 if S < 500 else 5.0


def signals(w, kind, rng):
    """first signal in the window rows `w` (entry part only): (row index, +1 call / -1 put) or None."""
    import numpy as np
    h, r, cl, vw, r5 = w["hist"].values, w.rsi.values, w.close.values, w.vwap.values, w.r5.values
    hp, rp = w.hist_prev.values, w.rsi_prev.values
    for i in range(len(w)):
        if kind == "vwap":
            if cl[i] > vw[i] and r5[i] > 0:
                return i, 1
            if cl[i] < vw[i] and r5[i] < 0:
                return i, -1
        elif kind == "macd":
            if hp[i] <= 0 < h[i]:
                return i, 1
            if hp[i] >= 0 > h[i]:
                return i, -1
        elif kind == "rsi":
            if rp[i] < 60 <= r[i]:
                return i, 1
            if rp[i] > 40 >= r[i]:
                return i, -1
        elif kind == "all":
            if h[i] > 0 and r[i] > 55 and cl[i] > vw[i] and r5[i] > 0:
                return i, 1
            if h[i] < 0 and r[i] < 45 and cl[i] < vw[i] and r5[i] < 0:
                return i, -1
    if kind == "coin" and len(w):
        return int(rng.integers(len(w))), int(rng.choice([-1, 1]))
    return None


def trades(data, vol, mult=None):
    """every trade of every version: list of dicts."""
    import numpy as np
    rng = np.random.default_rng(7)
    rows = []
    for tk, d in data.items():
        d = d.copy()
        d["hist_prev"] = d["hist"].shift(1)
        d["rsi_prev"] = d.rsi.shift(1)
        for day, g in d.groupby("date"):
            wd = __import__("datetime").date.fromisoformat(day).weekday()
            if tk in STOCKS and wd not in (0, 2, 4):
                continue
            v = vol[tk].get(day)
            if not v:
                continue
            g = g.set_index("m")
            for wname, (a, b, end) in (("morning", MORN), ("late", LATE)):
                if end not in g.index or a not in g.index:
                    continue
                v = vol[tk][day] * (mult[(tk, wname)] if mult else 1.0)
                ent = g.loc[a:b]
                for kind in SIGS:
                    sgn = signals(ent, kind, rng)
                    if not sgn:
                        continue
                    i, side = sgn
                    m0 = int(ent.index[i])
                    path = g.loc[m0 + 1:end]
                    if len(path) < 2:
                        continue
                    S0 = float(path.open.iloc[0])
                    call = side > 0
                    for strike in ("otm", "atm"):
                        s0 = sig_left(v, m0)
                        gr = grid(tk, S0)
                        if strike == "atm":
                            K = round(S0 / gr) * gr
                        else:
                            lk = 0.524 * s0 + s0 * s0 / 2
                            K = S0 * np.exp(lk if call else -lk)
                            K = (np.ceil(K / gr) if call else np.floor(K / gr)) * gr
                        p0 = float(bs(S0, K, s0, call))
                        if p0 < 0.01:
                            continue
                        ms = path.index.values
                        px = bs(path.close.values, K, [sig_left(v, int(m)) for m in ms], call)
                        hist = path["hist"].values
                        und = (path.close.values[-1] / S0 - 1) * side
                        for ex in ("early", "stall"):
                            j = len(px) - 1
                            for k in range(len(px)):
                                r_ = px[k] / p0 - 1
                                if r_ <= -0.30 or (ex == "early" and r_ >= 0.50) or \
                                        (ex == "stall" and k > 0 and hist[k] * side < 0):
                                    j = k
                                    break
                            rows.append(dict(tk=tk, day=day, win=wname, sig=kind, strike=strike, exit=ex, side=side,
                                             m0=m0, mx=int(ms[j]), S0=S0, K=float(K), p0=p0, p1=float(px[j]),
                                             pmax=float(px.max()), und=float(und), vol=v))
    return rows


def costed(t, cost=True):
    """return per $1 risked, after the gap and commission (or none)."""
    if not cost:
        return t["p1"] / t["p0"] - 1
    big = t["tk"] in STOCKS
    gap = lambda p: max(0.02 if big else 0.01, (0.05 if big else 0.03) * p)
    buy = t["p0"] + gap(t["p0"]) / 2 + 0.0065
    sell = max(0.0, t["p1"] - gap(t["p1"]) / 2) - 0.0065
    return sell / buy - 1


def run():
    import pickle
    import numpy as np
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import exam
    pk = os.path.join(OUT, "trades.pkl")
    pf = os.path.join(OUT, "trades_fair.pkl")
    if os.path.exists(pk) and os.path.exists(pf):
        T, F, ratio = pickle.load(open(pk, "rb")), *pickle.load(open(pf, "rb"))
    else:
        data = load()
        vol = vols(data)
        T = trades(data, vol)
        pickle.dump(T, open(pk, "wb"))
        ratio = swing_ratio(data, vol)
        F = trades(data, vol, ratio)
        pickle.dump((F, ratio), open(pf, "wb"))
    import datetime as dt
    tsec = lambda t: dt.datetime.fromisoformat(t["day"]).replace(tzinfo=dt.timezone.utc).timestamp() + t["m0"] * 60
    print("trades", len(T), "days", len({t["day"] for t in T}))
    lines = []
    P = lambda *a: (print(*a), lines.append(" ".join(str(x) for x in a)))
    P("| signal | window | strike | exit | trades | no costs per $100 | after costs per $100 | 2023-24 | 2025-26 | won | stock move (bp) | verdict |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|")
    cards = []
    for sig in SIGS:
        for win in ("morning", "late"):
            for strike in ("otm", "atm"):
                for ex in ("early", "stall"):
                    b = [t for t in T if t["sig"] == sig and t["win"] == win and t["strike"] == strike and t["exit"] == ex]
                    if not b:
                        continue
                    r0 = np.mean([costed(t, False) for t in b]) * 100
                    rc = [costed(t) for t in b]
                    h1 = np.mean([r for r, t in zip(rc, b) if t["day"] < "2025"]) * 100
                    h2 = np.mean([r for r, t in zip(rc, b) if t["day"] >= "2025"]) * 100
                    won = np.mean([r > 0 for r in rc]) * 100
                    und = np.mean([t["und"] for t in b]) * 1e4
                    bets = [dict(ev=t["day"] + t["win"], t=tsec(t), cost=100.0, pay=100.0 * (1 + r)) for t, r in zip(b, rc)]
                    name = "0DTE %s %s %s %s" % (sig, win, strike, ex)
                    c = exam.score(bets, name, tries=40, src="outside/odte.py", log=False, quiet=True)
                    cards.append((np.mean(rc) * 100, name, c))
                    P("| %s | %s | %s | %s | %d | %+.2f | %+.2f | %+.2f | %+.2f | %.0f in 100 | %+.1f | %s |" % (
                        sig, win, strike, ex, len(b), r0, np.mean(rc) * 100, h1, h2, won, und, c["verdict"]))
    best = max(cards, key=lambda x: x[0])
    P("")
    P("best version after costs:", best[1], "%+.2f per $100" % best[0], best[2]["verdict"])
    # one row per version in the shared ledger (best only, with tries=40, so the ledger counts the dig once)
    bb = [t for t in T if "0DTE %s %s %s %s" % (t["sig"], t["win"], t["strike"], t["exit"]) == best[1]]
    exam.score([dict(ev=t["day"] + t["win"], t=tsec(t), cost=100.0, pay=100.0 * (1 + costed(t))) for t in bb],
               "0DTE options momentum (best of 40, " + best[1] + ")", tries=40, src="outside/odte.py",
               note="made-up option prices from minute stock bars", log=True)
    # stock-only check: does the signal pick the right way?
    P("")
    P("Stock move in the bet's direction from buy to window end (basis points = 1/100 of 1%), OTM rows:")
    for win in ("morning", "late"):
        for sig in SIGS:
            b = [t for t in T if t["sig"] == sig and t["win"] == win and t["strike"] == "otm" and t["exit"] == "early"]
            u = np.array([t["und"] for t in b]) * 1e4
            if len(u):
                P("  %s %s: %d trades, average %+.2f bp, right way %.0f in 100, luck range +-%.2f" % (
                    win, sig, len(u), u.mean(), (u > 0).mean() * 100, 1.645 * u.std() / np.sqrt(len(u))))
    # what one contract costs, by ticker and window (dollars), and the claimed "1000%" days
    P("")
    P("One contract's price at the buy (dollars, OTM, 'all' signal):")
    for tk in TICKERS:
        for win in ("morning", "late"):
            b = [t for t in T if t["tk"] == tk and t["win"] == win and t["sig"] == "all" and t["strike"] == "otm"
                 and t["exit"] == "early"]
            if b:
                pr = np.array([t["p0"] * 100 for t in b])
                mx = np.array([t["pmax"] / t["p0"] - 1 for t in b])
                P("  %s %s: median $%.0f (cheapest tenth $%.0f), best moment +%.0f%% median, x10 seen in %.1f in 100" % (
                    tk, win, np.median(pr), np.percentile(pr, 10), np.median(mx) * 100, (mx >= 9).mean() * 100))
    P("")
    P("Real swing / assumed swing (1.0 = the made-up option price was fair): " +
      ", ".join("%s %s %.2f" % (k[0], k[1], v) for k, v in sorted(ratio.items())))
    P("")
    P("Same versions with FAIR option prices (volatility set to what the stock really did, best case for a buyer):")
    P("| signal | window | strike | exit | no costs per $100 | after costs per $100 | 2023-24 | 2025-26 |")
    P("|---|---|---|---|---|---|---|---|")
    fb = []
    for sig in SIGS:
        for win in ("morning", "late"):
            for strike in ("otm", "atm"):
                for ex in ("early", "stall"):
                    b = [t for t in F if t["sig"] == sig and t["win"] == win and t["strike"] == strike and t["exit"] == ex]
                    if not b:
                        continue
                    rc = [costed(t) for t in b]
                    fb.append((np.mean(rc) * 100, sig, win, strike, ex))
                    P("| %s | %s | %s | %s | %+.2f | %+.2f | %+.2f | %+.2f |" % (
                        sig, win, strike, ex, np.mean([costed(t, False) for t in b]) * 100, np.mean(rc) * 100,
                        np.mean([r for r, t in zip(rc, b) if t["day"] < "2025"]) * 100,
                        np.mean([r for r, t in zip(rc, b) if t["day"] >= "2025"]) * 100))
    fbest = max(fb)
    P("best with fair prices: %s %s %s %s %+.2f per $100 after costs" % (fbest[1:] + (fbest[0],)))
    bb = [t for t in F if (t["sig"], t["win"], t["strike"], t["exit"]) == fbest[1:]]
    exam.score([dict(ev=t["day"] + t["win"], t=tsec(t), cost=100.0, pay=100.0 * (1 + costed(t))) for t in bb],
               "0DTE momentum, fair option prices (best of 40)", tries=40, src="outside/odte.py", log=False)
    # $300 pot, 5% a trade, at least one whole contract
    P("")
    for name in [best[1], "0DTE all morning otm early", "0DTE all late otm early"]:
        sig, win, strike, ex = name.split()[1:]
        b = sorted([t for t in T if t["sig"] == sig and t["win"] == win and t["strike"] == strike and t["exit"] == ex],
                   key=lambda t: (t["day"], t["m0"]))
        for share in (0.05, 0.20):
            pot, done, skip = 300.0, 0, 0
            low = 300.0
            for t in b:
                c1 = (t["p0"] + (max(0.02 if t["tk"] in STOCKS else 0.01, (0.05 if t["tk"] in STOCKS else 0.03) * t["p0"]) / 2)) * 100 + 0.65
                n = int(pot * share // c1)
                if n < 1:
                    skip += 1
                    continue
                done += 1
                pot += n * c1 * costed(t)
                low = min(low, pot)
            P("  $300 pot, %s, up to %d in 100 a trade: %d trades made, %d skipped (one contract too dear), end $%.0f, lowest $%.0f" % (
                name, share * 100, done, skip, pot, low))
    open(os.path.join(OUT, "run.txt"), "w").write("\n".join(lines))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "src"
    {"src": src, "peek": peek, "fetch": fetch, "run": run}[cmd](*sys.argv[2:])
