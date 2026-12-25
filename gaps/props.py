#!/usr/bin/env python3
"""Idea 5 of the gap hunt: wait to sell the "over" to fans on Kalshi player bets, halves, quarters, team totals.

PAPER ONLY. Public data, no orders. Report: backtest/gaps/props.md. Rule: backtest/gaps/props_rule.md.

A waiting offer to sell Yes at y (= a No bid at 1-y) is filled only by real trades where someone in a hurry bought Yes
at y or more, after our offer stood. At a price nobody offered yet we are first; when we join a price only trades
ABOVE it count (then the whole line in front of us is gone for sure).
"""
import collections, datetime as dt, glob, json, os, random, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import props, khouse, exam  # noqa: E402

rj, wj = khouse.rj, khouse.wj
PP = props.CACHE
D = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%Y-%m-%d")


def load_old(tags=("u", "f")):
    """The November download: random settled markets, no volume filter. One row per market."""
    st, out = rj(props.STARTS, {}), {}
    for tag in tags:
        for f in sorted(glob.glob(os.path.join(PP, f"tapes_{tag}*.json.gz"))):
            n = os.path.basename(f)[6:-8]
            if n[0] != tag:
                continue
            mk = rj(os.path.join(PP, f"mk_{n}.json.gz"), {})
            for t, d in rj(f, {}).items():
                m = mk.get(t)
                if not m or t in out or not d["c"] or not d["full"]:
                    continue
                S = st.get(props.game_key(m["ev"]))
                if not S:
                    continue
                props.fix_quotes(d)
                out[t] = {"t": t, "s": m["s"], "f": props.fam(m["s"]), "ev": props.game_key(m["ev"]), "S": S,
                          "res": m["res"], "w": m["w"], "open": m["open"], "close": m["close"], "c": d["c"], "tr": d["tr"]}
    return list(out.values())


