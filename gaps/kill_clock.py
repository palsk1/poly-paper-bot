"""Attack a: are ESPN's play time stamps true? Uses price moves against score moves, game by game, and older scores."""
from kill_sim import *
import statistics as st
def q(x): x = sorted(x); return [round(x[int(len(x)*f)], 1) for f in (.01, .05, .25, .5, .75, .95, .99)] if x else None
def offset(g):
    """the shift s (s, positive = price moves AFTER the stamp) whose score path fits the minute-price path best"""
    P = g['plays']; W = [p[0] for p in P]; sg = 1 if g['side'] == 'home' else -1
    m = [(r[0], (r[1]+r[2])/2) for r in g['mins'] if r[1] is not None and r[2] is not None and r[2]-r[1] <= 10]
    m = [(t, max(2, min(98, p))) for t, p in m if W[0]+300 < t < W[-1]-60]
    prs = [(a, b) for a, b in zip(m, m[1:]) if b[0]-a[0] == 60 and 5 < a[1] < 95]
    if len(prs) < 25: return None
    lo = lambda p: math.log(p/(100-p))
    best = []
    for s in range(-420, 421, 30):
        X = []; Y = []
        for a, b in prs:
            i, j = bisect.bisect_right(W, a[0]-s)-1, bisect.bisect_right(W, b[0]-s)-1
            if i < 0: continue
            X.append(sg*((P[j][4]-P[j][3])-(P[i][4]-P[i][3]))); Y.append(lo(b[1])-lo(a[1]))
        try: best.append((st.correlation(X, Y), s))
        except Exception: pass
    if not best: return None
    c, s = max(best); return s, c
if __name__ == '__main__':
    G = cache(); W = {b['g']: b for b in pickle.load(open('bt_cache/gap_kill/w.pkl', 'rb'))}
    for lg in LG:
        gs = list(G[lg].values()); o = {}
        for g in gs:
            if g['plays'] and g['mins'] and g['plays'][-1][0]: 
                r = offset(g)
                if r and r[1] > .5: o[g['g']] = r[0]
        pickle.dump(o, open(f'bt_cache/gap_kill/off_{lg}.pkl', 'wb'))
        print(lg, 'games fitted', len(o), 'spread of best shift (s) 1/5/25/50/75/95/99:', q(list(o.values())), 'shift -60 or less (stamp LATE)', sum(v <= -60 for v in o.values()), '+60 or more (stamp EARLY = leak)', sum(v >= 60 for v in o.values()))
        # how long after ESPN's last play did the market close / the price settle
        cl = [g['K'][0]['close']-g['plays'][-1][0] for g in gs if g['K'] and g['plays']]; print('  close minus last play s', q(cl))
        cor = dec = 0; jam = []
        for g in gs:
            p = g['plays'] or []
            for a, b in zip(p, p[1:]):
                if b[3] < a[3] or b[4] < a[4]: dec += 1; break
            jam.append(len({x[0] for x in p})/max(1, len(p)))
        print('  games where the score ever goes down', dec, ' distinct stamps per play', q(jam))
        bs = [b for k, b in W.items() if b['lg'] == lg]
        for nm, f in (('bet, stamp early 60+', lambda k: o.get(k, 0) >= 60), ('bet, stamp fine', lambda k: k in o and abs(o[k]) < 60), ('bet, stamp late', lambda k: o.get(k, 0) <= -60), ('bet, not fitted', lambda k: k not in o)):
            show([b for b in bs if f(b['g'])], '  ' + nm)
    for lag in (0, 60, 120, 180, 240, 300, 420):
        show([b for lg in LG for g in G[lg].values() if (b := sim(g, lag=lag))], f'W score {lag}s old')
    for lg in LG: show([b for g in G[lg].values() if (b := sim(g, lag=300))], f'W 300 s {lg}')
