#!/usr/bin/env python3
"""Can a warning from several exchanges save the Kalshi 15-minute bid from its rare losses? (2 Dec 2026, Jan:
"research a prediction algorithm to see if we could build one that actually helps".)

PAPER ONLY. Reads public price history and never trades.

The real Kalshi bot (kc_maker_safe_usd) wins about 299 bids in 300, but one lost bid eats about 130 wins. This dig
asks whether anything we can see at the moment of the bid (or while the bid waits) says "a late swing is more
likely than usual", beyond the cushion check the bot already has.

    python3 kwarn.py src                      # which free sources a GitHub runner can read (probe nfx_kwarn_src)
    python3 kwarn.py idx [days] [SERIES ..]   # Kalshi's own settle number, every second, by day
    python3 kwarn.py spot [days] [SYM ..]     # Binance spot by the second (price, volume, buyer-started volume, trades)
    python3 kwarn.py perp [days] [SYM ..]     # Binance futures (perp) trades squeezed to one row a second
    python3 kwarn.py extra [days]             # Deribit DVOL by the minute, Binance futures open interest (5 min)
    python3 kwarn.py tape [days] [SERIES ..]  # Kalshi's real trades of the last 5.75 minutes of each window, squeezed
    python3 kwarn.py grid                     # the table: every 15-second look with ~70 readings (bt_cache/kwarn_grid.npz)
    python3 kwarn.py report                   # all tests -> backtest/kwarn.md (needs lightgbm, bt_cache/kc, kidx, nf/kwarn)
Data: bt_cache/nf/kwarn/ in the price store (`python3 store.py pull bt_cache/nf/kwarn`), one .npz a coin a month.
"""
import csv
import datetime as dt
import io
import json
import os
import sys
import time
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor

try:
    import numpy as np
except ImportError:      # a bare GitHub runner: install what the fetch needs, then start again
    import subprocess
    if os.environ.get("KWARN_PIP"):
        raise
    for extra_arg in ([], ["--break-system-packages"], ["--user", "--break-system-packages"]):
        r = subprocess.run([sys.executable, "-m", "pip", "install", "-q", *extra_arg, "numpy", "pandas"])
        if r.returncode == 0:
            break
    os.environ["KWARN_PIP"] = "1"
    os.execv(sys.executable, [sys.executable] + sys.argv)

ROOT = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(ROOT, "bt_cache", "nf", "kwarn")
UTC = dt.timezone.utc
VISION = "https://data.binance.vision/data"
SYMS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "DOGEUSDT", "BNBUSDT", "HYPEUSDT"]
SERIES = ["KXBTC15M", "KXETH15M", "KXSOL15M", "KXXRP15M", "KXDOGE15M", "KXBNB15M", "KXHYPE15M"]
DAY = 86400


def http(url, timeout=60, tries=4):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research script)"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 404, 451):
                raise
            last = e
        except Exception as e:  # noqa
            last = e
        time.sleep(1.5 * (i + 1))
    raise last


def days_back(n, end_lag=1):
    """The last n finished UTC days, oldest first, as date objects (today is not finished; end_lag=1 = to yesterday)."""
    today = dt.datetime.now(UTC).date()
    return [today - dt.timedelta(days=i) for i in range(n + end_lag - 1, end_lag - 1, -1)]


def mpath(kind, name, month):
    return os.path.join(DIR, f"{kind}_{name}_{month}.npz")


def mload(kind, name, month):
    p = mpath(kind, name, month)
    if not os.path.exists(p):
        return {}
    try:
        with np.load(p) as z:
            return {k: z[k] for k in z.files}
    except Exception as e:  # noqa
        print(f"  could not read {p}: {e}")
        return {}


def msave(kind, name, month, d):
    os.makedirs(DIR, exist_ok=True)
    p = mpath(kind, name, month)
    np.savez_compressed(p + ".tmp.npz", **d)
    os.replace(p + ".tmp.npz", p)


def src():
    """Which sources answer from here, and how big the files are."""
    d = (dt.datetime.now(UTC).date() - dt.timedelta(days=3)).isoformat()
    tests = [
        ("binance spot 1s klines zip", f"{VISION}/spot/daily/klines/BTCUSDT/1s/BTCUSDT-1s-{d}.zip"),
        ("binance spot 1s klines HYPE", f"{VISION}/spot/daily/klines/HYPEUSDT/1s/HYPEUSDT-1s-{d}.zip"),
        ("binance perp aggTrades BTC", f"{VISION}/futures/um/daily/aggTrades/BTCUSDT/BTCUSDT-aggTrades-{d}.zip"),
        ("binance perp aggTrades DOGE", f"{VISION}/futures/um/daily/aggTrades/DOGEUSDT/DOGEUSDT-aggTrades-{d}.zip"),
        ("binance perp aggTrades HYPE", f"{VISION}/futures/um/daily/aggTrades/HYPEUSDT/HYPEUSDT-aggTrades-{d}.zip"),
        ("binance perp metrics", f"{VISION}/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-{d}.zip"),
        ("binance perp bookDepth", f"{VISION}/futures/um/daily/bookDepth/BTCUSDT/BTCUSDT-bookDepth-{d}.zip"),
        ("binance perp bookTicker", f"{VISION}/futures/um/daily/bookTicker/BTCUSDT/BTCUSDT-bookTicker-{d}.zip"),
        ("binance perp premium 1m", f"{VISION}/futures/um/daily/premiumIndexKlines/BTCUSDT/1m/BTCUSDT-1m-{d}.zip"),
        ("bybit perp trades", f"https://public.bybit.com/trading/BTCUSDT/BTCUSDT{d}.csv.gz"),
        ("bybit spot trades", f"https://public.bybit.com/spot/BTCUSDT/BTCUSDT_{d}.csv.gz"),
        ("okx trades", f"https://static.okx.com/cdn/okex/traderecords/trades/daily/{d.replace('-', '')}/BTC-USDT-SWAP-trades-{d}.zip"),
        ("deribit dvol 60s", "https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC&resolution=60"
         f"&start_timestamp={int(time.time() - 7200) * 1000}&end_timestamp={int(time.time()) * 1000}"),
        ("deribit dvol 1s", "https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC&resolution=1"
         f"&start_timestamp={int(time.time() - 600) * 1000}&end_timestamp={int(time.time()) * 1000}"),
        ("deribit dvol 60s 100d ago", "https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC&resolution=60"
         f"&start_timestamp={int(time.time() - 100 * DAY) * 1000}&end_timestamp={int(time.time() - 100 * DAY + 7200) * 1000}"),
        ("coinbase candles", "https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=60"),
        ("coinbase trades", "https://api.exchange.coinbase.com/products/BTC-USD/trades?limit=5"),
        ("kraken trades", "https://api.kraken.com/0/public/Trades?pair=XBTUSD&count=5"),
        ("bitstamp ohlc", "https://www.bitstamp.net/api/v2/ohlc/btcusd/?step=60&limit=5"),
        ("binance data-api 1s", "https://data-api.binance.vision/api/v3/klines?symbol=HYPEUSDT&interval=1s&limit=3"),
    ]
    for name, url in tests:
        t = time.time()
        try:
            b = http(url, tries=1)
            head = b[:160] if not url.endswith((".zip", ".gz")) else b""
            extra = ""
            if url.endswith(".zip"):
                z = zipfile.ZipFile(io.BytesIO(b))
                n = z.namelist()[0]
                with z.open(n) as f:
                    lines = [f.readline().decode().strip() for _ in range(3)]
                extra = f" unzipped {z.getinfo(n).file_size / 1e6:.1f} MB; {lines}"
            print(f"OK   {name}: {len(b) / 1e6:.2f} MB in {time.time() - t:.1f}s {head!r}{extra}")
        except Exception as e:  # noqa
            print(f"FAIL {name}: {e}")
    # Kalshi's per-second number: how far back does it go, and is every second of the hour there?
    import kdocs
    now = dt.datetime.now(UTC).replace(minute=0, second=0, microsecond=0)
    for back in (1, 30, 100, 130, 139, 150, 200):
        c = now - dt.timedelta(days=back)
        ev = kdocs.ev_ticker("KXBTC15M", c)
        try:
            ts = kdocs.series_of(ev)
            tt = [int(p["t"]) // 1000 for p in ts]
            print(f"kalshi idx {back}d back {ev}: {len(ts)} points, {min(tt) - int(c.timestamp()) if tt else None} to "
                  f"{max(tt) - int(c.timestamp()) if tt else None} s around the close; sample {ts[:2]}")
        except Exception as e:  # noqa
            print(f"kalshi idx {back}d back {ev}: FAIL {e}")


# ---------------------------------------------------------------------------------------------------------------
# Kalshi's own settle number, every second
# ---------------------------------------------------------------------------------------------------------------
def idx(days=140, series=None):
    """One float32 row of 86,400 seconds a day (NaN = missing) per coin, in monthly files idx_<SERIES>_<YYYYMM>.npz
    (key = YYYYMMDD). Each call to Kalshi gives the hour before an on-the-hour close. Resumable."""
    import kdocs
    for s in (series or SERIES):
        t_s = time.time()
        got = bad = 0
        months = {}
        for d in days_back(int(days), end_lag=0):
            m, key = d.strftime("%Y%m"), d.strftime("%Y%m%d")
            if m not in months:
                months[m] = mload("idx", s, m)
            today = d == dt.datetime.now(UTC).date()
            if key in months[m] and not today:
                continue
            day0 = int(dt.datetime(d.year, d.month, d.day, tzinfo=UTC).timestamp())
            arr = np.full(DAY, np.nan, dtype=np.float32) if key not in months[m] else months[m][key].copy()
            jobs = []
            for h in range(1, 25):
                c = day0 + 3600 * h
                if c > time.time() - 120:
                    break
                jobs.append(c)

            def one(c):
                ev = kdocs.ev_ticker(s, dt.datetime.fromtimestamp(c, UTC))
                for i in range(3):
                    try:
                        return c, kdocs.series_of(ev)
                    except Exception as e:  # noqa
                        err = e
                        time.sleep(1 + i)
                return c, err
            with ThreadPoolExecutor(4) as ex:
                for c, ts in ex.map(one, jobs):
                    if isinstance(ts, Exception) or not ts:
                        bad += 1
                        continue
                    for p in ts:
                        if p.get("v") is None:
                            continue
                        i = int(p["t"]) // 1000 - day0
                        if 0 <= i < DAY:
                            arr[i] = float(p["v"])
            if np.isfinite(arr).sum() > 0:
                months[m][key] = arr
                got += 1
            if got and got % 10 == 0:
                msave("idx", s, m, months[m])
        for m, dd in months.items():
            if dd:
                msave("idx", s, m, dd)
        print(f"idx {s}: {got} days fetched, {bad} hours failed ({time.time() - t_s:.0f}s)", flush=True)


# ---------------------------------------------------------------------------------------------------------------
# Binance spot by the second
# ---------------------------------------------------------------------------------------------------------------
def spot(days=140, syms=None):
    """spot_<SYM>_<YYYYMM>.npz, key YYYYMMDD -> float32 array [4, 86400]: close, volume (coins), buyer-started
    volume (coins), number of trades. Seconds without a row keep the last close and zero volume."""
    for s in (syms or SYMS):
        t_s = time.time()
        got = miss = 0
        months = {}
        for d in days_back(int(days)):
            m, key = d.strftime("%Y%m"), d.strftime("%Y%m%d")
            if m not in months:
                months[m] = mload("spot", s, m)
            if key in months[m]:
                continue
            try:
                b = http(f"{VISION}/spot/daily/klines/{s}/1s/{s}-1s-{d.isoformat()}.zip", timeout=120)
            except Exception as e:  # noqa
                miss += 1
                continue
            z = zipfile.ZipFile(io.BytesIO(b))
            import pandas as pd
            raw = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), header=None, usecols=[0, 4, 5, 8, 9]).apply(pd.to_numeric, errors="coerce").to_numpy(dtype=np.float64)
            if raw.ndim != 2 or not len(raw):
                miss += 1
                continue
            raw = raw[np.isfinite(raw[:, 0])]
            t = raw[:, 0]
            t = np.where(t > 1e14, t / 1e6, t / 1e3)      # Binance spot files switched to microseconds in 2025
            day0 = dt.datetime(d.year, d.month, d.day, tzinfo=UTC).timestamp()
            i = (t - day0).astype(int)
            ok = (i >= 0) & (i < DAY)
            a = np.zeros((4, DAY), dtype=np.float32)
            px = np.full(DAY, np.nan)
            px[i[ok]] = raw[ok, 1]
            # carry the last close over empty seconds
            idxs = np.where(np.isfinite(px), np.arange(DAY), 0)
            np.maximum.accumulate(idxs, out=idxs)
            px = px[idxs]
            a[0] = px
            a[1, i[ok]] = raw[ok, 2]
            a[2, i[ok]] = raw[ok, 4]
            a[3, i[ok]] = raw[ok, 3]
            months[m][key] = a
            got += 1
        for m, dd in months.items():
            if dd:
                msave("spot", s, m, dd)
        print(f"spot {s}: {got} days fetched, {miss} missing ({time.time() - t_s:.0f}s)", flush=True)


