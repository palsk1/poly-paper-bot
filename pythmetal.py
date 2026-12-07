#!/usr/bin/env python3
"""Small metals further back (7 Dec 2026, Jan: "Check with more backtesting. Further back").

Kalshi's metal 15-minute rounds only exist since mid-September. Kalshi settles them on Pyth, whose free history API was
retired on 26 Aug 2026 (it now needs a paid key), so this downloads Dukascopy's free 1-minute bid candles (no key) and replays the kc_maker_fxmetal CUSHION
rule on made-up 15-minute rounds (start price = the price at the start, like Kalshi's strike): from 5 to 1 minutes left,
the first minute where the price sits 2.3+ usual moves (last hour's 1-minute moves, like kdocs.zk_minute) from the start
price, "bet" that side; did the round flip? No Kalshi prices exist before September, so this counts flips only: the
bid at 95-99c breaks even at about 2-3 flips in 100.

PAPER ONLY. Reads public prices, never trades.

    python3 pythmetal.py search            # probe nfx_pythmetal_search: which Dukascopy names have data
    python3 pythmetal.py fetch [YYYYMMDD]  # probe nfx_pythmetal_fetch_20250101: 1-minute bars -> bt_cache/nf/pyth/
    python3 pythmetal.py run               # flips per metal, by month; checks itself against the Kalshi months
"""
import collections
import datetime as dt
import gzip
import json
import math
import os
import sys
import time
import urllib.parse
import urllib.request

UTC = dt.timezone.utc
ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, "bt_cache", "nf", "pyth")
BASE = "https://benchmarks.pyth.network/v1/shims/tradingview"
SYMS = {"Copper": "Commodities.Index.CU/USD", "Platinum": "Metal.XPT/USD", "Palladium": "Metal.XPD/USD",
        "Gold": "Metal.Index.1OZGOLD/USD", "Silver": "Metal.XAG/USD"}
KALSHI = {"Copper": "KXCOPPER15M", "Platinum": "KXPLATINUM15M", "Palladium": "KXPALLADIUM15M", "Gold": "KXGOLD15M",
          "Silver": "KXSILVER15M"}
BAR = 2.3
T_GO = time.time()


DUKA = "https://datafeed.dukascopy.com/datafeed/{sym}/{y}/{m:02d}/{d:02d}/BID_candles_min_1.bi5"
DSYMS = {"Copper": ["COPPERCMDUSD"], "Platinum": ["XPTCMDUSD"], "Palladium": ["XPDCMDUSD"],
         "Gold": ["XAUUSD"], "Silver": ["XAGUSD"]}


def duka_day(sym, day):
    """One UTC day of Dukascopy 1-minute bid candles: {unix second of the bar start: close}. None = failed, {} = no data.
    Prices come as whole numbers of an unknown point size; the flip test only uses ratios, so the scale doesn't matter."""
    import lzma
    import struct
    d = dt.datetime.fromtimestamp(day, UTC)
    url = DUKA.format(sym=sym, y=d.year, m=d.month - 1, d=d.day)
    for i in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {}
            time.sleep(2 + 3 * i)
        except Exception:
            time.sleep(2 + 3 * i)
    else:
        return None
    if not raw:
        return {}
    try:
        data = lzma.decompress(raw)
    except Exception:
        return {}
    out = {}
    for j in range(0, len(data) - 23, 24):
        t, o, c, lo, hi, v = struct.unpack(">5if", data[j:j + 24])
        out[day + t] = c
    return out


def search(arg=None):
    day = int(dt.datetime(2026, 11, 3, tzinfo=UTC).timestamp())
    for name, syms in DSYMS.items():
        for s in syms:
            r = duka_day(s, day)
            old = duka_day(s, int(dt.datetime(2024, 1, 9, tzinfo=UTC).timestamp()))
            print(f"{name} {s}: 3 Nov 2026 {None if r is None else len(r)} bars, 9 Jan 2024 {None if old is None else len(old)} bars", flush=True)


