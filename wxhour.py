#!/usr/bin/env python3
"""Kalshi's hourly temperature rounds (7 Dec 2026, Jan: "do the weather dig"): KXTEMPNYCHS and friends.
PAPER ONLY. Reads public Kalshi data and public weather readings, never trades.

    python3 wxhour.py look     # probe nfx_wxhour_look: what these rounds are (series, rules, one event in full,
                               # the live number's shape, an order book, how much trades)
    python3 wxhour.py fetch S  # probe nfx_wxhour_fetch_<series>: every settled hour since 1 Oct: the rungs, 1-minute
                               # bid / ask of the whole hour, every trade, Kalshi's temperature index by the minute
                               # (resumable, saves as it goes) -> bt_cache/nf/wxhour/

How they work (contract terms NYCWINDEX.pdf): every hour one event, about 10 rungs one degree apart ("47 or above").
It settles on the Kalshi Weather Index at the full hour: the average of 8 airport stations' one-minute readings
(Synoptic Data), one value a minute, each PUBLISHED 5 MINUTES AFTER ITS MINUTE. So at the close the newest number
anyone sees on Kalshi is 5-6 minutes old, and whoever reads the stations directly is 5 minutes ahead.
"""
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import k15x
import kcrypto as kc
import yesno

import trackstore

kget = yesno.kget


def P(*a):
    print(*a, flush=True)


def cut(x, n=2500):
    s = json.dumps(x, indent=1, default=str)
    return s[:n] + (" ...(cut)" if len(s) > n else "")


def look(arg=None):
    res = kget("/series", {"include_volume": "true"})
    rows = [s for s in (res.get("series") or []) if "TEMP" in str(s.get("ticker")) or "temperature" in str(s.get("title")).lower()]
    P(f"series with TEMP / temperature in the name: {len(rows)}")
    for s in sorted(rows, key=lambda s: str(s.get("ticker"))):
        P(f"  {s.get('ticker')} | {s.get('title')} | {s.get('frequency')} | fee {s.get('fee_type')} x{s.get('fee_multiplier')} | vol {s.get('volume') or s.get('volume_fp')}")
    hourly = [s for s in rows if str(s.get("frequency")).lower() in ("hourly", "one_off", "custom") or str(s.get("ticker")).endswith(("H", "HS"))]
    now = int(time.time())
    for s in hourly:
        tk = s["ticker"]
        P(f"\n===== {tk}")
        try:
            P(cut(kget(f"/series/{tk}").get("series"), 3000))
            ms = kget("/markets", {"series_ticker": tk, "status": "settled", "limit": 1000, "min_close_ts": now - 2 * 86400}).get("markets") or []
            evs = {}
            for m in ms:
                evs.setdefault(m.get("event_ticker"), []).append(m)
            vol = sum(float(m.get("volume_fp") or m.get("volume") or 0) for m in ms)
            P(f"settled in the last 2 days: {len(ms)} markets in {len(evs)} events, {vol:.0f} contracts")
            for e, mm in list(sorted(evs.items()))[-3:]:
                P(f" event {e}: " + "; ".join(f"{m.get('ticker').split('-')[-1]} {m.get('yes_sub_title')} res={m.get('result')} vol={m.get('volume_fp') or m.get('volume')} open={m.get('open_time')} close={m.get('close_time')} exp={m.get('expiration_value')}" for m in sorted(mm, key=lambda m: str(m.get('ticker')))))
            if ms:
                P("one settled market in full:", cut(ms[0], 4000))
                tr = kget("/markets/trades", {"ticker": ms[0]["ticker"], "limit": 1000}).get("trades") or []
                P(f"its trades: {len(tr)}; first rows:", cut(tr[:3], 1200))
            op = kget("/markets", {"series_ticker": tk, "status": "open", "limit": 100}).get("markets") or []
            P(f"open now: {len(op)} markets: " + "; ".join(f"{m.get('ticker')} bid {m.get('yes_bid_dollars')} ask {m.get('yes_ask_dollars')} close {m.get('close_time')}" for m in op[:30]))
            for ev in sorted({m.get("event_ticker") for m in op})[:2] + sorted(evs)[-1:]:
                try:
                    P(f"event {ev}:", cut(kget(f"/events/{ev}").get("event"), 1500))
                    ld = kget(f"/live_data/events/{ev}")
                    d = (ld.get("live_data") or {}).get("details") or {}
                    ts = d.get("timeseries") or []
                    P(f"live_data keys {list((ld.get('live_data') or {}).keys())}, details keys {list(d.keys())}, timeseries {len(ts)} points")
                    P("details without the series:", cut({k: v for k, v in d.items() if k != "timeseries"}, 2500))
                    P("first 2 / last 3 points:", cut(ts[:2] + ts[-3:], 2500))
                except Exception as e:
                    P(f"event {ev} failed: {e}")
            if op:
                P("book of the first open market:", cut(kget(f"/markets/{op[0]['ticker']}/orderbook"), 1500))
        except Exception as e:
            P(f"{tk} failed: {e}")


SERIES = ["KXTEMPNYCHS", "KXTEMPMIAH", "KXTEMPLAXHS", "KXTEMPCHIHS"]   # the four that trade (7 Dec 2026)
CACHE = os.path.join(k15x.ROOT, "bt_cache", "nf", "wxhour")
MIN_VOL = 20       # prices and trades only for rungs that traded at least this many contracts


def wp(series, kind):
    os.makedirs(CACHE, exist_ok=True)
    return os.path.join(CACHE, f"{kind}_{series}.json.gz")