# ---------------------------------------------------------------------------------------------------------------
# Binance futures (perp) trades -> one row a second
# ---------------------------------------------------------------------------------------------------------------
def perp_day(sym, d):
    import pandas as pd
    b = http(f"{VISION}/futures/um/daily/aggTrades/{sym}/{sym}-aggTrades-{d.isoformat()}.zip", timeout=600)
    z = zipfile.ZipFile(io.BytesIO(b))
    with z.open(z.namelist()[0]) as f:
        first = f.readline().decode()
    hdr = 0 if "price" in first else None
    df = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), header=hdr, usecols=[1, 2, 5, 6],
                     names=None if hdr == 0 else ["a", "price", "quantity", "f", "l", "transact_time", "is_buyer_maker"])
    df.columns = ["p", "q", "t", "bm"]
    t = df["t"].to_numpy(dtype=np.float64)
    t = np.where(t > 1e14, t / 1e6, t / 1e3)
    day0 = dt.datetime(d.year, d.month, d.day, tzinfo=UTC).timestamp()
    i = (t - day0).astype(np.int64)
    ok = (i >= 0) & (i < DAY)
    i = i[ok]
    p = df["p"].to_numpy(dtype=np.float64)[ok]
    q = df["q"].to_numpy(dtype=np.float64)[ok]
    bm = df["bm"].astype(str).str.lower().to_numpy()[ok] == "true"     # buyer is maker = the seller started the trade
    a = np.zeros((5, DAY), dtype=np.float32)
    px = np.full(DAY, np.nan)
    px[i] = p                       # the last trade of each second wins (rows are in time order)
    idxs = np.where(np.isfinite(px), np.arange(DAY), 0)
    np.maximum.accumulate(idxs, out=idxs)
    a[0] = px[idxs]
    a[1] = np.bincount(i[~bm], weights=q[~bm], minlength=DAY)[:DAY]    # buyer-started volume
    a[2] = np.bincount(i[bm], weights=q[bm], minlength=DAY)[:DAY]      # seller-started volume
    a[3] = np.bincount(i, minlength=DAY)[:DAY]                         # trades (grouped) that second
    mx = np.zeros(DAY)
    np.maximum.at(mx, i, q)
    a[4] = mx                                                          # biggest single trade that second
    return a


def perp(days=140, syms=None):
    """perp_<SYM>_<YYYYMM>.npz, key YYYYMMDD -> float32 [5, 86400]: last price, buyer-started volume, seller-started
    volume, trade count, biggest trade."""
    for s in (syms or SYMS):
        t_s = time.time()
        got = miss = 0
        months = {}
        todo = []
        for d in days_back(int(days)):
            m, key = d.strftime("%Y%m"), d.strftime("%Y%m%d")
            if m not in months:
                months[m] = mload("perp", s, m)
            if key not in months[m]:
                todo.append(d)

        def one(d):
            try:
                return d, perp_day(s, d)
            except Exception as e:  # noqa
                return d, e
        with ThreadPoolExecutor(3) as ex:
            for n, (d, a) in enumerate(ex.map(one, todo)):
                if isinstance(a, Exception):
                    miss += 1
                    if miss <= 3:
                        print(f"  perp {s} {d}: {a}")
                    continue
                months[d.strftime("%Y%m")][d.strftime("%Y%m%d")] = a
                got += 1
                if got % 20 == 0:
                    msave("perp", s, d.strftime("%Y%m"), months[d.strftime("%Y%m")])
                    print(f"  perp {s}: {got} days ({time.time() - t_s:.0f}s)", flush=True)
        for m, dd in months.items():
            if dd:
                msave("perp", s, m, dd)
        print(f"perp {s}: {got} days fetched, {miss} missing ({time.time() - t_s:.0f}s)", flush=True)


