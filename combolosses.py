#!/usr/bin/env python3
"""Combo house: every loss looked at for patterns (Jan, 2 Dec 2026: "review all combo house losses ... look for any
pattern or strategy that would mitigate as many as possible"). Report: backtest/combolosses.md.

Research only. Nothing here changes the listener (quoter/quoter.py) or its locked pass rule (PROTOCOL 5c).

    python3 combolosses.py fetch     # on a runner (probe `cl_fetch`): squeeze the listener's day files (release
                                     # `quoter-data`) to the requests that really sold, and look up every leg's result
                                     # and market slug on Gamma. Saved in the price store, bt_cache/cmbq/. Resumable.
    python3 combolosses.py report    # cuts, rule search on the early days, check on the held-back days
    python3 combolosses.py pull      # would pulling the quote in time have caught the stale sales? (needs sales logged
                                     # after 3 Dec, when the listener began writing each leg's price path)
    python3 combolosses.py buyers    # on a runner (probe `cl_buyers`): who bought each combo sold since 3 Dec
    python3 combolosses.py selftest

Data (bt_cache/cmbq/, `python3 store.py pull bt_cache/cmbq`):
  sold.jsonl.gz   one line per priced request that sold (any pro or us), with the winning trade under "trade",
                  plus the listener's "after" lines (legs read again when the sale was heard) and start notes
  names.json.gz   leg token -> title, outcome, event id, kind, game start
  legres.json.gz  leg token -> {"r": 1 won / 0 lost / None open, "slug": market slug, "ev": event slug,
                  "closed": closedTime, "vol": volume}
"""
import collections
import gzip
import json
import os
import sys
import tempfile
import time
import urllib.request

DIR = "bt_cache/cmbq"
GAMMA = "https://gamma-api.polymarket.com"


def _is_req(ln):
    return '"k": "req"' in ln or '"k":"req"' in ln


def squeeze(paths, out_path):
    """Day files -> one small file of sold requests (+ after lines and start notes); returns (names, count)."""
    names, n = {}, 0
    with gzip.open(out_path, "wt") as out:
        for p in paths:
            tr = {}
            with gzip.open(p, "rt") as f:
                for ln in f:
                    if _is_req(ln):
                        continue
                    try:
                        x = json.loads(ln)
                    except ValueError:
                        continue
                    k = x.get("k")
                    if k == "trade" and x.get("rfq"):
                        tr[x["rfq"]] = x
                    elif k == "legs":
                        names.update(x.get("legs") or {})
                    elif k == "after" or (k == "note" and x.get("what") in ("start", "auth", "disconnected")):
                        out.write(json.dumps(x, separators=(",", ":")) + "\n")
            with gzip.open(p, "rt") as f:
                for ln in f:
                    if not _is_req(ln):
                        continue
                    try:
                        x = json.loads(ln)
                    except ValueError:
                        continue
                    t = tr.get(x.get("rfq"))
                    if t:
                        x["trade"] = {k: t.get(k) for k in ("price", "size", "at", "side", "dir")}
                        out.write(json.dumps(x, separators=(",", ":")) + "\n")
                        n += 1
            print(os.path.basename(p), "trades", len(tr), "sold requests so far", n, flush=True)
    return names, n


def _market_rows(toks, closed):
    import bot
    try:
        ms = bot.http_json(GAMMA + "/markets", {"clob_token_ids": toks, "closed": "true" if closed else "false", "limit": 100})
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)}
    return ms if isinstance(ms, list) else []


def _take(ms, want, got):
    for m in ms:
        try:
            toks = json.loads(m["clobTokenIds"]) if isinstance(m.get("clobTokenIds"), str) else m.get("clobTokenIds") or []
            px = json.loads(m["outcomePrices"]) if isinstance(m.get("outcomePrices"), str) else m.get("outcomePrices") or []
        except (ValueError, KeyError):
            continue
        ev = (m.get("events") or [{}])[0] if isinstance(m.get("events"), list) else {}
        for i, tok in enumerate(toks):
            if tok not in want:
                continue
            r = None
            if m.get("closed") and i < len(px):
                p = float(px[i])
                r = 1 if p >= 0.99 else 0 if p <= 0.01 else None
            got[tok] = {"r": r, "slug": m.get("slug"), "ev": ev.get("slug"), "series": ev.get("seriesSlug"),
                        "closed": m.get("closedTime"), "end": m.get("endDate"), "vol": m.get("volumeNum") or m.get("volume"),
                        "type": m.get("sportsMarketType"), "isclosed": bool(m.get("closed"))}


