#!/usr/bin/env python3
"""Gap 7 (24 Dec 2026): coin launch markets on Polymarket (value one day after launch, launch / airdrop dates, listings,
sale size) and company IPO value ladders. Do hopeful holders overpay? Research only, paper only.

  probe gap_launch_list          every event of the tags, finished and open -> bt_cache/gap_launch/events.json.gz
  probe gap_launch_tapes_<n>     every trade of the finished markets (n files of 300 at most this run; resumes)
  probe gap_launch_books         real order books of the open markets now
  python3 gaps/launch.py run     the tests, offline (see backtest/gaps/launch.md)
"""
import concurrent.futures as cf
import gzip
import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or ".") != HERE]      # other digs' files here would hide root scripts
sys.path.insert(0, os.path.dirname(HERE))

import bot
import informed

DIR = os.path.join(os.path.dirname(HERE), "bt_cache", "gap_launch")
G = "https://gamma-api.polymarket.com"
TAGS = ("fdv", "token-launch", "airdrops", "pre-market", "token-sales", "public-sales", "crypto-listings", "ipos", "ipo")
SHARD = 300


def rj(name, d=None):
    try:
        with gzip.open(os.path.join(DIR, name + ".json.gz"), "rt") as h:
            return json.load(h)
    except OSError:
        return d


def wj(name, obj):
    os.makedirs(DIR, exist_ok=True)
    with gzip.open(os.path.join(DIR, name + ".json.gz"), "wt") as h:
        json.dump(obj, h)


def pages(tag_id, closed):
    out, cur = [], None
    for _ in range(400):
        p = {"tag_id": tag_id, "closed": closed, "limit": 50}
        if cur:
            p["after_cursor"] = cur
        r = bot.http_json(f"{G}/events/keyset", p)
        rows = [e for e in bot.envelope_rows(r, "events", "data") if isinstance(e, dict)]
        out += rows
        cur = r.get("next_cursor") if isinstance(r, dict) else None
        if not rows or not cur:
            break
    return out


def slim(m):
    ks = ("id", "question", "conditionId", "slug", "startDate", "createdAt", "acceptingOrdersTimestamp", "endDate", "closedTime",
          "closed", "outcomes", "outcomePrices", "clobTokenIds", "groupItemTitle", "groupItemThreshold", "umaResolutionStatus", "umaResolutionStatuses",
          "volumeNum", "feesEnabled", "feeSchedule", "negRisk", "bestBid", "bestAsk", "orderMinSize", "orderPriceMinTickSize", "enableOrderBook")
    x = {k: m.get(k) for k in ks if m.get(k) is not None}
    x["fee"] = bot.fee_rate(m)
    x["desc"] = str(m.get("description") or "")[:2500]
    return x


def list_():
    ev = {}
    for slug in TAGS:
        try:
            t = bot.http_json(f"{G}/tags/slug/{slug}")
        except Exception as e:
            print("tag", slug, "none", str(e)[:80])
            continue
        for closed in ("true", "false"):
            rows = pages(t.get("id"), closed)
            for e in rows:
                x = ev.setdefault(str(e.get("id")), {k: e.get(k) for k in ("id", "slug", "title", "startDate", "createdAt", "endDate", "closed", "closedTime", "negRisk")})
                x["tags"] = [y.get("slug") for y in e.get("tags") or []]
                x["m"] = [slim(m) for m in e.get("markets") or [] if isinstance(m, dict)]
            print(f"tag {slug} id {t.get('id')} closed={closed}: {len(rows)} events, {len(ev)} kept in all", flush=True)
    wj("events", {"t": time.time(), "ev": ev})
    print("markets", sum(len(e["m"]) for e in ev.values()))


