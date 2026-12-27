"""Polymarket Combos (parlays) check, 2026-11-11 (Jan: "is the combos page worth exploring?"). Report backtest/combos.md.

Combos are bought through a request-for-quote: the user asks, pro market makers answer within 400 ms,
the user can only buy (or sell back) the YES side = the parlay. So the question is how much the makers
charge over "the legs multiplied", and whether combo buyers lose more than single-bet buyers.

    python3 combos.py peek      # probe `cmb_peek`: raw API shapes (catalog, global trades, combo activity)
    python3 combos.py run       # probe `cmb_run`: sample combo buys, price vs legs multiplied, results
"""
import collections
import json
import os
import sys
import time

import bot

DATA = "https://data-api.polymarket.com"
RFQ = "https://combos-rfq-api.polymarket.com"
GAMMA = "https://gamma-api.polymarket.com"


def show(name, obj, n=1500):
    print(f"\n=== {name} ===")
    print(json.dumps(obj, indent=1, default=str)[:n])


def get(url, params=None):
    try:
        return bot.http_json(url, params)
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)}


def rows(res):
    if isinstance(res, dict):
        return res.get("data") or res.get("markets") or []
    return res or []


def peek2():
    """Per-fill combo prices: trades/activity feeds by combo condition."""
    u = "0xebfdb8164f0e0748818d6c7a9ac85a323267fd63"
    ps = rows(get(DATA + "/v2/positions/combos", {"user": u, "limit": 5, "status": "RESOLVED_WIN,RESOLVED_LOSS"}))
    for p in ps[:2]:
        cid = p["combo_condition_id"]
        print("position", cid, p.get("entry_avg_price_usdc"), p.get("gross_entry_cost_usdc"), p.get("first_entry_at"), p.get("current_size"))
        show("trades by condition", rows(get(DATA + "/v2/trades", {"condition": cid, "limit": 20})), 2500)
        show("trades by user+condition", rows(get(DATA + "/v2/trades", {"user": u, "condition": cid, "limit": 20})), 2000)
        show("activity by user+condition", rows(get(DATA + "/v2/activity", {"user": u, "condition": cid, "limit": 20})), 2000)
        show("combo activity by user+condition", [{k: v for k, v in a.items() if k != "legs"} for a in rows(get(DATA + "/v2/activity/combos", {"user": u, "condition": cid}))], 2000)
    act = rows(get(DATA + "/v2/activity", {"user": u, "limit": 500}))
    print("activity types", collections.Counter((a.get("type"), a.get("is_combo")) for a in act))
    show("combo activity rows in /v2/activity", [a for a in act if a.get("is_combo")][:3], 2500)


def peek3(n=12):
    """Show a few 2-3 leg combo fills with each leg's question, side and chart price, to sanity-check the legs-multiplied number."""
    import random
    ws = wallets(40)
    random.seed(3)
    pos = []
    for u in ws[:25]:
        pos += [p for p in positions(u, 1) if 2 <= len(p.get("legs") or []) <= 3]
    random.shuffle(pos)
    for p in pos[:n]:
        cid = p["combo_condition_id"]
        fills = rows(get(DATA + "/v2/trades", {"condition": cid, "limit": 50}))
        print(f"\nCOMBO {cid[:14]} status {p.get('status')} avg {p.get('entry_avg_price_usdc')} first {p.get('first_entry_at')} fills {len(fills)}")
        for f in fills[:4]:
            print(f"   fill {f.get('side')} {f.get('price'):.4f} x {f.get('size'):.1f} at {f.get('timestamp')}")
        t = fills[-1]["timestamp"] if fills else iso_t(p["first_entry_at"])
        prod = 1
        for lg in p["legs"]:
            m = lg.get("market") or {}
            tok = leg_token(lg)
            pr, age = price_at(tok, t) if tok else (None, None)
            g = _tok.get(m.get("market_id"))
            print(f"   leg {m.get('question')!r} outcome[{lg.get('leg_outcome_index')}]={lg.get('leg_outcome_label')} {lg.get('leg_status')} "
                  f"chart {pr} ({age}s old) end {m.get('end_date')}")
            prod *= pr or 0
        print(f"   legs multiplied {prod:.4f} vs first fill {fills[-1]['price'] if fills else None}")


def peek():
    cat = get(RFQ + "/v1/rfq/combo-markets", {"limit": 100})
    ms = rows(cat)
    print("combo-enabled leg markets on page 1:", len(ms), "next:", (cat or {}).get("next_cursor"))
    show("combo-markets[0]", ms[:1])
    tags = collections.Counter(t for m in ms for t in (m.get("tags") or []))
    print("tags:", tags.most_common(15))

    # global trade feed, look for combo rows
    combo_rows, n, cur = [], 0, None
    for _ in range(8):
        p = {"limit": 1000}
        if cur:
            p = {"cursor": cur}
        res = get(DATA + "/v2/trades", p)
        rs = rows(res)
        n += len(rs)
        combo_rows += [r for r in rs if r.get("is_combo")]
        cur = (res.get("pagination") or {}).get("next_cursor") if isinstance(res, dict) else None
        if not cur:
            break
    print(f"global trades scanned {n}, combo rows {len(combo_rows)}")
    if n:
        show("trade[0] (any)", rows(get(DATA + "/v2/trades", {"limit": 1}))[:1], 1200)
    show("combo trade rows", combo_rows[:3], 2500)

    for cat_name in ("combos",):
        lb = get(DATA + "/v2/leaderboard", {"category": cat_name, "time_period": "month"})
        show(f"leaderboard {cat_name}", rows(lb)[:3], 1500)
        bw = get(DATA + "/v2/biggest-winners", {"category": cat_name, "time_period": "week"})
        show(f"biggest winners {cat_name}", rows(bw)[:2], 1500)

    users = [r.get("proxy_wallet") for r in combo_rows if r.get("proxy_wallet")]
    if not users:
        lb = rows(get(DATA + "/v2/leaderboard", {"category": "combos", "time_period": "month", "sort_direction": "asc"}))
        show("leaderboard combos asc (losers?)", lb[:2], 800)
        users = [r.get("user_id") for r in rows(get(DATA + "/v2/leaderboard", {"category": "combos", "time_period": "week"}))[5:7]]
        users += [r.get("user_id") for r in lb[:1]]
    for u in users[:3]:
        act = rows(get(DATA + "/v2/activity/combos", {"user": u, "limit": 200}))
        print(u, "activity rows", len(act), collections.Counter(a.get("type") for a in act))
        show(f"activity/combos {u}", act[:2], 5000)
        pos = rows(get(DATA + "/v2/positions/combos", {"user": u, "limit": 100}))
        print(u, "positions", len(pos))
        show(f"positions/combos {u}", pos[:1], 5000)
        tr = rows(get(DATA + "/v2/trades", {"user": u, "limit": 200}))
        ct = [t for t in tr if t.get("is_combo")]
        print(u, "trades", len(tr), "combo trades", len(ct))
        show("combo trade rows for user", ct[:2], 1500)
        if act:
            leg = (act[0].get("legs") or [{}])[0]
            cid = leg.get("leg_condition_id")
            show("gamma market for leg cid", get("https://gamma-api.polymarket.com/markets", {"condition_ids": cid}), 1200)
            show("tokens for leg cid", get(DATA + "/v2/tokens", {"condition": cid}), 1500)


CLOB = "https://clob.polymarket.com"
_tok = {}


def wallets(cap=160):
    """Combo traders from the combo P&L boards and biggest combo wins (winners only: fine for the markup, biased for results)."""
    seen = []
    for per in ("day", "week", "month", "all"):
        for off in (0, 50, 100):
            for r in rows(get(DATA + "/v2/leaderboard", {"category": "combos", "time_period": per, "limit": 50, "offset": off})):
                u = r.get("user_id")
                if u and u not in seen:
                    seen.append(u)
        for r in rows(get(DATA + "/v2/biggest-winners", {"category": "combos", "time_period": per, "limit": 100})):
            u = r.get("user_id")
            if u and u not in seen:
                seen.append(u)
    print("combo wallets found:", len(seen))
    return seen[:cap]


def positions(u, pages=5):
    out, cur = [], None
    for _ in range(pages):
        p = {"user": u, "limit": 100, "status": "OPEN,RESOLVED_WIN,RESOLVED_LOSS,RESOLVED_PARTIAL"} if not cur else {"user": u, "cursor": cur}
        res = get(DATA + "/v2/positions/combos", p)
        out += rows(res)
        cur = (res.get("pagination") or {}).get("next_cursor") if isinstance(res, dict) else None
        if not cur:
            break
    return out


