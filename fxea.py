#!/usr/bin/env python3
"""Open-source forex robots, re-tested on our own prices (18 Dec 2026, Jan: "backtest them").

Jan sent github.com/ea-forexlab/open-source-forex-ea. It holds ONE robot (MetaTrader 5, MIT): "ForexLAB TokyoFix
USDJPY" v1.10. Read without running it. Its rule, from the .mq5 source and its settings file:
  * days: the 5th, 10th, 15th, 20th, 25th, 30th and the last day of the month (Tokyo date), Mon-Fri only, never moved
    (the "gotobi" days, when Japanese firms settle bills and buy dollars at the 9:55 Tokyo fix = 00:55 UTC);
  * sell USD/JPY at the first moment 00:55-01:10 UTC with a gap (spread) of at most 2 pips;
  * close at 02:00 UTC, or earlier at a stop 15 pips above the entry;
  * size: 0.5 in 100 of the account lost if the stop is hit.
The repo shows one run: 2022-2026, 264 trades, +$401 (account size not shown), no commission, no unseen years.

This file rebuilds it on Dukascopy's free 1-minute bid AND ask prices (no key) from 2010, so 2010-2021 are years the
robot never saw. Costs: Dukascopy's own bid/ask gap, plus a version with 1 pip more (a small retail account's gap +
commission). Also: the same trade on every other weekday (is it the day or just the hour?), and whether the gotobi
move tilts Kalshi's 15-minute USD/JPY rounds.

PAPER RESEARCH ONLY. Reads public prices, never trades.

    python3 fxea.py fetch 2010 2017     # probe nfx_fxea_fetch_2010_2017: 00:00-04:00 UTC minutes, bid+ask -> bt_cache/nf/fxea/
    python3 fxea.py run                 # report -> backtest/fxea.md
"""
import calendar
import datetime as dt
import gzip
import json
import lzma
import math
import os
import struct
import sys
import time
import urllib.request

UTC = dt.timezone.utc
ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, "bt_cache", "nf", "fxea")
DUKA = "https://datafeed.dukascopy.com/datafeed/{sym}/{y}/{m:02d}/{d:02d}/{side}_candles_min_1.bi5"
SYM = "USDJPY"
PT = 0.001            # Dukascopy's USDJPY point
PIP = 0.01
KEEP = 240            # minutes kept a day: 00:00-03:59 UTC
T_GO = time.time()


def duka(side, day):
    """One UTC day of 1-minute candles, first KEEP minutes: list of [o,h,l,c] in yen or None. None = failed, [] = no data."""
    d = dt.datetime.fromtimestamp(day, UTC)
    url = DUKA.format(sym=SYM, y=d.year, m=d.month - 1, d=d.day, side=side)
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return []
            time.sleep(2 + 3 * i)
        except Exception:
            time.sleep(2 + 3 * i)
    else:
        return None
    if not raw:
        return []
    try:
        data = lzma.decompress(raw)
    except Exception:
        return []
    out = [None] * KEEP
    for j in range(0, len(data) - 23, 24):
        t, o, c, lo, hi, v = struct.unpack(">5if", data[j:j + 24])
        k = t // 60
        if 0 <= k < KEEP:
            out[k] = [round(o * PT, 3), round(hi * PT, 3), round(lo * PT, 3), round(c * PT, 3)]
    return out


def path(year):
    return os.path.join(CACHE, f"usdjpy_{year}.json.gz")


def load_year(year):
    p = path(year)
    return json.load(gzip.open(p, "rt")) if os.path.exists(p) else {}


def fetch(y0="2010", y1=None):
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(CACHE, exist_ok=True)
    y0 = int(y0)
    y1 = int(y1 or y0)
    today = dt.date.today()
    for y in range(y0, y1 + 1):
        have = load_year(y)
        days = []
        d = dt.date(y, 1, 1)
        while d.year == y and d < today:
            if d.weekday() < 5 and d.isoformat() not in have:
                days.append(d)
            d += dt.timedelta(days=1)
        t0, bad = time.time(), 0

        def one(d):
            ts = int(dt.datetime(d.year, d.month, d.day, tzinfo=UTC).timestamp())
            return d, duka("BID", ts), duka("ASK", ts)
        with ThreadPoolExecutor(8) as ex:
            for d, b, a in ex.map(one, days):
                if b is None or a is None:
                    bad += 1
                elif b and a:
                    have[d.isoformat()] = {"b": b, "a": a}
        json.dump(have, gzip.open(path(y), "wt"))
        print(f"{y}: {len(have)} days kept, {bad} failed ({time.time() - t0:.0f}s)", flush=True)
        if time.time() - T_GO > 240 * 60:
            print("time budget used up; run again to continue", flush=True)
            break


