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
