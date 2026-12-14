#!/usr/bin/env python3
"""Sports games on BOTH sites, minute by minute (13 Dec 2026, Jan: "find a strategy that works well... scalable",
"check both Polymarket and Kalshi", "don't do the slow stuff"). Research only, PAPER ONLY: reads public history,
never trades, never writes state/.

The question: sports are where both sites trade the most money (millions a game). Each game is listed on Kalshi AND
on Polymarket. Can our own model, built from both sites' prices and Kalshi's real trade list (who was in a hurry),
find bets that make money at real prices, on the newest months, and grow with more money?

    python3 xsport.py peek            # probe xsp_peek: API shapes (Kalshi series, one game's candles + trades, Polymarket sports)
    python3 xsport.py fetch [days]    # probe xsp_fetch_75: games of the last N days on both sites, 1-minute prices, Kalshi trades
    python3 xsport.py report          # offline after `python3 store.py pull bt_cache/xsp`: backtest/xsport.md

Data: bt_cache/xsp/ (own folder in the shared price store).
"""
import collections
import datetime as dt
import gzip
import json
import math
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import bot
import yesno

ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, "bt_cache", "xsp")
OUT = os.path.join(ROOT, "backtest", "xsport.md")
kget = yesno.kget
G, CLOB, D = bot.GAMMA, bot.CLOB, bot.DATA
T0 = time.time()
DAY = 86400