def tape(m):
    try:
        rows, cut = informed.tape(m["conditionId"], 200)
    except Exception as e:
        return m["id"], None
    toks = bot.jlist(m.get("clobTokenIds"))
    out = []
    for r in rows:
        t = bot.fnum(bot.pick(r, "timestamp", "time"))
        t = t / 1000 if t > 1e11 else t
        oi = r.get("outcome_index", r.get("outcomeIndex"))
        if oi not in (0, 1):
            tok = str(bot.pick(r, "token_id", "asset", default=""))
            oi = toks.index(tok) if tok in toks else None
        px, sh = bot.fnum(r.get("price")), bot.fnum(r.get("size"))
        if t and oi is not None and 0 < px < 1 and sh > 0:
            out.append([int(t), oi, str(r.get("side") or "").upper()[:1], round(px, 4), round(sh, 1)])
    out.sort()
    return m["id"], {"cut": bool(cut), "n": len(rows), "t": out}


def tapes(n=100):
    ev = rj("events")["ev"]
    todo = [m for e in ev.values() for m in e["m"] if m.get("conditionId") and m.get("closed") and bot.fnum(m.get("volumeNum")) > 0]
    todo.sort(key=lambda m: hashlib.md5(m["id"].encode()).hexdigest())
    print(len(todo), "finished markets with a trade", flush=True)
    T0, done = time.time(), 0
    for i in range((len(todo) + SHARD - 1) // SHARD):
        nm = f"tapes_{i:02d}"
        if os.path.exists(os.path.join(DIR, nm + ".json.gz")):
            continue
        if done >= int(n):
            break
        ch, out = todo[i * SHARD:(i + 1) * SHARD], {}
        with cf.ThreadPoolExecutor(8) as ex:
            for mid, r in ex.map(tape, ch):
                if r is not None:
                    out[mid] = r
        wj(nm, out)
        done += 1
        print(nm, f"{len(out)}/{len(ch)}", "trades", sum(len(v["t"]) for v in out.values()), "cut", sum(v["cut"] for v in out.values()), f"{(time.time() - T0) / 60:.0f} min", flush=True)


def books():
    ev = rj("events")["ev"]
    ms = [(e, m) for e in ev.values() for m in e["m"] if not m.get("closed") and m.get("clobTokenIds")]

    def one(em):
        try:
            b = bot.http_json(f"{bot.CLOB}/book", {"token_id": bot.jlist(em[1]["clobTokenIds"])[0]})
            f = lambda s, r: sorted([[bot.fnum(x["price"]), bot.fnum(x["size"])] for x in b.get(s) or []], reverse=r)[:8]
            return em[1]["id"], {"t": time.time(), "bids": f("bids", True), "asks": f("asks", False)}
        except Exception as e:
            return em[1]["id"], None
    with cf.ThreadPoolExecutor(8) as ex:
        out = {k: v for k, v in ex.map(one, ms) if v}
    wj("books", out)
    print("books", len(out), "of", len(ms))


KSER = ("KXTOKENLAUNCH KXTOKENLAUNCHUNIT KXTOKENLAUNCHINFINEX KXTOKENLAUNCHOPENSEA KXTOKENLAUNCHVENTUALS KXTOKENLAUNCHABSTRACT KXTOKENLAUNCHAXIOM "
        "KXAIRDROPMONAD KXAIRDROPPUMPFUN KXAIRDROPMEGA KXAIRDROPQ KXAIRDROPHYPE KXNEWCOINLAUNCH").split()


def kalshi():
    """Kalshi's few launch / airdrop date markets: hourly real bid / ask, for the same rule as a check on a second site."""
    import dates
    import kmentions as km
    ms = {}
    for s in KSER:
        try:
            r = km.series_markets(s)
            ms.update(r[1])
            print(s, len(r[1]), "settled", flush=True)
        except Exception as e:
            print(s, "failed", repr(e)[:150])
    dates.LIFE = 400 * 86400
    out = {}
    for m in ms.values():
        try:
            out[m["t"]] = dates.tape_one(m)[1]["c"]
        except Exception as e:
            print(m["t"], repr(e)[:100])
    wj("kalshi", {"m": ms, "c": out})
    for m in ms.values():
        print({k: m.get(k) for k in ("t", "q", "w", "res", "vol")}, len(out.get(m["t"]) or []))


if __name__ == "__main__":
    a = sys.argv[1:]
    {"list": list_, "tapes": tapes, "books": books, "kalshi": kalshi}[a[0]](*a[1:])