def leg_info(leg):
    """(CLOB token of the leg's outcome, game start unix or None), from the Gamma market (combo legs carry v2 ids the chart doesn't know)."""
    mid, oi = (leg.get("market") or {}).get("market_id"), leg.get("leg_outcome_index")
    if mid not in _tok:
        m = get(f"https://gamma-api.polymarket.com/markets/{mid}")
        toks = m.get("clobTokenIds") if isinstance(m, dict) else None
        if isinstance(toks, str):
            try:
                toks = json.loads(toks)
            except ValueError:
                toks = None
        gs = None
        try:
            g = (m.get("gameStartTime") or "").strip() if isinstance(m, dict) else ""
            if g:
                import datetime as dt
                gs = int(dt.datetime.fromisoformat(g.replace(" ", "T").replace("+00", "+00:00").replace("Z", "+00:00")).timestamp())
        except ValueError:
            gs = None
        _tok[mid] = (toks or [], gs)
    toks, gs = _tok[mid]
    return (toks[oi] if isinstance(oi, int) and oi < len(toks) else None), gs


def leg_token(leg):
    return leg_info(leg)[0]


_dbg = [0]


def price_at(tok, t):
    """Last chart price of a single-leg token at or before t (1-minute points, up to 3 h back)."""
    import backtest as bt
    res = bt.v2_window(tok, t - 3 * 3600, t + 60, 60)
    pts = sorted(x for x in res if x[1] is not None and x[0] <= t + 60)
    if _dbg[0] < 0:
        _dbg[0] += 1
        print("debug hist", tok[:12], t, str(res)[:300])
    return (pts[-1][1], t - pts[-1][0]) if pts else (None, None)


def iso_t(s):
    import datetime as dt
    return int(dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp())


def fee_of(p, shares):
    return 0.05 * p * (1 - p) * shares   # sports fee rate (2026-07), checked on a real combo buy: 515.74 on 44,044 shares at 37.4c


def yes_result(pos):
    st = pos.get("status")
    if st not in ("RESOLVED_WIN", "RESOLVED_LOSS"):
        return None
    win = st == "RESOLVED_WIN"
    if pos.get("outcome_index") == 1:      # this wallet held the NO side (the maker's side): flip it
        win = not win
    return 1.0 if win else 0.0


def one(pos, max_fills=4):
    """Every YES buy of one combo (public trade list): price paid vs the legs multiplied on the chart at that minute."""
    legs = pos.get("legs") or []
    fills = [f for f in rows(get(DATA + "/v2/trades", {"condition": pos["combo_condition_id"], "limit": 100}))
             if f.get("side") == "BUY" and bot.fnum(f.get("size"), 0) > 0 and 0 < bot.fnum(f.get("price"), 0) < 1]
    fills = sorted(fills, key=lambda f: f["timestamp"])[:max_fills]
    infos = [leg_info(lg) for lg in legs]
    if not fills or any(not tok for tok, _ in infos):
        return []
    evs = [((lg.get("market") or {}).get("event") or {}).get("event_id") for lg in legs]
    kinds = [(lg.get("market") or {}).get("sports_market_type") or "other" for lg in legs]
    res = yes_result(pos)
    out = []
    for f in fills:
        t = int(f["timestamp"])
        prod, ages, decided = 1.0, [], False
        for tok, _ in infos:
            p, age = price_at(tok, t)
            if p is None:
                prod = None
                break
            decided |= p >= 0.985 or p <= 0.015
            prod *= p
            ages.append(age)
        if prod is None:
            continue
        price, size = float(f["price"]), float(f["size"])
        out.append({"price": price, "prod": prod, "legs": len(legs), "same_game": len(set(evs)) < len(evs),
                    "gross": price * size + fee_of(price, size), "fee": fee_of(price, size), "size": size,
                    "payout": None if res is None else res * size, "decided": decided,
                    "in_play": any(gs and gs <= t for _, gs in infos), "max_age": max(ages) if ages else 0,
                    "kinds": kinds, "t": t, "cid": pos["combo_condition_id"]})
    return out


def run(cap_w=160, cap_pos=2500):
    from concurrent.futures import ThreadPoolExecutor
    ws = wallets(cap_w)
    pos = []
    with ThreadPoolExecutor(8) as ex:
        for ps in ex.map(positions, ws):
            pos += [p for p in ps if p.get("first_entry_at") and p.get("legs") and bot.fnum(p.get("gross_entry_cost_usdc"), 0) > 0]
    print("combo positions:", len(pos), collections.Counter(p.get("status") for p in pos).most_common())
    by = {}
    for p in pos:                      # one row per combo; prefer a holder of the YES side
        c = p["combo_condition_id"]
        if c not in by or p.get("outcome_index") == 0:
            by[c] = p
    pos = list(by.values())
    import random
    random.seed(11)
    random.shuffle(pos)
    print("different combos:", len(pos), "held on the NO (maker) side by these wallets:", sum(1 for p in pos if p.get("outcome_index") == 1))
    pos = pos[:cap_pos]
    res = []
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(one, pos):
            res += r
    allr = res
    res = [r for r in res if r["max_age"] <= 1800 and not r["decided"]]
    print(f"YES buys priced: {len(allr)}; kept {len(res)} (every leg had a chart price within 30 min, no leg already 98.5c+/1.5c-)")
    json.dump(res, open("combos_rows.json", "w"))

    def block(name, rs):
        if not rs:
            print(f"{name}: none"); return
        g = sum(r["gross"] for r in rs)
        fair = sum(r["size"] * r["prod"] for r in rs)          # what the shares would cost at the legs multiplied
        paid = sum(r["size"] * r["price"] for r in rs)
        fee = sum(r["fee"] for r in rs)
        ratios = sorted(r["price"] / r["prod"] for r in rs)
        cheap = sum(1 for x in ratios if x < 1)
        done = [r for r in rs if r["payout"] is not None]
        back = sum(r["payout"] for r in done); spent = sum(r["gross"] for r in done)
        exp_back = sum(r["size"] * r["prod"] for r in done)
        print(f"{name}: {len(rs)} combos, ${g:,.0f} spent | per $100 spent: legs-multiplied worth ${100 * fair / g:.2f}, "
              f"maker's extra ${100 * (paid - fair) / g:.2f}, fee ${100 * fee / g:.2f} | median price/legs {ratios[len(ratios) // 2]:.3f}, "
              f"middle half {ratios[len(ratios) // 4]:.3f}-{ratios[3 * len(ratios) // 4]:.3f}, cheaper than legs {cheap}/{len(rs)} | "
              f"finished {len(done)}: got back ${100 * back / spent if spent else 0:.2f} per $100 (legs said ${100 * exp_back / spent if spent else 0:.2f}; combos picked from big combo wallets)")

    block("ALL", res)
    block("before any game started", [r for r in res if not r["in_play"]])
    block("a game already running", [r for r in res if r["in_play"]])
    for k in (2, 3, 4):
        block(f"{k} legs", [r for r in res if r["legs"] == k])
    block("5+ legs", [r for r in res if r["legs"] >= 5])
    block("same game in it", [r for r in res if r["same_game"]])
    block("all different games", [r for r in res if not r["same_game"]])
    block("under $100", [r for r in res if r["gross"] < 100])
    block("$100-1,000", [r for r in res if 100 <= r["gross"] < 1000])
    block("$1,000+", [r for r in res if r["gross"] >= 1000])
    block("long shot (legs < 20c)", [r for r in res if r["prod"] < 0.2])
    block("legs 20-60c", [r for r in res if 0.2 <= r["prod"] < 0.6])
    block("legs 60c+", [r for r in res if r["prod"] >= 0.6])
    print("cheapest 8 vs legs:")
    for r in sorted(res, key=lambda r: r["price"] / r["prod"])[:8]:
        print(f"  paid {r['price']:.3f} legs {r['prod']:.3f} legs={r['legs']} same_game={r['same_game']} ${r['gross']:,.0f} {r['payout']} {r['kinds']}")


def yes_positions(u):
    """A wallet's finished YES combos (status filter needed: the default listing hides redeemed wins)."""
    out, cur = [], None
    for _ in range(3):
        p = {"user": u, "limit": 100, "status": "RESOLVED_WIN,RESOLVED_LOSS"} if not cur else {"user": u, "cursor": cur}
        res = get(DATA + "/v2/positions/combos", p)
        out += [x for x in rows(res) if x.get("outcome_index") == 0]
        cur = (res.get("pagination") or {}).get("next_cursor") if isinstance(res, dict) else None
        if not cur:
            break
    return out


