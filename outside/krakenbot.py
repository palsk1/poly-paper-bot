#!/usr/bin/env python3
"""Crypto bot ideas on Kraken's price bets (perps), history test (6 Dec 2026, Jan: "Run some tests").

Plan and rules written down first: backtest/kraken_plan.md, backtest/kraken_prereg.md.
Run on Actions with probe out_krakenbot_<mode> (Kraken answers there, not from Claude's workspace):

  fetch            everything below in one go
  raw              our own files: 1h candles + hourly holding fees (funding) of every Kraken linear perp since
                   2023 -> bt_cache/out_krakenbot/{inst,funding,candles_<n>}.json.gz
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


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "fetch"
    if mode in ("raw", "fetch"):
        raw()
    if mode in ("dl", "fetch"):
        dl()