def wj(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with gzip.open(tmp, "wt") as f:
        json.dump(obj, f)
    os.replace(tmp, path)


def rj(path, default=None):
    try:
        with gzip.open(path, "rt") as f:
            return json.load(f)
    except Exception:
        return default


def its(x):
    if not x:
        return 0
    try:
        return int(bot.parse_iso(x).timestamp())
    except Exception:
        return 0


def short(x, n=1200):
    s = json.dumps(x, default=str)
    return s if len(s) <= n else s[:n] + "..."


def jl(x):
    if isinstance(x, list):
        return x
    try:
        return json.loads(x or "[]")
    except Exception:
        return []


# ================================================================ peek
def peek():
    # Kalshi: game-winner series in sports
    ser = kget("/series", {"category": "Sports"}).get("series") or []
    print("kalshi sports series:", len(ser))
    games = [s for s in ser if str(s.get("ticker", "")).endswith("GAME")]
    print("  ...GAME series:", len(games), sorted(s["ticker"] for s in games)[:400])
    for tk in ("KXNBAGAME", "KXNFLGAME", "KXNHLGAME", "KXNCAAFGAME", "KXNCAAMBGAME", "KXEPLGAME", "KXATPMATCH"):
        try:
            r = kget("/markets", {"series_ticker": tk, "status": "settled", "limit": 3})
            ms = r.get("markets") or []
            print(f"\n{tk}: {len(ms)} settled sample")
            if ms:
                m = ms[0]
                print("  market", short({k: m.get(k) for k in ("ticker", "event_ticker", "yes_sub_title", "result", "open_time", "close_time",
                                                          "occurrence_datetime", "expected_expiration_time", "volume_fp", "volume", "rules_primary")}, 900))
        except Exception as e:
            print(tk, "failed", e)
    # one NBA game: 1-minute candles + trades
    r = kget("/markets", {"series_ticker": "KXNBAGAME", "status": "settled", "limit": 20})
    ms = sorted(r.get("markets") or [], key=lambda m: -bot.fnum(m.get("volume_fp") or m.get("volume"), 0))
    if ms:
        m = ms[0]
        occ = its(m.get("occurrence_datetime")) or its(m.get("expected_expiration_time"))
        print("\nNBA game", m["ticker"], "occ", occ, "close", m.get("close_time"), "vol", m.get("volume_fp"))
        a, b = occ - 6 * 3600, occ + 2 * 3600
        c = kget(f"/series/KXNBAGAME/markets/{m['ticker']}/candlesticks", {"start_ts": a, "end_ts": b, "period_interval": 1})
        cs = c.get("candlesticks") or []
        print("  1-min candles:", len(cs), short(cs[:2], 1500))
        n, cur, first, last = 0, None, None, None
        for _ in range(200):
            p = {"ticker": m["ticker"], "limit": 1000}
            if cur:
                p["cursor"] = cur
            t = kget("/markets/trades", p)
            rows = t.get("trades") or []
            if rows and first is None:
                first = rows[0]
            if rows:
                last = rows[-1]
            n += len(rows)
            cur = t.get("cursor")
            if not cur or not rows:
                break
        print("  trades:", n, "first", short(first, 500), "last", short(last, 500))
    # Polymarket: sports list + one finished NBA game market + prices-history
    try:
        sp = bot.http_json(f"{G}/sports")
        print("\npolymarket /sports:", len(sp), short(sp[:40], 4000))
    except Exception as e:
        print("gamma /sports failed", e)
    try:
        page = bot.http_json(f"{G}/events", {"tag_slug": "nba", "closed": "true", "limit": 5, "order": "endDate", "ascending": "false"})
        for ev in page[:3]:
            print("\nPM event", ev.get("slug"), ev.get("title"), ev.get("startTime"), ev.get("endDate"), "markets", len(ev.get("markets") or []))
            for mm in (ev.get("markets") or [])[:6]:
                print("   ", short({k: mm.get(k) for k in ("question", "sportsMarketType", "conditionId", "clobTokenIds", "outcomes", "outcomePrices",
                                                         "gameStartTime", "volumeNum", "feeSchedule", "feesEnabled", "closedTime")}, 700))
        ev = page[0]
        mm = [x for x in ev.get("markets") or [] if x.get("sportsMarketType") == "moneyline"] or (ev.get("markets") or [])
        if mm:
            tok = jl(mm[0].get("clobTokenIds"))[0]
            st = its(mm[0].get("gameStartTime") or ev.get("startTime"))
            for prm in ({"market": tok, "fidelity": 1, "startTs": st - 6 * 3600, "endTs": st + 4 * 3600},
                        {"market": tok, "interval": "max", "fidelity": 1}, {"market": tok, "interval": "1d", "fidelity": 1}):
                try:
                    h = bot.http_json(f"{CLOB}/prices-history", prm)
                    hh = h.get("history") or []
                    print("  prices-history", {k: v for k, v in prm.items() if k != "market"}, len(hh), short(hh[:3], 300), short(hh[-2:], 300))
                except Exception as e:
                    print("  prices-history failed", prm.get("interval"), e)
            rows, more = [], None
            r = bot.http_json(f"{D}/v2/trades", {"condition_id": mm[0]["conditionId"], "limit": 500})
            rr = bot.envelope_rows(r, "data", "trades")
            print("  pm trades page:", len(rr), short(rr[:1], 800), "keys", list(r.keys()) if isinstance(r, dict) else None)
    except Exception as e:
        print("pm peek failed", e)


def peek2():
    sp = bot.http_json(f"{G}/sports")
    want = {}
    for x in sp:
        code = str(x.get("sport") or "")
        if code in ("nba", "nfl", "nhl", "cfb", "cbb", "ncaab", "epl", "ucl", "lal", "laliga", "sea", "bun", "fl1", "atp", "wta", "mlb", "uel"):
            want[code] = x
            print("sport", code, short(x, 400))
    for code, x in want.items():
        try:
            page = bot.http_json(f"{G}/events", {"series_id": x.get("series"), "closed": "true", "limit": 3, "order": "endDate", "ascending": "false"})
        except Exception as e:
            print(code, "events failed", e)
            continue
        for ev in page[:2]:
            ms = ev.get("markets") or []
            ml = [m for m in ms if m.get("sportsMarketType") == "moneyline"]
            print(f"\n{code} event", ev.get("slug"), "|", ev.get("title"), "| start", ev.get("startTime"), "| markets", len(ms), "moneyline", len(ml),
                  "types", sorted(set(str(m.get("sportsMarketType")) for m in ms)))
            for m in ml[:3]:
                print("    ", short({k: m.get(k) for k in ("question", "slug", "outcomes", "outcomePrices", "gameStartTime", "volumeNum", "feeSchedule", "groupItemTitle")}, 600))
    for tk in ("KXNBAGAME", "KXNFLGAME", "KXNHLGAME", "KXNCAAFGAME", "KXNCAAMBGAME", "KXEPLGAME", "KXUCLGAME", "KXLALIGAGAME", "KXWTAMATCH"):
        r = kget("/markets", {"series_ticker": tk, "status": "settled", "limit": 6})
        print(tk, [(m["ticker"], m.get("yes_sub_title")) for m in r.get("markets") or []])


# ================================================================ fetch
LEAGUES = {  # our name: (Kalshi series, Polymarket series id)
    "nba": ("KXNBAGAME", "10345"), "nfl": ("KXNFLGAME", "12185"), "nhl": ("KXNHLGAME", "10346"),
    "cfb": ("KXNCAAFGAME", "12756"), "cbb": ("KXNCAAMBGAME", "10470"),
    "atp": ("KXATPMATCH", "10365"), "wta": ("KXWTAMATCH", "10366"),
}
PRE = 3 * 3600          # keep prices from 3 h before the start
K_MIN_VOL = 50000       # contracts (about dollars) traded on the Kalshi market
P_MIN_VOL = 20000       # dollars traded on the Polymarket market


def norm(x):
    x = str(x or "").lower().replace("&", " and ").replace("'", "").replace(".", " ")
    x = re.sub(r"[^a-z0-9 ]", " ", x)
    w = [{"st": "state", "u": "university"}.get(t, t) for t in x.split()]
    return " ".join(w)


def k_markets(series, since):
    rows, cur = [], None
    for path in ("/markets", "/historical/markets"):
        cur = None
        for _ in range(200):
            p = {"series_ticker": series, "limit": 1000, "min_close_ts": since}
            if path == "/markets":
                p["status"] = "settled"
            if cur:
                p["cursor"] = cur
            try:
                r = kget(path, p)
            except Exception as e:
                print(f"  {series} {path}: {str(e)[:100]}", flush=True)
                break
            got = r.get("markets") or []
            rows += got
            cur = r.get("cursor")
            if not cur or not got:
                break
    out = {}
    for m in rows:
        tk = str(m.get("ticker") or "")
        if tk.endswith("-TIE") or tk in out or m.get("result") not in ("yes", "no"):
            continue
        occ = its(m.get("occurrence_datetime")) or its(m.get("expected_expiration_time"))
        if its(m.get("close_time")) < since:
            continue
        out[tk] = {"t": tk, "ev": m.get("event_ticker"), "code": tk.rsplit("-", 1)[-1], "name": m.get("yes_sub_title"),
                   "res": m.get("result"), "open": its(m.get("open_time")), "close": its(m.get("close_time")), "occ": occ,
                   "vol": bot.fnum(m.get("volume_fp") or m.get("volume"), 0)}
    return out


def pm_events(series, since):
    out = {}
    now = int(time.time())
    for w0 in range(int(since), now + 2 * DAY, 3 * DAY):
        for off in range(0, 3000, 50):
            try:
                page = bot.http_json(f"{G}/events", {"series_id": series, "closed": "true", "limit": 50, "offset": off,
                                                    "end_date_min": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(w0)),
                                                    "end_date_max": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(w0 + 3 * DAY))})
            except Exception as e:
                print(f"  gamma {series} {time.strftime('%m-%d', time.gmtime(w0))} off {off}: {str(e)[:90]}", flush=True)
                break
            page = page if isinstance(page, list) else []
            for ev in page:
                for m in ev.get("markets") or []:
                    if m.get("sportsMarketType") != "moneyline":
                        continue
                    tk, outs = jl(m.get("clobTokenIds")), jl(m.get("outcomes"))
                    vol = bot.fnum(m.get("volumeNum") or m.get("volume"), 0)
                    st = its(str(m.get("gameStartTime") or "").replace(" ", "T").replace("+00", "Z")) or its(ev.get("startTime"))
                    if len(outs) != 2 or not tk or vol < P_MIN_VOL or not st:
                        continue
                    codes = str(m.get("slug") or ev.get("slug") or "").split("-")[1:3]
                    out[m["conditionId"]] = {"cid": m["conditionId"], "slug": m.get("slug") or ev.get("slug"), "outs": outs, "codes": codes,
                                             "start": st, "vol": vol, "pr": [bot.fnum(x, 0) for x in jl(m.get("outcomePrices"))],
                                             "fee": (m.get("feeSchedule") or {}).get("rate")}
            if len(page) < 50:
                break
    return out


