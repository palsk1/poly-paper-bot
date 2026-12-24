#!/usr/bin/env python3
"""Gap 4: crypto bets that end at the same second but are priced by different crowds (24 Dec 2026). Paper only.

Network parts (GitHub Actions, probe gap_linked_<args>):
  htape_<COIN>[_<days>]   every trade of the last 15 minutes of Kalshi's hourly rungs nearest the 15-minute round's start
                          price (2 below, 2 above), plus the 15-minute round's own trades squeezed (price changes only)
  rules_x                 full rule text of one market of every linked family on both sites
  live_<minutes>          same-second books of every linked family (public data), pairs that must pay $1 or more
Files: bt_cache/gap_linked/ (release gap-store).
"""
import collections
import datetime as dt
import gzip
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import bot
import kcrypto as kc
import yesno

DIR = "bt_cache/gap_linked"
UTC = dt.timezone.utc
kget = yesno.kget
f = bot.fnum
SEC = 900
WORK = 7


def save(name, obj):
    os.makedirs(DIR, exist_ok=True)
    with gzip.open(f"{DIR}/{name}.json.gz.tmp", "wt") as h:
        json.dump(obj, h, separators=(",", ":"))
    os.replace(f"{DIR}/{name}.json.gz.tmp", f"{DIR}/{name}.json.gz")


def load(name, d=None):
    p = f"{DIR}/{name}.json.gz"
    if not os.path.exists(p):
        return d
    with gzip.open(p, "rt") as h:
        return json.load(h)


def trades(ticker, t0, t1, pages=120):
    """[[time, yes price, contracts, taker y/n]] or None when Kalshi would not answer in full."""
    for path in ("/markets/trades", "/historical/trades"):
        rows, cur, ok = [], None, False
        for _ in range(pages):
            q = {"ticker": ticker, "min_ts": int(t0), "max_ts": int(t1), "limit": 1000}
            if cur:
                q["cursor"] = cur
            try:
                r = kget(path, q)
            except Exception as e:  # noqa
                print("   trades failed", ticker, str(e)[:80], flush=True)
                break
            for x in r.get("trades") or []:
                d = bot.parse_iso(x.get("created_time"))
                yp = f(x.get("yes_price_dollars"), None)
                if yp is None:
                    yp = f(x.get("yes_price"), 0) / 100
                if d:
                    rows.append([round(d.timestamp(), 2), round(yp, 4), f(x.get("count_fp") or x.get("count"), 0),
                                 str(x.get("taker_side") or "")[:1]])
            cur = r.get("cursor")
            if not cur or not r.get("trades"):
                ok = True
                break
        if ok and rows:
            return sorted(rows)
        if not ok and rows:
            return None
    return [] if ok else None


def squeeze(rows):
    """Only the moments where the last price of buyers (y) or sellers (n) changed."""
    last, out = {}, []
    for t, p, n, s in rows:
        if last.get(s) != p:
            last[s] = p
            out.append([t, p, s])
    return out


def event_name(series, close):
    et = dt.datetime.fromtimestamp(close, UTC) - dt.timedelta(hours=4 if close < 1793512800 else 5)  # clocks 1 Nov
    return f"{series}-{et.strftime('%y%b%d%H').upper()}"


def rungs(series, close):
    for path in ("/markets", "/historical/markets"):
        out, cur = [], None
        for _ in range(4):
            q = {"event_ticker": event_name(series, close), "limit": 1000}
            if cur:
                q["cursor"] = cur
            r = kget(path, q)
            for m in r.get("markets") or []:
                if kc.tsec(m.get("close_time")) == close and m.get("strike_type") == "greater" and f(m.get("floor_strike"), None):
                    out.append([m["ticker"], f(m["floor_strike"]), str(m.get("result") or "").lower(), kc.tsec(m.get("open_time"))])
            cur = r.get("cursor")
            if not cur or not r.get("markets"):
                break
        if out:
            return sorted(out, key=lambda x: x[1])
    return []