def path(name):
    return os.path.join(CACHE, f"min_{name}.json.gz")


def load_bars(name):
    p = path(name)
    if not os.path.exists(p):
        return {}
    return {int(k): v for k, v in json.load(gzip.open(p, "rt")).items()}


def fetch(arg=None):
    """fetch YYYYMMDD [Name=SYM,...]: every day from the date to yesterday, 4 at a time, resumable."""
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(CACHE, exist_ok=True)
    start = int(dt.datetime.strptime(arg or "20250101", "%Y%m%d").replace(tzinfo=UTC).timestamp())
    pick = dict(x.split("=") for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else {k: v[0] for k, v in DSYMS.items()}
    end = (int(time.time()) // 86400) * 86400
    for name, sym in pick.items():
        t0 = time.time()
        bars = load_bars(name)
        have = {k // 86400 * 86400 for k in bars}
        days = [d for d in range(start, end, 86400) if d not in have and dt.datetime.fromtimestamp(d, UTC).weekday() != 5]
        bad = 0
        with ThreadPoolExecutor(4) as ex:
            for c0 in range(0, len(days), 60):
                part = days[c0:c0 + 60]
                for d, r in zip(part, ex.map(lambda d: duka_day(sym, d), part)):
                    if r is None:
                        bad += 1
                    else:
                        bars.update(r)
                json.dump({str(k): v for k, v in bars.items()}, gzip.open(path(name), "wt"))
                print(f"  {name}: {c0 + len(part)}/{len(days)} days ({time.time() - t0:.0f}s)", flush=True)
                if time.time() - T_GO > 240 * 60:     # stop well before the probe's 280-minute kill, which skips the store push
                    print("  time budget used up; run again to continue", flush=True)
                    break
        ks = sorted(bars)
        print(f"{name} ({sym}): {len(bars):,} 1-minute bars, {dt.datetime.fromtimestamp(ks[0], UTC) if ks else '-'} to "
              f"{dt.datetime.fromtimestamp(ks[-1], UTC) if ks else '-'}, {bad} days failed ({time.time() - t0:.0f}s)", flush=True)


def price_at(bars, t):
    """Price at second t = close of the 1-minute bar that started at t-60."""
    return bars.get(t - 60)


def rounds(bars, bar=BAR, mins=(5, 4, 3, 2, 1)):
    """Made-up 15-minute rounds on :00 :15 :30 :45. One signal a round at most."""
    out = []
    if not bars:
        return out
    lo, hi = min(bars), max(bars)
    o = (lo // 900 + 5) * 900
    while o + 900 <= hi:
        c = o + 900
        k, end = price_at(bars, o), price_at(bars, c)
        if k is None or end is None or end == k:
            o += 900
            continue
        for m in mins:
            t = c - 60 * m
            px = price_at(bars, t)
            if px is None:
                continue
            rets = []
            for i in range(60):
                a, b = price_at(bars, t - 60 * (i + 1)), price_at(bars, t - 60 * i)
                if a and b:
                    rets.append(math.log(b / a))
            if len(rets) < 30:
                continue
            sd = math.sqrt(sum(r * r for r in rets) / len(rets)) * px * math.sqrt(m)
            if sd <= 0:
                continue
            z = (px - k) / sd
            if abs(z) >= bar:
                side = 1 if z > 0 else -1
                out.append({"t": t, "close": c, "m": m, "z": abs(z), "lost": (end - k) * side < 0})
                break
        o += 900
    return out


def run(arg=None):
    sys.path.insert(0, ROOT)
    L = []

    def P(*a):
        line = " ".join(str(x) for x in a)
        print(line, flush=True)
        L.append(line)
    allr = {}
    for name in DSYMS:
        bars = load_bars(name)
        if not bars:
            P(f"{name}: no data")
            continue
        allr[name] = rounds(bars)
    months = sorted({dt.datetime.fromtimestamp(r["t"], UTC).strftime("%Y-%m") for rs in allr.values() for r in rs})
    P("Flips per 100 signals (cushion 2.3, first minute from 5 to 1 left), by month. Signals in brackets.\n")
    P("| Month | " + " | ".join(allr) + " |")
    P("|---|" + "---|" * len(allr))
    for mo in months:
        cells = []
        for name, rs in allr.items():
            g = [r for r in rs if dt.datetime.fromtimestamp(r["t"], UTC).strftime("%Y-%m") == mo]
            cells.append(f"{sum(r['lost'] for r in g) / len(g) * 100:.1f} ({len(g)})" if g else "-")
        P(f"| {mo} | " + " | ".join(cells) + " |")
    P("")
    cut = int(dt.datetime(2026, 9, 19, tzinfo=UTC).timestamp())
    P("| Metal | Before 19 Sep 2026: signals / flips / per 100 | Since 19 Sep: signals / flips / per 100 | Months worse than 2.5 per 100 |")
    P("|---|---|---|---|")
    for name, rs in allr.items():
        a = [r for r in rs if r["t"] < cut]
        b = [r for r in rs if r["t"] >= cut]
        bym = collections.defaultdict(list)
        for r in a:
            bym[dt.datetime.fromtimestamp(r["t"], UTC).strftime("%Y-%m")].append(r["lost"])
        bad = sum(1 for v in bym.values() if len(v) >= 50 and sum(v) / len(v) > 0.025)
        P(f"| {name} | {len(a):,} / {sum(r['lost'] for r in a)} / {sum(r['lost'] for r in a) / max(1, len(a)) * 100:.2f} | "
          f"{len(b):,} / {sum(r['lost'] for r in b)} / {sum(r['lost'] for r in b) / max(1, len(b)) * 100:.2f} | "
          f"{bad} of {sum(1 for v in bym.values() if len(v) >= 50)} |")
    # self-check: on the Kalshi months, does Pyth say the same flips as Kalshi's own number?
    try:
        import k15x
        import k15x
        P("")
        P("Kalshi's real result vs Pyth's made-up round (start price and end price from Dukascopy):")
        for name, s in KALSHI.items():
            bars = load_bars(name)
            if not bars:
                continue
            agree = n = 0
            for w in k15x.load(s):
                k, e = price_at(bars, w["close"] - 900), price_at(bars, w["close"])
                if k is None or e is None or e == k:
                    continue
                n += 1
                agree += ((e > k) == (w["res"] == "yes"))
            P(f"- {name}: same result in {agree} of {n} rounds")
    except Exception as e:
        P(f"(self-check skipped: {e})")
    # rough money: each metal's average price paid on Kalshi (19 Sep on, the fxmetal replay), applied to the flip rate
    try:
        import k15x
        P("\nRough money at $10 bids, using each metal's average price on Kalshi since 19 Sep (bets per month = signals x "
          "the share of Kalshi signals that really got filled):\n")
        P("| Metal | Average price paid on Kalshi | Break-even flips per 100 | Flips per 100, before 19 Sep | Rough $ per 100 bets, before 19 Sep |")
        P("|---|---|---|---|---|")
        for name, s in KALSHI.items():
            if name not in allr:
                continue
            bs, rs = k15x._bets_rows(k15x.load(s))
            if not bs:
                continue
            avg = sum(b["price"] for b in bs) / len(bs)
            a = [r for r in allr[name] if r["t"] < cut]
            f = sum(r["lost"] for r in a) / max(1, len(a))
            per = (10 / avg * (1 - f) - 10) * 100
            P(f"| {name} | {avg * 100:.1f}c | {(1 - avg) * 100:.1f} | {f * 100:.2f} | {'+' if per >= 0 else '-'}${abs(per):.0f} |")
    except Exception as e:
        P(f"(money skipped: {e})")
    os.makedirs(CACHE, exist_ok=True)
    with open(os.path.join(CACHE, "run.txt"), "w") as fh:
        fh.write("\n".join(L) + "\n")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "search"
    arg = sys.argv[2] if len(sys.argv) > 2 else None
    {"search": search, "fetch": fetch, "run": run}[cmd](arg)
