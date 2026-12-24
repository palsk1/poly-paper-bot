"""Gap late: first cheap look on 1-minute prices (picking dates only)."""
import bisect, collections, os, sys, time, math, statistics as S
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import stages
rj = stages.rj
PER = {"nba": (4, 720), "nhl": (3, 1200), "nfl": (4, 900), "ncaaf": (4, 900), "ncaamb": (2, 1200), "wnba": (4, 600), "ncaawb": (4, 600)}
UP = {"nhl"}   # sports whose clock counts up

def games(sport):
    """[{ev, t0, yes_home, res, mins, plays:[wall,sec_left_regulation,lead of YES team]}] by date"""
    pl = rj(f"bt_cache/gap_late/plays_{sport}.json.gz")
    gs, mt = [], {}
    for root in ("bt_cache/stg", "bt_cache/gap_late/new"):
        stages.CACHE = root
        have = {g["ev"] for g in gs}
        gs += [g for g in stages.load_sport(sport) if g["ev"] not in have]
        mt = {**(rj(f"{root}/{sport}/match.json.gz") or {}), **mt}
    nper, plen = PER[sport]
    out = []
    for g in gs:
        p = pl.get(mt[g["ev"]][0]) or []
        rows, tot = [], []
        for w, n, c, a, h in p:
            if sport == "nhl" : c = plen - c if sport in UP else c
            left = (nper - n) * plen + c if n <= nper else -1
            lead = (h - a) if g["side"] == "home" else (a - h)
            rows.append((w, left, lead, n)); tot.append((w, a + h))
        if len(rows) < 20: continue
        g["plays"] = rows; g["tot"] = tot; g["t0"] = rows[0][0]
        g["w"] = [r[0] for r in rows]
        g["mw"] = [m[0] for m in g["mins"]]
        out.append(g)
    out.sort(key=lambda g: g["t0"])
    return out

CUT = {"nba": "2026-03-26", "ncaamb": "2026-02-21", "nhl": "2026-04-05", "nfl": "2026-09-20", "ncaaf": "2026-10-03", "ncaawb": "2026-02-28", "wnba": "2026-08-07"}   # sealed from here on
def cut(gs, sport): return time.mktime(time.strptime(CUT[sport], "%Y-%m-%d")) - time.timezone if sport in CUT else gs[len(gs) * 2 // 3]["t0"]
if __name__ == "__main__":
    for s in ("nba", "nhl", "nfl", "ncaaf"):
        gs = games(s); c = cut(gs, s)
        print(s, len(gs), "cut", time.strftime("%Y-%m-%d", time.gmtime(c)), "first", time.strftime("%Y-%m-%d", time.gmtime(gs[0]["t0"])), "last", time.strftime("%Y-%m-%d", time.gmtime(gs[-1]["t0"])))
        g = gs[5]; print(g["plays"][:2], g["plays"][100], g["plays"][-3:], g["res"], g["mins"][-3:])