def resolve(toks, old=None, workers=8, batch=20):
    """Result + slug of every leg token from Gamma. Tries 20 tokens a call; anything missing is asked one by one."""
    from concurrent.futures import ThreadPoolExecutor
    got = dict(old or {})
    todo = [t for t in toks if t not in got or got[t].get("r") is None]
    print("legs to look up", len(todo), "of", len(toks), flush=True)

    def job(chunk):
        loc, want = {}, set(chunk)
        for closed in (True, False):
            ms = _market_rows(chunk, closed)
            if isinstance(ms, dict):
                continue
            _take(ms, want, loc)
        for t in chunk:
            if t not in loc and len(chunk) > 1:
                for closed in (True, False):
                    ms = _market_rows([t], closed)
                    if not isinstance(ms, dict):
                        _take(ms, {t}, loc)
                    if t in loc:
                        break
        return loc
    chunks = [todo[i:i + batch] for i in range(0, len(todo), batch)]
    done = 0
    with ThreadPoolExecutor(workers) as ex:
        for loc in ex.map(job, chunks):
            got.update(loc)
            done += 1
            if done % 100 == 0:
                print("chunks", done, "of", len(chunks), "known", len(got), flush=True)
    return got


def fetch():
    import bot
    os.makedirs(DIR, exist_ok=True)
    rel = bot.http_json("https://api.github.com/repos/palsk1/poly-paper-bot/releases/tags/quoter-data")
    tmp = tempfile.mkdtemp()
    paths = []
    for a in sorted(rel.get("assets") or [], key=lambda a: a["name"]):
        if not a["name"].endswith(".jsonl.gz"):
            continue
        p = os.path.join(tmp, a["name"])
        urllib.request.urlretrieve(a["browser_download_url"], p)
        paths.append(p)
        print("got", a["name"], os.path.getsize(p), flush=True)
    names, n = squeeze(paths, os.path.join(DIR, "sold.jsonl.gz"))
    json.dump(names, gzip.open(os.path.join(DIR, "names.json.gz"), "wt"), separators=(",", ":"))
    toks = set()
    with gzip.open(os.path.join(DIR, "sold.jsonl.gz"), "rt") as f:
        for ln in f:
            x = json.loads(ln)
            if x.get("k") == "req":
                toks |= set(x.get("tokens") or [])
    old = {}
    lp = os.path.join(DIR, "legres.json.gz")
    if os.path.exists(lp):
        old = json.load(gzip.open(lp, "rt"))
    got = resolve(sorted(toks), old)
    json.dump(got, gzip.open(lp, "wt"), separators=(",", ":"))
    c = collections.Counter("won" if v.get("r") == 1 else "lost" if v.get("r") == 0 else "open" for v in got.values())
    print("sold requests", n, "legs", len(toks), "looked up", len(got), dict(c), "not found", len(toks - set(got)))
    for t in list(got)[:3]:
        print(t[:14], got[t])


# ---------------------------------------------------------------- the review
SPLIT = 1795564800           # 25 Nov 2026 00:00 UTC: sales before = search days, from then on = held-back days
SPORT = {"nba-2026": "nba", "nfl-2026": "nfl", "cfb-2026": "cfb", "nhl-2026": "nhl", "counter-strike": "esports",
         "dota-2": "esports", "valorant": "esports", "atp": "tennis", "wta": "tennis", "itf": "tennis",
         "atp-doubles": "tennis", "ufc": "ufc", "international-cricket": "cricket"}


def sport_of(series):
    if not series:
        return "?"
    if series in SPORT:
        return SPORT[series]
    if "league-of-legends" in series or series in ("lol", "call-of-duty", "rocket-league", "honor-of-kings", "mobile-legends"):
        return "esports"
    return "soccer"