def replay(n_seed=700, n_buyers=500, cap_combos=3000):
    """Paper house: would selling combos a bit cheaper than the pros have kept money after the real results?
    Sample: ordinary buyers found on the big wallets' combos (second hop), then ALL their finished YES combos, so the
    combos are not picked by who won. Each buy is re-priced: we'd sell at legs x (1 + markup) and only get the buy
    when that is below what the buyer really paid (we'd be the cheapest quote)."""
    import random
    from concurrent.futures import ThreadPoolExecutor
    import exam
    random.seed(5)
    seeds = wallets(160)
    pos = []
    with ThreadPoolExecutor(8) as ex:
        for ps in ex.map(lambda u: positions(u, 2), seeds):
            pos += ps
    cids = list({p["combo_condition_id"] for p in pos})
    random.shuffle(cids)
    buyers = collections.Counter()
    with ThreadPoolExecutor(8) as ex:
        for fs in ex.map(lambda c: rows(get(DATA + "/v2/trades", {"condition": c, "limit": 100})), cids[:n_seed]):
            for f in fs:
                if f.get("side") == "BUY" and f.get("proxy_wallet") not in seeds:
                    buyers[f["proxy_wallet"]] += 1
    bl = list(buyers)
    random.shuffle(bl)
    print(f"seed combos read {min(n_seed, len(cids))}, ordinary buyers found {len(bl)}, using {min(n_buyers, len(bl))}")
    yp = {}
    with ThreadPoolExecutor(8) as ex:
        for ps in ex.map(yes_positions, bl[:n_buyers]):
            for p in ps:
                if p.get("legs") and p.get("first_entry_at"):
                    yp.setdefault(p["combo_condition_id"], p)
    combos = list(yp.values())
    random.shuffle(combos)
    print("finished YES combos of those buyers:", len(combos), collections.Counter(p["status"] for p in combos).most_common())
    res = []
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(lambda p: one(p, 3), combos[:cap_combos]):
            res += r
    res = [r for r in res if r["max_age"] <= 1800 and not r["decided"] and r["payout"] is not None]
    print(f"buys kept: {len(res)} on {len({r['cid'] for r in res})} combos")
    json.dump(res, open("combos_replay.json", "w"))

    def house(rs, name):
        paid = sum(r["price"] * r["size"] for r in rs)
        back = sum(r["payout"] for r in rs)
        fair = sum(r["prod"] * r["size"] for r in rs)
        n = len(rs)
        print(f"{name}: {n} buys, buyers paid ${paid:,.0f}, legs said ${fair:,.0f}, combos paid out ${back:,.0f} "
              f"-> the house kept ${100 * (paid - back) / paid if paid else 0:+.2f} per $100 of buyers' money "
              f"(legs-only guess ${100 * (paid - fair) / paid if paid else 0:+.2f}); won {sum(1 for r in rs if r['payout'] > 0)} of {n}")

    print("\n-- The pros as they are (sold at the real price) --")
    house(res, "all buys")
    for k, f in (("2 legs", lambda r: r["legs"] == 2), ("3-4 legs", lambda r: 3 <= r["legs"] <= 4), ("5+ legs", lambda r: r["legs"] >= 5),
                 ("legs under 20c", lambda r: r["prod"] < 0.2), ("legs 20-60c", lambda r: 0.2 <= r["prod"] < 0.6),
                 ("legs 60c+", lambda r: r["prod"] >= 0.6), ("before games", lambda r: not r["in_play"]), ("game running", lambda r: r["in_play"]),
                 ("no same-game legs", lambda r: not r["same_game"])):
        house([r for r in res if f(r)], k)

    print("\n-- Us as the house: quote legs x (1 + markup), only where that beats the pros' price; $25 at risk a buy --")
    tries = 0
    best = None
    for name, f in (("all", lambda r: True), ("2-4 legs, no same game", lambda r: r["legs"] <= 4 and not r["same_game"]),
                    ("long shots under 20c", lambda r: r["prod"] < 0.2)):
        for m in (0.0, 0.02, 0.03, 0.05, 0.10):
            tries += 1
            bets = []
            for r in res:
                if not f(r):
                    continue
                q = r["prod"] * (1 + m)
                if not (q < r["price"] and q < 0.97):
                    continue
                sh = 25 / (1 - q)                     # shares we'd back with $25 of our money
                bets.append({"ev": r["cid"], "t": r["t"], "cost": 25.0, "pay": 0.0 if r["payout"] > 0 else 25 + q * sh})
            c = exam.score(bets, f"paper house {name} +{int(m * 100)}%", tries=tries, log=False, quiet=True)
            print(f"{name:24s} markup +{int(m * 100):2d}%: {len(bets):5d} buys we'd win, {usd(c.get('per100'))} per $100 at risk, "
                  f"luck range {usd(c.get('lo100'))} to {usd(c.get('hi100'))}, halves {usd(c.get('half1'))}/{usd(c.get('half2'))}, {c['verdict']}")
            if c.get("per100") is not None and (best is None or (c.get("lo100") or -1e9) > (best[1].get("lo100") or -1e9)):
                best = (bets, c, name, m)
    if best:
        exam.score(best[0], f"Paper house for Polymarket combos ({best[2]}, legs +{int(best[3] * 100)}%)", tries=tries,
                   src="combos.py replay, backtest/combos.md", log=True)


# ---------------------------------------------------------------- live paper quoter results (quoter/quoter.py on Jan's server)
def q_logs(local=None, sold_only=False):
    """Every line the paper quoter wrote: from a local folder, or the public release `quoter-data`.
    sold_only (bug fix, 27 Dec): the first six days hold ~4.5 million requests nobody bought, and reading them all made
    qstate hit its 5-minute limit in most watch runs. The scoring only ever looks at requests that sold, so the unsold
    ones are counted, not kept: returns (lines, number of all requests). The scores are the same."""
    import gzip
    import io
    import re
    import urllib.request

    def texts():
        if local:
            for fn in sorted(os.listdir(local)):
                if fn.endswith(".jsonl"):
                    yield open(os.path.join(local, fn)).read()
            return
        rel = get("https://api.github.com/repos/palsk1/poly-paper-bot/releases/tags/quoter-data")
        if not isinstance(rel, dict) or rel.get("error"):
            print("no quoter data yet:", rel)
            return
        for a in sorted(rel.get("assets") or [], key=lambda a: a["name"]) if sold_only else rel.get("assets") or []:
            if a["name"].endswith(".jsonl.gz"):
                raw = urllib.request.urlopen(urllib.request.Request(a["browser_download_url"], headers={"User-Agent": "poly-paper-bot"}), timeout=60).read()
                yield gzip.open(io.BytesIO(raw)).read().decode()
    out = []
    if not sold_only:
        for text in texts():
            out += [json.loads(x) for x in text.splitlines() if x.strip()]
        return out
    is_req, rfq = re.compile(r'"k": ?"req"'), re.compile(r'"rfq": ?"([^"]*)"')
    sold, last, n = set(), [], 0            # last = the newest file's unsold requests, tried once more after the next file

    def keep(waiting):
        left = []
        for x in waiting:
            m = rfq.search(x)
            if m is None or m.group(1) in sold:
                r = json.loads(x)
                out.append(r)
            else:
                left.append(x)
        return left
    for text in texts():
        new = []
        for x in text.splitlines():
            if not x.strip():
                continue
            if is_req.search(x):
                new.append(x)
                n += 1
            else:
                r = json.loads(x)
                out.append(r)
                if r.get("k") == "trade" and r.get("rfq"):
                    sold.add(r["rfq"])
        keep(last)                          # a request just before midnight can sell just after it
        last = keep(new)
    return out, n


_leg_cache = {}


def leg_result(tok):
    """1 = this leg's outcome won, 0 = lost, None = not settled yet (Gamma, by CLOB token)."""
    if tok in _leg_cache:
        return _leg_cache[tok]
    r = None
    try:
        ms = get(GAMMA + "/markets", {"clob_token_ids": tok, "closed": "true"})
        for m in (ms if isinstance(ms, list) else []):
            toks = json.loads(m["clobTokenIds"]) if isinstance(m.get("clobTokenIds"), str) else m.get("clobTokenIds") or []
            px = json.loads(m["outcomePrices"]) if isinstance(m.get("outcomePrices"), str) else m.get("outcomePrices") or []
            if tok in toks and px:
                p = float(px[toks.index(tok)])
                r = 1 if p >= 0.99 else 0 if p <= 0.01 else None
    except Exception as e:  # noqa: BLE001
        print("leg lookup failed", tok[:12], e)
    _leg_cache[tok] = r
    return r


