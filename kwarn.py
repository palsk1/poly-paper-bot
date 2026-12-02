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
            raw = np.genfromtxt(io.BytesIO(z.read(z.namelist()[0])), delimiter=",", usecols=(0, 4, 5, 8, 9))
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
    else:
        print(__doc__)
