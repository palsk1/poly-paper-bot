#!/usr/bin/env python3
"""Soccer during the game (gap hunt, idea 6, 24 Dec 2026). Network parts run in GitHub Actions:
  probe gap_soccer_peek            what the free sources look like
"""
import collections, gzip, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
import bot, yesno

DIR = "bt_cache/gap_soccer"
T0 = time.time()
E = "https://site.api.espn.com/apis/site/v2/sports/soccer"
G = "https://gamma-api.polymarket.com"
its = lambda s: yesno.iso_ts(s) if s else None


def rj(p, d=None):
    try:
        with gzip.open(os.path.join(DIR, p), "rt") as f:
            return json.load(f)
    except Exception:
        return d


def wj(p, o):
    os.makedirs(DIR, exist_ok=True)
    q = os.path.join(DIR, p)
    with gzip.open(q + ".tmp", "wt") as f:
        json.dump(o, f, separators=(",", ":"))
    os.replace(q + ".tmp", q)


def sh(x, n=1500):
    return (x if isinstance(x, str) else json.dumps(x, separators=(",", ":")))[:n]


def peek():
    for d in ("20260926", "20251108"):
        j = bot.http_json(f"{E}/all/scoreboard", {"dates": d, "limit": 900})
        evs = j.get("events") or []
        print(d, "all:", len(evs), "events", collections.Counter((e.get("uid") or "").split("~e:")[0] for e in evs).most_common(15))
        if evs:
            print(sh(evs[0], 2500))
        ok = n = 0
        for e in evs[:: max(1, len(evs) // 12)]:
            try:
                s = bot.http_json(f"{E}/all/summary", {"event": e["id"]})
            except Exception as x:
                print("  sum fail", str(x)[:100]); continue
            ke = s.get("keyEvents") or []
            w = [k for k in ke if k.get("wallclock")]
            print("  ", e.get("name"), e.get("date"), sh((s.get("header") or {}).get("league", {}).get("slug") or ""), "keyEvents", len(ke), "wall", len(w), "comm", len(s.get("commentary") or []),
                  [(k["type"].get("text"), k["clock"].get("displayValue"), k.get("wallclock")) for k in w][:14])
    print(sh([k for k in ke if k.get("scoringPlay")][:2], 2500))
    print("== kalshi series")
    r = yesno.kget("/series", {})
    for s in r.get("series") or []:
        t = s["ticker"]
        if re.search(r"^KX(EPL|MLS|UCL|EFLCHAMP|LIGUE1|LALIGA|SERIEA|EREDIV|WC)", t):
            print("  ", t, s.get("title"), s.get("fee_type"), s.get("fee_multiplier"))
    print("== kalshi milestones / live data")
    for tk in ("KXEPLGAME", "KXEPLTOTAL", "KXEPLBTTS"):
        r = yesno.kget("/markets", {"series_ticker": tk, "status": "settled", "limit": 3})
        print(tk, sh(r.get("markets") or [], 2500))
    print("== polymarket")
    j = bot.http_json(f"{G}/events/keyset", {"tag_id": 100350, "closed": "true", "limit": 5, "order": "startTime", "ascending": "false"})
    evs = bot.envelope_rows(j, "events", "data")
    for e in evs[:5]:
        print("  ", e.get("slug"), e.get("title"), e.get("startTime"), e.get("endDate"), len(e.get("markets") or []))
    if evs:
        print(sh(evs[0], 5000))


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
