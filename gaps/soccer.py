#!/usr/bin/env python3
"""Soccer during the game (gap hunt, idea 6, 24 Dec 2026). Network parts run in GitHub Actions:
  probe gap_soccer_peek            what the free sources look like
"""
import collections, gzip, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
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


UA = "research-script/1.0"        # honest generic name; if a site refuses it we use another source


def get(url, params=None):
    """One plain request with an honest name -> (status, json or text)."""
    if params:
        url += "?" + urllib.parse.urlencode(params, doseq=True)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"}), timeout=30) as r:
            t = r.read().decode("utf-8", "replace")
            try:
                return r.status, json.loads(t)
            except ValueError:
                return r.status, t
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:300].decode("utf-8", "replace")
    except Exception as e:
        return 0, str(e)[:200]


def peek():
    print("== espn, one league, honest name")
    st, j = get(f"{E}/eng.1/scoreboard", {"dates": "20260926"})
    print(st, sh(j, 1500))
    if st == 200 and j.get("events"):
        st, s = get(f"{E}/eng.1/summary", {"event": j["events"][0]["id"]})
        print(st, sh([k for k in (s.get("keyEvents") or [])][:6], 3000) if st == 200 else sh(s))
    print("== kalshi live data for soccer (milestones)")
    r = yesno.kget("/markets", {"series_ticker": "KXEPLGAME", "status": "settled", "limit": 3})
    ev = (r.get("markets") or [{}])[0].get("event_ticker")
    for p in ({"related_event_ticker": ev, "limit": 5},):
        try:
            m = yesno.kget("/milestones", p).get("milestones") or []
            print(ev, sh(m, 1800))
            for x in m[:2]:
                for path in (f"/live_data/{x.get('type')}/milestone/{x['id']}", f"/live_data/milestone/{x['id']}", f"/live_data/{x.get('type')}/milestone/{x['id']}/game_stats", f"/live_data/milestone/{x['id']}/game_stats"):
                    try:
                        print("  ", path, sh(yesno.kget(path, {}), 4000))
                    except Exception as e:
                        print("  ", path, str(e)[:120])
        except Exception as e:
            print("  milestones", str(e)[:200])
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
