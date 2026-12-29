#!/usr/bin/env python3
"""The 21 Dec holdout (backtest/PROTOCOL.md 4.3 and 5), run in two clean steps. PAPER ONLY, research only.

The seven registered rules get ONE look at markets ending 2026-11-10 or later. Four of them were never wired into
`btholdout` (only mention_no and panic_fade_10c are). This file adds the missing fetches and scores every rule
exactly as registered, with the tools named in PROTOCOL 5:

    probe btho_events   ideas.fetch_events(): whole events (for combo_moving and the boring/crypto universe)
    probe btho_sports   census sports fetch for games from 2026-11-10 on (soccer_draw, cs2_fav_day)
    probe btho_cs2      cs2.py fetch + ai (bo3.gg results and tiers, for cs2_fav_day_b)
    probe btho_tapes    trade lists of "other" / "crypto price" markets ending 2026-11-10 or later (boring_no, crypto_no)
    probe btho_check    data check: counts, gaps, open markets. Looks at NO result.
    probe btho_score    scores all seven once. Refuses if backtest/holdout.md exists. Commit its log as that file.

Step `score` calls btcheck.holdout() for mention_no and panic_fade_10c, so that tool's own one-time lock still holds.
"""
import collections
import datetime as dt
import os
import sys
import time

import backtest as bt
import bot

import trackstore

CUT = int(dt.datetime(2026, 11, 10, tzinfo=dt.timezone.utc).timestamp())
TAPES_HO = os.path.join(bt.CACHE, "inf_tapes_ho.json.gz")
TOPICS = ("other", "crypto price")
LOCK = os.path.join(bt.OUT, "holdout.md")


def _last_day():
    """Newest end day to read: two days ago, so the games and markets on it have settled."""
    return bot.now().replace(hour=0, minute=0, second=0, microsecond=0) - dt.timedelta(days=2)


# ================================================================ fetches (no results looked at)
def fetch_events():
    import ideas
    ideas.fetch_events()


def fetch_sports():
    """census.sports_fetch, for the end days from 2026-11-10 on (the in-sample fetch stops the day before)."""
    from concurrent.futures import ThreadPoolExecutor
    import census
    d0 = os.path.join(bt.CACHE, census.SP_DIR)
    os.makedirs(d0, exist_ok=True)
    mpath, hpath = os.path.join(d0, "markets.json.gz"), os.path.join(d0, "hist.json.gz")
    have = bt.rjson(mpath, {"days": {}, "markets": {}}) or {"days": {}, "markets": {}}
    d, last, days = dt.datetime.fromtimestamp(CUT, dt.timezone.utc), _last_day(), []
    while d <= last:
        days.append(d)          # always re-read: games of these days may have been open at an earlier read
        d += dt.timedelta(days=1)
    print(f"sports holdout: {len(days)} end days to read, {days[0]:%Y-%m-%d} to {days[-1]:%Y-%m-%d}")

    def one(d):
        out, cur = [], None
        for _ in range(200):
            p = {"closed": "true", "limit": 500, "end_date_min": bot.iso(d), "end_date_max": bot.iso(d + dt.timedelta(days=1)),
                 "volume_num_min": census.SP_VOL}
            if cur:
                p["after_cursor"] = cur
            try:
                res = bot.http_json(f"{bt.G}/markets/keyset", p)
            except Exception as e:
                print(f"  {d:%Y-%m-%d} failed: {e}")
                return d, None
            rows = [m for m in bot.envelope_rows(res, "markets", "data") if isinstance(m, dict)]
            out += rows
            cur = res.get("next_cursor") if isinstance(res, dict) else None
            if not cur or not rows:
                break
        return d, out
    with ThreadPoolExecutor(bt.WORKERS) as ex:
        for d, rows in ex.map(one, days):
            if rows is None:
                continue
            k = 0
            for m in rows:
                if not bot.is_sports(m):
                    continue
                sm = bt.slim_market(m)
                if len(sm["toks"]) != 2 or len(sm["final"]) != 2 or not sm["end"]:
                    continue
                sm.update({"smt": str(m.get("sportsMarketType") or ""), "gst": census._gst(m), "cid": m.get("conditionId"),
                           "line": m.get("line"), "git": str(m.get("groupItemTitle") or "")})
                have["markets"][sm["id"]] = sm
                k += 1
            have["days"][d.strftime("%Y-%m-%d")] = k
            print(f"  {d:%Y-%m-%d}: {len(rows)} rows, {k} sports markets kept")
    bt.wjson(mpath, have)
    hist = bt.rjson(hpath, {}) or {}
    todo = [m for m in have["markets"].values() if (m.get("end") or 0) >= CUT and m.get("closed")
            and (m["id"] not in hist or not (hist[m["id"]] and hist[m["id"]][0]))]
    print(f"history: {len(hist):,} cached, {len(todo):,} holdout markets to fetch")
    t0 = time.time()
    with ThreadPoolExecutor(max(bt.WORKERS, 16)) as ex:
        for c in range(0, len(todo), 3000):
            if time.time() - bt.FETCH_T0 > 270 * 60:
                print(f"  time budget used up, {len(todo) - c} left (run btho_sports again)")
                break
            for mid, h in ex.map(bt.fetch_history, todo[c:c + 3000]):
                hist[mid] = h
            bt.wjson(hpath, hist)
            print(f"  {min(c + 3000, len(todo))}/{len(todo)} ({time.time() - t0:.0f}s)")
    bt.wjson(hpath, hist)