def htape(coin, days="91"):
    s15, sd = f"KX{coin}15M", f"KX{coin}D"
    now = int(time.time())
    end = now // 3600 * 3600 - 3600
    t0 = max(end - int(days) * 86400, 1790208000)
    ws = {}
    for a in range(t0, end + 1, 5 * 86400):
        for m in kc.list_markets(s15, a, min(a + 5 * 86400, end)):
            if m["close"] % 3600 == 0 and m["res"] in ("yes", "no") and m["strike"]:
                ws[m["close"]] = m
    print(coin, "hours with a 15-minute round:", len(ws), flush=True)
    by = collections.defaultdict(list)
    for c in ws:
        by[dt.datetime.fromtimestamp(c, UTC).strftime("%Y%m%d")].append(c)
    t_s = time.time()

    def one(c):
        w = ws[c]
        try:
            rr = rungs(sd, c)
        except Exception as e:  # noqa
            return c, None, str(e)[:80]
        near = [x for x in rr if abs(x[1] / w["strike"] - 1) <= 0.008]
        pick = [x for x in near if x[1] < w["strike"]][-2:] + [x for x in near if x[1] >= w["strike"]][:2]
        r = {"s": w["strike"], "res": w["res"], "t": w["t"], "n": len(rr), "r": []}
        for tk, k, res, op in pick:
            tr = trades(tk, c - SEC, c + 1)
            if tr is None:
                return c, None, "trades"
            r["r"].append([tk, k, res, op, tr])
        q = trades(w["t"], c - SEC, c + 1)
        if q is None:
            return c, None, "trades15"
        r["q"] = squeeze(q)
        return c, r, None

    bad = 0
    with ThreadPoolExecutor(WORK) as ex:
        for day in sorted(by, reverse=True):
            name = f"ht_{coin}_{day}"
            old = load(name, {}) or {}
            todo = [c for c in by[day] if str(c) not in old]
            if not todo:
                continue
            for c, r, err in ex.map(one, todo):
                if err:
                    bad += 1
                else:
                    old[str(c)] = r
            save(name, old)
            print(f"  {day}: {len(old)} hours, trades {sum(len(x[4]) for v in old.values() for x in v['r'])} / {sum(len(v['q']) for v in old.values())}, "
                  f"{bad} failed ({time.time() - t_s:.0f}s)", flush=True)
            if time.time() - t_s > float(os.environ.get("LINK_MAX_S", "5400")):
                print("time up, run again for the rest")
                break


