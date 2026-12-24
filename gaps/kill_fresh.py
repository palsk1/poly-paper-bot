"""Step 3: both rules, unchanged, on games the claim never held (files of gaps/kill.py fresh / rungs)."""
from kill_attack import *
import kill_sim
LG['wnba'] = ('KXWNBAGAME', 1.9, 4, 10)
def line(bs, nm):
    show(bs, nm)
    if bs: print(' '*30, ci(bs), '|', binom(bs))
def put(R, G):
    out = []
    for r in R:
        g = G.get(r['g']) 
        if g: out.append(dict(lg=g['lg'], g=r['t'], lk=r['g'], side=g['side'] if r['sg'] == 1 else {'home': 'away', 'away': 'home'}[g['side']], res=r['res'], plays=g['plays'], mins=r['mins'], tr=r['tr'], line=r['line']))
    return out
def variants(items, nm, **kw):
    F = lambda **k: [b for g in items if (b := sim(g, line=g.get('line'), **{**kw, **k}))]
    b = F(); line(b, nm); line(F(fill='below'), nm+' below us only'); line(F(worse=1), nm+' 1c worse'); line(F(fill='below', worse=1), nm+' below, 1c worse'); line(F(zmin=-99), nm+' no cushion'); return b
if __name__ == '__main__':
    known = cache(); K = {k for lg in known for k in known[lg]}; D2 = D+'gap_kill/'; al = []; ap = []
    for lg in ('nba', 'ncaamb', 'ncaawb', 'wnba'):
        f = D2+f'fresh_{lg}.json.gz'
        if not os.path.exists(f): print(lg, 'no fresh file'); continue
        gs = [dict(g, lg=lg) for g in L(f) if g['g'] not in K]; dt = sorted(datetime.datetime.fromtimestamp(g['plays'][0][0], datetime.timezone.utc).strftime('%Y-%m-%d') for g in gs if g['plays'])
        print('=====', lg, 'fresh games', len(gs), dt[:1], dt[-1:], 'with tape', sum(bool(g['tr']) for g in gs), collections.Counter(d[:7] for d in dt)); w = variants(gs, lg+' W')
        rs = put(L(D2+f'freshrungs_{lg}.json.gz') if os.path.exists(D2+f'freshrungs_{lg}.json.gz') else [], {g['g']: g for g in gs}); p = variants(rs, lg+' P', **({'feek': 0} if lg == 'wnba' else {}))
        if lg != 'wnba': al += w; ap += p
    line(al, 'FRESH W (no WNBA)'); line(ap, 'FRESH P (no WNBA)')
    old = {r['t'] for lg in kill_sim.LG if lg != 'wnba' for r in L(D+f'gap_late/rungs_{lg}_SPREAD.json.gz')}; mo = []
    for f in sorted(glob.glob(D2+'more_*.json.gz')):
        lg = os.path.basename(f).split('_')[1]; rs = [r for r in put(L(f), known[lg]) if r['g'] not in old]
        print('=====', f, 'rungs', len(rs), 'games', len({r['lk'] for r in rs})); b = variants(rs, lg+' P never fetched'); mo += b
        d = collections.defaultdict(list)
        for x in b: d[x['day'][:7]].append(x)
        for k in sorted(d): show(d[k], ' '+k)
    line(mo, 'P NEVER FETCHED, all'); print('lost:', [(b['g'], b['day'], round(b['lead'], 1), round(b['ml'], 1), round(b['px'])) for b in mo+ap+al if not b['win']])
