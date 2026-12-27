#!/usr/bin/env python3
"""Attack on rules W and P, the network part (runs as probe gap_kill_<what>_...). Read only, no orders, no key.
  fees                     fee type of every series used, fee changes, basketball series list
  fresh_<league>           games the claim never held (before its start, after its end): minutes, plays, trades, spread rungs
  rungs_<league>_<n>_<k>   spread rungs of k more games from place n in the blind order (never fetched before)
  wnba                     trades for the WNBA sanity check
  live_<minutes>           order book recorder (gaps/kill_live.py)"""
import collections, hashlib, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(H)]
import stages, yesno, tennis, late
DIR = 'bt_cache/gap_kill'; T0 = time.time()
rj, wj, its, kget = stages.rj, stages.wj, stages.its, yesno.kget
SER = {'nba': 'KXNBA', 'ncaamb': 'KXNCAAMB', 'ncaawb': 'KXNCAAWB', 'wnba': 'KXWNBA'}
SIG = {'nba': 2.0, 'ncaamb': 1.75, 'ncaawb': 1.9, 'wnba': 1.9}
PER = {'nba': (4, 720), 'ncaamb': (2, 1200), 'ncaawb': (4, 600), 'wnba': (4, 600)}
def mins(): return f'{(time.time()-T0)/60:.0f} min'
def fees():
    for s in SER.values():
        for k in ('GAME', 'SPREAD', 'TOTAL'):
            try:
                x = kget(f'/series/{s}{k}', {}).get('series') or {}; print(s+k, {a: x.get(a) for a in ('fee_type', 'fee_multiplier', 'title')})
            except Exception as e: print(s+k, str(e)[:90])
            try: print('   changes', json.dumps(kget('/series/fee_changes', {'series_ticker': s+k, 'show_historical': 'true'}))[:600])
            except Exception as e: print('   changes', str(e)[:90])
    r = kget('/series', {'category': 'Sports'}).get('series') or []
    print(len(r)); print([(x['ticker'], x.get('title')) for x in r if re.search('NCAA|NBA|MARMAD|college basket', x['ticker']+str(x.get('title')), re.I)][:150])
    m = (kget('/markets', {'series_ticker': 'KXNBAGAME', 'status': 'open', 'limit': 5}).get('markets') or [])
    if m: print(json.dumps(m[0])[:2500]); print(json.dumps(kget(f"/markets/{m[0]['ticker']}/orderbook", {}))[:800])
def left(sp, n, c): a, q = PER[sp]; return (a-n)*q+c if n <= a else -1
def rungs(sp, gs, name):
    """gs: [(event, code of the yes team, side, plays)]"""
    ser = SER[sp]+'SPREAD'; evs = stages.k_events(ser, 720); want = []; no = 0
    for ev, code, side, pl in gs:
        ms = evs.get(ser+'-'+ev.split('-', 1)[1]); p = next((p for p in pl if 0 < left(sp, p[1], p[2]) <= 720), None)
        if not ms or not p: no += 1; continue
        lead = (p[4]-p[3])*(1 if side == 'home' else -1); z0 = SIG[sp]*(left(sp, p[1], p[2])/60+.25)**.5
        for m in ms:
            x = re.findall(r'\d+(?:\.\d+)?', m['w']); 
            if not x: continue
            ln = float(x[-1]); sg = 1 if re.sub(r'\d+$', '', m['t'].rsplit('-', 1)[1]) == code else -1
            if 2 <= abs(sg*lead-ln)/z0 <= 5: want.append(dict(t=m['t'], g=ev, line=ln, sg=sg, res=m['res'], w=m['w'], a=p[0]-120, b=pl[-1][0]+300))
    print(ser, 'games', len(gs), 'without rungs', no, 'rungs', len(want), flush=True); out = []
    def one(r):
        m = tennis.k_minutes(ser, r['t'], r['a'], r['b']); return {**r, 'part': 1, 'mins': m, 'tr': late.tape(r['t'], r['a'], r['b']) if m else []}
    with ThreadPoolExecutor(8) as ex:
        for o in ex.map(one, want):
            out.append(o)
            if len(out) % 500 == 0: print(' ', len(out), mins(), flush=True); wj(name, out)
            if time.time()-T0 > 230*60: break
    wj(name, out); print('saved', len(out), 'unread tapes', sum(o['tr'] is None for o in out), 'no minutes', sum(not o['mins'] for o in out), mins(), flush=True)