# ---------------------------------------------------------------- the robot's rule

def gotobi(d):
    """The robot's day rule (Tokyo date = UTC date at 00:55 UTC)."""
    if d.weekday() >= 5:
        return False
    return d.day in (5, 10, 15, 20, 25, 30) or d.day == calendar.monthrange(d.year, d.month)[1]


def trade(day, enter=55, leave=120, stop=15.0, extra=0.0, side=-1, maxgap=2.0):
    """One trade on one day's minutes. side -1 = sell USD/JPY (the robot). Returns pips after costs or None.
    Entry at the first minute start in [enter, enter+15] with a gap <= maxgap: a sale fills at the bid, a buy at the
    ask (the close of the minute before = the price at that minute's start). Exit: at the stop (checked on each
    minute's ask high for a sale / bid low for a buy) or at `leave` (minute start). extra = pips of extra cost."""
    b, a = day["b"], day["a"]
    ent = None
    for m in range(enter, enter + 16):
        pb, pa = b[m - 1], a[m - 1]
        if pb is None or pa is None:
            continue
        if (pa[3] - pb[3]) / PIP <= maxgap:
            ent = m
            px = pb[3] if side < 0 else pa[3]
            break
    if ent is None:
        return None
    sl = px - side * stop * PIP
    for m in range(ent, leave):
        if side < 0:
            if a[m] is not None and a[m][1] >= sl:
                return -stop - extra
        else:
            if b[m] is not None and b[m][2] <= sl:
                return -stop - extra
    xb, xa = b[leave - 1], a[leave - 1]
    if xb is None or xa is None:
        for k in range(leave - 2, leave - 6, -1):
            if b[k] is not None and a[k] is not None:
                xb, xa = b[k], a[k]
                break
        else:
            return None
    out = xa[3] if side < 0 else xb[3]
    return side * (out - px) / PIP - extra


def load_all():
    D = {}
    for y in range(2008, dt.date.today().year + 1):
        for k, v in load_year(y).items():
            D[dt.date.fromisoformat(k)] = v
    return D


def mid(day, m):
    """Middle price at the start of minute m (close of minute m-1)."""
    b, a = day["b"][m - 1], day["a"][m - 1]
    return None if b is None or a is None else (b[3] + a[3]) / 2


