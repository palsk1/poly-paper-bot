#!/usr/bin/env python3
"""News vs the live bots' flips (16 Dec 2026, Jan: "research this year's news and compare them to market effects in
both areas the live bots works in to find pattern behaviour and to improve our warning system").

PAPER ONLY, local, no network. Needs:
    python3 store.py pull bt_cache/nf/seas bt_cache/nf/pyth bt_cache/nf/news

Data:
  - News: FXStreet's calendar (newscal.py fetch), high + medium impact, exact UTC time, actual vs forecast.
  - Crypto: Binance 1-minute closes (seasonal.py's cache) for BTC ETH SOL XRP DOGE BNB.
  - Currencies, gold, silver: Dukascopy 1-minute closes (pythmetal.py fetch) for EURUSD GBPUSD USDJPY USDCAD AUDUSD
    XAUUSD XAGUSD.
Made-up 15-minute rounds on the quarter hour (start price = close of the minute before, like Kalshi). At each whole
minute with 5 down to 2 (fx / metals; the live fx bot never bids in the last 1.5 minutes) or 5 down to 1 (crypto)
minutes left: the live bots' cushion (distance / (last hour's 1-minute moves x price x sqrt(minutes left))). The first
look at 2.3+ is a "signal" (where the bot would bid); a "flip" is a signal whose round still ends on the other side
(where the bot would lose). Flips per 1,000 signals next to the news.

    python3 newsfx.py             # tables -> stdout
"""
import collections
import datetime as dt
import gzip
import json
import math
import os
import sys

import numpy as np

UTC = dt.timezone.utc
BAR = 2.3
START = dt.datetime(2025, 1, 1, tzinfo=UTC)
CRYPTO = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "DOGEUSDT", "BNBUSDT"]
FX = {"EURUSD": ("EUR", "USD"), "GBPUSD": ("GBP", "USD"), "USDJPY": ("USD", "JPY"), "USDCAD": ("USD", "CAD"),
      "AUDUSD": ("AUD", "USD"), "Gold": ("XAU", "USD"), "Silver": ("XAG", "USD")}
NEWS = "bt_cache/nf/news/fxstreet.json.gz"


# ---------------------------------------------------------------- prices
def _crypto(coin):
    from array import array
    raw = gzip.open(f"bt_cache/nf/seas/{coin}.bin.gz").read()
    n = array("q", raw[:8])[0]
    ms, cs = array("q"), array("d")
    ms.frombytes(raw[8:8 + 8 * n])
    cs.frombytes(raw[8 + 8 * n:8 + 16 * n])
    m, c = np.array(ms, dtype=np.int64), np.array(cs)
    keep = m >= int(START.timestamp()) // 60 - 120
    return m[keep], c[keep]


def _fx(name):
    d = json.load(gzip.open(f"bt_cache/nf/pyth/min_{name}.json.gz", "rt"))
    # Dukascopy bar starting at t closes at t+60: that close is the price "at minute t+1" (end of minute t)
    m = np.array(sorted(int(k) for k in d), dtype=np.int64)
    c = np.array([d[str(k)] for k in m], dtype=float)
    keep = m >= int(START.timestamp()) - 7200
    return m[keep] // 60, c[keep]


def grid(m, c):
    full = np.full(m[-1] - m[0] + 1, np.nan)
    full[m - m[0]] = c
    return int(m[0]), full


def trend(px, i, lr):
    """Moves in 'usual 1-minute moves' over the last 1, 3 and 6 hours before minute i (signed), and the day so far
    in the same units, so the bid's side can be compared with the trend it sits in."""
    out = []
    w = lr[max(0, i - 179):i + 1]
    w = w[~np.isnan(w)]
    sd = float(np.sqrt(np.mean(w * w))) if len(w) > 60 else 0
    for h in (1, 3, 6):
        a = px[i - 60 * h] if i - 60 * h >= 0 else np.nan
        out.append(round(float(math.log(px[i] / a) / (sd * math.sqrt(60 * h))), 2) if sd > 0 and a > 0 else None)
    return out


