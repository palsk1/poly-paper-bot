#!/usr/bin/env python3
"""Paper card: be the SELLER on Polymarket's Bitcoin 5-minute windows (Jan, 9 Dec 2026: "Yes to bitcoin").
PAPER ONLY. Listens only: it reads what the speed box (quoter/speedcheck.py on Jan's AWS box) already records and
uploads hourly to the release `speed-data`. No login, no key, no orders, nothing new runs on the box.

The rule is the one written down on 27 Nov and re-checked unchanged on 11 unseen days on 8 Dec
(backtest/maker5m_recheck.md, "Looks real" but 3 of 11 days carried it). Frozen here, do not tune it:
  - keep a 5-share waiting offer on both sides of the Up book (sell Up at the best ask = buy Down at 1 - ask,
    buy Up at the best bid), but only while that offer is at least 4c on the SAFE side of the fair price from
    Binance (sell at fair + 4c or more, buy at fair - 4c or less);
  - react 0.1 s after anything changes; stay out of the first 12 s and the last 20 s of every window;
  - small bank: at most 5 shares one way and 10 shares a side per window (about $20 out in a window, back every
    5 minutes);
  - every fill is held to the result; fills only from real trades after the shares in line ahead of us;
  - the seller pays no fee; Polymarket's seller reward is shown apart and NOT counted (small sellers may get none).
Each 5-minute window is one bet on the card. A second, slower copy (0.25 s) is scored too, as a warning light:
on the re-check the lead was about gone at 0.25 s.

The replay engine is maker5m.py (same code as the re-check). Days start 9 Dec 00:00 UTC (the day Jan said yes;
the re-check ended 8 Dec ~19:00 UTC). A day is scored once it is over, and scored again while the box still
re-uploads its file. State: state/btc5_seller.json. Dashboard card: dashboard.btc5_rows().

Twin card `btc5_avg` (Jan, 25 Dec 2026: "Both"): the same frozen rule on the same recordings, but its fair price knows
that the rounds end on a 60-second average (maker5m.window_fair_avg, backtest/btc5_avg.md). Days from 25 Dec, state
state/btc5_avg.json. btc5_seller itself is unchanged.

    python3 btc5seller.py paper        # score new / changed days (downloads ~100 MB a day from speed-data)
    python3 btc5seller.py show         # the card's numbers so far
    python3 btc5seller.py selftest     # offline checks of the rule on a made-up window
"""
import datetime as dt
import gzip
import json
import os
import pickle
import shutil
import sys
import tempfile
import time
import urllib.request

import maker5m

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "btc5_seller.json")
REPO = "palsk1/poly-paper-bot"
TWIN_STATE = os.path.join(HERE, "state", "btc5_avg.json")
TWIN_START = "20261225"     # the day Jan said yes; the idea was found on 9-23 Dec
TAG = "speed-data"
START_DAY = "20261209"
RULE = {"rule": "guard", "guard": 0.04, "size": 5.0, "cap": 5.0, "side_max": 10.0}
DELAY_MS = 100
SLOW_MS = 250
FIRST_S = 12
POT = 100.0
ROUND_BANK = 20.0     # the most the small-bank rule has out in one 5-minute round (5 + 10 shares, about $20)
UA = "poly-paper-bot (paper research)"

# the frozen re-check settings: out of the first 12 s, fee as charged (only moves the seller reward)
maker5m.FIRST_S = FIRST_S
maker5m._fe = "actual"


def _hdr(accept="application/vnd.github+json"):
    h = {"User-Agent": UA, "Accept": accept}
    tok = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or "").strip()
    if tok:
        h["Authorization"] = f"Bearer {tok}"
    return h


def assets():
    req = urllib.request.Request(f"https://api.github.com/repos/{REPO}/releases/tags/{TAG}", headers=_hdr())
    with urllib.request.urlopen(req, timeout=60) as r:
        rel = json.loads(r.read().decode("utf-8"))
    out = {}
    for a in rel.get("assets", []):
        n = a.get("name", "")
        if n.startswith("speed-") and n.endswith(".jsonl.gz"):
            out[n[6:14]] = a
    return out