def sell(rows, how="in1", lo=0.03, hi=0.97, h0=24.0, h1=0.0, gmin=0.02, gmax=0.10, usd=10.0, side="no", extra=0.0,
         stale=3600, lag=60):
    """Every hour from h0 to h1 hours before the start (h1 < 0 = into the game): rest one offer for `stale` seconds.
    side "no" = we sell Yes (No bid). side "yes" = the mirror (Yes bid), as a control.
    how: "join" the best offer, "in1" 1c better, "mid" the middle of the gap (rounded in our favour), "bid1" 1c above
    the buyers. One bet a market: what really traded into us in the first hour that filled anything."""
    out = []
    for r in rows:
        S, tr, c = r["S"], r["tr"], r["c"]
        stop = S - h1 * 3600
        j = 0
        for i, q in enumerate(c):
            t = q[0]
            if t < S - h0 * 3600 or t >= stop or q[1] is None or q[2] is None:
                continue
            b, a = (q[1], q[2]) if side == "no" else (1 - q[2], 1 - q[1])
            if not (0.005 < b < a < 0.995) or not gmin - 1e-9 <= a - b <= gmax + 1e-9:
                continue
            y = {"join": a, "in1": a - 0.01, "mid": -(-round((a + b) * 50, 6) // 1) / 100, "bid1": b + 0.01}[how]
            y = round(y, 4)
            if y <= b + 1e-9 or not lo <= y < hi:
                continue
            end = min(t + stale, stop)
            p = 1 - y + extra
            want, got, tf = max(1, int(usd / (1 - y))), 0.0, None
            while j < len(tr) and tr[j][0] <= t + lag:
                j += 1
            k = j
            while k < len(tr) and tr[k][0] <= end and got < want:
                ts, yp, n, ty = tr[k]
                k += 1
                if bool(ty) != (side == "no"):
                    continue
                px = yp / 1000 if side == "no" else 1 - yp / 1000
                if px > y + 1e-6 or (how != "join" and px >= y - 1e-6):
                    got += n
                    tf = tf or ts
            if got <= 0:
                continue
            n = min(want, got)
            mark = None
            for q2 in c[i + 1:i + 3]:
                if q2[0] > tf and q2[1] and q2[2] and q2[1] < q2[2]:
                    m2 = (q2[1] + q2[2]) / 2
                    mark = y - (m2 if side == "no" else 1 - m2)
                    break
            out.append({"ev": r["ev"], "t": tf, "cost": n * p, "pay": n * (r["res"] == side), "sh": n, "y": y, "gap": a - b,
                        "s": r["s"], "f": r["f"], "tk": r["t"], "left": (S - tf) / 3600, "mark": mark, "w": r["w"], "seen": got})
            break
    return out


def p100(b):
    c = sum(x["cost"] for x in b)
    return 100 * (sum(x["pay"] for x in b) - c) / c if c else 0.0


def line(name, b):
    if not b:
        return f"| {name} | 0 |"
    b = sorted(b, key=lambda x: x["t"])
    c = exam.score(b, name, log=False, quiet=True)
    mk = [x["mark"] * 100 for x in b if x["mark"] is not None]
    return (f"| {name} | {len(b)} | {len({x['ev'] for x in b})} | {p100(b):+.2f} | {c['lo100']} to {c['hi100']} | {c['half1']:+.1f} / "
            f"{c['half2']:+.1f} | {sum(x['cost'] for x in b)/len(b):.2f} | {sum(mk)/max(1,len(mk)):+.2f}c |")


HEAD = "| cut | bets | games | per $100 | luck range | halves | $ a bet | price an hour later |\n|---|---|---|---|---|---|---|---|"


# ================================================================ fetching (GitHub Actions: probe gap_props_<cmd>_...)
OUT = "bt_cache/gap_props"
FAMS = {"nba": ["KXNBAPTS", "KXNBAREB", "KXNBAAST", "KXNBA3PT", "KXNBAPRA", "KXNBABLK", "KXNBASTL", "KXNBA2D"],
        "nfl": ["KXNFLRECYDS", "KXNFLRSHYDS", "KXNFLREC", "KXNFLTD", "KXNFLPASSYDS", "KXNFLPASSTDS"],
        "nhl": ["KXNHLGOAL", "KXNHLPTS", "KXNHLAST"],
        "nbat": ["KXNBATEAMTOTAL", "KXNBA1HTOTAL", "KXNBA2HTOTAL", "KXNBA1QTOTAL", "KXNBA1HSPREAD", "KXNBA1HTEAMTOTAL"],
        "ftbt": ["KXNCAAFTEAMTOTAL", "KXNCAAF1HTOTAL", "KXNCAAF1HSPREAD", "KXNFLTEAMTOTAL", "KXNFL1HTOTAL", "KXNFL1HSPREAD",
                 "KXNCAAMBTEAMTOTAL"],
        "prot": ["KXNBAPTSPROT", "KXNBAREBPROT", "KXNBAASTPROT", "KXNBA3PTPROT", "KXNBAPRAPROT", "KXNFLTDPROT",
                 "KXNFLRECYDSPROT"],
        "main": ["KXNBATOTAL", "KXNBASPREAD", "KXNBAGAME", "KXNFLTOTAL", "KXNFLSPREAD", "KXNFLGAME", "KXNCAAFTOTAL",
                 "KXNCAAFSPREAD", "KXNCAAFGAME"]}


def mkpath(s):
    return f"{OUT}/mk_{s}.json.gz"


def do_list(*fams):
    """Every settled market of each series, whatever it traded."""
    import kmentions as km, yesno
    os.makedirs(OUT, exist_ok=True)
    for s in [x for f in (fams or FAMS) for x in FAMS[f]]:
        if os.path.exists(mkpath(s)):
            print(s, "have it")
            continue
        try:
            ser = yesno.kget(f"/series/{s}").get("series") or {}
        except Exception as e:
            print(s, "series failed", str(e)[:80])
            continue
        _, ok, n = km.series_markets(s)
        for m in ok.values():
            m.pop("ck", None)
            m["rule"] = m["rule"][:200]
        wj(mkpath(s), ok)
        mo = collections.Counter(D(m["open"])[:7] for m in ok.values())
        ev = next(iter(ok.values()), {}).get("ev")
        print(s, ser.get("title"), "|", ser.get("fee_type"), "| rows", n, "settled", len(ok), "| zero traded",
              sum(m["vol"] == 0 for m in ok.values()), "| e.g.", ev, "|", dict(sorted(mo.items())), flush=True)


def do_rules():
    import yesno
    for s in ("KXNBAPTS", "KXNBAPTSPROT", "KXNFLTD", "KXNFLTDPROT", "KXNBATEAMTOTAL", "KXNBA2HTOTAL"):
        r = yesno.kget("/markets", {"series_ticker": s, "limit": 1, "status": "open"}).get("markets") or []
        if not r:
            r = yesno.kget("/markets", {"series_ticker": s, "limit": 1, "status": "settled"}).get("markets") or []
        for m in r:
            print("\n==", s, m.get("ticker"), "\n", m.get("rules_primary"), "\n--\n", m.get("rules_secondary"), "\n",
                  {k: m.get(k) for k in ("price_level_structure", "early_close_condition", "open_time", "close_time",
                                         "expected_expiration_time", "occurrence_datetime")})


def do_oldstarts():
    """Game starts Oct 2025 to Nov 2026 from the November download (release price-store)."""
    import subprocess
    env = {k: v for k, v in os.environ.items() if k != "STORE_TAG"}
    subprocess.run([sys.executable, "store.py", "pull", "bt_cache/pp"], env=env)
    st = rj(props.STARTS, {})
    wj(f"{OUT}/starts_old.json.gz", st)
    print("old starts", len(st))


def do_starts():
    """Scheduled starts since 20 Nov (props.starts() pages from Oct 2025; here only the new stretch)."""
    import yesno
    have, cur = {}, None
    for _ in range(1500):
        p = {"limit": 500, "minimum_start_date": "2026-11-18T00:00:00Z", "category": "Sports"}
        if cur:
            p["cursor"] = cur
        r = yesno.kget("/milestones", p)
        for ms in r.get("milestones") or []:
            st = khouse.its(ms.get("start_date"))
            for ev in (ms.get("related_event_tickers") or []) + (ms.get("primary_event_tickers") or []):
                k = props.game_key(ev)
                if st and (k not in have or st < have[k]):
                    have[k] = st
        cur = r.get("cursor")
        if not cur or not r.get("milestones"):
            break
    os.makedirs(OUT, exist_ok=True)
    wj(f"{OUT}/starts.json.gz", have)
    print("starts", len(have))


def all_starts():
    st = rj(f"{OUT}/starts_old.json.gz", {}) or {}
    st.update(rj(f"{OUT}/starts.json.gz", {}) or {})
    return st


def quotes(ms, a, b):
    """Hourly real bid / ask for many markets: [ticker] -> [[hour end, bid, ask, traded]]. 60 a call, singles for misses."""
    import bot, yesno
    from concurrent.futures import ThreadPoolExecutor
    out = {}

    def rows(cs):
        return [[*yesno.k_candle(c), bot.fnum(c.get("volume_fp") or c.get("volume"), 0)] for c in cs or []]

    def batch(part):
        try:
            r = yesno.kget("/markets/candlesticks", {"market_tickers": ",".join(part), "start_ts": int(a), "end_ts": int(b),
                                                     "period_interval": 60})
        except Exception as e:
            print("  batch failed", str(e)[:120], flush=True)
            return {}
        return {str(m.get("market_ticker") or m.get("ticker")): rows(m.get("candlesticks")) for m in r.get("markets") or []}

    def one(t):
        for path in (f"/historical/markets/{t}/candlesticks", f"/series/{t.split('-')[0]}/markets/{t}/candlesticks"):
            try:
                r = yesno.kget(path, {"start_ts": int(a), "end_ts": int(b), "period_interval": 60})
                if r.get("candlesticks"):
                    return t, rows(r["candlesticks"])
            except Exception:
                pass
        return t, []
    ts = [m["t"] for m in ms]
    with ThreadPoolExecutor(6) as ex:
        for g in ex.map(batch, [ts[i:i + 60] for i in range(0, len(ts), 60)]):
            out.update({k: v for k, v in g.items() if v})
        miss = [t for t in ts if t not in out]
        for t, v in ex.map(one, miss):
            out[t] = v
    return out, len(miss)


def tapes(ms, a, b):
    """Every real trade in the stretch, for markets that ever traded (a market that never did cannot fill us)."""
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(8) as ex:
        r = list(ex.map(lambda m: (m["t"], khouse.trades_span(m["t"], a, b, 8)), [m for m in ms if m["vol"] > 0]))
    return {t: {"tr": sorted(x[0]), "full": x[1]} for t, x in r}


KIND = {"nba": (["KXNBATEAMTOTAL", "KXNBA1HTOTAL", "KXNBA2HTOTAL", "KXNBA1HSPREAD", "KXNBA1HTEAMTOTAL"], ["KXNBATOTAL", "KXNBASPREAD"]),
        "cfb": (["KXNCAAFTEAMTOTAL", "KXNCAAF1HTOTAL", "KXNCAAF1HSPREAD"], ["KXNCAAFTOTAL", "KXNCAAFSPREAD"]),
        "nfl": (["KXNFLTEAMTOTAL", "KXNFL1HTOTAL", "KXNFL1HSPREAD"], ["KXNFLTOTAL", "KXNFLSPREAD"]),
        "prot": (["KXNBAPTSPROT", "KXNBAREBPROT", "KXNBAASTPROT", "KXNBA3PTPROT"], ["KXNBAPTS", "KXNBAREB", "KXNBAAST", "KXNBA3PT"])}


def do_games(kind, n="150", minutes="60"):
    """Whole games picked at random over all dates (seed 5): quotes of the main ladders, quotes + every trade before
    the start of the linked ones. Resumes where it stopped."""
    t0, (link, main) = time.time(), KIND[kind]
    st, by = all_starts(), collections.defaultdict(list)
    for s in link + main:
        for m in (rj(mkpath(s), {}) or {}).values():
            by[props.game_key(m["ev"])].append(m)
    gs = sorted(g for g in by if g in st and any(m["s"] == link[0] for m in by[g]) and any(m["s"] in main for m in by[g]))
    random.Random(5).shuffle(gs)
    print(kind, "games", len(gs), flush=True)
    for k in range(0, int(n), 25):
        f = f"{OUT}/g_{kind}_{k:04d}.json.gz"
        if os.path.exists(f):
            continue
        if time.time() - t0 > float(minutes) * 60:
            print("out of time, run again")
            break
        out = {}
        for g in gs[k:k + 25]:
            S, ms = st[g], by[g]
            q, miss = quotes(ms, S - 27 * 3600, S + 3600)
            tp = tapes([m for m in ms if m["s"] in link or kind == "prot"], S - 26 * 3600, S + 600)
            out[g] = {"S": S, "m": {m["t"]: {"s": m["s"], "w": m["w"], "res": m["res"], "ev": m["ev"], "open": m["open"],
                                            "c": q.get(m["t"], []), "tr": tp.get(m["t"], {}).get("tr"),
                                            "full": tp.get(m["t"], {}).get("full")} for m in ms}}
            print(g, D(S), len(ms), "markets", miss, "single", sum(len(x["tr"]) for x in tp.values()), "trades",
                  f"{time.time() - t0:.0f}s", flush=True)
        wj(f, out)


def do_rand(fam, per="300", since="2026-11-25"):
    """Random settled markets per series from games starting on or after `since` (seed 5, no volume filter)."""
    st = all_starts()
    lo = dt.datetime.fromisoformat(since + "T00:00:00+00:00").timestamp()
    for s in FAMS[fam]:
        f = f"{OUT}/r_{s}.json.gz"
        if os.path.exists(f):
            continue
        ms = sorted((m for m in rj(mkpath(s), {}).values() if st.get(props.game_key(m["ev"]), 0) >= lo), key=lambda m: m["t"])
        tot = len(ms)
        ms = random.Random(5).sample(ms, min(tot, int(per)))
        bygame, out = collections.defaultdict(list), {}
        for m in ms:
            bygame[props.game_key(m["ev"])].append(m)

        def g1(g):
            S = st[g]
            q, _ = quotes(bygame[g], S - 27 * 3600, S + 3600)
            tp = {m["t"]: khouse.trades_span(m["t"], S - 26 * 3600, S + 600, 8) if m["vol"] > 0 else ([], True) for m in bygame[g]}
            return [(m["t"], {"s": s, "w": m["w"], "res": m["res"], "ev": g, "S": S, "open": m["open"], "close": m["close"],
                              "c": q.get(m["t"], []), "tr": sorted(tp[m["t"]][0]), "full": tp[m["t"]][1]}) for m in bygame[g]]
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(3) as ex:
            for r in ex.map(g1, sorted(bygame)):
                out.update(r)
        wj(f, {"total": tot, "m": out})
        print(s, "of", tot, "took", len(out), "no quotes", sum(not x["c"] for x in out.values()), "trades",
              sum(len(x["tr"]) for x in out.values()), flush=True)


def do_big(name, per, lo, hi, *series):
    """Bigger random draw (seed 11, no volume filter) for games starting lo <= day < hi. Saves every 500 markets."""
    from concurrent.futures import ThreadPoolExecutor
    st, T = all_starts(), lambda x: dt.datetime.strptime(x, "%Y%m%d").replace(tzinfo=dt.timezone.utc).timestamp()
    for s in series:
        ms = sorted((m for m in rj(mkpath(s), {}).values() if T(lo) <= st.get(props.game_key(m["ev"]), 0) < T(hi)), key=lambda m: m["t"])
        tot = len(ms)
        ms = random.Random(11).sample(ms, min(tot, int(per)))
        for k in range(0, len(ms), 500):
            f = f"{OUT}/b_{name}_{s}_{k:05d}.json.gz"
            if os.path.exists(f):
                continue
            bygame, out, t0 = collections.defaultdict(list), {}, time.time()
            for m in ms[k:k + 500]:
                bygame[props.game_key(m["ev"])].append(m)

            def g1(g):
                S = st[g]
                q, _ = quotes(bygame[g], S - 27 * 3600, S + 3600)
                r = []
                for m in bygame[g]:
                    tr, full, _p = khouse.trades_span(m["t"], S - 26 * 3600, S, 12) if m["vol"] > 0 else ([], True, "")
                    c = q.get(m["t"], [])
                    r.append((m["t"], {"s": s, "w": m["w"], "res": m["res"], "ev": g, "S": S, "open": m["open"], "close": m["close"],
                                       "c": c, "tr": sorted(tr), "full": full, "miss": bool(not tr and sum(x[3] for x in c if x[0] <= S) > 0)}))
                return r
            with ThreadPoolExecutor(6) as ex:
                for r in ex.map(g1, sorted(bygame)):
                    out.update(r)
            wj(f, {"total": tot, "m": out})
            print(name, s, "of", tot, k, "took", len(out), "no quotes", sum(not x["c"] for x in out.values()), "lost tapes",
                  sum(x["miss"] for x in out.values()), "trades", sum(len(x["tr"]) for x in out.values()), f"{time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "multi":            # several steps in one run, split on "x": multi_oldstartsxlist-mainxgames-nba-25
        for step in a[1].split("x"):
            c, *r = step.split("-")
            {"list": do_list, "oldstarts": do_oldstarts, "games": do_games, "rand": do_rand}[c](*r)
        sys.exit()
    {"list": do_list, "rules": do_rules, "starts": do_starts, "oldstarts": do_oldstarts, "games": do_games, "rand": do_rand, "big": do_big}[a[0]](*a[1:]) if a[0] != "first" else [
        do_rules(), do_starts(), do_list(*(a[1:] or []))]
