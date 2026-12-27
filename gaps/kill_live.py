"""Live order book recorder for rules W and P. Read only: public prices, no key, no orders.
Start:  /home/user/wt/probe.sh gap_kill_live_<minutes>      (at most 270 a run; saves bt_cache/gap_kill/book_<start>.jsonl.gz in release gap-store-kill)
Score:  python3 gaps/kill_live.py score bt_cache/gap_kill/book_*.jsonl.gz
About every 4 s it stores, only on change: ["b", t, ticker, yes bids, no bids] (best 6 levels, [cents, contracts]) of the winner markets of games
in play and of spread rungs whose bid is 60c or more on one side, and ["s", t, event, score facts] from Kalshi's own live score."""
import collections, datetime as dt, glob, gzip, json, math, os, sys, time
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(H)]
import stages, yesno, late
kget, its = yesno.kget, stages.its
DIR = 'bt_cache/gap_kill'; LG = {'KXNBA': 'nba', 'KXNCAAMB': 'ncaamb', 'KXNCAAWB': 'ncaawb'}
SW = {'nba': 2.0, 'ncaamb': 1.75, 'ncaawb': 1.9}; PER = {'nba': (4, 720), 'ncaamb': (2, 1200), 'ncaawb': (4, 600)}
def lg(tk): return next(LG[k] for k in LG if tk.startswith(k))
def cents(rows):
    return [[round(float(p)*100, 1), round(float(q), 1)] for p, q in (rows or [])][-6:][::-1]          # Kalshi lists worst to best
def books(ex, tks):
    def batch(x):
        try:
            r = kget('/markets/orderbooks?'+'&'.join('tickers='+k for k in x)); return [(o['ticker'], (o.get('orderbook_fp') or o.get('orderbook') or {})) for o in r.get('orderbooks') or []]
        except Exception as e:
            if books.batch: print('batch books:', str(e)[:120], flush=True)
            return None
    def one(t):
        try: return t, (kget(f'/markets/{t}/orderbook', {'depth': 6}).get('orderbook_fp') or {})
        except Exception: return t, None
    if books.batch:
        out = list(ex.map(batch, [tks[i:i+100] for i in range(0, len(tks), 100)]))
        if any(o for o in out): return [y for o in out if o for y in o]
        books.batch = False; print('no batch books, one call each', flush=True)
    w = [t for t in tks if 'GAME-' in t]; r = [t for t in tks if 'GAME-' not in t]; n = max(0, 70-len(w)); i = books.turn % max(1, len(r)); books.turn += n
    return list(ex.map(one, w[:70]+(r[i:]+r[:i])[:n]))        # every winner market each round, the spread rungs in turns
books.batch = True; books.turn = 0
def games(span):
    since = (dt.datetime.now(dt.timezone.utc)-dt.timedelta(hours=4)).strftime('%Y-%m-%dT%H:%M:%SZ'); out = {}; cur = None
    for _ in range(20):
        r = kget('/milestones', {'limit': 500, 'category': 'Sports', 'type': 'basketball_game', 'minimum_start_date': since, **({'cursor': cur} if cur else {})}); rows = r.get('milestones') or []
        for m in rows:
            ev = [e for e in (m.get('primary_event_tickers') or [])+(m.get('related_event_tickers') or []) if any(e.startswith(k+'GAME-') for k in LG)]; st = its(m.get('start_date'))
            if ev and st and st < time.time()+span: out[m['id']] = (ev[0], st)
        cur = r.get('cursor')
        if not cur or not rows: break
    return out
