#!/usr/bin/env python3
"""0DTE options momentum claim (Reddit, Jan 18 Dec 2026): research only, no track.

Claim: buy same-day (0DTE) options on SPX/QQQ and hot chip stocks (NVDA, AMD, MU, TSLA) in the morning
(9:30-11:00 New York) and at the very end (15:50-15:59), following MACD / RSI / VWAP momentum, sell early,
risk ~5% of the account. Author gives no levels or stops.

    python3 outside/odte.py src            # which free sources GitHub Actions can read (probe out_odte_src)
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


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "src"
    {"src": src, "peek": peek, "fetch": fetch}[cmd](*sys.argv[2:])
