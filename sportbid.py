#!/usr/bin/env python3
"""Paper card `sport_bid` (14 Dec 2026, Jan: "Go"): the pre-game sports bid on Polymarket, 1c under Kalshi's price.

The lead from `xsport.py` / `backtest/scalable_1214.md`: Kalshi sets the price of a game and Polymarket follows within
the minute. So before the game starts, a waiting buy offer on Polymarket 1c under Kalshi's middle price (on either team)
gets bought into dips that tend to come back. History, 4 Oct-13 Dec: +$8.70 per $100 on 676 games, "Ahead, but could
be luck", paper fills.

LISTEN ONLY. No account, no key, no orders. Once a day (daily.yml) this replays every game that finished since the start
day with the FROZEN rule below, on the public price history of both sites (Kalshi 1-minute candles, every Polymarket
trade), so the card is a day behind. Unlike the history test it also checks how many shares really traded through
our price in that minute: a bid only counts as filled for the part that real sellers could have filled.

Frozen rule (do not change, it resets the test):
- games: NBA, NFL, NHL, college football, college basketball, ATP, WTA moneylines listed on both sites,
  Kalshi game $50k+ traded, Polymarket game $20k+ traded (`xsport.LEAGUES`, `K_MIN_VOL`, `P_MIN_VOL`);
- only the 3 hours before the start; Kalshi's book must have both sides and a gap of at most 6c;
- every minute: bid floor(Kalshi middle - 1c) on Polymarket for the Kalshi-Yes team, and floor(100 - middle - 1c) for
  the other team, standing for one minute; filled if a Polymarket trade went strictly below it in that minute;
- after a fill in a game, 10 minutes without new bids in that game; $10 a bid, no fee (waiting side), hold to the end.

    python3 sportbid.py paper      # daily.yml: score finished games since the start day, write state/sport_bid.json
    python3 sportbid.py selftest   # offline check of the rule and the fill count
    python3 sportbid.py show       # print the card's totals
    python3 sportbid.py dry [days] # probe nfx_sportbid_dry_6: the same on the last N days, into /tmp (fill check)
"""
import collections
import json
import math
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import xsport as X

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "sport_bid.json")
START = 1797206400          # 2026-12-14 00:00 UTC: games starting from here count
STAKE = 10.0
D = 1                       # cents under Kalshi's middle
EVERY = 10                  # minutes of rest in a game after a fill
LOOKBACK = 4 * 86400        # each run re-looks at games settled in the last 4 days
POT = 200.0


def load():
    try:
        with open(STATE) as f:
            return json.load(f)
    except Exception:
        return {"start": START, "games": {}}


