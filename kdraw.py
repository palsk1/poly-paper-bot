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


def fetch(only=None):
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
    old = sorted([m for m in want if m["close"] < cut and m["tie"]], key=lambda m: m["start"])  # older: Tie only, one call each
    print(f"candles to fetch: {len(live)} live (batched), {len(old)} historical Tie markets", flush=True)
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


def main():
    a = sys.argv[1:] or ["peek"]
    if a[0] == "peek":
        peek()
    elif a[0] == "fetch":
        fetch(a[1:] or None)
    elif a[0] == "report":
        report()


if __name__ == "__main__":
    main()
