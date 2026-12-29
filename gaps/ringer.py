"""Second round of attacks on rule W (backtest/gaps/ringer_rule.md). Run from a checkout with bt_cache/gap_kill/games.pkl:
python3 gaps/ringer.py <harsh|now|days|knobs|fake|sports>"""
import random, sys, time
from kill_sim import *
from kill_attack import ci, binom
import kill_sim


def scale(bs, q):
    return bs


def quarter(g, f):
    return dict(g, tr=[(t[0], t[1], t[2] * f, t[3]) for t in g['tr']]) if g['tr'] else g


def rep(n, bs, key='lk'):
    if not bs:
        print(f'{n:52s} none'); return
    c = sum(b['cost'] for b in bs); l = sum(not b['win'] for b in bs)
    print(f"{n:52s} bets {len(bs):5d} lost {l:3d}  {ci(bs, key)}", flush=True)


def base(GS, **k):
    return [b for g in GS if (b := sim(g, **k))]


def buynow(g, lag=60, worse=0, usd=25.):
    """First look that passes rule W's gate: buy at the offer (closing offer of that minute) and pay the full fee."""
    lg = g['lg']; pl = g['plays']; n = LG[lg][1]
    if not pl or not g['mins'] or g['res'] not in ('yes', 'no'): return None
    pl = sorted(pl, key=lambda p: p[0]); W = [p[0] for p in pl]
    for T, b, a, *_ in g['mins']:
        if b is None or a is None or not 0 < b < a < 100 or a - b > 10: continue
        i = bisect.bisect_right(W, T - lag) - 1
        if i < 0 or T - lag - W[i] > 900: continue
        _, per, clk, aw, ho = pl[i]; ml = left_min(lg, per, clk)
        if ml is None or not 0 < ml <= 12 or a + b == 100: continue
        yes = a + b > 100; lead = (ho - aw) * (1 if g['side'] == 'home' else -1) * (1 if yes else -1); B, A = (b, a) if yes else (100 - a, 100 - b)
        if not 85 <= B < 98 or lead / (n * math.sqrt(ml + .25)) < 3: continue
        p = (A + worse) / 100
        if p >= 1: continue
        q = usd / p; f = .07 * q * p * (1 - p); win = (g['res'] == 'yes') == yes
        return dict(g=g['g'], lk=g['g'], lg=lg, day=datetime.datetime.fromtimestamp(T - 8 * 3600, datetime.timezone.utc).strftime('%Y-%m-%d'), cost=usd, fee=f, pnl=(q if win else 0) - usd - f, win=win, px=100 * p, n=q)