def report(arg=None):
    sys.path.insert(0, ROOT)
    import exam
    D = load_all()
    if not D:
        print("no data: python3 store.py pull bt_cache/nf/fxea")
        return
    L = []

    def P(s=""):
        print(s, flush=True)
        L.append(s)
    days = sorted(D)
    P(f"Data: Dukascopy USD/JPY 1-minute bid + ask, {days[0]} to {days[-1]}, {len(days):,} weekdays "
      f"({sum(gotobi(d) for d in days)} robot days).\n")

    def rows(sel, **kw):
        out = []
        for d in days:
            if sel(d):
                r = trade(D[d], **kw)
                if r is not None:
                    out.append((d, r))
        return out

    def line(name, rs):
        n = len(rs)
        if not n:
            return f"| {name} | 0 | - | - | - |"
        s = sum(r for _, r in rs)
        sd = statistics_sd([r for _, r in rs])
        w = sum(r > 0 for _, r in rs)
        return f"| {name} | {n} | {s / n:+.2f} | {s:+.0f} | {w / n * 100:.0f} in 100 | {s / n / (sd / math.sqrt(n)) if sd else 0:+.1f} |"

    head = "| Years | Trades | Pips a trade | Pips in total | Winners | Luck score (2+ = hard to get by luck) |\n|---|---|---|---|---|---|"
    seen = lambda d: d.year >= 2022
    for extra, label in ((0.0, "Dukascopy's own bid/ask gap, no commission (like the robot's own test)"),
                         (1.0, "plus 1 pip more a trade (what a small retail account really pays: wider gap or commission)")):
        P(f"### The robot exactly, {label}\n")
        P(head)
        R = rows(gotobi, extra=extra)
        P(line("2010-2021 (never seen by the robot)", [x for x in R if not seen(x[0])]))
        P(line("2022-2026 (the years it was shown on)", [x for x in R if seen(x[0])]))
        P(line("all", R))
        P("")
    P("### Year by year (own gap, no commission)\n")
    P("| Year | Robot days: trades / pips | Every other weekday, same trade: trades / pips a trade |\n|---|---|---|")
    R = rows(gotobi)
    C = rows(lambda d: not gotobi(d))
    for y in sorted({d.year for d in days}):
        g = [r for d, r in R if d.year == y]
        c = [r for d, r in C if d.year == y]
        P(f"| {y} | {len(g)} / {sum(g):+.0f} ({sum(g) / max(1, len(g)):+.2f} a trade) | {len(c)} / {sum(c) / max(1, len(c)):+.2f} |")
    P("")
    P("### Is it the day, or just the hour? Same sale on every non-robot weekday\n")
    P("Both rows of each pair at the same cost (Dukascopy's own gap, no commission).\n")
    P(head)
    P(line("2010-2021 robot days", [x for x in R if not seen(x[0])]))
    P(line("2010-2021 other weekdays", [x for x in C if not seen(x[0])]))
    P(line("2022-2026 robot days", [x for x in R if seen(x[0])]))
    P(line("2022-2026 other weekdays", [x for x in C if seen(x[0])]))
    yb = sum(1 for y in sorted({d.year for d in days})
             if avg([r for d, r in R if d.year == y]) > avg([r for d, r in C if d.year == y]))
    P(f"\nRobot days beat the other weekdays in {yb} of {len({d.year for d in days})} years.")
    P("")

    # the gotobi move itself: middle price from 00:00 to 00:55 and 00:55 to 02:00, in pips
    P("### The gotobi move itself (middle price, pips; no costs)\n")
    P("| Years | Days | 00:00 -> 00:55 UTC (before the fix) | 00:55 -> 02:00 (the robot's hour) | Other weekdays 00:00->00:55 | Other weekdays 00:55->02:00 |\n|---|---|---|---|---|---|")

    def mv(sel, a, b):
        v = [(mid(D[d], b) - mid(D[d], a)) / PIP for d in days if sel(d) and mid(D[d], a) and mid(D[d], b)]
        return v
    for lab, f in (("2010-2015", lambda d: d.year <= 2015), ("2016-2021", lambda d: 2016 <= d.year <= 2021),
                   ("2022-2026", seen)):
        g1, g2 = mv(lambda d: f(d) and gotobi(d), 1, 55), mv(lambda d: f(d) and gotobi(d), 55, 120)
        o1, o2 = mv(lambda d: f(d) and not gotobi(d), 1, 55), mv(lambda d: f(d) and not gotobi(d), 55, 120)
        P(f"| {lab} | {len(g1)} | {avg(g1):+.2f} | {avg(g2):+.2f} | {avg(o1):+.2f} | {avg(o2):+.2f} |")
    P("")

    # settings around the robot's (backward look): stop, exit hour. Counted as tries.
    P("### Nearby settings (found by looking, all years, own gap + 1 pip)\n")
    P("| Stop | Exit | Trades | Pips a trade 2010-2021 | Pips a trade 2022-2026 |\n|---|---|---|---|---|")
    tries = 0
    for stop in (10, 15, 25, 1000):
        for leave in (90, 120, 180):
            tries += 1
            r = rows(gotobi, stop=stop, leave=leave, extra=1.0)
            a = [x for d, x in r if not seen(d)]
            b = [x for d, x in r if seen(d)]
            P(f"| {stop if stop < 1000 else 'none'} pips | {leave // 60:02d}:{leave % 60:02d} | {len(r)} | {avg(a):+.2f} | {avg(b):+.2f} |")
    # the classic pre-fix version: buy 00:00, sell 00:55
    pre = rows(gotobi, enter=1, leave=55, stop=1000, extra=1.0, side=1)
    tries += 1
    P(f"\nBuy at 00:00, sell at the 00:55 fix (the textbook gotobi trade), own gap + 1 pip: "
      f"2010-2021 {avg([x for d, x in pre if not seen(d)]):+.2f} pips a trade, 2022-2026 {avg([x for d, x in pre if seen(d)]):+.2f} "
      f"({len(pre)} trades).\n")

    # money on a $300 pot. 0.01 lot = 1,000 dollars of USD/JPY: 1 pip = 10 yen ~ $0.067 at 150.
    usd_pip = 10 / 150.0
    R1 = rows(gotobi, extra=1.0)
    yrs = (days[-1] - days[0]).days / 365.25
    tot = sum(r for _, r in R1)
    P("### On a $300 pot\n")
    P(f"The robot risks 0.5 in 100 of the account per trade: $1.50 on a $300 pot. The smallest forex trade (0.01 lot) "
      f"already risks about ${15 * usd_pip:.2f} at the 15-pip stop, so a $300 pot trades 0.01 lot. "
      f"At 0.01 lot one pip is about ${usd_pip:.3f}. Over {yrs:.1f} years with 1 pip of real cost: "
      f"{tot:+.0f} pips = about ${tot * usd_pip:+.2f} in total, ${tot * usd_pip / yrs:+.2f} a year.\n")

    # exam: each trade = $15 risked (15 pips at $1 a pip), back = 15 + pips
    def bets(rs):
        return [{"ev": d.isoformat(), "t": int(dt.datetime(d.year, d.month, d.day, 1, tzinfo=UTC).timestamp()),
                 "cost": 15.0, "pay": max(0.0, 15.0 + r), "sh": 0} for d, r in rs]
    P("### Exam (per $100 risked at the stop, 1 pip of real cost, only the years the robot never saw)\n")
    card = exam.score(bets([x for x in R1 if not seen(x[0])]), "fxea: TokyoFix USDJPY robot, unseen 2010-2021", tries=tries,
                      src="fxea.py", note="ea-forexlab open-source-forex-ea, Dukascopy bid/ask +1 pip", quiet=True)
    P(f"Verdict: **{card['verdict']}**; per $100 risked: {card.get('per100')}; trades {card['bets']}.")
    card2 = exam.score(bets([x for x in R1 if seen(x[0])]), "fxea: TokyoFix USDJPY robot, its own 2022-2026", tries=tries,
                       src="fxea.py", note="the years the robot was shown on", quiet=True, log=False)
    P(f"Its own years 2022-2026 for comparison: **{card2['verdict']}**; per $100 risked: {card2.get('per100')}.\n")

    # Kalshi: do 15-minute USD/JPY rounds between 01:00 and 02:00 UTC end lower more often on robot days?
    P("### Does it help the Kalshi fx rounds?\n")
    P("Made-up 15-minute USD/JPY rounds (Kalshi style: start price at :00/:15/:30/:45, settles on the price at the end).\n")
    P("| Round (UTC) | Robot days: ended lower, per 100 (rounds) | Other weekdays: ended lower, per 100 | Robot days 2022-2026 |\n|---|---|---|---|")
    for st in (45, 60, 75, 90, 105):
        def dn(sel):
            v = [mid(D[d], st + 15) < mid(D[d], st) for d in days if sel(d) and mid(D[d], st) and mid(D[d], st + 15)
                 and mid(D[d], st + 15) != mid(D[d], st)]
            return f"{sum(v) / max(1, len(v)) * 100:.0f} ({len(v)})"
        P(f"| {st // 60:02d}:{st % 60:02d}-{(st + 15) // 60:02d}:{(st + 15) % 60:02d} | {dn(gotobi)} | {dn(lambda d: not gotobi(d))} | "
          f"{dn(lambda d: gotobi(d) and seen(d))} |")
    P("")
    kalshi_check(P)
    out = os.path.join(ROOT, "backtest", "fxea.md")
    keep = ""
    if os.path.exists(out):
        txt = open(out).read()
        if "<!-- tables -->" in txt:
            keep = txt.split("<!-- tables -->")[0]
    open(out, "w").write((keep or "# Open-source forex robot (TokyoFix USD/JPY), re-tested\n\n") + "<!-- tables -->\n\n" + "\n".join(L) + "\n")
    print(f"wrote {out}")