def fetch_cs2():
    import cs2
    cs2.fetch()
    cs2.ai()


def _ho_universe():
    """informed.universe() with the same filters, but markets ending from 2026-11-10 to two days ago, and only the
    two topics the boring_no / crypto_no rules can bet on (calib.topic)."""
    import calib
    import ideas
    main = (bt.rjson(os.path.join(bt.CACHE, "markets.json.gz"), {}) or {}).get("markets") or {}
    ev = bt.rjson(ideas.EV_PATH, {}) or {}
    allm = dict(ev.get("markets") or {})
    allm.update(main)
    hi = int(_last_day().timestamp()) + 86400
    out = {}
    for mid, m in allm.items():
        s = (m.get("slug") or "") + " " + (m.get("q") or "").lower()
        if (m.get("sports") or "updown" in s or "up-or-down" in s or "up or down" in s or len(m.get("toks") or []) != 2
                or not m.get("closed") or len(m.get("final") or []) != 2 or max(m["final"] or [0]) < 0.99
                or not m.get("end") or not CUT <= m["end"] < hi or not 2000 <= (m.get("vol") or 0) <= 2e6):
            continue
        if calib.topic(m.get("q") or "") in TOPICS:
            out[mid] = m
    print(f"holdout universe: {len(main)} main + {len(ev.get('markets') or {})} event markets -> {len(out)} "
          f"'other' / 'crypto price' markets ending {bot.iso(dt.datetime.fromtimestamp(CUT, dt.timezone.utc))[:10]} or later "
          f"(events cache {'found' if ev else 'MISSING'})")
    return out


def fetch_tapes():
    import informed
    from concurrent.futures import ThreadPoolExecutor
    have = bt.rjson(TAPES_HO, {}) or {}
    have.setdefault("W", [])
    have.setdefault("m", {})
    W = {w: i for i, w in enumerate(have["W"])}
    allm = _ho_universe()
    todo = [mid for mid in allm if mid not in have["m"]]
    print(f"tapes: {len(allm)} wanted, {len(have['m'])} cached, {len(todo)} to read")
    cmap = {}
    with ThreadPoolExecutor(bt.WORKERS) as ex:
        for part in ex.map(informed.cids_for, [todo[i:i + 500] for i in range(0, len(todo), 500)]):
            cmap.update(part)
    print(f"  condition ids for {len(cmap)} of {len(todo)}")
    t0 = time.time()

    def one(mid):
        if time.time() - bt.FETCH_T0 > 260 * 60:
            return mid, None
        try:
            return mid, informed.tape(cmap[mid])
        except Exception as e:
            return mid, str(e)[:100]
    done = 0
    with ThreadPoolExecutor(bt.WORKERS) as ex:
        for mid, res in ex.map(one, [m for m in todo if m in cmap]):
            if res is None or isinstance(res, str):
                continue
            rows, cut = res
            c = informed.compress(allm[mid], rows, W)
            c["cut"] = cut
            have["m"][mid] = c
            done += 1
            if done % 500 == 0:
                print(f"  {done} tapes ({time.time() - t0:.0f}s)")
                have["W"] = sorted(W, key=W.get)
                bt.wjson(TAPES_HO, have)
    have["W"] = sorted(W, key=W.get)
    bt.wjson(TAPES_HO, have)
    print(f"tapes done: {len(have['m'])} markets, {sum(1 for x in have['m'].values() if x.get('cut'))} cut short, "
          f"{len(todo) - done} not read")


