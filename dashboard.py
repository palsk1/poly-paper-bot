"""Build the phone dashboard: site/index.html, one self-contained page (data inline, charts drawn as SVG in the browser).

Reads state/ and config.json only; never writes to state/ (the scoreboard is computed on a temp copy).
    python3 dashboard.py            # prices open bets live (GitHub Actions; the pages workflow runs this)
    python3 dashboard.py --offline  # no network: open bets valued at their entry price (for local tests)
Paper money only, like everything else here.
"""
import calendar
import collections
import datetime as dt
import json
import re
import time
import os
import shutil
import sys
import tempfile

import bot
import livelogs

OUT = os.path.join(bot.ROOT, "site")
# Jan, 3 Dec (picked "Hide it, private page for me"): the public page leaves out the real-money block and only links
# to Jan's private page (livepage.py, README of palsk1/poly-live-logs, opens only for him in the GitHub app). It hides
# itself only once the key LIVE_LOG_TOKEN is in the build, i.e. once that private page is being written, so Jan never
# loses sight of the bots during the move.
LIVE_ON_PUBLIC_PAGE = not os.environ.get("LIVE_LOG_TOKEN")
LIVE_PRIVATE_URL = "https://github.com/palsk1/poly-live-logs"
MAX_OPEN, MAX_CLOSED, MAX_POINTS = 40, 12, 80


def r2(x):
    return None if x is None else round(float(x), 2)


def scoreboard(tracks):
    """Run the bot's own write_summary on a throwaway copy of state/, so the numbers match summary.md exactly."""
    real = bot.STATE
    tmp = tempfile.mkdtemp(prefix="dash-")
    try:
        for f in os.listdir(real):
            if os.path.isfile(os.path.join(real, f)):
                shutil.copy(os.path.join(real, f), tmp)
        bot.STATE = tmp
        stats = bot.write_summary(tracks)
    finally:
        bot.STATE = real
        shutil.rmtree(tmp, ignore_errors=True)
    return stats


def curve(tr, pnl_now):
    """Cumulative realized profit after each finished trade, then today's total incl. open bets."""
    pts, run = [], 0.0
    for c in sorted(tr.get("closed", []), key=lambda c: c.get("closed_at") or ""):
        run += c.get("pnl", 0.0)
        if c.get("closed_at"):
            pts.append([c["closed_at"][:16], round(run, 2)])
    if len(pts) > MAX_POINTS:  # thin out, keep the last one
        step = len(pts) / MAX_POINTS
        pts = [pts[int(i * step)] for i in range(MAX_POINTS - 1)] + [pts[-1]]
    start = (tr.get("created") or "2026-11-03T00:00")[:16]
    return [[start, 0.0]] + pts + [[bot.iso()[:16], round(pnl_now, 2)]]


def open_bets(name, tr):
    """Open bets (largest moves first), the count, maker quotes that hold nothing yet, and Kalshi bids not yet
    filled (both shown apart)."""
    rows, waiting, orders = [], [], []
    for tok, p in tr.get("positions", {}).items():
        px = bot.mark(p, tok)
        cost = p["shares"] * p["entry"] + p.get("entry_fee", 0.0)
        rows.append({"t": p.get("title", "")[:90], "o": p.get("outcome"), "e": r2(p["entry"] * 100), "n": r2(px * 100),
                     "pnl": r2(p["shares"] * px - cost), "c": r2(cost), "end": str(p.get("end", ""))[:10],
                     "u": bot.market_link(p.get("slug", ""), p.get("event_slug", ""))})
    for a in tr.get("arbs", {}).values():
        rows.append({"t": a.get("title", "")[:90], "o": f"Kalshi {a.get('k_side')} + Poly {a.get('poly_outcome')}",
                     "e": r2((a.get("k_price", 0) + a.get("p_price", 0)) * 100), "n": None,
                     "pnl": r2(a.get("expected_profit")), "c": r2(a.get("cost")), "end": str(a.get("poly_end", ""))[:10],
                     "u": bot.market_link(a.get("poly_slug", "")), "locked": True})
    for s in tr.get("sets", {}).values():
        rows.append({"t": str(s.get("title", ""))[:90], "o": "every outcome", "e": None, "n": None,
                     "pnl": r2(s.get("expected_profit")), "c": r2(s.get("cost")), "end": str(s.get("end", ""))[:10],
                     "u": bot.market_link(s.get("slug", ""), s.get("event_slug", "")), "locked": True})
    for b in tr.get("books", {}).values():
        held = b.get("yes_cost", 0) + b.get("no_cost", 0)
        if held <= bot.EPS:  # only quoting: nothing bought, nothing at stake
            waiting.append({"t": b.get("title", "")[:90], "n": r2(b.get("mid", 0) * 100), "end": str(b.get("end", ""))[:10],
                            "bonus": r2(b.get("rewards", 0)), "u": bot.market_link(b.get("slug", ""), b.get("event_slug", ""))})
            continue
        hold = f"holding {b.get('yes', 0):.0f} YES, {b.get('no', 0):.0f} NO"
        rows.append({"t": b.get("title", "")[:90], "o": f"offering to buy and sell, {hold}, bonus ${b.get('rewards', 0):.2f} (estimate)",
                     "e": None, "n": r2(b.get("mid", 0) * 100),  # P&L = price move only, rewards shown apart
                     "pnl": r2(bot.maker_inv_value(b, b.get("mid", 0.5)) - held), "c": r2(held),
                     "end": str(b.get("end", ""))[:10], "u": bot.market_link(b.get("slug", ""), b.get("event_slug", ""))})
    for o in tr.get("orders", {}).values():
        if o.get("chance") is None:
            # kc_maker*: a resting Kalshi bid, not a bet yet. Shown apart (Jan, 11 Nov: "waiting order ... bought 96c ...
            # expected P&L +$0.00" read like a stuck bet). Whether anyone sold to it is only known from the trade tape
            # after the close; then it becomes a finished bet or "nobody sold".
            orders.append({"t": str(o.get("title", ""))[:90], "side": str(o.get("side", "")).upper(),
                           "e": r2(o.get("price", 0) * 100), "c": r2(o.get("cost")), "close": str(o.get("close", "")),
                           "u": f"https://kalshi.com/markets/{o.get('series', '').lower()}"})
            continue
        what = o.get("what") or f"bought {str(o.get('side', '')).upper()} on Kalshi, waiting for the release"   # econ_fav holds real buys; kalshi_patient sets its own text
        rows.append({"t": str(o.get("title", ""))[:90], "o": what,
                     "e": r2(o.get("price", 0) * 100), "n": None, "pnl": 0.0, "c": r2(o.get("cost")),
                     "end": str(o.get("close", ""))[:16], "u": f"https://kalshi.com/markets/{o.get('series', '').lower()}",
                     "locked": True})
    rows.sort(key=lambda r: -abs(r["pnl"] or 0))
    return rows[:MAX_OPEN], len(rows), waiting, orders


def recent_closed(tr):
    out = []
    for c in sorted(tr.get("closed", []), key=lambda c: c.get("closed_at") or "", reverse=True)[:MAX_CLOSED]:
        # Jan, 23 Nov: "I want to be able to see how much was put on each bet" (all paper strategies). Same money basis
        # as bot.trade_returns: the recorded cost, else shares x buy price + buy fee.
        basis = c.get("cost") or ((c.get("shares") or 0) * (c.get("entry") or 0) + (c.get("entry_fee") or 0.0))
        out.append({"t": str(c.get("title", ""))[:90], "o": c.get("outcome"), "e": r2(c["entry"] * 100) if c.get("entry") is not None else None,
                    "c": r2(basis) if basis and basis > 0 else None, "n": r2(c.get("shares")) if c.get("shares") else None,
                    "x": r2(c["exit"] * 100) if c.get("exit") is not None else None, "pnl": r2(c.get("pnl")), "at": (c.get("closed_at") or "")[:16],
                    "why": c.get("reason", "")})
    return out


TOPICS = [("weather", ("temperature", "weather", "rain", "snow", "hurricane")),
          ("crypto", ("bitcoin", "btc", "ethereum", " eth", "solana", "xrp", "crypto", "dogecoin", "up or down")),
          ("esports", ("dota", "lol:", "counter-strike", "cs2", "valorant", "league of legends", "(bo3)", "(bo5)")),
          ("sports", ("nba", "nfl", "nhl", "mlb", "ufc", "premier league", " vs. ", " vs ", "win on 20", "fc ", "draw?", "spread", "o/u")),
          ("talk ('will X say Y')", (" say ", "said", "mention", "tweet")),
          ("economy", ("fed ", "interest rate", "cpi", "inflation", "gdp", "jobs", "unemployment", "recession", "bps")),
          ("elections", ("election", "senate", "house seat", "governor", "mayor", "primary", "nominee", "popular vote")),
          ("world news", ("iran", "russia", "ukraine", "israel", "china", "ceasefire", "strike", "invade", "venezuela", "military")),
          ("politics", ("trump", "president", "out as", "secretary", "congress", "impeach", "pardon")),
          ("stocks & companies", ("market cap", "largest company", "ipo", "stock", "nvidia", "apple", "tesla"))]


def topic(title):
    s = f" {title} ".lower()
    for name, words in TOPICS:
        if any(w in s for w in words):
            return name
    return "other"


