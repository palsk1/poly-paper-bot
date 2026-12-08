"""Nasdaq "noise-filtered intraday trend" strategy check (8 Dec 2026, Jan: "check this").

A forum post ("The Strategy I Couldn't Break") claims a 5-minute trend rule on the Nasdaq 100 price bet (CFD)
keeps making money. It borrows the "noise boundary" of Zarattini, Aziz & Barbon, "Beat the Market" (2024).
This file gets the prices and replays both the paper's rule and the post's rule with real buy/sell gaps.

    python3 outside/nastrend.py fetch [first_year]   # probe out_nastrend_fetch: Dukascopy 1-minute BID and ASK candles
                                                     #   of the Nasdaq 100 and S&P 500 price bets -> bt_cache/out_nastrend/
    python3 outside/nastrend.py run                  # the tests (needs `store.py pull bt_cache/out_nastrend`); prints the report
    python3 outside/nastrend.py selftest             # offline checks of the indicator code

Rules were written down before the first run: backtest/nastrend_prereg.md. Report: backtest/nastrend.md.
Paper only, research only: nothing here places an order.
"""
import datetime as dt
import lzma
import os
import struct
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np

UTC = dt.timezone.utc
DIR = "bt_cache/out_nastrend"
DUKA = "https://datafeed.dukascopy.com/datafeed/{sym}/{y}/{m:02d}/{d:02d}/{side}_candles_min_1.bi5"
SYMS = {"nas": "USATECHIDXUSD", "spx": "USA500IDXUSD"}
POINT = 1000.0          # Dukascopy index prices come as whole thousandths of an index point


def P(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ fetch
def duka_day(sym, side, day):
    """One UTC day of 1-minute candles -> array rows (t, open, high, low, close, volume); None = failed, [] = no data."""
    url = DUKA.format(sym=sym, side=side, y=day.year, m=day.month - 1, d=day.day)
    raw = None
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return []
            time.sleep(2 + 4 * i)
        except Exception:
            time.sleep(2 + 4 * i)
    if raw is None:
        return None
    if not raw:
        return []
    try:
        data = lzma.decompress(raw)
    except Exception:
        return None
    t0 = int(dt.datetime(day.year, day.month, day.day, tzinfo=UTC).timestamp())
    out = []
    for j in range(0, len(data) - 23, 24):
        t, o, c, lo, hi, v = struct.unpack(">5if", data[j:j + 24])
        if v > 0:                                   # closed-market minutes come as flat candles with no volume
            out.append((t0 + t, o, hi, lo, c, v))
    return out


def fetch(first_year=2012):
    os.makedirs(DIR, exist_ok=True)
    today = dt.datetime.now(UTC).date()
    for key, sym in SYMS.items():
        for year in range(first_year, today.year + 1):
            for side in ("BID", "ASK"):
                path = f"{DIR}/{key}_{side.lower()}_{year}.npz"
                if os.path.exists(path) and year < today.year:
                    continue
                days = []
                d = dt.date(year, 1, 1)
                while d.year == year and d < today:
                    if d.weekday() != 5:            # no Saturdays
                        days.append(d)
                    d += dt.timedelta(days=1)
                with ThreadPoolExecutor(6) as ex:
                    res = list(ex.map(lambda x: duka_day(sym, side, x), days))
                bad = sum(1 for r in res if r is None)
                rows = [x for r in res if r for x in r]
                if not rows:
                    P(f"{key} {side} {year}: no data ({bad} failed days)")
                    continue
                a = np.array(rows, dtype=np.float64)
                np.savez_compressed(path, t=a[:, 0].astype(np.int64), o=a[:, 1].astype(np.int32), h=a[:, 2].astype(np.int32),
                                    l=a[:, 3].astype(np.int32), c=a[:, 4].astype(np.int32), v=a[:, 5].astype(np.float32))
                P(f"{key} {side} {year}: {len(rows):,} minutes, {sum(1 for r in res if r)} days with data, {bad} failed days, "
                  f"{os.path.getsize(path) / 1e6:.1f} MB")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "fetch":
        fetch(int(sys.argv[2]) if len(sys.argv) > 2 else 2012)
    else:
        import nastrend_run
        getattr(nastrend_run, cmd)(*sys.argv[2:])