def team_score(kcode, kname, pcode, pname):
    a, b = norm(kname), norm(pname)
    s = 0
    if kcode.lower() == str(pcode).lower():
        s += 3
    elif str(pcode).lower().startswith(kcode.lower()[:3]) or kcode.lower().startswith(str(pcode).lower()[:3]):
        s += 1
    if a and b and (b.startswith(a) or a.startswith(b) or a == b):
        s += 3
    elif a and b and a.split()[-1] == b.split()[-1] and len(a.split()[-1]) > 3:
        s += 2
    elif a and b and a.split()[0] == b.split()[0] and len(a.split()[0]) > 3:
        s += 1
    return s


def match(kg, pm):
    """kg: event -> [two Kalshi team markets]; pm: cid -> Polymarket game. Returns event -> (cid, Kalshi ticker, Poly index of that team)."""
    byday = collections.defaultdict(list)
    for p in pm.values():
        byday[p["start"] // DAY].append(p)
    out = {}
    for ev, ms in kg.items():
        if len(ms) != 2:
            continue
        occ = max(m["occ"] for m in ms)
        best = None
        for d in (occ // DAY - 1, occ // DAY, occ // DAY + 1):
            for p in byday.get(d, []):
                if not -8 * 3600 <= occ - p["start"] <= 8 * 3600:   # Kalshi "occurrence" is a few hours after the start
                    continue
                for flip in (0, 1):
                    sc = [team_score(ms[i]["code"], ms[i]["name"], p["codes"][(i + flip) % 2] if len(p["codes"]) == 2 else "", p["outs"][(i + flip) % 2]) for i in (0, 1)]
                    tot = min(sc) * 10 + sum(sc)
                    if min(sc) >= 1 and max(sc) >= 3 and (best is None or tot > best[0]):
                        best = (tot, p["cid"], flip)
        if best:
            k = min(ms, key=lambda m: m["t"])          # first ticker A-Z: NOT the busier one (busier = more in-play trading = the loser, a look-ahead trap)
            i = ms.index(k)
            out[ev] = {"cid": best[1], "kt": k["t"], "pi": (i + best[2]) % 2, "score": best[0]}
    # one Polymarket game for one Kalshi game
    seen = collections.Counter(v["cid"] for v in out.values())
    return {e: v for e, v in out.items() if seen[v["cid"]] == 1}


def kcand_row(c):
    def px(b, k):
        d = c.get(b) or {}
        v = d.get(k + "_dollars")
        return None if v in (None, "") else round(float(v) * 100, 2)
    pr = c.get("price") or {}
    def pp(k):
        v = pr.get(k + "_dollars")
        return None if v in (None, "") else round(float(v) * 100, 2)
    # ts, bid close, ask close, bid low, ask high, volume, trade low, trade high, trade close
    return [int(c.get("end_period_ts") or 0), px("yes_bid", "close"), px("yes_ask", "close"), px("yes_bid", "low"), px("yes_ask", "high"),
            round(bot.fnum(c.get("volume_fp") or c.get("volume"), 0)), pp("low"), pp("high"), pp("close")]


def k_candles(m, start):
    a, b = start - PRE, m["close"] + 120
    ser = m["ev"].split("-")[0]
    for path in (f"/series/{ser}/markets/{m['t']}/candlesticks", f"/historical/markets/{m['t']}/candlesticks"):
        rows = []
        try:
            t = a
            while t < b:                                    # at most ~5,000 minutes a call
                r = kget(path, {"start_ts": t, "end_ts": min(b, t + 4000 * 60), "period_interval": 1})
                rows += [kcand_row(c) for c in r.get("candlesticks") or []]
                t += 4000 * 60
        except Exception:
            continue
        if rows:
            return rows
    return []


def pm_bars(p, start, end, pi, raw=None):
    """raw: a list to collect every trade as [ts, price in Kalshi-Yes-team terms, shares] (sportbid.py's fill check).
    Minute bars of the Polymarket game in terms of outcome pi (the Kalshi Yes team): ts, low, high, last, $ traded, signed $ (+ = money betting on that team)."""
    import informed
    bars, cur, n = {}, None, 0
    for _ in range(400):
        prm = {"condition_id": p["cid"], "limit": 500}
        if cur:
            prm["cursor"] = cur
        try:
            rows, cur, _ = informed.trades_page(prm)
        except Exception:
            time.sleep(2)
            try:
                rows, cur, _ = informed.trades_page(prm)
            except Exception:
                return None
        old = False
        for r in rows:
            ts = bot.fnum(bot.pick(r, "timestamp", "time"))
            ts = int(ts / 1000 if ts and ts > 1e11 else ts)
            if ts < start - PRE:
                old = True
                continue
            if ts > end + 300:
                continue
            px, sh = bot.fnum(r.get("price")), bot.fnum(r.get("size"))
            oi = r.get("outcome_index")
            if oi not in (0, 1) or not 0 < px < 1 or not sh:
                continue
            q = px if oi == pi else 1 - px
            side = 1 if str(r.get("side") or "").upper().startswith("B") else -1
            sgn = side if oi == pi else -side
            m0 = ts // 60 * 60
            b = bars.get(m0)
            if b is None:
                b = bars[m0] = [m0, q, q, q, 0.0, 0.0, ts]
            b[1], b[2] = min(b[1], q), max(b[2], q)
            if ts >= b[6]:
                b[3], b[6] = q, ts
            b[4] += px * sh
            b[5] += sgn * px * sh
            n += 1
            if raw is not None:
                raw.append([ts, q, sh])
        if old or not cur or not rows:
            break
    return [[b[0], round(b[1], 4), round(b[2], 4), round(b[3], 4), round(b[4], 1), round(b[5], 1)] for _, b in sorted(bars.items())]


def fetch(days=60, only=None):
    since = int(time.time()) - days * DAY
    leagues = [only] if only else list(LEAGUES)
    for lg in leagues:
        ks, ps = LEAGUES[lg]
        gpath = os.path.join(CACHE, f"games2_{lg}.json.gz")
        games = rj(gpath, {}) or {}
        km = k_markets(ks, since)
        kg = collections.defaultdict(list)
        for m in km.values():
            kg[m["ev"]].append(m)
        pm = pm_events(ps, since - 2 * DAY)
        mt = match(kg, pm)
        print(f"{lg}: Kalshi {len(kg)} games, Polymarket {len(pm)} games ($20k+), matched {len(mt)} ({time.time() - T0:.0f}s)", flush=True)
        for ev, v in list(mt.items())[:4]:
            p = pm[v["cid"]]
            print("   e.g.", ev, [(m["code"], m["name"]) for m in kg[ev]], "<->", p["slug"], p["outs"], "Kalshi yes team = Poly", p["outs"][v["pi"]], flush=True)
        todo = []
        for ev, v in mt.items():
            k = km[v["kt"]]
            if k["vol"] < K_MIN_VOL or ev in games:
                continue
            p = pm[v["cid"]]
            todo.append((ev, v, k, p))

        def one(x):
            ev, v, k, p = x
            start = p["start"]
            kc = k_candles(k, start)
            pb = pm_bars(p, start, k["close"], v["pi"])
            return ev, {"lg": lg, "kt": k["t"], "team": k["name"], "res": 1 if k["res"] == "yes" else 0, "kvol": k["vol"], "close": k["close"],
                        "start": start, "cid": p["cid"], "slug": p["slug"], "pvol": p["vol"], "pfee": p["fee"], "pi": v["pi"],
                        "pfinal": p["pr"][v["pi"]] if len(p["pr"]) == 2 else None, "kc": kc, "pb": pb}
        print(f"{lg}: {len(todo)} games to fetch (Kalshi volume {K_MIN_VOL:,}+), {len(games)} already here", flush=True)
        with ThreadPoolExecutor(6) as ex:
            for i, (ev, g) in enumerate(ex.map(one, todo)):
                if g["kc"] and g["pb"] is not None:
                    games[ev] = g
                if i and i % 50 == 0:
                    wj(gpath, games)
                    print(f"   {lg} {i}/{len(todo)} ({time.time() - T0:.0f}s)", flush=True)
                if time.time() - T0 > 270 * 60:
                    break
        wj(gpath, games)
        print(f"{lg}: {len(games)} games saved ({time.time() - T0:.0f}s)", flush=True)

# ================================================================ analysis (offline)
SPLIT = int(dt.datetime(2026, 11, 20, tzinfo=dt.timezone.utc).timestamp())   # pick on games before, check on games from here
STAKE = 10.0
TRIES = collections.Counter()


def load(leagues=None):
    out = []
    for lg in leagues or LEAGUES:
        g = rj(os.path.join(CACHE, f"games2_{lg}.json.gz"), {}) or {}
        for ev, x in g.items():
            x["ev"] = ev
            out.append(x)
    out.sort(key=lambda x: x["start"])
    return out


def series(g):
    """Minute rows (Kalshi candle ending at T and Polymarket trades of the same minute), only while the Kalshi market is live
    and both sides of its book are there. Row: dict."""
    pb = {b[0] + 60: b for b in g["pb"]}          # Poly bar starting m0 covers the minute ending m0 + 60
    rows, last_p, last_t = [], None, None
    for c in g["kc"]:
        T, kb, ka, kbl, kah, kv, ktl, kth, ktc = c
        b = pb.get(T)
        if b:
            last_p, last_t = b[3] * 100, T
        if T > g["close"] - 60 or kb is None or ka is None or kb <= 0 or ka >= 100 or ka - kb > 6:
            rows.append(None)
            continue
        rows.append({"T": T, "kb": kb, "ka": ka, "kbl": kbl if kbl is not None else kb, "kah": kah if kah is not None else ka, "kv": kv,
                     "ktl": ktl, "kth": kth, "p": last_p, "page": (T - last_t) if last_t else None,
                     "pl": b[1] * 100 if b else None, "ph": b[2] * 100 if b else None, "pv": b[4] if b else 0.0, "pf": b[5] if b else 0.0,
                     "live": T >= g["start"]})
    return rows


def kfee_pc(p):        # Kalshi taker fee, cents per contract (p in cents)
    return 7.0 * (p / 100) * (1 - p / 100)


def pfee_pc(p, rate=0.05):
    return rate * 100 * (p / 100) * (1 - p / 100)


def bet(g, T, price_c, won, fee_c=0.0, side="yes"):
    """$STAKE on one side at price_c (cents, fee extra). won: 1 if that side paid $1."""
    price_c = min(99.0, max(1.0, price_c))
    n = STAKE / ((price_c + fee_c) / 100)
    cost = STAKE
    return {"ev": g["ev"], "t": T, "cost": cost, "pay": n * won, "lg": g["lg"], "px": price_c, "side": side, "day": T // DAY}


def p100(bets):
    c = sum(b["cost"] for b in bets)
    return 100 * (sum(b["pay"] for b in bets) - c) / c if c else 0.0


def gband(bets, z=1.645, B=400, seed=3):
    """per-$100 and a luck range from resampling whole games (bets inside a game move together)."""
    import random
    by = collections.defaultdict(lambda: [0.0, 0.0])
    for b in bets:
        by[b["ev"]][0] += b["cost"]
        by[b["ev"]][1] += b["pay"]
    gs = list(by.values())
    if len(gs) < 5:
        return p100(bets), None, None, len(gs)
    rnd = random.Random(seed)
    vals = []
    for _ in range(B):
        c = p = 0.0
        for _ in range(len(gs)):
            x = gs[rnd.randrange(len(gs))]
            c += x[0]
            p += x[1]
        vals.append(100 * (p - c) / c)
    vals.sort()
    return p100(bets), vals[int(0.05 * B)], vals[int(0.95 * B)], len(gs)


def line(name, bets):
    a = [b for b in bets if b["t"] < SPLIT]
    c = [b for b in bets if b["t"] >= SPLIT]
    def f(x):
        if not x:
            return "-"
        v, lo, hi, n = gband(x)
        return f"{v:+.2f} ({n} games, {len(x)} bets" + (f", {lo:+.1f} to {hi:+.1f})" if lo is not None else ")")
    return f"| {name} | {f(a)} | {f(c)} |"


def strat_taker_k(games, X=3, hold=None, phase="live", every=10, follow=True, maxage=120):
    """Buy on Kalshi at the worst ask of the next minute when Polymarket's last price is X+ cents past Kalshi's ask (bid).
    follow=False: the other way round (bet that Polymarket is wrong). hold=None: to the result, else sell at the bid h minutes later."""
    out = []
    for g in games:
        R = series(g)
        nxt = 0
        for i in range(len(R) - 1):
            r, n = R[i], R[i + 1]
            if r is None or n is None or r["p"] is None or r["page"] is None or r["page"] > maxage or i < nxt:
                continue
            if (phase == "live") != r["live"]:
                continue
            up = r["p"] - r["ka"] >= X
            dn = r["kb"] - r["p"] >= X
            if not (up or dn):
                continue
            yes = up if follow else dn
            if yes:
                px = n["kah"]
                fee = kfee_pc(px)
                if hold is None:
                    out.append(bet(g, r["T"], px, g["res"], fee))
                else:
                    j = min(i + 1 + hold, len(R) - 1)
                    ex = R[j]["kb"] if R[j] else None
                    if ex is None:
                        continue
                    sell = ex - kfee_pc(ex)
                    out.append({"ev": g["ev"], "t": r["T"], "cost": STAKE, "pay": STAKE * sell / (px + fee), "lg": g["lg"], "px": px, "side": "yes", "day": r["T"] // DAY})
            else:
                px = 100 - n["kbl"]
                fee = kfee_pc(px)
                if hold is None:
                    out.append(bet(g, r["T"], px, 1 - g["res"], fee, "no"))
                else:
                    j = min(i + 1 + hold, len(R) - 1)
                    ex = (100 - R[j]["ka"]) if R[j] else None
                    if ex is None:
                        continue
                    sell = ex - kfee_pc(ex)
                    out.append({"ev": g["ev"], "t": r["T"], "cost": STAKE, "pay": STAKE * sell / (px + fee), "lg": g["lg"], "px": px, "side": "no", "day": r["T"] // DAY})
            nxt = i + every
    return out


def strat_maker_k(games, d=2, phase="live", every=10, maxage=120, strict=True):
    """Wait on Kalshi with a bid d cents under Polymarket's last price (both sides: Yes bid and No bid), for one minute.
    Filled only if a Kalshi trade in that minute went through our price (strict) or touched it. No fee (maker). Hold to the result."""
    out = []
    for g in games:
        R = series(g)
        nxt = 0
        for i in range(len(R) - 1):
            r, n = R[i], R[i + 1]
            if r is None or n is None or r["p"] is None or r["page"] is None or r["page"] > maxage or i < nxt or n["ktl"] is None:
                continue
            if (phase == "live") != r["live"]:
                continue
            by = math.floor(r["p"] - d)            # yes bid
            bn = math.floor((100 - r["p"]) - d)    # no bid = sell yes at 100 - bn
            hit = False
            if 1 <= by < r["ka"] and (n["ktl"] < by if strict else n["ktl"] <= by):
                out.append(bet(g, r["T"], by, g["res"], 0.0))
                hit = True
            if 1 <= bn < 100 - r["kb"] and (n["kth"] > 100 - bn if strict else n["kth"] >= 100 - bn):
                out.append(bet(g, r["T"], bn, 1 - g["res"], 0.0, "no"))
                hit = True
            if hit:
                nxt = i + every
    return out


def strat_maker_p(games, d=2, phase="live", every=10, strict=True):
    """Wait on Polymarket with a bid d cents under Kalshi's middle price, for one minute; filled if a Polymarket trade went
    through it. No fee (maker; Polymarket's maker rebate left out). Hold to the result."""
    out = []
    for g in games:
        R = series(g)
        nxt = 0
        for i in range(len(R) - 1):
            r, n = R[i], R[i + 1]
            if r is None or n is None or i < nxt or n["pl"] is None:
                continue
            if (phase == "live") != r["live"]:
                continue
            mid = (r["kb"] + r["ka"]) / 2
            by = math.floor(mid - d)
            bn = math.floor(100 - mid - d)
            hit = False
            if 1 <= by and (n["pl"] < by if strict else n["pl"] <= by):
                out.append(bet(g, r["T"], by, g["res"]))
                hit = True
            if 1 <= bn and (n["ph"] > 100 - bn if strict else n["ph"] >= 100 - bn):
                out.append(bet(g, r["T"], bn, 1 - g["res"], 0.0, "no"))
                hit = True
            if hit:
                nxt = i + every
    return out


def strat_taker_p(games, X=3, phase="live", every=10, follow=True):
    """Buy on Polymarket when Kalshi's bid is X+ cents above Polymarket's price (or ask X+ below), at the highest
    Polymarket trade of the next minute + 0.5c + Polymarket's fee. Hold to the result."""
    out = []
    for g in games:
        R = series(g)
        nxt = 0
        rate = g.get("pfee") if g.get("pfee") is not None else 0.05
        for i in range(len(R) - 1):
            r, n = R[i], R[i + 1]
            if r is None or n is None or r["p"] is None or r["page"] is None or r["page"] > 60 or i < nxt or n["pl"] is None:
                continue
            if (phase == "live") != r["live"]:
                continue
            up = r["kb"] - r["p"] >= X
            dn = r["p"] - r["ka"] >= X
            if not (up or dn):
                continue
            if up == follow:
                px = n["ph"] + 0.5
                out.append(bet(g, r["T"], px, g["res"], pfee_pc(px, rate)))
            else:
                px = 100 - n["pl"] + 0.5
                out.append(bet(g, r["T"], px, 1 - g["res"], pfee_pc(px, rate), "no"))
            nxt = i + every
    return out


def leadlag(games, hs=(1, 3, 5, 10)):
    """When the two sites disagree by 2c+, which one moves toward the other over the next h minutes? (middle prices)"""
    acc = {h: [0, 0.0, 0.0] for h in hs}
    for g in games:
        R = series(g)
        for i, r in enumerate(R):
            if r is None or r["p"] is None or r["page"] is None or r["page"] > 60 or not r["live"]:
                continue
            km = (r["kb"] + r["ka"]) / 2
            gap = r["p"] - km
            if abs(gap) < 2:
                continue
            for h in hs:
                if i + h >= len(R) or R[i + h] is None or R[i + h]["p"] is None:
                    continue
                s = 1 if gap > 0 else -1
                kmove = ((R[i + h]["kb"] + R[i + h]["ka"]) / 2 - km) * s
                pmove = (R[i + h]["p"] - r["p"]) * -s
                acc[h][0] += 1
                acc[h][1] += kmove
                acc[h][2] += pmove
    return {h: (a[0], a[1] / a[0] if a[0] else 0, a[2] / a[0] if a[0] else 0) for h, a in acc.items()}


def report(leagues=None):
    games = load(leagues)
    if not games:
        print("no games; run fetch first")
        return
    by = collections.Counter(g["lg"] for g in games)
    print(f"games: {len(games)} {dict(by)}; pick before {time.strftime('%Y-%m-%d', time.gmtime(SPLIT))}: "
          f"{sum(1 for g in games if g['start'] < SPLIT)}, check from then: {sum(1 for g in games if g['start'] >= SPLIT)}")
    print("\nWho moves toward whom when they disagree by 2c+ in play (cents, + = toward the other site):")
    for h, (n, k, p) in leadlag(games).items():
        print(f"  {h:2d} min later: {n} looks, Kalshi moved {k:+.2f}c, Polymarket moved {p:+.2f}c")
    print("\n| Rule | Pick games | Check games |\n|---|---|---|")
    for ph in ("pre", "live"):
        for X in (2, 3, 5, 8):
            print(line(f"{ph}: Kalshi taker, follow Poly, gap {X}c, hold", strat_taker_k(games, X, phase=ph)))
            print(line(f"{ph}: Kalshi taker, follow Poly, gap {X}c, sell 5 min later", strat_taker_k(games, X, hold=5, phase=ph)))
            print(line(f"{ph}: Poly taker, follow Kalshi, gap {X}c, hold", strat_taker_p(games, X, phase=ph)))
        for d in (1, 2, 3, 5):
            print(line(f"{ph}: Kalshi maker {d}c under Poly, hold", strat_maker_k(games, d, phase=ph)))
            print(line(f"{ph}: Poly maker {d}c under Kalshi mid, hold", strat_maker_p(games, d, phase=ph)))


def kmaker(games, anchor="poly", d=1, phase="pre", every=10, maxage=120, lg=None, min_pre=0, max_pre=3 * 3600):
    """Kalshi waiting bid, one minute, filled if a Kalshi trade in the next minute went below it. Returns fills with
    markouts: Kalshi middle price h minutes later (cents per contract, + = good for us) and the result.
    anchor: poly = Polymarket last price - d; join = Kalshi best bid; step = best bid + 1 (if under the ask)."""
    out = []
    for g in games:
        if lg and g["lg"] not in lg:
            continue
        R = series(g)
        nxt = 0
        for i in range(len(R) - 1):
            r, n = R[i], R[i + 1]
            if r is None or n is None or i < nxt or n["ktl"] is None or (phase == "live") != r["live"]:
                continue
            if phase == "pre" and not (min_pre <= g["start"] - r["T"] <= max_pre):
                continue
            if anchor == "poly":
                if r["p"] is None or r["page"] is None or r["page"] > maxage:
                    continue
                by, bn = math.floor(r["p"] - d), math.floor(100 - r["p"] - d)
            elif anchor == "join":
                by, bn = r["kb"], 100 - r["ka"]
            else:
                by, bn = r["kb"] + 1, 100 - r["ka"] + 1
            hit = []
            if 1 <= by < r["ka"] and n["ktl"] < by:
                hit.append(("yes", by))
            if 1 <= bn < 100 - r["kb"] and n["kth"] > 100 - bn:
                hit.append(("no", bn))
            for side, px in hit:
                mk = {}
                for h in (5, 30, 60):
                    j = i + 1 + h
                    while j > i + 1 and (j >= len(R) or R[j] is None):
                        j -= 1
                    m = (R[j]["kb"] + R[j]["ka"]) / 2 if R[j] else None
                    if m is None:
                        continue
                    mk[h] = (m - px) if side == "yes" else ((100 - m) - px)
                won = g["res"] if side == "yes" else 1 - g["res"]
                b = bet(g, r["T"], px, won, 0.0, side)
                b["mk"] = mk
                b["gap"] = (r["p"] - (r["kb"] + r["ka"]) / 2) if r["p"] is not None else None
                out.append(b)
            if hit:
                nxt = i + every
    return out


def mkline(name, bets):
    def f(x):
        if not x:
            return "-"
        v, lo, hi, n = gband(x)
        m30 = [b["mk"].get(30) for b in x if b["mk"].get(30) is not None]
        m60 = [b["mk"].get(60) for b in x if b["mk"].get(60) is not None]
        px = sum(b["px"] for b in x) / len(x)
        a30 = 100 * sum(m30) / len(m30) / px if m30 else 0
        a60 = 100 * sum(m60) / len(m60) / px if m60 else 0
        return f"{len(x)} bets / {n} games, avg {px:.0f}c; 30 min {a30:+.2f}, 60 min {a60:+.2f}; result {v:+.2f}" + (f" ({lo:+.1f} to {hi:+.1f})" if lo is not None else "")
    a = [b for b in bets if b["t"] < SPLIT]
    c = [b for b in bets if b["t"] >= SPLIT]
    return f"| {name} | {f(a)} | {f(c)} |"


def report2(leagues=None):
    games = load(leagues)
    print("Kalshi waiting bids, per $100: marked at Kalshi's middle price 30 / 60 min later, and held to the result\n")
    print("| Rule | Pick games | Check games |\n|---|---|---|")
    for ph in ("pre", "live"):
        for an, d in (("join", 0), ("step", 0), ("poly", 0), ("poly", 1), ("poly", 2), ("poly", 3)):
            print(mkline(f"{ph}: {an} {d}", kmaker(games, an, d, ph)))
    print()
    for lg in LEAGUES:
        for an, d in (("join", 0), ("poly", 1)):
            print(mkline(f"pre {lg}: {an} {d}", kmaker(games, an, d, "pre", lg=[lg])))


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "peek":
        peek()
    elif cmd == "peek2":
        peek2()
    elif cmd == "fetch":
        fetch(int(sys.argv[2]) if len(sys.argv) > 2 else 60, sys.argv[3] if len(sys.argv) > 3 else None)
    elif cmd == "report2":
        report2()
    elif cmd == "report":
        report()
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
