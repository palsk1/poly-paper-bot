#!/usr/bin/env python3
"""Soccer draws on Kalshi (30 Nov 2026). Research only, PAPER ONLY: reads public history, never trades, never writes state/.

Question: our soccer_draw lead (Polymarket, draw at 15-50c a day before kickoff, +$5.60 per $100, all of it in the
smaller leagues) is thin: half the games take only $12-25. Kalshi lists the same soccer games with a "Tie" market.
Is Kalshi's draw cheap too, at Kalshi's real sell offer + Kalshi's fee? If yes, the lead gets a second place to bet.
Plus the backward look: what did the draws that won have in common beforehand?

    python3 kdraw.py peek             # probe nfx_kdraw_peek: which soccer series exist, one market / event / milestone
    python3 kdraw.py fetch [series]   # probe nfx_kdraw_fetch: settled games + hourly bid/ask from 40 h before kickoff
    python3 kdraw.py report           # offline: backtest/kdraw.md (after `store.py pull bt_cache/nf`)

Data: bt_cache/nf/kdraw/ (shared store folder bt_cache/nf).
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
CACHE = os.path.join(ROOT, "bt_cache", "nf", "kdraw")
OUT = os.path.join(ROOT, "backtest", "kdraw.md")
kget = yesno.kget
T0 = time.time()
PRE_H = 40          # hours of hourly candles before kickoff


def its(x):
    if not x:
        return 0
    try:
        return int(bot.parse_iso(x).timestamp())
    except Exception:
        return 0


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


def short(x, n=1500):
    return json.dumps(x, default=str)[:n]


# ================================================================ peek
def all_series():
    out, cur = [], None
    for _ in range(50):
        p = {"category": "Sports", "limit": 1000}
        if cur:
            p["cursor"] = cur
        r = kget("/series", p)
        got = r.get("series") or []
        out += got
        cur = r.get("cursor")
        if not cur or not got:
            break
    return out


def peek():
    ss = all_series()
    print("SPORTS SERIES", len(ss))
    print("SAMPLE", short(ss[:2], 1500))
    words = ("soccer", "football club", "premier", "liga", "serie", "bundes", "ligue", "uefa", "fifa", "mls", "eredivisie",
             "primeira", "copa", "libertadores", "champions", "europa", "conference", "super lig", "brasileir", "argentin",
             "j1", "j-league", "k league", "saudi", "a-league", "efl", "championship", "scottish", "mexico", "liga mx", "eliteserien",
             "allsvenskan", "superliga", "ekstraklasa", "cup")
    cand = []
    for s in ss:
        tk = str(s.get("ticker") or "")
        txt = (str(s.get("title") or "") + " " + " ".join(s.get("tags") or [])).lower()
        if "ESOCCER" in tk or "EFOOTBALL" in tk:
            continue
        if any(w in txt for w in words) or "soccer" in json.dumps(s).lower():
            cand.append(s)
    print("SOCCER-ish SERIES", len(cand))
    for s in cand:
        print("  ", s.get("ticker"), "|", s.get("title"), "|", s.get("tags"), "|", s.get("frequency"))
    hits = []
    for s in cand:
        tk = s.get("ticker")
        try:
            r = kget("/markets", {"series_ticker": tk, "status": "settled", "limit": 30})
        except Exception as e:
            print("  markets failed", tk, str(e)[:120])
            continue
        ms = r.get("markets") or []
        ties = [m for m in ms if str(m.get("ticker", "")).endswith("-TIE")]
        if ties:
            hits.append(tk)
        print(f"  {tk}: {len(ms)} recent settled, {len(ties)} TIE")
    print("SERIES WITH TIE MARKETS", hits)
    for tk in hits[:2]:
        r = kget("/markets", {"series_ticker": tk, "status": "settled", "limit": 6})
        ms = r.get("markets") or []
        print("=" * 20, tk)
        print("MARKET", short(ms[0], 3500))
        ev = ms[0].get("event_ticker")
        try:
            print("EVENT", short(kget(f"/events/{ev}"), 2000))
        except Exception as e:
            print("event failed", str(e)[:200])
        for p in ({"limit": 5, "related_event_ticker": ev}, {"limit": 5, "event_ticker": ev}):
            try:
                print("MILESTONE", p, short(kget("/milestones", p), 1500))
            except Exception as e:
                print("milestone failed", p, str(e)[:200])
    try:
        print("CUTOFF", short(kget("/historical/cutoff")))
    except Exception as e:
        print("cutoff failed", e)


# ================================================================ fetch
def soccer_series():
    """Full-time soccer game series: a -TIE market in recent settled markets, ticker ends in GAME (no halves)."""
    p = os.path.join(CACHE, "series.json.gz")
    have = rj(p, None)
    if have:
        return have
    out = {}
    for s in all_series():
        tk = str(s.get("ticker") or "")
        if not tk.endswith("GAME") or "ESOCCER" in tk or "EFOOTBALL" in tk or "EBASKET" in tk:
            continue
        txt = json.dumps(s).lower()
        if "soccer" not in txt and "football" not in txt and "league" not in txt and "liga" not in txt and "cup" not in txt:
            continue
        out[tk] = {"title": s.get("title"), "fee_type": s.get("fee_type"), "fee_mult": s.get("fee_multiplier"), "tags": s.get("tags")}
    keep = {}

    def chk(tk):
        try:
            r = kget("/markets", {"series_ticker": tk, "status": "settled", "limit": 30})
            ms = r.get("markets") or []
            if not ms:
                r = kget("/historical/markets", {"series_ticker": tk, "limit": 30})
                ms = r.get("markets") or []
            return tk, any(str(m.get("ticker", "")).endswith("-TIE") for m in ms)
        except Exception:
            return tk, False
    with ThreadPoolExecutor(6) as ex:
        for tk, ok in ex.map(chk, sorted(out)):
            if ok:
                keep[tk] = out[tk]
    wj(p, keep)
    print(f"soccer full-time series with a Tie market: {len(keep)}", flush=True)
    return keep


def list_series(s):
    rows = []
    for path in ("/markets", "/historical/markets"):
        cur = None
        for _ in range(400):
            p = {"series_ticker": s, "limit": 1000}
            if path == "/markets":
                p["status"] = "settled"
            if cur:
                p["cursor"] = cur
            try:
                r = kget(path, p)
            except Exception as e:
                print(f"  {s} {path} failed: {str(e)[:100]}", flush=True)
                break
            got = r.get("markets") or []
            rows += got
            cur = r.get("cursor")
            if not cur or not got:
                break
    out = {}
    for m in rows:
        tk = str(m.get("ticker") or "")
        if not tk or tk in out or not str(m.get("event_ticker") or "").startswith(s):
            continue
        occ = its(m.get("occurrence_datetime")) or its(m.get("expected_expiration_time"))
        out[tk] = {"t": tk, "ev": m.get("event_ticker"), "name": m.get("yes_sub_title"), "res": m.get("result"),
                   "open": its(m.get("open_time")), "close": its(m.get("close_time")), "occ": occ,
                   "start": occ - 3 * 3600 if occ else 0,      # kickoff = occurrence - 3 h (checked on 2 games vs /milestones)
                   "vol": bot.fnum(m.get("volume_fp") or m.get("volume"), 0), "tie": tk.endswith("-TIE")}
    return out


def crow(c):
    def px(b, k="close"):
        d = c.get(b) or {}
        v = d.get(k + "_dollars")
        if v in (None, ""):
            v = d.get(k)
            if v in (None, ""):
                return None
            v = float(v) / 100
        return round(float(v) * 100, 2)
    pr = c.get("price") or {}
    last = pr.get("close_dollars") or pr.get("close")
    return [int(c.get("end_period_ts") or 0), px("yes_bid"), px("yes_ask"), round(bot.fnum(c.get("volume_fp") or c.get("volume"), 0), 2),
            None if last in (None, "") else round(float(last) * 100, 2), px("yes_ask", "low"), px("yes_bid", "high")]


def fetch(only=None, sides=False):
    """sides=True: also the two team markets of older (historical) games, one call each."""
    ser = soccer_series()
    mp = os.path.join(CACHE, "markets.json.gz")
    mk = rj(mp, {}) or {}
    done = set(rj(os.path.join(CACHE, "listed.json.gz"), []) or [])
    todo = [s for s in sorted(ser) if (not only or s in only) and s not in done]

    def ls(s):
        try:
            return s, list_series(s)
        except Exception as e:
            print("  list failed", s, str(e)[:100], flush=True)
            return s, None
    with ThreadPoolExecutor(4) as ex:
        for s, got in ex.map(ls, todo):
            if got is None:
                continue
            mk.update(got)
            done.add(s)
            print(f"  {s}: {len(got)} markets, {sum(1 for m in got.values() if m['tie'])} ties ({time.time() - T0:.0f}s)", flush=True)
    wj(mp, mk)
    wj(os.path.join(CACHE, "listed.json.gz"), sorted(done))
    print(f"markets {len(mk)}, tie markets {sum(1 for m in mk.values() if m['tie'])}", flush=True)
    cp = os.path.join(CACHE, "candles.json.gz")
    cs = rj(cp, {}) or {}
    cut = its(kget("/historical/cutoff").get("market_settled_ts")) or 0
    # every game with a Tie market: all three markets; hourly candles from PRE_H before kickoff to kickoff
    evs = collections.defaultdict(list)
    for m in mk.values():
        evs[m["ev"]].append(m)
    want = []
    for ev, ms in evs.items():
        if not any(m["tie"] for m in ms) or not all(m["res"] in ("yes", "no") for m in ms):
            continue
        for m in ms:
            if m["t"] not in cs and m["start"] and m["open"]:
                want.append(m)
    live = sorted([m for m in want if m["close"] >= cut], key=lambda m: m["start"])
    old = sorted([m for m in want if m["close"] < cut and (m["tie"] or sides)], key=lambda m: m["start"])  # older: Tie only, one call each
    print(f"candles to fetch: {len(live)} live (batched), {len(old)} historical {'markets' if sides else 'Tie markets'}", flush=True)
    groups = [live[i:i + 25] for i in range(0, len(live), 25)]

    def one(g):
        a = max(min(max(m["open"] - 60, m["start"] - PRE_H * 3600) for m in g), 0)
        b = max(m["start"] for m in g) + 3600
        err = None
        for _ in range(3):
            try:
                r = kget("/markets/candlesticks", {"market_tickers": ",".join(m["t"] for m in g), "start_ts": a, "end_ts": b, "period_interval": 60})
                return g, {x.get("market_ticker"): [crow(c) for c in x.get("candlesticks") or []] for x in r.get("markets") or []}
            except Exception as e:
                err = e
                time.sleep(3)
        return g, err

    def one_old(m):
        a, b = max(m["open"] - 60, m["start"] - PRE_H * 3600), m["start"] + 3600
        for path in (f"/historical/markets/{m['t']}/candlesticks", f"/series/{m['ev'].split('-')[0]}/markets/{m['t']}/candlesticks"):
            try:
                r = kget(path, {"start_ts": a, "end_ts": b, "period_interval": 60})
            except Exception:
                continue
            rows = [crow(c) for c in r.get("candlesticks") or []]
            if rows:
                return [m], {m["t"]: rows}
        return [m], {m["t"]: []}
    bad = 0
    for label, fn, items in (("live", one, groups), ("historical", one_old, old)):
        with ThreadPoolExecutor(6) as ex:
            for i, (g, out) in enumerate(ex.map(fn, items)):
                if isinstance(out, Exception):
                    bad += 1
                    if bad < 4:
                        print("   candles failed", str(out)[:200], flush=True)
                    continue
                for m in g:
                    st = m["start"]
                    cs[m["t"]] = [r for r in out.get(m["t"]) or [] if st - PRE_H * 3600 - 3600 <= r[0] <= st + 3600]
                if i and i % 500 == 0:
                    wj(cp, cs)
                    print(f"   {label} {i}/{len(items)} ({time.time() - T0:.0f}s)", flush=True)
                if time.time() - T0 > 150 * 60:
                    break
        wj(cp, cs)
        print(f"  {label}: candles for {sum(1 for v in cs.values() if v)} of {len(cs)} markets, {bad} failed ({time.time() - T0:.0f}s)", flush=True)
        if time.time() - T0 > 150 * 60:
            print("out of time, run again", flush=True)
            return


# ================================================================ analysis (offline)
BIG = {"KXEPLGAME", "KXLALIGAGAME", "KXSERIEAGAME", "KXBUNDESLIGAGAME", "KXLIGUE1GAME", "KXUCLGAME", "KXUELGAME"}
HOLD = int(dt.datetime(2026, 11, 10, tzinfo=dt.timezone.utc).timestamp())   # soccer_draw's 21 Dec holdout starts here
STAKE = 10.0
TRIES = collections.Counter()


def fixq(rows):
    vals = [x for r in rows for x in (r[1], r[2]) if x is not None]
    if vals and any(0 < x < 0.99 for x in vals) and max(vals) <= 1.01:
        for r in rows:
            for i in (1, 2, 4, 5, 6):
                if r[i] is not None:
                    r[i] = round(r[i] * 100, 2)


def at(rows, T):
    """bid, ask (cents) of the last candle ending at or before T (a real quote), and its time."""
    q = None
    for r in rows:
        if r[0] > T:
            break
        if r[1] is not None and r[2] is not None and r[2] > 0:
            q = (r[1], r[2], r[0])
    return q


def kfee(C, p, mult=1.0):
    return math.ceil(0.07 * mult * C * p * (1 - p) * 100 - 1e-9) / 100


def bet(g, t, price_c, won, extra=0.0, maker=False):
    p = min(0.99, (price_c + extra) / 100)
    C = max(1, int(STAKE / p))
    fee = 0.0 if maker else kfee(C, p, g.get("fm", 1.0))
    return dict(ev=g["ev"], t=t, cost=round(C * p + fee, 4), pay=float(C if won else 0), sh=C, px=p, lg=g["s"], fee=fee)


def load():
    mk = rj(os.path.join(CACHE, "markets.json.gz"), {}) or {}
    cs = rj(os.path.join(CACHE, "candles.json.gz"), {}) or {}
    ser = rj(os.path.join(CACHE, "series.json.gz"), {}) or {}
    evs = collections.defaultdict(list)
    for m in mk.values():
        evs[m["ev"]].append(m)
    games, skip = [], collections.Counter()
    for ev, ms in evs.items():
        tie = [m for m in ms if m["tie"]]
        sides = [m for m in ms if not m["tie"]]
        if len(tie) != 1 or len(sides) != 2 or sum(m["res"] == "yes" for m in ms) != 1:
            skip["shape"] += 1
            continue
        tm = tie[0]
        rows = cs.get(tm["t"])
        if not rows:
            skip["no candles"] += 1
            continue
        fixq(rows)
        s = ev.split("-")[0]
        g = {"ev": ev, "s": s, "start": tm["start"], "won": tm["res"] == "yes", "rows": rows, "vol": tm["vol"],
             "fm": float((ser.get(s) or {}).get("fee_mult") or 1.0), "big": s in BIG, "sides": []}
        for m in sides:
            r2 = cs.get(m["t"]) or []
            fixq(r2)
            g["sides"].append({"t": m["t"], "name": m["name"], "won": m["res"] == "yes", "rows": r2})
        games.append(g)
    games.sort(key=lambda g: g["start"])
    return games, skip


def p100(bets):
    c = sum(b["cost"] for b in bets)
    return 100 * sum(b["pay"] - b["cost"] for b in bets) / c if c else 0.0


def band(bets, z=1.645):
    """90% luck range per $100, one game = one bet."""
    if len(bets) < 3:
        return None
    c = [b["cost"] for b in bets]
    pr = [b["pay"] - b["cost"] for b in bets]
    mc = sum(c) / len(c)
    r = sum(pr) / sum(c)
    var = sum((x - r * y) ** 2 for x, y in zip(pr, c)) / (len(c) - 1)
    se = math.sqrt(var / len(c)) / mc
    return 100 * (r - z * se), 100 * (r + z * se)


def rowtxt(name, bets, mid=None):
    if not bets:
        return f"| {name} | 0 | | | | |"
    won = sum(1 for b in bets if b["pay"] > 0)
    avg = sum(b["px"] for b in bets) / len(bets) * 100
    bd = band(bets)
    bds = f"{bd[0]:+.2f} to {bd[1]:+.2f}" if bd else ""
    if mid is None:
        ts = sorted(b["t"] for b in bets)
        mid = ts[len(ts) // 2]
    h1 = [b for b in bets if b["t"] < mid]
    h2 = [b for b in bets if b["t"] >= mid]
    return f"| {name} | {len(bets)} | {won} | {avg:.0f}c | {p100(bets):+.2f} | {bds} | {p100(h1):+.2f} / {p100(h2):+.2f} |"


HEAD = ("| What | Games | Draw won | Avg price | Per $100 | 90% luck range | 1st half / 2nd half |\n"
        "|---|---|---|---|---|---|---|")


def snap(g, hours, maxspr=None):
    """Draw quote `hours` before kickoff; None when the book is empty or the quote is older than 6 h."""
    T = g["start"] - hours * 3600
    q = at(g["rows"], T)
    if not q or T - q[2] > 6 * 3600:
        return None
    if maxspr is not None and q[1] - q[0] > maxspr:
        return None
    return q


def rule(games, hours=24, lo=15, hi=50, extra=0.0, maxspr=None, pick=None, maker=False):
    out = []
    for g in games:
        if pick and not pick(g):
            continue
        q = snap(g, hours, maxspr)
        if not q:
            continue
        bid, ask, _ = q
        if maker:
            b = bid + 1
            if b >= ask or not (lo <= b < hi):
                continue
            T = g["start"] - hours * 3600
            filled = any(r[5] is not None and r[5] <= b for r in g["rows"] if T + 1 <= r[0] <= g["start"])
            if not filled:
                continue
            out.append(bet(g, T, b, g["won"], maker=True))
            continue
        if not (lo <= ask < hi):
            continue
        out.append(bet(g, g["start"] - hours * 3600, ask, g["won"], extra))
    return out


def fav(g, hours=24):
    """the dearer side's mid price at the snapshot (how lopsided the game is)."""
    best = None
    for X in g["sides"]:
        q = at(X["rows"], g["start"] - hours * 3600)
        if q:
            m = (q[0] + q[1]) / 2
            best = m if best is None else max(best, m)
    return best


