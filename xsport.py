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


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "peek":
        peek()
    elif cmd == "peek2":
        peek2()
    elif cmd == "fetch":
        fetch(int(sys.argv[2]) if len(sys.argv) > 2 else 75)
    elif cmd == "report":
        report()
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
