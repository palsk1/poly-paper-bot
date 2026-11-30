"""Any pattern in Kalshi soccer games (30 Nov, Jan: "look for any viable pattern in it, not only draws").

Same data as kdraw.py (bt_cache/nf/kdraw: every Kalshi soccer game with its three markets, hourly bid/ask
candles from 40 h before kickoff). Research only, paper only.

    python3 kteams.py report      -> backtest/kteams.md

What it tests, one game = one bet, $10 a bet, Kalshi's fee:
  1. Is the price right?  wins vs what the middle price says, by price band, for favourite / underdog / draw.
  2. A grid: Yes at the real sell offer or No at 100 - the real best bid, for favourite / underdog / draw,
     home / away, 24 h / 6 h / 1 h before kickoff, by price band. Picked on games before SPLIT,
     checked on games from SPLIT to 10 Nov 2026 (games from 10 Nov stay unseen for soccer_draw's holdout).
  3. Price moves from 24 h to 1 h before: follow or fade.
  4. The three prices together: can you buy all three for under $1, or all three No's for under $2?
  5. Waiting bids (no fee) on the favourite and the underdog.
  6. The exam on the best find.
"""
import collections
import datetime as dt
import math
import os
import sys

import kdraw
from kdraw import at, kfee, p100, band, HOLD, STAKE

OUT = os.path.join("backtest", "kteams.md")
SPLIT = int(dt.datetime(2026, 7, 1, tzinfo=dt.timezone.utc).timestamp())
HOURS = (24, 6, 1)
BANDS = [(0, 10), (10, 20), (20, 30), (30, 40), (40, 50), (50, 60), (60, 70), (70, 80), (80, 90), (90, 100)]
TRIES = collections.Counter()

VERDICT = """**Verdict (30 Nov): one thin lean, the long-shot team's No. Dropped (Jan: "Doesn't seem worth it"), no track. Don't redo.**

- Kalshi prices soccer games well. Favourites win a hair more than their price, and teams priced under 10c win about 4 in 100 against the 7 the price says. That is the only crack.
- The lean: 6 hours before kickoff, buy No on a team whose middle price is under 10c (you pay about 94c and get $1 if they don't win). All 1,747 games before 10 Nov: +$1.16 per $100, 11 of 17 months ahead (all 6 behind months were small or early), $192 profit on $16,500 bet at $10 a game. Away long shots: look games +$1.91, check games +$0.68 (695 bets), exam "Promising, needs more bets".
- Ceiling (rough guess): about 10 games a day lately, so about $1.40 a day at $10 a game, $3.50 at $25; about $50-125 out at once (money back within a day); size limit unknown (most of these books have a 1c gap); a bad day was -$22 at $10 (three long shots won the same day).
- Everything else loses: underdogs, draws, home/away, following or fading price moves (-$2 to -$15 per $100), three-way totals (sell offers add to 103c in the middle; the 3 "free money" games are empty books at 1c each), waiting bids (mixed: favourite 60-80c +$4.64 on the check games but -$3.00 where looked).
- Traps: middle price on empty books (Yes on a 40-50c draw cost 85c at the real offer), the three-way 1c books, final volume (not used).
"""


def home_code(g):
    """('home ticker code', 'away ticker code') from the event ticker, or None."""
    tail = g["ev"].split("-", 1)[1] if "-" in g["ev"] else ""
    body = tail[7:]  # YYMMMDD then HOMEAWAY
    codes = [X["t"].rsplit("-", 1)[-1] for X in g["sides"]]
    if len(codes) != 2 or not body:
        return None
    for a, b in (codes, codes[::-1]):
        if body == a + b:
            return a, b
    for a, b in (codes, codes[::-1]):
        if body.startswith(a) and body.endswith(b):
            return a, b
    return None


def quotes(g, hours):
    """{'fav','dog','draw'} -> dict(bid, ask, mid, won, home) at `hours` before kickoff; None if any quote is missing / stale."""
    T = g["start"] - hours * 3600
    out = []
    hc = home_code(g)
    for X in g["sides"]:
        q = at(X["rows"], T)
        if not q or T - q[2] > 6 * 3600 or q[1] <= q[0] and q[1] < 100:
            return None
        code = X["t"].rsplit("-", 1)[-1]
        out.append(dict(bid=q[0], ask=q[1], mid=(q[0] + q[1]) / 2, won=X["won"],
                        home=(None if not hc else code == hc[0]), name=X["name"], rows=X["rows"]))
    q = at(g["rows"], T)
    if not q or T - q[2] > 6 * 3600:
        return None
    out.sort(key=lambda x: -x["mid"])
    d = dict(bid=q[0], ask=q[1], mid=(q[0] + q[1]) / 2, won=g["won"], home=None, name="draw", rows=g["rows"])
    return {"fav": out[0], "dog": out[1], "draw": d, "T": T}