def hprobe():
    """Which price-history address still answers (CLOB /prices-history gave HTTP 410 on 21-22 Dec)."""
    import json
    import urllib.error
    import urllib.parse
    import urllib.request
    ms = (bt.rjson(os.path.join(bt.CACHE, "markets.json.gz"), {}) or {}).get("markets") or {}
    now = time.time()
    pick = {}
    for m in ms.values():
        e = m.get("end") or 0
        lab = ("old" if e < CUT - 30 * 86400 else "holdout" if CUT <= e < now - 3 * 86400 else "open" if e > now + 86400 else None)
        if lab and lab not in pick and m.get("closed", lab != "open") and (m.get("vol") or 0) > 50000:
            pick[lab] = m
    for lab, m in pick.items():
        tok, e = m["toks"][0], int(m["end"])
        print(f"\n== {lab}: {m['q'][:70]} end {bot.iso(dt.datetime.fromtimestamp(e, dt.timezone.utc))}")
        for base, prm in ((bt.C + "/prices-history", {"market": tok, "interval": "max", "fidelity": 720}),
                          (bt.C + "/prices-history", {"market": tok, "startTs": e - 2 * 86400, "endTs": e, "fidelity": 60}),
                          (bt.C + "/prices-history", {"market": tok, "interval": "1w", "fidelity": 60}),
                          (bot.DATA + "/v2/prices-history", {"token_id": tok, "interval": "max", "fidelity": 720}),
                          (bot.DATA + "/v2/prices-history", {"token_id": tok, "startTs": e - 2 * 86400, "endTs": e, "fidelity": 60}),
                          (bot.DATA + "/v2/prices-history", {"market": tok, "interval": "max"}),
                          (bot.DATA + "/prices-history", {"market": tok, "interval": "max", "fidelity": 720}),
                          ("https://clob.polymarket.com/v2/prices-history", {"market": tok, "interval": "max", "fidelity": 720})):
            url = base + "?" + urllib.parse.urlencode(prm)
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": bot.UA}), timeout=25) as r:
                    body = r.read().decode("utf-8", "replace")
                    st = r.status
            except urllib.error.HTTPError as ex:
                st, body = ex.code, ex.read().decode("utf-8", "replace")
            except Exception as ex:
                st, body = "ERR", str(ex)
            n = None
            try:
                j = json.loads(body)
                n = len(bot.envelope_rows(j, "history", "data", "points"))
            except Exception:
                pass
            print(f"  {st} n={n} {base.split('.com')[1]} {list(prm)[:3]} :: {body[:300]}")