# Bug fix (Jan, 17 Nov: "fix it for both strats"). The quoter calls two legs the same game only when Polymarket files
# them under one event id. Some games are filed twice: "Guatemala vs. Canada: O/U 2.5" and "Will Canada win on
# 2026-11-13?" have different event ids but are one match, and such pairs got through rule `main` (two of them lost
# $50 on 13 Nov). From SAME_FIX_FROM on, two legs also count as one game when their team names overlap and their
# start times are within 4 hours. Earlier sales are scored as before, so the 5c pass result stays as it was.
SAME_FIX_FROM = 1794904200   # 2026-11-17 08:30 UTC
def _teams(title):
    """Whole team or player names in a leg title, lower case. 'Guatemala vs. Canada: O/U 2.5' -> {guatemala, canada},
    'Will Canada win on 2026-11-13?' -> {canada}, 'Spread: Heat (-7.5)' -> {heat}, 'Croatia leading at halftime?'
    -> {croatia}, 'Counter-Strike: 33 vs BBL (BO3) - PGL Cluj' -> {33, bbl}. Titles without a name ('Games Total:
    O/U 2.5') give an empty set, so they never match anything."""
    import re
    t = (title or "").strip()

    def clean(x):
        x = re.sub(r"\(.*?\)|\?", " ", x)
        x = re.sub(r"\s+-\s+.*$", "", x.strip())          # ' - BLAST Rivals', ' - Map 1 Winner'
        x = re.sub(r"\s+[-+]?\d+(\.\d+)?$", "", x.strip())  # '(-7.5)' leftovers, 'Montenegro 2'
        return re.sub(r"\s+", " ", x).strip().lower()

    m = re.match(r"Will (.+?) win\b", t, re.I)
    if m:
        return {clean(m.group(1))} - {""}
    m = re.match(r"Will (.+?) end in a draw", t, re.I)
    if m:
        t = m.group(1)
    m = re.match(r"(.+?) leading at halftime", t, re.I)
    if m:
        return {clean(m.group(1))} - {""}
    m = re.match(r"Spread:\s*(.+)", t, re.I)
    if m:
        return {clean(m.group(1))} - {""}
    m = re.match(r"Exact Score:\s*(.+?)\s+\d+\s*-\s*\d+\s+(.+)", t, re.I)
    if m:
        return {clean(m.group(1)), clean(m.group(2))} - {""}
    for seg in t.split(":"):
        if re.search(r"\svs\.?\s", seg, re.I):
            return {clean(x) for x in re.split(r"\svs\.?\s", seg, flags=re.I)} - {""}
    return set()


def same_game_names(toks, names):
    """True when two legs look like one game although Polymarket filed them under different event ids."""
    info = [names.get(t) or {} for t in toks]
    for i in range(len(info)):
        for j in range(i + 1, len(info)):
            a, b = info[i], info[j]
            if a.get("event") and a.get("event") == b.get("event"):
                return True
            ta, tb = _teams(a.get("title")), _teams(b.get("title"))
            if not (ta & tb) or (len(ta) == 2 and len(tb) == 2 and ta != tb):
                continue                       # no shared name, or one team in two different match-ups
            sa, sb = _start_ts(a.get("start")), _start_ts(b.get("start"))
            if sa is None or sb is None or abs(sa - sb) <= 4 * 3600:
                return True
    return False


RIPE_HOURS = 12.0            # fair counting (Jan, 3 Dec): a sale counts once its last game started this long ago


def ripe(toks, names, now, results=None):
    """Fair counting (3 Dec, backtest/combolosses.md). A parlay is a house win the moment one leg loses, but a house
    loss only when its last game has ended, so a score of 'whatever has a result so far' is too rosy: the parlays
    still waiting are mostly future losses. A sale is ripe (may be counted, won or lost) only when its last game
    started RIPE_HOURS or more ago. A leg without a start time (not a game) is ripe once it has a result."""
    for t in toks:
        s = _start_ts((names.get(t) or {}).get("start"))
        if s is None:
            if results is None or results(t) is None:
                return False
        elif s > now - RIPE_HOURS * 3600:
            return False
    return True


def q_match(lines, rule, result=leg_result, stake=25.0, ripe_at=None, legs=None, no_same=False, since=0):
    """Pair each request we priced with the trade that really happened. We 'win' a request when our would-be quote
    is below the price the winning pro got (the buyer takes the cheapest quote). The house's bet: $stake of our
    money backs the parlay failing; we keep it plus the buyer's money if any leg loses, we lose it if all legs win.
    ripe_at (seconds): count a sale only once it is ripe (see ripe()); younger sales are 'pending', won or lost.
    legs=(lo, hi), no_same and since (seconds) are for side scorecards (the 3-6 legs card)."""
    trades = {}
    for x in lines:
        if x.get("k") == "trade" and x.get("rfq"):
            trades[x["rfq"]] = x
    reqs = [x for x in lines if x.get("k") == "req"]
    names = {}
    for x in lines:
        if x.get("k") == "legs":
            names.update(x.get("legs") or {})
    won, pending, bets = [], 0, []
    for r in reqs:
        q = (r.get("quotes") or {}).get(rule)
        tr = trades.get(r.get("rfq"))
        if q is None or not tr or not r.get("in_time"):
            continue
        price = float(tr["price"]) / 1e6 if tr.get("price") is not None else None
        if price is None or not q < price:
            continue
        toks = r.get("tokens") or [lg["token"] for lg in r.get("leg_info") or []]
        if (r.get("seen") or 0) / 1000 < since or (legs and not legs[0] <= len(toks) <= legs[1]):
            continue
        if rule != "all5" and (r.get("seen") or 0) / 1000 >= SAME_FIX_FROM and same_game_names(toks, names):
            continue
        if no_same and (r.get("same_game") or same_game_names(toks, names)):
            continue
        won.append(r)
        if ripe_at is not None and not ripe(toks, names, ripe_at, result):
            pending += 1
            continue
        res = [result(t) for t in toks]
        if 0 in res:
            pay = stake + q * stake / (1 - q)     # parlay failed: we keep our stake and the buyer's money
        elif res and all(x == 1 for x in res):
            pay = 0.0                              # parlay hit: our stake goes to the buyer
        else:
            pending += 1
            continue
        bets.append({"ev": r.get("cid") or r["rfq"], "t": (r.get("seen") or 0) / 1000, "cost": stake, "pay": pay,
                     "price": price, "q": q, "toks": toks, "rfq": r.get("rfq"), "seen_ms": r.get("seen"), "at_ms": tr.get("at")})
    return reqs, trades, won, pending, bets


PULL_GAP_MS = 1500   # "pulled in time" = our price was pulled at least this long before the sale was heard


def pull_at(path, seen_ms, q):
    """First millisecond after our quote at which the legs multiplied (from the listener's price path, quoter.py
    watch, 3 Dec) were at or above our price q, i.e. when a house watching its legs would pull the quote.
    None = never seen before the last read. Same logic as combolosses.pull_time."""
    cur, ev = [], []
    for i, leg in enumerate(path or []):
        first = [x for x in leg if x[0] <= seen_ms][-1:] or leg[:1]
        if not first:
            return None
        cur.append(first[0][1])
        ev += [(x[0], i, x[1]) for x in leg if x[0] > seen_ms]
    if not cur:
        return None
    for t, i, mid in sorted(ev):
        cur[i] = mid
        f = 1.0
        for v in cur:
            f *= v
        if f >= q:
            return t
    return None


def pulled_in_time(b, after):
    """True = a house watching its legs would have pulled this sale's quote in time; False = kept; None = no path."""
    a = after.get(b.get("rfq"))
    if not a or not a.get("path") or not b.get("seen_ms") or not b.get("at_ms"):
        return None
    t = pull_at(a["path"], b["seen_ms"], b["q"])
    return t is not None and t + PULL_GAP_MS <= b["at_ms"]