def buy(g, T, price_c, won, maker=False):
    p = price_c / 100
    if not (0.005 <= p <= 0.995):
        return None
    C = max(1, int(STAKE / p))
    fee = 0.0 if maker else kfee(C, p, g.get("fm", 1.0))
    return dict(ev=g["ev"], t=T, cost=round(C * p + fee, 4), pay=float(C if won else 0), sh=C, px=p, lg=g["s"], fee=fee)


def has_sides(g):
    return len(g["sides"]) == 2 and all(X["rows"] for X in g["sides"])


def row(name, bets, extra=""):
    if not bets:
        return f"| {name} | 0 | | | | | {extra} |"
    won = sum(1 for b in bets if b["pay"] > 0)
    avg = sum(b["px"] for b in bets) / len(bets) * 100
    bd = band(bets)
    bds = f"{bd[0]:+.2f} to {bd[1]:+.2f}" if bd else ""
    return f"| {name} | {len(bets)} | {won} | {avg:.0f}c | {p100(bets):+.2f} | {bds} | {extra} |"


HEAD = ("| What | Bets | Won | Avg price | Per $100 | 90% luck range | Check games (from 1 Jul) |\n"
        "|---|---|---|---|---|---|---|")


def grid(games):
    """every cut: (hours, role, venue, side, band) -> list of bets, built once."""
    cuts = collections.defaultdict(list)
    for g in games:
        for h in HOURS:
            Q = quotes(g, h)
            if not Q:
                continue
            for role in ("fav", "dog", "draw"):
                x = Q[role]
                venues = ["any"] + ([("home" if x["home"] else "away")] if x["home"] is not None else [])
                for side in ("yes", "no"):
                    px = x["ask"] if side == "yes" else 100 - x["bid"]
                    won = x["won"] if side == "yes" else not x["won"]
                    ref = x["mid"]
                    bd = next(((a, b) for a, b in BANDS if a <= ref < b), None)
                    if bd is None:
                        continue
                    b = buy(g, Q["T"], px, won)
                    if not b:
                        continue
                    for v in venues:
                        cuts[(h, role, v, side, bd)].append(b)
    return cuts


def moves(games, lo_h=24, hi_h=1, step=3):
    """fav / dog price change 24h -> 1h; at 1h buy the side that moved up (follow) or the one that moved down (fade)."""
    out = collections.defaultdict(list)
    for g in games:
        A, B = quotes(g, lo_h), quotes(g, hi_h)
        if not A or not B:
            continue
        for X in g["sides"] + [None]:
            nm = X["name"] if X else "draw"
            a = next((v for k, v in A.items() if k != "T" and v["name"] == nm), None)
            b = next((v for k, v in B.items() if k != "T" and v["name"] == nm), None)
            if not a or not b:
                continue
            d = b["mid"] - a["mid"]
            kind = "draw" if nm == "draw" else "team"
            if d >= step:
                out[(kind, "rose", "yes")].append(buy(g, B["T"], b["ask"], b["won"]))
                out[(kind, "rose", "no")].append(buy(g, B["T"], 100 - b["bid"], not b["won"]))
            elif d <= -step:
                out[(kind, "fell", "yes")].append(buy(g, B["T"], b["ask"], b["won"]))
                out[(kind, "fell", "no")].append(buy(g, B["T"], 100 - b["bid"], not b["won"]))
    return {k: [x for x in v if x] for k, v in out.items()}


