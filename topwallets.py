#!/usr/bin/env python3
"""A leaderboard's top wallets: how they earn, skill or luck, and what a follower would have got (24 Dec 2026, Jan:
"research top 20 in the leaderboard", future.news/leaderboard).

Input: backtest/topwallets_list.json = the lists as read off the site (7-day top 20 and all-time top 20).
For every wallet, from Polymarket's public data (no key, read-only):
  - Polymarket's own board (all / month / week), rewards and rebates of all time;
  - every fill of the last DAYS days (very busy bots: a fixed set of days), waiting orders vs hitting offers
    (/v2/trades lists only the hitting side), before or during the game, both sides, sells;
  - its real result per event = money out, money in, plus what the shares it still held paid;
  - events split in "before" (8+ days ago) and "week" (the days that put it on the 7-day list). Only "before" is fair:
    a wallet picked BECAUSE it won this week always looks good this week;
  - closing price check: did the price at the start of the game move its way after it bought?
  - copy test: buy the same thing at the first real buy on the public trade list 5 s / 60 s / 5 min later.

    probe ldr_life_<shard>_<shards>     the 7-day list over each wallet's whole life (luck test, where the profit comes from)
    probe ldr_deep_<0xaddress>_<markets>_<shard>_<shards>_<skip>     one wallet, bigger copy test over its whole life (TWD lines)
    probe ldr_run_<shard>_<shards>      prints one "TWJ" line per wallet and the raw events / copy bets ("TWZ", base64)
    python3 topwallets.py report <log files>     offline: tables + exam
    python3 topwallets.py deepreport <log files> offline: the one-wallet copy test
"""
import base64
import collections
import datetime as dt
import gzip
import json
import math
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import bot

DAYS = 45
WEEK = 8                       # events first bought in the last 8 days belong to the list week
LIST = "backtest/topwallets_list.json"
BUSY_DAYS = (1, 3, 5, 9, 12, 16, 20, 25, 31, 38, 44)     # days ago read for wallets with 40,000+ trades a week
DELAYS = (5, 60, 300)
TAPES = 70                     # markets per wallet in the copy test
F = bot.fnum


def rows_of(res):
    cur = ((res.get("pagination") or {}).get("next_cursor") or res.get("next_cursor")) if isinstance(res, dict) else None
    return bot.envelope_rows(res, "data", "positions", "trades"), cur


def pages(path, params, cap, stop=None):
    out, cur = [], None
    for _ in range(cap):
        p = dict(params, limit=500)
        if cur:
            p["cursor"] = cur
        try:
            rows, cur = rows_of(bot.http_json(f"{bot.DATA}/{path}", p))
        except Exception as e:
            print(f"    {path} failed: {str(e)[:160]}")
            return out, True
        out += rows
        if not rows or not cur or (stop and stop(rows)):
            return out, False
    return out, True


def board(addr):
    out = {}
    for period in ("ALL", "MONTH", "WEEK"):
        try:
            d = (bot.http_json(f"{bot.DATA}/v2/leaderboard", {"user": addr, "timePeriod": period, "category": "OVERALL"}) or {}).get("data") or {}
            out[period] = [round(F(d.get("pnl"))), round(F(d.get("volume")))]
        except Exception:
            out[period] = None
    return out


META = {}


def meta(slugs):
    """slug -> result, start of the game, fee rate"""
    todo = [s for s in set(slugs) if s and s not in META]

    def one(chunk):
        out = []
        for closed in ("true", "false"):
            left = [x for x in chunk if x not in {m.get("slug") for m in out}]
            if not left:
                break
            try:
                out += bot.envelope_rows(bot.http_json(f"{bot.GAMMA}/markets", {"slug": left, "closed": closed, "limit": 50}), "markets", "data")
            except Exception as e:
                print("    gamma failed", str(e)[:120])
        return out
    with ThreadPoolExecutor(12) as ex:
        for rows in ex.map(one, [todo[i:i + 20] for i in range(0, len(todo), 20)]):
            for m in rows:
                try:
                    px = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
                except Exception:
                    continue
                g = (m.get("gameStartTime") or "").strip().replace(" ", "T")
                try:
                    g = dt.datetime.fromisoformat(g + ":00" if g.endswith("+00") else g.replace("Z", "+00:00")).timestamp() if g else None
                except ValueError:
                    g = None
                done = bool(m.get("closed")) and len(px) == 2 and abs(sum(px) - 1) < 0.02 and (max(px) > 0.98 or px[0] == 0.5)
                META[m["slug"]] = {"px": px if done else None, "start": g, "fee": bot.fee_rate(m) or 0, "type": m.get("sportsMarketType"),
                                   "vol": F(m.get("volumeNum"))}


