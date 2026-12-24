#!/usr/bin/env python3
"""Gap 3 (24 Dec 2026): Kalshi's hourly / daily / weekly closing-price ladders outside crypto (index, metals, oil,
gas, currencies, yields). Paper research only: reads public history, never trades.

  probe gap_closes_list       -> bt_cache/gap_closes/markets_<n>.json.gz: every settled market with 1+ trade, per series
"""
import collections
import json
import gzip
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import bot
import yesno
import kcrypto as kc

DIR = "bt_cache/gap_closes"
kget, f = yesno.kget, bot.fnum
CATS = ("Financials", "Commodities", "Economics")
WORDS = ("daily", "weekly", "hourly", "close", "yield", "price", "s&p", "nasdaq", "dow", "usd", "eur", "gold", "silver", "oil", "treasury", "ust")
SKIP = re.compile(r"15M|PRICEINCREASE|CCD$|FTD$|^KXNBA|^KXNHL|HOMEPRICE|TICKET|ERCOT|PJM|MISO|USOPEN")


def rj(name, default=None):
    p = os.path.join(DIR, name)
    return json.load(gzip.open(p, "rt")) if os.path.exists(p) else default


def wj(name, o):
    os.makedirs(DIR, exist_ok=True)
    with gzip.open(os.path.join(DIR, name), "wt") as h:
        json.dump(o, h)


def slim(m):
    v = f(m.get("volume_fp") or m.get("volume"), 0)
    r = str(m.get("result") or "").lower()
    if v <= 0 or r not in ("yes", "no"):
        return None
    return {"t": m["ticker"], "ev": m.get("event_ticker"), "open": kc.tsec(m.get("open_time")), "close": kc.tsec(m.get("close_time")),
            "exp": kc.tsec(m.get("expected_expiration_time")), "st": m.get("strike_type"), "lo": f(m.get("floor_strike"), None),
            "hi": f(m.get("cap_strike"), None), "set": m.get("expiration_value"), "res": r, "vol": v,
            "early": m.get("can_close_early"), "pr": (m.get("price_ranges") or m.get("price_level_structure"))}


def list_series(s, max_hist=120):
    out, n, ev, note, rule = {}, 0, collections.Counter(), "", ""
    for path, q0, cap in (("/markets", {"status": "settled"}, 400), ("/historical/markets", {}, max_hist)):
        cur = None
        for pg in range(cap):
            q = dict(q0, series_ticker=s, limit=1000)
            if cur:
                q["cursor"] = cur
            try:
                r = kget(path, q)
            except Exception as e:
                note += f" {path} p{pg} {str(e)[:60]}"
                break
            got = r.get("markets") or []
            for m in got:
                n += 1
                ev[m.get("event_ticker")] += 1
                rule = rule or str(m.get("rules_primary"))[:300]
                x = slim(m)
                if x:
                    out[x["t"]] = x
            cur = r.get("cursor")
            if not cur or not got:
                break
        else:
            note += f" {path} capped"
    return s, n, ev, list(out.values()), note, rule


def cmd_list():
    ser = kget("/series", {}).get("series") or []
    todo = [s for s in ser if s.get("category") in CATS and not SKIP.search(s["ticker"]) and
            (s.get("frequency") in ("hourly", "daily", "weekly") or
             (s.get("frequency") in ("custom", "one_off") and any(w in str(s.get("title")).lower() for w in WORDS)))]
    print(len(todo), "series to list", flush=True)
    meta, buf, k = {}, {}, 0
    t0 = time.time()
    names = {s["ticker"]: s for s in todo}
    with ThreadPoolExecutor(6) as ex:
        for i, (s, n, ev, ms, note, rule) in enumerate(ex.map(list_series, sorted(names))):
            x = names[s]
            c = [m["close"] for m in ms if m["close"]]
            meta[s] = {"title": x.get("title"), "freq": x.get("frequency"), "fee": [x.get("fee_type"), x.get("fee_multiplier")],
                       "n": n, "ev": len(ev), "traded": len(ms), "vol": round(sum(m["vol"] for m in ms)),
                       "from": min(c, default=None), "to": max(c, default=None), "note": note, "rule": rule}
            if ms:
                buf[s] = ms
            if n:
                d = lambda t: time.strftime("%y-%m-%d", time.gmtime(t)) if t else "-"
                print(f"{s:18s} {x.get('frequency'):8s} {x.get('fee_type')} | mk {n} ev {len(ev)} traded {len(ms)} vol {meta[s]['vol']:,} "
                      f"{d(meta[s]['from'])}..{d(meta[s]['to'])} | {str(x.get('title'))[:40]} {note}", flush=True)
            if sum(map(len, buf.values())) > 60000:
                wj(f"markets_{k:02d}.json.gz", buf)
                buf, k = {}, k + 1
            if time.time() - t0 > 55 * 60:
                print("time is up at", i)
                break
    wj(f"markets_{k:02d}.json.gz", buf)
    wj("meta.json.gz", meta)


