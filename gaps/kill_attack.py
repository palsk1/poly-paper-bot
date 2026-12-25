"""Attacks c to f on the rebuilt rules."""
from kill_sim import *
from kill_p import rungs
import statistics as st
def ci(bs, key='lk'):      # $ per 100 with games (or days) as the unit
    g = collections.defaultdict(lambda: [0, 0]); 
    for b in bs: g[b[key]][0] += b['pnl']; g[b[key]][1] += b['cost']
    C = sum(v[1] for v in g.values()); r = sum(v[0] for v in g.values())/C; se = math.sqrt(sum((p-r*c)**2 for p, c in g.values()))/C
    return f'{100*r:+.2f} [{100*(r-1.645*se):+.2f},{100*(r+1.645*se):+.2f}] on {len(g)} {key}'
def binom(bs):
    n = len(bs); l = sum(not b['win'] for b in bs); be = st.mean((b['cost']+b['fee'])/b['n'] for b in bs); 
    p = 1-be; tail = sum(math.exp(math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)+k*math.log(p)+(n-k)*math.log(1-p)) for k in range(l+1))
    return f'bets {n} lost {l}, break-even losses {n*p:.1f}, chance of this few by luck {tail:.4f}'
def orderfee(b, k):        # one order a minute, each rounded up to a cent
    return sum(math.ceil(100*k*q*p/100*(1-p/100)-1e-9)/100 for _, _, p, q, *_ in b['got']) if k else 0
if __name__ == '__main__':
    G = cache(); GS = [g for lg in LG for g in G[lg].values()]; RS = [r for lg in LG for r in rungs(lg, G)]
    def W(**k): return [b for g in GS if (b := sim(g, **k))]
    def P(**k): return [dict(b, new=r['new']) for r in RS if (b := sim(r, line=r['line'], **k))]
    for nm, F in (('W', W), ('P', P)):
        print('=====', nm)
        for t, k in (('rule', {}), ('only trades strictly below', dict(fill='below')), ('below, needs 500 sold below first', dict(fill='below', need=500)), ('below, needs 2000 first', dict(fill='below', need=2000)),
                     ('first look only', dict(first_only=True)), ('first filled minute only', dict(one_bid=True)), ('below + 1c worse', dict(fill='below', worse=1)), ('1c worse', dict(worse=1)), ('$5 a bet', dict(usd=5)), ('$10 a bet', dict(usd=10)), ('start 10 s late', dict(start=10)), ('start 20 s late', dict(start=20)), ('fee 0.07', dict(feek=.07)), ('fee everywhere .0175', dict(feek=.0175))):
            if 'one_bid' in k: bs = [dict(b) for b in F()]; bs = [b for b in bs]; 
            else: bs = F(**k)
            if 'one_bid' in k:
                for b in bs: g0 = b['got'][:1]; b['got'] = g0; b['cost'] = g0[0][2]*g0[0][3]/100; b['n'] = g0[0][3]; b['fee'] = (0 if b['lg'] == 'ncaawb' else .0175)*b['n']*g0[0][2]/100*(1-g0[0][2]/100); b['pnl'] = (b['n'] if b['win'] else 0)-b['cost']-b['fee']; 
            show(bs, t); print(' '*30, ci(bs))
            if t in ('rule', 'only trades strictly below', '$5 a bet', '$10 a bet'):
                x = [dict(b, pnl=b['pnl']+b['fee']-orderfee(b, 0 if b['lg'] == 'ncaawb' else .0175)) for b in bs]; print(' '*30, 'fees rounded up per order:', ci(x))
            if t == 'rule': print(' '*30, binom(bs)); print(' '*30, 'day clusters', ci(bs, 'day')); base = bs
        for f, ks in ((lambda b: b['lg'], None), (lambda b: b['day'][:7], None), (lambda b: '%d-%d' % (int(b['px'])//3*3, int(b['px'])//3*3+2), None), (lambda b: 'lead %02d+' % min(24, abs(b['lead'])//4*4), None), (lambda b: 'min left %02d+' % (b['ml']//2*2), None), (lambda b: 'z %.1f' % min(5, int(b['z']*2)/2), None)):
            d = collections.defaultdict(list)
            for b in base: d[f(b)].append(b)
            for k in sorted(d): show(d[k], ' '+str(k))
        dy = collections.Counter(); 
        for b in base: dy[b['day']] += b['pnl']
        print('days', len(dy), 'worst', sorted((round(v, 1), k) for k, v in dy.items())[:6], 'days with a loss', sum(1 for d in dy if any(not b['win'] and b['day'] == d for b in base)))