TAPE = {}


def tape(cid):
    """every public trade of a market: (time, outcome, B/S, price, size), oldest first; None if too long to read whole"""
    if cid not in TAPE:
        rows, cut = pages("v2/trades", {"condition_id": cid}, 120)
        TAPE[cid] = None if cut else sorted((int(F(r.get("timestamp"))), r.get("outcome_index"), str(r.get("side")).upper()[:1],
                                             F(r.get("price")), F(r.get("size"))) for r in rows)
    return TAPE[cid]


def topic(slug):
    s = (slug or "").split("-")
    return "-".join(s[:2]) if len(s) > 2 and s[1] in ("updown", "up") else s[0]


def one_wallet(addr, name, now, days=DAYS, copytest=True):
    t0 = time.time()
    out = {"addr": addr, "name": name, "board": board(addr)}
    # money for quoting: all of it, ever
    for typ in ("REWARD", "MAKER_REBATE", "TAKER_REBATE", "YIELD"):
        r, cut = pages("v2/activity", {"user": addr, "type": typ}, 20)
        out[typ] = [round(sum(F(x.get("usdc_size")) for x in r)), len(r), cut]
    # fills
    since = now - days * 86400
    probe, _ = pages("v2/activity", {"user": addr, "start": int(now - 2 * 86400), "end": int(now)}, 30)
    busy = copytest and len(probe) >= 12000
    act, cut = [], False
    if busy:
        for d in BUSY_DAYS:
            a = int(now - d * 86400)
            r, c = pages("v2/activity", {"user": addr, "start": a, "end": a + 3 * 3600}, 40)     # 3 hours of each day
            act += r
            cut |= c
    else:
        def span(k):
            a = int(since + k * 5 * 86400)
            return pages("v2/activity", {"user": addr, "start": a, "end": int(a + 5 * 86400 - 1)}, 80)
        with ThreadPoolExecutor(6) as ex:
            for r, c in ex.map(span, range(days // 5)):
                act += r
                cut |= c
    seen, a2 = set(), []
    for a in act:
        k = (a.get("transaction_hash"), a.get("token_id"), a.get("type"), a.get("side"), a.get("size"), a.get("price"))
        if k not in seen:
            seen.add(k)
            a2.append(a)
    act = sorted(a2, key=lambda a: F(a.get("timestamp")))
    tk, tcut = pages("v2/trades", {"user": addr}, 60 if not busy else 20, stop=lambda rows: F(rows[-1].get("timestamp")) < since)
    took = {r.get("transaction_hash") for r in tk}
    tk_from = min((F(r.get("timestamp")) for r in tk), default=now) if tcut else since
    trades = [a for a in act if a.get("type") == "TRADE"]
    out.update(busy=busy, cut=cut, rows=len(act), types=dict(collections.Counter(a.get("type") for a in act)))
    if not trades:
        print("TWJ " + json.dumps(out))
        return
    meta([a.get("slug") for a in trades])
    buys = [a for a in trades if str(a.get("side")).upper() == "BUY"]
    usd = lambda a: F(a.get("usdc_size"))
    tot = sum(usd(a) for a in buys) or 1
    known = [a for a in trades if F(a.get("timestamp")) >= tk_from]
    ku = sum(usd(a) for a in known) or 1
    out["wait_share"] = round(sum(usd(a) for a in known if a.get("transaction_hash") not in took) / ku, 3)
    out["buys"] = len(buys)
    out["buy_usd"] = round(tot)
    out["sell_usd"] = round(sum(usd(a) for a in trades) - tot)
    out["days_active"] = len({int(F(a.get("timestamp")) // 86400) for a in trades})
    tp = collections.Counter()
    ph = collections.Counter()
    bd = collections.Counter()
    ty = collections.Counter()
    for a in buys:
        m = META.get(a.get("slug")) or {}
        tp[topic(a.get("slug"))] += usd(a)
        ty[m.get("type") or "?"] += usd(a)
        p = F(a.get("price"))
        bd["<20c" if p < .2 else "20-40c" if p < .4 else "40-60c" if p < .6 else "60-80c" if p < .8 else "80-95c" if p < .95 else "95c+"] += usd(a)
        if m.get("start"):
            d = m["start"] - F(a.get("timestamp"))
            ph["in play" if d < 0 else "last hour" if d < 3600 else "1-6h before" if d < 21600 else "6h+ before"] += usd(a)
        else:
            ph["no game"] += usd(a)
    sh = lambda c: {k: round(v / tot, 3) for k, v in c.most_common(8)}
    out.update(topics=sh(tp), when=sh(ph), price=sh(bd), kinds=sh(ty))
    # result per market from the money itself
    mk = {}
    for a in act:
        cid = a.get("condition_id")
        if a.get("type") not in ("TRADE", "MERGE", "SPLIT", "CONVERSION") or not cid:
            continue
        x = mk.setdefault(cid, {"slug": a.get("slug"), "ev": a.get("event_slug") or a.get("slug"), "t": F(a.get("timestamp")), "cash": 0.0,
                                "sh": [0.0, 0.0], "cost": 0.0, "bought": [0.0, 0.0], "px": [0.0, 0.0], "bad": False})
        u, s = usd(a), F(a.get("size"))
        if a["type"] == "TRADE":
            oi = a.get("outcome_index")
            if oi not in (0, 1):
                x["bad"] = True
                continue
            if str(a.get("side")).upper() == "BUY":
                x["cash"] -= u
                x["cost"] += u
                x["bought"][oi] += u
                x["sh"][oi] += s
                x["px"][oi] = x["px"][oi] or F(a.get("price"))
            else:
                x["cash"] += u
                x["sh"][oi] -= s
        elif a["type"] == "MERGE":
            x["cash"] += u or s
            x["sh"] = [v - s for v in x["sh"]]
        elif a["type"] == "SPLIT":
            x["cash"] -= u or s
            x["cost"] += u or s
            x["sh"] = [v + s for v in x["sh"]]
        else:
            x["bad"] = True
    ev, skipped, openm, both = {}, 0, 0, 0.0
    by = collections.defaultdict(lambda: [0, 0.0, 0.0])      # where the profit comes from (list week left out)
    for x in mk.values():
        m = META.get(x["slug"]) or {}
        if min(x["bought"]) > 0.2 * max(x["bought"]):
            both += sum(x["bought"])
        if x["bad"] or min(x["sh"]) < -1 - 0.01 * x["cost"]:
            skipped += 1
            continue
        if not m.get("px"):
            openm += 1
            continue
        pnl = x["cash"] + x["sh"][0] * m["px"][0] + x["sh"][1] * m["px"][1]
        e = ev.setdefault(x["ev"], [x["t"], 0.0, 0.0])
        e[0] = min(e[0], x["t"])
        e[1] += x["cost"]
        e[2] += pnl
        if x["t"] < now - WEEK * 86400 and x["cost"] > 0:
            st = m.get("start")
            oi = 0 if x["bought"][0] >= x["bought"][1] else 1
            p = x["px"][oi]
            for k in ("topic:" + topic(x["slug"]), "when:" + ("no game" if not st else "in play" if x["t"] >= st else "pre-game"), "kind:" + str(m.get("type")),
                      "price:" + ("<20c" if p < .2 else "20-40c" if p < .4 else "40-60c" if p < .6 else "60-80c" if p < .8 else "80-95c" if p < .95 else "95c+"),
                      "month:" + dt.datetime.fromtimestamp(x["t"], dt.timezone.utc).strftime("%Y-%m")):
                by[k][0] += 1
                by[k][1] += x["cost"]
                by[k][2] += pnl
    out.update(both=round(both / tot, 3), markets=len(mk), skipped=skipped, open=openm)
    out["by"] = {k: [v[0], round(v[1]), round(v[2])] for k, v in sorted(by.items(), key=lambda kv: -kv[1][1])[:70]}
    evs = [[k, int(v[0]), round(v[1], 2), round(v[2], 2)] for k, v in ev.items()]
    # copy test + closing price: only finished markets, picked blindly, most of them from before the list week
    byt = collections.defaultdict(list)
    for a in buys:
        m = META.get(a.get("slug")) or {}
        if m.get("px") and a.get("outcome_index") in (0, 1):
            byt[(a["condition_id"], a["outcome_index"])].append(a)
    sizes = sorted(sum(usd(a) for a in v) for v in byt.values())
    big = sizes[int(.8 * len(sizes))] if sizes else 0
    cids = sorted({k[0] for k in byt})
    first = {}
    for (c, o), v in byt.items():
        first[c] = min(first.get(c, 9e18), min(F(a["timestamp"]) for a in v))
    rnd = random.Random(addr)
    rnd.shuffle(cids)
    # half blind, half the markets where it put the most money (its real opinions)
    old = [c for c in cids if first[c] < now - WEEK * 86400]
    new = [c for c in cids if first[c] >= now - WEEK * 86400]
    heavy = {c for (c, o), v in byt.items() if sum(usd(a) for a in v) >= big}
    pick = [] if not copytest else [c for c in old if c in heavy][:TAPES // 2] + [c for c in old if c not in heavy][:TAPES // 2] + [c for c in new if c in heavy][:10] + [c for c in new if c not in heavy][:10]
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(tape, pick))
    copy, clv, notape = [], [], 0
    for c in pick:
        tr = TAPE.get(c)
        if not tr:
            notape += 1
            continue
        for o in (0, 1):
            v = sorted(byt.get((c, o), []), key=lambda a: F(a["timestamp"]))
            if not v:
                continue
            m = META[v[0]["slug"]]
            st = m.get("start")
            if st:
                last = [q for q in tr if q[0] < st]
                if last:
                    q = last[-1]
                    close = q[3] if q[1] == o else 1 - q[3]
                    pre = [(usd(a), F(a["size"]), F(a["price"])) for a in v if F(a["timestamp"]) < st - 60]
                    if pre:
                        s = sum(x[1] for x in pre)
                        clv.append([int(F(v[0]["timestamp"])), round(sum(x[0] for x in pre)), round(sum(x[1] * x[2] for x in pre) / s, 4), round(close, 4)])
            total = sum(usd(a) for a in v)
            sig = [("first", F(v[0]["timestamp"]), F(v[0]["price"]))]
            if total >= big > 0:
                run = 0.0
                for a in v:
                    run += usd(a)
                    if run >= big / 2:            # it is clearly building a big bet
                        sig.append(("big", F(a["timestamp"]), F(a["price"])))
                        break
            for kind, t, p in sig:
                got = []
                for d in DELAYS:
                    q = next((q for q in tr if q[0] >= t + d and q[1] == o and q[2] == "B" and 0 < q[3] < 1), None)
                    got.append([q[3], q[0] - int(t)] if q and q[0] - t <= 1800 + d else None)
                copy.append([kind, v[0].get("event_slug") or v[0]["slug"], int(t), p, got, m["px"][o], m["fee"], 1 if st and t >= st else 0, round(total)])
    out.update(copy_markets=len(pick), notape=notape, big=round(big), secs=round(time.time() - t0))
    z = base64.b64encode(gzip.compress(json.dumps({"addr": addr, "ev": evs, "copy": copy, "clv": clv}).encode())).decode()
    lines = ["TWJ " + json.dumps(out)] + [f"TWZ {addr} {i // 6000} {z[i:i + 6000]}" for i in range(0, len(z), 6000)]
    print("\n".join(lines), flush=True)


def run(shard=0, shards=1):
    shard, shards = int(shard), int(shards)
    L = json.load(open(LIST))
    seen, todo = set(), []
    for key in ("week", "all"):
        for a, n in L[key]:
            if a not in seen:
                seen.add(a)
                todo.append((a, n))
    now = L["read_at"]
    for i, (a, n) in enumerate(todo):
        if i % shards == shard:
            print(f"== {i} {n}", flush=True)
            try:
                one_wallet(a, n, now)
            except Exception as e:
                import traceback
                traceback.print_exc()
                print("  FAILED", n, str(e)[:200], flush=True)


def life(shard=0, shards=4):
    """the 7-day list again, every bet since the wallet's first one, no copy test (probe ldr_life_<shard>_<shards>)"""
    L = json.load(open(LIST))
    for i, (a, n) in enumerate(L["week"]):
        if i % int(shards) == int(shard):
            try:
                r = bot.envelope_rows(bot.http_json(f"{bot.DATA}/v2/activity", {"user": a, "limit": 5, "sortDirection": "ASC"}), "data")
                days = int((L["read_at"] - min(F(x["timestamp"]) for x in r)) / 86400 // 5 * 5 + 5)
                print(f"== {i} {n} {days} days", flush=True)
                one_wallet(a, n, L["read_at"], days, False)
            except Exception as e:
                print("  FAILED", n, str(e)[:200], flush=True)


DEEP = (2, 5, 15, 60, 300)


def deep(addr, n=600, shard=0, shards=1, skip=0):
    """bigger copy test for one wallet over its whole life: every separate buy ($100+, 5 minutes apart per side) of n random
    finished markets, bought at the next real buy on the public trade list 2 s ... 5 min later (list week left out)"""
    addr, n, shard, shards, skip = addr.lower(), int(n), int(shard), int(shards), int(skip)
    now = json.load(open(LIST))["read_at"]
    r = bot.envelope_rows(bot.http_json(f"{bot.DATA}/v2/activity", {"user": addr, "limit": 5, "sortDirection": "ASC"}), "data")
    t0 = min(F(x["timestamp"]) for x in r)
    act, spans = [], int((now - WEEK * 86400 - t0) / 432000) + 1
    with ThreadPoolExecutor(6) as ex:
        for rows, _ in ex.map(lambda k: pages("v2/activity", {"user": addr, "start": int(t0 + k * 432000), "end": int(min(now - WEEK * 86400, t0 + (k + 1) * 432000) - 1)}, 80), range(spans)):
            act += rows
    tk, _ = pages("v2/trades", {"user": addr}, 400)
    took = {x.get("transaction_hash") for x in tk}
    byc = collections.defaultdict(list)
    for a in act:
        if a.get("type") == "TRADE" and str(a.get("side")).upper() == "BUY" and a.get("outcome_index") in (0, 1):
            byc[a["condition_id"]].append(a)
    cids = sorted(byc)
    random.Random(7).shuffle(cids)
    pick = cids[skip:skip + n][shard::shards]
    meta([byc[c][0].get("slug") for c in pick])
    pick = [c for c in pick if (META.get(byc[c][0].get("slug")) or {}).get("px")]
    print(f"{len(act)} rows, {len(cids)} markets, {len(pick)} looked at", flush=True)
    with ThreadPoolExecutor(10) as ex:
        list(ex.map(tape, pick))
    out, gone = [], 0
    for c in pick:
        tr = TAPE.get(c)
        if not tr:
            gone += 1
            continue
        m = META[byc[c][0]["slug"]]
        for o in (0, 1):
            v = sorted((a for a in byc[c] if a["outcome_index"] == o), key=lambda a: F(a["timestamp"]))
            i, last = 0, -9e9
            while i < len(v):
                t = F(v[i]["timestamp"])
                clip = [a for a in v[i:] if F(a["timestamp"]) <= t + 5]          # one decision = everything within 5 s
                i += len(clip)
                u, sh = sum(F(a["usdc_size"]) for a in clip), sum(F(a["size"]) for a in clip)
                if u < 100 or t - last < 300:
                    continue
                last = t
                got, mk = [], []
                for d in DEEP:
                    q = next((q for q in tr if q[0] >= t + d and q[1] == o and q[2] == "B" and 0 < q[3] < 1), None)
                    got.append(q[3] if q and q[0] - t <= d + 600 else None)
                    z = [q for q in tr if q[0] <= t + d]
                    mk.append(z[-1][3] if z and z[-1][1] == o else round(1 - z[-1][3], 4) if z else None)
                b4 = [q for q in tr if t - 600 <= q[0] < t - 1]
                b4 = (b4[-1][3] if b4[-1][1] == o else round(1 - b4[-1][3], 4)) if b4 else None
                room = sum(q[3] * q[4] for q in tr if t + 5 <= q[0] <= t + 65 and q[1] == o and q[2] == "B" and got[1] and q[3] <= got[1] + .01)
                out.append([byc[c][0].get("event_slug"), byc[c][0]["slug"], int(t), round(sum(F(a["price"]) * F(a["size"]) for a in clip) / sh, 4), round(u), got, mk, b4,
                            m["px"][o], m["fee"], None if not m["start"] else round((t - m["start"]) / 60), 1 if clip[0].get("transaction_hash") in took else 0, round(room), m["type"], o])
    print(f"{len(out)} buys, {gone} trade lists too long or empty")
    z = base64.b64encode(gzip.compress(json.dumps(out).encode())).decode()
    print("\n".join(f"TWD {addr} {shard} {i // 6000} {z[i:i + 6000]}" for i in range(0, len(z), 6000)), flush=True)


def deepreport(*logs):
    """offline: the bigger copy test from probe logs, per delay and price band; $25 a bet + extra a share + fee, one game = one bet"""
    import exam
    Z = collections.defaultdict(dict)
    for f in logs:
        for ln in open(f, errors="ignore"):
            if ln.startswith("TWD "):
                _, a, sh, i, z = ln.split()
                Z[(a, f, sh)][int(i)] = z
    R = collections.defaultdict(list)
    for (a, _, _), z in Z.items():
        R[a] += json.loads(gzip.decompress(base64.b64decode("".join(z[i] for i in sorted(z)))))
    bands = (("all", 0, 1), ("<20c", 0, .2), ("20-40c", .2, .4), ("40-60c", .4, .6), ("60-80c", .6, .8), ("80-95c", .8, .95), ("95c+", .95, 1))
    for a, rows in R.items():
        print(f"\n{a}: {len(rows)} buys, {len({r[0] for r in rows})} events")
        for name, lo, hi in bands:
            for i, extra in [(-1, 0)] + [(i, e) for i in range(len(DEEP)) for e in (0, .01)]:
                b = []
                for r in rows:
                    x = r[3] if i < 0 else r[5][i]
                    if lo <= r[3] < hi and x and 0 < x < 1:
                        x = min(.99, x + extra)
                        b.append({"ev": r[0], "t": r[2], "cost": 25 + (bot.taker_fee(25 / x, x, r[9]) if i >= 0 else 0), "pay": 25 / x * r[8], "sh": 25 / x})
                if len(b) >= 10:
                    c = exam.score(b, "x", tries=30, log=False, quiet=True)
                    print(f"  {name:7s} {'own price' if i < 0 else f'{DEEP[i]} s later +{extra * 100:.0f}c':16s} {c['bets']} bets {c['events']} games: {c['per100']:+.2f} per $100 "
                          f"(luck range {c['lo100']} to {c['hi100']}), halves {c['half1']:+.2f} / {c['half2']:+.2f}, {c['verdict']}")


def luck(rows):
    """rows [profit, stake] per separate event -> how many times bigger the profit is than its usual luck swing"""
    s2 = math.sqrt(sum(r[0] ** 2 for r in rows))
    return sum(r[0] for r in rows) / s2 if s2 else 0.0


def report(*logs):
    """tables from the probe logs, and the exam on the copy bets of the fair period"""
    import exam
    W, Z, now = {}, collections.defaultdict(dict), json.load(open(LIST))["read_at"]
    for f in logs:
        for ln in open(f, errors="ignore"):
            if ln.startswith("TWJ "):
                d = json.loads(ln[4:])
                W[d["addr"]] = d
            elif ln.startswith("TWZ "):
                _, a, i, z = ln.split()
                Z[a][int(i)] = z
    L = json.load(open(LIST))
    cut = now - WEEK * 86400
    pool = collections.defaultdict(list)
    for key in ("week", "all"):
        print(f"\n#### {key}")
        for r, (a, n) in enumerate(L[key], 1):
            d = W.get(a)
            if not d:
                print(r, n, "MISSING")
                continue
            D = json.loads(gzip.decompress(base64.b64decode("".join(Z[a][i] for i in sorted(Z[a]))))) if a in Z else {"ev": [], "copy": [], "clv": []}
            old = [[e[3], e[2]] for e in D["ev"] if e[1] < cut]
            new = [[e[3], e[2]] for e in D["ev"] if e[1] >= cut]
            f = lambda x: f"{sum(y[0] for y in x):+,.0f} on {sum(y[1] for y in x):,.0f} ({len(x)} ev, {sum(y[0] > 0 for y in x)} up, luck {luck(x):+.1f})"
            c = [x for x in D["clv"] if x[0] < cut]
            u = sum(x[1] for x in c) or 1
            clv = 100 * sum(x[1] * (x[3] - x[2]) for x in c) / u
            print(f"\n{r}. {n} board {d['board']} rewards {d['REWARD'][0]} rebates {d['MAKER_REBATE'][0]}/{d['TAKER_REBATE'][0]} busy {d.get('busy')} cut {d.get('cut')}")
            print(f"   wait {d.get('wait_share')} buys {d.get('buys')} ${d.get('buy_usd')} sells ${d.get('sell_usd')} both {d.get('both')} active {d.get('days_active')} skipped {d.get('skipped')}/{d.get('markets')} open {d.get('open')}")
            print(f"   topics {d.get('topics')}\n   when {d.get('when')}\n   price {d.get('price')} kinds {d.get('kinds')}")
            print(f"   BEFORE {f(old)}\n   WEEK   {f(new)}\n   close {clv:+.2f}c on {len(c)} pre-game bets, {sum(x[3] > x[2] for x in c)} better")
            for kind in ("first", "big"):
                for per, test in (("before", lambda t: t < cut), ("week", lambda t: t >= cut)):
                    B = [x for x in D["copy"] if x[0] == kind and test(x[2])]
                    res = []
                    for i in range(-1, len(DELAYS)):
                        b = []
                        for x in B:
                            if any(g is None for g in x[4]):
                                continue
                            p = x[3] if i < 0 else min(.99, x[4][i][0])
                            s = 25 / p
                            b.append({"ev": x[1], "t": x[2], "cost": 25 + bot.taker_fee(s, p, x[6] if i >= 0 else 0), "pay": s * x[5], "sh": s, "play": x[7], "w": n})
                        if per == "before":
                            pool[(key, kind, i)] += b
                        res.append(f"{100 * sum(y['pay'] - y['cost'] for y in b) / max(1, sum(y['cost'] for y in b)):+.1f}")
                    print(f"   copy {kind}/{per}: {len(b)} bets; per $100 at own price, 5s, 60s, 5min: {res}")
    print("\n#### pooled copy tests, only bets from before the list week")
    for k, b in sorted(pool.items()):
        print(k, "own price" if k[2] < 0 else f"{DELAYS[k[2]]}s later", {q: v for q, v in exam.score(b, f"copy {k}", tries=12, log=False, quiet=True).items() if q in ("bets", "events", "per100", "lo100", "hi100", "half1", "half2", "verdict", "stress")})
        for play in (0, 1):
            y = [q for q in b if q["play"] == play]
            print("     ", "in play" if play else "pre-game / no game", len(y), f"{100 * sum(q['pay'] - q['cost'] for q in y) / max(1, sum(q['cost'] for q in y)):+.2f}")


if __name__ == "__main__":
    {"run": run, "life": life, "deep": deep, "deepreport": deepreport, "report": report}[sys.argv[1]](*sys.argv[2:])