def wallet_style(tr):
    """Copy tracks: a plain one-liner built from the bets we copied (topics, price, Yes/No, how long, how it ended)."""
    items = list(tr.get("positions", {}).values()) + tr.get("closed", [])
    if not items:
        return None
    n = len(items)
    tc = collections.Counter(topic(x.get("title", "")) for x in items).most_common(3)
    tops = ", ".join(f"{k} ({v})" for k, v in tc)
    px = sorted(x["entry"] * 100 for x in items if x.get("entry"))
    lo, mid, hi = px[len(px) // 10], px[len(px) // 2], px[min(len(px) - 1, int(len(px) * .9))]
    no = sum(1 for x in items if str(x.get("outcome", "")).lower() == "no")
    yes = sum(1 for x in items if str(x.get("outcome", "")).lower() == "yes")
    side = (f"mostly No ({no} of {n})" if no >= .7 * n else f"mostly Yes ({yes} of {n})" if yes >= .7 * n
            else f"picks a team or name ({n - yes - no} of {n})" if n - yes - no >= .7 * n
            else f"Yes {yes}, No {no}, a team or name {n - yes - no}" if n - yes - no else f"Yes {yes}, No {no}")
    if mid >= 85:
        kind = "favorites (the likely side)"
    elif mid <= 20:
        kind = "long shots (cheap, unlikely sides)"
    else:
        kind = "close calls"
    out = [f"We copied {n} bets. Topics: {tops}.",
           (f"Typical price {mid:.0f}c (most between {lo:.0f}c and {hi:.0f}c): {kind}." if hi - lo <= 50
            else f"Prices all over the place, from {lo:.0f}c to {hi:.0f}c (middle {mid:.0f}c).") + f" Sides: {side}."]
    done = tr.get("closed", [])
    if done:
        sold = sum(1 for c in done if str(c.get("reason", "")).startswith("wallet"))
        hours = sorted((dt.datetime.fromisoformat(c["closed_at"].replace("Z", "+00:00")) - dt.datetime.fromisoformat(c["opened"].replace("Z", "+00:00"))).total_seconds() / 3600
                       for c in done if c.get("closed_at") and c.get("opened"))
        held = ""
        if hours:
            h = hours[len(hours) // 2]
            held = f" Usually over within {h:.0f} hours." if h < 48 else f" Usually held about {h / 24:.0f} days."
        out.append(f"{len(done)} finished: {sum(1 for c in done if c.get('pnl', 0) > 0)} won, {sum(1 for c in done if c.get('pnl', 0) <= 0)} lost; "
                   + (f"{sold} of them the wallet sold (or switched sides) before the end, so we sold too.{held}" if sold
                    else f"all held to the end.{held}"))
    return " ".join(out)


def first_end(tr):
    """Earliest end date among open bets (when the first one can finish)."""
    ends = [str(p.get("end", ""))[:10] for p in tr.get("positions", {}).values()]
    ends += [str(a.get("poly_end", ""))[:10] for a in tr.get("arbs", {}).values()]
    ends += [str(s.get("end", ""))[:10] for s in tr.get("sets", {}).values()]
    ends += [str(o.get("close", ""))[:10] for o in tr.get("orders", {}).values()]
    ends = sorted(e for e in ends if len(e) == 10 and e[:2] == "20")
    return ends[0] if ends else None


def late_copy(tr):
    """Copy tracks: what buying after the wallet did cost us, vs the wallet's own average price."""
    items = [x for x in list(tr.get("positions", {}).values()) + tr.get("closed", []) if x.get("their_avg")]
    if not items:
        return None
    extra = sum(x["shares"] * (x["entry"] - x["their_avg"]) for x in items)
    shares = sum(x["shares"] for x in items)
    return {"n": len(items), "usd": r2(extra), "c_per_share": r2(extra / shares * 100) if shares else None}


def real_size(tr):
    """Profit per $100 on finished trades, 5-share paper vs each real stake; how much of a $100 order fits."""
    fills = bot.rs_fills(tr)
    if not fills:
        return None
    done = [c for c in tr["closed"] if c.get("rs_pnl")]
    basis = sum(c.get("cost") or (c["shares"] * c["entry"] + c.get("entry_fee", 0)) for c in done)
    out = {"n": len(done), "paper": r2(sum(c["pnl"] for c in done) / basis * 100) if done and basis > bot.EPS else None}
    for sz in bot.rs_sizes():
        rr = [c["rs_pnl"][str(sz)] for c in done if str(sz) in c["rs_pnl"] and c["rs_pnl"][str(sz)][0] > bot.EPS]
        cost = sum(x[0] for x in rr)
        out[str(sz)] = r2(sum(x[1] for x in rr) / cost * 100) if cost > bot.EPS else None
    big = str(max(bot.rs_sizes()))
    fit = [f[big][1] for f in fills if big in f]
    out["fits"] = r2(sum(fit) / len(fit)) if fit else None
    out["big"] = int(big)
    return out


# ---------------------------------------------------------------- tests that run outside the paper bot
# The combo house (Jan's server) and the fast Kalshi bot (its own workflow) keep their own notes. Jan, 12 Nov:
# "Why doesn't this one have a graph? The dashboard doesn't feel standardized". So they are turned into rows of
# the same shape as a paper-bot strategy: same top line, verdict (bot.plain_verdict), worst case (bot.trust), graph
# and finished-bets list. Anything special to them goes in "extra" tiles and notes under the standard card.
COMBO_POT, COMBO_STAKE = 300.0, 5.0    # display only: the locked pass rule (PROTOCOL 5c) is per $100 and doesn't change
KFAST_POT = 100.0                      # like the kc_maker tracks: $100, about $10 an order


def pace(times):
    """Finished bets per day over the last 7 days (or since the first one, if newer). times: epoch seconds."""
    now = time.time()
    times = [t for t in times if t]
    if not times:
        return None
    start = max(now - 7 * 86400, min(times))
    days = max((now - start) / 86400, 1.0)
    return round(sum(1 for t in times if t >= start) / days, 1)


def closed_times(tr):
    out = []
    for c in tr.get("closed", []):
        try:
            out.append(calendar.timegm(time.strptime(str(c.get("closed_at") or "")[:16], "%Y-%m-%dT%H:%M")))
        except ValueError:
            pass
    return out


def per_day(pnl, start, stop=None):
    """Jan, 5 Dec: "give all cards daily average p/l". Total P&L (the card's top number, open bets at today's price)
    divided by the days the strategy has run: from its start (track created / first bet) to now, or to the day it
    stopped. Counted in whole and part days, at least 1 day so a brand-new track doesn't show a huge number.
    Returns {"v": dollars a day, "d": days} or None."""
    def sec(x):
        if x is None or isinstance(x, (int, float)):
            return x
        x = str(x)
        for n, f in ((16, "%Y-%m-%dT%H:%M"), (10, "%Y-%m-%d")):
            try:
                return calendar.timegm(time.strptime(x[:n], f))
            except ValueError:
                pass
        return None
    now = time.time()
    t0, t1 = sec(start), sec(stop) or now
    if t0 is None or pnl is None:
        return None
    t1 = min(t1, now)
    days = max((t1 - t0) / 86400, 1.0)
    return {"v": r2(pnl / days), "d": round(days, 1)}


def iso_s(sec):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(sec))


def ext_row(name, label, bets, pot, tied=0.0, waiting=0, extra=None, notes=None, recent=None, wins=None):
    """bets: [(seconds, cost, pnl)] of finished bets, oldest first."""
    closed = [{"pnl": p, "cost": c} for _, c, p in bets if c > 0]
    tr = bot.trust({"closed": closed}, size=None)
    pnl = sum(p for _, _, p in bets)
    risk = sum(c for _, c, _ in bets)
    day = time.strftime("%Y-%m-%d", time.gmtime())
    run, cv = 0.0, []
    for t, _, p in bets:
        run += p
        cv.append([time.strftime("%Y-%m-%dT%H:%M", time.gmtime(t)), r2(run)])
    cv = ([[cv[0][0], 0.0]] + cv if cv else [[bot.iso()[:16], 0.0]]) + [[bot.iso()[:16], r2(run)]]
    if wins is None:       # pass it when a won bet can still end a hair below $0 (a 99.8c buy plus the fee)
        wins = sum(1 for _, _, p in bets if p > 0)
    return {"name": name, "label": label, "lab": False, "control": False, "ext": True,
            "pnl": r2(pnl), "today": r2(sum(p for t, _, p in bets if time.strftime("%Y-%m-%d", time.gmtime(t)) == day)),
            "realized": r2(pnl), "open": waiting, "waiting": [], "orders": [], "closed": len(bets), "wins": wins,
            "losses": len(bets) - wins, "cash": r2(pot + pnl - tied), "deposited": r2(pot), "needed": None, "risked": r2(risk),
            "trust": tr, "paper": None, "pv": bot.plain_verdict(tr), "verdict": None, "curve": cv, "bets": [], "n_bets": waiting,
            "pace": pace([t for t, _, _ in bets]), "per_day": per_day(pnl, bets[0][0] if bets else None),
            "recent": recent or [], "late": None, "first_end": None, "wnote": None, "wstyle": None, "rs": None,
            "status": None, "mk": None, "extra": extra or [], "notes": notes or [],
            "legend": "Profit from finished bets, added up over time"}


def park_future(row, why):
    """Jan, 22 Nov: the combo house works on paper but needs far more money than he has ("too much money for now").
    Its cards stay on the page, but marked as a future idea, not something to fund now.
    Since 25 Nov the listener runs again on paper on its own box, so the cards say "PAPER ONLY" (Jan, 29 Nov: "combo
    house is up and running again on aws"), never "parked"."""
    row["future"] = why
    row["pv"] = ("future", "Running on paper since 25 Nov, no real money in it yet")
    row["notes"] = [why] + row["notes"]
    return row


def combo_list(listed, k, stake=None):
    """Finished parlays (for the 'latest bets' list) and waiting ones, from a combo scorecard's "bets" listing.
    k scales the server's $25 a parlay to the card's bet size. The time shown is when the parlay was sold."""
    stake = stake or COMBO_STAKE
    cents = lambda v: f"{round(v * 100)}c"
    recent, wait = [], []
    for b in listed or []:
        legs = " + ".join(f"{lg['title']}{' ' + lg['out'] if lg.get('out') else ''}" for lg in b.get("legs") or [])
        if b["end"] == "waiting":
            wait.append(legs)
        else:
            recent.append({"t": legs, "o": "A leg lost, we keep the buyer's money" if b["end"] == "kept" else f"Every leg won, we pay out ${stake:.0f}",
                           "e": None, "x": None, "pnl": r2(b["gain"] * k),
                           "why": f"buyer paid a pro {cents(b['price'])} per $1, we'd have asked {cents(b['q'])}, sold",
                           "at": iso_s(b["t"])[:16]})
    return recent, wait


def real_pot_card(rp):
    """Jan, 7 Dec: a combo card with a real pot at $1 a parlay (combos.qstate "realpot"). Returns bets, tied money,
    the finished / waiting lists and the extra tiles, or None when the scoreboard doesn't have it yet."""
    if not rp or rp.get("all") is None:
        return None
    st = rp.get("stake", 1.0)
    bets = [(t, c, p) for t, c, p in rp["all"]]
    recent, wait = combo_list(rp.get("bets"), st / 25.0, st)
    extra = [[f"{rp.get('taken', 0):,}", "parlays it could afford"], [f"{rp.get('skipped', 0):,}", f"skipped, no free ${st:.0f}"]]
    note = (f"A real ${rp['pot']:.0f} pot at ${st:.0f} a parlay. Each parlay's ${st:.0f} is stuck until its games end, "
            f"and when no ${st:.0f} is free the parlay is skipped, so free cash never goes below $0. "
            f"Lowest free cash so far: {bot.usd(rp.get('low_free') or 0)}. The finish time of a parlay is a guess "
            "(a few hours after its deciding game started). Per $100 at risk the profit is the same at any bet size.")
    return bets, st * (rp.get("open") or 0), recent, wait, extra, note


def combo_row(q):
    if not q or "all" not in q:
        return None
    k = COMBO_STAKE / 25.0      # the server's notes count $25 at risk a parlay; the card shows a pot Jan could really fund
    bets = [(t, c * k, (pay - c) * k) for t, c, pay in q["all"]]
    recent, wait = combo_list(q.get("bets"), k)
    last = iso_s(q["last_seen"]) if q.get("last_seen") else None
    tied = COMBO_STAKE * (q.get("waiting") or 0)
    pot = COMBO_POT
    extra = [[f"{q['heard']:,}", "price requests heard"], [f"{q['trades']:,}", "parlays really sold"],
             [f"{q['would_win']:,}", "we'd have been cheapest"]]
    first = (f"It starts with ${COMBO_POT:.0f} and risks ${COMBO_STAKE:.0f} on every parlay it would have sold, as if there were always money for the next one. "
             "So it can go below $0 in free cash: a real pot this size would have run out and skipped parlays, and the "
             "result would differ (the \"$100 pot\" card shows that). Per $100 at risk, the profit is the same at any bet size.")
    rc = real_pot_card(q.get("realpot"))
    if rc:
        bets, tied, recent, wait, more, first = rc
        pot = q["realpot"]["pot"]
        first += (" Counted from 17 Nov, the first full day the server wrote down. Every sale since 11 Nov is still scored "
                  "in the background for the pass rule below.")
        extra = extra + more
    notes = [first,
             q.get("pass_rule", "") + ".",
             "Fair counting since 3 Dec: a parlay is counted 12 hours after its last game started. Before, a win was counted "
             "the moment one game lost but a loss only when the last game ended, so the card read too high (about 65c per $100).",
             {"last_seen": last}]
    if not rc:
        notes.insert(-1, "Why the line jumps once a night: until 15 Nov the server's daily notebook filled up by about 03:00 Stockholm time, "
                         "so it only wrote down parlays sold between 01:00 and 03:00. Fixed on 15 Nov, live since 16 Nov.")
        if tied > COMBO_POT:
            notes.insert(1, f"Right now {q.get('waiting')} parlays are waiting, which needs ${tied:,.0f}. That is more than the ${COMBO_POT:.0f} pot, "
                            f"so a real pot this size would have had to skip some of them.")
    row = ext_row("combo_house", "Combo house (practice, on your AWS server): the server listens to people asking for parlay prices. "
                  "For each one it writes down the price we would have offered (the legs multiplied, plus 5%; 2-4 legs, no two from the same game). "
                  "When the parlay really sells and our price was lower than the pro's, we count it as our sale. No real money moves.",
                  bets, pot, tied=tied, waiting=(q["realpot"].get("open") if rc else q.get("waiting")) or 0,
                  extra=extra, notes=notes, recent=recent[:12])
    if rc and q["realpot"].get("cash") is not None:
        row["cash"] = r2(q["realpot"]["cash"])
    row["open_list"] = wait[:30]
    park_future(row, "Running on paper, no real money in it yet. Since 7 Dec (your pick) the card is a real $700 pot at $1 a parlay: "
                     "that takes almost every parlay it could have sold. Real money stays on hold until you decide.")
    return row


def combo_pot_row(q):
    """Jan, 17 Nov: "I wouldn't have started with more than 100 dollars". The same parlays as the main card, replayed
    with a real $100 pot: $5 a parlay, tied up until it settles, and a parlay is skipped when there's no free $5."""
    p = (q or {}).get("pot100")
    if not p:
        return None
    bets = [(t, c, pnl) for t, c, pnl in p.get("all") or []]
    tied = p.get("stake", 5.0) * (p.get("open") or 0)
    recent, wait = combo_list(p.get("bets"), p.get("stake", 5.0) / 25.0, p.get("stake", 5.0))
    row = ext_row("combo_pot100", "Combo house with a real $100 pot (practice, same server, same prices): the same parlays as the main "
                   "combo house card, but it starts with $100 and only sells a parlay when it has $5 free. Money in a parlay "
                   "is stuck until the games end, so on busy nights it has to skip parlays.",
                   bets, p.get("pot", 100.0), tied=tied, waiting=p.get("open") or 0,
                   extra=[[f"{p.get('taken', 0):,}", "parlays it could afford"], [f"{p.get('skipped', 0):,}", "skipped, no free $5"]],
                   notes=["This is what a real $100 start would have looked like. It counts from the first day, 11 Nov.",
                          f"The server doesn't note when a parlay finished, so we count its $5 as stuck until about {p.get('game_hours', 3):.0f} hours "
                          "after its game started (the first losing game, or the last game if all won). That's a guess, and real games can run longer.",
                          "Until 17 Nov the server only saw 01:00-03:20 each night, when about 150 parlays come in at once. A $100 pot fills up "
                          "after the first 20, so it skipped most of them. From 17 Nov sales come all day, so expect fewer skips."],
                  recent=recent[:12])
    row["open_list"] = wait[:30]
    park_future(row, "The same combo house as the main card: running on paper, no real money in it yet. "
                     "It stopped on 22 Nov and listens again on paper since 25 Nov, on its own server.")
    return row


def combo_pre_row(q):
    """Jan, 16 Nov: the same combo house, counting only parlays sold before any of their games had started, and only
    from 16 Nov 09:30 UTC on (the split was found by looking at the first 842, so those don't count)."""
    p = (q or {}).get("pre")
    if not p:
        return None
    k = COMBO_STAKE / 25.0
    bets = [(t, c * k, (pay - c) * k) for t, c, pay in p.get("all") or []]
    tied = COMBO_STAKE * (p.get("waiting") or 0)
    recent, wait = combo_list(p.get("bets"), k)
    row = ext_row("combo_prekick", "Combo house, before kick-off only (practice, same server, same prices): counts only the parlays "
                   "the combo house would have sold before any of their games had started. Counting from 16 Nov.",
                   bets, COMBO_POT, tied=tied, waiting=p.get("waiting") or 0,
                   extra=[[f"{p.get('would_win', 0):,}", "we'd have been cheapest"]],
                   notes=["Why: on the first 842 parlays, the ones sold before kick-off made about $9.60 per $100 and the ones sold "
                          "during a game lost about $2.70. We found that by looking back, so it could be luck. Only parlays from 16 Nov on count here.",
                          "$300 pot and $5 a parlay, counted as if money never ran out (the main card is a real $700 pot at $1 a parlay since 7 Dec)."],
                  recent=recent[:12])
    row["open_list"] = wait[:30]
    park_future(row, "The same combo house as the main card: running on paper, no real money in it yet. "
                     "It stopped on 22 Nov and listens again on paper since 25 Nov, on its own server.")
    return row


def combo_pulled_row(q):
    """Main combo house rule, but without the sales a house watching its legs would have pulled in time (Jan: "Go",
    7 Dec; backtest/combolosses.md "Pull test"). Same finished sales as the main card, only those sold from 3 Dec on
    (when the server began saving each game's price path)."""
    p = (q or {}).get("pulled")
    if not p or not p.get("settled"):
        return None
    k = COMBO_STAKE / 25.0
    bets = [(t, c * k, (pay - c) * k) for t, c, pay in p.get("all") or []]
    per = lambda pnl, risk: f"{bot.usd(100 * pnl / risk)} per $100" if risk else "-"
    notes = [f"Same {p['settled']:,} finished sales as the main card since 3 Dec. As it really ran: {bot.usd(p['pnl_all'] * k)} "
             f"({per(p['pnl_all'], p.get('at_risk_all'))}). Pulling our price when the games reached it, at least "
             f"{p.get('gap_ms', 1500) / 1000:.1f} seconds before the buyer said yes, would have skipped {p['pulled']:,} of them "
             f"and made {bot.usd(p['pnl_kept'] * k)} ({per(p['pnl_kept'], p.get('at_risk_kept'))}).",
             "A score only: nothing is pulled for real. A real house would need the game prices every second (the server reads "
             "them every 3 seconds or so) and a cancel that works before the buyer says yes.",
             "$300 pot and $5 a parlay, counted as if money never ran out (the main card is a real $700 pot at $1 a parlay since 7 Dec)."]
    row = ext_row("combo_pulled", "Combo house, pulling stale prices (practice, same server, same prices): the main card's sales, "
                  "minus the ones where the games had moved against us before the buyer said yes. Counting from 3 Dec.",
                  bets, COMBO_POT, notes=notes)
    park_future(row, "The same combo house as the main card: running on paper, no real money in it yet.")
    return row


def combo_legs_row(q):
    """Jan, 3 Dec ("Both: fair count + new paper card"): the same combo house without 2-leg parlays, which were half
    of all its losses (backtest/combolosses.md). 3 to 6 legs, same price, only parlays sold from 3 Dec on."""
    p = (q or {}).get("legs36")
    if not p:
        return None
    k = COMBO_STAKE / 25.0
    bets = [(t, c * k, (pay - c) * k) for t, c, pay in p.get("all") or []]
    tied = COMBO_STAKE * (p.get("waiting") or 0)
    recent, wait = combo_list(p.get("bets"), k)
    ns = p.get("nostale") or {}
    extra = [[f"{p.get('would_win', 0):,}", "we'd have been cheapest"]]
    last = "$300 pot and $5 a parlay, counted as if money never ran out."
    rc = real_pot_card(p.get("realpot"))
    pot, waiting = COMBO_POT, p.get("waiting") or 0
    if rc:
        bets, tied, recent, wait, more, last = rc
        pot, waiting = p["realpot"]["pot"], p["realpot"].get("open") or 0
        extra = extra + more
        k = p["realpot"].get("stake", 1.0) / 25.0
    notes = ["Why: in the first 14,378 parlays, the 2-game ones lost about $3.80 per $100 and were half of all losses. "
             "3 and 4 games made about $2.90 per $100. We found that by looking back, so only parlays from 3 Dec on count here.",
             "A parlay is counted 12 hours after its last game started, so wins and losses are counted at the same speed.",
             last]
    if ns.get("settled"):
        notes.insert(1, f"Without the {ns.get('stale', 0)} sales where a game had moved against us before the buyer said yes, "
                        f"the result would be {bot.usd(ns.get('pnl', 0) * k)}. "
                        "Pulling those prices in time was replayed on 3-6 Dec: for 3 to 6 games it barely helps "
                        "(+$1.69 to +$1.80 per $100); it helps 2-game parlays a lot (backtest/combolosses.md, 7 Dec).")
    row = ext_row("combo_legs36", "Combo house, 3 to 6 games only (practice, same server, same prices): the same pretend parlay house, "
                  "but it skips parlays with only 2 games. Counting from 3 Dec.",
                  bets, pot, tied=tied, waiting=waiting, extra=extra, notes=notes, recent=recent[:12])
    if rc and p["realpot"].get("cash") is not None:
        row["cash"] = r2(p["realpot"]["cash"])
    row["open_list"] = wait[:30]
    park_future(row, "The same combo house as the main card: running on paper, no real money in it yet.")
    return row


def kfast_rows():
    try:
        import kfastlive as kf
        ws = [w for w in kf.rows() if w.get("result") in ("yes", "no")]
    except Exception as e:
        print(f"dashboard: fast Kalshi notes not read ({e})")
        return []
    out = []
    for k, v in kf.VARIANTS.items():
        if not v.get("main"):
            continue
        bets, recent, chances, won = [], [], 0, 0
        for w in sorted(ws, key=lambda w: w["close"]):
            b = (w.get("bets") or {}).get(k)
            if not b or "won" not in b:
                continue
            chances += 1
            f = b.get("10") or {}
            if not f.get("filled"):
                continue
            cost = f["filled"] * f["avg"] + f.get("fee", 0.0)
            bets.append((w["close"], cost, f["pnl"]))
            won += 1 if b["won"] else 0
            recent.append({"t": w["tk"], "o": b["side"].upper(), "e": r2(f["avg"] * 100), "x": 100.0 if b["won"] else 0.0, "pnl": r2(f["pnl"]),
                           "c": r2(cost), "n": r2(f["filled"]),
                           "why": "paid out at the end of the 15 minutes", "at": iso_s(w["close"])[:16]})
        wait = "waits with a buy offer" if v["kind"] == "bid" else "buys at the asking price"
        out.append(ext_row("kfast_" + k, f"Fast Kalshi bot (its own nonstop job, practice only): Kalshi 15-minute crypto, {v['L']} seconds before "
                           f"the end. It {wait} for the side Binance says is safely ahead, 10 contracts a time (about $10). "
                           f"Test: {kf.LABEL[k]}. Fixed on 10 Nov, not to be changed.",
                           bets, KFAST_POT, extra=[[f"{chances:,}", "chances seen"], [f"{len(bets):,}", "times it really got to buy"]],
                           notes=["One bet makes a few cents and one loss costs about $10, so it needs hundreds of bets without a loss before the number means anything."],
                           recent=recent[::-1][:12], wins=won))
    return out


# ---------------------------------------------------------------- Kraken paper cards (Jan, 6 Dec: "Go")
KRAKEN_CARDS = {
    "kraken_strongweak": "Kraken price bets (practice, fake money, no account): once a week, on Monday, it bets up on the 5 small coins "
                         "that rose most in the last 30 days and down on the 5 that fell most, $20 each from a $200 pot, and holds "
                         "them for the week.",
    "kraken_crashday": "Kraken price bets (practice, fake money, no account): when a coin has a crash day (it falls 3 times more than "
                       "its usual day), it bets $40 that the coin goes up, and holds for 3 days. At most 5 bets at once, $200 pot.",
    "kraken_newlist": "Kraken price bets (practice, fake money, no account): when Kraken lists a brand-new coin and people really "
                      "trade it, it bets $40 that the coin goes down, from the coin's third day, and holds for 14 days. At most 5 "
                      "bets at once, $200 pot. Expect only a handful of bets a year.",
}


def kraken_rows():
    """The three Kraken paper cards (state/kraken_paper.json, written once a day by `outside/krakenbot.py paper`).
    Jan, 6 Dec: one card per rule with a $200 pot, shown with no loan and with 2, 5 and 10 times the bets."""
    try:
        with open(os.path.join(bot.ROOT, "state", "kraken_paper.json")) as fh:
            kp = json.load(fh)
    except (OSError, ValueError):
        return []
    out = []
    coin = lambda s: s[3:-3] if s.startswith("PF_") else s
    for name, label in KRAKEN_CARDS.items():
        c = (kp.get("cards") or {}).get(name)
        if not c:
            continue
        bets = [(b["t1"], abs(b["w"]), b["pnl"]) for b in sorted(c["closed"], key=lambda b: b["t1"])]
        recent = [{"t": coin(b["sym"]), "o": "UP" if b["w"] > 0 else "DOWN", "e": None, "x": None, "pnl": r2(b["pnl"]),
                   "c": r2(abs(b["w"])), "n": None,
                   "why": f"in at ${b['p_in']:g} on {iso_s(b['t0'])[:10]}, out at ${b['p_out']:g}", "at": iso_s(b["t1"])[:16]}
                  for b in sorted(c["closed"], key=lambda b: -b["t1"])[:12]]
        open_pnl = sum(b["pnl"] for b in c["open"])
        extra = [[f"${open_pnl:+.2f}", "open bets right now"]]
        notes = []
        for L, v in sorted(c["loans"].items(), key=lambda kv: int(kv[0])):
            if L == "1":
                extra.append([f"${v['now']:.0f}", f"the $200 pot today, no loan (lowest ${v['low']:.0f})"])
            elif v.get("out"):
                extra.append(["wiped out", f"with a {L} times loan, on {iso_s(v['out'])[:10]}"])
            else:
                extra.append([f"${v['now']:.0f}", f"with a {L} times loan (lowest ${v['low']:.0f})"])
        if c["open"]:
            notes.append("Open now: " + ", ".join(f"{coin(b['sym'])} {'up' if b['w'] > 0 else 'down'} ${abs(b['w']):.0f}"
                                                   for b in sorted(c["open"], key=lambda b: b["sym"])) + ".")
        notes.append("The loan columns are the same bets made 2, 5 or 10 times bigger with borrowed money. Wins and losses grow the "
                     "same way, and when the pot falls to 5c per $1 of open bets Kraken closes everything: \"wiped out\". "
                     "History test: ahead, but could be luck. Prices are the first trade after 01:00 UTC, minus a cost of 11c to 17c "
                     "per $100 each way.")
        out.append(ext_row(name, label, bets, kp.get("pot", 200.0), tied=sum(abs(b["w"]) for b in c["open"]), waiting=len(c["open"]),
                           extra=extra, notes=notes, recent=recent))
    return out


# ---------------------------------------------------------------- Bitcoin 5-minute seller (Jan, 9 Dec: "Yes to bitcoin")
BTC5_POT = 100.0
NOTE_AVG = "History, paper fills: ahead on all 11 check days (28 Nov-8 Dec, +$1,621), then +$1,034 on 9-23 Dec, but the last four of those days lost $213 together."


def btc5_rows():
    """Paper card btc5_seller (state/btc5_seller.json, written once a day by `btc5seller.py paper` from the speed box's
    own recordings) and its twin btc5_avg (Jan, 25 Dec: "Both"; same rule, fair price on the 60-second average).
    One bet = one 5-minute window that traded. Listen only, nothing is sent to Polymarket."""
    return _btc5_row("btc5_seller") + _btc5_row("btc5_avg")


def _btc5_row(card):
    try:
        import btc5seller as b5
        st = b5.load(card)
    except Exception as e:
        print(f"dashboard: Bitcoin seller card not read ({e})")
        return []
    if not st.get("days"):
        return []
    t = b5.totals(st)
    real = b5.bets(st)
    # Each round counts as a $20 bet: the most the small-bank rule can have out in one round. A round's own money out
    # swings from 5c to $20 (a 5c round is a 95c offer someone took), and scoring rounds on that made the cheap ones
    # drown out the dollars. Dollars stay exact; "per $100" means per $100 set aside for the rounds.
    bets = [(e, b5.ROUND_BANK, p) for e, c, p in real]
    recent = [{"t": f"Bitcoin 5 minutes, {iso_s(e - 300)[11:16]} UTC", "o": "both sides", "e": None, "x": None, "pnl": r2(p),
               "c": r2(c), "n": None, "why": "held to the end of the 5 minutes", "at": iso_s(e)[:16]}
              for e, c, p in sorted(real, key=lambda x: -x[0])[:12]]
    extra = [[f"{t['windows']:,}", "5-minute rounds watched"], [f"{t['active']:,}", "rounds where someone bought from it"],
             [f"${t['max_out']:.2f}", "most money out in one round"],
             [f"${t['slow_pnl']:+.2f}", "the same rule if it reacted in a quarter second instead of a tenth"],
             [f"${t['reward']:.2f}", "Polymarket's seller reward, NOT counted (small sellers may get none)"]]
    notes = ["Scored from the speed box's own recordings, one day at a time after the day is over, so it is a day behind. "
             "It can't know if someone else's offer stood in front of ours, so treat it as a best case until a real test.",
             f"Each 5-minute round counts as a ${b5.ROUND_BANK:.0f} bet, the most it can have out in one round. "
             f"Money really out so far: ${t['cost']:,.2f} in all, ${t['per100']:+.2f} per $100 of that.",
             "The 8 Dec history check said \"Looks real\", but 3 of 11 days made almost all the money."
             if card == "btc5_seller" else NOTE_AVG]
    if card == "btc5_avg":
        return [ext_row(card, "Bitcoin 5-minute seller, 60-second average (practice, listens only, no account): the same rule as "
                        "btc5_seller, but its fair price knows that these bets end on Bitcoin's average price over the last "
                        "60 seconds, not on one last price. Fixed rule, not to be changed.",
                        bets, BTC5_POT, extra=extra, notes=notes, recent=recent)]
    return [ext_row("btc5_seller", "Bitcoin 5-minute seller (practice, listens only, no account): on Polymarket's Bitcoin "
                    "5-minute bets it waits as the seller on both sides, 5 shares at a time, but only at prices at least 4c "
                    "better than Bitcoin's own price says is fair, and holds to the end. Fixed rule, not to be changed.",
                    bets, BTC5_POT, extra=extra, notes=notes, recent=recent)]


# ---------------------------------------------------------------- pre-game sports bid (Jan, 14 Dec: "Go")
def sportbid_rows():
    """Paper card sport_bid (state/sport_bid.json, written once a day by `sportbid.py paper` from both sites' public
    price history). One bet = one game (its bids win and lose together). Listen only, nothing is sent anywhere."""
    try:
        import sportbid as sb
        st = sb.load()
    except Exception as e:
        print(f"dashboard: sports bid card not read ({e})")
        return []
    if not st.get("games"):
        return []
    t = sb.totals(st)
    real = sb.bets(st)
    recent = []
    for g in sorted(st["games"].values(), key=lambda g: -g["start"]):
        for b in g["bets"]:
            if len(recent) >= 12:
                break
            name = g["team"] if b["side"] == "yes" else f"against {g['team']}"
            recent.append({"t": f"{g['lg'].upper()}: {name}", "o": "", "e": None, "x": None, "pnl": r2(b["pnl"]), "c": r2(b["cost"]),
                           "n": None, "why": f"bid {b['px']}c, {b['below']:.0f} of our {b['ours']:.0f} shares traded under it, held to the end",
                           "at": iso_s(b["t"])[:16]})
    extra = [[f"{t['games']:,}", "games watched on both sites"], [f"{t['bids']:,}", "bids that someone traded through"],
             [f"{t['full']:,}", "of those, enough shares traded to fill our whole $10"],
             [f"${t['pnl_best']:+.2f}", f"best case, if every bid had been filled whole (${t['per100_best']:+.2f} per $100)"]]
    notes = ["Scored the day after, from both sites' public price history. A bid only counts for the part that real "
             "sellers traded under our price in that minute, so this is fairer than the history test, but it still "
             "can't know if other bids stood in front of ours.",
             "History 4 Oct-13 Dec: +$8.70 per $100 on 676 games, \"Ahead, but could be luck\". First real look about 4 Jan."]
    return [ext_row("sport_bid", "Pre-game sports bid (practice, listens only, no account): before NBA, NHL, NFL, college "
                    "and tennis games, it waits on Polymarket with a buy offer 1c under Kalshi's price, on either team, "
                    "$10 a bid, held to the end. Fixed rule, not to be changed.",
                    real, sb.POT, extra=extra, notes=notes, recent=recent)]


# ---------------------------------------------------------------- copy one good wallet fast (Jan, 24 Dec: "Go")
def copy_rows():
    """Paper card copy_fast (state/copy_fast.json, written once a day by `copyscore.py paper` from what the listener
    on the combo box wrote down). One bet = one game (its copies win and lose together). Listen only."""
    try:
        import copyscore as cs
        st = cs.load()
    except Exception as e:
        print(f"dashboard: copy test card not read ({e})")
        return []
    if not st.get("days"):
        return []
    t = cs.totals(st)
    done = sorted((s for s in st["sigs"].values() if s.get("pay") is not None and s.get("rule")), key=lambda s: -s["r"])
    recent = [{"t": s.get("q") or s["slug"], "o": "", "e": s["rule"][0], "x": None, "pnl": r2(cs.money(s, "rule")[1]),
               "c": r2(cs.money(s, "rule")[0]), "n": s["rule"][1], "why": f"the wallet paid {100 * s['p']:.1f}c, held to the end",
               "at": iso_s(s["r"] / 1000)[:16]} for s in done[:12]]
    sec = lambda ms: "not known yet" if ms is None else f"{ms / 1000:.1f} s"
    extra = [[f"{t['sigs']:,}", "bets of the wallet we heard"], [f"{t['nothing_left']:,}", "of those, nothing left within 1c of its price"],
             [sec(t["match_ms"]), "usual time from its bet until we heard of it"],
             ["-" if t["above_c"] is None else f"{t['above_c']:+.1f}c", "cheapest offer left against its own price, usually"],
             [f"${t['any']['per100']:+.2f}", f"per $100 if we paid any price ({t['any']['games']} games)"],
             [f"${t['slow']['per100']:+.2f}", f"per $100 if we were one second slower ({t['slow']['games']} games)"],
             [f"${t['own_per100']:+.2f}", "per $100 the wallet itself made on the same bets, before fees"]]
    notes = ["Scored once a day from what our box really saw on offer when our order would have landed. Our order is not "
             "really there, so another fast buyer could still have taken it first: treat it as a best case.",
             "History (guessed from the trade list): +$2.70 per $100 when 2 seconds late, about $1 with 1c worse prices. "
             "Could be luck. First real look about two weeks after the start."]
    return [ext_row("copy_fast", "Copy one good soccer bettor fast (practice, listens only, no account): when the Polymarket "
                    "wallet ZaiZoiBele buys $100 or more, buy $10 of the same side at the offers left a moment later, at most "
                    "1c above its price, held to the end. Fixed rule, not to be changed.",
                    cs.bets(st), cs.POT, tied=t["tied"], waiting=t["waiting"], extra=extra, notes=notes, recent=recent)]


# ---------------------------------------------------------------- the two REAL-MONEY bots (live/, Jan's server)
LIVE_BOTS = [
    {"bot": "kalshi", "label": "Kalshi: crypto 15-minute bids", "twin": "kc_maker_safe_usd",
     "say": "Waits with a small buy offer on the side that's almost sure to win in Kalshi's 15-minute crypto bets, "
            "in the last few minutes. Wins a few cents a time; one loss costs the whole bet."},
    {"bot": "poly", "label": "Polymarket: soccer draws", "twin": "soccer_draw",
     "say": "Buys \"the game ends in a draw\" a day before kick-off when it looks cheap. Loses most bets, "
            "but each win pays 3-6 times the cost. Bets on every second signal of the paper twin."},
    {"bot": "pspeed", "label": "Polymarket: Bitcoin 5-minute speed bot", "twin": None,
     "say": "When Bitcoin jumps on Binance, buys the side it jumped toward in Polymarket's 5-minute Bitcoin bets "
            "before the old prices are gone. Small bets ($2-5). Started in practice mode (buys nothing) on 25 Nov."},
    # 11 Dec, Jan: "start fx metals with live money" (bot code in the private repo poly-live-logs, live/kalshi_fx.py)
    {"bot": "kfx", "label": "Kalshi: currencies, gold and silver 15-minute bids", "twin": "kc_maker_fxmetal_core",
     "say": "The same waiting bid as the crypto bot, on Kalshi's 15-minute currency, gold and silver bets, measured on "
            "Kalshi's own price. No copper, platinum or palladium and no bids in the last minute and a half. $5 bids to start "
            "(the phone word \"bet fx 4\" changes it)."},
]


def live_files(bot):
    """(state dict, log rows) for one real bot, from the release live-data (private log repo since 3 Dec, else the old
    public one; the bots upload every 15 min), or from
    the folder in LIVE_LOCAL (tests). Returns (None, []) when nothing is there yet."""
    local = os.environ.get("LIVE_LOCAL")

    def read(name):
        if local:
            p = os.path.join(local, name)
            return open(p, "rb").read() if os.path.exists(p) else None
        # Jan, 1 Dec: "why is it only showing today's finished bets". GitHub answered one build with a 504 for
        # November's log, and the card was built from December alone (152 bets instead of 1,444). A file that is
        # not there (404) is fine; any other miss is tried 3 times, and then the build stops, so the page from
        # 5 minutes ago stays up instead of a page with a month missing.
        err = None
        for wait in (0, 3, 8):
            time.sleep(wait)
            try:
                # private log repo first (Jan, 3 Dec), then the old public release (livelogs.py)
                raw = livelogs.fetch(name)
                if raw is None:
                    print(f"dashboard: live file {name} not there (404)")
                return raw
            except Exception as e:
                err = e
            print(f"dashboard: live file {name} not read ({err}), trying again")
        raise SystemExit(f"dashboard: live file {name} could not be read ({err}); keeping the old page")
    raw = read(f"{bot}-state.json")
    state = json.loads(raw) if raw else None
    rows = []
    # this month's log and the two before (a new month starts a new file). Count months, not days: stepping back
    # 28 days landed in the same month on the 29th-31st, so that month's log was read twice and every real bet counted
    # double (Jan, 29 Nov: "finished bets was around 1000 before 12 am", then 1962).
    t = time.gmtime()
    for back in range(2, -1, -1):
        y, m = t.tm_year, t.tm_mon - back
        if m < 1:
            y, m = y - 1, m + 12
        raw = read(f"{bot}-{y}{m:02d}.jsonl")
        if raw:
            rows += [json.loads(x) for x in raw.decode().splitlines() if x.strip()]
    rows.sort(key=lambda r: r.get("t") or "")
    return state, rows


def mask(x):
    """Never show a wallet address on the public page (Jan, 22 Nov): only its last 4 characters."""
    s = str(x or "")
    return "..." + s[-4:] if len(s) > 8 else s


def kickoff_of(o):
    """When a real bet's game starts (UTC iso). Bets placed from 23 Nov keep the exact kickoff; older ones only have
    the signal text "kickoff in 24h" (whole hours), so placed + those hours is about right (within ~30 min)."""
    if o.get("kickoff"):
        return str(o["kickoff"])[:16]
    m = re.search(r"kickoff in (\d+)h", str(o.get("signal") or ""))
    t0 = bot.parse_iso(o.get("placed")) if o.get("placed") else None
    if m and t0:
        k = t0 + dt.timedelta(hours=int(m.group(1)))
        k = dt.datetime.fromtimestamp(round(k.timestamp() / 900) * 900, dt.timezone.utc)   # games start on the quarter hour
        return bot.iso(k)[:16]
    return None


def live_open(opn):
    """Jan, 23 Nov: "see when these approx resolve ... and how much was bet on each". One line per open real bet:
    title, stake, shares and price, kickoff (soccer) or close time (Kalshi). Soonest first."""
    out = []
    for k, o in opn.items():
        kick = kickoff_of(o)
        out.append({"t": o.get("title") or o.get("ticker") or k, "cost": r2(float(o.get("cost") or 0)),
                    "n": r2(float(o.get("shares") or 0)) or None, "p": r2(float(o.get("ask") or o.get("price") or 0) * 100) or None,
                    "kick": kick, "guess": bool(kick) and not o.get("kickoff"), "close": None if kick else (str(o.get("close") or "")[:16] or None)})
    out.sort(key=lambda x: x["kick"] or x["close"] or "9999")
    return out[:60]


def live_daily(real):
    """Jan, 11 Dec: "a daily one that summarizes them both". Finished real bets per UTC day (the same day as the
    "Today" line): {day: {"pnl", "n", "won", "lost", "put_in"}}. Display only."""
    out = {}
    for r in real:
        d = str(r.get("t") or "")[:10]
        if not d:
            continue
        x = out.setdefault(d, {"pnl": 0.0, "n": 0, "won": 0, "lost": 0, "put_in": 0.0})
        p = float(r.get("pnl") or 0)
        x["pnl"] += p
        x["n"] += 1
        x["won" if p >= 0 else "lost"] += 1
        x["put_in"] += float(r.get("fill_cost") if r.get("fill_cost") is not None else r.get("cost") or 0) + float(r.get("fees") or 0)
    return {d: {**x, "pnl": r2(x["pnl"]), "put_in": r2(x["put_in"])} for d, x in out.items()}


def acct_days(rows):
    """{day: [time, whole-account dollars]} from a real bot's notebook: the last balance reading of each UTC day,
    preferring readings with none of its bids out (Kalshi takes the cash when a bid fills, so mid-round readings are
    low). Display only."""
    out, clean = {}, {}
    for r in rows:
        if r.get("balance") is None or not r.get("t"):
            continue
        t = str(r["t"])[:16]
        v = [t, r2(float(r["balance"]))]
        out[t[:10]] = v
        if not float(r.get("in_bids") or 0):
            clean[t[:10]] = v
    return {**out, **clean}


def live_rows(tracks):
    """Jan, 22 Nov: "will the dashboard show the live bots ... it's important they pertain all vital information,
    %earned, amount it's betting". One block per real bot: mode, money, P&L, per $1, open bets, today, last bets, and
    its paper twin over the same time. Read-only; the bots' own files are the truth."""
    out = []
    for b in LIVE_BOTS:
        state, rows = live_files(b["bot"])
        if not state and not rows:
            continue
        state = state or {}
        starts = [r for r in rows if r.get("k") == "start"]
        last_start = starts[-1] if starts else {}
        live = bool(last_start.get("live"))
        first_live = next((r["t"] for r in starts if r.get("live")), None)
        stop = None
        for r in rows:
            if r.get("k") in ("phone_stop", "cap_total_loss"):
                stop = r
            elif r.get("k") in ("phone_start", "start") and stop and stop.get("k") == "phone_stop":
                stop = None
        # Jan, 27 Nov: "is the bot locked or not? it doesnt show on card". The bots log "paused" / "running" whenever
        # their pause reason changes (day loss cap, STOP file, switch.json); the newest one says whether it bets now.
        pr = [r for r in rows if r.get("k") in ("paused", "running")]
        paused = ({"why": pr[-1].get("why") or "paused", "at": pr[-1].get("t")}
                  if pr and pr[-1].get("k") == "paused" else None)
        settled = [r for r in rows if r.get("k") == "settled" and r.get("live") == live]
        real = [r for r in settled if (r.get("filled", 1) or 0) > 0]
        unfilled = len(settled) - len(real)
        cost = lambda r: float(r.get("fill_cost") if r.get("fill_cost") is not None else r.get("cost") or 0)
        put_in = sum(cost(r) + float(r.get("fees") or 0) for r in real)
        pnl = sum(float(r.get("pnl") or 0) for r in real)
        won = sum(1 for r in real if float(r.get("pnl") or 0) >= 0)
        day = time.strftime("%Y-%m-%d", time.gmtime())
        today = sum(float(r.get("pnl") or 0) for r in real if str(r.get("t", "")).startswith(day))
        today_n = sum(1 for r in real if str(r.get("t", "")).startswith(day))   # Jan, 23 Nov: bets made today
        opn = state.get("open") or {}
        logins = [r for r in rows if r.get("k") == "login"]
        bet = last_start.get("usd_per_order") or last_start.get("max_bet")
        if float(last_start.get("bid_share") or 0) > 0:     # Jan, 1 Dec: the Kalshi bid is a tenth of the account,
            sized = [r for r in rows if r.get("bid_usd")]   # so show the size of the newest bid, not the fixed $4
            bet = sized[-1]["bid_usd"] if sized else bet
        since = (first_live if live else (starts[0]["t"] if starts else state.get("started"))) or state.get("started")
        # the paper twin over the same stretch (bets opened since the real bot started in this mode)
        tw = [c for c in (tracks.get(b["twin"]) or {}).get("closed", []) if str(c.get("opened") or "") >= str(since or "")]
        tw_cost = sum(float(c.get("cost") or (c.get("entry", 0) * c.get("shares", 0) + c.get("entry_fee", 0))) for c in tw)
        tw_pnl = sum(float(c.get("pnl") or 0) for c in tw)
        last = rows[-1]["t"] if rows else None
        # Jan, 22 Nov: "why can't I see my Kalshi balance". The bots note the real account balance (`balance`, or `cash`
        # on the Polymarket login line); newest = balance now, first one since this mode started = started with.
        bal_rows = [r for r in rows if r.get("t") and (r.get("balance") is not None or (r.get("k") == "login" and r.get("cash") is not None))]
        if b["bot"] in ("kalshi", "kfx") and any("in_bids" in r for r in bal_rows):
            # Jan, 25 Nov: the card said $41.96 while Kalshi said $30.01. Kalshi's balance does NOT hold back money for
            # waiting bids; it only drops by the cost of bids that already filled and haven't paid out yet. Adding all
            # waiting bids back (PR #208) counted the unfilled ones twice. So use only readings taken with no bids out,
            # which are exactly the account's cash.
            bal_rows = [r for r in bal_rows if "in_bids" not in r or not float(r.get("in_bids") or 0)]
        bal = [(r["t"], float(r.get("balance") if r.get("balance") is not None else r.get("cash"))) for r in bal_rows]
        if b["bot"] in ("kalshi", "kfx") and bal and not any("in_bids" in r for r in rows[-20:]):
            # Older notes don't carry `in_bids`: a reading taken mid-round can be low by the bids that filled, so use the
            # highest of the last 4 readings (about 40 minutes; a 15-minute round always ends inside that).
            bal = bal[:-1] + [(bal[-1][0], max(v for _, v in bal[-4:]))]   # notes come every 10 minutes
        bal_since = [x for x in bal if str(x[0]) >= str(since or "")]
        # Jan, 11 Dec: "cryptobot has 55 not 95 at its disposal no?" Kalshi's balance is the whole account; each bot
        # can only bid from its own part (crypto bot: part 2; FX bot: part 0 for currencies, part 2 for gold and silver).
        last_b = bal_rows[-1] if bal_rows else {}
        bal_parts = None
        if b["bot"] == "kalshi" and last_b.get("balance_crypto") is not None:
            bal_parts = f"${float(last_b['balance_crypto']):,.2f} in its own part of the account (Crypto, part 2)"
        elif b["bot"] == "kfx" and last_b.get("balance_part0") is not None:
            bal_parts = (f"${float(last_b['balance_part0']):,.2f} in part 0 (currencies) and "
                         f"${float(last_b.get('balance_part2') or 0):,.2f} in part 2 (gold, silver; shared with the crypto bot)")
        recent = []
        for r in real[::-1][:10]:
            # Jan, 29 Nov: "I cant see what the live bot paid in last bets just how much. In paper I can see that".
            # Same "(N shares at Xc)" as the paper cards: the bid price (Kalshi) or the ask bought at (Polymarket).
            n = float(r.get("filled") or r.get("shares") or 0)
            p = r.get("price") if r.get("price") is not None else r.get("ask")
            recent.append({"t": r.get("title") or r.get("ticker") or r.get("slug"), "at": str(r.get("t", ""))[:16],
                           "cost": r2(cost(r)), "pnl": r2(float(r.get("pnl") or 0)),
                           "n": r2(n) if n else None, "p": r2(float(p) * 100) if p is not None else None})
        # Jan, 22 Nov: "a graph over time for the live bots like I have with the paper strategies". Same step line as
        # the paper cards: P&L after each finished real bet, with the paper twin over the same time as a second line.
        # (Balance is not graphed: it jumps when money is added or a bet is placed.)
        now16, s16 = bot.iso()[:16], str(since or "")[:16]
        run, cv = 0.0, [[s16, 0.0]] if s16 else []
        for r in sorted(real, key=lambda r: str(r.get("t", ""))):
            run += float(r.get("pnl") or 0)
            cv.append([str(r.get("t", ""))[:16], round(run, 2)])
        run, tcv = 0.0, [[s16, 0.0]] if s16 else []
        for c in sorted(tw, key=lambda c: str(c.get("closed_at") or "")):
            if c.get("closed_at"):
                run += float(c.get("pnl") or 0)
                tcv.append([str(c["closed_at"])[:16], round(run, 2)])
        if len(cv) > MAX_POINTS * 2:
            step = len(cv) / (MAX_POINTS * 2)
            cv = [cv[int(i * step)] for i in range(MAX_POINTS * 2 - 1)] + [cv[-1]]
        cv.append([now16, round(pnl, 2)])
        tcv.append([now16, round(run, 2)])
        out.append({
            "curve": cv if s16 else [], "curve2": tcv if s16 else [],
            "bot": b["bot"], "label": b["label"], "say": b["say"], "twin": b["twin"], "live": live, "since": since,
            "stopped": ({"why": "stopped from the phone" if stop.get("k") == "phone_stop" else
                         f"stopped: total loss reached the cap", "at": stop.get("t")} if stop else None),
            "paused": paused, "last_seen": last, "bet": bet, "max_open": last_start.get("max_open") or last_start.get("max_open_usd"),
            "cash": (logins[-1].get("cash") if logins else None),
            "bal_now": r2(bal[-1][1]) if bal else None, "bal_at": bal[-1][0] if bal else None, "bal_parts": bal_parts,
            "bal_start": r2(bal_since[0][1]) if bal_since else None, "wallet": mask(logins[-1].get("wallet")) if logins else None,
            "finished": len(real), "won": won, "lost": len(real) - won, "unfilled": unfilled,
            # Jan, 5 Dec: "add daily average P/L to the live kc bot" (same rule as the paper cards, days since it went live)
            # A stopped bot counts days only up to its stop, so its average doesn't shrink while it sits still.
            "per_day": per_day(pnl, since, stop.get("t") if stop else None),
            "twin_per_day": None if stop else per_day(tw_pnl, since),
            "put_in": r2(put_in), "pnl": r2(pnl), "per1": r2(pnl / put_in * 100) if put_in else None, "today": r2(today), "today_n": today_n,
            "daily": live_daily(real),
            # Jan, 11 Dec: "day by day should show total in account also". The whole Kalshi account (all parts) at the
            # last reading of each UTC day, taken with none of this bot's bids out where possible: {day: [time, $]}.
            "acct_days": acct_days(rows),
            "open_n": len(opn), "open_cost": r2(sum(float(o.get("cost") or 0) for o in opn.values())),
            "open_list": live_open(opn),
            "recent": recent,
            "twin_n": len(tw), "twin_pnl": r2(tw_pnl), "twin_per1": r2(tw_pnl / tw_cost * 100) if tw_cost else None,
        })
    return out


def stopped_info(tc, tr):
    """Jan, 12 Nov: stopped tracks stay on the page but must look closed. "stopped" (no new bets, open ones settle) or
    "retired" (maker: everything closed). Returns {"on": "2026-11-12", "why": "..."} or None."""
    why = tc.get("stopped") or tc.get("retired")
    if not why:
        return None
    why = why if isinstance(why, str) else ""
    m = re.match(r"(\d{4}-\d{2}-\d{2})[:\s]*(.*)", why)
    on = m.group(1) if m else str((tr.get("retired") or {}).get("on", ""))[:10] or None
    return {"on": on, "why": (m.group(2) if m else why)[:300]}


def safety_bar(tc):
    """Jan, 8 Dec: "show what safety bar the kc makers are running in each card". One plain line read straight from
    the track's rules (bot.rule_set), so it can't drift from what the bot really does. Display only."""
    if tc.get("source") != "kmaker":
        return None
    r = bot.rule_set(tc.get("rules", ""))
    f = lambda x: f"{float(x):.1f}"
    checks = []
    ku = max([float(x) for x in (r.get("min_spot_z") if r.get("usd_gap") else None, r.get("min_usd_z")) if x is not None], default=None)
    if r.get("min_spot_z") is not None and ku is not None and f(ku) == f(r["min_spot_z"]):
        checks.append(f"{f(ku)} on Binance, checked both on Binance's own price and moved onto Kalshi's")
    else:
        if r.get("min_spot_z") is not None:
            checks.append(f"{f(r['min_spot_z'])} on Binance")
        if ku is not None:
            checks.append(f"{f(ku)} on Binance moved onto Kalshi's price")
    if r.get("min_kalshi_z") is not None:
        checks.append(f"{f(r['min_kalshi_z'])} on Kalshi's own price" + (f" ({f(r['min_kalshi_z_98'])} at 98c+)" if r.get("min_kalshi_z_98") else "")
                      + (f" for {r['kalshi_hold_s']} seconds in a row" if r.get("kalshi_hold_s") else "")
                      + (f", where a usual move is the bigger of the last hour's and the last {r['kalshi_slow_hours']} hours'" if r.get("kalshi_slow_hours") else ""))
    if r.get("min_jump_z") is not None:
        checks.append(f"{f(r['min_jump_z'])} on Binance, both on its own price and moved onto Kalshi's, where a usual move is the bigger of the last {r.get('jump_minutes', 10)} minutes' and the last hour's")
    if r.get("min_wx_z") is not None:
        src = "the thermometer feed, about 2.5 min old" if r.get("wx_src", "feed") == "feed" else "Kalshi's finished number, 5-6 min old"
        bar = f"Safety bar: the temperature ({src}) must be {f(r['min_wx_z'])} usual moves away from the line."
    elif checks:
        bar = "Safety bar: the price must be " + checks[0].replace(" on ", " usual moves past the start price, measured on ", 1) + "".join(", and " + c for c in checks[1:]) + "."
    else:
        bar = "Safety bar: none, it bids on any window where the winning side is high enough."
    lo, hi = r.get("min_minutes_left"), r.get("max_minutes_left")
    lvl = round(float(r.get("level", 0.95)) * 100)
    verb = "Buys now" if r.get("kind") == "take" else "Bids"
    when = f" with {hi:g} to {lo:g} min left" if lo is not None and hi is not None else ""
    return f"{bar} {verb} at {lvl}c+{when}."


def plain_words(rows):
    """Jan, 14 Nov: "I can barely explain the explanations to my friend". Adds a plain card ("plain": say / example /
    wins / loses / status) to every row from plain_words.json. Display only. Wallet copies use the w_ / wb_ templates."""
    try:
        with open(os.path.join(bot.ROOT, "plain_words.json")) as fh:
            pw = json.load(fh)
    except (OSError, ValueError) as e:
        print(f"dashboard: plain_words.json not read ({e})")
        return
    groups, fams, tr = pw.get("groups", {}), pw.get("families", {}), pw.get("tracks", {})
    missing = []
    for r in rows:
        n = r["name"]
        e = dict(tr.get(n) or {})
        if not e:
            for pre in ("wb_", "w_"):
                if n.startswith(pre) and pre in fams:
                    m = re.match(r"Copy wallet (.+?)(?:, filled up)?:", r.get("label") or "")
                    who = m.group(1) if m else n[len(pre):]
                    if len(who) > 20:
                        who = who[:6] + "..." + who[-4:]
                    e = {k: v.format(who=who, twin="w_" + n[3:]) if isinstance(v, str) else v for k, v in fams[pre].items()}
                    break
        if not e:
            missing.append(n)
            continue
        g = groups.get(e.pop("group", ""), {})
        r["plain"] = {k: e.get(k) or g.get(k) for k in ("say", "example", "wins", "loses", "status") if e.get(k) or g.get(k)}
    if missing:
        print(f"dashboard: no plain words for {len(missing)} strategies: {', '.join(missing)} (add them to plain_words.json)")


def build(offline=False):
    if offline:
        def no_net(*a, **k):
            raise RuntimeError("offline")
        bot.http_json = no_net
    tracks = bot.load_tracks()
    stats = scoreboard(tracks)
    # Jan, 12 Nov evening: "Dump it and any other stopped from the dashboard". Stopped tracks still run in the bot
    # (their open bets settle) and stay in summary.md; the phone page just doesn't show them.
    # Jan, 22 Nov: "clean up the dashboard". Clear losers get "hidden" in config: they keep running, the page skips them.
    n_stop = sum(1 for n in stats if bot.is_stopped(n))
    n_hid = sum(1 for n in stats if bot.is_hidden(n)) - n_stop
    stats = {n: s for n, s in stats.items() if not bot.is_hidden(n)}
    names = list(stats)
    n_top = bot.CFG["push"].get("top_n", 10)
    top = [x for x in bot.ranked(stats) if bot.top_eligible(stats[x])][:n_top]
    try:
        with open(os.path.join(bot.ROOT, "wallet_notes.json")) as fh:
            notes = json.load(fh).get("wallets", {})
    except (OSError, ValueError):
        notes = {}
    rows = []
    for n in names:
        s, tr, tc = stats[n], tracks[n], bot.CFG["tracks"].get(n, {})
        ob, n_open, waiting, orders = open_bets(n, tr)
        rows.append({
            "name": n, "label": tc.get("label", ""), "lab": bool(tc.get("lab")), "stopped": stopped_info(tc, tr), "control": n.startswith("control_"),
            "pnl": r2(s["pnl"]), "today": r2(s.get("today", 0)), "realized": r2(s.get("realized")),
            "open": s["open"] - len(waiting) - len(orders), "waiting": waiting, "orders": orders, "closed": s["closed"], "wins": s["wins"], "losses": s["losses"],
            "cash": r2(s.get("cash")), "deposited": r2(s.get("deposited")), "needed": r2(s.get("money_needed")),
            "trust": s["trust"], "paper": s.get("trust_paper"), "pv": bot.plain_verdict(s["trust"], n.startswith("control_")), "verdict": (s.get("proof") or {}).get("verdict"),
            "pace": pace(closed_times(tr)),
            "bar": safety_bar(tc),
            "per_day": per_day(s["pnl"], tr.get("created"), (stopped_info(tc, tr) or {}).get("on")),
            "curve": curve(tr, s["pnl"]), "bets": ob, "n_bets": n_open, "recent": recent_closed(tr),
            "late": late_copy(tr), "first_end": first_end(tr),
            "wnote": notes.get(str(tc.get("address", "")).lower()) if tc.get("source") == "wallet" else None,
            "wstyle": wallet_style(tr) if tc.get("source") == "wallet" else None, "rs": real_size(tr), "status": tr.get("status"),
            "mk": {"rewards": r2(s["maker_rewards"]), "locked": r2(s["maker_locked"]), "open": r2(s["maker_open"]),
                   "exits": s.get("exits", 0)} if "maker_rewards" in s else None,
        })
    try:
        with open(os.path.join(bot.ROOT, "state", "quoter.json")) as fh:
            quoter = {k: v for k, v in json.load(fh).items() if k != "leg_results"}
    except (OSError, ValueError):
        quoter = None
    ext = [r for r in [combo_row(quoter), combo_legs_row(quoter), combo_pulled_row(quoter), combo_pot_row(quoter), combo_pre_row(quoter)] + kfast_rows() + kraken_rows() + btc5_rows() + sportbid_rows() + copy_rows() if r]
    order = bot.ranked(stats)
    rows += ext
    plain_words(rows)
    if ext:            # same ranking rule as bot.ranked: worst case first, then P&L
        order = [r["name"] for r in sorted(rows, key=lambda r: (-r["trust"]["worst_per_100"], -r["pnl"]))]
    try:
        live_bots = live_rows(tracks) if LIVE_ON_PUBLIC_PAGE else []
    except Exception as e:      # the real bots' block must never break the page
        print(f"dashboard: real-money block failed ({e})")
        live_bots = []
    data = {"generated": bot.iso(), "live_bots": live_bots,
            "live_private": None if LIVE_ON_PUBLIC_PAGE else LIVE_PRIVATE_URL, "quoter_pending": bool(quoter) and "all" not in quoter, "ext": [r["name"] for r in ext], "offline": offline, "n_stopped": n_stop, "n_hidden": n_hid, "rank_size": bot.rs_rank_size(), "top": top,
            "order": order, "tracks": rows, "trial_end": "2027-01-01",
            "min_proven": bot.CFG.get("ranking", {}).get("min_trades_proven", 30),
            "repo": "https://github.com/palsk1/poly-paper-bot"}
    with open(os.path.join(bot.ROOT, "dashboard.html")) as fh:
        page = fh.read()
    try:
        from research.kalshi_filters.cards import render as filter_cards
        comparison = filter_cards(tracks.get("kc_filter_reference"), os.path.join(bot.STATE, "events.jsonl"))
    except Exception as exc:
        print(f"dashboard: paper filter comparison unavailable ({type(exc).__name__})")
        comparison = '<p class="note">Paper comparison pending a complete order log. No results counted.</p>'
    page = page.replace("<!--KALSHI_FILTERS-->", comparison)
    try:
        from research.btc_eth_15m.cards import render
        pricing = render()
    except Exception as exc:
        print(f"dashboard: BTC/ETH paper data unavailable ({exc})")
        pricing = '<p class="note">Paper results unavailable. Check the latest daily run.</p>'
    page = page.replace("<!--PRICING-->", pricing)
    try:
        from research.btc60.card import render as last_minute
        btc60 = last_minute()
    except Exception as exc:
        print(f"dashboard: BTC last-minute paper data unavailable ({exc})")
        btc60 = '<p class="note">BTC last-minute paper data unavailable. Check the daily run.</p>'
    page = page.replace("<!--LAST_MINUTE-->", btc60)
    for key, method in [("PAPER_SNAPSHOT", "preview"), ("POLY_DOWN", "render")]:
        try:
            from research.poly_down import card as down_card
            content = getattr(down_card, method)()
        except Exception as exc:
            print(f"dashboard: paper panel {key} unavailable ({exc})")
            content = '<p class="note">Paper data unavailable. Check the latest run.</p>'
        page = page.replace("<!--"+key+"-->", content)
    blob = json.dumps(data, separators=(",", ":")).replace("</", "<\\/")
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "index.html"), "w") as fh:
        fh.write(page.replace("/*DATA*/null", blob))
    with open(os.path.join(OUT, ".nojekyll"), "w") as fh:
        fh.write("")
    print(f"dashboard: {len(rows)} strategies, top {len(top)}, {os.path.getsize(os.path.join(OUT, 'index.html')) // 1024} KB")


if __name__ == "__main__":
    build(offline="--offline" in sys.argv)
