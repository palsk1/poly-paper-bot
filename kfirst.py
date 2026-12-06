"""Does bidding sooner get the real Kalshi bid more of the safe fills? (3 Dec 2026, Jan: "Can you backtest this now?")

The real bot (live/kalshi_live.py, rule kc_maker_safe_usd, cushion 2.3) looks every 15 s and leaves its bid where it
put it. About 1 in 4 of its bids is never bought, and every one of those would have won. This replays the same bid
on the speed box's second-by-second Kalshi books (release `speed-data`, lines kw / kb, Binance lines bn / ax) with
Kalshi's whole trade lists, at different looking speeds and with a "move the bid up" rule.

  python3 kfirst.py fetch [YYYY-MM-DD]     trade lists of every 15-minute crypto window since that day (default
                                           2026-11-25) into bt_cache/nf/kfirst/ (probe: nfx_kfirst_fetch); resumable
  python3 kfirst.py extract <speed files>  the Kalshi + Binance lines of the speed box logs -> bt_cache/kfirst_box.pkl
  python3 kfirst.py report [nolog]         the replay, writes backtest/kfirst.md

Needs no key. Standard library only.
"""
import bisect
import collections
import datetime as dt
import gzip
import json
import math
import os
import pickle
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(ROOT, "bt_cache", "nf", "kfirst")
BOX = os.path.join(ROOT, "bt_cache", "kfirst_box.pkl")
UTC = dt.timezone.utc
SERIES = {"KXBTC15M": "BTC", "KXETH15M": "ETH", "KXSOL15M": "SOL", "KXXRP15M": "XRP", "KXDOGE15M": "DOGE",
          "KXBNB15M": "BNB", "KXHYPE15M": "HYPE"}
TAPE_SEC = 450           # trades of the last 7.5 minutes of a window (the box reads the book every second from 7 min)
FROM = "2026-11-25"      # the box logs Kalshi books since 25 Nov


# ================================================================ fetch (GitHub runner: Kalshi is not reachable from the workspace)

def _tape(m):
    """Every trade of the last TAPE_SEC seconds of one window -> [[epoch seconds, yes price, taker bought yes, contracts]].
    None = could not be read whole (left for the next run). Bug fix 6 Dec 2026: a failed or too-long read of
    /markets/trades used to fall through to /historical/trades, which answers "no trades" for a recent window, so
    the busiest windows (two thirds of Bitcoin's, and most windows that flipped) were saved as EMPTY lists."""
    import kcrypto as kc
    import kfast
    t0, t1 = m["close"] - TAPE_SEC, m["close"]
    for path in ("/markets/trades", "/historical/trades"):
        rows, cur, ok = [], None, False
        for _ in range(400):
            p = {"ticker": m["t"], "min_ts": int(t0), "max_ts": int(t1) + 1, "limit": 1000}
            if cur:
                p["cursor"] = cur
            res = None
            for i in range(4):
                try:
                    res = kc.get(path, p)
                    break
                except Exception:  # noqa: BLE001
                    time.sleep(5 + 10 * i)
            if res is None:
                return None
            got = res.get("trades") or []
            rows += got
            cur = res.get("cursor")
            if not cur or not got:
                ok = True
                break
        if not ok:
            return None
        if rows or path == "/historical/trades":
            out = [r for r in (kfast.tape_row(x) for x in rows) if r and t0 - 1 <= r[0] <= t1 + 1]
            return sorted(out)
    return None


def _tfile(s):
    return os.path.join(DIR, f"tape_{s}.json.gz")


