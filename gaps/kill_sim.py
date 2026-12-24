"""Independent rebuild of rules W and P (gaps/late_rule.md) from the rule text alone, plus attack variants.
run: python3 gaps/kill_sim.py            (needs bt_cache/gap_late and bt_cache/stg/{nba,ncaamb,ncaawb} pulled)
All prices in cents of OUR side. plays row = [wall, period, clock s, away, home]; candle row = [end ts, bid, ask, vol, low bid, high ask]."""
import json, gzip, glob, math, bisect, collections, datetime, random, pickle, os, sys
D = 'bt_cache/'
LG = {'nba': ('KXNBAGAME', 2.0, 4, 12), 'ncaamb': ('KXNCAAMBGAME', 1.75, 2, 20), 'ncaawb': ('KXNCAAWBGAME', 1.9, 4, 10)}
def L(f): return json.load(gzip.open(f))

def load(lg):
    S = LG[lg][0]; o = {}
    m, K, E, M, T = {}, {}, {}, {}, {}
    for d in (f'stg/{lg}', f'gap_late/new/{lg}'):
        m.update(L(D + d + '/match.json.gz')); K.update(L(D + f'{d}/k_{S}.json.gz')); E.update(L(D + d + '/espn_games.json.gz'))
        for f in sorted(glob.glob(D + d + '/min_*')): M.update(L(f))
    for f in sorted(glob.glob(D + f'gap_late/tr_{lg}_*')): T.update(L(f))
    P = L(D + f'gap_late/plays_{lg}.json.gz')
    for k, (e, side) in m.items():
        t = T.get(k)
        ms = {x['t']: x for x in K.get(k, [])}
        tk = t['tk'] if t else next((x for x in ms if x in M), None)
        o[k] = dict(lg=lg, g=k, e=e, side=side, tk=tk, res=ms.get(tk, {}).get('res'), plays=P.get(e), mins=M.get(tk), tr=t and t['tr'], a=t and t['a'], b=t and t['b'], E=E.get(e), K=K.get(k))
    return o

def left_min(lg, per, clk):
    n, q = LG[lg][2:]
    return None if per > n else ((n - per) * q * 60 + clk) / 60

def sim(g, line=None, sgn=1, lag=60, zmin=3.0, maxmin=12, lo=85, hi=98, usd=25., stand=60, start=3, fill='rule', need=0,
        maxage=900, first_only=False, one_bid=False, feek=None, mono=False, detail=False, worse=0, usd_min=0):
    """g: dict with plays, mins, tr, side (the team of the yes contract), res. Returns bet dict or None."""
    lg = g['lg']; pl = g['plays']; sw = LG[lg][1]
    if not pl or not g['mins'] or not g['tr'] or g['res'] not in ('yes', 'no'): return None
    W = [p[0] for p in pl]; tr = g['tr']; TT = [t[0] for t in tr]
    if any(W[i] > W[i+1] for i in range(len(W)-1)):
        if g.get('_s') is None:
            g['_s'] = sorted(range(len(pl)), key=lambda i: (W[i], i))
        pl = [pl[i] for i in g['_s']]; W = [p[0] for p in pl]
    got = []; spent = 0; sidepick = None; looks = 0
    for r in g['mins']:
        T, b, a = r[0], r[1], r[2]
        if b is None or a is None: continue
        i = bisect.bisect_right(W, T - lag) - 1
        if i < 0 or T - lag - W[i] > maxage: continue
        _, per, clk, aw, ho = pl[i]
        ml = left_min(lg, per, clk)
        if ml is None or ml <= 0 or ml > maxmin: continue
        if a - b > 10 or a <= 0 or b <= 0 or a>=100: 
            if a - b > 10: continue
        mid = (a + b) / 2
        if mid == 50: continue
        yes = mid > 50
        lead = (ho - aw) if g['side'] == 'home' else (aw - ho)
        if line is not None: lead = lead - line
        if not yes: lead = -lead; B, A = 100 - a, 100 - b
        else: B, A = b, a
        if not (lo <= B < hi): continue
        z = lead / (sw * math.sqrt(ml + .25))
        if z < zmin: continue
        if sidepick is not None and yes != sidepick: continue
        front = A - B > 1.0001
        px = B + 1 if front else B
        looks += 1
        j0 = bisect.bisect_left(TT, T + start); j1 = bisect.bisect_left(TT, T + start + stand)
        q = 0; ts = None; below = 0
        for j in range(j0, j1):
            t = tr[j]
            if (t[3] == 0) != yes: continue          # taker must be selling our side
            p = t[1] / 10 if yes else 100 - t[1] / 10
            if fill == 'rule': ok = p <= px + 1e-6 if front else p < px - 1e-6
            elif fill == 'below': ok = p < px - 1e-6
            if p < px - 1e-6: below += t[2]
            if ok: q += t[2]; ts = ts or t[0]
        if fill == 'below' and below < max(need, 1e-9): continue
        if need: q = max(0, below - need) 
        pay = px + worse
        q = min(q, (usd - spent) / (pay / 100))
        if q <= 1e-9: continue
        sidepick = yes; spent += q * pay / 100
        got.append((T, ts, pay, q, z, ml, lead, B, A))
        if first_only or spent >= usd - .01: break
    if not got: return None
    win = (g['res'] == 'yes') == sidepick
    k = feek if feek is not None else (0 if lg == 'ncaawb' else .0175)
    fee = sum(k * q * p/100 * (1 - p/100) for _, _, p, q, *_ in got)
    n = sum(x[3] for x in got)
    return dict(g=g['g'], lg=lg, day=datetime.datetime.fromtimestamp(got[0][0] - 8*3600, datetime.timezone.utc).strftime('%Y-%m-%d'), t=got[0][0], win=win, cost=spent, n=n, fee=fee,
                pnl=(n if win else 0) - spent - fee, z=got[0][4], ml=got[0][5], lead=got[0][6], px=100*spent/n, got=got, yes=sidepick, end=g['plays'][-1][0], lk=g.get('lk') or g['g'])

def show(bs, name=''):
    if not bs: print(f'{name:28s} none'); return
    c = sum(b['cost'] for b in bs); p = sum(b['pnl'] for b in bs); l = sum(not b['win'] for b in bs)
    print(f"{name:28s} n {len(bs):5d} lost {l:3d} staked {c:8.0f} pnl {p:+8.2f} per100 {100*p/c:+6.2f} avgpx {sum(b['px'] for b in bs)/len(bs):.1f}")

def cache():
    f = 'bt_cache/gap_kill/games.pkl'; os.makedirs('bt_cache/gap_kill', exist_ok=True)
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    G = {lg: load(lg) for lg in LG}; pickle.dump(G, open(f, 'wb')); return G

if __name__ == '__main__':
    G = cache(); al = []
    for lg in LG:
        bs = [b for g in G[lg].values() if (b := sim(g))]; al += bs; show(bs, lg)
    show(al, 'W all'); pickle.dump(al, open('bt_cache/gap_kill/w.pkl', 'wb'))