def qscore(local=None):
    """Score the live paper quoter (pre-registered in backtest/PROTOCOL.md 5c)."""
    import exam
    lines = q_logs(local or os.environ.get("QUOTER_DIR"))
    notes = [x for x in lines if x.get("k") == "note"]
    reqs = [x for x in lines if x.get("k") == "req"]
    print(f"lines {len(lines)}: requests {len(reqs)}, trades {sum(1 for x in lines if x.get('k') == 'trade')}, notes {len(notes)}")
    auth = [x for x in notes if x.get("what") == "auth"]
    if auth:
        print("last login:", auth[-1])
    if not reqs:
        print("No requests seen yet. If logins succeed but nothing arrives, Polymarket doesn't send requests to a quoter that only listens.")
        return
    print("skipped:", collections.Counter((x.get("skip") or "priced").split(" ")[0] for x in reqs).most_common())
    lat = sorted((x["priced"] - x["seen"]) for x in reqs if x.get("priced"))
    if lat:
        print(f"time to price a request: middle {lat[len(lat) // 2]} ms, slowest 1 in 10 {lat[int(len(lat) * 0.9)]} ms; "
              f"in time {sum(1 for x in reqs if x.get('in_time'))} of {len(reqs)}")
    print("legs:", collections.Counter(x["legs"] if isinstance(x.get("legs"), int) else len(x.get("legs") or []) for x in reqs).most_common(8))
    for x in notes:
        if x.get("what") == "counts":
            print("10-min counts:", x.get("counts"), x.get("pricer"))
    for rule in ("main", "m3", "all5"):
        reqs, trades, won, pending, bets = q_match(lines, rule)
        quoted = sum(1 for r in reqs if (r.get("quotes") or {}).get(rule) is not None)
        traded = sum(1 for r in reqs if (r.get("quotes") or {}).get(rule) is not None and r.get("rfq") in trades)
        print(f"\n[{rule}] would quote {quoted}, of those really traded {traded}, we'd have been cheapest on {len(won)}, "
              f"settled {len(bets)}, waiting {pending}")
        if bets:
            c = exam.score(bets, f"Paper combo quoter, live ({rule})", tries=1, prereg=True, src="quoter/quoter.py, combos.py qscore",
                           log=(rule == "main"), quiet=False)
            gap = sum(b["price"] - b["q"] for b in bets) / len(bets)
            print(f"average: we'd quote {100 * gap:.1f}c a share below the pro who won")


def qtest():
    """Offline check of the quoter scoring with made-up lines."""
    L = [{"k": "req", "rfq": "a", "cid": "c1", "dir": "BUY", "seen": 1000, "priced": 1050, "in_time": True,
          "quotes": {"main": 0.30, "m3": 0.29, "all5": 0.30}, "leg_info": [{"token": "t1"}, {"token": "t2"}]},
         {"k": "req", "rfq": "b", "cid": "c2", "dir": "BUY", "seen": 2000, "priced": 2050, "in_time": True,
          "quotes": {"main": 0.50, "m3": 0.49, "all5": 0.50}, "leg_info": [{"token": "t3"}, {"token": "t4"}]},
         {"k": "req", "rfq": "c", "cid": "c3", "dir": "BUY", "seen": 3000, "priced": 3050, "in_time": True,
          "quotes": {"main": 0.40, "m3": 0.39, "all5": 0.40}, "leg_info": [{"token": "t1"}, {"token": "t5"}]},
         {"k": "req", "rfq": "d", "cid": "c4", "dir": "BUY", "seen": 4000, "priced": 4050, "in_time": True,
          "quotes": {"main": 0.20, "m3": 0.19, "all5": 0.20}, "leg_info": [{"token": "t1"}]},
         {"k": "trade", "rfq": "a", "price": 330000}, {"k": "trade", "rfq": "b", "price": 480000},
         {"k": "trade", "rfq": "c", "price": 450000}, {"k": "trade", "rfq": "d", "price": 250000}]
    # pulling: legs 0.5 x 0.4 = 0.20 at our quote; leg 1 reaches 0.6 at 3000 ms -> 0.24 >= q 0.22 -> pulled then
    pth = [[[900, 0.5], [3000, 0.6]], [[950, 0.4], [2000, 0.4]]]
    assert pull_at(pth, 1000, 0.22) == 3000 and pull_at(pth, 1000, 0.30) is None and pull_at([[], []], 1000, 0.2) is None
    af = {"x": {"path": pth}}
    assert pulled_in_time({"rfq": "x", "q": 0.22, "seen_ms": 1000, "at_ms": 4500}, af) is True
    assert pulled_in_time({"rfq": "x", "q": 0.22, "seen_ms": 1000, "at_ms": 4000}, af) is False
    assert pulled_in_time({"rfq": "y", "q": 0.22, "seen_ms": 1000, "at_ms": 4500}, af) is None
    res = {"t1": 1, "t2": 0, "t3": 1, "t4": 1, "t5": None}.get
    reqs, trades, won, pending, bets = q_match(L, "main", result=res)
    # a: cheaper (30 < 33), a leg lost -> we keep $25 + buyer's money; b: pro cheaper, not ours; c: ours, still open;
    # d: ours, its one leg won -> we pay
    assert [r["rfq"] for r in won] == ["a", "c", "d"] and pending == 1, (won, pending)
    assert abs(bets[0]["pay"] - (25 + 0.30 * 25 / 0.70)) < 1e-9 and bets[1]["pay"] == 0.0, bets
    nm = {"g1": {"title": "Guatemala vs. Canada: O/U 2.5", "event": "e1", "start": "2026-11-14 01:00:00+00"},
          "g2": {"title": "Will Canada win on 2026-11-13?", "event": "e2", "start": "2026-11-14 01:00:00+00"},
          "n1": {"title": "Hawks vs. Bulls", "event": "e3", "start": "2026-11-14 00:30:00+00"},
          "n2": {"title": "Spread: Knicks (-7.5)", "event": "e4", "start": "2026-11-14 00:30:00+00"},
          "t1": {"title": "BNP Paribas Nordic Open: Taylor Fritz vs Cameron Norrie", "event": "e5", "start": "2026-11-11 12:00:00+00"},
          "t2": {"title": "BNP Paribas Nordic Open: Casper Ruud vs Holger Rune", "event": "e6", "start": "2026-11-11 15:00:00+00"},
          "s1": {"title": "Will Colombia vs. Chile end in a draw?", "event": "e7", "start": "2026-11-14 01:00:00+00"},
          "s2": {"title": "Colombia vs. Chile: 1st Half O/U 0.5", "event": "e8", "start": "2026-11-14 01:00:00+00"}}
    assert same_game_names(["g1", "g2"], nm) and same_game_names(["s1", "s2"], nm)
    assert not same_game_names(["n1", "n2"], nm) and not same_game_names(["t1", "t2"], nm) and not same_game_names(["g1", "n1"], nm)
    print("quoter scoring test ok")


# Side scorecard (Jan picked it 16 Nov, after a look at 842 settled parlays: sold before any game had started
# +$9.57 per $100 on 132, sold with a game already on -$2.68 on 710). That split was found by looking, so only
# parlays sold from PRE_FROM on count. Same rule `main`, same logs, nothing changes on the server.
PRE_FROM = 1794821400        # 2026-11-16 09:30 UTC
REAL_FROM = 1794873600       # 2026-11-17 00:00 UTC: first full day of logs (before, only ~2 h a night were written)
REAL_STAKE, REAL_POT_MAIN, REAL_POT_L36 = 1.0, 700.0, 300.0   # Jan, 7 Dec: real pots at $1 a parlay
L36_FROM = 1796256000        # 2026-12-03 00:00 UTC: the "3 to 6 legs" side scorecard counts parlays sold from here on


def _start_ts(s):
    """gameStartTime as the quoter logs it ('2026-11-12 19:45:00+00') -> seconds, or None."""
    import datetime as dt
    if not s:
        return None
    s = str(s).replace(" ", "T")
    if s.endswith("+00"):
        s += ":00"
    try:
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def pre_kickoff(toks, seen, names):
    """True when every leg has a known game start and none had started when the request came in."""
    st = [_start_ts((names.get(t) or {}).get("start")) for t in toks]
    return bool(st) and all(x is not None and x > seen for x in st)


GAME_HOURS = 3.0             # a game's result is taken as known this long after its start (our guess, see pot_sim)


