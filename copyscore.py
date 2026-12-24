#!/usr/bin/env python3
"""Paper card `copy_fast`: copy ZaiZoiBele's bets as fast as a small bot can (Jan, 24 Dec 2026: "Go").

quoter/copywatch.py listens on Jan's combo box and writes down each of the wallet's bets and the offers that were really
left (release `copy-data`). Here, once a day, those become paper bets. No key, no orders.

THE RULE (written down before the first bet, don't change it: that resets the test)
  - copy every bet the listener calls a `sig`: $100+ bought on one side within 5 seconds, at most one per side per 5 minutes
  - our order lands 0.15 s after we heard of it, plus the time Polymarket itself holds a bet in that market
  - buy $10 from the offers really standing there, never more than 1c above the wallet's own price
    (at least 5 shares; if less than that is left, no bet)
  - pay Polymarket's fee, hold to the end. All copies in one game count as one bet
Shown beside it, not counted: the same at any price, the same one second slower, and the wallet's own price.
First look about two weeks after the start; before that it is luck.

    python3 copyscore.py paper       # score new days and new results (daily.yml)
    python3 copyscore.py show        # the numbers so far, and how fast we heard
    python3 copyscore.py selftest    # offline
"""
import datetime as dt
import gzip
import json
import os
import shutil
import sys
import tempfile
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state", "copy_fast.json")
REPO, TAG = "palsk1/poly-paper-bot", "copy-data"
STAKE, POT, OVER, TRIP_MS, MIN_SH = 10.0, 200.0, 0.01, 150, 5
VERSIONS = {"rule": (TRIP_MS, OVER), "any": (TRIP_MS, None), "slow": (TRIP_MS + 1000, OVER)}


def load():
    try:
        with open(STATE) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"days": {}, "sigs": {}}


