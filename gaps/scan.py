#!/usr/bin/env python3
"""Gap map (24 Dec 2026): every market type that is open right now on Kalshi and Polymarket, with the money traded in
the last 24 hours, the gap between buy and sell price, and who pays a fee.

  probe gap_scan          -> bt_cache/gap_scan/kalshi.json.gz, poly.json.gz and a table in the log

Listing only, no strategy. Used to see which kinds of bet have money in them but no dig of ours (backtest/gapmap.md).
"""
import collections
import gzip
import json
import os
import re
import sys
import time

import bot
import yesno

DIR = "bt_cache/gap_scan"
G = "https://gamma-api.polymarket.com"
f = bot.fnum


def save(name, obj):
    os.makedirs(DIR, exist_ok=True)
    with gzip.open(f"{DIR}/{name}.json.gz", "wt") as h:
        json.dump(obj, h)


def med(xs):
    xs = sorted(xs)
    return xs[len(xs) // 2] if xs else None


def cents(m, k):
    v = m.get(k + "_dollars")
    return round(f(v, 0) * 100, 2) if v not in (None, "") else f(m.get(k), 0)


def kalshi():
    ser, cur = {}, None
    r = yesno.kget("/series", {})
    for s in r.get("series") or []:
        ser[s["ticker"]] = s
    print("kalshi series:", len(ser), flush=True)
    rows = collections.defaultdict(lambda: {"n": 0, "ev": set(), "v24": 0.0, "usd24": 0.0, "oi": 0.0, "sp": [], "ttc": [], "ex": "", "two": 0})
    pages = 0
    now = time.time()
    while True:
        p = {"status": "open", "limit": 1000, "mve_filter": "exclude"}
        if cur:
            p["cursor"] = cur
        r = yesno.kget("/markets", p)
        ms = r.get("markets") or []
        for m in ms:
            ev = m.get("event_ticker") or ""
            st = m.get("series_ticker") or ev.split("-")[0]
            x = rows[st]
            v = f(m.get("volume_24h_fp") or m.get("volume_24h"), 0)
            last = cents(m, "last_price")
            x["n"] += 1
            x["ev"].add(ev)
            x["v24"] += v
            x["usd24"] += v * last / 100
            x["oi"] += f(m.get("open_interest_fp") or m.get("open_interest"), 0)
            b, a = cents(m, "yes_bid"), cents(m, "yes_ask")
            if b > 0 and 0 < a < 100:
                x["two"] += 1
                x["sp"].append(a - b)
            c = bot.parse_ts(m.get("close_time")) if hasattr(bot, "parse_ts") else None
            if v > 0 and not x["ex"]:
                x["ex"] = f"{m.get('title')} | {m.get('yes_sub_title')}"[:130]
        pages += 1
        cur = r.get("cursor")
        if pages % 25 == 0:
            print("  pages", pages, "series", len(rows), flush=True)
        if not cur or not ms or pages > 900:
            break
    out = []
    for st, x in rows.items():
        s = ser.get(st) or {}
        out.append({"s": st, "title": s.get("title"), "cat": s.get("category"), "tags": s.get("tags"), "freq": s.get("frequency"),
                    "fee": [s.get("fee_type"), s.get("fee_multiplier")], "n": x["n"], "ev": len(x["ev"]), "v24": round(x["v24"]),
                    "usd24": round(x["usd24"]), "oi": round(x["oi"]), "two": x["two"], "sp": med(x["sp"]), "ex": x["ex"],
                    "src": [y.get("name") for y in (s.get("settlement_sources") or [])][:3]})
    out.sort(key=lambda z: -z["v24"])
    save("kalshi", {"t": now, "rows": out, "series": [{k: s.get(k) for k in ("ticker", "title", "category", "frequency", "fee_type", "fee_multiplier", "tags")} for s in ser.values()]})
    cat = collections.Counter()
    for z in out:
        cat[z["cat"]] += z["v24"]
    print("\nKALSHI contracts traded in 24 h by category")
    for c, v in cat.most_common():
        print(f"  {c}: {v:,.0f}")
    print("\nKALSHI top series: contracts 24h | $24h | open events | two-sided | middle gap c | fee | freq | title | example")
    for z in out[:260]:
        print(f"{z['s']} | {z['v24']:,} | ${z['usd24']:,} | {z['ev']} | {z['two']} | {z['sp']} | {z['fee'][0]} x{z['fee'][1]} | {z['freq']} | {z['cat']} | {z['title']} | {z['ex']}")


def fam(slug):
    s = re.sub(r"\d{4}-\d\d-\d\d.*$", "", slug or "")
    s = re.sub(r"-(january|february|march|april|may|june|july|august|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|oct|nov|dec)(-|$).*", "", s)
    s = re.sub(r"\d+", "#", s)
    return s.strip("-")


def poly():
    cur, evs = None, []
    for i in range(500):
        p = {"closed": "false", "limit": 50}
        if cur:
            p["after_cursor"] = cur
        r = bot.http_json(G + "/events/keyset", p)
        got = r.get("events") or r.get("data") or []
        evs += got
        cur = r.get("next_cursor")
        if i % 40 == 0:
            print("  poly events", len(evs), flush=True)
        if not cur or not got:
            break
    rows = {}
    tagv = collections.Counter()
    for e in evs:
        k = e.get("seriesSlug") or fam(e.get("slug"))
        x = rows.setdefault(k, {"k": k, "n": 0, "ev": 0, "v24": 0.0, "liq": 0.0, "rew": 0, "sp": [], "ex": e.get("title"), "tags": [t.get("slug") for t in e.get("tags") or []][:8], "fee": set()})
        x["ev"] += 1
        v = f(e.get("volume24hr"), 0)
        x["v24"] += v
        x["liq"] += f(e.get("liquidity"), 0)
        for t in e.get("tags") or []:
            tagv[t.get("slug")] += v
        for m in e.get("markets") or []:
            if m.get("closed"):
                continue
            x["n"] += 1
            if m.get("feesEnabled"):
                x["fee"].add(str((m.get("feeSchedule") or {}).get("rate")))
            if m.get("rewardsMinSize") and f(m.get("rewardsMaxSpread"), 0) and m.get("clobRewards"):
                x["rew"] += 1
            b, a = f(m.get("bestBid"), 0), f(m.get("bestAsk"), 0)
            if b > 0 and 0 < a < 1:
                x["sp"].append(round((a - b) * 100, 2))
    out = []
    for x in rows.values():
        x["sp"] = med(x["sp"])
        x["fee"] = sorted(x["fee"])
        x["v24"], x["liq"] = round(x["v24"]), round(x["liq"])
        out.append(x)
    out.sort(key=lambda z: -z["v24"])
    save("poly", {"t": time.time(), "rows": out})
    print("\nPOLYMARKET $ traded in 24 h by tag")
    for c, v in tagv.most_common(110):
        print(f"  {c}: ${v:,.0f}")
    print("\nPOLYMARKET top families: $24h | events | markets | with rewards | middle gap c | fee | title | tags")
    for z in out[:260]:
        print(f"{z['k']} | ${z['v24']:,} | {z['ev']} | {z['n']} | {z['rew']} | {z['sp']} | {z['fee']} | {z['ex']} | {','.join(t or '' for t in z['tags'])}")


if __name__ == "__main__":
    a = sys.argv[1:] or ["kalshi", "poly"]
    for x in a:
        try:
            {"kalshi": kalshi, "poly": poly}[x]()
        except Exception as e:
            print("FAILED", x, repr(e)[:300])
            if len(a) == 1:
                raise