def kalshi_check(P):
    """Kalshi's real USD/JPY 15-minute rounds (k15x store, Sep-Nov 2026): buy No ("ends lower") at the first minute's
    real price + fee, rounds starting 00:45-01:45 UTC on weekdays. Does Kalshi already price the Tokyo-morning dip?"""
    import calendar as cal
    pm = os.path.join(ROOT, "bt_cache", "nf", "k15x", "markets_KXUSDJPY15M.json.gz")
    pc = os.path.join(ROOT, "bt_cache", "nf", "k15x", "candles_KXUSDJPY15M.json.gz")
    if not (os.path.exists(pm) and os.path.exists(pc)):
        P("(Kalshi check skipped: python3 store.py pull bt_cache/nf/k15x)")
        return
    ms = json.load(gzip.open(pm, "rt"))
    cs = json.load(gzip.open(pc, "rt"))
    fee = lambda p: math.ceil(0.07 * 100 * p * (1 - p)) / 100
    days = sorted({dt.datetime.fromtimestamp(m["open"], UTC).date() for m in ms})
    P(f"Kalshi's real USD/JPY rounds, {days[0]} to {days[-1]}: buy No (\"ends lower\") in the round's first minute at the real "
      f"price + fee (books with a gap over 10c skipped).\n")
    P("| Round (UTC) | Days | Rounds | No won, per 100 | Average No price | P&L per $100 | Robot days: rounds / No won / P&L per $100 |\n|---|---|---|---|---|---|---|")
    for hm in ((0, 45), (1, 0), (1, 15), (1, 30), (1, 45)):
        res = {"all": [], "g": []}
        for m in ms:
            o = dt.datetime.fromtimestamp(m["open"], UTC)
            if (o.hour, o.minute) != hm or o.weekday() > 4 or m.get("res") not in ("yes", "no"):
                continue
            c = cs.get(m["t"])
            if not c or c[0][1] is None or c[0][2] is None or c[0][2] - c[0][1] > 0.1:
                continue
            p = 1 - c[0][1]
            x = (m["res"] == "no", p, p + fee(p))
            res["all"].append(x)
            if gotobi(o.date()):
                res["g"].append(x)

        def s(v):
            return sum(w for w, _, _ in v), sum(w - c for w, _, c in v) / max(1e-9, sum(c for _, _, c in v)) * 100
        a, g = res["all"], res["g"]
        wa, pa = s(a)
        wg, pg = s(g)
        P(f"| {hm[0]:02d}:{hm[1]:02d} | all weekdays | {len(a)} | {wa / max(1, len(a)) * 100:.0f} | {sum(p for _, p, _ in a) / max(1, len(a)) * 100:.0f}c | "
          f"{pa:+.1f} | {len(g)} / {wg} / {pg:+.1f} |")
    P("")


def avg(v):
    return sum(v) / len(v) if v else float("nan")


def statistics_sd(v):
    if len(v) < 2:
        return 0.0
    m = sum(v) / len(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


def selftest(arg=None):
    # fake day: flat 150.000 bid / 150.005 ask, falls 10 pips from 01:00
    b = [[150.0, 150.0, 150.0, 150.0] for _ in range(KEEP)]
    a = [[150.005, 150.005, 150.005, 150.005] for _ in range(KEEP)]
    for m in range(60, KEEP):
        b[m] = [149.9] * 4
        a[m] = [149.905] * 4
    r = trade({"b": b, "a": a})
    assert abs(r - 9.5) < 1e-6, r          # sold 150.000, bought back 149.905
    a2 = [x[:] for x in a]
    a2[70] = [150.2, 150.2, 150.2, 150.2]
    assert trade({"b": b, "a": a2}) == -15.0
    assert gotobi(dt.date(2026, 12, 15)) and not gotobi(dt.date(2026, 12, 16)) and gotobi(dt.date(2026, 11, 30))
    assert not gotobi(dt.date(2026, 12, 5))   # Saturday
    print("selftest ok")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    {"fetch": fetch, "run": report, "report": report, "selftest": selftest}[cmd](*sys.argv[2:])