def save(st):
    st["updated"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(STATE + ".tmp", "w") as f:
        json.dump(st, f, separators=(",", ":"))
    os.replace(STATE + ".tmp", STATE)


def buy(asks, limit=None, stake=STAKE):
    """walk the offers for `stake` dollars: (average price, shares) or None when under 5 shares can be had"""
    left, sh, usd = stake, 0.0, 0.0
    for p, z in asks:
        if left <= 1e-9 or p >= 1 or (limit is not None and p > limit + 1e-9):
            break
        n = min(z, left / p)
        sh, usd, left = sh + n, usd + n * p, left - n * p
    return (round(usd / sh, 4), round(sh, 2)) if sh >= MIN_SH else None


def offers_at(bk, t):
    """the offers standing at time t: the last ones written by then (the listener writes every change); None if unknown"""
    old = [a for r, a in bk if r <= t]
    if old:
        return old[-1]
    return next((a for r, a in bk if r <= t + 2000), None)       # a market we first had to look up: first offers we saw


def score_lines(lines):
    """one or more day files -> {id: signal with what each version bought}"""
    mk, bk, sig = {}, {}, []
    for ln in lines:
        try:
            x = json.loads(ln)
        except ValueError:
            continue                                             # a line cut off by a restart
        k = x.get("k")
        if k == "mk":
            mk[x["t"]] = x
        elif k == "bk":
            bk.setdefault(x["t"], []).append((x["r"], x["a"]))
        elif k == "sig":
            sig.append(x)
    out = {}
    for s in sig:
        m = mk.get(s["t"]) or {}
        b = [q for q in bk.get(s["t"]) or [] if q[0] >= s["r"] - 10_000]       # nothing left over from an earlier bet
        hold = 1000 * float(m.get("delay") or 0)
        e = {"r": s["r"], "slug": m.get("s"), "ev": m.get("ev") or m.get("s"), "q": m.get("q"), "o": m.get("o"), "fee": m.get("fee"),
             "hold": hold / 1000, "p": s["p"], "u": s["u"], "tk": s["tk"], "lag": s["r"] - s["bt"] if s.get("bt") else None,
             "match": s["r"] - s["m"] if s.get("m") else None}
        for v, (ms, over) in VERSIONS.items():
            a = offers_at(b, s["r"] + ms + hold)
            e[v] = buy(a, None if over is None else s["p"] + over) if a else None
        a = offers_at(b, s["r"] + TRIP_MS + hold)
        e["best"] = a[0][0] if a else None                       # cheapest offer left when our order lands
        out[f"{s['r']}-{s['t'][-8:]}"] = e
    return out


def results(st):
    """fill in who won, for bets whose market has finished"""
    import bot
    want = sorted({s["slug"] for s in st["sigs"].values() if s.get("pay") is None and s.get("slug") and s["r"] / 1000 < time.time() - 1800})
    done = {}
    for slug in want[:400]:
        try:
            rows = bot.http_json(f"{bot.GAMMA}/markets", {"slug": slug, "closed": "true"})
        except Exception as e:
            print(f"copyscore: {slug} not read ({e})")
            continue
        px = [float(v) for v in json.loads((rows or [{}])[0].get("outcomePrices") or "[]")]
        if len(px) == 2 and abs(sum(px) - 1) < 1e-6 and (max(px) == 1 or px == [0.5, 0.5]):
            done[slug] = (px, (bot.parse_iso(rows[0].get("closedTime")) or bot.now()).timestamp())
    for s in st["sigs"].values():
        if s.get("pay") is None and s.get("slug") in done and s.get("o") in (0, 1):
            s["pay"], s["end"] = done[s["slug"]][0][s["o"]], int(done[s["slug"]][1])
    return len(done), len(want)


def money(s, v):
    """(cost, pnl) of one finished copy, fee included"""
    p, sh = s[v]
    fee = sh * float(s.get("fee") or 0) * p * (1 - p)
    return p * sh + fee, sh * s["pay"] - p * sh - fee


def games(st, v="rule"):
    """finished games: [(end, cost, pnl, copies)], oldest first. All copies in one game win and lose together."""
    g = {}
    for s in st["sigs"].values():
        if s.get("pay") is not None and s.get(v):
            c, p = money(s, v)
            q = g.setdefault(s["ev"], [0, 0.0, 0.0, 0])
            q[0], q[1], q[2], q[3] = max(q[0], s.get("end") or 0), q[1] + c, q[2] + p, q[3] + 1
    return sorted(tuple(q) for q in g.values())


def bets(st=None):
    return [(e, c, p) for e, c, p, _ in games(st or load())]


def totals(st=None):
    st = st or load()
    S = list(st["sigs"].values())
    med = lambda v: sorted(v)[len(v) // 2] if v else None
    out = {"sigs": len(S), "bought": sum(1 for s in S if s.get("rule")), "nothing_left": sum(1 for s in S if not s.get("rule")),
           "waiting": sum(1 for s in S if s.get("rule") and s.get("pay") is None),
           "tied": sum(s["rule"][0] * s["rule"][1] for s in S if s.get("rule") and s.get("pay") is None),
           "lag_ms": med([s["lag"] for s in S if s.get("lag") is not None]), "match_ms": med([s["match"] for s in S if s.get("match") is not None]),
           "above_c": med([round(100 * (s["best"] - s["p"]), 1) for s in S if s.get("best")])}
    for v in VERSIONS:
        g = games(st, v)
        c, p = sum(q[1] for q in g), sum(q[2] for q in g)
        out[v] = {"games": len(g), "cost": c, "pnl": p, "per100": 100 * p / c if c else 0.0}
    d = [s for s in S if s.get("pay") is not None]
    own = [100 * (s["pay"] / s["p"] - 1) for s in d]
    out["own_per100"] = sum(own) / len(own) if own else 0.0      # $100 on each of their bets at their own price, no fee
    return out


def _hdr(accept="application/vnd.github+json"):
    h = {"User-Agent": "poly-paper-bot", "Accept": accept}
    if os.environ.get("GITHUB_TOKEN"):
        h["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    return h


def paper():
    st = load()
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/repos/{REPO}/releases/tags/{TAG}", headers=_hdr()), timeout=60) as r:
            al = {a["name"][5:13]: a for a in json.loads(r.read()).get("assets", []) if a["name"].startswith("copy-")}
    except Exception as e:
        print(f"copyscore: no recordings read ({e})")
        al = {}
    work = tempfile.mkdtemp(prefix="copyf_")
    try:
        new = [d for d in sorted(al) if st["days"].get(d) != al[d]["updated_at"]]
        if new:
            # with the day before each new one: a bet just after midnight can need a line written before it
            need = sorted({x for d in new for x in (d, max([q for q in al if q < d], default=d))})
            lines = []
            for d in need:
                p = os.path.join(work, d)
                req = urllib.request.Request(f"https://api.github.com/repos/{REPO}/releases/assets/{al[d]['id']}", headers=_hdr("application/octet-stream"))
                with urllib.request.urlopen(req, timeout=300) as r, open(p, "wb") as f:
                    shutil.copyfileobj(r, f, 1 << 20)
                with gzip.open(p, "rt", errors="ignore") as f:
                    lines += f.read().splitlines()
            for k, s in score_lines(lines).items():
                if k not in st["sigs"] or st["sigs"][k].get("pay") is None:
                    st["sigs"][k] = s
            st["days"].update({d: al[d]["updated_at"] for d in new})
    except Exception as e:
        print(f"copyscore: recordings not scored this time ({e})")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if not st["sigs"] and not st["days"]:
        print("copyscore: nothing yet")
        return
    print("copyscore: results read %d of %d" % results(st))
    save(st)
    show(st)


def show(st=None):
    print(json.dumps(totals(st), indent=1))


def selftest():
    asks = [[0.60, 5], [0.61, 10], [0.70, 100]]
    assert buy(asks, 0.61) == (0.6066, 15.0) or buy(asks, 0.61)[1] == 15.0
    assert buy(asks, 0.59) is None and buy(asks, 0.60) == (0.6, 5) and buy([[0.6, 4]], None) is None
    p, sh = buy(asks)
    assert abs(p * sh - 10) < 0.02
    L = [{"k": "mk", "t": "T1234567890", "s": "game-a", "o": 0, "ev": "game", "q": "A?", "fee": 0.05, "delay": 1},
         {"k": "bk", "r": 1000, "t": "T1234567890", "a": [[0.60, 100]]},
         {"k": "sig", "r": 1500, "t": "T1234567890", "p": 0.60, "u": 150, "tk": 1, "bt": 1000, "m": None},
         {"k": "bk", "r": 2600, "t": "T1234567890", "a": [[0.61, 100]]},       # what stands there when our order lands (2,650)
         {"k": "bk", "r": 3000, "t": "T1234567890", "a": [[0.65, 100]]}]
    s = list(score_lines([json.dumps(x) for x in L] + ['{"k":"si']).values())[0]
    assert s["rule"][0] == 0.61 and s["any"][0] == 0.61 and s["slow"] is None and s["lag"] == 500 and s["best"] == 0.61
    s.update(pay=1.0, end=5)
    st = {"days": {}, "sigs": {"a": s, "b": dict(s), "c": {**s, "ev": "g2", "pay": 0.0}, "d": {**s, "pay": None}}}
    c, p = money(s, "rule")
    assert abs(c - 10 - s["rule"][1] * 0.05 * 0.61 * 0.39) < 0.02 and abs(c + p - s["rule"][1]) < 1e-9
    g = games(st)
    assert len(g) == 2 and sorted(q[3] for q in g) == [1, 2] and totals(st)["waiting"] == 1
    print("copyscore selftest OK")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    {"paper": paper, "show": show, "selftest": selftest}.get(cmd, lambda: print(__doc__))()