def download(a, path):
    req = urllib.request.Request(f"https://api.github.com/repos/{REPO}/releases/assets/{a['id']}",
                                 headers=_hdr("application/octet-stream"))
    for i in range(3):
        try:
            with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as fh:
                shutil.copyfileobj(r, fh, 1 << 20)
            return True
        except Exception as e:
            print(f"btc5seller: download {a['name']} try {i + 1} failed ({e})", flush=True)
            time.sleep(10 * (i + 1))
    return False


# card -> state file, first day, fair price
CARDS = {"btc5_seller": (STATE, START_DAY, maker5m.window_fair),
         "btc5_avg": (TWIN_STATE, TWIN_START, maker5m.window_fair_avg)}


def score_day(d, day, fair=None):
    """One prepared day (maker5m.prep output) -> per-window rows [w, cost, pnl, reward, fills] at 0.1 s and the
    slow copy's totals at 0.25 s."""
    one = {day: d}
    fast = maker5m.run_all(one, DELAY_MS, RULE["rule"], fair=fair, **{k: v for k, v in RULE.items() if k != "rule"})
    slow = maker5m.run_all(one, SLOW_MS, RULE["rule"], fair=fair, **{k: v for k, v in RULE.items() if k != "rule"})
    rows = []
    for x in fast:
        f = x["fills"]
        c = sum(y["cost"] for y in f)
        p = sum(y["pay"] for y in f)
        rows.append([x["w"], round(c, 4), round(p - c, 4), round(sum(y["rebate"] for y in f), 4), len(f)])
    sc = sum(y["cost"] for x in slow for y in x["fills"])
    sp = sum(y["pay"] for x in slow for y in x["fills"])
    return {"windows": len(rows), "rows": rows, "slow": {"cost": round(sc, 2), "pnl": round(sp - sc, 2)}}


def load(card="btc5_seller"):
    path, start, _ = CARDS[card]
    try:
        with open(path) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {"start": start, "rule": RULE, "delay_ms": DELAY_MS, "days": {}}


