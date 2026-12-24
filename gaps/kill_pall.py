"""Rule P on every rung there is: the claim's games plus the never fetched ones, by league, with one-bet-a-game and never-first versions."""
from kill_fresh import *
G = cache(); R = [dict(r, src='claim') for lg in ('nba', 'ncaamb', 'ncaawb') for r in rungs(lg, G)]; old = {r['g'] for r in R}
for f in sorted(glob.glob(D+'gap_kill/more_*.json.gz')): R += [dict(r, src='new') for r in put(L(f), G[os.path.basename(f).split('_')[1]]) if r['g'] not in old]
def P(only1=False, **k):
    b = [dict(x, src=r['src']) for r in R if (x := sim(r, line=r['line'], **k))]
    if not only1: return b
    s = set(); o = []
    for x in sorted(b, key=lambda x: (x['t'], x['g'])):
        if x['lk'] not in s: s.add(x['lk']); o.append(x)
    return o
base = P(); one = P(True); bel = P(fill='below'); b1 = P(fill='below', worse=1); o1 = P(True, fill='below')
for lg in (None, 'nba', 'ncaamb', 'ncaawb'):
    for src in (None, 'claim', 'new'):
        f = lambda bs: [b for b in bs if (not lg or b['lg'] == lg) and (not src or b['src'] == src)]
        for nm, bs in (('P', base), ('P one rung a game', one), ('P below only', bel), ('P below only, one a game', o1), ('P below, 1c worse', b1)):
            if f(bs): line(f(bs), f'{lg or "all"} {src or "all games"}: {nm}')
gm = collections.Counter()
for b in base: gm[b['lk']] += b['pnl']
print('worst games', gm.most_common()[:-7:-1]); dy = collections.Counter()
for b in base: dy[b['day']] += b['pnl']
print('worst days', dy.most_common()[:-6:-1], 'most staked on one game', max(collections.Counter({k: sum(b['cost'] for b in base if b['lk'] == k) for k in gm}).values()))