# ================================================================ data check (no results)
def check():
    import calib
    import census
    import ideas
    now = bot.now()
    last = _last_day()
    print(f"# Holdout data check, {bot.iso(now)} (counts only, no result is looked at)\n")
    markets, hist, complete = ideas.load_full()
    ho = {k: m for k, m in markets.items() if (m.get("end") or 0) >= CUT}
    print(f"main + event markets: {len(markets):,}; ending 2026-11-10 or later: {len(ho):,}")
    by_day = collections.Counter(dt.datetime.fromtimestamp(m["end"], dt.timezone.utc).strftime("%m-%d") for m in ho.values())
    print("by end day:", " ".join(f"{d}:{n}" for d, n in sorted(by_day.items())))
    old_open = [m for m in ho.values() if not m.get("closed") and m["end"] < last.timestamp()]
    print(f"ended over 2 days ago but still marked open in the cache: {len(old_open):,}")
    nohist = [m for m in ho.values() if not (hist.get(m["id"]) and hist[m["id"]][0])]
    print(f"without a price history: {len(nohist):,}")
    stale = [m for m in ho.values() if hist.get(m["id"]) and hist[m["id"]][0] and m.get("closed")
             and hist[m["id"]][0][-1] < min(m["end"], m.get("closed_t") or m["end"]) - 3 * 86400]
    print(f"history stops 3+ days before the end or close: {len(stale):,}")
    import btcheck
    main = (bt.rjson(os.path.join(bt.CACHE, "markets.json.gz"), {}) or {}).get("markets") or {}
    men = [m for m in main.values() if (m.get("end") or 0) >= CUT and btcheck.MENTION_RE.search(m["q"])
           and not any(w in m["q"].lower() for w in btcheck.MENTION_SKIP)]
    print(f"mention markets (mention_no): {len(men):,} in {len({m.get('ev') or m['id'] for m in men}):,} events")
    print(f"whole events known: {'yes' if complete is not None else 'NO'}")
    # sports
    d0 = os.path.join(bt.CACHE, census.SP_DIR)
    sm = (bt.rjson(os.path.join(d0, "markets.json.gz"), {}) or {})
    sh = bt.rjson(os.path.join(d0, "hist.json.gz"), {}) or {}
    days = sm.get("days", {})
    want = []
    d = dt.datetime.fromtimestamp(CUT, dt.timezone.utc)
    while d <= last:
        want.append(d.strftime("%Y-%m-%d"))
        d += dt.timedelta(days=1)
    print(f"\nsports end days read: {sum(1 for x in want if x in days)} of {len(want)}; missing {[x for x in want if x not in days]}")
    print("sports markets kept per day:", " ".join(f"{x[5:]}:{days.get(x, '-')}" for x in want))
    shm = [m for m in sm.get("markets", {}).values() if (m.get("end") or 0) >= CUT and (m.get("gst") or 0) >= CUT]
    draws = [m for m in shm if census.sports_kind(m) == "draw"]
    cs = [m for m in shm if (m.get("slug") or "").startswith("cs2-") and m.get("smt") == "moneyline"]
    for lab, ms in (("soccer draw legs", draws), ("CS2 match winners", cs)):
        print(f"{lab}: {len(ms):,}, with history {sum(1 for m in ms if sh.get(m['id']) and sh[m['id']][0]):,}, "
              f"with a condition id {sum(1 for m in ms if m.get('cid')):,}, closed {sum(1 for m in ms if m.get('closed')):,}")
    # cs2 side data
    for f in ("bo3_matches", "bo3_ai", "bo3_teams", "valve"):
        p = os.path.join(bt.CACHE, "cs2", f + ".json.gz")
        print(f"cs2 {f}: {'%.1f MB, saved %s' % (os.path.getsize(p) / 1e6, dt.datetime.fromtimestamp(os.path.getmtime(p), dt.timezone.utc).isoformat()[:16]) if os.path.exists(p) else 'MISSING'}")
    try:
        import json
        import gzip
        M = json.load(gzip.open(os.path.join(bt.CACHE, "cs2", "bo3_matches.json.gz"), "rt"))
        print(f"  bo3.gg matches: {len(M):,}, newest start {max((x.get('start_date') or '') for x in M)[:10]}, "
              f"from 10 Nov: {sum(1 for x in M if (x.get('start_date') or '') >= '2026-11-10'):,}")
    except Exception as e:
        print("  bo3.gg matches unreadable:", str(e)[:100])
    # boring / crypto tapes
    tp = bt.rjson(TAPES_HO, {}) or {}
    tm = tp.get("m") or {}
    uni = _ho_universe()
    print(f"\nboring/crypto universe {len(uni):,}, tapes read {sum(1 for k in uni if k in tm):,}, "
          f"cut short {sum(1 for x in tm.values() if x.get('cut')):,}, with no trade at all {sum(1 for x in tm.values() if not x.get('n')):,}")
    for t in TOPICS:
        ks = [k for k, m in uni.items() if calib.topic(m.get("q") or "") == t]
        print(f"  {t}: {len(ks):,} markets, tapes {sum(1 for k in ks if k in tm):,}")


# ================================================================ the one-time score
DRY = bool(os.environ.get("HO_DRY"))     # plumbing test on IN-SAMPLE games / markets (10 Oct - 9 Nov), never the holdout


def _draw_rows():
    """census.sports_rows, unchanged, but on games from 2026-11-10 on instead of the in-sample ones."""
    import census
    import ideas
    keep = ideas.in_sample
    lo, hi = (CUT - 30 * 86400, CUT) if DRY else (CUT, 9e12)
    ideas.in_sample = lambda ms: {k: m for k, m in ms.items() if lo <= (m.get("gst") or 0) < hi
                                  and ((m.get("end") or 0) < CUT if DRY else (m.get("end") or 0) >= CUT)}
    try:
        return census.sports_rows()
    finally:
        ideas.in_sample = keep


def _tape_back(cache):
    import informed

    def tape_fn(sg):           # newest first: page back until before the decision time (as cs2.py exam does)
        cid = sg["cid"]
        if cid not in cache:
            out, cur = [], None
            for _ in range(300):
                pr = {"condition_id": cid, "limit": 500}
                if cur:
                    pr["cursor"] = cur
                r, cur, _ = informed.trades_page(pr)
                out += r
                ts_ = [float(x.get("timestamp") or 0) for x in r]
                if not cur or not r or (ts_ and min(t / 1000 if t > 1e11 else t for t in ts_) < sg["t"] - 600):
                    break
            cache[cid] = out
        return cache[cid]
    return tape_fn