def load(d=DIR):
    """Every sold request that was priced in time, one dict each, oldest first, with the things the cuts use.
    win = 1 the house keeps the money (a leg lost), 0 the parlay hit, None not settled."""
    import combos
    names = json.load(gzip.open(os.path.join(d, "names.json.gz"), "rt"))
    lr = json.load(gzip.open(os.path.join(d, "legres.json.gz"), "rt"))
    after, reqs = {}, []
    with gzip.open(os.path.join(d, "sold.jsonl.gz"), "rt") as f:
        for ln in f:
            x = json.loads(ln)
            if x.get("k") == "after":
                after[x["rfq"]] = x
            elif x.get("k") == "req":
                reqs.append(x)
    # Trap (found 3 Dec): a parlay is booked as a house win the moment one leg loses, but as a house loss only when
    # the last leg has finished. So at any moment the not-yet-finished parlays hold more than their share of
    # losses, and a score read "so far" is too rosy. Fair cut: count a sale only when its last game started 12
    # hours or more before the results were fetched ("ripe"); younger sales are left out, won or lost.
    fetched = max((combos._start_ts(str(v.get("closed") or "")[:19] + "+00") or 0) for v in lr.values())
    out = []
    for r in reqs:
        if not r.get("in_time"):
            continue
        toks, t = r["tokens"], r["seen"] / 1000
        info = [names.get(k) or {} for k in toks]
        rs = [(lr.get(k) or {}).get("r") for k in toks]
        win = 1 if 0 in rs else 0 if all(v == 1 for v in rs) else None
        st = [combos._start_ts(i.get("start")) for i in info]
        ripe = all(st) and max(st) < fetched - 12 * 3600
        raw_win, win = win, (win if ripe else None)
        a, fa = after.get(r["rfq"]), None
        if a and a.get("mids") and all(m is not None for m in a["mids"]):
            fa = 1.0
            for m in a["mids"]:
                fa *= m
        sp = [sport_of((lr.get(k) or {}).get("series")) for k in toks]
        known = [s for s in st if s]
        out.append({"rfq": r["rfq"], "cid": r.get("cid"), "t": t, "n": r["legs"], "fair": r["fair"], "mids": r["mids"],
                    "price": float(r["trade"]["price"]) / 1e6, "size": float(r.get("size") or 0) / 1e6, "toks": toks,
                    "sg": bool(r.get("same_game")) or combos.same_game_names(toks, names), "win": win, "sp": sp,
                    "titles": [i.get("title") for i in info], "outs": [i.get("out") for i in info],
                    "slugs": [(lr.get(k) or {}).get("slug") for k in toks], "maxmid": max(r["mids"]),
                    "inplay": sum(1 for s in known if s <= t), "allpre": len(known) == len(toks) and all(s > t for s in known),
                    "hour": int(t % 86400 // 3600), "fair_after": fa, "ripe": ripe, "raw_win": raw_win,
                    "path": (a or {}).get("path"), "seen_ms": r["seen"], "at_ms": r["trade"].get("at")})
    out.sort(key=lambda x: x["t"])
    return out


def wins(d, m=1.05):
    """Would our quote (legs multiplied x m) have been below the price the winning pro got?"""
    return round(d["fair"] * m, 6) < d["price"]


def pnl(d, m=1.05):
    """House result per $1 of our own money at risk: we keep the buyer's money if a leg lost, lose our $1 if all won."""
    q = d["fair"] * m
    return q / (1 - q) if d["win"] else -1.0


def is_main(d):
    return 2 <= d["n"] <= 4 and not d["sg"] and wins(d)


def stat(B, m=1.05):
    """(bets, house wins in 100, dollars at $1 a parlay, per $100 at risk, +- by whole days)."""
    import math
    n = len(B)
    if not n:
        return (0, 0, 0.0, 0.0, 0.0)
    by, cnt, tot = collections.defaultdict(float), collections.defaultdict(int), 0.0
    for d in B:
        x = d.get("pnl", pnl(d, d.get("m", m)))
        k = int(d["t"] // 86400)
        by[k] += x
        cnt[k] += 1
        tot += x
    mean, k = tot / n, len(by)
    se = math.sqrt(sum((by[j] - mean * cnt[j]) ** 2 for j in by) * k / max(1, k - 1)) / n if k > 1 else float("nan")
    return (n, round(100 * sum(d["win"] for d in B) / n, 1), round(tot, 1), round(100 * mean, 2), round(100 * se, 2))


def line(name, B, m=1.05):
    n, w, tot, per, se = stat(B, m)
    lost = sum(1 for d in B if not d["win"])
    print(f"  {name:44s} {n:6d} bets, lost {lost:5d}, house won {w:5.1f} in 100, {per:+7.2f} per $100 (+-{se:.2f}), ${tot:+.0f} at $1 a parlay")


def table(B, key, title, minn=40):
    g = collections.defaultdict(list)
    for d in B:
        g[key(d)].append(d)
    print("\n== " + title)
    for k in sorted(g, key=lambda k: (str(type(k)), k)):
        if len(g[k]) >= minn:
            line(str(k), g[k])


def band(x, edges):
    lo = None
    for e in edges:
        if x < e:
            return f"{'under' if lo is None else str(lo) + ' to'} {e}"
        lo = e
    return f"{edges[-1]} and up"


def mark_repeats(A, rule):
    """prev = how many times we (under `rule`) already sold this exact combo before this request."""
    seen = collections.Counter()
    for d in A:
        d["prev"] = seen[d["cid"]]
        if rule(d):
            seen[d["cid"]] += 1


def apply_rules(A):
    """The plain rule and the five written-down filters (backtest/combolosses_prereg.md). Returns name -> bets."""
    S = [d for d in A if d["win"] is not None]
    out = collections.OrderedDict()
    out["main (as it runs)"] = [d for d in S if is_main(d)]
    out["P1 no 2-leg parlays"] = [d for d in S if is_main(d) and d["n"] > 2]
    once, got = [], set()
    for d in A:                       # unsettled first sales still use up the combo
        if is_main(d) and d["cid"] not in got:
            got.add(d["cid"])
            once.append(d)
    out["P2 each exact combo only once"] = [d for d in once if d["win"] is not None]
    once3, got = [], set()
    for d in A:
        if is_main(d) and not (d["n"] == 2 and d["maxmid"] >= 0.70) and d["cid"] not in got:
            got.add(d["cid"])
            once3.append(d)
    out["P3 once + no 2-leg with a 70c+ leg"] = [d for d in once3 if d["win"] is not None]
    out["P4 3-6 legs"] = [d for d in S if 3 <= d["n"] <= 6 and not d["sg"] and wins(d)]
    p5 = []
    for d in S:
        if d["sg"]:
            continue
        if d["n"] == 3 and wins(d, 1.03):
            p5.append(dict(d, m=1.03))
        elif d["n"] == 4 and wins(d):
            p5.append(d)
    out["P5 3 legs at +3%, 4 legs at +5%"] = p5
    return out


def report(exams=True):
    A = load()
    S = [d for d in A if d["win"] is not None]
    TR, HO = [d for d in S if d["t"] < SPLIT], [d for d in S if d["t"] >= SPLIT]
    M = [d for d in S if is_main(d)]
    mark_repeats(A, is_main)
    print(f"sold requests priced in time {len(A)}, settled {len(S)} (search days {len(TR)}, held-back days {len(HO)})")
    print("\n== rule main, every finished paper bet")
    line("all days", M)
    line("search days 11-22 Nov", [d for d in M if d["t"] < SPLIT])
    line("held-back days 25 Nov-2 Dec", [d for d in M if d["t"] >= SPLIT])
    raw = [d for d in A if is_main(d) and d["raw_win"] is not None]
    young = [dict(d, win=d["raw_win"]) for d in raw if not d["ripe"]]
    print("\n== the 'too rosy' trap: sales whose last game started under 12 h before the results were read")
    line("young sales that already have a result", young)
    print(f"  young sales still open: {sum(1 for d in A if is_main(d) and not d['ripe'] and d['raw_win'] is None)}")
    for nm, B in (("SEARCH DAYS", [d for d in M if d["t"] < SPLIT]), ("HELD-BACK DAYS (side looks, no picking here)", [d for d in M if d["t"] >= SPLIT])):
        print("\n\n######## " + nm)
        table(B, lambda d: f"{d['n']} legs", "number of legs")
        table(B, lambda d: f"{d['n']} legs, " + ("sold before" if d["prev"] else "first time"), "legs x did we sell this exact combo before")
        table(B, lambda d: band(d["prev"], [1, 2, 4, 10]), "times we sold this exact combo before")
        table([d for d in B if d["n"] == 2], lambda d: band(d["maxmid"], [.6, .7, .8, .9]), "2-leg parlays: price of the most likely leg")
        table([d for d in B if d["n"] == 2], lambda d: f"{d['inplay']} legs already playing", "2-leg parlays: legs already playing")
        table([d for d in B if d["n"] > 2], lambda d: "all before the start" if d["allpre"] else "a leg already playing", "3-4 legs: before the start or not")
        table(B, lambda d: "all before the start" if d["allpre"] else "a leg already playing", "all: before the start or not")
        table(B, lambda d: band(d["fair"] * 1.05, [.05, .1, .2, .3, .5]), "our price for the parlay")
        table(B, lambda d: band((d["price"] - d["fair"] * 1.05) / d["price"], [.01, .03, .05, .12, .2]), "how far under the pro we were (share of his price)")
        table(B, lambda d: "+".join(sorted(set(d["sp"]))), "sports in the parlay", minn=80)
        table(B, lambda d: "has e-sports or tennis" if {"esports", "tennis"} & set(d["sp"]) else "none", "e-sports / tennis leg")
        table(B, lambda d: f"{d['hour'] // 3 * 3:02d}-{d['hour'] // 3 * 3 + 3:02d} UTC", "hour of the sale")
        table(B, lambda d: band(d["size"], [5, 25, 100, 1000]), "buyer's ticket in dollars")
        table(B, lambda d: time.strftime("%d %b", time.gmtime(d["t"])), "by day", minn=1)
    # who are we up against: parlays the pros kept vs the ones we would have won
    print("\n\n== winner's curse check, search days, no same game: how often the parlay hit vs the legs multiplied")
    for n in (2, 3, 4):
        for w in (True, False):
            B = [d for d in TR if d["n"] == n and not d["sg"] and wins(d) == w]
            if B:
                print(f"  {n} legs, {'we would win the sale' if w else 'the pro keeps the sale  '}: {len(B):6d} sales, legs say "
                      f"{100 * sum(d['fair'] for d in B) / len(B):.1f} in 100 hit, really {100 * sum(1 - d['win'] for d in B) / len(B):.1f}, "
                      f"pro's price {100 * sum(d['price'] for d in B) / len(B):.1f}c")
    print("\n== other prices, search days (legs multiplied x m, no same game)")
    for n in (2, 3, 4, 5, 6):
        for m in (1.03, 1.05, 1.07, 1.10, 1.15, 1.20):
            line(f"{n} legs at +{round((m - 1) * 100)}%", [d for d in TR if d["n"] == n and not d["sg"] and wins(d, m)], m)
    # last look: only from 25 Nov
    AF = [d for d in M if d["fair_after"] is not None]
    table(AF, lambda d: band(d["fair_after"] / (d["fair"] * 1.05) - 1, [-.1, -.05, 0, .05]), "legs read again when the sale was heard: parlay's worth vs our price (0 and up = a pro with last look says no)")
    print("\n\n######## THE WRITTEN-DOWN FILTERS (backtest/combolosses_prereg.md)")
    R = apply_rules(A)
    for part, lo, hi in (("search days 11-22 Nov", 0, SPLIT), ("HELD-BACK days 25 Nov-2 Dec", SPLIT, 9e12), ("all days", 0, 9e12)):
        print("\n-- " + part)
        base = [d for d in R["main (as it runs)"] if lo <= d["t"] < hi]
        bl = sum(1 for d in base if not d["win"])
        for nm, B in R.items():
            B = [d for d in B if lo <= d["t"] < hi]
            line(nm, B)
            if nm[0] == "P" and nm[1] in "123":
                ids = {d["rfq"] for d in B}
                gone = [d for d in base if d["rfq"] not in ids]
                gl = [d for d in gone if not d["win"]]
                print(f"      skips {len(gone)} bets: {len(gl)} of the {bl} losses (saves ${len(gl):.0f}) and {len(gone) - len(gl)} wins "
                      f"(gives up ${sum(pnl(d) for d in gone if d['win']):.0f}), at $1 a parlay")
    if exams:
        import exam
        for nm in ("P1 no 2-leg parlays", "P2 each exact combo only once", "P3 once + no 2-leg with a 70c+ leg"):
            B = [d for d in R[nm] if d["t"] >= SPLIT]
            exam.score([{"ev": d["rfq"], "t": d["t"], "cost": 25.0, "pay": 25.0 + 25.0 * pnl(d, d.get("m", 1.05))} for d in B],
                       f"Combo house filter, held-back days ({nm})", tries=5, prereg=True,
                       src="combolosses.py report, backtest/combolosses.md", log=(nm[:2] == "P1"), quiet=False)


def pull_time(d, thr=0.0, m=1.05):
    """From the listener's price path (quoter.py watch, 3 Dec): the first millisecond after our quote at which the
    legs multiplied were at or above our price x (1 + thr), i.e. when a house watching its legs would pull the
    quote. None = never before the last read."""
    q, cur, ev = d["fair"] * m, [], []
    for i, leg in enumerate(d["path"]):
        first = [x for x in leg if x[0] <= d["seen_ms"]][-1:] or leg[:1]
        if not first:
            return None
        cur.append(first[0][1])
        ev += [(x[0], i, x[1]) for x in leg if x[0] > d["seen_ms"]]
    for t, i, mid in sorted(ev):
        cur[i] = mid
        f = 1.0
        for v in cur:
            f *= v
        if f >= q * (1 + thr):
            return t
    return None


def pull():
    """Would pulling the quote have caught the stale sales? Needs sales logged after the listener's 3 Dec restart
    (their 'after' lines carry a price path). For each rule main sale: when would a watching house have pulled, and
    was that early enough before the sale (the sale time heard is the execution; the buyer's yes came a bit before,
    so several safety gaps are shown)."""
    A = [d for d in load() if is_main(d) and d["win"] is not None and d.get("path") and d.get("at_ms")]
    print(f"rule main sales with a price path: {len(A)}")
    if not A:
        print("none yet: the listener writes price paths only after its restart on the new code")
        return
    line("all of them", A)
    for thr in (-0.02, 0.0, 0.05):
        for gap in (500, 1500, 3000):
            hit = [d for d in A if (pull_time(d, thr) or 9e15) + gap <= d["at_ms"]]
            ids = {d["rfq"] for d in hit}
            print(f"\npull when the legs reach our price {thr:+.0%}, needing {gap / 1000:.1f} s before the sale:")
            line("  pulled in time (these sales vanish)", hit)
            line("  kept", [d for d in A if d["rfq"] not in ids])
    late = [d for d in A if d["fair_after"] is not None and d["fair_after"] >= d["fair"] * 1.05 * 1.05 and pull_time(d, 0.0) is None]
    line("\nstale 5%+ at the sale but never seen moving before it", late)


def caught_by(d, gap_ms, thr=0.0):
    """True = the legs reached our price (x(1+thr)) at least gap_ms before the trade's execution time."""
    t = pull_time(d, thr)
    return t is not None and t + gap_ms <= d["at_ms"]


def last_look_keep(B, gap_ms, cap=0.15):
    """Last look replay: decline a selected quote when its legs reached our price gap_ms before execution, but never
    decline more than cap of the selected quotes in the past hour (Polymarket pauses makers above 15 in 100)."""
    kept, win = [], collections.deque()
    for d in sorted(B, key=lambda x: x["t"]):
        while win and win[0][0] < d["t"] - 3600:
            win.popleft()
        dec = caught_by(d, gap_ms) and (sum(x[1] for x in win) + 1) / (len(win) + 1) <= cap
        win.append((d["t"], 1 if dec else 0))
        if not dec:
            kept.append(d)
    return kept


def cancel(exams=True):
    """Could a real house cancel stale combo quotes in time? (Jan, 14 Dec: "Could we cancel? Explore deeply",
    backtest/combocancel.md.) The listener's executed_at comes 5.4-19 s after the request: 0.4 s quote race, up to
    10 s for the buyer, then a few seconds of execution. So the buyer's yes sits 3-8 s before the trade time, and
    that is the deadline for any cancel or last-look decline. Replays both cards with each guess."""
    import exam
    A = [d for d in load() if d["win"] is not None and d.get("path") and d.get("at_ms") and d.get("seen_ms")]
    dl = sorted(d["at_ms"] - d["seen_ms"] for d in A)
    if not dl:
        print("no sales with a price path")
        return
    print(f"sales with a price path and a result: {len(A)} (from {time.strftime('%d %b', time.gmtime(A[0]['t']))})")
    print("request -> execution time, ms: fastest", dl[0], "1 in 100", dl[len(dl) // 100], "middle", dl[len(dl) // 2],
          "slowest 1 in 100", dl[-len(dl) // 100])
    gaps = sorted(b[0] - a[0] for d in A[:3000] for leg in d["path"] for a, b in zip(leg, leg[1:]))
    print("listener reads a leg every", gaps[len(gaps) // 2], "ms (middle)")
    cards = {"main (2-4 legs)": [d for d in A if is_main(d)],
             "legs 3-6": [d for d in A if 3 <= d["n"] <= 6 and not d["sg"] and wins(d)]}
    for cn, B in cards.items():
        days = len({int(d["t"] // 86400) for d in B})
        print(f"\n== {cn}: {len(B)} sales, {days} days; dollars at $1 a parlay, every sale taken")

        def row(name, K):
            K = sorted(K, key=lambda x: x["t"])
            h = len(K) // 2
            m = sum(pnl(d) for d in K)
            per = lambda X: 100 * sum(pnl(d) for d in X) / max(len(X), 1)
            print(f"  {name:48s} kept {len(K):5d}  ${m:7.2f} ({m / days:+.2f} a day)  per $100 {per(K):+.2f}"
                  f"  halves {per(K[:h]):+.2f} / {per(K[h:]):+.2f}")
            return K
        row("as it ran", B)
        row("cancel only inside the 400 ms race", [d for d in B if not (pull_time(d) or 9e15) <= d["seen_ms"] + 400])
        for L in (3000, 5000, 8000):
            row(f"cancel while the buyer decides, yes {L // 1000} s before", [d for d in B if not caught_by(d, L)])
        for L in (3000, 5000, 8000):
            K = row(f"last look (1 s), yes {L // 1000} s before, 15/100 cap", last_look_keep(B, L - 1000))
            if exams and L == 5000:
                exam.score([{"ev": d["rfq"], "t": d["t"], "cost": 1.0, "pay": 1.0 + pnl(d)} for d in K],
                           f"Combo house {cn} with last look (5 s)", tries=14, src="combolosses.py cancel",
                           note="price paths from 3 Dec; execution lag guessed", log=(cn == "legs 3-6"),
                           status="open: needs last look (about $2,500 of combo sales first)")
        row("no quote when a leg is already playing", [d for d in B if d["inplay"] == 0])


def buyers(n=2500, workers=12):
    """Who bought each sold combo (25 Dec, "what have we missed")? The listener never wrote down who asked, but every
    combo trade is public: /v2/trades?condition=<first 64 characters of the combo id> (the full id answers "no trades").
    Every combo in backtest/combomiss_ids.txt (if there) plus n random ones sold from 3 Dec on; wallets are saved only as
    a short hash. bt_cache/cmbq/buyers.jsonl.gz: [combo id, seconds, wallet hash, BUY/SELL, outcome, price, shares]."""
    import hashlib
    import random
    from concurrent.futures import ThreadPoolExecutor
    import bot
    cids = set()
    with gzip.open(os.path.join(DIR, "sold.jsonl.gz"), "rt") as f:
        for ln in f:
            if _is_req(ln):
                x = json.loads(ln)
                if x["seen"] / 1000 >= 1796256000:
                    cids.add(x["cid"])
    cids = sorted(cids)
    random.Random(5).shuffle(cids)
    cids = cids[:n]
    ids = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backtest", "combomiss_ids.txt")
    if os.path.exists(ids):
        with open(ids) as f:
            cids += sorted(set(f.read().split()) - set(cids))
    t0, bad, shown = time.time(), 0, 0

    def job(c):
        try:
            return c, bot.envelope_rows(bot.http_json(bot.DATA + "/v2/trades", {"condition": c[:64], "limit": 500}), "data", "trades")
        except Exception as e:  # noqa: BLE001
            return c, str(e)
    with gzip.open(os.path.join(DIR, "buyers.jsonl.gz"), "wt") as out, ThreadPoolExecutor(workers) as ex:
        for i in range(0, len(cids), 600):
            if time.time() - t0 > 40 * 60:
                print("time is up at", i)
                break
            for c, rs in ex.map(job, cids[i:i + 600]):
                if isinstance(rs, str):
                    bad += 1
                    if bad < 4:
                        print(rs[:200])
                    continue
                if shown < 2 and rs:
                    print("one row looks like", {k: v for k, v in rs[0].items() if "name" not in k.lower() and "wallet" not in k.lower() and "image" not in k.lower()})
                    shown += 1
                for r in rs:
                    w = str(r.get("proxyWallet") or r.get("proxy_wallet") or r.get("user") or r.get("wallet") or "").lower()
                    out.write(json.dumps([c, r.get("timestamp"), hashlib.sha1(w.encode()).hexdigest()[:12] if w else None, r.get("side"),
                                          r.get("outcome") or r.get("outcome_index"), r.get("price"), r.get("size")]) + "\n")
            print(i + 600, "combos,", bad, "failed,", round(time.time() - t0), "s", flush=True)


def selftest():
    dd = {"fair": 0.2, "seen_ms": 1000, "path": [[[900, 0.5], [3000, 0.6]], [[950, 0.4], [2000, 0.4]]]}
    assert pull_time(dd) == 3000 and pull_time(dd, 0.2) is None and pull_time(dict(dd, path=[[], []])) is None
    d = {"fair": 0.2, "price": 0.22, "win": 1, "n": 2, "sg": False}
    assert wins(d) and not wins(d, 1.10) and abs(pnl(d) - 0.21 / 0.79) < 1e-9 and pnl(dict(d, win=0)) == -1.0
    dd2 = dict(dd, at_ms=6000)
    assert caught_by(dd2, 3000) and not caught_by(dd2, 3500) and len(last_look_keep([dict(dd2, t=1)], 3000)) == 1  # 1 of 1 = over the cap
    assert is_main(d) and not is_main(dict(d, n=5)) and not is_main(dict(d, sg=True))
    assert sport_of("nba-2026") == "nba" and sport_of("premier-league-2025") == "soccer" and sport_of(None) == "?"
    assert band(0.65, [.6, .7]) == "0.6 to 0.7" and band(0.1, [.6]) == "under 0.6" and band(2, [1]) == "1 and up"
    A = [dict(d, cid="a", rfq="1", t=1, maxmid=.5), dict(d, cid="a", rfq="2", t=2, maxmid=.5), dict(d, cid="b", rfq="3", t=3, n=3, maxmid=.8)]
    R = apply_rules(A)
    assert [len(v) for v in R.values()] == [3, 1, 2, 2, 1, 1], [len(v) for v in R.values()]
    print("combolosses selftest ok")




if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    t0 = time.time()
    {"fetch": fetch, "report": report, "pull": pull, "cancel": cancel, "buyers": buyers, "selftest": selftest}[cmd]()
    print(f"done in {time.time() - t0:.0f}s")