def signals(m0, px, lo_left, name):
    """One row per signal: (signal unix second, close unix second, cushion, flip, minutes left, side +1 up / -1 down,
    [trend 1 h, 3 h, 6 h in usual moves])."""
    lr = np.diff(np.log(px), prepend=np.nan)
    sq = np.where(np.isnan(lr), 0.0, lr * lr)
    ok = np.where(np.isnan(lr), 0, 1)
    csq = np.concatenate([[0], np.cumsum(sq)])
    cok = np.concatenate([[0], np.cumsum(ok)])
    first = (-m0) % 15
    out = []
    for s in range(first + 60, len(px) - 15, 15):   # s = first minute of a round (its bar opens on :00 :15 :30 :45)
        strike, end = px[s - 1], px[s + 14]
        if not (strike > 0 and end > 0) or strike == end and False:
            continue
        for left in range(5, lo_left - 1, -1):
            i = s + 14 - left
            p = px[i]
            n = cok[i + 1] - cok[i - 59]
            if not (p > 0) or n < 30:
                continue
            sd = math.sqrt((csq[i + 1] - csq[i - 59]) / n)
            if sd <= 0:
                continue
            z = (p - strike) / (sd * p * math.sqrt(left))
            if abs(z) >= BAR:
                flip = (end - strike) * np.sign(z) <= 0      # a tie pays No on Kalshi; count it as a flip for Yes-side
                close = (m0 + s + 15) * 60
                out.append((close - left * 60, close, round(float(abs(z)), 2), bool(flip), left, int(np.sign(z)),
                            trend(px, i, lr)))
                break
    return out


def all_signals():
    cache = "/tmp/newsfx_signals.json"
    if os.path.exists(cache):
        return json.load(open(cache))
    res = {}
    for c in CRYPTO:
        m, p = _crypto(c)
        res[c] = signals(*grid(m, p), 1, c)
        print(c, len(res[c]), file=sys.stderr, flush=True)
    for f in FX:
        if os.path.exists(f"bt_cache/nf/pyth/min_{f}.json.gz"):
            m, p = _fx(f)
            res[f] = signals(*grid(m, p), 2, f)
            print(f, len(res[f]), file=sys.stderr, flush=True)
    json.dump(res, open(cache, "w"))
    return res


