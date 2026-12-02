"""Does bidding sooner get the real Kalshi bid more of the safe fills? (3 Dec 2026, Jan: "Can you backtest this now?")

The real bot (live/kalshi_live.py, rule kc_maker_safe_usd, cushion 2.3) looks every 15 s and leaves its bid where it
put it. About 1 in 4 of its bids is never bought, and every one of those would have won. This replays the same bid
on the speed box's second-by-second Kalshi books (release `speed-data`, lines kw / kb, Binance lines bn / ax) with
Kalshi's whole trade lists, at different looking speeds and with a "move the bid up" rule.

  python3 kfirst.py fetch [YYYY-MM-DD]     trade lists of every 15-minute crypto window since that day (default
                                           2026-11-25) into bt_cache/nf/kfirst/ (probe: nfx_kfirst_fetch); resumable
  python3 kfirst.py extract <speed files>  the Kalshi + Binance lines of the speed box logs -> bt_cache/kfirst_box.pkl
  python3 kfirst.py report [nolog]         the replay, writes backtest/kfirst.md

Needs no key. Standard library only.
"""
import bisect
import collections
import datetime as dt
import gzip
import json
import math
import os
import pickle
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(ROOT, "bt_cache", "nf", "kfirst")
BOX = os.path.join(ROOT, "bt_cache", "kfirst_box.pkl")
UTC = dt.timezone.utc
SERIES = {"KXBTC15M": "BTC", "KXETH15M": "ETH", "KXSOL15M": "SOL", "KXXRP15M": "XRP", "KXDOGE15M": "DOGE",
          "KXBNB15M": "BNB", "KXHYPE15M": "HYPE"}
TAPE_SEC = 450           # trades of the last 7.5 minutes of a window (the box reads the book every second from 7 min)
FROM = "2026-11-25"      # the box logs Kalshi books since 25 Nov


# ================================================================ fetch (GitHub runner: Kalshi is not reachable from the workspace)

def _tape(m):
    """Every trade of the last TAPE_SEC seconds of one window -> [[epoch seconds, yes price, taker bought yes, contracts]]."""
    import kcrypto as kc
    import kfast
    t0, t1 = m["close"] - TAPE_SEC, m["close"]
    for path in ("/markets/trades", "/historical/trades"):
        rows, cur, ok = [], None, False
        for _ in range(120):
            p = {"ticker": m["t"], "min_ts": int(t0), "max_ts": int(t1) + 1, "limit": 1000}
            if cur:
                p["cursor"] = cur
            try:
                res = kc.get(path, p)
            except Exception:  # noqa: BLE001
                break
            got = res.get("trades") or []
            rows += got
            cur = res.get("cursor")
            if not cur or not got:
                ok = True
                break
        if ok and (rows or path == "/historical/trades"):
            out = [r for r in (kfast.tape_row(x) for x in rows) if r and t0 - 1 <= r[0] <= t1 + 1]
            return sorted(out)
    return [] if ok else None


def _tfile(s):
    return os.path.join(DIR, f"tape_{s}.json.gz")


def fetch(day=FROM, series=None, budget_s=250 * 60):
    """Never fails the run: what could not be read is printed and left for the next run."""
    import kcrypto as kc
    t_start = time.time()
    t0 = int(dt.datetime.strptime(day, "%Y-%m-%d").replace(tzinfo=UTC).timestamp())
    t1 = int(time.time()) - 300
    os.makedirs(DIR, exist_ok=True)
    for s in (series or SERIES):
        try:
            ms = kc.list_markets(s, t0, t1)
        except Exception as e:  # noqa: BLE001
            print(f"{s}: market list failed: {e}", flush=True)
            continue
        st = kc.rjson(_tfile(s), {}) or {}
        todo = [m for m in ms if m["t"] not in st]
        print(f"{s}: {len(ms)} windows, {len(todo)} to fetch", flush=True)
        bad = 0
        for a in range(0, len(todo), 200):
            if time.time() - t_start > budget_s:
                print("time budget used up, run again to continue", flush=True)
                return
            chunk = todo[a:a + 200]
            with ThreadPoolExecutor(int(os.environ.get("KC_WORKERS", "8"))) as ex:
                got = list(ex.map(_tape, chunk))
            for m, g in zip(chunk, got):
                if g is None:
                    bad += 1
                    continue
                st[m["t"]] = {"close": m["close"], "open": m["open"], "strike": m["strike"], "res": m["res"], "rows": g}
            kc.wjson(_tfile(s), st)
            print(f"  {s}: {a + len(chunk)}/{len(todo)}, {bad} failed ({time.time() - t_start:.0f}s)", flush=True)


def tapes():
    """{ticker: {close, open, strike, res, rows}} of everything fetched."""
    out = {}
    for s in SERIES:
        if os.path.exists(_tfile(s)):
            with gzip.open(_tfile(s), "rt") as fh:
                out.update(json.load(fh))
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    args = sys.argv[2:]
    if cmd == "fetch":
        try:
            fetch(*(args[:1] or [FROM]))
        except Exception as e:  # noqa: BLE001
            print(f"fetch stopped: {type(e).__name__}: {e}", flush=True)
    else:
        print(__doc__)