def run(minutes, demo=False):
    """demo: also treats games up to two days ahead as in play, to test the book reading when nothing is on"""
    os.makedirs(DIR, exist_ok=True); t0 = time.time(); end = t0+minutes*60; fn = f'{DIR}/book_{int(t0)}.jsonl.gz'; f = gzip.open(fn, 'wt'); last = {}; n = 0; px = {}; ms = {}; mk = {}; done = set(); tg = tp = 0; seen = set(); err = collections.Counter()
    def put(*x):
        if last.get((x[0], x[2])) != x[3:]: last[x[0], x[2]] = x[3:]; f.write(json.dumps(x)+'\n')
    with ThreadPoolExecutor(8) as ex:
        while time.time() < end:
            t = time.time()
            if t-tg > 600:
                tg = t
                try: ms.update(games(2*86400 if demo else 900))
                except Exception as e: err[str(e)[:60]] += 1
                for i, (ev, st) in ms.items():
                    if ev in mk: continue
                    a, b = ev.split('GAME-'); mk[ev] = []
                    for s in ('GAME-', 'SPREAD-'):
                        try:
                            for m in kget('/markets', {'event_ticker': a+s+b, 'limit': 100}).get('markets') or []:
                                mk[ev].append(m['ticker']); f.write(json.dumps(['m', t, m['ticker'], ev, m.get('yes_sub_title'), m.get('floor_strike'), m.get('custom_strike')])+'\n')
                        except Exception as e: err[str(e)[:60]] += 1
                print(f'{(t-t0)/60:.0f} min: games {len(ms)}, markets {sum(map(len, mk.values()))}', flush=True)
            if demo: seen |= set(list(mk)[:12])
            live = {i: e for i, (e, st) in ms.items() if st < t+300 and e not in done}
            ids = list(live)
            for i in range(0, len(ids), 50):
                try: r = kget('/live_data/batch', {'milestone_ids': ids[i:i+50]})
                except Exception as e: err[str(e)[:60]] += 1; continue
                for d in r.get('live_datas') or r.get('live_data') or []:
                    x = d.get('details') or {}; ev = ms[d['milestone_id']][0]
                    put('s', round(time.time(), 1), ev, *[x.get(k) for k in ('status', 'period', 'period_remaining_time', 'away_points', 'home_points', 'score_last_updated_ts')])
                    if x.get('status') in ('closed', 'complete', 'ended'): done.add(ev)
                    if x.get('status') == 'inprogress': seen.add(ev)
            act = [e for e in seen if e not in done]; spread = [k for e in act for k in mk[e] if 'SPREAD' in k]
            if t-tp > 45 and spread:       # which rungs are near 85c+? one cheap price call per 90
                tp = t
                for i in range(0, len(spread), 90):
                    try:
                        for m in kget('/markets', {'tickers': ','.join(spread[i:i+90]), 'limit': 100}).get('markets') or []: px[m['ticker']] = (float(m.get('yes_bid_dollars') or 0), float(m.get('yes_ask_dollars') or 1))
                    except Exception as e: err[str(e)[:60]] += 1
            want = [k for e in act for k in mk[e] if 'GAME-' in k]+[k for k in spread if k in px and (.75 <= px[k][0] <= .985 or .015 <= px[k][1] <= .25)]
            for k, b in (books(ex, want) if want else []):
                if b: put('b', round(time.time(), 1), k, cents(b.get('yes_dollars')), cents(b.get('no_dollars')))
                else: err['no book'] += 1
            n += 1
            if n % 60 == 0: print(f'{(time.time()-t0)/60:.0f} min: round {n}, in play {len(act)}, books a round {len(want)}, round took {time.time()-t:.1f} s, errors {dict(err.most_common(3))}', flush=True); f.flush()
            time.sleep(max(0, 4-(time.time()-t)))
        ks = sorted({k for t_, k in last if t_ == 'b'}); print('trades of', len(ks), flush=True)
        for k, tr in zip(ks, ex.map(lambda k: late.tape(k, t0, time.time()), ks)): f.write(json.dumps(['t', 0, k, tr])+'\n')
    f.close(); print('saved', fn, 'books', len(ks), 'games in play seen', len(seen), dict(err.most_common(5)))
def score(files, usd=25):
    """Rule W on the winner markets with the true queue: we wait behind every contract shown at our price, at the moment we join."""
    for fn in files:
        S, B, T = collections.defaultdict(list), collections.defaultdict(list), {}
        try:
            for l in gzip.open(fn, 'rt'):
                r = json.loads(l)
                if r[0] == 's': S[r[2]].append(r)
                elif r[0] == 'b': B[r[2]].append(r)
                elif r[0] == 't': T[r[2]] = r[3] or []
        except EOFError: print('cut file', fn)
        print(fn, 'games', len(S), 'books', len(B)); tot = collections.Counter()
        for k, bs in B.items():
            if 'GAME-' not in k: continue
            ev = k.rsplit('-', 1)[0]; ss = S.get(ev)
            if not ss: continue
            code = k.rsplit('-', 1)[1]; home = ev.endswith(code); L = lg(k); np, pl = PER[L]; gt = 0
            for x in ss:
                if x[3] != 'inprogress' or x[1] < gt+60 or x[4] is None or x[4] > np: continue
                c = late.clock_s(x[5]); left = (np-x[4])*pl+(c or 0)
                if not 0 < left <= 720: continue
                gt = x[1]; lead = (x[7]-x[6])*(1 if home else -1)
                if lead <= 0: continue                                                              # each team has its own market: only its yes side here
                T0 = gt+60; b = next((y for y in reversed(bs) if y[1] <= T0), None)                  # score 60 s old
                if not b or not b[3] or not b[4]: continue
                bid, ask = b[3][0][0], 100-b[4][0][0]; z = lead/(SW[L]*math.sqrt(left/60+.25))
                if not (85 <= bid < 98 and z >= 3 and ask-bid <= 10): continue
                front = ask-bid > 1; p = bid+1 if front else bid; ahead = 0 if front else b[3][0][1]; tot['looks'] += 1; tot['front'] += front
                sold = sum(q for ts, yp, q, yes in T.get(k, []) if T0+3 <= ts < T0+63 and not yes and yp/10 <= p); got = max(0, sold-ahead)
                over = any(T0 < y[1] <= T0+60 and y[3] and y[3][0][0] > p for y in bs)
                tot['bought'] += got > 0; tot['outbid within a minute'] += over
                print(f'  {k} left {left/60:.1f} lead {lead} z {z:.1f} bid {bid} x {b[3][0][1]} ask {ask} x {b[4][0][1]} ours {p}, ahead of us {ahead}, sold {sold:.0f}, we get {min(got, usd/p*100):.0f}{", outbid" if over else ""}')
        print(dict(tot))
