"""Paper card `kball_late` (Jan, 25 Dec 2026: "Yes if recording looks good then buidl it"): the late basketball bid.

Kalshi's winner markets, NBA + men's + women's college. Once a minute, in the last 12 minutes of regulation, it compares
the lead (the score known 60 seconds earlier, from Kalshi's own live score) with the time left:
    cushion = lead / (swing x square root of (minutes left + 0.25)),   swing = 2.0 NBA, 1.75 men's, 1.9 women's
When the cushion is 3 or more and the leader's best buy order is 85c to under 98c it leaves a bid for 60 seconds, 1c in
front if the gap to the sellers is over 1c, else behind everyone already waiting at that price. Up to $25 a game, one
side a game, held to the result. The rule is rule W of backtest/gaps/late_rule.md, written before its unseen games were
scored; attacks on it: backtest/gaps/kill.md and ringer.md.

It rides in the fast loop's GitHub job (kfxfast.py) as one more thread, because the main bot only looks every 5 minutes.
It reads Kalshi's public prices, scores and trade lists. No key, no orders. A bid only gets contracts that Kalshi's trade
list shows were really sold at our price after the line in front of us, or below our price. Bids that got shares go to
state/kfx_fast/pending_ball.json; bot.kball_cycle (watch) books them into the card and pays them at the result.

    python3 kball.py once                       # what is on now, saves nothing (probe kballtest)
    python3 kball.py replay <book_*.jsonl.gz>   # the same code on recorded evenings (gaps/kill_live.py, release gap-store-kill)
    python3 kball.py selftest
"""
import copy
import datetime as dt
import gzip
import json
import math
import os
import sys
import threading
import time

import bot

TRACK = "kball_late"
PATH = bot.KBALL_FILE
POLL_S = 10            # how often the live scores are read (one call for every 50 games)
KEEP_H = 12            # finished bids and games older than this leave the file; watch books them within ~20 minutes
PERIODS = {"KXNBAGAME": (4, 720), "KXNCAAMBGAME": (2, 1200), "KXNCAAWBGAME": (4, 600)}   # periods, seconds in each


def stamp(t):
    return bot.iso(dt.datetime.fromtimestamp(t, dt.timezone.utc))


def clock_s(c):
    """'7:32' or '32.4' -> seconds left in the period, None if unreadable."""
    try:
        s = str(c or "")
        if ":" in s:
            a, b = s.split(":")
            return int(a) * 60 + float(b)
        return float(s)
    except ValueError:
        return None


def levels(rows):
    """Kalshi's bid list (worst to best, dollars) -> best bid first, [(cents, contracts)]."""
    return [(round(float(p) * 100, 1), float(q)) for p, q in rows or []][::-1]


class Kalshi:
    """The live site. replay() swaps this for a recording."""

    def games(self, series):
        since = (bot.now() - dt.timedelta(hours=4)).strftime("%Y-%m-%dT%H:%M:%SZ")
        out, cur = {}, None
        for _ in range(20):
            r = bot.kalshi_get("/milestones", {"limit": 500, "category": "Sports", "type": "basketball_game",
                                               "minimum_start_date": since, **({"cursor": cur} if cur else {})})
            rows = r.get("milestones") or []
            for m in rows:
                st = bot.parse_iso(m.get("start_date"))
                evs = (m.get("primary_event_tickers") or []) + (m.get("related_event_tickers") or [])
                ev = next((e for e in evs if e.split("-")[0] in series), None)
                if ev and st and st.timestamp() < time.time() + 900:
                    out[m["id"]] = ev
            cur = r.get("cursor")
            if not cur or not rows:
                break
        return out

    def scores(self, ids):
        out = []
        for i in range(0, len(ids), 50):
            r = bot.kalshi_get("/live_data/batch", {"milestone_ids": ids[i:i + 50]})
            for d in r.get("live_datas") or r.get("live_data") or []:
                x = d.get("details") or {}
                out.append((d.get("milestone_id"), x.get("status"), x.get("period"), x.get("period_remaining_time"),
                            x.get("away_points"), x.get("home_points")))
        return out

    def markets(self, ev):
        return [(m["ticker"], str(m.get("yes_sub_title") or ""), str(m.get("title") or ""))
                for m in bot.kalshi_get("/markets", {"event_ticker": ev, "limit": 10}).get("markets") or []]

    def book(self, tk):
        b = bot.kalshi_get(f"/markets/{tk}/orderbook").get("orderbook_fp") or {}
        return levels(b.get("yes_dollars")), levels(b.get("no_dollars"))

    def trades(self, tk, t0, t1):
        return bot.kalshi_trades(tk, t0, t1)

    def fee(self, series, shares, price):
        return bot.kpatient_maker_fee(series, shares, price)