def score_draws(P):
    import census
    import drawsharp
    import exam
    ms, hist, rows, kinds = _draw_rows()
    base = [r for r in rows if r["kind"] == "draw" and r["h"] == "24h before start" and 0.15 <= r["p"] < 0.50]
    P(f"soccer_draw: {len(ms):,} sports markets with games from 2026-11-10 on, {len(base):,} draws at 15-50c 24h before kickoff")
    sig = [{"cid": r["mk"].get("cid"), "toks": r["mk"]["toks"], "oi": 0, "t": r["t"] - census.ENTRY_LAG,
            "end": r["mk"]["gst"], "pay": r["y"], "ev": r["ev"], "q": r["p"], "fee": r["fee"], "sport": r["sport"]}
           for r in base if r["mk"].get("cid")]
    cache, out = {}, {}
    for key, sel in (("soccer_draw", sig),
                     ("soccer_draw_mid", [g for g in sig if 0.22 <= g["q"] < 0.32 and g["sport"] not in drawsharp.BIG]),
                     ("soccer_draw_nofree", [g for g in sig if g["sport"] not in drawsharp.COVERED | drawsharp.BIG])):
        info = {}
        bets = exam.fills(sel, window=24 * 3600, tape_fn=_tape_back(cache), workers=10, info=info)
        P(f"  {key}: {len(sel)} signals, {len(bets)} with a real buy before kickoff, {info}")
        out[key] = exam.score(bets, key, tries=1, prereg=True, src="holdout21.py", log=False)
    return out


def score_tapes(P):
    import calib
    import exam
    import winners
    tp = bt.rjson(TAPES_HO, {}) or {}
    if DRY:
        import informed
        tp = bt.rjson(informed.TAPES, {}) or {}
    P(f"boring/crypto: {len(tp.get('m') or {}):,} trade lists of markets ending 2026-11-10 or later")
    out = {}
    for key, pre in (("crypto_no", winners.PRESETS[0]), ("boring_no", winners.PRESETS[2])):
        bets, skipped, info = winners.rule_bets(tp, calib.topic, *pre)
        P(f"  {key}: {len(bets)} bets, {skipped} signals with no real buy near the band")
        out[key] = exam.score(bets, key, tries=1, prereg=True, src="holdout21.py, winners.rule_bets", log=False)
    return out


def score_cs2(P):
    import cs2
    import exam
    if not DRY:
        os.environ["CS2_HOLDOUT"] = "1"
    rows = cs2.build()
    P(f"cs2: {len(rows):,} finished CS2 match-winner markets with games from 2026-11-10 on")
    out = {}
    for rule in cs2.RULES:
        if rule[0] not in ("fav24", "fav24b"):
            continue
        sel = cs2.picks(rows, rule)
        sig = [{"cid": r["cid"], "toks": r["toks"], "oi": s, "t": r["gst"] - hrs * 3600, "end": r["gst"],
                "pay": 1.0 if r["w"] == s else 0.0, "ev": r["ev"], "q": q, "fee": r["fee"]} for r, s, q, hrs in sel]
        info = {}
        bets = exam.fills(sig, window=3 * 3600, tape_fn=_tape_back({}), workers=10, info=info)
        P(f"  {rule[0]}: {len(sel)} chart picks, {len(bets)} real buys, {info}")
        out["cs2_fav_day" if rule[0] == "fav24" else "cs2_fav_day_b"] = exam.score(
            bets, rule[1], tries=1, prereg=True, src="holdout21.py, cs2 rule " + rule[0], log=False)
    return out


def score_dry():
    """Run every new scorer on in-sample data only, to catch crashes before the one real run."""
    assert DRY, "set HO_DRY=1"
    import exam
    cards = {}
    for f in (score_draws, score_tapes, score_cs2):
        cards.update(f(print))
    for k, c in cards.items():
        print(f"DRY {k}: {c['bets']} bets, per $100 {c.get('per100')}, bar {'PASS' if exam.bar_protocol(c) else 'FAIL'}")