def pot_sim(won, trades, results, names, pot=100.0, stake=5.0, now=None, fair=False, rule="main", info=None,
            early_free=False):
    """Jan, 17 Nov: "I wouldn't have started with more than 100 dollars". Replays the main rule's would-be sales in
    the order they came, with a real pot: each parlay ties up `stake` from its sale until it settles, and a sale is
    skipped when free cash is under `stake`. The logs don't say when a parlay settled, so it is taken as GAME_HOURS
    after the start of the first losing leg (we keep the money as soon as one leg loses) or of the last leg (all won).
    Unsettled parlays stay tied up. Returns taken bets [(sale s, cost, pnl)] oldest first, skipped count, open count.
    rule: which quote prices the parlay ("all5" for the 3-6 legs card). info (a dict): gets "cash", the free money
    at the end, and "low_free", the least free money it ever had.
    early_free (Jan, 9 Dec, 3-6 legs card): with fair=True, a sale that is not ripe yet but already has a losing leg
    (a house win) gives its $1 + winnings back to the pot GAME_HOURS after that leg's start, like real money would,
    but is still left out of the taken list (the P&L line) until it is ripe, so the fair count is unchanged."""
    now = now or time.time()
    events = []                      # (sale s, free s or None, pnl or None, counted in taken)
    for r in sorted(won, key=lambda r: r.get("seen") or 0):
        toks = r.get("tokens") or [lg["token"] for lg in r.get("leg_info") or []]
        q = r["quotes"][rule]
        rs = [results.get(t) for t in toks]
        st = [_start_ts((names.get(t) or {}).get("start")) for t in toks]
        sale = (r.get("seen") or 0) / 1000
        counted = True
        if fair and not ripe(toks, names, now, results.get):
            free, pnl = None, None                 # too young to count fairly, won or lost (see ripe())
            if early_free and 0 in rs:
                lost = [s for s, v in zip(st, rs) if v == 0 and s]
                free = (min(lost) if lost else sale) + GAME_HOURS * 3600
                pnl, counted = stake * q / (1 - q), False
        elif 0 in rs:
            lost = [s for s, v in zip(st, rs) if v == 0 and s]
            free = (min(lost) if lost else sale) + GAME_HOURS * 3600
            pnl = stake * q / (1 - q)
        elif rs and all(v == 1 for v in rs):
            free = (max([s for s in st if s] or [sale])) + GAME_HOURS * 3600
            pnl = -stake
        else:
            free, pnl = None, None
        events.append((sale, None if free is None else max(free, sale), pnl, counted))
    held, taken, skipped, cash, low = [], [], 0, pot, pot      # held: (free s, pnl)
    for sale, free, pnl, counted in events + [(now, None, None, False)]:
        keep = []
        for f, p in held:
            if f is not None and f <= sale:
                cash += stake + p
            else:
                keep.append((f, p))
        held = keep
        if sale >= now:
            break                                    # the last entry only frees what has finished by now
        if cash < stake - 1e-9:
            skipped += 1
            continue
        cash -= stake
        low = min(low, cash)
        held.append((free, pnl))
        if pnl is not None and counted:
            taken.append((sale, stake, pnl))
    if info is not None:
        info.update(cash=round(cash, 2), low_free=round(low, 2))
    open_n = sum(1 for f, p in held if p is None or f > now)
    return taken, skipped, open_n


def prefetch_legs(lines, names, cache, now, calls=150, batch=20, workers=8):
    """Bug fix (11 Dec, Jan: "is legs 36 working as intended? graph looks weird"). qstate looked results up one leg at
    a time, at most 300 a run, always oldest sale first. About 300 old legs never get a result (cancelled e-sports
    matches, "by 2027" markets), so every run spent its 300 look-ups on the same legs and the ~1,000 legs behind them
    (games over for days) were never asked. Their parlays kept their $1 tied up forever, which filled the 3-6 legs
    card's $300 pot by 8 Dec. Now every leg of a sold request whose game started GAME_HOURS+ ago (or has no start
    time) and has no result yet is asked 20 at a time, newest game first, up to `calls` calls a run.
    Returns the set of legs asked this run."""
    from concurrent.futures import ThreadPoolExecutor
    sold = {x["rfq"]: x for x in lines if x.get("k") == "trade" and x.get("rfq") and x.get("price") is not None}

    def ours(x):                                   # a sale we'd have won with any of our prices
        tr = sold.get(x.get("rfq"))
        qs = [v for k, v in (x.get("quotes") or {}).items() if k in ("main", "all5") and isinstance(v, (int, float))]
        return tr and x.get("in_time") and qs and min(qs) < float(tr["price"]) / 1e6
    want = set()
    for x in lines:
        if x.get("k") == "req" and ours(x):
            for t in x.get("tokens") or [lg["token"] for lg in x.get("leg_info") or []]:
                if t not in cache:
                    st = _start_ts((names.get(t) or {}).get("start"))
                    if st is None or st <= now - GAME_HOURS * 3600:
                        want.add(t)
    order = sorted(want, key=lambda t: -(_start_ts((names.get(t) or {}).get("start")) or 0))
    chunks = [order[i:i + batch] for i in range(0, len(order), batch)][:calls]

    def job(chunk):
        got = {}
        try:
            ms = bot.http_json(GAMMA + "/markets", {"clob_token_ids": chunk, "closed": "true", "limit": 100})
        except Exception as e:  # noqa: BLE001
            print("leg batch failed", e)
            return got
        for m in ms if isinstance(ms, list) else []:
            try:
                toks = json.loads(m["clobTokenIds"]) if isinstance(m.get("clobTokenIds"), str) else m.get("clobTokenIds") or []
                px = json.loads(m["outcomePrices"]) if isinstance(m.get("outcomePrices"), str) else m.get("outcomePrices") or []
            except (ValueError, KeyError):
                continue
            for i, t in enumerate(toks):
                if t in chunk and i < len(px):
                    p = float(px[i])
                    if p >= 0.99 or p <= 0.01:
                        got[t] = 1 if p >= 0.99 else 0
        return got
    found = 0
    with ThreadPoolExecutor(workers) as ex:
        for got in ex.map(job, chunks):
            cache.update(got)
            found += len(got)
    asked = {t for c_ in chunks for t in c_}
    print("legs without a result", len(order), "asked", len(asked), "found", found)
    return asked


def legcheck(path="state/quoter.json"):
    """Dry run of prefetch_legs on the saved scoreboard (probe cmb_legcheck): how many legs without a result Gamma
    answers now. Writes nothing."""
    old = json.load(open(path))
    cache = dict(old.get("leg_results") or {})
    lines = q_logs(os.environ.get("QUOTER_DIR"))
    names = {}
    for x in lines:
        if x.get("k") == "legs":
            names.update(x.get("legs") or {})
    n0 = len(cache)
    prefetch_legs(lines, names, cache, time.time())
    print("results before", n0, "after", len(cache))
    now = time.time()
    _, trades, lw, _, _ = q_match(lines, "all5", result=cache.get, ripe_at=now, legs=(3, 6), no_same=True, since=L36_FROM)
    for pot in (300.0, 700.0, 1e6):
        info = {}
        tk, sk, on = pot_sim(lw, trades, cache, names, pot=pot, stake=REAL_STAKE, now=now, fair=True, rule="all5",
                             info=info, early_free=True)
        days = collections.defaultdict(lambda: [0, 0.0])
        for t, _, p in tk:
            d = days[time.strftime("%m-%d", time.gmtime(t))]
            d[0] += 1
            d[1] += p
        print("3-6 legs pot", pot, "taken", len(tk), "skipped", sk, "open", on, info, "pnl", round(sum(p for _, _, p in tk), 2),
              {k: (v[0], round(v[1], 2)) for k, v in sorted(days.items())})