class Ball:
    def __init__(self, rules, site=None, state=None):
        self.r, self.site = rules, site or Kalshi()
        self.d = state or {}
        for k in ("games", "open", "filled"):      # per game: side + dollars used; bids still standing; bids that got shares
            self.d.setdefault(k, {})
        self.hist, self.mk, self.last_look, self.ids, self.games_at = {}, {}, {}, {}, 0
        self.lock = threading.Lock()

    # ---- scores
    def feed(self, t, ev, status, period, clock, away, home):
        h = self.hist.setdefault(ev, [])
        x = (status, period, clock, away, home)
        if not h or h[-1][1:] != x:
            h.append((t, *x))
            if len(h) > 400:
                del h[:200]

    def known(self, ev, t):
        """The game as we knew it `score_age_s` ago, if a play or clock change came in during the last 15 minutes before that."""
        cut = t - self.r["score_age_s"]
        x = next((y for y in reversed(self.hist.get(ev, [])) if y[0] <= cut), None)
        return x if x and cut - x[0] <= self.r["max_score_silence_s"] else None

    def lead(self, ev, t):
        """-> (is the home team leading, lead, minutes left, cushion) or None when the rule can't bid."""
        x = self.known(ev, t)
        s = ev.split("-")[0]
        if not x or x[1] != "inprogress" or s not in PERIODS:
            return None
        _, _, per, clk, away, home = x
        n, length = PERIODS[s]
        c = clock_s(clk)
        if not isinstance(per, (int, float)) or per > n or c is None or away is None or home is None:
            return None                                                  # overtime never counts
        left = ((n - per) * length + c) / 60
        if not 0 < left <= self.r["max_minutes_left"] or home == away:
            return None
        z = abs(home - away) / (self.r["swing"][s] * math.sqrt(left + 0.25))
        return home > away, abs(home - away), left, z

    # ---- bids
    def look(self, t, ev):
        """One look at one game. Leaves at most one bid (a dict in d["open"])."""
        if t - self.last_look.get(ev, 0) < self.r["look_every_s"] - 0.5:
            return None
        s = self.lead(ev, t)
        if not s:
            return None
        self.last_look[ev] = t
        home, lead, left, z = s
        g = self.d["games"].get(ev) or {}
        if z < self.r["min_cushion"] or g.get("used", 0) > self.r["usd_per_game"] - 1:
            return None
        if ev not in self.mk:
            self.mk[ev] = self.site.markets(ev)
        m = next((m for m in self.mk[ev] if ev.endswith(m[0].rsplit("-", 1)[1]) == home), None)   # each team has its own market
        if not m or len(self.mk[ev]) != 2 or g.get("ticker", m[0]) != m[0]:
            return None
        yes, no = self.site.book(m[0])
        if not yes or not no:
            return None
        bid, ask = yes[0][0], round(100 - no[0][0], 1)
        if not self.r["min_bid"] * 100 <= bid < self.r["max_bid"] * 100 or ask - bid > self.r["max_gap"] * 100 + 1e-6:
            return None
        front = ask - bid > 1.0001
        price = round((bid + 1 if front else bid) / 100, 4)
        o = {"ticker": m[0], "series": ev.split("-")[0], "event": ev, "title": f"{m[2]} ({m[1]})"[:140], "outcome": m[1],
             "side": "yes", "kind": ev.split("-")[0], "price": price, "front": front, "queue": 0.0 if front else yes[0][1],
             "placed": stamp(t + self.r["bid_starts_after_s"]),
             "expires": stamp(t + self.r["bid_starts_after_s"] + self.r["bid_stands_s"]),
             "bid": bid / 100, "ask": ask / 100, "lead": lead, "minutes_left": round(left, 2), "z": round(z, 2)}
        self.d["open"][f"{m[0]}@{int(t)}"] = o
        self.d["bids"] = self.d.get("bids", 0) + 1
        return o

    def finish(self, t):
        """Bids whose minute is over: what was really sold to them? In time order, so a later bid only asks for what is left."""
        for key, o in sorted(self.d["open"].items(), key=lambda kv: kv[1]["placed"]):
            a, b = bot.parse_iso(o["placed"]), bot.parse_iso(o["expires"])
            if t < b.timestamp() + 10:
                continue
            g = self.d["games"].setdefault(o["event"], {"ticker": o["ticker"], "used": 0.0, "rs": {}, "t": t})
            want = int((self.r["usd_per_game"] - g["used"]) / o["price"] + 1e-9)
            if want >= 1:
                rows, complete = self.site.trades(o["ticker"], a.timestamp(), b.timestamp())   # fails -> tried again next time
                rows = [x for x in rows if (bot.parse_iso(x.get("created_time")) or b) < b]
                got, through = bot.kmaker_fill(o, rows, want)
                if got > bot.EPS:
                    fee = self.site.fee(o["series"], got, o["price"])
                    rs = {}
                    for usd in bot.rs_sizes():
                        left = max(0.0, usd - g["rs"].get(str(usd), 0.0))
                        rs[str(usd)] = round(max(0.0, bot.kmaker_fill(o, rows, left / o["price"])[0]), 4)
                        g["rs"][str(usd)] = round(g["rs"].get(str(usd), 0.0) + rs[str(usd)] * o["price"], 4)
                    g["used"] = round(g["used"] + got * o["price"], 4)
                    over = b.timestamp() + max(600, o["minutes_left"] * 150)      # a guess: a late minute takes about 2.5
                    self.d["filled"][key] = {**o, "shares": round(got, 4), "filled": round(got, 4), "entry_fee": fee,
                                             "cost": round(got * o["price"] + fee, 6), "through": through, "tape_complete": complete,
                                             "rs_fill": rs, "filled_at": stamp(t), "close": stamp(over)}
                    print(f"{TRACK}: {o['title']} {o['price'] * 100:.0f}c, lead {o['lead']} with {o['minutes_left']:.1f} min left: "
                          f"{got:.0f} of {want} contracts")
                else:
                    self.d["nobody_sold"] = self.d.get("nobody_sold", 0) + 1
            del self.d["open"][key]

    # ---- live
    def tick(self, t):
        if t - self.games_at > 600 or not self.games_at:
            self.ids.update(self.site.games(self.r["series"]))
            self.games_at = t
        for i, *x in self.site.scores(list(self.ids)) if self.ids else []:
            if i in self.ids:
                self.feed(time.time(), self.ids[i], *x)
                if x[0] in ("closed", "complete", "ended"):
                    self.feed(time.time(), self.ids.pop(i), *x)
        now = time.time()
        with self.lock:
            for ev in list(self.hist):
                try:
                    self.look(now, ev)
                except Exception as e:                                   # one bad book must not cost the other games
                    print(f"{TRACK}: look at {ev} failed: {str(e)[:120]}")
            try:
                self.finish(now)
            except Exception as e:
                print(f"{TRACK}: trade list failed, tried again: {str(e)[:120]}")
            self.d["last_look"] = stamp(now)
        for ev in [e for e, h in self.hist.items() if now - h[-1][0] > 7200]:
            del self.hist[ev]

    def run(self, end):
        while time.time() < end:
            t = time.time()
            try:
                self.tick(t)
            except Exception as e:                                       # a slow or refused call: next try in 10 s
                print(f"{TRACK}: {str(e)[:160]}")
                self.games_at = self.games_at or 1
            time.sleep(max(0.5, POLL_S - (time.time() - t)))

    def snapshot(self):
        """What goes to the file. Called by the main loop just before it saves to GitHub, never by the thread itself:
        a file that changes between the commit and the pull would stop the save."""
        with self.lock:
            cut = time.time() - KEEP_H * 3600
            self.d["filled"] = {k: o for k, o in self.d["filled"].items() if bot.parse_iso(o["placed"]).timestamp() > cut}
            self.d["games"] = {k: g for k, g in self.d["games"].items() if g.get("t", 0) > cut}
            return copy.deepcopy(self.d)