def diag():
    """After the score: is the history list of games (Gamma, final volume $3,000+) kinder than what the live paper
    soccer_draw track really met? Joins the live paper bets (state/tracks.json) to the sports cache. Live data only."""
    import census
    import json
    d0 = os.path.join(bt.CACHE, census.SP_DIR)
    ms = (bt.rjson(os.path.join(d0, "markets.json.gz"), {}) or {}).get("markets", {})
    by_slug = {m.get("slug"): m for m in ms.values() if m.get("slug")}
    tr = trackstore.load(os.path.join(bt.ROOT, "state"))["soccer_draw"]["closed"]
    g = collections.defaultdict(lambda: [0, 0.0, 0.0, 0.0])      # bets, won, due (sum of prices), profit per $1 staked
    for c in tr:
        if (c.get("opened") or "") < "2026-11-09" or c.get("reason") != "resolved":
            continue
        m = by_slug.get(c.get("slug"))
        key = "not in the history list (final volume under $3,000 or missing)" if not m else \
            f"in the history list, final volume {'$3k-10k' if (m.get('vol') or 0) < 1e4 else '$10k-50k' if (m.get('vol') or 0) < 5e4 else '$50k+'}"
        e, won = c["entry"], 1.0 if (c.get("exit") or 0) > 0.5 else 0.0
        x = g[key]
        x[0] += 1
        x[1] += won
        x[2] += e
        x[3] += won - e - (c.get("entry_fee") or 0) / max(1e-9, c.get("shares") or 1)
    print("Live paper soccer_draw bets since 10 Nov, split by whether the history test's game list has them:")
    for k, (n, w, due, pr) in sorted(g.items()):
        print(f"  {k}: {n} bets, draws {int(w)} vs {due:.1f} the prices said, {100 * pr / due:+.2f} per $100")


def score():
    import btcheck
    import exam
    if DRY:
        return score_dry()
    if os.path.exists(LOCK):
        print("backtest/holdout.md exists: the holdout has been used. Not looking again.")
        return
    if bot.now() < dt.datetime(2026, 12, 21, tzinfo=dt.timezone.utc):
        print("Holdout closed until 2026-12-21.")
        return
    L = []

    def P(s=""):
        print(s, flush=True)
        L.append(s)
    P(f"# Holdout run {bot.iso(bot.now())}\n")
    P("## mention_no and panic_fade_10c (btcheck.holdout, its own text below)\n")
    btcheck.holdout()
    with open(LOCK) as fh:
        L.append(fh.read())
    cards = {}
    for f in (score_draws, score_tapes, score_cs2):
        try:
            cards.update(f(P))
        except Exception as e:
            import traceback
            traceback.print_exc()
            P(f"FAILED {f.__name__}: {str(e)[:300]}")
    try:
        import combo
        c = combo.holdout()
        if c:
            cards["combo_moving"] = c
    except Exception as e:
        import traceback
        traceback.print_exc()
        P(f"FAILED combo.holdout: {str(e)[:300]}")
    P("\n## Cards\n")
    for k, c in cards.items():
        P(f"### {k}\n```\n{exam.card_text(c)}\n```")
        P(f"PROTOCOL 5 bar (ahead, luck-range low end above -$5 per $100): {'PASS' if exam.bar_protocol(c) else 'FAIL'}\n")
    P("\n## One line each\n")
    for k, c in cards.items():
        P(f"- {k}: {c['bets']} bets, {c['groups']} separate, per $100 {c.get('per100')}, luck range "
          f"{c.get('lo100')} to {c.get('hi100')}, verdict {c['verdict']}, bar {'PASS' if exam.bar_protocol(c) else 'FAIL'}")
    with open(LOCK, "a") as fh:
        fh.write("\n" + "\n".join(L[1:]) + "\n")
    print("\n===== FULL holdout.md =====\n" + open(LOCK).read())


CMDS = {"events": fetch_events, "sports": fetch_sports, "cs2": fetch_cs2, "tapes": fetch_tapes, "check": check, "hprobe": hprobe,
     "a": lambda: (bt.fetch(), fetch_events(), fetch_cs2(), fetch_tapes()), "b": lambda: (fetch_sports(), check()),
     "c": lambda: (fetch_events(), fetch_tapes(), fetch_sports(), check()),
     "score": score, "diag": diag, "dry": lambda: (os.environ.__setitem__("HO_DRY", "1"), globals().__setitem__("DRY", True), score_dry())}


if __name__ == "__main__":
    CMDS[sys.argv[1] if len(sys.argv) > 1 else "check"]()