def save(st, card="btc5_seller"):
    path = CARDS[card][0]
    st["updated"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(st, fh, separators=(",", ":"))
    os.replace(tmp, path)


def paper(max_days=4):
    sts = {c: load(c) for c in CARDS}
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d")
    try:
        al = assets()
    except Exception as e:
        print(f"btc5seller: release list not read ({e}); card unchanged")
        return

    def due(c, d):
        return CARDS[c][1] <= d < today and (sts[c]["days"].get(d) or {}).get("asset_updated") != al[d].get("updated_at")
    todo = [d for d in sorted(al) if any(due(c, d) for c in CARDS)]
    todo = todo[-max_days:]
    if not todo:
        print("btc5seller: nothing new")
        return
    work = tempfile.mkdtemp(prefix="btc5_")
    maker5m.CACHE = work
    try:
        for day in todo:
            a = al[day]
            raw = os.path.join(work, a["name"])
            t0 = time.time()
            if not download(a, raw):
                continue
            maker5m.prep([raw])
            os.remove(raw)
            pk = os.path.join(work, f"{day}.pkl.gz")
            with gzip.open(pk, "rb") as fh:
                d = pickle.load(fh)
            os.remove(pk)
            for c, st in sts.items():
                if not due(c, day):
                    continue
                res = score_day(d, day, CARDS[c][2])
                res["asset_updated"] = a.get("updated_at")
                res["scored"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                st["days"][day] = res
                save(st, c)       # day by day, so a timeout keeps what was done
                pnl = sum(r[2] for r in res["rows"])
                print(f"{c}: {day} {res['windows']} windows, P&L ${pnl:+.2f}, slow copy ${res['slow']['pnl']:+.2f} "
                      f"({time.time() - t0:.0f} s)", flush=True)
    finally:
        shutil.rmtree(work, ignore_errors=True)


def coins(coin, first, last, keep=None):
    """Research (13 Dec): the frozen rule, unchanged, on another coin's 5-minute windows (eth / sol) or on any days,
    from the speed box's recordings. Prints a line a day; saves the per-window rows to bt_cache/seller5/<coin>.json."""
    import maker5m as M
    os.environ["MAKER5M_COIN"] = coin
    out_p = os.path.join(HERE, "bt_cache", "seller5", f"{coin}.json")
    os.makedirs(os.path.dirname(out_p), exist_ok=True)
    try:
        with open(out_p) as fh:
            done = json.load(fh)
    except (OSError, ValueError):
        done = {}
    al = assets()
    work = keep or tempfile.mkdtemp(prefix="seller5_")
    M.CACHE = work
    for day in sorted(al):
        if not first <= day <= last or day in done:
            continue
        raw = os.path.join(work, al[day]["name"])
        if not os.path.exists(raw) and not download(al[day], raw):
            continue
        M.prep([raw])
        pk = os.path.join(work, f"{day}.pkl.gz")
        with gzip.open(pk, "rb") as fh:
            d = pickle.load(fh)
        os.remove(pk)
        res = score_day(d, day)
        done[day] = res
        with open(out_p, "w") as fh:
            json.dump(done, fh)
        c = sum(r[1] for r in res["rows"])
        p = sum(r[2] for r in res["rows"])
        print(f"{coin} {day}: {res['windows']} windows, ${p:+.2f} on ${c:.0f} ({100 * p / c if c else 0:+.2f} per $100), "
              f"0.25 s copy ${res['slow']['pnl']:+.2f}", flush=True)
    return done


def bets(st=None):
    """Finished bets for the card: one per window that really traded, [(end time s, cost, pnl)], oldest first."""
    st = st or load()
    out = []
    for day in sorted(st.get("days", {})):
        for w, c, p, rb, n in st["days"][day]["rows"]:
            if c > 0:
                out.append((w + maker5m.WIN, c, p))
    return sorted(out)


def totals(st=None):
    st = st or load()
    days = st.get("days", {})
    rows = [r for d in days.values() for r in d["rows"]]
    cost = sum(r[1] for r in rows)
    pnl = sum(r[2] for r in rows)
    byday = {d: sum(r[2] for r in v["rows"]) for d, v in sorted(days.items())}
    sc = sum(v["slow"]["cost"] for v in days.values())
    sp = sum(v["slow"]["pnl"] for v in days.values())
    return {"days": len(days), "windows": len(rows), "active": sum(1 for r in rows if r[1] > 0),
            "fills": sum(r[4] for r in rows), "cost": cost, "pnl": pnl, "reward": sum(r[3] for r in rows),
            "per100": 100 * pnl / cost if cost else 0.0, "byday": byday,
            "max_out": max((r[1] for r in rows), default=0.0), "worst_day": min(byday.values(), default=0.0),
            "slow_pnl": sp, "slow_per100": 100 * sp / sc if sc else 0.0}


def show(card="btc5_seller"):
    t = totals(load(card))
    print(f"== {card}")
    print(f"{t['days']} days, {t['windows']} windows ({t['active']} traded), {t['fills']} fills")
    print(f"P&L ${t['pnl']:+.2f} on ${t['cost']:.2f} tied up in all = ${t['per100']:+.2f} per $100; "
          f"seller reward not counted ${t['reward']:.2f}")
    print(f"slow copy (0.25 s): ${t['slow_pnl']:+.2f} (${t['slow_per100']:+.2f} per $100)")
    for d, p in t["byday"].items():
        print(f"  {d}  ${p:+.2f}")


def selftest():
    """A made-up window: Bitcoin flat (fair Up = 50c), book 40c bid / 60c ask. Both offers are 10c on the safe
    side, so the rule joins both. A buyer takes 100 Up at 60c after the 5 shares ahead of us: we sell 5 Up at 60c
    (= buy 5 Down at 40c, $2.00). Down wins: +$3.00. Then a window where the ask is 52c (only 2c above fair): no
    offer on that side, so the same buyer fills nothing there."""
    ok = True
    w = 1_800_000_000
    import math
    bn = [((w - 905) * 1000 + i * 1000, 100000.0 * (1 + 0.0005 * math.sin(i / 7.0))) for i in range(906)]
    bn += [((w + i) * 1000, bn[-1][1]) for i in range(1, 300)]     # flat inside the window: fair Up stays 50c
    bn_t = [x[0] for x in bn]
    bn_p = [x[1] for x in bn]
    fu = maker5m.window_fair(bn_t, bn_p, w)
    f0 = fu((w + 60) * 1000)
    ok &= fu is not None and abs(f0 - 0.5) < 0.05
    kw = {k: v for k, v in RULE.items() if k != "rule"}

    def run(ask):
        win = {"bk": [((w + 20) * 1000, 0.40, 50.0, ask, 5.0)],
                "tr": [((w + 30) * 1000 + maker5m.FEED_LAG, "a", ask, 100.0)]}
        return maker5m.replay(win, w, False, fu, bn_t, bn_p, delay=DELAY_MS, rule=RULE["rule"], **kw)
    f = run(0.60)
    ok &= len(f) == 1 and f[0]["sd"] == "a" and abs(f[0]["sh"] - 5) < 1e-9
    ok &= abs(f[0]["cost"] - 2.0) < 1e-9 and abs(f[0]["pay"] - 5.0) < 1e-9
    ok &= run(0.52) == []
    # inside the first 12 s nothing happens
    win = {"bk": [((w + 2) * 1000, 0.40, 50.0, 0.60, 5.0)], "tr": [((w + 5) * 1000 + maker5m.FEED_LAG, "a", 0.60, 100.0)]}
    ok &= maker5m.replay(win, w, False, fu, bn_t, bn_p, delay=DELAY_MS, rule=RULE["rule"], **kw) == []
    # cap: one way at most 5 shares a window
    win = {"bk": [((w + 20) * 1000, 0.40, 50.0, 0.60, 0.0)],
           "tr": [((w + 30 + i) * 1000 + maker5m.FEED_LAG, "a", 0.60, 100.0) for i in range(5)]}
    f = maker5m.replay(win, w, False, fu, bn_t, bn_p, delay=DELAY_MS, rule=RULE["rule"], **kw)
    ok &= abs(sum(x["sh"] for x in f) - 5) < 1e-9
    # the 60-second-average fair price: flat = 50c; a jump in the last 10 s moves it far less than the old fair price
    # (made-up prices again, but flat already in the minute before the start, which is what the average starts from)
    flat = [(t, p if t < (w - 60) * 1000 else 100000.0) for t, p in bn]
    fa = maker5m.window_fair_avg([x[0] for x in flat], [x[1] for x in flat], w)
    ok &= fa is not None and abs(fa((w + 60) * 1000) - 0.5) < 0.05
    b2 = [(t, p + (40.0 if t >= (w + 240) * 1000 else 0.0) - (60.0 if t >= (w + 290) * 1000 else 0.0)) for t, p in flat]
    t2, p2 = [x[0] for x in b2], [x[1] for x in b2]
    r = (w + 291) * 1000            # 50 s at +$40, then below the start: the average is still above it
    ok &= maker5m.window_fair_avg(t2, p2, w)(r) > 0.95 and maker5m.window_fair(t2, p2, w)(r) < 0.5
    # it must not peek: prices after r change nothing
    cut = [x for x in b2 if x[0] <= (w + 270) * 1000]
    q = (w + 270) * 1000
    ok &= abs(maker5m.window_fair_avg([x[0] for x in cut], [x[1] for x in cut], w)(q) - maker5m.window_fair_avg(t2, p2, w)(q)) < 1e-12
    # totals / bets on a tiny state
    st = {"days": {"20261209": {"rows": [[w, 2.0, 3.0, 0.01, 1], [w + 300, 0.0, 0.0, 0.0, 0]],
                                "slow": {"cost": 2.0, "pnl": -1.0}}}}
    t = totals(st)
    ok &= t["active"] == 1 and abs(t["per100"] - 150.0) < 1e-9 and bets(st) == [(w + 300, 2.0, 3.0)]
    print("btc5seller selftest", "OK" if ok else "FAILED")
    return ok


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    if cmd == "paper":
        paper()
    elif cmd == "coins":       # research: python3 btc5seller.py coins eth 20261125 20261212 [folder with the raw files]
        coins(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else None)
    elif cmd == "selftest":
        sys.exit(0 if selftest() else 1)
    else:
        for card in CARDS:
            show(card)