# ---------------------------------------------------------------------------------------------------------------
# Deribit DVOL by the minute, Binance futures open interest
# ---------------------------------------------------------------------------------------------------------------
def extra(days=140):
    os.makedirs(DIR, exist_ok=True)
    end = int(time.time())
    for cur in ("BTC", "ETH"):
        out = {}
        e = end * 1000
        t0 = (end - int(days) * DAY) * 1000
        while e > t0:
            try:
                r = json.loads(http("https://www.deribit.com/api/v2/public/get_volatility_index_data?currency="
                                    f"{cur}&resolution=60&start_timestamp={t0}&end_timestamp={e}"))["result"]
            except Exception as ex:  # noqa
                print(f"dvol {cur}: {ex}")
                break
            rows = r.get("data") or []
            if not rows:
                break
            for row in rows:
                out[int(row[0]) // 1000] = float(row[4])
            nxt = r.get("continuation")
            if not nxt or nxt >= e:
                break
            e = nxt
        if out:
            ks = np.array(sorted(out), dtype=np.int64)
            np.savez_compressed(os.path.join(DIR, f"dvol_{cur}.npz"), t=ks, v=np.array([out[k] for k in ks], dtype=np.float32))
        print(f"dvol {cur}: {len(out)} minutes", flush=True)
    for s in SYMS:
        T, OI, LS, TK = [], [], [], []
        for d in days_back(int(days)):
            try:
                b = http(f"{VISION}/futures/um/daily/metrics/{s}/{s}-metrics-{d.isoformat()}.zip", tries=2)
            except Exception:  # noqa
                continue
            z = zipfile.ZipFile(io.BytesIO(b))
            for row in csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]))):
                try:
                    T.append(int(dt.datetime.strptime(row["create_time"][:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=UTC).timestamp()))
                    OI.append(float(row["sum_open_interest"]))
                    LS.append(float(row.get("count_long_short_ratio") or "nan"))
                    TK.append(float(row.get("sum_taker_long_short_vol_ratio") or "nan"))
                except Exception:  # noqa
                    pass
        if T:
            np.savez_compressed(os.path.join(DIR, f"oi_{s}.npz"), t=np.array(T, dtype=np.int64), oi=np.array(OI, dtype=np.float64),
                                ls=np.array(LS, dtype=np.float32), tk=np.array(TK, dtype=np.float32))
        print(f"oi {s}: {len(T)} rows", flush=True)


# ---------------------------------------------------------------------------------------------------------------
# The table: what could be seen at each look (every 15 s from 5.5 min to 45 s left), and how the window ended
# ---------------------------------------------------------------------------------------------------------------
LAT = 1            # seconds of delay: a look at second t uses the 1-second rows that ended by t - LAT
OFFS = list(range(330, 30, -15))     # seconds left at each look
NY_DST_END = dt.datetime(2026, 11, 1, 6, tzinfo=UTC).timestamp()   # New York clocks went back
SYM_OF = dict(zip(SERIES, SYMS))


def stitch(kind, name, t0, t1, rows):
    """Days of one coin glued into one array [rows, seconds] from t0 (a UTC midnight) to t1, NaN where missing."""
    n = int(t1 - t0)
    out = np.full((rows, n), np.nan, dtype=np.float32)
    cache = {}
    d = dt.datetime.fromtimestamp(t0, UTC).date()
    i = 0
    while i < n:
        m, key = d.strftime("%Y%m"), d.strftime("%Y%m%d")
        if m not in cache:
            cache[m] = mload(kind, name, m)
        a = cache[m].get(key)
        if a is not None:
            a = a.reshape(rows, -1)
            out[:, i:i + DAY] = a[:, :min(DAY, n - i)]
        i += DAY
        d += dt.timedelta(days=1)
    return out


def _cs(x):
    """Cumulative sum with a leading zero, NaN counted as 0 (float64)."""
    c = np.zeros(len(x) + 1)
    np.cumsum(np.nan_to_num(x.astype(np.float64)), out=c[1:])
    return c


class Coin:
    """One coin's second-by-second history with quick 'last w seconds' sums."""

    def __init__(self, series, t0, t1):
        sym = SYM_OF[series]
        self.series, self.t0, self.n = series, int(t0), int(t1 - t0)
        self.idx = stitch("idx", series, t0, t1, 1)[0].astype(np.float64)
        sp = stitch("spot", sym, t0, t1, 4)
        pp = stitch("perp", sym, t0, t1, 5)
        miss = ~np.isfinite(sp[0])          # no Binance spot (HYPE before late Sep): the futures rows stand in
        sp[0, miss] = pp[0, miss]
        sp[1, miss] = (pp[1] + pp[2])[miss]
        sp[2, miss] = pp[1, miss]
        sp[3, miss] = pp[3, miss]
        self.no_spot = miss
        self.sp, self.pp = sp, pp
        self.ls = np.log(sp[0].astype(np.float64))
        self.lp = np.log(pp[0].astype(np.float64))
        r = np.diff(self.ls, prepend=np.nan)
        self.r = r
        self.c_r2 = _cs(r * r)
        self.c_ok = _cs(np.isfinite(r).astype(np.float64))
        r60 = np.full_like(self.ls, np.nan)
        r60[60:] = self.ls[60:] - self.ls[:-60]
        self.c_r60 = _cs(r60 * r60)
        self.c_ok60 = _cs(np.isfinite(r60).astype(np.float64))
        rp = np.diff(self.lp, prepend=np.nan)
        self.c_rp2 = _cs(rp * rp)
        self.c_v, self.c_b, self.c_n = _cs(sp[1]), _cs(sp[2]), _cs(sp[3])
        self.c_pb, self.c_ps, self.c_pn = _cs(pp[1]), _cs(pp[2]), _cs(pp[3])
        self.c_sp = _cs(sp[0])                                   # for 60-second averages of spot
        self.c_spok = _cs(np.isfinite(sp[0]).astype(np.float64))
        ar = np.abs(np.nan_to_num(r))
        self.absr = ar
        self.pmax = pp[4]

    def win(self, c, i, w):
        """Sum over the w seconds ending at index i (inclusive) of a cumulative array."""
        lo = np.maximum(i + 1 - w, 0)
        return c[i + 1] - c[lo]

    def rmax(self, x, i, w):
        """Max of x over the w seconds ending at i, for many i (looped by offset, fine for w <= 300)."""
        out = np.zeros(len(i))
        for k in range(w):
            j = i - k
            out = np.maximum(out, np.where(j >= 0, np.nan_to_num(x[np.maximum(j, 0)]), 0))
        return out


def ny_minute(t):
    """Minute of the day in New York for epoch seconds t (array)."""
    off = np.where(t < NY_DST_END, 4, 5) * 3600
    return ((t - off) % DAY) // 60


def windows_list():
    """Every 15-minute window we have a result for: (series, ticker, close, strike, yes won)."""
    import kcrypto as kc
    out = []
    for s in SERIES:
        for m in kc.rjson(os.path.join(kc.CACHE, f"markets_{s}.json.gz"), []):
            if m.get("strike") and m.get("res") in ("yes", "no"):
                out.append((s, m["t"], int(m["close"]), float(m["strike"]), m["res"] == "yes"))
    return out


def grid(first=None, last=None):
    """One row per coin, window and look. Returns a dict of numpy columns. Everything in a row was visible at the
    look (with LAT seconds of delay); 'flip' is the answer: the side in front at the look did not win."""
    W = windows_list()
    t_min = min(w[2] for w in W) - 900 - 4000
    t0 = (int(first or t_min) // DAY) * DAY
    t1 = (int(last or max(w[2] for w in W)) // DAY + 1) * DAY
    btc = None
    cols = {}
    extra_f = {}
    for cur in ("BTC", "ETH"):
        p = os.path.join(DIR, f"dvol_{cur}.npz")
        if os.path.exists(p):
            with np.load(p) as z:
                extra_f[cur] = (z["t"], z["v"])
    parts = []
    for s in SERIES:
        t_s = time.time()
        C = Coin(s, t0, t1)
        if s == "KXBTC15M":
            btc = C
        ws = [w for w in W if w[0] == s and t0 + 4000 < w[2] - 900 and w[2] <= t1]
        close = np.repeat(np.array([w[2] for w in ws], dtype=np.int64), len(OFFS))
        strike = np.repeat(np.array([w[3] for w in ws]), len(OFFS))
        yes = np.repeat(np.array([w[4] for w in ws]), len(OFFS))
        left = np.tile(np.array(OFFS, dtype=np.int64), len(ws))
        t = close - left
        i = t - C.t0 - 1 - LAT                       # last 1-second row we may use
        # Binance -> Kalshi's dollar scale: ratio of the two 60-second averages, smoothed over 5 minutes
        avg60 = C.win(C.c_sp, i, 60) / np.maximum(C.win(C.c_spok, i, 60), 1)
        gap_now = avg60 / C.idx[i + 1 - 0]           # idx at second i+1 = the look's own second minus LAT
        # smoother: average of the gap at 5 points over the last 5 minutes
        g = np.zeros(len(i))
        cnt = np.zeros(len(i))
        for back in (0, 60, 120, 180, 240, 300):
            j = i - back
            a = C.win(C.c_sp, j, 60) / np.maximum(C.win(C.c_spok, j, 60), 1) / C.idx[j + 1]
            ok = np.isfinite(a)
            g += np.where(ok, a, 0)
            cnt += ok
        gap = g / np.maximum(cnt, 1)
        gap[cnt == 0] = np.nan
        ls = C.ls[i]
        d = ls - np.log(gap) - np.log(strike)        # log distance of the dollar-scale price from the line
        side = np.where(d >= 0, 1.0, -1.0)
        dist = np.abs(d)
        out = {"close": close, "left": left, "coin": np.full(len(i), SERIES.index(s)), "side": side,
               "flip": ((side > 0) != yes).astype(np.int8), "dist_bp": dist * 1e4,
               "idx_dist_bp": side * (np.log(C.idx[i + 1]) - np.log(strike)) * 1e4,
               "gap_bp": (gap - 1) * 1e4, "gap_drift_bp": (gap_now / gap - 1) * 1e4 * side}
        tau = left.astype(np.float64) + LAT
        sig = {}
        for w_ in (10, 30, 60, 300, 900, 3600):
            sig[w_] = np.sqrt(C.win(C.c_r2, i, w_) / np.maximum(C.win(C.c_ok, i, w_), 1))
        sig["m60"] = np.sqrt(C.win(C.c_r60, i, 3600) / np.maximum(C.win(C.c_ok60, i, 3600), 1) / 60)   # the bot's kind: 1-minute moves over an hour
        sig["m15"] = np.sqrt(C.win(C.c_r60, i, 900) / np.maximum(C.win(C.c_ok60, i, 900), 1) / 60)
        sig["m5"] = np.sqrt(C.win(C.c_r60, i, 300) / np.maximum(C.win(C.c_ok60, i, 300), 1) / 60)
        out["z"] = dist / (sig["m60"] * np.sqrt(tau))
        out["z_m15"] = dist / (sig["m15"] * np.sqrt(tau))
        out["z_m5"] = dist / (sig["m5"] * np.sqrt(tau))
        out["z_s300"] = dist / (sig[300] * np.sqrt(tau))
        out["z_s60"] = dist / (sig[60] * np.sqrt(tau))
        out["sig_bp"] = sig["m60"] * 1e4
        for w_ in (10, 30, 60, 300, 900):
            out[f"vr_{w_}"] = sig[w_] / sig[3600]                 # is it jumpier right now than over the last hour?
        out["vr_m5"] = sig["m5"] / sig["m60"]
        out["vr_m15"] = sig["m15"] / sig["m60"]
        out["vr_perp_60"] = np.sqrt(C.win(C.c_rp2, i, 60) / 60) / np.sqrt(C.win(C.c_rp2, i, 3600) / 3600)
        for w_ in (5, 15, 60, 180):
            out[f"mom_{w_}"] = side * (C.ls[i] - C.ls[i - w_]) / (sig["m60"] * np.sqrt(w_))     # + = moving our way
            out[f"pmom_{w_}"] = side * (C.lp[i] - C.lp[i - w_]) / (sig["m60"] * np.sqrt(w_))
        for w_ in (60, 300):
            out[f"jump_{w_}"] = C.rmax(C.absr, i, w_) / sig["m60"]   # biggest 1-second move, in typical seconds
        j600 = np.zeros(len(i))
        for back in (0, 300):
            j600 = np.maximum(j600, C.rmax(C.absr, i - back, 300))
        out["jump_600"] = j600 / sig["m60"]
        # trade flow, spot and futures
        for w_ in (10, 30, 60, 300):
            v, b = C.win(C.c_v, i, w_), C.win(C.c_b, i, w_)
            out[f"flow_{w_}"] = side * (2 * b - v) / np.maximum(v, 1e-12)
            pb, ps = C.win(C.c_pb, i, w_), C.win(C.c_ps, i, w_)
            out[f"pflow_{w_}"] = side * (pb - ps) / np.maximum(pb + ps, 1e-12)
            out[f"vburst_{w_}"] = (v / w_) / np.maximum(C.win(C.c_v, i, 3600) / 3600, 1e-12)
            out[f"pvburst_{w_}"] = ((pb + ps) / w_) / np.maximum((C.win(C.c_pb, i, 3600) + C.win(C.c_ps, i, 3600)) / 3600, 1e-12)
        out["nburst_30"] = (C.win(C.c_n, i, 30) / 30) / np.maximum(C.win(C.c_n, i, 3600) / 3600, 1e-12)
        out["pbig_60"] = C.rmax(C.pmax, i, 60) / np.maximum((C.win(C.c_pb, i, 3600) + C.win(C.c_ps, i, 3600)) / 3600, 1e-12)
        # futures against spot
        basis = C.lp - C.ls
        out["basis_bp"] = side * basis[i] * 1e4
        for w_ in (5, 30, 120):
            out[f"basis_ch_{w_}"] = side * (basis[i] - basis[i - w_]) / sig["m60"]      # + = futures moved our way first
        # the clock
        out["ny_min"] = ny_minute(t).astype(np.float64)
        out["dow"] = ((t // DAY) + 4) % 7 * 1.0                                         # 0 = Sunday ... wait: 1 Jan 1970 was a Thursday
        out["min_in_hour"] = ((t % 3600) // 60).astype(np.float64)
        # options fear index (Bitcoin's, Ethereum's own for Ethereum)
        dv = extra_f.get("ETH" if s == "KXETH15M" else "BTC")
        if dv is not None:
            k = np.searchsorted(dv[0], t - 60, side="right") - 1
            k2 = np.searchsorted(dv[0], t - 3660, side="right") - 1
            lvl = dv[1][np.maximum(k, 0)]
            imp = lvl / 100 / math_sqrt_year()
            out["dvol"] = lvl.astype(np.float64)
            out["dvol_ch"] = (lvl - dv[1][np.maximum(k2, 0)]).astype(np.float64)
            out["imp_over_real"] = imp / sig["m60"]
            out["z_imp"] = dist / (imp * np.sqrt(tau))
        # open interest (5-minute numbers, used 5 minutes late)
        p = os.path.join(DIR, f"oi_{SYM_OF[s]}.npz")
        if os.path.exists(p):
            with np.load(p) as z:
                ot, oi = z["t"], z["oi"]
            o_ = np.argsort(ot, kind="stable")          # audit fix: the daily files are not in time order, and hold a few zeros
            ot, oi = ot[o_], oi[o_]
            ot, oi = ot[oi > 0], oi[oi > 0]
            k = np.maximum(np.searchsorted(ot, t - 300, side="right") - 1, 0)
            for name, back in (("oi_ch_15", 3), ("oi_ch_60", 12)):
                out[name] = (oi[k] / oi[np.maximum(k - back, 0)] - 1) * 1e4
        fake = C.no_spot[i] | C.no_spot[np.maximum(i - 600, 0)]      # audit fix: futures standing in for spot = no real futures-vs-spot reading
        for k_ in [k_ for k_ in out if k_.startswith(("basis", "pmom", "pflow", "pvburst", "vr_perp", "jump_"))]:
            out[k_] = np.where(fake, np.nan, out[k_])
        bad = ~np.isfinite(C.idx[i + 1]) | ~np.isfinite(d)           # audit fix: no Kalshi number at the look = no row
        for k_ in ("z", "z_m15", "z_m5", "z_s300", "z_s60", "dist_bp"):
            out[k_] = np.where(bad | ~np.isfinite(out[k_]), np.nan, out[k_])
        out["_sig"] = sig["m60"]
        out["_i"] = i
        parts.append((s, C if s == "KXBTC15M" else None, out))
        # Bitcoin as the lead for the others
        if btc is not None:
            bsig = np.sqrt(btc.win(btc.c_r60, i, 3600) / np.maximum(btc.win(btc.c_ok60, i, 3600), 1) / 60)
            for w_ in (5, 15, 60):
                out[f"btc_mom_{w_}"] = side * (btc.lp[i] - btc.lp[i - w_]) / (bsig * np.sqrt(w_))
            out["btc_vr_30"] = np.sqrt(btc.win(btc.c_r2, i, 30) / 30) / np.sqrt(btc.win(btc.c_r2, i, 3600) / 3600)
            out["btc_vr_300"] = np.sqrt(btc.win(btc.c_r2, i, 300) / 300) / np.sqrt(btc.win(btc.c_r2, i, 3600) / 3600)
            out["btc_jump_300"] = btc.rmax(btc.absr, i, 300) / bsig
        print(f"grid {s}: {len(ws)} windows, {len(i)} rows ({time.time() - t_s:.0f}s)", flush=True)
        if s != "KXBTC15M":
            del C
    names = [k for k in parts[0][2] if all(k in p[2] for p in parts)]
    for k in names:
        cols[k] = np.concatenate([p[2][k] for p in parts])
    # the other coins in the same round at the same look
    key = cols["close"] * 1000 + cols["left"]
    order = np.argsort(key, kind="stable")
    ks = key[order]
    start = np.r_[0, np.flatnonzero(np.diff(ks)) + 1]
    grp = np.zeros(len(ks), dtype=np.int64)
    grp[start] = 1
    grp = np.cumsum(grp) - 1
    ng = grp[-1] + 1
    z = np.nan_to_num(cols["z"][order], nan=3.0)
    sd = cols["side"][order]
    up = np.bincount(grp, weights=(sd > 0), minlength=ng)
    cnt = np.bincount(grp, minlength=ng)
    same = np.where(sd > 0, up[grp], cnt[grp] - up[grp]) - 1
    zmin1 = np.full(ng, 99.0)
    zmin2 = np.full(ng, 99.0)
    for a in np.argsort(z, kind="stable")[::-1]:        # walk from big to small so the two smallest end up kept
        g_ = grp[a]
        zmin2[g_] = zmin1[g_]
        zmin1[g_] = z[a]
    oth_min = np.where(z <= zmin1[grp] + 1e-12, zmin2[grp], zmin1[grp])
    zsum = np.bincount(grp, weights=np.minimum(z, 6), minlength=ng)
    inv = np.empty(len(order), dtype=np.int64)
    inv[order] = np.arange(len(order))
    cols["n_same"] = same[inv].astype(np.float64)
    cols["n_coins"] = cnt[grp][inv].astype(np.float64)
    cols["oth_minz"] = oth_min[inv]
    cols["oth_meanz"] = ((zsum[grp] - np.minimum(z, 6)) / np.maximum(cnt[grp] - 1, 1))[inv]
    return cols


def math_sqrt_year():
    return float(np.sqrt(365.0 * DAY))


def save_grid(cols, name="grid"):
    os.makedirs(DIR, exist_ok=True)
    np.savez_compressed(os.path.join(ROOT, "bt_cache", f"kwarn_{name}.npz"), **{k: v.astype(np.float32) if v.dtype == np.float64 and k not in ("close",) else v for k, v in cols.items()})


def load_grid(name="grid"):
    with np.load(os.path.join(ROOT, "bt_cache", f"kwarn_{name}.npz")) as z:
        return {k: z[k] for k in z.files}


# ---------------------------------------------------------------------------------------------------------------
# The bets: every bid the plain rule would have made (kcflip.build, minute looks), joined to the table
# ---------------------------------------------------------------------------------------------------------------
BASE = ["z", "z_m15", "z_m5", "z_s300", "z_s60", "left", "dist_bp", "sig_bp", "coin", "idx_dist_bp"]     # the cushion, every way we know to measure it
META = {"close", "flip", "side", "_sig", "_i"}


def feats(cols):
    return [k for k in cols if k not in META]


def bets_table(cols):
    """kc_maker's bids from the minute history with the table's row for the same coin, window and look.
    Returns (list of bet dicts, row index into cols for each, -1 if none)."""
    import kcflip
    bets = kcflip.build()
    key = {}
    for n in range(len(cols["close"])):
        if cols["left"][n] % 60 == 0:
            key[(int(cols["coin"][n]), int(cols["close"][n]), int(cols["left"][n]))] = n
    rows = []
    for b in bets:
        rows.append(key.get((SERIES.index("KX" + b["s"] + "15M"), b["close"], 60 * b["M"]), -1))
    return bets, np.array(rows)


def fit(X, y, seed=0, rounds=400):
    import lightgbm as lgb
    m = lgb.LGBMClassifier(n_estimators=rounds, learning_rate=0.03, num_leaves=15, min_child_samples=400,
                           subsample=0.7, subsample_freq=1, colsample_bytree=0.6, reg_lambda=5.0, random_state=seed,
                           verbose=-1, n_jobs=4)
    m.fit(X, y)
    return m


def logloss(p, y):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


# ---------------------------------------------------------------------------------------------------------------
# Kalshi's real trades of the last minutes of every window, squeezed
# ---------------------------------------------------------------------------------------------------------------
TAPE_SEC = 345


def tape_one(m):
    """Trades of the last TAPE_SEC seconds of one window -> rows [seconds left, yes price in tenths of a cent,
    taker bought yes (1/0), contracts x 100], summed per second, price and side. None if Kalshi would not answer."""
    import kcrypto as kc
    import kfast
    t0, t1 = m["close"] - TAPE_SEC, m["close"]
    for path in ("/markets/trades", "/historical/trades"):
        rows, cur, ok = [], None, False
        for _ in range(80):
            p = {"ticker": m["t"], "min_ts": int(t0), "max_ts": int(t1) + 1, "limit": 1000}
            if cur:
                p["cursor"] = cur
            try:
                res = kc.get(path, p)
            except Exception as e:  # noqa
                if "429" in str(e):
                    time.sleep(2)
                    continue
                break
            got = res.get("trades") or []
            rows += got
            cur = res.get("cursor")
            if not cur or not got:
                ok = True
                break
        if ok and (rows or path == "/historical/trades"):
            agg = {}
            for r in (kfast.tape_row(x) for x in rows):
                if r and t0 - 1 <= r[0] <= t1 + 1:
                    k = (int(t1 - int(r[0])), int(round(r[1] * 1000)), int(r[2]))
                    agg[k] = agg.get(k, 0) + int(round(r[3] * 100))
            return [[a, b, c_, n] for (a, b, c_), n in sorted(agg.items(), reverse=True)]
    return [] if ok else None


def tape(days=141, series=None):
    """tape_<SERIES>_<YYYYMM>.npz: 'rows' int32 [n, 5] = close, seconds left, yes price x 1000, taker bought yes,
    contracts x 100; 'done' = closes already asked. Resumable; saves every 400 windows."""
    import kcrypto as kc
    t_end = time.time() - 120
    for s in (series or SERIES):
        ms = [m for m in kc.rjson(os.path.join(kc.CACHE, f"markets_{s}.json.gz"), []) if t_end - int(days) * DAY <= m["close"] <= t_end]
        bym = {}
        for m in ms:
            bym.setdefault(dt.datetime.fromtimestamp(m["close"], UTC).strftime("%Y%m"), []).append(m)
        for month in sorted(bym, reverse=True):
            st = mload("tape", s, month)
            rows = [st["rows"]] if "rows" in st else []
            done = set(st["done"].tolist()) if "done" in st else set()
            todo = [m for m in bym[month] if m["close"] not in done]
            t_s = time.time()
            bad = 0

            def save():
                msave("tape", s, month, {"rows": np.concatenate(rows) if rows else np.zeros((0, 5), dtype=np.int32),
                                         "done": np.array(sorted(done), dtype=np.int64)})
            for a in range(0, len(todo), 400):
                chunk = todo[a:a + 400]
                with ThreadPoolExecutor(int(os.environ.get("KC_WORKERS", "16"))) as ex:
                    got = list(ex.map(tape_one, chunk))
                for m, g in zip(chunk, got):
                    if g is None:
                        bad += 1
                        continue
                    done.add(m["close"])
                    if g:
                        x = np.array(g, dtype=np.int64)
                        rows.append(np.column_stack([np.full(len(x), m["close"] - 1_700_000_000), x]).astype(np.int32))
                save()
                print(f"  tape {s} {month}: {a + len(chunk)}/{len(todo)}, {bad} failed ({time.time() - t_s:.0f}s)", flush=True)
            if todo:
                save()


# ---------------------------------------------------------------------------------------------------------------
# The report
# ---------------------------------------------------------------------------------------------------------------
def _ts(y, m, d):
    return int(dt.datetime(y, m, d, tzinfo=UTC).timestamp())


NOV1 = _ts(2026, 11, 1)
TIERS = [
    ("What the bot knows today (Kalshi's price, the cushion, minutes left, coin)", lambda G: ["bid", "spread", "zu", "zb", "M", "coin", "left"]),
    ("+ Kalshi's own number and how the price got here", lambda G: ["zk", "bid_rise", "kvr", "led", "idx_dist_bp", "z", "dist_bp", "sig_bp", "gap_bp", "gap_drift_bp"]),
    ("+ jumpiness of the last seconds and minutes", lambda G: [f for f in G if f.startswith(("z_m", "z_s", "vr_", "jump_", "mom_"))]),
    ("+ the clock and the options fear index", lambda G: ["ny_min", "dow", "min_in_hour", "dvol", "dvol_ch", "imp_over_real", "z_imp"]),
    ("+ the other coins and Bitcoin as a lead", lambda G: [f for f in G if f.startswith(("btc_", "oth_", "n_"))]),
    ("+ who is buying and selling, futures against spot, open interest (everything)", lambda G: [f for f in G if f.startswith(("flow", "pflow", "vburst", "pvburst", "nburst", "pbig", "basis", "pmom", "oi_"))]),
]
PLAIN = {"jump_600": "biggest 1-second jump of the last 10 minutes", "imp_over_real": "options fear index against the coin's real moves",
         "btc_jump_300": "Bitcoin's biggest 1-second jump of the last 5 minutes", "vr_300": "last 5 minutes jumpier than the last hour",
         "vr_60": "last minute jumpier than the last hour", "vburst_300": "trading busier than usual (5 minutes, spot)",
         "pvburst_60": "futures trading busier than usual (1 minute)", "sig_bp": "the coin's usual move (last hour)",
         "min_in_hour": "minute of the hour", "ny_min": "New York time of day", "n_same": "how many other coins lean the same way",
         "flow_60": "buyers against sellers, spot, last minute", "pflow_60": "buyers against sellers, futures, last minute",
         "basis_ch_30": "futures moving before spot, last 30 s", "mom_15": "the coin's own move, last 15 s",
         "btc_mom_15": "Bitcoin's move, last 15 s", "oi_ch_15": "open interest change, 15 minutes"}


def money(x):
    return f"{'+' if x >= 0 else '-'}${abs(x):,.2f}"


def _bets(c, pkl=None):
    import pickle
    p = pkl or os.path.join(ROOT, "bt_cache", "kwarn_bets.pkl")
    if os.path.exists(p):
        bets, rows = pickle.load(open(p, "rb"))
    else:
        bets, rows = bets_table(c)
        pickle.dump((bets, rows), open(p, "wb"))
    keep = [k for k, (b, r) in enumerate(zip(bets, rows)) if r >= 0 and b["filled"] and b["zu"] is not None and b["zb"] is not None]
    return [bets[k] for k in keep], rows[keep]


def run():
    import lightgbm as lgb
    c = load_grid()
    G = feats(c)
    B, R = _bets(c)
    col = lambda k: np.array([np.nan if b.get(k) is None else float(b[k]) for b in B])
    K = ["bid", "spread", "zu", "zb", "zk", "bid_rise", "kvr", "led", "M"]
    X = np.column_stack([np.column_stack([col(k) for k in K]), np.column_stack([c[f][R] for f in G]).astype(np.float64)])
    names = K + G
    y = np.array([0 if b["won"] else 1 for b in B])
    price, t = col("price"), col("t")
    pnl = np.where(y == 1, -10.0, 10 * (1 - price) / price)
    zu, zb = col("zu"), col("zb")
    rule = (zu >= 2.3) & (zb >= 2.0)
    wide = (zu >= 1.5) & (zb >= 1.5)
    day = (t // DAY).astype(int)
    d0, d1 = dt.datetime.fromtimestamp(t.min(), UTC).date(), dt.datetime.fromtimestamp(t.max(), UTC).date()
    L = []
    say = L.append
    # ---- A. the odds of a flip, cushion known
    m = np.isfinite(c["z"]) & (c["z"] >= 2.3) & (c["z"] < 4) & (c["left"] % 60 == 0) & (c["left"] >= 60)
    yy, z = c["flip"][m], c["z"][m]
    key = np.digitize(z, [2.3, 2.5, 2.75, 3, 3.5]) * 10 + c["left"][m] // 60
    exp = np.zeros(len(yy))
    for k in np.unique(key):
        exp[key == k] = yy[key == k].mean()
    say("## 1. Do the readings change the odds of a late flip? Yes, the 'how jumpy is it right now' ones do")
    say("")
    say(f"Every look with a cushion of 2.3 to 4 and 1-5 minutes left: {m.sum():,} looks, {int(yy.sum())} flips (1 in {round(1 / yy.mean())}). "
        "Each reading is cut into fifths, low to high. 1.00 = as many flips as the cushion alone predicts; 2.00 = twice as many.")
    say("")
    say("| Reading | Lowest fifth | 2nd | 3rd | 4th | Highest fifth |")
    say("|---|---|---|---|---|---|")
    for f in PLAIN:
        if f not in c:
            continue
        x = c[f][m].astype(float)
        ok = np.isfinite(x)
        b = np.digitize(x, np.quantile(x[ok], [.2, .4, .6, .8]))
        r = [yy[ok & (b == k)].sum() / max(exp[ok & (b == k)].sum(), 1e-9) if (ok & (b == k)).sum() > 200 else float("nan") for k in range(5)]
        say(f"| {PLAIN[f]} | " + " | ".join("-" if not np.isfinite(v) else f"{v:.2f}" for v in r) + " |")
    say("")
    # ---- B. the same on the bot's own bids, in money
    say("## 2. But Kalshi's price already knows: on the bot's own bids every fifth earns about the same")
    say("")
    say(f"The bot's rule (cushion 2.3) on the minute history, {d0} to {d1}: {int(rule.sum()):,} filled bids, {int(y[rule].sum())} lost, "
        f"{money(pnl[rule].sum())} at $10 a bid ({money(pnl[rule].sum() / (10 * rule.sum()) * 100)} per $100). "
        "Each cell: lost bids / profit per bid in cents / average price paid. When a reading says 'danger', the price is lower, so a win pays more.")
    say("")
    for lab, sel in (("The bot's rule (cushion 2.3)", rule), ("A softer bar (cushion 1.5), more bids and more losses to look at", wide)):
        say(f"**{lab}**")
        say("")
        say("| Reading | Lowest fifth | 2nd | 3rd | 4th | Highest fifth |")
        say("|---|---|---|---|---|---|")
        for f in ("jump_600", "btc_jump_300", "imp_over_real", "vr_300", "vburst_300", "pvburst_60", "flow_60", "basis_ch_30", "ny_min"):
            x = c[f][R].astype(float)
            ok = sel & np.isfinite(x)
            b = np.digitize(x, np.quantile(x[ok], [.2, .4, .6, .8]))
            say(f"| {PLAIN[f]} | " + " | ".join(f"{int(y[ok & (b == k)].sum())} / {pnl[ok & (b == k)].mean() * 100:+.1f}c / {price[ok & (b == k)].mean() * 100:.1f}c" for k in range(5)) + " |")
        say("")
    # ---- C. models, walk-forward
    folds = [("September", _ts(2026, 9, 1), _ts(2026, 10, 1)), ("October", _ts(2026, 10, 1), NOV1), ("November on (sealed until the end)", NOV1, _ts(2027, 1, 1))]
    say("## 3. A model that weighs everything together: skipping its 'riskiest' bids loses money")
    say("")
    say("A tree model (LightGBM) learns 'will this bid lose?' from every filled bid before a month, then scores that month's bids. "
        "Each row gives it more to look at. Then the bot's own bids are ranked by the model and the riskiest 5, 10 or 20 in 100 are skipped. "
        "November was not looked at until every choice was made. $10 bids.")
    say("")
    say("| What the model may look at | Month | Bids | Lost | No skipping | Skip 5 in 100 | Skip 10 in 100 | Skip 20 in 100 |")
    say("|---|---|---|---|---|---|---|---|")
    feats_so_far, P_all = [], {}
    for tn, fn in TIERS:
        feats_so_far = feats_so_far + [f for f in fn(G) if f in names and f not in feats_so_far]
        ix = [names.index(f) for f in feats_so_far]
        P = np.full(len(y), np.nan)
        for _, a, b in folds:
            tr, te = (t < a - 900), (t >= a) & (t < b)
            if not te.any():
                continue
            ps = []
            for seed in range(3):
                mdl = lgb.LGBMClassifier(n_estimators=300, learning_rate=0.03, num_leaves=7, min_child_samples=150, subsample=0.7,
                                         subsample_freq=1, colsample_bytree=0.6, reg_lambda=10.0, random_state=seed, verbose=-1, n_jobs=4)
                mdl.fit(X[tr][:, ix], y[tr])
                ps.append(mdl.predict_proba(X[te][:, ix])[:, 1])
            P[te] = np.mean(ps, 0)
        P_all[tn] = P
        for fname, a, b in folds:
            te = (t >= a) & (t < b) & rule
            if not te.any():
                continue
            cells = []
            for q in (0.05, 0.10, 0.20):
                k = te & (P < np.quantile(P[te], 1 - q))
                cells.append(f"{money(pnl[k].sum())} ({int(y[k].sum())} lost)")
            say(f"| {tn} | {fname} | {int(te.sum()):,} | {int(y[te].sum())} | {money(pnl[te].sum())} | " + " | ".join(cells) + " |")
        print("tier done:", tn, flush=True)
    say("")
    # ---- D. the model picks the bids
    say("## 4. Letting the model pick the bids instead: no better than a plain cushion bar")
    say("")
    say("Same models, but now they choose from every bid the plain rule could make (bid when the model's own odds say the bid is worth it). September to the end, $10 bids.")
    say("")
    say("| Rule | Bids | Lost | Total | Per $100 | Worst day |")
    say("|---|---|---|---|---|---|")
    P0, P5 = P_all[TIERS[0][0]], P_all[TIERS[-1][0]]
    te = np.isfinite(P0)

    def row(lab, k):
        k = k & te
        dd = np.bincount(day[k] - day[te].min(), weights=pnl[k])
        say(f"| {lab} | {int(k.sum()):,} | {int(y[k].sum())} | {money(pnl[k].sum())} | {money(pnl[k].sum() / (10 * max(k.sum(), 1)) * 100)} | {money(dd.min())} |")
    row("No check at all (kc_maker)", te)
    row("Cushion 1.5 (kc_maker_mid's kind)", wide)
    row("Cushion 2.0", (zu >= 2) & (zb >= 2))
    row("The real bot's rule (2.3)", rule)
    for lab, P in (("what the bot knows", P0), ("everything", P5)):
        ev = (1 - P) * (1 - price) - P * price
        for mm in (0.0, 0.004, 0.008):
            row(f"Model on {lab}: bid when it expects more than {mm * 100:.1f}c a share", ev > mm)
    say("")
    # ---- E. bail-out
    import kcrypto as kc
    W = {w["t"]: w for w in kc.load_windows()}
    say("## 5. Selling a filled bet when its price drops: never better than holding")
    say("")
    say("The bot's rule, every filled bid. If at a later minute our side's price is under the line, sell at the best buy price shown (with Kalshi's fee). Kind to the idea: it sells at the price seen, with no slip.")
    say("")
    say("| Sell when our side drops under | Total at $10 bids | Sold | Of those, would have won | Would have lost |")
    say("|---|---|---|---|---|")
    RB = [b for b, r in zip(B, rule) if r]
    hold = lambda b: 10 * (1 - b["price"]) / b["price"] if b["won"] else -10.0
    say(f"| never (hold to the end) | {money(sum(hold(b) for b in RB))} | 0 | - | - |")
    for thr in (0.90, 0.80, 0.70, 0.60, 0.50, 0.30):
        tot = sold = saved = wrong = 0
        for b in RB:
            w = W[b["tk"]]
            tt = int(b["close"] - 60 * b["fill_m"])
            out = None
            while tt < b["close"]:
                r = w["c"].get(tt)
                if r:
                    bid = kc.side_view(r, b["side"])[0]
                    if bid is not None and 0 < bid < thr:
                        out = bid
                        break
                tt += 60
            if out is None:
                tot += hold(b)
                continue
            sh = 10 / b["price"]
            tot += sh * out - 10 - np.ceil(0.07 * sh * out * (1 - out) * 100) / 100
            sold += 1
            wrong += b["won"]
            saved += not b["won"]
        say(f"| {int(thr * 100)}c | {money(tot)} | {sold} | {wrong} | {saved} |")
    say("")
    return L, dict(B=B, R=R, y=y, pnl=pnl, t=t, rule=rule, P=P_all, price=price)


def tape_load(series):
    """{close: rows [seconds left, yes price x 1000, taker bought yes, contracts x 100]} from the squeezed trade lists."""
    out = {}
    for f in sorted(os.listdir(DIR)):
        if f.startswith(f"tape_{series}_") and f.endswith(".npz"):
            with np.load(os.path.join(DIR, f)) as z:
                rows = z["rows"]
            if len(rows):
                cl = rows[:, 0].astype(np.int64) + 1_700_000_000
                order = np.argsort(cl, kind="stable")
                rows, cl = rows[order], cl[order]
                cut = np.r_[0, np.flatnonzero(np.diff(cl)) + 1, len(cl)]
                for a, b in zip(cut[:-1], cut[1:]):
                    out[int(cl[a])] = rows[a:b, 1:]
    return out


def fill_delays(B, sel, need=1.0):
    """Seconds from the bid to the moment `need` contracts were sold to it or below it (None = never)."""
    tapes = {}
    out = []
    for b, s_ in zip(B, sel):
        if not s_:
            continue
        ser = "KX" + b["s"] + "15M"
        if ser not in tapes:
            tapes[ser] = tape_load(ser)
        tp = tapes[ser].get(b["close"])
        if tp is None:
            continue
        left0 = b["close"] - b["t"]
        yes = b["side"] == "yes"
        px = tp[:, 1] / 1000.0 if yes else 1 - tp[:, 1] / 1000.0
        ok = (tp[:, 0] < left0) & ((tp[:, 2] == 1) != yes) & (px <= b["price"] + 1e-9)
        if not ok.any():
            out.append((b, None))
            continue
        rows = tp[ok]
        o = np.argsort(-rows[:, 0], kind="stable")
        cum = np.cumsum(rows[o, 3]) / 100.0
        k = np.searchsorted(cum, need - 1e-9)
        out.append((b, None if k >= len(o) else float(left0 - rows[o[k], 0])))
    return out


def real_losses(c, ctx):
    """The real bot's own lost bids (release live-data, files in bt_cache/live/) against the table's readings."""
    import glob
    import gzip
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, "bt_cache", "live", "kalshi-*.jsonl.gz"))):
        rows += [json.loads(x) for x in gzip.open(f, "rt") if x.strip()]
    S = [r for r in rows if r.get("k") == "settled" and r.get("live") and (r.get("filled") or 0) > 0]
    if not S:
        return []
    lost = [r for r in S if r["pnl"] < 0]
    L = ["## 7. The real bot's own lost bids", "",
         f"Real money so far: {len(S):,} filled bids, {len(lost)} lost, {money(sum(r['pnl'] for r in S))} "
         f"({money(sum(r['pnl'] for r in S) / sum(r['fill_cost'] for r in S) * 100)} per $100). "
         "For each lost bid: where the three best 'danger' readings stood among all the looks with a cushion of 2.3+ (100 = the most dangerous).", "",
         "| Lost bid | Minutes left | Price | Biggest jump, last 10 min | Jumpier than the last hour (5 min) | Bitcoin's biggest jump, 5 min |", "|---|---|---|---|---|---|"]
    ref = np.isfinite(c["z"]) & (c["z"] >= 2.3)
    for r in lost:
        cl = int(dt.datetime.strptime(r["close"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp())
        pl = int(dt.datetime.strptime(r["placed"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp())
        k = np.flatnonzero((c["close"] == cl) & (c["coin"] == SERIES.index(r["series"])))
        if not len(k):
            L.append(f"| {r['series'][2:-3]} {r['placed'][5:16].replace('T', ' ')} UTC | {r['minutes_left']} | {r['price'] * 100:.1f}c | not in the history yet | | |")
            continue
        j = k[np.argmin(np.abs(c["left"][k] - (cl - pl)))]
        pct = lambda f: f"{100 * np.mean(c[f][ref] <= c[f][j]):.0f}" if np.isfinite(c[f][j]) else "-"
        L.append(f"| {r['series'][2:-3]} {r['placed'][5:16].replace('T', ' ')} UTC | {r['minutes_left']} | {r['price'] * 100:.1f}c | {pct('jump_600')} | {pct('vr_300')} | {pct('btc_jump_300')} |")
    L.append("")
    return L


def report():
    import exam
    c = load_grid()
    body, ctx = run()
    B, y, pnl, t, rule = ctx["B"], ctx["y"], ctx["pnl"], ctx["t"], ctx["rule"]
    L = ["# Can a warning from several exchanges save the Kalshi bid from its rare losses?", "",
         f"Generated {dt.datetime.now(UTC):%Y-%m-%dT%H:%MZ}. Paper only. Code: `kwarn.py`. Jan (2 Dec): \"research a prediction algorithm to see "
         "if we could build one that actually helps. Test however much you want.\"", "",
         "**Short answer: no.** We could build the warning, and it does see danger: when a coin has just jumped, a late flip is about twice as likely "
         "as the cushion alone says. But Kalshi's traders see the same thing, so the price of the safe side is already lower at those moments and a win "
         "pays more. Skipping the 'dangerous' bids throws away as much in wins as it saves in losses. In the sealed November test the best model "
         "skipped 1 bid in 10 and caught none of the 5 losses. Pulling a waiting bid does not work either, because the bid is filled within a few "
         "seconds, long before the price turns. Selling a filled bet when it drops is never better than holding. Two independent checkers (one tried "
         "about 16,000 skip rules, one hunted for bugs) came to the same answer. **What it changes: nothing in the real bot.**", "",
         "## What was tested", "",
         "- **History:** 13 Jul to 2 Dec 2026, all 7 coins, 94,000 windows. By the second: Kalshi's own settle number, Binance spot (price, volume, "
         "who started each trade), Binance futures (the same, from every trade), plus the options fear index (Deribit DVOL, by the minute) and futures open interest (5 minutes).",
         "- **The table:** every 15 seconds from 5.5 minutes to 45 seconds left, 1.88 million looks, about 70 readings each, all as they stood one second before the look.",
         "- **Readings, in groups:** the cushion measured five ways; how jumpy the last 10 s to 15 min were against the last hour; the biggest single-second jumps; "
         "the coin's own move and Bitcoin's move in the last 5-180 s; buyers against sellers on spot and futures; trading bursts; futures moving before spot; "
         "the other coins in the same round; the New York clock, weekday and minute of the hour; the fear index against real moves; open interest.",
         "- **Not tested:** Coinbase, Kraken and Bitstamp order books by the second (no free history exists; they are what Kalshi's number is made of, and we have that number itself), "
         "Bybit and OKX (their trade files download fine, but Binance futures already lead every other exchange and showed nothing), and the new currency and metal windows (no outside second-by-second prices).", ""]
    L += body
    # ---- fill timing from the squeezed trade lists
    have = [f for f in os.listdir(DIR) if f.startswith("tape_")]
    if have:
        L += ["## 6. Pulling a waiting bid: there is nothing to pull, the bid is filled within a few seconds", ""]
        wide = np.array([b["zu"] >= 1.5 and b["zb"] >= 1.5 for b in B])
        rows = []
        for lab, sel in (("The bot's rule (cushion 2.3)", rule), ("Cushion 1.5", wide), ("Every bid of the plain rule", np.ones(len(B), bool))):
            for need in (1.0, 50.0):
                fd = fill_delays(B, sel, need)
                for name, grp in (("won", [d for b, d in fd if b["won"]]), ("lost", [d for b, d in fd if not b["won"]])):
                    hit = np.array([d for d in grp if d is not None])
                    if len(grp):
                        rows.append(f"| {lab} | {int(need)} | {name} | {len(grp):,} | {100 * len(hit) / len(grp):.0f} in 100 | "
                                    + (f"{np.median(hit):.0f} s | {np.quantile(hit, 0.9):.0f} s |" if len(hit) else "- | - |"))
        fd = fill_delays(B, np.ones(len(B), bool), 1.0)
        ts_ = [b["t"] for b, _ in fd]
        L += [f"Kalshi's real trade lists by the second, {dt.datetime.fromtimestamp(min(ts_), UTC):%d %b} to {dt.datetime.fromtimestamp(max(ts_), UTC):%d %b}. "
              "For each paper bid: seconds until someone sold that many contracts at our price or lower (whole seconds, so read 3 s as '1 to 3').", "",
              "| Bids | Contracts sold to us | Ended | Bids | Got hit | Half were hit within | 9 in 10 within |", "|---|---|---|---|---|---|---|"] + rows + [""]
        L += ["An independent check on 17-24 Nov (2,109 bids, 44 lost) found the same: half the bids were hit within 1 second, winners and losers alike, "
              "and for the losers the first 10c drop in price came a typical 39 seconds after the bid. The fill came before the drop in 44 of 44.", ""]
    L += real_losses(c, ctx)
    L += ["## 8. Two independent checkers", "",
          "- **'Try to beat it'** (July to October only): about 16,600 versions. Single readings with a cut-off (2,880), hand-made flags and pairs of flags "
          "(data-release times, top of the hour, weekday, coin, falling bid, round danger, Bitcoin jump, jump and volume bursts, strike crossings; 12,988), "
          "and models. One skip rule survived both halves ('skip weekday windows closing 09:30-10:00 New York', +$7), and it is noise: three of its four early losses are one morning. "
          "The only thing that made more dollars was bidding more often with the same cushion (checking again every minute), which the real bot already does by looking every 15 seconds.",
          "- **Bug hunt:** rebuilt 368 random rows from the raw files, all matched. Clocks line up to the second, Kalshi's number reproduces every result on the 6 coins checked, no reading peeks ahead. "
          "One real bug: the open-interest readings were scrambled (fixed, re-run, still nothing). The test can see real signal: the jump reading doubles the flip odds in both builds.", "",
          "## 9. What the pros use, and why it does not help us here", "",
          "- Kalshi settles on a CF Benchmarks index built from the order books of Coinbase, Kraken, Bitstamp, Gemini, LMAX and a few more. No Binance, no futures.",
          "- Binance futures lead the other exchanges by about 0.3 to 2 seconds. Nothing leads by more today. Our bid is filled within a few seconds and we look every 15, so a 1-second head start can't save it.",
          "- 'Who is buying' signals (order flow, book imbalance) work for a tenth of a second and are gone by 30 seconds. Our tables agree: every fifth looks the same.",
          "- What does predict minutes ahead is jumpiness: jumps come in bunches, and some clock times are wild (US data at 08:30 New York, the Fed at 14:00). True in our data too, but it is exactly what Kalshi's price already carries.",
          "- Funding rates, open interest and liquidation counts warn hours ahead at best, not minutes.",
          "- Sources: CF Benchmarks methodology (docs.cfbenchmarks.com), Alexander et al. 2026 on price discovery, arXiv 2607.09426 and 2109.12142 on clock effects, arXiv 2607.27070 on cascades.", "",
          "## 10. What it would change", "",
          "- **Real bot: nothing.** No skip, no pull, no bail-out.",
          "- **Ceiling of the idea:** $0 a day. A perfect warning would be worth about 40 cents of every dollar the bot makes (losses eat that much), but no reading gets any of it after the price is counted.",
          "- **One old finding showed up again:** a softer cushion bar (1.5 instead of 2.3) made about twice the dollars on this history with a similar worst day. "
          "That is `kc_maker_mid`'s test (26 Nov), already running on paper. Not a new result and not part of this yes/no.",
          "- **The speed box is not needed for this.** Its last upload was 2 Dec 05:44 UTC, so it may have stopped on its own.", ""]
    # ---- the exam, for the list of everything tried
    P = ctx["P"][TIERS[-1][0]]
    te = np.isfinite(P) & rule
    k = te & (P < np.quantile(P[te], 0.9))
    bets = [{"cost": 10.0, "pay": 10.0 + float(pnl[i]), "t": float(t[i]), "ev": B[i]["tk"]} for i in np.flatnonzero(k)]
    card = exam.score(bets, "kc_maker_safe_usd minus the warning model's riskiest 1 in 10 (kwarn)", tries=16700, src="kwarn.py report", status="dropped: the skip costs money (see note), the plain rule stays",
                      note=f"2 Dec, late-swing warning from several exchanges. Sep-24 Nov: {money(pnl[k].sum())} with the skip against "
                           f"{money(pnl[te].sum())} without ({int(y[k].sum())} vs {int(y[te].sum())} lost). The skip costs money: dropped, the plain rule stays.")
    L += ["## Exam line", "", f"- The bot's rule with the model's riskiest 1 in 10 skipped: {json.dumps(card, default=str)[:500]}", ""]
    open(os.path.join(ROOT, "backtest", "kwarn.md"), "w").write("\n".join(L))
    print("wrote backtest/kwarn.md")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "src"
    args = sys.argv[2:]
    n = int(args[0]) if args and args[0].isdigit() else 140
    names = [a.upper() for a in args[1:]] or None
    if cmd == "src":
        src()
    elif cmd == "idx":
        idx(n, names)
    elif cmd == "spot":
        spot(n, names)
    elif cmd == "perp":
        perp(n, names)
    elif cmd == "extra":
        extra(n)
    elif cmd == "tape":
        import subprocess
        subprocess.run([sys.executable, os.path.join(ROOT, "store.py"), "pull", "bt_cache/kc"])
        tape(n, names)
    elif cmd == "report":
        report()
    elif cmd == "grid":
        save_grid(grid())
    else:
        print(__doc__)