def save(st):
    st["updated"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    tmp = STATE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(st, f, separators=(",", ":"))
    os.replace(tmp, STATE)


def bids(g, trades):
    """The frozen rule on one finished game. g: xsport game dict (kc, pb, start, close, res); trades: [[ts, q, shares]].
    Returns bets: {t, side, px (cents), won, ours (shares), below (shares traded strictly under our price in the
    fill minute), frac (part of our bid real sellers could fill), cost, pnl, cost_best, pnl_best}."""
    by_min = collections.defaultdict(list)
    for ts, q, sh in trades:
        by_min[int(ts) // 60 * 60].append((q * 100, sh))
    R = X.series(g)
    out, nxt = [], 0
    for i in range(len(R) - 1):
        r, n = R[i], R[i + 1]
        if r is None or n is None or i < nxt or n["pl"] is None or r["live"]:
            continue
        mid = (r["kb"] + r["ka"]) / 2
        by, bn = math.floor(mid - D), math.floor(100 - mid - D)
        minute = n["T"] - 60                           # the Polymarket minute the bid stands in
        hit = False
        for side, px, won, filled in (("yes", by, g["res"], 1 <= by and n["pl"] < by),
                                      ("no", bn, 1 - g["res"], 1 <= bn and n["ph"] > 100 - bn)):
            if not filled:
                continue
            ours = STAKE / (px / 100)
            if side == "yes":
                below = sum(sh for q, sh in by_min.get(minute, []) if q < px)
            else:
                below = sum(sh for q, sh in by_min.get(minute, []) if q > 100 - px)
            frac = max(0.0, min(1.0, below / ours))
            pnl_full = ours * won - STAKE
            out.append({"t": r["T"], "side": side, "px": px, "won": won, "ours": round(ours, 2), "below": round(below, 2),
                        "frac": round(frac, 4), "cost": round(STAKE * frac, 4), "pnl": round(pnl_full * frac, 4),
                        "cost_best": STAKE, "pnl_best": round(pnl_full, 4)})
            hit = True
        if hit:
            nxt = i + EVERY
    return out


def paper(max_s=10 * 60):
    T0 = time.time()
    st = load()
    games = st.setdefault("games", {})
    since = max(START, int(time.time()) - LOOKBACK)
    new = 0
    for lg, (ks, ps) in X.LEAGUES.items():
        try:
            km = X.k_markets(ks, since)
        except Exception as e:
            print(f"{lg}: Kalshi list failed ({str(e)[:80]})")
            continue
        kg = collections.defaultdict(list)
        for m in km.values():
            kg[m["ev"]].append(m)
        try:
            pm = X.pm_events(ps, since - 2 * 86400)
        except Exception as e:
            print(f"{lg}: Polymarket list failed ({str(e)[:80]})")
            continue
        mt = X.match(kg, pm)
        todo = []
        for ev, v in mt.items():
            k, p = km[v["kt"]], pm[v["cid"]]
            if ev in games or p["start"] < START or k["vol"] < X.K_MIN_VOL:
                continue
            todo.append((ev, v, k, p))

        def one(x):
            ev, v, k, p = x
            raw = []
            kc = X.k_candles(k, p["start"])
            pb = X.pm_bars(p, p["start"], k["close"], v["pi"], raw)
            if not kc or pb is None:
                return ev, None
            g = {"kc": kc, "pb": pb, "start": p["start"], "close": k["close"], "res": 1 if k["res"] == "yes" else 0}
            return ev, {"lg": lg, "team": k["name"], "kt": k["t"], "slug": p["slug"], "start": p["start"], "res": g["res"],
                        "bets": bids(g, raw)}
        with ThreadPoolExecutor(4) as ex:
            for ev, g in ex.map(one, todo):
                if g is not None:
                    games[ev] = g
                    new += 1
        print(f"{lg}: {len(mt)} games on both sites since {time.strftime('%m-%d', time.gmtime(since))}, {len(todo)} new, "
              f"{len(games)} on the card ({time.time() - T0:.0f}s)", flush=True)
        save(st)
        if time.time() - T0 > max_s:
            print("out of time, the rest next run")
            break
    save(st)
    show(st)
    return new


def totals(st=None):
    st = st or load()
    B = [b for g in st.get("games", {}).values() for b in g["bets"]]
    cost = sum(b["cost"] for b in B)
    pnl = sum(b["pnl"] for b in B)
    cb = sum(b["cost_best"] for b in B)
    pb = sum(b["pnl_best"] for b in B)
    full = sum(1 for b in B if b["frac"] >= 1)
    return {"games": len(st.get("games", {})), "with_bets": sum(1 for g in st.get("games", {}).values() if g["bets"]),
            "bids": len(B), "full": full, "cost": cost, "pnl": pnl, "per100": 100 * pnl / cost if cost else 0.0,
            "cost_best": cb, "pnl_best": pb, "per100_best": 100 * pb / cb if cb else 0.0}


def bets(st=None):
    """[(game start, cost, pnl)] one per game with bets (a game's bets win and lose together), oldest first."""
    st = st or load()
    out = []
    for g in st.get("games", {}).values():
        if g["bets"]:
            out.append((g["start"], sum(b["cost"] for b in g["bets"]), sum(b["pnl"] for b in g["bets"])))
    return sorted(out)


def show(st=None):
    t = totals(st)
    print(f"sport_bid: {t['games']} games watched, {t['with_bets']} with fills, {t['bids']} bids filled "
          f"({t['full']} whole). Counted at the shares really traded: ${t['pnl']:+.2f} on ${t['cost']:.2f} "
          f"({t['per100']:+.2f} per $100). If every bid were filled whole: ${t['pnl_best']:+.2f} on ${t['cost_best']:.2f} "
          f"({t['per100_best']:+.2f} per $100).")


def selftest():
    T = START + 3600 * 10
    st0 = T - 3 * 3600
    kc, pb, trades = [], [], []
    for i in range(200):
        t = st0 + 60 * i
        kc.append([t + 60, 49.0, 51.0, 49.0, 51.0, 100, 49, 51, 50])     # Kalshi middle 50c
    # minute 5: a Poly trade at 48c (< our 49c Yes bid): 30 shares; our $10 at 49c = 20.4 shares -> whole fill
    pb.append([st0 + 5 * 60, 0.48, 0.50, 0.50, 20.0, 0.0])
    trades += [[st0 + 5 * 60 + 10, 0.48, 30.0]]
    # minute 8: inside the 10-minute rest: ignored
    pb.append([st0 + 8 * 60, 0.40, 0.50, 0.50, 5.0, 0.0])
    trades += [[st0 + 8 * 60 + 5, 0.40, 50.0]]
    # minute 30: a trade at 52c on the Kalshi-Yes team = 48c for the other team (< our 49c No bid), only 5 shares
    pb.append([st0 + 30 * 60, 0.50, 0.52, 0.50, 5.0, 0.0])
    trades += [[st0 + 30 * 60 + 5, 0.52, 5.0]]
    # after the start: ignored
    pb.append([T + 600, 0.30, 0.70, 0.5, 50.0, 0.0])
    trades += [[T + 610, 0.30, 100.0]]
    g = {"kc": kc, "pb": pb, "start": T, "close": st0 + 200 * 60, "res": 1}
    b = bids(g, trades)
    assert len(b) == 2, b
    assert b[0]["side"] == "yes" and b[0]["px"] == 49 and b[0]["frac"] == 1 and b[0]["won"] == 1, b[0]
    assert abs(b[0]["pnl"] - (10 / 0.49 - 10)) < 1e-3
    assert b[1]["side"] == "no" and b[1]["px"] == 49 and b[1]["won"] == 0, b[1]
    assert abs(b[1]["frac"] - 5 / (10 / 0.49)) < 1e-3 and abs(b[1]["pnl"] + 10 * b[1]["frac"]) < 1e-3, b[1]
    st = {"games": {"E1": {"start": T, "bets": b}}}
    t = totals(st)
    assert t["bids"] == 2 and t["full"] == 1 and abs(t["cost"] - 10 - 10 * b[1]["frac"]) < 1e-3
    assert len(bets(st)) == 1
    print("sportbid selftest ok")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    if cmd == "paper":
        paper()
    elif cmd == "selftest":
        selftest()
    elif cmd == "dry":
        global STATE, START, LOOKBACK
        days = int(sys.argv[2]) if len(sys.argv) > 2 else 6
        STATE, LOOKBACK = "/tmp/sport_bid_dry.json", days * 86400
        START = int(time.time()) - days * 86400
        paper(max_s=200 * 60)
        st = load()
        B = [b for g in st["games"].values() for b in g["bets"]]
        by = collections.defaultdict(list)
        for g in st["games"].values():
            for b in g["bets"]:
                by[g["lg"]].append(b)
        for lg, v in sorted(by.items()):
            print(f"  {lg}: {len(v)} bids, {sum(1 for b in v if b['frac'] >= 1)} whole, average part filled "
                  f"{sum(b['frac'] for b in v) / len(v):.2f}, shares traded under our price (middle) "
                  f"{sorted(b['below'] for b in v)[len(v) // 2]:.0f} vs ours {sorted(b['ours'] for b in v)[len(v) // 2]:.0f}, "
                  f"held ${sum(b['pnl'] for b in v):+.2f} / whole ${sum(b['pnl_best'] for b in v):+.2f}")
    elif cmd == "show":
        show()
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