def rules(_=None):
    G = "https://gamma-api.polymarket.com"
    for s in ("KXBTC15M", "KXBTCD", "KXBTC", "KXBTCMAXH", "KXBTCMINH", "KXCRYPTOLEAD15M", "KXETHMAXH", "KXETHMINH"):
        try:
            m = (kget("/markets", {"series_ticker": s, "limit": 1, "status": "open"}).get("markets") or [{}])[0]
            se = kget(f"/series/{s}").get("series") or {}
            print("\n==", s, m.get("ticker"), "fee", se.get("fee_type"), se.get("fee_multiplier"), m.get("strike_type"), m.get("floor_strike"), m.get("cap_strike"),
                  m.get("open_time"), m.get("close_time"), "\n ", m.get("rules_primary"), "\n ", str(m.get("rules_secondary"))[:1500])
        except Exception as e:  # noqa
            print(s, "failed", str(e)[:100])
    now = int(time.time())
    et = dt.datetime.now(UTC) - dt.timedelta(hours=5)
    h = et + dt.timedelta(hours=1)
    hh = f"{(h.hour % 12) or 12}{'am' if h.hour < 12 else 'pm'}"
    mon = h.strftime("%B").lower()
    n = et + dt.timedelta(days=1)
    sl = [f"btc-updown-5m-{now // 300 * 300}", f"btc-updown-15m-{now // 900 * 900}", f"btc-updown-1h-{now // 3600 * 3600}", f"btc-updown-4h-{now // 14400 * 14400}",
          f"bitcoin-above-on-{mon}-{h.day}-{h.year}-{hh}-et", f"bitcoin-above-on-{n.strftime('%B').lower()}-{n.day}-{n.year}",
          f"bitcoin-price-on-{n.strftime('%B').lower()}-{n.day}-{n.year}", f"bitcoin-up-or-down-on-{n.strftime('%B').lower()}-{n.day}-{n.year}"]
    for x in sl:
        try:
            e = [e for e in bot.envelope_rows(bot.http_json(f"{G}/events", {"slug": x}), "events", "data") if isinstance(e, dict)]
            if not e:
                print("\n== none:", x)
                continue
            mk = e[0].get("markets") or []
            m = mk[len(mk) // 2]
            print("\n==", x, len(mk), "markets; volume", e[0].get("volume"), m.get("slug"), "start", m.get("eventStartTime"), "end", m.get("endDate"), "fee",
                  m.get("feeType"), json.dumps(m.get("feeSchedule")), "tick", m.get("orderPriceMinTickSize"), "source", m.get("resolutionSource"), "\n ", m.get("description"))
        except Exception as ex:  # noqa
            print(x, "failed", str(ex)[:100])


def gm(path, pairs):
    import urllib.parse
    u = f"https://gamma-api.polymarket.com/{path}?" + urllib.parse.urlencode(pairs)
    for i in range(5):
        try:
            r = bot.http_json(u)
            return [x for x in bot.envelope_rows(r, path, "data") if isinstance(x, dict)]
        except Exception as e:  # noqa
            if i == 4:
                print("gamma failed", str(e)[:100], flush=True)
            time.sleep(2 * 2 ** i)
    return None


def slim(m):
    return {"cid": m.get("conditionId"), "o": bot.jlist(m.get("outcomes")), "p": bot.jlist(m.get("outcomePrices")), "tok": bot.jlist(m.get("clobTokenIds")),
            "closed": m.get("closed"), "vol": f(m.get("volume"), 0), "fee": m.get("feeSchedule"), "ft": m.get("feeType"), "src": m.get("resolutionSource"),
            "end": m.get("endDate"), "line": (m.get("groupItemThreshold"), m.get("groupItemTitle")), "tick": m.get("orderPriceMinTickSize"),
            "d": str(m.get("description"))[:260]}


def pres(what, days="47"):
    """Polymarket's own results: pres_ud1h, pres_ud4h, pres_ud15m, pres_ladder -> pres_<what>.json.gz {slug: ...}."""
    now = int(time.time())
    t1 = now // 3600 * 3600 - 3600
    t0 = t1 - int(days) * 86400
    out = load(f"pres_{what}", {}) or {}
    if what == "ladder":
        jobs = []
        for c in range(t0, t1 + 1, 3600):
            et = dt.datetime.fromtimestamp(c, UTC) - dt.timedelta(hours=5)
            hh = f"{(et.hour % 12) or 12}{'am' if et.hour < 12 else 'pm'}"
            for n in ("bitcoin", "ethereum"):
                a = f"{n}-above-on-{et.strftime('%B').lower()}-{et.day}"
                jobs.append([("slug", f"{a}-{et.year}-{hh}-et"), ("slug", f"{a}-{hh}-et")])
        with ThreadPoolExecutor(6) as ex:
            for i, r in enumerate(ex.map(lambda j: gm("events", j), jobs)):
                for e in r or []:
                    for m in e.get("markets") or []:
                        out[m.get("slug")] = slim(m)
                if i % 400 == 0:
                    print(i, len(jobs), len(out), flush=True)
    else:
        w = {"ud1h": 3600, "ud4h": 14400, "ud15m": 900}[what]
        coins = ("btc", "eth", "sol", "xrp", "doge", "bnb", "hype") if w > 900 else ("btc", "eth", "sol")
        sl = [f"{c}-updown-{what[2:]}-{a}" for a in range(t0 // 14400 * 14400, t1 - w + 1, w) for c in coins]
        gr = [sl[i:i + 40] for i in range(0, len(sl), 40)]
        with ThreadPoolExecutor(6) as ex:
            for i, r in enumerate(ex.map(lambda g: gm("markets", [("slug", x) for x in g] + [("closed", "true"), ("limit", 100)]), gr)):
                for m in r or []:
                    out[m.get("slug")] = slim(m)
                if i % 100 == 0:
                    print(i, len(gr), len(out), flush=True)
    save(f"pres_{what}", out)
    k = sorted(out)
    print(what, len(out), "markets;", json.dumps(out[k[len(k) // 2]]) if k else "")


def presall(days="47"):
    for w in ("ladder", "ud1h", "ud4h", "ud15m"):
        try:
            pres(w, days)
        except Exception as e:  # noqa
            print(w, "failed", repr(e)[:200])


if __name__ == "__main__":
    a = sys.argv[1:]
    {"htape": htape, "rules": rules, "pres": pres, "presall": presall}[a[0]](*a[1:])