def look(m):
    """Seconds before the close we need: hourly rounds 2 h, the rest 6 h."""
    return 7200 if m["ev"].split("-")[0] in ("KXINXU", "KXNASDAQ100U") or (m["close"] - (m["open"] or 0)) < 5 * 3600 else 6 * 3600


def candles_live(g):
    a, b = g[0]["close"] - look(g[0]), g[0]["close"] + 60
    r = kget("/markets/candlesticks", {"market_tickers": ",".join(m["t"] for m in g), "start_ts": a, "end_ts": b, "period_interval": 1})
    return {x.get("market_ticker"): [c for c in map(kc.candle_row, x.get("candlesticks") or [])] for x in r.get("markets") or []}


def candles_hist(m):
    a, b = m["close"] - look(m), m["close"] + 60
    s = m["ev"].split("-")[0]
    err = None
    for path in (f"/historical/markets/{m['t']}/candlesticks", f"/series/{s}/markets/{m['t']}/candlesticks"):
        try:
            r = kget(path, {"start_ts": a, "end_ts": b, "period_interval": 1})
        except Exception as e:
            err = e
            continue
        if r.get("candlesticks"):
            return [kc.candle_row(c) for c in r["candlesticks"]]
    return [] if err is None else None


def px(block, key):
    """Dollars. The old endpoints answer {"close": "0.9500"} (a dollar string), the live one close_dollars. kc.candle_row
    divides plain "close" by 100, which made every quote 100 times too small (24 Dec)."""
    b = block or {}
    v = b.get(key + "_dollars")
    v = b.get(key) if v in (None, "") else v
    if v in (None, ""):
        return None
    return f(v, None) if isinstance(v, str) and "." in v else f(v, 0) / 100


def crow(c):
    return [int(c.get("end_period_ts") or 0), px(c.get("yes_bid"), "close"), px(c.get("yes_ask"), "close"), None, None,
            f(c.get("volume_fp") or c.get("volume"), 0)]


def cmd_quotes(series, mins="60"):
    """Right-scaled quotes for the markets that have trades in tapes_<S>: quotes_<S>.json.gz {ticker: [[minute, bid, ask]]}."""
    t0, cut = time.time(), yesno.k_cutoff()
    kc.candle_row = crow
    mk, i = {}, 0
    while os.path.exists(os.path.join(DIR, f"markets_{i:02d}.json.gz")):
        mk.update({k: v for k, v in rj(f"markets_{i:02d}.json.gz").items() if k in series.split("-")})
        i += 1
    for s in series.split("-"):
        T, Q = rj(f"tapes_{s}.json.gz", {}) or {}, rj(f"quotes_{s}.json.gz", {}) or {}
        ms = sorted((m for m in mk.get(s, []) if (T.get(m["t"]) or {}).get("tr") and m["t"] not in Q), key=lambda m: -m["close"])
        print(s, len(ms), "to read", len(Q), "had", flush=True)
        bad = 0
        for j in range(0, len(ms), 400):
            if time.time() - t0 > float(mins) * 60:
                print("  time is up", flush=True)
                break
            g = ms[j:j + 400]
            live = collections.defaultdict(list)
            for m in g:
                if m["close"] >= cut:
                    live[(m["close"], look(m))].append(m)
            groups = []
            for (c, lk), x in live.items():
                step = max(1, min(90, int(9500 / (lk / 60 + 2))))
                groups += [x[k:k + step] for k in range(0, len(x), step)]

            def one(x):
                try:
                    return candles_live(x)
                except Exception as e:
                    print("  live", str(e)[:80])
                    return {}

            def hist(m):
                try:
                    return candles_hist(m)
                except Exception:
                    return None
            with ThreadPoolExecutor(7) as ex:
                for r in ex.map(one, groups):
                    Q.update({k: pack(v) for k, v in r.items() if v})
                old = [m for m in g if m["close"] < cut]
                for m, r in zip(old, ex.map(hist, old)):
                    if r:
                        Q[m["t"]] = pack(r)
                    else:
                        bad += 1
        wj(f"quotes_{s}.json.gz", Q)
        hi = max((x[2] or 0 for v in Q.values() for x in v), default=0)
        print(f"  {s}: {len(Q)} with quotes, failed {bad}, highest ask {hi}, {time.time() - t0:.0f}s", flush=True)