def load():
    try:
        with open(PATH) as fh:
            d = json.load(fh)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def start(end):
    """The thread for kfxfast.loop. None when the card is off."""
    tc = bot.CFG["tracks"].get(TRACK)
    if not tc or tc.get("stopped"):
        return None
    b = Ball(bot.rules_for(TRACK), state=load())
    threading.Thread(target=b.run, args=(end,), daemon=True).start()
    return b


def once():
    b = Ball(bot.rules_for(TRACK))
    t = time.time()
    b.ids = b.site.games(b.r["series"])
    rows = b.site.scores(list(b.ids)) if b.ids else []
    print(f"{len(b.ids)} basketball games on Kalshi now or within 15 minutes, {len(rows)} live scores read")
    for s in b.r["series"]:
        print(s, "fee on 26 contracts at 95c:", b.site.fee(s, 26, 0.95))
    for i, *x in rows:
        ev = b.ids[i]
        b.feed(t - 60, ev, *x)
        s = b.lead(ev, t)
        if s or x[0] == "inprogress":
            print(ev, x, "lead, minutes left, cushion:", s and (s[1], round(s[2], 1), round(s[3], 2)))
            if s:
                o = b.look(t, ev)
                print("   bid:", o and {k: o[k] for k in ("ticker", "price", "front", "queue", "bid", "ask")})
    on = [b.ids[x[0]] for x in rows if x[1] == "inprogress"]
    for ev in on[:3]:                                                     # the book reader, whatever the score
        for m in b.site.markets(ev):
            y, n = b.site.book(m[0])
            print("book check", m, "best bid", y[:1], "best offer", [(round(100 - p, 1), q) for p, q in n[:1]])