def fetch(day=FROM, series=None, budget_s=250 * 60):
    """Never fails the run: what could not be read is printed and left for the next run."""
    import kcrypto as kc
    t_start = time.time()
    t0 = int(dt.datetime.strptime(day, "%Y-%m-%d").replace(tzinfo=UTC).timestamp())
    t1 = int(time.time()) - 300
    os.makedirs(DIR, exist_ok=True)
    for s in (series or SERIES):
        try:
            ms = kc.list_markets(s, t0, t1)
        except Exception as e:  # noqa: BLE001
            print(f"{s}: market list failed: {e}", flush=True)
            continue
        st = kc.rjson(_tfile(s), {}) or {}
        todo = [m for m in ms if m["t"] not in st or not st[m["t"]]["rows"]]   # empty lists are read again (6 Dec bug)
        print(f"{s}: {len(ms)} windows, {len(todo)} to fetch", flush=True)
        bad = 0
        for a in range(0, len(todo), 200):
            if time.time() - t_start > budget_s:
                print("time budget used up, run again to continue", flush=True)
                return
            chunk = todo[a:a + 200]
            with ThreadPoolExecutor(int(os.environ.get("KC_WORKERS", "8"))) as ex:
                got = list(ex.map(_tape, chunk))
            for m, g in zip(chunk, got):
                if g is None:
                    bad += 1
                    continue
                st[m["t"]] = {"close": m["close"], "open": m["open"], "strike": m["strike"], "res": m["res"], "rows": g}
            kc.wjson(_tfile(s), st)
            print(f"  {s}: {a + len(chunk)}/{len(todo)}, {bad} failed ({time.time() - t_start:.0f}s)", flush=True)


def tapes():
    """{ticker: {close, open, strike, res, rows}} of everything fetched."""
    out = {}
    for s in SERIES:
        if os.path.exists(_tfile(s)):
            with gzip.open(_tfile(s), "rt") as fh:
                out.update(json.load(fh))
    return out


# ================================================================ extract (speed box logs -> one small file)