def pack(cs):
    """[minute, bid, ask] only when the quote changes, prices in tenths of a cent."""
    out, last = [], None
    for t, b, a, *_ in cs or []:
        q = (None if b is None else round(b * 1000), None if a is None else round(a * 1000))
        if q != last:
            out.append([t, *q])
            last = q
    return out


def tape(m):
    import khouse
    a, b = m["close"] - look(m), m["close"] + 5
    out, cur, err = [], None, None
    order = ("/historical/trades", "/markets/trades") if m["close"] < yesno.k_cutoff() else ("/markets/trades", "/historical/trades")
    for path in order:
        out, cur = [], None
        try:
            for _ in range(40):
                q = {"ticker": m["t"], "min_ts": a, "max_ts": b, "limit": 1000}
                if cur:
                    q["cursor"] = cur
                r = kget(path, q)
                got = r.get("trades") or []
                out += [x for x in map(khouse.trade_row, got) if x]
                cur = r.get("cursor")
                if not cur or not got:
                    break
        except Exception as e:
            err = e
            continue
        if out:
            return sorted(out)
    return None if err else []


def cmd_tapes(series, mins="60"):
    """series: names joined with '-'. Newest events first; resumes; one file per series."""
    t0, cut = time.time(), yesno.k_cutoff()
    kc.candle_row = crow
    mk = {}
    i = 0
    while os.path.exists(os.path.join(DIR, f"markets_{i:02d}.json.gz")):
        mk.update({k: v for k, v in rj(f"markets_{i:02d}.json.gz").items() if k in series.split("-")})
        i += 1
    for s in series.split("-"):
        have = rj(f"tapes_{s}.json.gz", {}) or {}
        ms = sorted((m for m in mk.get(s, []) if m["t"] not in have and m["close"]), key=lambda m: -m["close"])
        print(s, len(ms), "to read,", len(have), "had", flush=True)
        bad = n = 0
        for j in range(0, len(ms), 240):
            if time.time() - t0 > float(mins) * 60:
                print("  time is up", flush=True)
                break
            g = ms[j:j + 240]
            cs = {}
            live = collections.defaultdict(list)
            for m in g:
                if m["close"] >= cut:
                    live[(m["close"], look(m))].append(m)
            groups = []
            for (c, lk), x in live.items():
                step = max(1, min(90, int(9500 / (lk / 60 + 2))))
                groups += [x[k:k + step] for k in range(0, len(x), step)]

            def one(x):
                try:
                    return candles_live(x)
                except Exception:
                    return {}
            with ThreadPoolExecutor(6) as ex:
                for r in ex.map(one, groups):
                    cs.update(r)
                old = [m for m in g if m["close"] < cut]
                for m, r in zip(old, ex.map(candles_hist, old)):
                    if r is not None:
                        cs[m["t"]] = r
                def tp(m):      # no contracts in any minute candle of the window: nothing to read
                    c = cs.get(m["t"])
                    return [] if c and not any(x[5] for x in c) else tape(m)
                for m, tr in zip(g, ex.map(tp, g)):
                    if tr is None or m["t"] not in cs:
                        bad += 1
                        continue
                    have[m["t"]] = {"c": pack(cs[m["t"]]), "tr": tr}
                    n += 1
        wj(f"tapes_{s}.json.gz", have)
        print(f"  {s}: read {n}, failed {bad}, with trades {sum(1 for v in have.values() if v['tr'])}, with quotes "
              f"{sum(1 for v in have.values() if v['c'])}, {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    {"list": cmd_list, "tapes": cmd_tapes, "quotes": cmd_quotes}[a[0]](*a[1:])