def qstate(path="state/quoter.json", min_age=1500, max_lookups=300):
    """Small scoreboard of the paper combo quoter for the dashboard (run by watch, at most every 25 min)."""
    import exam
    old = {}
    try:
        old = json.load(open(path))
    except (OSError, ValueError):
        pass
    if old.get("generated_ts") and time.time() - old["generated_ts"] < min_age:
        print("quoter state is fresh, skipped")
        return
    lines, asked_n = q_logs(os.environ.get("QUOTER_DIR"), sold_only=True)
    if not lines:
        return
    cache = {k: v for k, v in (old.get("leg_results") or {}).items()}
    lookups = [0]

    def res(tok):
        if tok in cache:
            return cache[tok]
        if lookups[0] >= max_lookups:
            return None
        lookups[0] += 1
        r = leg_result(tok)
        if r is not None:
            cache[tok] = r
        return r

    now = time.time()
    names = {}
    for x in lines:
        if x.get("k") == "legs":
            for tok, info in (x.get("legs") or {}).items():
                names[tok] = info
    asked = prefetch_legs(lines, names, cache, now)
    lookups[0] = max(0, max_lookups - 50)          # one-by-one look-ups are only a fallback now (bug fix, 11 Dec)

    def res(tok):                                  # noqa: F811
        if tok in cache:
            return cache[tok]
        if tok in asked or lookups[0] >= max_lookups:
            return None
        lookups[0] += 1
        r = leg_result(tok)
        if r is not None:
            cache[tok] = r
        return r

    reqs, trades, won, pending, bets = q_match(lines, "main", result=res, ripe_at=now)
    def listing(rs_, rule="main"):
        """The newest 30 finished and 30 waiting parlays from these sales, with their legs, for the dashboard lists."""
        out_ = []
        for r in sorted(rs_, key=lambda r: r.get("seen") or 0, reverse=True):
            toks = r.get("tokens") or [lg["token"] for lg in r.get("leg_info") or []]
            rs = [cache.get(t) for t in toks]
            q = r["quotes"][rule]
            price = float(trades[r["rfq"]]["price"]) / 1e6
            if not ripe(toks, names, now, cache.get):
                end, gain = "waiting", None
            elif 0 in rs:
                end, gain = "kept", round(25 * q / (1 - q), 2)
            elif rs and all(v == 1 for v in rs):
                end, gain = "paid", -25.0
            else:
                end, gain = "waiting", None
            out_.append({"t": (r.get("seen") or 0) / 1000, "q": round(q, 4), "price": round(price, 4), "end": end, "gain": gain,
                         "legs": [{"title": (names.get(t) or {}).get("title") or "unknown market",
                                   "out": (names.get(t) or {}).get("out") or "", "res": v} for t, v in zip(toks, rs)]})
        return [x for x in out_ if x["end"] != "waiting"][:30] + [x for x in out_ if x["end"] == "waiting"][:30]

    recent = listing(won)
    heard = sum(int((x.get("pricer") or {}).get("heard", 0)) for x in lines if x.get("k") == "note" and x.get("what") == "counts")
    last = max((x.get("t") or 0) for x in lines)
    c = exam.score(bets, "Paper combo quoter, live (main)", tries=1, prereg=True, log=False, quiet=True) if bets else {}
    paid = sum(b["cost"] for b in bets)
    back = sum(b["pay"] for b in bets)
    # every finished bet as [seconds, money at risk, money back]: the dashboard builds the same card, graph and
    # worst case from this as for any paper-bot strategy
    every = [[round(b_.get("t") or 0), round(b_["cost"], 2), round(b_["pay"], 2)] for b_ in sorted(bets, key=lambda b_: b_.get("t") or 0)]
    out = {"generated_ts": time.time(), "last_seen": last / 1000 if last else None,
           "days": sorted({time.strftime("%Y-%m-%d", time.gmtime((x.get("t") or 0) / 1000)) for x in lines if x.get("t")}),
           "heard": heard, "priced": asked_n, "trades": len(trades), "would_win": len(won), "settled": len(bets),
           "waiting": pending, "won_by_house": sum(1 for b in bets if b["pay"] > 0),
           "pnl": round(back - paid, 2), "at_risk": round(paid, 2), "all": every, "per100": c.get("per100"), "lo100": c.get("lo100"), "hi100": c.get("hi100"),
           "verdict": c.get("verdict") if bets else "Too early to tell",
           "rule": "2-4 legs, no two legs from the same game, our price = the legs multiplied, +5%, $25 at risk a bet",
           "fair_count": f"a parlay counts once its last game started {RIPE_HOURS:.0f} hours ago (since 3 Dec)",
           "pass_rule": "Pass (fixed 11 Nov): above +$1.00 per $100 and both halves ahead, at 1 Jan or 1,000 finished bets",
           "bets": recent, "leg_results": cache}
    pb = [b_ for b_ in bets if b_["t"] >= PRE_FROM and pre_kickoff(b_["toks"], b_["t"], names)]
    pw = [r for r in won if (r.get("seen") or 0) / 1000 >= PRE_FROM
          and pre_kickoff(r.get("tokens") or [lg["token"] for lg in r.get("leg_info") or []], (r.get("seen") or 0) / 1000, names)]
    pc = exam.score(pb, "Paper combo quoter, before kick-off only (main)", tries=1, log=False, quiet=True) if pb else {}
    out["pre"] = {"from": PRE_FROM, "would_win": len(pw), "settled": len(pb), "waiting": len(pw) - len(pb),
                  "won_by_house": sum(1 for b_ in pb if b_["pay"] > 0),
                  "pnl": round(sum(b_["pay"] - b_["cost"] for b_ in pb), 2), "per100": pc.get("per100"),
                  "all": [[round(b_["t"]), round(b_["cost"], 2), round(b_["pay"], 2)] for b_ in sorted(pb, key=lambda b_: b_["t"])],
                  "bets": listing(pw)}
    # Side scorecard "3 to 6 legs" (Jan picked it on 3 Dec after the loss review, backtest/combolosses.md: 2-leg
    # parlays were half of all losses). Same logs and price (legs x 1.05), 3-6 legs, no two legs from one game, only
    # parlays sold from L36_FROM on. "nostale" = the same without sales where a leg had moved 5%+ against us by the
    # time the buyer said yes (the listener's 'after' lines): what a house that pulls stale quotes might keep.
    _, _, lw, lpend, lb = q_match(lines, "all5", result=res, ripe_at=now, legs=(3, 6), no_same=True, since=L36_FROM)
    lc = exam.score(lb, "Paper combo quoter, 3 to 6 legs", tries=1, log=False, quiet=True) if lb else {}
    after = {x["rfq"]: x for x in lines if x.get("k") == "after"}

    def fresh(b_):
        a = after.get(b_.get("rfq"))
        if not a or any(m is None for m in a.get("mids") or [None]):
            return None
        fa = 1.0
        for m in a["mids"]:
            fa *= m
        return fa < b_["q"] * 1.05
    ns = [b_ for b_ in lb if fresh(b_)]
    out["legs36"] = {"from": L36_FROM, "would_win": len(lw), "settled": len(lb), "waiting": lpend,
                     "won_by_house": sum(1 for b_ in lb if b_["pay"] > 0),
                     "pnl": round(sum(b_["pay"] - b_["cost"] for b_ in lb), 2), "per100": lc.get("per100"),
                     "all": [[round(b_["t"]), round(b_["cost"], 2), round(b_["pay"], 2)] for b_ in sorted(lb, key=lambda b_: b_["t"])],
                     "nostale": {"settled": len(ns), "stale": sum(1 for b_ in lb if fresh(b_) is False),
                                 "pnl": round(sum(b_["pay"] - b_["cost"] for b_ in ns), 2)},
                     "bets": listing(lw, "all5")}
    # "Main, with pulling" (Jan: "Go", 7 Dec, backtest/combolosses.md "Pull test"): the main card's own finished sales
    # that carry a price path (sold from 3 Dec on), scored twice: as they ran, and without the sales whose legs reached
    # our price at least PULL_GAP_MS before the buyer's yes was heard (what a house that pulls stale quotes keeps).
    pp = [(b_, pulled_in_time(b_, after)) for b_ in bets if b_["t"] >= L36_FROM]
    pp = [(b_, x) for b_, x in pp if x is not None]
    kept = [b_ for b_, x in pp if not x]
    out["pulled"] = {"from": L36_FROM, "gap_ms": PULL_GAP_MS, "settled": len(pp), "pulled": len(pp) - len(kept),
                     "pnl_all": round(sum(b_["pay"] - b_["cost"] for b_, _ in pp), 2),
                     "pnl_kept": round(sum(b_["pay"] - b_["cost"] for b_ in kept), 2),
                     "at_risk_all": round(sum(b_["cost"] for b_, _ in pp), 2),
                     "at_risk_kept": round(sum(b_["cost"] for b_ in kept), 2),
                     "all": [[round(b_["t"]), round(b_["cost"], 2), round(b_["pay"], 2)] for b_ in sorted(kept, key=lambda b_: b_["t"])]}
    # Real pots at $1 a parlay (Jan, 7 Dec: the cards showed "-$2,300 free" because they count every sale as if money
    # never ran out; he picked "$700 main, $300 for 3-6"). Same sales, replayed in order with pot_sim: a parlay is only
    # taken when $1 is free, and its $1 is stuck until its games end. The per-$100 scores above stay as they are.
    def real_pot(won_, pot, rule, since, early_free=False):
        info = {}
        tk, sk, on = pot_sim([r for r in won_ if (r.get("seen") or 0) / 1000 >= since], trades, cache, names,
                             pot=pot, stake=REAL_STAKE, now=now, fair=True, rule=rule, info=info,
                             early_free=early_free)
        by = {(r.get("seen") or 0) / 1000: r for r in won_}
        return {"pot": pot, "stake": REAL_STAKE, "from": since, "taken": len(tk), "skipped": sk, "open": on,
                "cash": info.get("cash"), "low_free": info.get("low_free"), "pnl": round(sum(p for _, _, p in tk), 2),
                "all": [[round(t), c, round(p, 2)] for t, c, p in tk],
                "bets": listing([by[t_] for t_, _, _ in tk if t_ in by], rule)}
    out["realpot"] = real_pot(won, REAL_POT_MAIN, "main", REAL_FROM)
    out["legs36"]["realpot"] = real_pot(lw, REAL_POT_L36, "all5", L36_FROM, early_free=True)
    taken, skipped, open_n = pot_sim(won, trades, cache, names, now=now, fair=True)
    by_sale = {(r.get("seen") or 0) / 1000: r for r in won}
    pot_list = listing([by_sale[t_] for t_, _, _ in taken if t_ in by_sale])
    out["pot100"] = {"pot": 100.0, "stake": 5.0, "game_hours": GAME_HOURS, "taken": len(taken), "skipped": skipped,
                     "open": open_n, "pnl": round(sum(p for _, _, p in taken), 2),
                     "all": [[round(t), c, round(p, 2)] for t, c, p in taken], "bets": pot_list}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(out, open(path, "w"), separators=(",", ":"))
    print({k: v for k, v in out.items() if k not in ("leg_results", "bets", "all", "pre", "legs36", "pot100", "pulled", "realpot")},
          {k: v for k, v in out["legs36"].items() if k not in ("all", "bets", "realpot")},
          {k: v for k, v in out["realpot"].items() if k not in ("all", "bets")},
          {k: v for k, v in out["legs36"]["realpot"].items() if k not in ("all", "bets")},
          {k: v for k, v in out["pre"].items() if k != "all"},
          {k: v for k, v in out["pot100"].items() if k != "all"}, "lookups", lookups[0], "listed", len(recent))