if __name__ == '__main__':
    G = cache(); GS = [g for lg in LG for g in G[lg].values()]; w = sys.argv[1]
    if w == 'harsh':
        rep('rule W', base(GS)); Q = [quarter(g, .25) for g in GS]
        rep('score 2 min old, bid 15 s late', base(GS, lag=120, start=15))
        rep('a quarter reaches us, never first', base(Q, fill='below'))
        H = base(Q, lag=120, start=15, fill='below'); rep('ALL FOUR', H); rep('ALL FOUR, one day = one bet', H, 'day')
        rep('ALL FOUR, 1c worse', base(Q, lag=120, start=15, fill='below', worse=1))
        for lg in LG: rep('  ALL FOUR ' + lg, [b for b in H if b['lg'] == lg])
        print('dollars', round(sum(b['pnl'] for b in H)), 'average bet', round(sum(b['cost'] for b in H) / len(H), 2))
    if w == 'now':
        for lagx, wo in ((60, 0), (120, 0), (60, 1)):
            b = [x for g in GS if (x := buynow(g, lagx, wo))]; rep(f'buy now, score {lagx} s old, {wo}c worse', b)
            for lg in LG: rep('   ' + lg, [x for x in b if x['lg'] == lg])
            print('   ', binom(b))
    if w == 'days':
        for nm, k in (('rule W', {}), ('never first', dict(fill='below'))):
            b = base(GS, **k); rep(nm + ', one day = one bet', b, 'day'); d = collections.Counter()
            for x in b: d[x['day']] += x['pnl']
            top = {k_ for k_, _ in d.most_common(10)}; rep(nm + ', without the best 10 days', [x for x in b if x['day'] not in top], 'day')
            for m in sorted({x['day'][:7] for x in b}): rep('   ' + m, [x for x in b if x['day'][:7] == m], 'day')
            run = low = peak = 0; t0 = None; worst = (0, None, None)
            for day in sorted(d):
                run += d[day]
                if run > peak: peak = run; t0 = day
                if run - peak < worst[0]: worst = (round(run - peak, 2), t0, day)
            print('   deepest fall from a top at $25 a game', worst, 'total', round(run, 2), 'days', len(d), 'worst day', min(d.values()))
            for part in ('late (Apr-Jun)', 'rest'): rep('   ' + part, [x for x in b if (x['day'][5:7] in ('04', '05', '06')) == part.startswith('late')], 'day')
    if w == 'knobs':
        for z in (2, 2.5, 2.75, 3, 3.25, 3.5, 4): rep(f'cushion {z}', base(GS, zmin=z, fill='below'))
        for m in (6, 9, 12, 16, 20): rep(f'last {m} minutes', base(GS, maxmin=m, fill='below'))
        for lo, hi in ((80, 98), (85, 95), (90, 98), (95, 98)): rep(f'price {lo} to {hi}c', base(GS, lo=lo, hi=hi, fill='below'))
        for f in (.9, 1.1): rep(f'usual swing x {f}', base(GS, zmin=3 * f, fill='below'))
        for s in (30, 60, 120): rep(f'bid stands {s} s', base(GS, stand=s, fill='below'))
    if w == 'fake':
        import statistics as st
        rng = random.Random(1); S = {}
        for lg in LG:                           # only what the rule can read: minutes with a likely side at 85-98c, and the plays around them
            S[lg] = []
            for g in G[lg].values():
                if not (g['plays'] and g['mins'] and g['tr']): continue
                m = [r for r in g['mins'] if r[1] is not None and r[2] is not None and r[2] - r[1] <= 10 and max(r[1], 100 - r[2]) >= 85 and max(r[1], 100 - r[2]) < 98]
                if m: S[lg].append(dict(g, mins=m, plays=sorted(g['plays'], key=lambda p: p[0]), _s=None))
            pools = {lg: [sorted([p for p in g['plays']], key=lambda p: (p[1], -(p[2] or 0))) for g in G[lg].values() if g['plays']] for lg in S}
        G.clear(); GS.clear(); A = [g for v in S.values() for g in v]
        real = base(A, fill='below'); rep('real score', real); off = base(A, fill='below', zmin=-99); rep('no score asked', off)
        band = lambda b: 0 if b['px'] < 90 else 1 if b['px'] < 94 else 2 if b['px'] < 96 else 3 if b['px'] < 97 else 4
        R = collections.Counter(); [R.update({band(b): b['cost']}) for b in real]; O = collections.defaultdict(lambda: [0, 0])
        for b in off: O[band(b)][0] += b['pnl']; O[band(b)][1] += b['cost']
        for k in range(5): rep(f'   price group {k}: real', [b for b in real if band(b) == k]); rep(f'   price group {k}: no score asked', [b for b in off if band(b) == k])
        print('no score asked, at the real rule\'s own mix of prices', round(100 * sum(R[k] * O[k][0] / O[k][1] for k in R) / sum(R.values()), 2))
        res = []
        for r in range(int(sys.argv[2]) if len(sys.argv) > 2 else 30):
            out = []
            for lg in S:                        # the real clock, another game's score at that same clock (lining games up by their real END would peek)
                key = lambda p: (p[1], -(p[2] or 0))
                for g in S[lg]:
                    q = rng.choice(pools[lg]); K = [key(p) for p in q]; new = []; t0 = g['mins'][0][0] - 1200; flip = rng.random() < .5
                    for p in g['plays']:
                        if p[0] < t0: continue
                        i = bisect.bisect_right(K, key(p)) - 1; x = tuple(q[i][3:5]) if i >= 0 else (0, 0); new.append([p[0], p[1], p[2], *(x[::-1] if flip else x)])
                    if new: out.append(dict(g, plays=new, _s=None))
            bs = base(out, fill='below'); c = sum(b['cost'] for b in bs); res.append(100 * sum(b['pnl'] for b in bs) / c)
            print(f'fake {r + 1}: bets {len(bs)} lost {sum(not b["win"] for b in bs)} {res[-1]:+.2f}', flush=True)
        print('fakes: average', round(st.mean(res), 2), 'spread', round(st.stdev(res), 2), 'as good as the real one:', sum(x >= 100 * sum(b['pnl'] for b in real) / sum(b['cost'] for b in real) for x in res), 'of', len(res))
    if w == 'sports':
        LG['wnba'] = ('KXWNBAGAME', 1.9, 4, 10); gs = [dict(g, lg='wnba') for g in L(D + 'gap_kill/fresh_wnba.json.gz')]
        a = base(GS, fill='below'); b = base(gs, fill='below'); rep('WNBA as written', base(gs)); rep('WNBA never first', b); rep('WNBA never first, one day = one bet', b, 'day'); rep('three leagues + WNBA, never first', a + b)
        for m in sorted({x['day'][:7] for x in b}): rep('   WNBA ' + m, [x for x in b if x['day'][:7] == m])