def threeway(games):
    """every hourly candle 40h -> kickoff where all three asks sum under 100c (buy all three = $1 back),
    or all three bids sum over 200c... (No on all three costs 300 - sum of bids, pays $2)."""
    yes_gaps, no_gaps, sums_ask, sums_bid = [], [], [], []
    for g in games:
        if not has_sides(g):
            continue
        rows3 = [g["rows"]] + [X["rows"] for X in g["sides"]]
        ts = sorted({r[0] for r in g["rows"] if g["start"] - 40 * 3600 <= r[0] <= g["start"]})
        best_y, best_n = None, None
        for T in ts:
            qs = [at(r, T) for r in rows3]
            if any(not q or T - q[2] > 3600 for q in qs):
                continue
            sa = sum(q[1] for q in qs)
            sb = sum(q[0] for q in qs)
            sums_ask.append(sa)
            sums_bid.append(sb)
            # buy all three Yes at the asks, 10 contracts each, with fees
            C = 10
            costy = sum(q[1] / 100 * C + kfee(C, q[1] / 100, g["fm"]) for q in qs)
            gy = C - costy
            costn = sum((100 - q[0]) / 100 * C + kfee(C, (100 - q[0]) / 100, g["fm"]) for q in qs)
            gn = 2 * C - costn
            if best_y is None or gy > best_y[0]:
                best_y = (gy, T, sa)
            if best_n is None or gn > best_n[0]:
                best_n = (gn, T, sb)
        if best_y and best_y[0] > 0:
            yes_gaps.append((g["ev"],) + best_y)
        if best_n and best_n[0] > 0:
            no_gaps.append((g["ev"],) + best_n)
    return yes_gaps, no_gaps, sums_ask, sums_bid


def waiting(games, role, lo, hi, hours=24):
    """bid 1c above the best bid on role's Yes, no fee, fills if a later candle's lowest offer reaches it."""
    out = []
    for g in games:
        Q = quotes(g, hours)
        if not Q:
            continue
        x = Q[role]
        b = x["bid"] + 1
        if b >= x["ask"] or not (lo <= b < hi):
            continue
        if any(r[5] is not None and r[5] <= b for r in x["rows"] if Q["T"] + 1 <= r[0] <= g["start"]):
            bb = buy(g, Q["T"], b, x["won"], maker=True)
            if bb:
                out.append(bb)
    return out


def calib(games, hours=24):
    t = collections.defaultdict(lambda: [0, 0.0, 0])  # n, sum mid, wins
    for g in games:
        Q = quotes(g, hours)
        if not Q:
            continue
        for role in ("fav", "dog", "draw"):
            x = Q[role]
            bd = next(((a, b) for a, b in BANDS if a <= x["mid"] < b), None)
            if not bd:
                continue
            c = t[(role, bd)]
            c[0] += 1
            c[1] += x["mid"]
            c[2] += x["won"]
    return t