def report(log=True):
    import exam
    games, skip = load()
    seen = [g for g in games if g["start"] < HOLD]
    later = [g for g in games if g["start"] >= HOLD]
    L = []
    w = L.append
    w("# Soccer draws on Kalshi (kdraw.py)\n")
    w(f"Generated {dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%MZ}. Research only, paper only.\n")
    t0 = dt.datetime.fromtimestamp(seen[0]["start"], dt.timezone.utc) if seen else None
    w(f"Games with a Tie market and hourly prices: {len(games)} ({len(seen)} before 10 Nov 2026 used here, "
      f"{len(later)} from 10 Nov on kept unseen for soccer_draw's 21 Dec holdout). First game {t0:%Y-%m-%d}. Skipped: {dict(skip)}.\n")
    lg = collections.Counter(g["s"] for g in seen)
    w(f"Leagues: {len(lg)}. Biggest: " + ", ".join(f"{k} {v}" for k, v in lg.most_common(25)) + "\n")
    w("Buy = Kalshi's real sell offer (hourly candle close) at that hour + Kalshi's fee, $10 a game, held to the result. "
      "Draw = full time (90 min + stoppage). One game = one bet.\n")
    w("**Verdict (30 Nov): dropped, no track.** Buying the draw on Kalshi loses about $9-10 per $100 "
      "at every time, price band and league group; the draw comes in about as often as Kalshi's middle price says, "
      "so the sell offer plus the fee is a pure cost. The waiting bid (no fee) is about even and fills mostly when "
      "the draw gets cheaper. Unlike Polymarket, the smaller leagues do not carry a profit here. "
      "League rows above $0 are 3-5 of 94 tried, the usual luck. "
      "**Traps:** 'busy game' (+$25) and 'thin game' (-$75) use the draw market's FINAL volume, which is high when "
      "the game stays level late (in-play trading), so they peek at the result; 'price rose / fell by kickoff' uses later prices. "
      "None of them can be bought.\n")
    # ---- the Polymarket rule copied
    w("## 1. Our Polymarket rule, copied to Kalshi (draw at 15-50c, 24 h before kickoff)\n")
    w(HEAD)
    base = rule(seen)
    TRIES["base"] += 1
    w(rowtxt("24 h before, at the offer + fee", base))
    for x in (1, 2):
        w(rowtxt(f"24 h before, {x}c more a share", rule(seen, extra=x)))
    for h in (6, 1):
        w(rowtxt(f"{h} h before", rule(seen, hours=h)))
        TRIES["hours"] += 1
    w(rowtxt("24 h, offer-bid gap at most 3c", rule(seen, maxspr=3)))
    w(rowtxt("24 h, waiting bid 1c above the best bid, no fee (fills when the offer later reaches our bid)", rule(seen, maker=True)))
    TRIES["variants"] += 4
    w("")
    w("## 2. Where it lives\n")
    w("### By draw price (24 h before)\n")
    w(HEAD)
    for lo, hi in ((15, 22), (22, 27), (27, 32), (32, 50)):
        w(rowtxt(f"{lo}-{hi}c", rule(seen, lo=lo, hi=hi)))
        TRIES["price"] += 1
    w("\n### Big leagues vs the rest (24 h before, 15-50c)\n")
    w(HEAD)
    w(rowtxt("Big 7 (EPL, La Liga, Serie A, Bundesliga, Ligue 1, UCL, UEL)", rule(seen, pick=lambda g: g["big"])))
    w(rowtxt("All other leagues", rule(seen, pick=lambda g: not g["big"])))
    w(rowtxt("Other leagues, 22-32c", rule(seen, lo=22, hi=32, pick=lambda g: not g["big"])))
    TRIES["league"] += 3
    w("\n### By league (24 h before, 15-50c, leagues with 40+ bets)\n")
    w(HEAD)
    bl = collections.defaultdict(list)
    for b in base:
        bl[b["lg"]].append(b)
    for k, v in sorted(bl.items(), key=lambda kv: -len(kv[1])):
        if len(v) >= 40:
            w(rowtxt(k, v))
            TRIES["league1"] += 1
    w("\n### By month (24 h before, 15-50c)\n")
    w(HEAD)
    bm = collections.defaultdict(list)
    for b in base:
        bm[dt.datetime.fromtimestamp(b["t"], dt.timezone.utc).strftime("%Y-%m")].append(b)
    for k in sorted(bm):
        w(rowtxt(k, bm[k]))
    # ---- backward look
    w("\n## 3. Backward look: what did the draws that came in have in common?\n")
    w("Each cut = draws bought 24 h before at the offer + fee, 15-50c. Cuts found this way are 'found by looking'.\n")
    w(HEAD)
    cuts = []

    def addcut(name, pick):
        bs = rule(seen, pick=pick)
        TRIES["backward"] += 1
        cuts.append((name, bs))
        w(rowtxt(name, bs))
    for lo, hi in ((0, 55), (55, 65), (65, 75), (75, 101)):
        addcut(f"favourite at {lo}-{hi}c", lambda g, lo=lo, hi=hi: (fav(g) or 0) >= lo and (fav(g) or 0) < hi)

    def move(g):
        a = snap(g, 24)
        b = snap(g, 1)
        return (b[1] - a[1]) if a and b else None
    addcut("draw price rose 2c+ by kickoff (later info)", lambda g: (move(g) or 0) >= 2)
    addcut("draw price fell 2c+ by kickoff (later info)", lambda g: (move(g) or 0) <= -2)
    for d, nm in ((5, "Saturday"), (6, "Sunday")):
        addcut(nm, lambda g, d=d: dt.datetime.fromtimestamp(g["start"], dt.timezone.utc).weekday() == d)
    addcut("weekday (Mon-Fri)", lambda g: dt.datetime.fromtimestamp(g["start"], dt.timezone.utc).weekday() < 5)
    addcut("thin game (under 5,000 contracts traded in all)", lambda g: g["vol"] < 5000)
    addcut("busy game (50,000+ contracts)", lambda g: g["vol"] >= 50000)
    addcut("women's leagues", lambda g: g["s"].endswith("WGAME") or "WSL" in g["s"] or "NWSL" in g["s"] or "SWPL" in g["s"] or "FRAPLW" in g["s"])
    addcut("cups (CUP / POKAL / COPA / TACA)", lambda g: any(x in g["s"] for x in ("CUP", "POKAL", "COPA", "TACA", "TROPHY")))
    w("")
    w("## 4. The exam\n")
    w("```")
    ntries = sum(TRIES.values())
    card = exam.score(base, "Kalshi soccer draw at 15-50c, 24h before (soccer_draw copied)", tries=ntries,
                      src="kdraw.py report", log=log, quiet=True)
    w(json.dumps({k: card.get(k) for k in ("bets", "groups", "per100", "verdict", "luck_tries")}, default=str))
    other = rule(seen, pick=lambda g: not g["big"])
    card2 = exam.score(other, "Kalshi soccer draw, smaller leagues only, 15-50c 24h before", tries=ntries,
                       src="kdraw.py report", log=log, quiet=True)
    w(json.dumps({k: card2.get(k) for k in ("bets", "groups", "per100", "verdict", "luck_tries")}, default=str))
    w("```")
    w(f"\nVersions looked at: {ntries} ({dict(TRIES)}).\n")
    w("## 5. Biggest single results (24 h rule)\n")
    for b in sorted(base, key=lambda b: -(b["pay"] - b["cost"]))[:5]:
        w(f"- {b['ev']} bought at {b['px'] * 100:.0f}c, cost ${b['cost']:.2f}, back ${b['pay']:.2f}")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


def main():
    a = sys.argv[1:] or ["peek"]
    if a[0] == "peek":
        peek()
    elif a[0] == "fetch":
        sides = "sides" in a[1:]
        fetch([x for x in a[1:] if x != "sides"] or None, sides=sides)
    elif a[0] == "report":
        report()


if __name__ == "__main__":
    main()
