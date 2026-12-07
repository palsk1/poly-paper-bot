#!/usr/bin/env python3
"""Small metals further back (7 Dec 2026, Jan: "Check with more backtesting. Further back").

Kalshi's metal 15-minute rounds only exist since mid-September, but they settle on Pyth's public price feeds, which go
back much further. This downloads Pyth's 1-minute bars (Benchmarks API, no key) and replays the kc_maker_fxmetal CUSHION
rule on made-up 15-minute rounds (start price = the price at the start, like Kalshi's strike): from 5 to 1 minutes left,
the first minute where the price sits 2.3+ usual moves (last hour's 1-minute moves, like kdocs.zk_minute) from the start
price, "bet" that side; did the round flip? No Kalshi prices exist before September, so this counts flips only: the
bid at 95-99c breaks even at about 2-3 flips in 100.

PAPER ONLY. Reads public prices, never trades.

    python3 pythmetal.py search            # probe nfx_pythmetal_search: which Pyth symbols exist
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


def get(path, q):
    url = f"{BASE}/{path}?{urllib.parse.urlencode(q)}"
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "paper-research/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read())
        except Exception as e:
            if i == 4:
                print(f"  failed {url[:120]}: {e}", flush=True)
                return None
            time.sleep(2 + 3 * i)


def search(arg=None):
    for q in ("copper", "platinum", "palladium", "gold", "silver", "XAU", "XAG", "CU"):
        res = get("search", {"query": q, "limit": 30}) or []
        print(f"== {q}")
        for x in res[:30]:
            print("  ", x.get("symbol"), "|", x.get("description"), "|", x.get("type"))
    for name, s in SYMS.items():
        r = get("history", {"symbol": s, "resolution": "1", "from": int(time.time()) - 7200, "to": int(time.time())})
        print(name, s, (r or {}).get("s"), len((r or {}).get("t") or []))
        r = get("history", {"symbol": s, "resolution": "1", "from": 1735776000, "to": 1735776000 + 7200})
        print("   Jan 2025:", (r or {}).get("s"), len((r or {}).get("t") or []))


def path(name):
    return os.path.join(CACHE, f"min_{name}.json.gz")


def load_bars(name):
    p = path(name)
    if not os.path.exists(p):
        return {}
    return {int(k): v for k, v in json.load(gzip.open(p, "rt")).items()}


def fetch(arg=None):
    os.makedirs(CACHE, exist_ok=True)
    start = dt.datetime.strptime(arg or "20250101", "%Y%m%d").replace(tzinfo=UTC)
    names = sys.argv[3].split(",") if len(sys.argv) > 3 else list(SYMS)
    end = int(time.time()) - 600
    for name in names:
        s = SYMS[name]
        bars = load_bars(name)
        t0 = time.time()
        day = int(start.timestamp())
        got = 0
        while day < end:
            hi = min(day + 86400, end)
            if hi < end - 86400 and any(k in bars for k in range(day, hi, 60)):
                day = hi
                continue
            r = get("history", {"symbol": s, "resolution": "1", "from": day, "to": hi})
            if r and r.get("s") == "ok":
                for t, c in zip(r.get("t") or [], r.get("c") or []):
                    bars[int(t)] = c
                    got += 1
            day = hi
            if (day // 86400) % 30 == 0:
                print(f"  {name}: up to {dt.datetime.fromtimestamp(day, UTC):%Y-%m-%d}, {len(bars):,} bars ({time.time() - t0:.0f}s)", flush=True)
                json.dump({str(k): v for k, v in bars.items()}, gzip.open(path(name), "wt"))
        json.dump({str(k): v for k, v in bars.items()}, gzip.open(path(name), "wt"))
        ks = sorted(bars)
        print(f"{name} ({s}): {len(bars):,} 1-minute bars, {dt.datetime.fromtimestamp(ks[0], UTC) if ks else '-'} to "
              f"{dt.datetime.fromtimestamp(ks[-1], UTC) if ks else '-'}, +{got:,} this run ({time.time() - t0:.0f}s)", flush=True)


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
    for name in SYMS:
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
        P("Kalshi's real result vs Pyth's made-up round (start price and end price from Pyth):")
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
    os.makedirs(CACHE, exist_ok=True)
    with open(os.path.join(CACHE, "run.txt"), "w") as fh:
        fh.write("\n".join(L) + "\n")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "search"
    arg = sys.argv[2] if len(sys.argv) > 2 else None
    {"search": search, "fetch": fetch, "run": run}[cmd](arg)