def calendar(days=8):
    """How many games ESPN lists per league, day and 4-hour block (UTC), to pick the evenings worth recording. Probe gap_kill_calendar"""
    now = dt.datetime.now(dt.timezone.utc)
    for n in range(days):
        d = (now+dt.timedelta(days=n)).strftime('%Y%m%d'); c = collections.Counter(); tot = collections.Counter()
        for L, path, more in (('nba', 'nba', ''), ('men', 'mens-college-basketball', '&groups=50&limit=400'), ('women', 'womens-college-basketball', '&groups=50&limit=400')):
            for e in stages.ejson(f'{stages.ESPN}basketball/{path}/scoreboard?dates={d}{more}').get('events') or []:
                tot[L] += 1; h = int(e['date'][11:13]); c[f'{e["date"][8:10]}. {h//4*4:02d}-{h//4*4+4:02d}'] += 1
        print(d, dict(tot), dict(sorted(c.items())), flush=True)
def lag():
    """Mark 1 of ringer_rule.md: seconds from a play (ESPN's own time stamp) to the moment we read the new score from Kalshi. Runs on GitHub: probe gap_kill_lag"""
    P = collections.defaultdict(list)
    for fn in sorted(glob.glob(DIR+'/book_*.jsonl.gz')):
        try:
            for l in gzip.open(fn, 'rt'):
                if l.startswith('["s"'):
                    r = json.loads(l)
                    if r[3] == 'inprogress' and r[6] is not None: P[r[2]].append((r[1], r[6], r[7]))
        except EOFError: print('cut file', fn)
    out, E = {}, {}
    for ev, ss in P.items():
        L = lg(ev); g = None
        for d in (ss[0][0], ss[0][0]-86400):
            k = L, int(d//86400)
            if k not in E:
                E[k] = []
                for x in stages.espn_day(L, d):
                    j = stages.ejson(f"{stages.ESPN}{stages.SPORTS[L][0]}/summary?event={x['id']}"); f = {}
                    for q in j.get('plays') or []:
                        w = its(q.get('wallclock'))
                        if w: f.setdefault((q.get('awayScore'), q.get('homeScore')), w)
                    E[k].append(f)
            for f in E[k]:                                   # the ESPN game that shares most scores at about the same time
                n = sum((a, h) in f and abs(f[a, h]-t) < 900 for t, a, h in ss)
                if n > 5 and (g is None or n > g[0]): g = n, f
        if not g: print(ev, 'no ESPN game'); continue
        seen, o = {(ss[0][1], ss[0][2])}, []                 # the first score was already up when we started
        for t, a, h in ss:
            if (a, h) not in seen and (a, h) in g[1]: o.append(round(t-g[1][a, h], 1))
            seen.add((a, h))
        out[ev] = o; q = sorted(o); print(ev, 'scores', len(o), 'middle', q[len(q)//2], '9 in 10 within', q[int(.9*len(q))], 'worst', q[-1], 'over 120 s', sum(x > 120 for x in o), flush=True)
    q = sorted(x for o in out.values() for x in o)
    if q: print('ALL games', len(out), 'scores', len(q), 'middle', q[len(q)//2], '9 in 10 within', q[int(.9*len(q))], 'over 120 s', sum(x > 120 for x in q))
if __name__ == '__main__':
    if sys.argv[1] == 'score': score(sys.argv[2:])
    else: run(float(sys.argv[1]), 'demo' in sys.argv)