def usd(x):
    return "n/a" if x is None else (f"+${x:.2f}" if x >= 0 else f"-${-x:.2f}")


def money(local=None, edge=None):
    """Jan, 25 Nov: "how much would we need minimum to get combo house to work?" (backtest/combo_money.md).
    Replays the main rule's sales from the full logging days (17-22 Nov; set QUOTER_DIR to a folder of the unpacked
    day files, or it reads the release) with a real bank. Polymarket lets a quoter fill only part of a request
    (docs: "Quote Partial Fills"), so each parlay puts up min(stake, the buyer's whole size) of house money. Settle
    time as in pot_sim (GAME_HOURS after the deciding leg's start). Prints the buyers' sizes, hours locked, most
    parlays out at once, and per bank: share of sales taken, real result, expected a month at the scorecard's
    per-$100 (and its luck ends), worst drop and worst day."""
    import heapq
    st = json.load(open("state/quoter.json"))
    edge = edge or (st.get("per100"), st.get("lo100"), st.get("hi100"))
    lines = q_logs(local or os.environ.get("QUOTER_DIR"))
    lines = [x for x in lines if (x.get("t") or 0) / 1000 >= SAME_FIX_FROM - 8.5 * 3600]   # 17 Nov 00:00 UTC on
    cache = st.get("leg_results") or {}
    _, _, won, _, _ = q_match(lines, "main", result=lambda t: cache.get(t))
    names = {}
    for x in lines:
        if x.get("k") == "legs":
            names.update(x.get("legs") or {})
    rows = []
    for r in won:
        toks, q = r.get("tokens") or [], r["quotes"]["main"]
        rs = [cache.get(t) for t in toks]
        sts = [_start_ts((names.get(t) or {}).get("start")) for t in toks]
        sale = (r.get("seen") or 0) / 1000
        if 0 in rs:
            lost = [s for s, v in zip(sts, rs) if v == 0 and s]
            free, win = (min(lost) if lost else sale) + GAME_HOURS * 3600, True
        elif rs and all(v == 1 for v in rs):
            free, win = max([s for s in sts if s] or [sale]) + GAME_HOURS * 3600, False
        else:
            continue
        buyer = float(r.get("size") or 0) / 1e6                  # BUY requests are sized in dollars
        rows.append({"sale": sale, "free": max(free, sale), "q": q, "win": win, "house": buyer * (1 - q) / q, "buyer": buyer})
    rows.sort(key=lambda x: x["sale"])
    if not rows:
        print("no settled sales")
        return
    days = (rows[-1]["sale"] - rows[0]["sale"]) / 86400

    def pct(a, p):
        a = sorted(a)
        return a[int(p * (len(a) - 1))]
    hrs = [(x["free"] - x["sale"]) / 3600 for x in rows]
    print(f"{len(rows)} settled sales in {days:.1f} days ({len(rows) / days:.0f} a day), house won {sum(x['win'] for x in rows)}")
    print(f"buyer's ticket: middle ${pct([x['buyer'] for x in rows], .5):.2f}, 1 in 10 over ${pct([x['buyer'] for x in rows], .9):.0f}; "
          f"house money for the whole ticket: middle ${pct([x['house'] for x in rows], .5):.0f}, 1 in 10 over ${pct([x['house'] for x in rows], .9):.0f}")
    print(f"hours locked: middle {pct(hrs, .5):.1f}, 1 in 10 over {pct(hrs, .9):.1f}, 1 in 100 over {pct(hrs, .99):.0f}")
    ev = sorted([(x["sale"], 1) for x in rows] + [(x["free"], -1) for x in rows])
    c = m = 0
    for _, v in ev:
        c += v
        m = max(m, c)
    print(f"most parlays out at once: {m}")
    for bank, s in [(300, 1), (500, 1), (1000, 1), (1000, 2), (2000, 2), (5000, 5), (10000, 10)]:
        cash, held, pnl, took, turn, curve, day = bank, [], 0.0, 0, 0.0, [], collections.defaultdict(float)
        for x in rows:
            while held and held[0][0] <= x["sale"]:
                _, mny, p = heapq.heappop(held)
                cash += mny + p
            need = min(s, x["house"])
            if need > cash:
                continue
            p = need * x["q"] / (1 - x["q"]) if x["win"] else -need
            cash -= need
            heapq.heappush(held, (x["free"], need, p))
            took, pnl, turn = took + 1, pnl + p, turn + need
            curve.append(pnl)
            day[time.strftime("%d", time.gmtime(x["sale"]))] += p
        pk = dd = 0.0
        for v in curve:
            pk, dd = max(pk, v), max(dd, pk - v)
        mo = turn / days * 30 / 100
        print(f"bank ${bank}, ${s} a parlay: took {took} of {len(rows)}, result ${pnl:.0f} (${pnl / days * 30:.0f} a month), "
              f"expected a month ${mo * edge[0]:.0f} (luck ends ${mo * edge[1]:.0f} to ${mo * edge[2]:.0f}), "
              f"worst drop ${dd:.0f}, worst day ${min(day.values()):.0f}")


def stale(local=None):
    """Last-look check (25 Nov, Jan: "do we need more testing?"). The listener reads a sold parlay's legs again when
    the sale is heard ('after' lines, quoter.py after_sale). A new house has no last look, so it is bound even when
    the legs moved while the buyer took his 10 seconds. A sale counts as 'stale' when the legs multiplied after the
    sale are above our quote: the parlay was then worth more than we sold it for, and a pro with last look would have
    said no. Prints how many of our would-be sales were stale and the house result on stale vs other sales."""
    import exam
    lines = q_logs(local or os.environ.get("QUOTER_DIR"))
    after = {x["rfq"]: x for x in lines if x.get("k") == "after"}
    st = json.load(open("state/quoter.json")) if os.path.exists("state/quoter.json") else {}
    cache = st.get("leg_results") or {}
    _, _, won, pending, bets = q_match(lines, "main", result=lambda t: cache[t] if t in cache else (leg_result(t) if not local else None))
    by_t = {(r.get("seen") or 0) / 1000: r for r in won}
    groups = {"stale": [], "fine": [], "no after line": []}
    for b in bets:
        r = by_t.get(b["t"])
        a = after.get(r["rfq"]) if r else None
        if not a or any(m is None for m in a.get("mids") or [None]):
            groups["no after line"].append(b)
            continue
        fair_after = 1.0
        for m in a["mids"]:
            fair_after *= m
        groups["stale" if fair_after > b["q"] else "fine"].append(b)
    print(f"{len(won)} would-be sales, {len(bets)} settled, {pending} waiting, {len(after)} after lines")
    for k, bs in groups.items():
        if not bs:
            print(f"{k}: none")
            continue
        pnl = sum(x["pay"] - x["cost"] for x in bs)
        c = exam.score(bs, f"Combo house sales, {k}", tries=1, log=False, quiet=True)
        print(f"{k}: {len(bs)} sales, house result ${pnl:.0f} at $25 a parlay, {c.get('per100')} per $100 ({c.get('verdict')})")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "peek"
    t0 = time.time()
    {"peek": peek, "peek2": peek2, "peek3": peek3, "run": run, "replay": replay, "qscore": qscore, "qtest": qtest, "qstate": qstate, "legcheck": legcheck,
     "money": money, "stale": stale}[cmd]()
    print(f"done in {time.time() - t0:.0f}s")