def report(log=True):
    import exam
    games, _ = kdraw.load()
    games = [g for g in games if g["start"] < HOLD and has_sides(g)]
    find = [g for g in games if g["start"] < SPLIT]
    check = [g for g in games if g["start"] >= SPLIT]
    L = []
    w = L.append
    w("# Any pattern in Kalshi soccer games (kteams.py)\n")
    w(f"Generated {dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%MZ}. Research only, paper only.\n")
    w(f"Games with all three markets priced: {len(games)} before 10 Nov 2026 ({len(find)} before 1 Jul 2026 to look in, "
      f"{len(check)} from 1 Jul to 9 Nov to check). Games from 10 Nov stay unseen. "
      "Buy Yes = the real sell offer; buy No = 100 minus the real best bid; Kalshi's fee; $10 a bet; one game = one bet per line; "
      "favourite / underdog = the dearer / cheaper team at that hour; home = first team in Kalshi's ticker.\n")

    w(VERDICT + "\n")
    w("## 1. Is the price right? (24 h before, all games)\n")
    w("| Who | Price band (middle) | Games | Price says win per 100 | Really won per 100 |\n|---|---|---|---|---|")
    for (role, bd), (n, sm, wn) in sorted(calib(games).items(), key=lambda kv: (kv[0][0], kv[0][1])):
        if n >= 50:
            w(f"| {role} | {bd[0]}-{bd[1]}c | {n} | {sm / n:.1f} | {100 * wn / n:.1f} |")
    w("")

    w("## 2. The grid: every simple bet, looked for on games before 1 Jul, checked after\n")
    cf, cc = grid(find), grid(check)
    ok = {k: v for k, v in cf.items() if len(v) >= 150}
    TRIES["grid"] += len(ok)
    rank = sorted(ok, key=lambda k: -p100(ok[k]))
    w(f"{len(ok)} cuts with 150+ bets. Best 25 and worst 5 on the look games:\n")
    w(HEAD)
    for k in rank[:25] + rank[-5:]:
        h, role, v, side, bd = k
        nm = f"{side.upper()} on {role} ({v}) {bd[0]}-{bd[1]}c, {h} h before"
        ch = cc.get(k) or []
        w(row(nm, ok[k], f"{len(ch)} bets, {p100(ch):+.2f}" if ch else "none"))
    allf = [b for v in [cf[k] for k in cf if k[2] == "any" and k[0] == 24] for b in v]
    w("")
    w(f"Everything at 24 h (every side, every band, Yes and No): {p100(allf):+.2f} per $100 on {len(allf)} bets.\n")
    pos = [k for k in rank if p100(ok[k]) > 0]
    held = [k for k in pos if cc.get(k) and len(cc[k]) >= 50 and p100(cc[k]) > 0]
    w(f"Cuts ahead on the look games: {len(pos)} of {len(ok)}. Of those, still ahead on the check games (50+ bets): {len(held)}.\n")

    w("## 3. Price moves from 24 h to 1 h before kickoff (3c+), buy at 1 h\n")
    w(HEAD)
    mf, mc = moves(find), moves(check)
    for k in sorted(mf):
        TRIES["moves"] += 1
        ch = mc.get(k) or []
        w(row(f"{k[2].upper()} on the {k[0]} whose price {k[1]}", mf[k], f"{len(ch)} bets, {p100(ch):+.2f}" if ch else "none"))
    w("")

    w("## 4. The three prices together\n")
    yg, ng, sa, sb = threeway(games)
    TRIES["threeway"] += 2
    if sa:
        sa.sort(), sb.sort()
        w(f"Hourly looks with all three quotes: {len(sa)}. Three sell offers add up to: middle {sa[len(sa) // 2]:.0f}c, "
          f"lowest {sa[0]:.0f}c. Three best bids add up to: middle {sb[len(sb) // 2]:.0f}c, highest {sb[-1]:.0f}c.\n")
    w(f"Games where buying all three Yes (10 each, fees in) ever cost under the $10 back: {len(yg)}; "
      f"total profit {sum(x[1] for x in yg):+.2f}.")
    w(f"Games where buying all three No (10 each, fees in) ever cost under the $20 back: {len(ng)}; "
      f"total profit {sum(x[1] for x in ng):+.2f}.\n")
    for x in sorted(yg, key=lambda x: -x[1])[:5]:
        w(f"- Yes all three: {x[0]} profit ${x[1]:.2f} at {dt.datetime.fromtimestamp(x[2], dt.timezone.utc):%Y-%m-%d %H:%M} (offers add to {x[3]:.0f}c)")
    for x in sorted(ng, key=lambda x: -x[1])[:5]:
        w(f"- No all three: {x[0]} profit ${x[1]:.2f} at {dt.datetime.fromtimestamp(x[2], dt.timezone.utc):%Y-%m-%d %H:%M} (bids add to {x[3]:.0f}c)")
    w("")

    w("## 5. Waiting bids, 1c above the best bid 24 h before, no fee, filled when a later offer reaches it\n")
    w(HEAD)
    for role, lo, hi in (("fav", 40, 60), ("fav", 60, 80), ("fav", 80, 99), ("dog", 5, 20), ("dog", 20, 40), ("draw", 15, 40)):
        TRIES["waiting"] += 1
        ch = waiting(check, role, lo, hi)
        w(row(f"waiting bid on {role} {lo}-{hi}c", waiting(find, role, lo, hi), f"{len(ch)} bets, {p100(ch):+.2f}" if ch else "none"))
    w("")

    w("## 6. The exam on the best find (look and check games together)\n")
    tries = sum(TRIES.values())
    w("```")
    best = [k for k in held][:3] or rank[:1]
    for k in best:
        h, role, v, side, bd = k
        nm = f"Kalshi soccer {side} on {role} ({v}) {bd[0]}-{bd[1]}c {h}h before"
        bets = ok[k] + (cc.get(k) or [])
        r = exam.score(bets, nm, tries=tries, src="kteams.py report", status="dropped", log=log, quiet=True)
        w(f"{nm}: " + str({x: r.get(x) for x in ('bets', 'per100', 'verdict')}))
    w("```\n")
    w(f"Versions looked at: {tries} ({dict(TRIES)}).\n")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    a = sys.argv[1:] or ["report"]
    if a[0] == "report":
        report(log="nolog" not in a)