class Tape:
    """A recorded evening (gaps/kill_live.py) in place of the live site."""

    def __init__(self, fn):
        self.b, self.t, self.m, self.s, self.now = {}, {}, {}, [], 0
        for line in gzip.open(fn, "rt"):
            x = json.loads(line)
            if x[0] == "s":
                self.s.append(x)
            elif "GAME-" not in str(x[2]):
                continue
            elif x[0] == "m":
                self.m.setdefault(x[3], []).append((x[2], x[4], "Winner?"))
            elif x[0] == "b":
                self.b.setdefault(x[2], []).append(x)
            elif x[0] == "t":
                self.t[x[2]] = x[3] or []

    def markets(self, ev):
        return self.m.get(ev, [])

    def book(self, tk):
        x = next((y for y in reversed(self.b.get(tk, [])) if y[1] <= self.now), None)
        return (x[3], x[4]) if x else ([], [])

    def trades(self, tk, t0, t1):
        return [{"created_time": stamp(ts), "taker_side": "yes" if yes else "no", "yes_price_dollars": yp / 1000, "count": q}
                for ts, yp, q, yes in self.t.get(tk, []) if t0 <= ts <= t1], True

    def fee(self, series, shares, price):
        return 0.0 if series == "KXNCAAWBGAME" else math.ceil(1.75 * shares * price * (1 - price) - 1e-9) / 100


def replay(files):
    for fn in files:
        tape = Tape(fn)
        b = Ball(bot.rules_for(TRACK), tape)
        i, t, n = 0, tape.s[0][1], 0
        while i < len(tape.s) or b.d["open"]:
            while i < len(tape.s) and tape.s[i][1] <= t:
                x = tape.s[i]
                b.feed(x[1], x[2], *x[3:8])
                i += 1
            tape.now = t
            for ev in list(b.hist):
                o = b.look(t, ev)
                if o:
                    n += 1
                    print(f"  bid {o['ticker']} {o['price'] * 100:.0f}c, line {o['queue']:.0f}, lead {o['lead']}, "
                          f"{o['minutes_left']:.1f} min left, cushion {o['z']}")
            b.finish(t)
            t += POLL_S
        f = b.d["filled"].values()
        print(f"{os.path.basename(fn)}: games {len(tape.m)}, bids {n}, with shares {len(f)}, put in ${sum(o['cost'] for o in f):.2f}")