# ---------------------------------------------------------------- news
def news():
    rows = json.load(gzip.open(NEWS, "rt"))
    out = []
    for r in rows:
        t = r.get("dateUtc")
        if not t or r.get("isAllDay") or r.get("isTentative"):
            continue
        ts = int(dt.datetime.strptime(t[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=UTC).timestamp())
        out.append({"t": ts, "ccy": (r.get("currencyCode") or "").upper(), "name": r.get("name") or "",
                    "vol": r.get("vol"), "act": r.get("actual"), "cons": r.get("consensus"), "prev": r.get("previous"),
                    "dev": r.get("ratioDeviation")})
    return out


def relevant(inst):
    if inst in CRYPTO:
        return {"USD"}
    a, b = FX[inst]
    return {x for x in (a, b) if x not in ("XAU", "XAG")} | ({"USD", "CNY"} if a in ("XAU", "XAG") else set())


GROUPS = [("Fed rate decision / statement", ("fed interest rate decision", "fomc statement", "fomc press")),
          ("Fed chair / Fed speakers", ("powell", "fed's", "fomc member", "fed chair", "fed governor")),
          ("US jobs (payrolls, unemployment)", ("nonfarm payrolls", "unemployment rate", "average hourly")),
          ("US prices (CPI / PCE / PPI)", ("consumer price index", "cpi", "pce", "producer price", "ppi")),
          ("US jobless claims", ("initial jobless", "continuing jobless")),
          ("US retail sales", ("retail sales",)),
          ("US GDP", ("gross domestic product", "gdp")),
          ("US ISM / PMI", ("ism", "pmi")),
          ("Central bank decision (non-US)", ("interest rate decision", "monetary policy statement", "rate statement",
                                              "boj", "ecb", "boe", "rba", "boc ", "cash rate", "bank rate")),
          ("Central bank speaker (non-US)", ("speech", "speaks", "lagarde", "bailey", "ueda", "bullock", "macklem")),
          ("Jobs (non-US)", ("employment change", "unemployment", "jobless", "claimant")),
          ("Prices (non-US)", ("consumer price", "cpi", "hicp", "inflation")),
          ]


def group(e):
    n = e["name"].lower()
    us = e["ccy"] == "USD"
    for g, keys in GROUPS:
        if g.startswith("US") or g.startswith("Fed"):
            if not us:
                continue
        elif us:
            continue
        if any(k in n for k in keys):
            return g
    return ("Other US" if us else "Other non-US")


def tagged(sig, ev, inst, vols=("HIGH",)):
    """For each signal: the newest relevant event at or before the bid (minutes ago) and any event between the bid and
    the close."""
    rel = relevant(inst)
    es = sorted((e for e in ev if e["ccy"] in rel and e["vol"] in vols), key=lambda e: e["t"])
    ts = np.array([e["t"] for e in es])
    out = []
    for s in sig:
        t, close = s[0], s[1]
        i = np.searchsorted(ts, t, side="right")
        before = es[i - 1] if i > 0 else None
        after = es[i] if i < len(es) and ts[i] <= close else None
        ago = (t - before["t"]) / 60 if before else None
        out.append((s, before, ago, after))
    return out


def rate(rows):
    n = len(rows)
    f = sum(r[0][3] for r in rows)
    return n, f, (1000 * f / n if n else 0)


BINS = [("news lands after the bid, before the close", None),
        ("0-5 min after news", (0, 5)), ("5-15 min after", (5, 15)), ("15-30 min after", (15, 30)),
        ("30-60 min after", (30, 60)), ("1-2 hours after", (60, 120)), ("2-4 hours after", (120, 240)),
        ("no big news in 4 hours", (240, 10 ** 9))]


def binof(r):
    s, before, ago, after = r
    if after:
        return BINS[0][0]
    if ago is None:
        return BINS[-1][0]
    for name, rg in BINS[1:]:
        if rg[0] <= ago < rg[1]:
            return name
    return BINS[-1][0]


def table(title, by, rows, order=None, min_n=100):
    d = collections.defaultdict(list)
    for r in rows:
        d[by(r)].append(r)
    base = rate(rows)[2]
    print(f"\n### {title}\n\n| | signals | flips | per 1,000 | vs usual |\n|---|---|---|---|---|")
    keys = order or sorted(d, key=lambda k: -rate(d[k])[2])
    for k in keys:
        if k not in d or len(d[k]) < min_n:
            continue
        n, f, r = rate(d[k])
        print(f"| {k} | {n:,} | {f} | {r:.1f} | {r / base:.2f}x |")
    print(f"| all | {len(rows):,} | {sum(x[0][3] for x in rows)} | {base:.1f} | 1.00x |")


def main():
    sig = all_signals()
    ev = news()
    print(f"news: {len(ev):,} events, {sum(e['vol'] == 'HIGH' for e in ev):,} high impact")
    fam = {"crypto": [k for k in sig if k in CRYPTO], "currency pairs": [k for k in sig if k in FX and
                                                                         k not in ("Gold", "Silver")],
           "gold + silver": [k for k in sig if k in ("Gold", "Silver")]}
    for fname, insts in fam.items():
        if not insts:
            continue
        rows = []
        for k in insts:
            rows += tagged(sig[k], ev, k)
        print(f"\n## {fname} ({', '.join(insts)})")
        table("Time since the newest big (high-impact) news for that market", binof, rows, [b[0] for b in BINS])
        near = [r for r in rows if r[3] or (r[2] is not None and r[2] < 60)]
        table("News within the hour: which kind", lambda r: group(r[3] or r[1]), near, min_n=50)
        table("By hour (UTC) of the close", lambda r: dt.datetime.fromtimestamp(r[0][1], UTC).hour, rows,
              list(range(24)))
        table("By weekday", lambda r: dt.datetime.fromtimestamp(r[0][1], UTC).strftime("%a"), rows,
              ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
        table("By cushion at the bid", lambda r: min(int(r[0][2] * 5) / 5, 3.6), rows,
              [2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6])


if __name__ == "__main__":
    main()