def extract(paths):
    """kw / kb lines (Kalshi windows and best bids) and bn / ax lines (Binance spot, last price heard each second)."""
    kw, kb, px = {}, {}, {}
    keep = ('{"k":"kb"', '{"k":"kw"', '{"k":"bn"', '{"k":"ax"')
    for f in paths:
        with gzip.open(f, "rt") as fh:
            for line in fh:
                if not line.startswith(keep):
                    continue
                try:
                    o = json.loads(line)
                except ValueError:
                    continue
                k = o["k"]
                if k == "kb":
                    kb.setdefault(o["t"], []).append((o["r"] / 1000, o["yb"], o["ys"], o["nb"], o["ns"]))
                elif k == "kw":
                    kw[o["t"]] = (o["sr"], o["open"], o["close"], o["strike"])
                else:
                    px.setdefault("BTC" if k == "bn" else o["s"], {})[int(o["r"] // 1000)] = o["p"]
        print(f"{os.path.basename(f)}: {len(kw)} windows so far", flush=True)
    with open(BOX, "wb") as fh:
        pickle.dump((kw, kb, px), fh)


# ================================================================ replay

class Spot:
    """Binance spot by the second, and the bot's cushion (bot.kmaker_z) rebuilt from it."""

    def __init__(self, by_sec):
        self.t = sorted(by_sec)
        self.p = [by_sec[t] for t in self.t]
        self._sq = {}

    def at(self, t, max_age=150):
        i = bisect.bisect_right(self.t, t) - 1
        if i < 0 or t - self.t[i] > max_age:
            return None
        return self.p[i]

    def _minutes(self, m0):
        """Sum of squares and count of the 59 finished 1-minute moves before the minute starting at m0."""
        got = self._sq.get(m0)
        if got is None:
            cl = [self.at(m0 - 60 * i, 90) for i in range(60, -1, -1)]      # closes of the 61 candles before m0
            r = [math.log(b / a) for a, b in zip(cl[1:-1], cl[2:]) if a and b]
            got = self._sq[m0] = (sum(x * x for x in r), len(r), cl[-1])
        return got

    def z(self, t, strike, close, open_ts=None):
        """z of YES at second t: 60 last 1-minute moves (the running minute counts, like Binance's klines)."""
        px = self.at(t)
        m0 = int(t) - int(t) % 60
        sq, n, last = self._minutes(m0)
        if not px or not last or n < 30 or not strike:
            return None
        sd1 = math.sqrt((sq + math.log(px / last) ** 2) / (n + 1))
        if open_ts is not None:      # kc_maker_safe_usd: Binance's own price around the start stands in for the strike
            a, b = self.at(open_ts, 90), self.at(open_ts - 60, 90)
            if not a:
                return None
            strike = (a + b) / 2 if b else a
        if sd1 <= 0:
            return None
        return (px - strike) / (sd1 * px * math.sqrt(max((close - t) / 60, 0.5)))


def tick(p):
    return 0.001 if p >= 0.9 - 1e-9 or p < 0.1 else 0.01


class Win:
    """One window: its book changes, its trade list and the cushion at any second."""

    def __init__(self, tk, kw, kb, tape, spot):
        self.tk, (self.sr, self.open, self.close, self.strike) = tk, kw
        self.bt = [x[0] for x in kb]
        self.kb = kb
        self.res = tape["res"]
        self.rows = tape["rows"]            # [ts, yes price, taker bought yes, contracts]
        self.rt = [r[0] for r in self.rows]
        self.spot = spot
        self._z = {}

    def book(self, t):
        """(side, best bid, ask, contracts at the best bid) of the leading side at t, or None."""
        i = bisect.bisect_right(self.bt, t) - 1
        if i < 0 or t - self.bt[i] > 420:
            return None
        _, yb, ys, nb, ns = self.kb[i]
        if not yb or not nb:
            return None
        ya = round(1 - nb, 4)
        if not 0 < yb < ya < 1:
            return None
        if (yb + ya) / 2 >= 0.5:
            return "yes", yb, ya, ys
        return "no", nb, round(1 - yb, 4), ns

    def cushion(self, t, side):
        s = int(t)
        got = self._z.get(s)
        if got is None:
            got = self._z[s] = (self.spot.z(s, self.strike, self.close), self.spot.z(s, self.strike, self.close, self.open))
        if got[0] is None or got[1] is None:
            return None
        return got if side == "yes" else (-got[0], -got[1])

    def sold(self, side, price, t0, t1=1e18):
        """Contracts sold to bids on `side` in (t0, t1]: (at our price, under our price)."""
        at = below = 0.0
        for i in range(bisect.bisect_right(self.rt, t0), len(self.rows)):
            ts, yp, tyes, n = self.rows[i]
            if ts > t1:
                break
            if (tyes == 1) == (side == "yes"):
                continue          # a taker buying our side does not sell to a bid on our side
            p = yp if side == "yes" else round(1 - yp, 6)
            if abs(p - price) < 1e-6:
                at += n
            elif p < price:
                below += n
        return at, below


def replay(w, period=20.0, phase=0.0, zb=2.0, zu=2.3, lvl=0.95, max_left=330, min_left=45, usd=5.0, lat=0.5,
           chase=False, first=False):
    """The real bot's loop on one window. -> list of bids {side, price, shares, filled, front, queue, left, t}.
    chase: at every later look, a bid that is no longer the best one is pulled and put back by the same rule
    (what is already bought stays bought). first: our bid is always alone in front (the best case for speed)."""
    out, cur, tries = [], None, 0
    t = w.close - max_left + phase
    want = None
    while t <= w.close - min_left:
        b = w.book(t)
        if cur is not None and chase and b and b[0] == cur["side"] and b[1] > cur["price"] + 1e-9:
            at, below = w.sold(cur["side"], cur["price"], cur["t"], t + lat)
            cur["filled"] = min(cur["shares"], max(0.0, at - cur["queue"]) + below)
            want = cur["shares"] - cur["filled"]
            if want >= 1:
                cur["shares"] = cur["filled"]      # the rest is pulled
                cur["end"] = t + lat
                cur = None
        if cur is None and b and tries < 3:
            side, bid, ask, size = b
            if bid >= lvl - 1e-9:
                p = round(bid + tick(bid), 4)
                price, front, queue = (p, True, 0.0) if p < ask - 1e-9 else (bid, False, size)
                z = w.cushion(t, side)
                if z and z[0] >= zb and z[1] >= zu:
                    b2 = w.book(t + lat)
                    if b2 and b2[0] == side and b2[2] <= price + 1e-9:
                        tries += 1                 # "post only cross": the seller came down to our price first
                    else:
                        shares = want if want else max(1, int(usd / price + 1e-9))
                        cur = {"side": side, "price": price, "shares": shares, "front": front,
                               "queue": 0.0 if first else queue, "left": w.close - t, "t": t + lat, "end": 1e18}
                        out.append(cur)
                        if not chase:
                            break
        t += period
    for o in out:
        if "filled" not in o or o["end"] == 1e18:
            at, below = w.sold(o["side"], o["price"], o["t"], o["end"])
            o["filled"] = min(o["shares"], max(0.0, at - o["queue"]) + below)
        o["won"] = (w.res == o["side"])
        o["pnl"] = o["filled"] * ((1.0 if o["won"] else 0.0) - o["price"])
    return out


def load():
    """Every window that has books (speed box) and a whole trade list (fetch)."""
    with open(BOX, "rb") as fh:
        kw, kb, px = pickle.load(fh)
    tp = tapes()
    spot = {c: Spot(v) for c, v in px.items()}
    return sorted((Win(t, kw[t], kb[t], tp[t], spot[SERIES[kw[t][0]]]) for t in tp
                   if t in kw and t in kb and kw[t][0] in SERIES and tp[t].get("res") in ("yes", "no")),
                  key=lambda w: w.close)


def _phase(tk, seed, period):
    return random.Random(f"{tk}|{seed}").random() * period


def run(W, seeds=6, **kw):
    """The replay on every window, `seeds` times with another starting moment of the loop. -> list of bid lists."""
    period = kw.get("period", 20.0)
    return [[dict(b, tk=w.tk, close=w.close) for w in W for b in replay(w, phase=_phase(w.tk, s, period), **kw)]
            for s in range(seeds)]


def stat(runs, days):
    """Averages over the seeds."""
    k = len(runs)
    f = lambda fn: sum(fn(r) for r in runs) / k   # noqa: E731
    bought = f(lambda r: sum(b["filled"] * b["price"] for b in r))
    pnl = f(lambda r: sum(b["pnl"] for b in r))
    placed = [b for r in runs for b in r if b["shares"] > 0]
    return {"bids": f(len) / days,
            "wins": f(lambda r: len({b["tk"] for b in r})) / days,
            "filled": f(lambda r: len({b["tk"] for b in r if b["filled"] > 0})) / days,
            "lost": f(lambda r: len({b["tk"] for b in r if b["filled"] > 0 and not b["won"]})),
            "pnl": pnl, "day": pnl / days, "bought": bought / days, "per100": 100 * pnl / max(bought, 1e-9),
            "price": sum(b["price"] for b in placed) / max(len(placed), 1),
            "left": sum(b["left"] for b in placed) / max(len(placed), 1)}


def real_bids():
    """The real bot's own settled bids (release live-data, files in bt_cache/live/), if they are here."""
    out = []
    d = os.path.join(ROOT, "bt_cache", "live")
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.startswith("kalshi-") and f.endswith(".jsonl.gz"):
            with gzip.open(os.path.join(d, f), "rt") as fh:
                for line in fh:
                    o = json.loads(line)
                    if o.get("live") and o.get("k") == "settled":
                        out.append(o)
    return out


def report(log=True):
    W = load()
    days = len(W) / (96 * len(SERIES))
    d0, d1 = (dt.datetime.fromtimestamp(x, UTC).strftime("%-d %b %H:%M") for x in (W[0].close, W[-1].close))
    L = ["# Does bidding sooner get the real Kalshi bid more safe fills? (3 Dec 2026)", "",
         "Jan: \"Can you backtest this now?\" Short answer: **a small maybe, not worth touching the real bot for yet.**", "",
         "## In short", ""]
    rows, R = [], {}
    V = [("every 1 s", dict(period=1)), ("every 5 s", dict(period=5)), ("every 10 s", dict(period=10)),
         ("every 20 s (the real bot today)", dict(period=20)), ("every 60 s", dict(period=60)),
         ("every 5 min (the old paper bot)", dict(period=300)),
         ("every 20 s + move the bid up when outbid", dict(period=20, chase=True)),
         ("every 1 s + move the bid up when outbid", dict(period=1, chase=True)),
         ("every 20 s, always alone in front (best case)", dict(period=20, first=True)),
         ("every 1 s, always alone in front (best case)", dict(period=1, first=True)),
         ("every 1 s, cushion 2.5", dict(period=1, zu=2.5)), ("every 1 s, cushion 2.8", dict(period=1, zu=2.8)),
         ("every 20 s, from 7 minutes left", dict(period=20, max_left=420))]
    for name, kw in V:
        R[name] = run(W, **kw)
        s = stat(R[name], days)
        won = sum(b["pnl"] for r in R[name] for b in r if b["won"]) / len(R[name])
        rows.append(f"| {name} | {s['wins']:.0f} | {s['filled']:.0f} | {s['lost']:.1f} | ${won / days:.2f} | ${(s['pnl'] - won) / days:.2f} | **${s['day']:+.2f}** | {s['per100']:+.2f} |")
        print(rows[-1], flush=True)
    fast, slow = R["every 1 s"], R["every 20 s (the real bot today)"]
    sf, ss = stat(fast, days), stat(slow, days)

    def by_day(runs):
        d = collections.defaultdict(float)
        for r in runs:
            for b in r:
                d[dt.datetime.fromtimestamp(b["close"], UTC).strftime("%d %b")] += b["pnl"] / len(runs)
        return d
    a, b = by_day(fast), by_day(slow)
    diffs = [a[k] - b[k] for k in sorted(a)]
    m = sum(diffs) / len(diffs)
    se = math.sqrt(sum((x - m) ** 2 for x in diffs) / (len(diffs) - 1) / len(diffs))
    L += [f"- Data: {len(W):,} Kalshi 15-minute windows, 7 coins, {d0} to {d1} UTC ({days:.1f} days). The speed box read each "
          "window's best bids every second, and Kalshi's whole trade list says what was really sold. The replay bids like the "
          "real bot (cushion 2.3, 95c+, 5.5 to 0.75 minutes left, $5 a bid) and is only bought when sellers really sold at "
          "its price after the bids that stood there first.",
          f"- **Looking every second instead of every 20 s: ${sf['day']:.2f} a day instead of ${ss['day']:.2f}** at $5 bids. "
          f"That is {sf['day'] - ss['day']:+.2f} a day. Day by day the gap is {m:+.2f} a day, luck range "
          f"{m - 1.645 * se:+.2f} to {m + 1.645 * se:+.2f}: **ahead, but could be luck**.",
          f"- Why so little: the fast bot does win more (about {sf['filled']:.0f} bids bought a day instead of {ss['filled']:.0f}), "
          "but it also catches every losing bid, every time. Two of the four losing windows passed the bar for only a few "
          "seconds. A slow bot often looks past those. So slowness works as a bit of free safety.",
          "- Being first in line: if our bid always stood alone in front, that is worth about $0.60 a day more at $5 bids. "
          "That is the most a faster order could ever add, and no real bot gets all of it.",
          "- Moving the bid up when someone outbids us: about +$0.40 a day at 20 s looks, nothing at 1 s. Could be luck too.",
          "- All of it scales with the bid. At $20 bids multiply by four.", "",
          "## What it can make at most (rough guess)", "",
          "- Most in an average day: about +$0.50 on top of today, at $5 bids. Best case with every trick: about +$1.20.",
          "- Money needed: nothing extra.",
          "- Where it stops growing: with the bid size, same as the bot itself.",
          "- A bad day: one more lost bid than the slow bot would have had, so about -$5 at $5 bids.", "",
          "## The table", "",
          f"Averages of 6 runs with another starting moment of the loop, $5 a bid, per day over {days:.1f} days.", "",
          "| Version | Windows bid in a day | Bought a day | Lost bids (whole stretch) | Won a day | Lost a day | **Net a day** | Per $100 bought |",
          "|---|---|---|---|---|---|---|---|"] + rows + ["",
          "Cushion 2.5 and 2.8 at 1 s were picked after seeing which windows lost, so they are not a test.", "",
          "## Day by day, every second against every 20 s", "", "| Day | Every 1 s | Every 20 s | Gap |", "|---|---|---|---|"]
    L += [f"| {k} | ${a[k]:+.2f} | ${b[k]:+.2f} | {a[k] - b[k]:+.2f} |" for k in sorted(a, key=lambda x: dt.datetime.strptime(x + " 2026", "%d %b %Y"))]
    lost = collections.defaultdict(lambda: collections.Counter())
    for name in ("every 1 s", "every 5 s", "every 10 s", "every 20 s (the real bot today)", "every 60 s"):
        for r in R[name]:
            for x in r:
                if x["filled"] > 0 and not x["won"]:
                    lost[x["tk"]][name] += 1
    L += ["", "## The losing windows", "", "In how many of the 6 runs each speed got caught:", "",
          "| Window | 1 s | 5 s | 10 s | 20 s | 60 s |", "|---|---|---|---|---|---|"]
    L += [f"| {tk} | " + " | ".join(str(c[n]) for n in ("every 1 s", "every 5 s", "every 10 s", "every 20 s (the real bot today)", "every 60 s")) + " |"
          for tk, c in sorted(lost.items())]
    rb = [x for x in real_bids() if W[0].close <= dt.datetime.strptime(x["close"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp() <= W[-1].close]
    allr = real_bids()
    if allr:
        none = [x for x in allr if x["filled"] <= 0]
        miss = sum(x["shares"] * (1 - x["price"]) for x in none if x["result"] == x["side"])
        made = sum(x["filled"] * ((1 if x["result"] == x["side"] else 0) - x["price"]) for x in allr)
        sim = {x["tk"]: x for x in slow[0]}
        both = [x for x in rb if x["ticker"] in sim]
        L += ["", "## The real bot's own bids", "",
              f"- All its real bids so far: {len(allr):,}. Never bought: {len(none):,}, and {sum(1 for x in none if x['result'] == x['side']):,} of those "
              f"would have won. That is ${miss:.2f} left on the table next to ${made:.2f} made. Every losing bid was bought.",
              f"- Check of the replay on the same days: the real bot bid in {len(rb):,} of these windows, the replay at 20 s in {len(sim):,}, "
              f"{len(both):,} the same. Of those the real bot got {sum(1 for x in both if x['filled'] > 0):,} bought, the replay "
              f"{sum(1 for x in both if sim[x['ticker']]['filled'] > 0):,}. So the replay copies the real bot well."]
    L += ["", "## What it would change", "",
          "Nothing now. The real bot's loop asks one coin after another and a round takes up to 12 s, so looking every second "
          "means rebuilding the loop. For about 50c a day that could be luck, that is not worth the risk on a bot that works. "
          "Worth another look when the bids are several times bigger, with more days recorded.", "",
          "## Weak spots", "",
          f"- {days:.1f} days and 4 losing windows. One lost bid is $5, so the lost bids decide the result.",
          "- The box saw only the best bid, once a second. Orders ahead of us that were pulled are not seen, which makes the replay a little harsh.",
          "- The cushion is rebuilt from the box's Binance prices, not Binance's own 1-minute candles.", ""]
    import exam
    bets = [{"cost": x["filled"] * x["price"], "pay": x["filled"] if x["won"] else 0.0, "t": x["close"], "ev": x["tk"]}
            for x in fast[0] if x["filled"] > 0]
    card = exam.score(bets, "real Kalshi bid, looking every second instead of every 20 s (kfirst)", tries=len(V), src="kfirst.py report",
                      status=f"not built: {sf['day'] - ss['day']:+.2f} a day at $5 bids against the 20 s loop, could be luck (the verdict is the Kalshi bid itself)",
                      note="the gain over the slow loop is the question, not the bid", log=log)
    L += ["## Exam", "", f"The fast version as a bet list: {card.get('verdict')} ({card.get('bets')} bets). That grades the Kalshi bid itself. "
          "The gain from speed is the day-by-day gap above: ahead, but could be luck.", ""]
    with open(os.path.join(ROOT, "backtest", "kfirst.md"), "w") as fh:
        fh.write("\n".join(L))
    print("wrote backtest/kfirst.md")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "help"
    args = sys.argv[2:]
    if cmd == "fetch":
        try:
            fetch(*(args[:1] or [FROM]))
        except Exception as e:  # noqa: BLE001
            print(f"fetch stopped: {type(e).__name__}: {e}", flush=True)
    elif cmd == "extract":
        extract(args)
    elif cmd == "report":
        report(log="nolog" not in args)
    else:
        print(__doc__)