def selftest():
    r = {**bot.rules_for(TRACK)}

    class Fake(Tape):
        def __init__(self):
            self.rows, self.bk = [], ([(95.0, 100.0)], [(4.0, 50.0)])       # 95c bid, 96c offer: joined behind 100

        def markets(self, ev):
            return [(ev + "-AAA", "Aways", "A at B"), (ev + "-BBB", "Homes", "A at B")]

        def book(self, tk):
            return self.bk

        def trades(self, tk, t0, t1):
            return self.rows, True
    ev, t = "KXNBAGAME-26DEC29AAABBB", 1798500000.0
    s = Fake()
    b = Ball(r, s)
    b.feed(t, ev, "inprogress", 4, "4:00", 80, 95)
    assert b.look(t + 30, ev) is None and b.lead(ev, t + 30) is None         # the score must be a minute old
    o = b.look(t + 60, ev)
    assert o["ticker"].endswith("BBB") and o["price"] == 0.95 and o["queue"] == 100 and not o["front"], o
    assert b.look(t + 90, ev) is None                                       # one look a minute
    sold = lambda dt_, c, n, side="no": {"created_time": stamp(t + 60 + dt_), "taker_side": side, "yes_price_dollars": c, "count": n}
    s.rows = [sold(1, .95, 500), sold(20, .95, 110), sold(30, .95, 999, "yes"), sold(70, .90, 999)]
    b.finish(t + 100)
    assert b.d["open"]                                                      # its minute is not over yet
    b.finish(t + 140)
    f, = b.d["filled"].values()
    assert f["shares"] == 10 and not b.d["open"], f                         # 110 sold in the minute, 100 stood before us
    b.feed(t + 100, ev, "inprogress", 4, "3:00", 80, 96)
    s.bk = ([(93.0, 40.0)], [(4.0, 50.0)])                                  # 3c gap: 1c in front
    o = b.look(t + 170, ev)
    assert o["front"] and o["price"] == 0.94 and o["queue"] == 0
    s.rows = [sold(120, .94, 500)]
    b.finish(t + 300)
    used = b.d["games"][ev]["used"]
    assert 24 <= used <= 25, used                                           # never over $25 a game
    b.feed(t + 300, ev, "inprogress", 4, "2:00", 80, 96)
    assert b.look(t + 365, ev) is None                                      # this game is full
    for bad in (("inprogress", 5, "2:00", 80, 95), ("inprogress", 4, "2:00", 90, 90), ("halftime", 4, "2:00", 80, 95),
                ("inprogress", 3, "2:00", 60, 95), ("inprogress", 4, "4:00", 90, 95), ("inprogress", 4, "0:00", 90, 95)):
        c = Ball(r, s)
        c.feed(t, ev, *bad)
        assert c.look(t + 60, ev) is None, bad
    for bk in (([(98.0, 9.0)], [(1.0, 9.0)]), ([(84.0, 9.0)], [(10.0, 9.0)]), ([(86.0, 9.0)], [(3.0, 9.0)]), ([], [(3.0, 9.0)])):
        c = Ball(r, s)
        s.bk = bk
        c.feed(t, ev, "inprogress", 4, "4:00", 80, 95)
        assert c.look(t + 60, ev) is None, bk
    # the card: booked once, paid at the result, a second bid on the same game joins the first bet
    tr = {"cash": 300.0, "orders": {}, "done": [], "closed": [], "realized": 0.0, "peak_open_cost": 0.0, "skipped_no_cash": 0}
    bot.log_event = lambda e: None                                          # a test must not write to state/
    bot.kball_book({TRACK: tr}, TRACK, copy.deepcopy(b.d))
    bot.kball_book({TRACK: tr}, TRACK, copy.deepcopy(b.d))
    held, = tr["orders"].values()
    cost = sum(x["cost"] for x in b.d["filled"].values())
    assert abs(tr["cash"] - (300 - cost)) < 1e-6 and abs(held["cost"] - cost) < 1e-6, tr
    bot._kalshi_cache[held["ticker"]] = {"result": "yes"}
    bot.kpatient_settle({TRACK: tr}, [TRACK])
    c, = tr["closed"]
    assert abs(c["pnl"] - (c["shares"] - cost)) < 1e-6 and abs(tr["cash"] - (300 - cost + c["shares"])) < 1e-6, c
    bot.kball_book({TRACK: tr}, TRACK, copy.deepcopy(b.d))
    assert not tr["orders"]                                                 # never booked twice
    print("kball selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:] or ["once"]
    {"once": once, "selftest": selftest, "replay": lambda: replay(a[1:])}[a[0]]()