def wx_idx(ev):
    """Kalshi's temperature index for one hour's event: {second: [temp_f, 1 if status normal else 0]} (None = failed)."""
    try:
        d = (kget(f"/live_data/events/{ev}").get("live_data") or {}).get("details") or {}
    except Exception:
        return None
    out = {}
    for q in d.get("timeseries") or []:
        v = q.get("v")
        if isinstance(v, dict) and v.get("temp_f") is not None:
            out[str(int(q.get("t") or 0) // 1000)] = [float(v["temp_f"]), 1 if v.get("status") == "normal" else 0]
    return out


def fetch(arg=None):
    t_go = time.time()
    budget = float(os.environ.get("WX_MIN", "200")) * 60
    kc.LOOKBACK_MIN = 61
    k15x.TAPE_SEC = 3700
    t1 = int(time.time()) - 2400
    for series in (arg.split(",") if arg else SERIES):
        t_s = time.time()
        old = {m["t"]: m for m in (k15x.rj(wp(series, "markets"), []) or [])}
        for m in k15x.list_all(series, k15x.START, t1):
            old[m["t"]] = m
        ms = sorted(old.values(), key=lambda m: m["close"])
        k15x.wj(wp(series, "markets"), ms)
        P(f"{series}: {len(ms)} settled rungs in {len({m['ev'] for m in ms})} hours, "
          f"{k15x.iso(ms[0]['close']) if ms else '-'} to {k15x.iso(ms[-1]['close']) if ms else '-'}, "
          f"{sum(m['vol'] for m in ms):,.0f} contracts ({time.time() - t_s:.0f}s)")
        if not ms:
            continue
        ix = k15x.rj(wp(series, "idx"), {}) or {}
        evs = sorted({m["ev"] for m in ms if m["ev"] not in ix}, reverse=True)
        bad = 0
        with ThreadPoolExecutor(4) as ex:
            for c0 in range(0, len(evs), 400):
                part = evs[c0:c0 + 400]
                for e, kv in zip(part, ex.map(wx_idx, part)):
                    if kv is None:
                        bad += 1
                    else:
                        ix[e] = kv
                k15x.wj(wp(series, "idx"), ix)
                P(f"   index {c0 + len(part)}/{len(evs)} ({time.time() - t_s:.0f}s)")
        P(f"  index: {len(evs)} asked, {bad} failed, {sum(1 for v in ix.values() if v)} hours with numbers ({time.time() - t_s:.0f}s)")
        act = [m for m in ms if m["vol"] >= MIN_VOL]
        cs = k15x.rj(wp(series, "candles"), {}) or {}
        kc._SAVE[0] = lambda: k15x.wj(wp(series, "candles"), cs)
        kc._BATCH_OK[0] = None
        kc.fetch_candles(act, cs)
        kc._SAVE[0] = None
        k15x.wj(wp(series, "candles"), cs)
        P(f"  prices: {sum(1 for m in act if cs.get(m['t']))} of {len(act)} rungs ({time.time() - t_s:.0f}s)")
        tr = k15x.rj(wp(series, "trades"), {}) or {}
        want = [m for m in sorted(act, key=lambda m: -m["close"]) if m["t"] not in tr]
        bad = 0
        with ThreadPoolExecutor(kc.WORKERS) as ex:
            for c0 in range(0, len(want), 400):
                part = want[c0:c0 + 400]
                for m, out in zip(part, ex.map(k15x.tape, part)):
                    if out is None:
                        bad += 1
                    else:
                        tr[m["t"]] = out
                k15x.wj(wp(series, "trades"), tr)
                P(f"   trades {c0 + len(part)}/{len(want)} ({time.time() - t_s:.0f}s)")
                if time.time() - t_go > budget:
                    break
        P(f"  trade lists: {len(want)} asked, {bad} failed, {len(tr)} kept, {sum(len(v) for v in tr.values()):,} trades, "
          f"empty lists {sum(1 for v in tr.values() if not v)} ({time.time() - t_s:.0f}s)")
        if time.time() - t_go > budget:
            P("time budget used up; run again to continue")
            break


# ================================================================ replay
MINS = (15, 10, 8, 6, 5, 4, 3, 2, 1)
LAG_K, LAG_R = 6, 1     # minutes: Kalshi's public number is 5-6 minutes behind; a direct station feed about 1
EPS = 1e-9
NAMES = {"KXTEMPNYCHS": "New York", "KXTEMPMIAH": "Miami", "KXTEMPLAXHS": "Los Angeles", "KXTEMPCHIHS": "Chicago"}


def load(series):
    ms = k15x.rj(wp(series, "markets"), []) or []
    cs = k15x.rj(wp(series, "candles"), {}) or {}
    tr = k15x.rj(wp(series, "trades"), {}) or {}
    ix = k15x.rj(wp(series, "idx"), {}) or {}
    ws = []
    for m in ms:
        c = {r[0]: r[1:] for r in cs.get(m["t"]) or [] if r and r[0]}
        if not c or m["t"] not in tr or m.get("strike") is None:
            continue
        kc.fix_cents(c)
        kv = {int(k): v[0] for k, v in (ix.get(m["ev"]) or {}).items()}
        ws.append({**m, "c": c, "tr": tr[m["t"]], "kv": kv})
    return ws


def cushion(kv, t, lag, close, strike, side, k=None):
    """(plain, with drift, degrees): how many usual moves the newest KNOWN temperature (minute <= t - lag) sits on our
    side of the rung, for the minutes still to go until the full hour. Drift = the last 30 minutes' trend carried on."""
    if k is None:
        k = (int(t) - 60 * lag) // 60 * 60
        for _ in range(10):
            if k in kv:
                break
            k -= 60
        else:
            return None, None, None
    elif k not in kv:
        return None, None, None
    d = [kv[k - 60 * i] - kv[k - 60 * (i + 1)] for i in range(60) if (k - 60 * i) in kv and (k - 60 * (i + 1)) in kv]
    if len(d) < 30:
        return None, None, None
    h = max((close - k) / 60.0, 0.5)
    sd = (sum(x * x for x in d) / len(d)) ** 0.5 * h ** 0.5
    if sd <= 0:
        sd = 0.02 * h ** 0.5
    sign = 1 if side == "yes" else -1
    slope = (kv[k] - kv[k - 1800]) / 30.0 if (k - 1800) in kv else 0.0
    gap = (kv[k] - strike) * sign
    return gap / sd, (kv[k] + slope * h - strike) * sign / sd, gap


def feed_ready(series):
    """{minute: second when every station's reading for it had reached Kalshi's public per-station feed} from the
    `lat` download. With all readings in, the index for that minute is known exactly (it is their plain average)."""
    d = k15x.rj(os.path.join(CACHE, f"feed_{CITY[series]}.json.gz"), {}) or {}
    out = {}
    for k, v in d.items():
        ls = [x[2] for x in v[3] if x[1] is not None and x[2] is not None]
        if v[0] is not None and ls:
            out[int(k)] = int(k) + max(ls)
    return out


def table(series):
    """One row per rung and minute left: side, best bid / ask, cushions (Kalshi's late number and a 1-minute-late
    station feed, plain and with drift), contracts sold under / at the bid / 1c above after that minute, and the
    first real buy of that side in the next 60 s. Cached as a pickle."""
    import pickle
    path = os.path.join(CACHE, f"table3_{series}.pkl")
    src = wp(series, "trades")
    if os.path.exists(path) and os.path.exists(src) and os.path.getmtime(path) > os.path.getmtime(src):
        return pickle.load(open(path, "rb"))
    out = []
    ready = feed_ready(series)
    for w in load(series):
        tab = {}
        tr = w["tr"] or []
        for m in MINS:
            t = w["close"] - 60 * m
            row = w["c"].get(t)
            side = k15x.leader(row) if row else None
            if not side:
                continue
            bid, ask, _, _ = kc.side_view(row, side)
            lt = eq = eq1 = 0.0
            hit = None
            sell, buy = ("n", "y") if side == "yes" else ("y", "n")
            for ts, yp, n, tk in tr:
                if ts <= t:
                    continue
                px = yp if side == "yes" else 1 - yp
                if tk == sell:
                    if px < bid - EPS:
                        lt += n
                    elif px <= bid + EPS:
                        eq += n
                    elif px <= bid + 0.01 + EPS:
                        eq1 += n
                elif tk == buy and ts < t + 60:
                    if hit is None:
                        hit = [px, 0.0, ts]
                    if int(ts) == int(hit[2]) and abs(px - hit[0]) < EPS:
                        hit[1] += n
            zk, zkd, gk = cushion(w["kv"], t, LAG_K, w["close"], w["strike"], side)
            zr, zrd, gr = cushion(w["kv"], t, LAG_R, w["close"], w["strike"], side)
            lags = tuple(cushion(w["kv"], t, L, w["close"], w["strike"], side)[0] for L in (2, 3, 4, 5))
            kf = next((k for k in range(int(t) - 60, int(t) - 660, -60) if ready.get(k, 1e18) <= t), None)
            zf, zfd, gf = cushion(w["kv"], t, 0, w["close"], w["strike"], side, k=kf) if kf else (None, None, None)
            tab[m] = (side, bid, ask, (zk, zkd, zr, zrd, gk, gr) + lags + (zf, zfd, gf, None if kf is None else (t - kf) / 60),
                      lt, eq, eq1, hit[0] if hit else None, hit[1] if hit else 0.0)
        if tab:
            out.append({"tk": w["t"], "s": series, "close": w["close"], "res": w["res"], "tab": tab, "strike": w["strike"], "vol": w["vol"],
                        "settle": w.get("settle"), "end": w["kv"].get(w["close"])})
    pickle.dump(out, open(path, "wb"))
    return out


CUSH = {"kalshi": 0, "kalshi+drift": 1, "station": 2, "station+drift": 3, "kalshi degrees": 4, "station degrees": 5,
        "2 min late": 6, "3 min late": 7, "4 min late": 8, "5 min late": 9, "feed": 10, "feed+drift": 11}


def rows_of(tabs, start, end, level, bar, style, cush="kalshi"):
    """The first minute from `start` down to `end` where the rung fits: one bet per rung."""
    ci = CUSH[cush]
    out = []
    for w in tabs:
        for m in MINS:
            if m > start or m < end:
                continue
            r = w["tab"].get(m)
            if not r:
                continue
            side, bid, ask, zs, lt, eq, eq1, hpx, hn = r
            z = zs[ci]
            if bid < level - EPS or bid >= 1 - EPS or (bar is not None and (z is None or z < bar)):
                continue
            if style == "take":
                if hpx is None or hpx > 0.99 + EPS or hpx < level - EPS:
                    continue
                price, sold = hpx, hn
            elif style == "front" and bid + 0.01 < ask - EPS:
                price, sold = round(bid + 0.01, 2), lt + eq + eq1
            else:
                price, sold = bid, lt
            out.append({"tk": w["tk"], "s": w["s"], "t": w["close"] - 60 * m, "close": w["close"], "side": side, "price": price,
                        "sold": sold, "won": w["res"] == side, "z": z, "m": m, "taker": style == "take"})
            break
    return out


def line(rows, days, usd=10):
    import collections
    bs = k15x.bets_of(rows, usd)
    n, lost, cost, pnl, per = k15x.card(bs)
    byday = collections.defaultdict(float)
    for b in bs:
        byday[int(b["t"]) // 86400] += b["pay"] - b["cost"]
    return (f"{n} bets, {lost} lost, {k15x.money(pnl)} total, {k15x.money(pnl / max(days, 1))} a day, "
            f"{k15x.money(per)} per $100, worst day {k15x.money(min(byday.values()) if byday else 0)}"), bs, pnl


def name_of(g):
    return f"{g[0]} to {g[1]} min, bid {g[2] * 100:.0f}c+, cushion {g[3] or 'none'}{'' if g[3] is None else ' on ' + g[5]}, {g[4]}"


def run(arg=None):
    """Tables for backtest/wxhour.md: what the rounds look like, how often a late favourite flips, the real bot's bid,
    a grid of settings (first half of the days picks, second half checks), and what a faster weather feed would add."""
    import exam
    log = arg == "log"
    tabs = {s: table(s) for s in SERIES if os.path.exists(wp(s, "trades"))}
    for s in SERIES:
        tabs.setdefault(s, [])
    every = sum(len(t) for t in tabs.values())
    # Kalshi keeps its temperature number for about the last 44 days only: the test uses the hours that have it
    tabs = {s: [w for w in t if w["end"] is not None] for s, t in tabs.items()}
    allt = [w for s in SERIES for w in tabs[s]]
    P(f"traded rungs downloaded: {every}; with Kalshi's temperature number: {len(allt)}")
    if not allt:
        P("no data")
        return
    d0, d1 = min(w["close"] for w in allt) // 86400, max(w["close"] for w in allt) // 86400
    days = d1 - d0 + 1
    mid = (d0 + d1 + 1) // 2 * 86400
    P(f"{len(allt)} traded rungs, {len({(w['s'], w['close']) for w in allt})} city-hours, {k15x.iso(d0 * 86400)[:10]} to {k15x.iso(d1 * 86400)[:10]} ({days} days)")
    for s in SERIES:
        t = tabs[s]
        chk = [(w["end"], w["settle"]) for w in t if w["end"] is not None and w["settle"] is not None]
        same = sum(1 for a, b in chk if abs(a - b) < 0.011)
        P(f"  {NAMES[s]}: {len(t)} rungs, {len({w['close'] for w in t})} hours; index at the full hour = settle value in {same} of {len(chk)}")
    P("\n## How often does the leading side lose? (all four cities, by minutes left and best bid)")
    P("| Minutes left | Bid 85-89c | 90-94c | 95-96c | 97-98c | 99c |")
    P("|---|---|---|---|---|---|")
    for m in MINS:
        cells = []
        for lo, hi in ((0.85, 0.895), (0.90, 0.945), (0.95, 0.965), (0.97, 0.985), (0.99, 0.995)):
            g = [w for w in allt if m in w["tab"] and lo - EPS <= w["tab"][m][1] <= hi]
            lost = sum(1 for w in g if w["res"] != w["tab"][m][0])
            cells.append(f"{lost} of {len(g)}" + (f" (1 in {len(g) / lost:.0f})" if lost else ""))
        P(f"| {m} | " + " | ".join(cells) + " |")
    P("\n## Where is the temperature when a 95c+ side still loses? (4 minutes left)")
    for name, gi in (("Kalshi's number (6 min old)", 4), ("station feed (1 min old)", 5)):
        g = [(w["tab"][4][3][gi], w["res"] == w["tab"][4][0]) for w in allt
             if 4 in w["tab"] and w["tab"][4][1] >= 0.95 - EPS and w["tab"][4][3][gi] is not None]
        P(f"{name}: degrees on our side of the rung -> lost of bets")
        for lo, hi in ((-9, 0), (0, 0.25), (0.25, 0.5), (0.5, 1), (1, 2), (2, 99)):
            gg = [ok for d, ok in g if lo <= d < hi]
            P(f"  {lo} to {hi}: {sum(1 for ok in gg if not ok)} of {len(gg)}")
    live = (5, 1, 0.95, 2.3, "front", "kalshi")
    P("\n## The real bot's bid (5 to 1 min left, best bid 95c+, 1c in front, cushion 2.3 on Kalshi's number), $10 bids")
    for s in SERIES + ["ALL"]:
        t = allt if s == "ALL" else tabs[s]
        P(f"- {NAMES.get(s, 'All four')}: {line(rows_of(t, *live), days)[0]}")
    for usd in (4, 20, 50):
        P(f"- All four at ${usd} bids: {line(rows_of(allt, *live), days, usd)[0]}")
    c = exam.score(line(rows_of(allt, *live), days)[1], "Real Kalshi bid rule on hourly temperature rounds (4 cities), $10 bids, tape fills",
                   tries=1, src="wxhour.py run, backtest/wxhour.md", status="dropped", log=log, quiet=True)
    P(f"  exam: {c['verdict']}")
    grid = [(a, b, lv, bar, st, cu) for a in (15, 10, 6, 3) for b in (1, 2) if a >= b for lv in (0.90, 0.95, 0.97)
            for st in ("front", "join", "take")
            for bar, cu in [(None, "kalshi")] + [(x, y) for x in (1.5, 2.3, 3.0, 4.0) for y in ("kalshi", "kalshi+drift", "feed", "feed+drift")]]
    P(f"\n## Settings grid: {len(grid)} settings; first half of the days picks, second half checks ($10 bids, all four cities)")
    h1 = [w for w in allt if w["close"] < mid]
    h2 = [w for w in allt if w["close"] >= mid]
    dh1, dh2 = (mid // 86400 - d0), (d1 - mid // 86400 + 1)
    res = []
    for g in grid:
        r1, b1, p1 = line(rows_of(h1, *g), dh1)
        r2, b2, p2 = line(rows_of(h2, *g), dh2)
        res.append((g, len(b1), p1 / max(dh1, 1), len(b2), p2 / max(dh2, 1), r1, r2))
    for label, pick in (("Kalshi's finished number only, 5-6 minutes old (what the bot's check uses today)", lambda g: "feed" not in g[5]),
                        ("with Kalshi's free per-station feed at its real arrival times (about 2.5 minutes old)", lambda g: "feed" in g[5])):
        P(f"\n### {label}")
        sub = [r for r in res if pick(r[0]) and r[1] >= 60]
        sub.sort(key=lambda r: -r[2])
        P("| Setting | First half: bets | a day | Second half: bets | a day |")
        P("|---|---|---|---|---|")
        for g, n1, a1, n2, a2, _, _ in sub[:10]:
            P(f"| {name_of(g)} | {n1} | {k15x.money(a1)} | {n2} | {k15x.money(a2)} |")
        both = [r for r in sub if r[2] > 0 and r[4] > 0]
        P(f"{len(sub)} settings with 60+ first-half bets; ahead in the first half {sum(1 for r in sub if r[2] > 0)}, "
          f"ahead in both halves {len(both)}; of the first-half top 10, ahead in the second half: {sum(1 for r in sub[:10] if r[4] > 0)}")
        if sub:
            g = sub[0][0]
            c = exam.score(line(rows_of(h2, *g), dh2)[1], f"Hourly temperature, best first-half setting ({name_of(g)}), fresh half, $10",
                           tries=len(sub), prereg=True, src="wxhour.py run, backtest/wxhour.md", status="dropped", log=log, quiet=True)
            P(f"Best first-half setting on the fresh half: {sub[0][6]}; exam: {c['verdict']}")
    P("\n## Same bid, Kalshi's late number against a station feed (whole period, 5 to 1 min, 95c+, 1c in front)")
    for bar in (1.5, 2.3, 3.0, 4.0):
        for cu in ("kalshi", "feed", "station", "kalshi+drift", "feed+drift"):
            P(f"- cushion {bar} on {cu}: {line(rows_of(allt, 5, 1, 0.95, bar, 'front', cu), days)[0]}")
    P("\n## How late may the weather feed be? (5 to 1 min, 95c+, 1c in front, cushion 2.3, $10 bids)")
    ages = sorted(w["tab"][3][3][13] for w in allt if 3 in w["tab"] and w["tab"][3][3][13] is not None)
    if ages:
        P(f"Age of the newest complete minute in the per-station feed when we look: middle {ages[len(ages) // 2]:.0f} min, "
          f"9 in 10 within {ages[len(ages) * 9 // 10]:.0f} min, worst {ages[-1]:.0f} min; no complete minute in the last 10: "
          f"{sum(1 for w in allt if 3 in w['tab'] and w['tab'][3][3][13] is None)} of {sum(1 for w in allt if 3 in w['tab'])} looks")
    for cu in ("station", "2 min late", "feed", "3 min late", "4 min late", "5 min late", "kalshi"):
        r1 = line(rows_of(h1, 5, 1, 0.95, 2.3, "front", cu), dh1)[0]
        r2 = line(rows_of(h2, 5, 1, 0.95, 2.3, "front", cu), dh2)[0]
        P(f"- {'1 min late' if cu == 'station' else '6 min late (Kalshi finished number)' if cu == 'kalshi' else 'per-station feed, real arrival times' if cu == 'feed' else cu}: first half {r1} | second half {r2}")
    P("\n## Plain versions, no cushion at all (6 to 1 min left, $10 bids): first half | second half")
    for lv in (0.90, 0.95, 0.97):
        for st in ("front", "join", "take"):
            g = (6, 1, lv, None, st, "kalshi")
            P(f"- bid {lv * 100:.0f}c+, {st}: {line(rows_of(h1, *g), dh1)[0]} | {line(rows_of(h2, *g), dh2)[0]}")
    P("\n## Candidates at other bid sizes (whole period)")
    for nm, g in (("real rule on Kalshi's number", live), ("real rule on the per-station feed", (5, 1, 0.95, 2.3, "front", "feed")),
                  ("per-station feed, cushion 1.5 with drift, 90c+, 10 to 1 min", (10, 1, 0.90, 1.5, "front", "feed+drift")),
                  ("no cushion, 90c+, 1c in front, 6 to 1 min", (6, 1, 0.90, None, "front", "kalshi"))):
        for usd in (10, 20, 50, 100):
            P(f"- {nm}, ${usd}: {line(rows_of(allt, *g), days, usd)[0]}")
        bs = line(rows_of(allt, *g), days)[1]
        c = exam.score(bs, f"Hourly temperature: {nm}, $10", tries=len(grid), src="wxhour.py run, backtest/wxhour.md", status="lead", log=log, quiet=True)
        import collections
        wk = collections.defaultdict(float)
        for b in bs:
            wk[int(b["t"]) // (7 * 86400)] += b["pay"] - b["cost"]
        P(f"  exam: {c['verdict']}; weeks ahead {sum(1 for v in wk.values() if v > 0)} of {len(wk)}: " + ", ".join(k15x.money(v, 0) for _, v in sorted(wk.items())))
    P("\n## Backward look: who was right late? Every real trade of the last 10 minutes")
    buyers()


def buyers():
    """Every real trade in the last 10 minutes, both parties: each by the price it paid for its own side, and whether
    it was the one in a hurry (crossed the gap, pays the fee) or the one whose waiting order was hit (no fee)."""
    P("| Minutes left | Own side bought at | In a hurry: contracts | per $100 after fee | Waiting: contracts | per $100 |")
    P("|---|---|---|---|---|---|")
    agg = {}
    for s in SERIES:
        if not os.path.exists(wp(s, "trades")):
            continue
        for w in load(s):
            for ts, yp, n, tk in w["tr"]:
                left = (w["close"] - ts) / 60
                if left < 0 or left > 10 or tk not in ("y", "n"):
                    continue
                mb = "10-5" if left > 5 else "5-2" if left > 2 else "2-0"
                for side, px in (("y", yp), ("n", 1 - yp)):
                    won = (w["res"] == "yes") == (side == "y")
                    pb = "under 50c" if px < 0.5 else "50-80c" if px < 0.8 else "80-90c" if px < 0.9 else "90-95c" if px < 0.95 else "95-99c"
                    hurry = tk == side
                    a = agg.setdefault((mb, pb, hurry), [0.0, 0.0, 0.0])
                    a[0] += n
                    a[1] += n * px + (0.07 * n * px * (1 - px) if hurry else 0.0)
                    a[2] += n if won else 0.0
    for mb in ("10-5", "5-2", "2-0"):
        for pb in ("under 50c", "50-80c", "80-90c", "90-95c", "95-99c"):
            h, q = agg.get((mb, pb, True)), agg.get((mb, pb, False))
            f = lambda a: (f"{a[0]:,.0f} | {k15x.money((a[2] - a[1]) / a[1] * 100)}" if a and a[1] > 0 else "- | -")
            P(f"| {mb} | {pb} | {f(h)} | {f(q)} |")


CITY = {"KXTEMPNYCHS": "nyc", "KXTEMPMIAH": "miami", "KXTEMPLAXHS": "la-coastal", "KXTEMPCHIHS": "chicago"}


def feed(arg=None):
    """Live look at Kalshi's public per-station feed (GET /live_data/weather/{city}?detailed=true, no key): how soon
    after its minute does each station's reading show, and what does the answer look like? Three looks, 25 s apart."""
    cities = set()
    for s in SERIES:
        try:
            ev = (kget("/markets", {"series_ticker": s, "status": "open", "limit": 1}).get("markets") or [{}])[0].get("event_ticker")
            d = (kget(f"/live_data/events/{ev}").get("live_data") or {}).get("details") or {}
            P(f"{s}: city id {d.get('city')}")
            cities.add(d.get("city"))
        except Exception as e:
            P(f"{s}: {e}")
    for i in range(3):
        for city in sorted(c for c in cities if c):
            now = time.time()
            try:
                res = kget(f"/live_data/weather/{city}", {"last_sec": 720, "detailed": "true"})
            except Exception as e:
                P(f"{city}: failed {e}")
                continue
            ts = res.get("timeseries") or []
            P(f"\n{city} at {time.strftime('%H:%M:%S', time.gmtime(now))} UTC, config {res.get('config_version')}, {len(ts)} points; keys {sorted(res.keys())}")
            if i == 0 and ts:
                P("first point in full:", cut(ts[0], 3000))
            for q in ts:
                t = int(q.get("t") or 0) / 1000
                st = q.get("stations") or []
                got = [x for x in st if x.get("temp_f") is not None]
                lags = sorted(round((x.get("received_at_ms") or 0) / 1000 - t) for x in got if x.get("received_at_ms"))
                P(f"  minute {time.strftime('%H:%M', time.gmtime(t))} (age {now - t:.0f}s): v={q.get('v')} status={q.get('status')} "
                  f"contributors={q.get('contributors')} stations with a reading {len(got)}/{len(st)} codes={sorted(str(x.get('code')) for x in st)} "
                  f"seconds from minute to receipt: {lags}")
        if i < 2:
            time.sleep(25)


def lat(arg=None):
    """History of the per-station feed: for every minute, when each station's reading reached Kalshi. Saves per city
    {minute: [v, status, [[station, temp_f, seconds late, code, source], ...]]} -> bt_cache/nf/wxhour/feed_<city>.json.gz"""
    days = int(arg or 46)
    for s in SERIES:
        city = CITY[s]
        path = os.path.join(CACHE, f"feed_{city}.json.gz")
        os.makedirs(CACHE, exist_ok=True)
        out = k15x.rj(path, {}) or {}
        end = int(time.time()) // 3600 * 3600
        bad = 0
        for h0 in range(end - days * 86400, end, 6 * 3600):
            if str(h0) in out and str(h0 + 6 * 3600 - 60) in out:
                continue
            try:
                res = kget(f"/live_data/weather/{city}", {"from": h0 * 1000, "to": (h0 + 6 * 3600 - 60) * 1000, "detailed": "true"})
            except Exception as e:
                bad += 1
                if bad <= 3:
                    P(f"  {city} {k15x.iso(h0)} failed: {str(e)[:200]}")
                continue
            for q in res.get("timeseries") or []:
                t = int(q.get("t") or 0) // 1000
                out[str(t)] = [q.get("v"), str(q.get("status"))[:3], q.get("receipt_basis"),
                               [[x.get("station_id"), x.get("temp_f"),
                                 None if not x.get("received_at_ms") else round(x["received_at_ms"] / 1000 - t, 1),
                                 x.get("code"), x.get("source")] for x in q.get("stations") or []]]
            if (h0 // (6 * 3600)) % 8 == 0:
                k15x.wj(path, out)
                P(f"  {city} to {k15x.iso(h0)}: {len(out)} minutes")
        k15x.wj(path, out)
        P(f"{city}: {len(out)} minutes kept, {bad} calls failed")


def dry(arg=None):
    """Live dry run of the two paper cards' code (bot.kmaker_wx / kmaker_wz / kmaker_place), nothing saved: what the
    feed gives right now, every open rung with both cushions, then the bids each card would make if the hour ended
    within `arg` minutes (default 60, so it shows something at any time of the hour)."""
    import bot
    import kfxfast
    now = time.time()
    for s_ in SERIES:
        got = bot.kmaker_wx(s_)
        if not got:
            P(f"{s_}: no feed")
            continue
        sl, fd = got["slow"], got["feed"]
        P(f"\n{s_} ({NAMES[s_]}): finished minutes {len(sl)}, newest {now - max(sl):.0f} s old = {sl[max(sl)]:.2f}F; "
          f"with the per-thermometer minutes {len(fd)}, newest {now - max(fd):.0f} s old = {fd[max(fd)]:.2f}F; "
          f"minutes only in the feed: {[(round(now - k), round(v, 2)) for k, v in sorted(fd.items()) if k not in sl]}")
        ms = bot.kmaker_open_markets(s_, 40)
        P(f"  open rungs: {len(ms)}")
        for m in sorted(ms, key=lambda m: bot.fnum(m.get("floor_strike"), 0)):
            close = bot.parse_iso(m.get("close_time"))
            yb, ya = bot.kpx(m, "yes_bid"), bot.kpx(m, "yes_ask")
            side = "yes" if ((yb or 0) + (ya or 1)) / 2 >= 0.5 else "no"
            st = bot.fnum(m.get("floor_strike"), None)
            zs, a1 = bot.kmaker_wz(s_, st, close.timestamp(), side, "slow")
            zf, a2 = bot.kmaker_wz(s_, st, close.timestamp(), side, "feed")
            P(f"  {m.get('ticker')} strike {st} type {m.get('strike_type')} closes in {(close.timestamp() - now) / 60:.1f} min, "
              f"listed yes {yb}/{ya}, side {side}, cushion slow {None if zs is None else round(zs, 2)} (age {a1 and round(a1)}s), "
              f"feed {None if zf is None else round(zf, 2)} (age {a2 and round(a2)}s)")
    wide = float(arg or 60)
    for n in ("kc_maker_temp", "kc_maker_temp_slow"):
        r = bot.CFG["rules"][n]
        old = (r.get("max_minutes_left"), r.get("min_minutes_left"))
        if n == "kc_maker_temp":
            r["max_minutes_left"] = wide
        else:
            bot.CFG["rules"]["kc_maker_temp"]["max_minutes_left"] = wide
        new = kfxfast.look({}, n)
        P(f"\n{n} with up to {wide:.0f} min left: {len(new)} bid(s)")
        for tk, o in sorted(new.items()):
            P(f"  {tk} {o['side']} {o['price'] * 100:.0f}c x{o['shares']} (best bid {o['bid'] * 100:.0f}c, ask {o['ask'] * 100:.0f}c, "
              f"{o['minutes_left']} min left, cushion {o.get('wx_z')}, reading {o.get('wx_age_s')} s old, queue {o['queue']})")

def livecheck(arg=None):
    """Jan, 8 Dec: "check why weather is trading so little". Downloads the newest hours (fetch + 3 days of the feed's
    arrival times), then replays the cards' exact rule on the hours the live cards ran and puts it next to what
    kc_maker_temp / kc_maker_temp_slow really bid (state/tracks.json): which rungs history would have bet, which the
    live loop bid, which it missed, and how many bets really traded."""
    if arg != "nofetch":
        fetch()
        lat("3")
    import pickle
    for s in SERIES:     # the tables are cached: drop them so the new hours are in
        p = os.path.join(CACHE, f"table3_{s}.pkl")
        if os.path.exists(p):
            os.remove(p)
    tracks = trackstore.load(os.path.join(k15x.ROOT, "state"))
    import calendar
    t0 = calendar.timegm((2026, 12, 7, 13, 0, 0))     # the cards' first live look
    t1 = int(time.time()) - 3 * 3600
    for card, cush in (("kc_maker_temp", "feed"), ("kc_maker_temp_slow", "kalshi")):
        tr = tracks.get(card) or {}
        live = set(tr.get("done") or []) | {c.get("ticker") for c in tr.get("closed") or []}
        filled = {c.get("ticker") for c in tr.get("closed") or []}
        P(f"\n===== {card} (cushion on {cush}), hours closing {k15x.iso(t0)} to {k15x.iso(t1)}")
        tot = {"h": 0, "hf": 0, "l": 0, "lf": 0, "both": 0}
        for sr in SERIES:
            tabs = [w for w in table(sr) if t0 <= w["close"] <= t1]
            rows = rows_of(tabs, 5, 1, 0.95, 2.3, "front", cush)
            hs = {r["tk"]: r for r in rows}
            hf = {tk for tk, r in hs.items() if int(10 / r["price"] + EPS) and int(r["sold"] or 0) >= 1}
            ls = {tk for tk in live if tk.startswith(sr + "-") and t0 <= _close_of(tk, tabs, t1) <= t1}
            lf = ls & filled
            hours = len({w["close"] for w in tabs})
            P(f"{NAMES[sr]}: {hours} hours, {len(tabs)} traded rungs; history rule: {len(hs)} bids, {len(hf)} with a real trade into them; "
              f"live: {len(ls)} bids, {len(lf)} bought; both bid the same rung {len(set(hs) & ls)}")
            for tk in sorted(set(hs) | ls):
                r = hs.get(tk)
                w = next((w for w in tabs if w["tk"] == tk), None)
                tag = ("BOTH" if tk in ls else "HIST only") if r else "LIVE only"
                P(f"   {tag:9} {tk} " + (f"at {r['m']} min, {r['side']} {r['price'] * 100:.0f}c, cushion {r['z']:.2f}, sold into it {r['sold']:.0f}, won {r['won']}" if r else "")
                  + (f" | live bought: {tk in filled}" if tk in ls else ""))
                if r and tk not in ls and w:
                    P("             minute by minute (left: side bid/ask cushion): " + "; ".join(
                        f"{m}: {w['tab'][m][0]} {w['tab'][m][1] * 100:.0f}/{w['tab'][m][2] * 100:.0f} "
                        f"{'-' if w['tab'][m][3][CUSH[cush]] is None else round(w['tab'][m][3][CUSH[cush]], 2)}" for m in (6, 5, 4, 3, 2, 1) if m in w["tab"]))
            for k, v in (("h", hs), ("hf", hf), ("l", ls), ("lf", lf), ("both", set(hs) & ls)):
                tot[k] += len(v)
        P(f"TOTAL {card}: history {tot['h']} bids / {tot['hf']} traded; live {tot['l']} bids / {tot['lf']} bought; same rung {tot['both']}")


def _close_of(tk, tabs, t1):
    """The hour's close from the ticker (26DEC0709 = 7 Dec, 09:00 New York = 14:00 UTC in winter)."""
    import calendar
    w = next((w for w in tabs if w["tk"] == tk), None)
    if w:
        return w["close"]
    try:
        c = tk.split("-")[1]
        mon = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"].index(c[2:5]) + 1
        return calendar.timegm((2000 + int(c[:2]), mon, int(c[5:7]), int(c[7:9]) + 5, 0, 0))
    except (IndexError, ValueError):
        return -1


# ---- hobby weather stations near the index airports (7 Dec, Jan: "Do it") ----
AIRPORTS = {
    "nyc": {"KLGA": (40.777, -73.873), "KEWR": (40.692, -74.169), "KTEB": (40.850, -74.061), "KCDW": (40.875, -74.281),
            "KHPN": (41.067, -73.708), "KFRG": (40.729, -73.413), "KSMQ": (40.626, -74.670), "KISP": (40.795, -73.100)},
    "miami": {"KMIA": (25.793, -80.291), "KFLL": (26.072, -80.153), "KFXE": (26.197, -80.171), "KOPF": (25.907, -80.278),
              "KPMP": (26.247, -80.111)},
    "chicago": {"KORD": (41.979, -87.905), "KMDW": (41.786, -87.752), "KARR": (41.772, -88.476), "KDPA": (41.908, -88.249),
                "KPWK": (42.114, -87.902)},
    "la-coastal": {"KLAX": (33.942, -118.408), "KHHR": (33.923, -118.335), "KLGB": (33.818, -118.152),
                   "KSMO": (34.016, -118.451), "KSNA": (33.676, -117.868)},
}
HOBBY_BOX = 0.05      # degrees around the airport, about 5 km


def amb(lat_, lon_, box=HOBBY_BOX):
    """Ambient Weather Network's public map (no key): stations in a box, each with its newest reading."""
    import urllib.request
    from urllib.parse import quote
    dx = box / max(0.2, __import__("math").cos(lat_ * 3.14159 / 180))
    q = [("$publicBox[0][0]", lon_ - dx), ("$publicBox[0][1]", lat_ - box), ("$publicBox[1][0]", lon_ + dx),
         ("$publicBox[1][1]", lat_ + box), ("$limit", 300)]
    url = "https://lightning.ambientweather.net/devices?" + "&".join(f"{quote(k, safe='$')}={v}" for k, v in q)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        d = json.loads(r.read().decode())
    out = []
    for x in (d.get("data") if isinstance(d, dict) else d) or []:
        ld = x.get("lastData") or {}
        c = ((x.get("info") or {}).get("coords") or {}).get("coords") or {}
        if ld.get("tempf") is None or not ld.get("dateutc"):
            continue
        out.append([str(x.get("_id") or x.get("macAddress") or "")[-10:], c.get("lat"), c.get("lon"),
                    int(ld["dateutc"]) // 1000, ld.get("tempf"), ld.get("created_at") and int(ld["created_at"]) // 1000])
    return out


def hobby_score(lead=2):
    """Do the hobby stations show the official number early? Reads every bt_cache/nf/wxhour/hobby_*.json.gz.
    Test 1: the hobby stations' change over the minutes Kalshi's feed has not shown yet against the city number's
    change. Test 2: the official thermometers report whole degrees Celsius, so line the hobby stations up at every
    official step and let them call the next one, against the plain guess "nothing changed"."""
    import collections
    import glob
    import statistics as st
    tot = collections.Counter()
    for f in sorted(glob.glob(os.path.join(CACHE, "hobby_*.json.gz"))):
        d = k15x.rj(f, {}) or {}
        P(f"\n{os.path.basename(f)} from {k15x.iso(d['start'])}: {len(d['rec'])} hobby stations, "
          f"{sum(len(r['obs']) for r in d['rec'].values())} readings")
        for city, off in (d.get("official") or {}).items():
            mins = sorted(int(k) for k in off)
            idx = {m: off[str(m)][0] for m in mins if off[str(m)][0] is not None}
            ready, cel = {}, collections.defaultdict(dict)
            for m in mins:
                ls = [x[2] for x in off[str(m)][1] if x[1] is not None and x[2] is not None]
                if ls and off[str(m)][0] is not None:
                    ready[m] = m + max(ls)
                for sid, tf, _l in off[str(m)][1]:
                    if tf is not None:
                        cel[sid[:4]][m] = (tf - 32) / 1.8
            hs = collections.defaultdict(lambda: collections.defaultdict(dict))
            for key, r in d["rec"].items():
                c, ap, sid = key.split("|")
                if c == city:
                    for ts, tf, seen in r["obs"]:
                        hs[ap][sid][ts // 60 * 60] = (tf, seen)
            # test 1
            rows = []
            for tau in range(d["start"] + 900, max(mins) - 60, 60):
                ks = [m for m, rt in ready.items() if rt <= tau]
                if not ks:
                    continue
                k = max(ks)
                for j in range(tau // 60 * 60, k, -60):
                    apd = []
                    for ap in hs:
                        ds = [o[j][0] - o[k][0] for o in hs[ap].values() if j in o and o[j][1] <= tau and k in o]
                        if len(ds) >= 3:
                            apd.append(st.median(ds))
                    if len(apd) >= len(hs) - 1 and apd and j in idx and k in idx:
                        rows.append((j - k, idx[j] - idx[k], sum(apd) / len(apd)))
                        break
            if rows:
                n = len(rows)
                rms = lambda v: (sum(x * x for x in v) / len(v)) ** 0.5
                sxx = sum(r[2] ** 2 for r in rows)
                beta = sum(r[1] * r[2] for r in rows) / sxx if sxx else 0
                P(f"  {city}: {n} looks, hobby readings {st.mean(r[0] for r in rows) / 60:.1f} min ahead of the feed; city number moved "
                  f"{rms([r[1] for r in rows]):.3f} F in that time, hobby stations {rms([r[2] for r in rows]):.3f} F; miss after adding the hobby "
                  f"move {rms([r[1] - r[2] for r in rows]):.3f} F (best weight {beta:.2f}: {rms([r[1] - beta * r[2] for r in rows]):.3f} F)")
            # test 2
            cc = collections.Counter()
            err = collections.defaultdict(lambda: [0, 0])
            for ap, c in cel.items():
                an = {}
                for o in hs[ap].values():
                    if len(o) < 100:
                        continue
                    mu = st.mean(v[0] for v in o.values())
                    for m, v in o.items():
                        an.setdefault(m, []).append(v[0] - mu)
                h = {m: st.median(v) / 1.8 for m, v in an.items() if len(v) >= 3}
                anchor, ms = None, sorted(c)
                for i, m in enumerate(ms):
                    if i and round(c[m]) != round(c[ms[i - 1]]) and m in h:
                        anchor = ((round(c[ms[i - 1]]) + round(c[m])) / 2, h[m])
                    j = m + 60 * lead
                    if j not in c:
                        continue
                    base, true, pred = round(c[m]), round(c[j]), round(c[m])
                    if anchor and (j - 60) in h:
                        pred = round(anchor[0] + h[j - 60] - anchor[1])
                        if abs(pred - base) > 1:
                            pred = base
                    cc["n"] += 1
                    cc["same right"] += base == true
                    cc["hobby right"] += pred == true
                    cc["steps"] += base != true
                    cc["steps caught"] += base != true and pred == true
                    cc["calls"] += pred != base
                    cc["calls right"] += pred != base and pred == true
                    err[j][0] += (true - base) * 1.8
                    err[j][1] += (true - pred) * 1.8
            if err:
                ns = len(cel)
                rb = (sum((a / ns) ** 2 for a, _b in err.values()) / len(err)) ** 0.5
                rh = (sum((b / ns) ** 2 for _a, b in err.values()) / len(err)) ** 0.5
                P(f"     steps: {dict(cc)}; miss on the city number: nothing-changed {rb:.3f} F, hobby call {rh:.3f} F")
            tot.update(cc)
    P("\nall recordings:", dict(tot))


def hobby(arg=None):
    """Hobby stations near the 23 index airports. `hobby look` (probe nfx_wxhour_hobby_look): how many there are and
    how fresh their readings. `hobby score`: the answer from the recordings. `hobby <minutes>` records every station's new readings (a pass every ~30 s) and at the
    end the official per-thermometer feed of the same hours -> bt_cache/nf/wxhour/hobby_<start>.json.gz"""
    if arg == "score":
        return hobby_score()
    if (arg or "look") == "look":
        for city, aps in AIRPORTS.items():
            for ap, (la, lo) in aps.items():
                try:
                    now = time.time()
                    st = amb(la, lo)
                except Exception as e:
                    P(f"{city} {ap}: failed {str(e)[:200]}")
                    continue
                ages = sorted(round(now - x[3]) for x in st)
                fresh = [a for a in ages if a < 600]
                P(f"{city} {ap}: {len(st)} stations, {len(fresh)} with a reading under 10 min old, ages s {ages[:12]}, "
                  f"temps {sorted(x[4] for x in st if now - x[3] < 600)[:12]}")
                if ap in ("KLGA", "KMIA"):
                    P("   sample:", st[:3])
        return
    mins = float(arg)
    start = int(time.time())
    path = os.path.join(CACHE, f"hobby_{start}.json.gz")
    rec = {}       # "city|airport|station" -> {"pos": [lat, lon], "obs": [[reading time, temp, first seen], ...]}
    end = start + mins * 60
    n = bad = 0
    while time.time() < end:
        t0 = time.time()
        for city, aps in AIRPORTS.items():
            for ap, (la, lo) in aps.items():
                try:
                    st = amb(la, lo)
                except Exception:
                    bad += 1
                    continue
                seen = int(time.time())
                for sid, a, b, ts, tf, _c in st:
                    r = rec.setdefault(f"{city}|{ap}|{sid}", {"pos": [a, b], "obs": []})
                    if not r["obs"] or r["obs"][-1][0] != ts:
                        r["obs"].append([ts, tf, seen])
        n += 1
        if n % 20 == 0:
            k15x.wj(path, {"start": start, "rec": rec})
            P(f"pass {n}: {len(rec)} stations, {sum(len(r['obs']) for r in rec.values())} readings, {bad} failed calls, "
              f"a pass takes {time.time() - t0:.0f}s")
        time.sleep(max(0, 30 - (time.time() - t0)))
    time.sleep(420)    # let Kalshi finish the last minutes
    off = {}
    for city in AIRPORTS:
        off[city] = {}
        for h0 in range(start // 3600 * 3600 - 3600, int(time.time()), 3 * 3600):
            try:
                res = kget(f"/live_data/weather/{city}", {"from": h0 * 1000, "to": (h0 + 3 * 3600 - 60) * 1000, "detailed": "true"})
            except Exception as e:
                P(f"feed {city} failed: {str(e)[:150]}")
                continue
            for q in res.get("timeseries") or []:
                t = int(q.get("t") or 0) // 1000
                off[city][str(t)] = [q.get("v"), [[x.get("station_id"), x.get("temp_f"),
                                                   None if not x.get("received_at_ms") else round(x["received_at_ms"] / 1000 - t, 1)]
                                                  for x in q.get("stations") or []]]
    k15x.wj(path, {"start": start, "rec": rec, "official": off})
    P(f"saved {path}: {len(rec)} stations, {sum(len(r['obs']) for r in rec.values())} readings, "
      f"official minutes {[len(v) for v in off.values()]}, {bad} failed calls")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "look"
    {"look": look, "fetch": fetch, "run": run, "feed": feed, "lat": lat, "dry": dry, "hobby": hobby, "livecheck": livecheck}[cmd](*sys.argv[2:3])