def fresh(sp, lo='2025-10-01', hi='2026-12-22'):
    if sp != 'nba': lo = '2025-11-05'
    ser = SER[sp]+'GAME'; f = lambda d: time.mktime(time.strptime(d, '%Y-%m-%d'))-time.timezone
    ev = {k: v for k, v in stages.k_events(ser, 720).items()}
    if sp == 'wnba': lo = '2030-01-01'
    c = {k: v for k, v in ev.items() if v[0]['close'] < f(lo) or v[0]['close'] > f(hi)}
    print(sp, 'events', len(ev), 'fresh', len(c), 'first', min((v[0]['close'], k) for k, v in ev.items()) if ev else None, flush=True)
    ds = sorted({(v[0]['close']//86400+d)*86400 for v in c.values() for d in (-1, 0)}); games = {}
    def day(d):
        try: return stages.espn_day(sp, d)
        except Exception as e: print('day', d, str(e)[:80]); return []
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(day, ds): games.update({g['id']: g for g in r})
    def pl(g):
        try: return g, late.one_game(sp, g)
        except Exception as e: return g, []
    P = {}
    with ThreadPoolExecutor(8) as ex:
        for g, r in ex.map(pl, games): P[g] = r; games[g]['ends'] = [[n, 0, 0, 0] for n in sorted({x[1] for x in r})]
    mt = stages.match_espn(c, games); print('espn games', len(games), 'matched', len(mt), mins(), flush=True); out = []; info = []
    def one(k):
        g, side = mt[k]; p = P[g]; m = sorted(c[k], key=lambda x: x['t'])[0]; q = next((x for x in p if 0 < left(sp, x[1], x[2]) <= 720), None)
        if not q: return dict(g=k, e=g, side=side, tk=m['t'], res=m['res'], plays=p, mins=None, tr=None)
        a, b = q[0]-120, p[-1][0]+300; mi = tennis.k_minutes(ser, m['t'], a, b)
        return dict(g=k, e=g, side=side, tk=m['t'], res=m['res'], plays=p, mins=mi, tr=late.tape(m['t'], a, b) if mi else [], K=c[k], E=games[g])
    with ThreadPoolExecutor(8) as ex: out = list(ex.map(one, mt))
    wj(f'{DIR}/fresh_{sp}.json.gz', out); print('saved', len(out), 'unread', sum(o['tr'] is None for o in out), mins(), flush=True)
    rungs(sp, [(o['g'], o['tk'].rsplit('-', 1)[1], o['side'], o['plays']) for o in out], f'{DIR}/freshrungs_{sp}.json.gz')
def more(sp, n, k):
    import late_look
    os.system(f'STORE_TAG= python3 store.py pull bt_cache/stg/{sp}'); os.system('STORE_TAG=gap-store python3 store.py pull bt_cache/gap_late')
    gs = sorted(late_look.games(sp), key=lambda g: hashlib.sha1(g['ev'].encode()).hexdigest())[n:n+k]
    print(sp, 'games', len(gs), flush=True); pl = rj(f'bt_cache/gap_late/plays_{sp}.json.gz'); mt = {}
    for r in ('bt_cache/gap_late/new', 'bt_cache/stg'): mt.update(rj(f'{r}/{sp}/match.json.gz') or {})
    rungs(sp, [(g['ev'], g['yes']['t'].rsplit('-', 1)[1], g['side'], pl[mt[g['ev']][0]]) for g in gs], f'{DIR}/more_{sp}_{n}.json.gz')
if __name__ == '__main__':
    os.makedirs(DIR, exist_ok=True); a = sys.argv[1:]
    if a[0] == 'fees': fees()
    elif a[0] == 'fresh': [fresh(s) for s in a[1:]]
    elif a[0] == 'rungs': more(a[1], int(a[2]), int(a[3]))
    elif a[0] == 'lag': import kill_live; kill_live.lag()
    elif a[0] == 'calendar': import kill_live; kill_live.calendar()
    elif a[0] == 'live': import kill_live; kill_live.run(float(a[1]), 'demo' in a)
