"""Rule P rebuilt (spreads)."""
import hashlib
from kill_sim import *
def rungs(lg, G):
    out = []
    for r in L(D + f'gap_late/rungs_{lg}_SPREAD.json.gz'):
        g = G[lg].get(r['g'])
        if not g: continue
        out.append(dict(lg=lg, g=r['t'], lk=r['g'], side=g['side'] if r['sg'] == 1 else {'home': 'away', 'away': 'home'}[g['side']], new=bool(r.get('part')), res=r['res'], plays=g['plays'], mins=r['mins'], tr=r['tr'], line=r['line'], E=g['E'], a=r['a'], b=r['b']))
    return out
def seq(G, lg):   # blind order of the games
    ks = sorted(G[lg], key=lambda k: hashlib.sha1(k.encode()).hexdigest()); return {k: i for i, k in enumerate(ks)}
if __name__ == '__main__':
    G = cache(); al = []
    for lg in LG:
        R = rungs(lg, G); o = seq(G, lg)
        ok = collections.Counter()
        for r in R:
            d = r['E']['home']['score'] - r['E']['away']['score'] if r['E'] else None
            if d is None: continue
            if r['side'] == 'away': d = -d
            ok[(d > r['line']) == (r['res'] == 'yes')] += 1
        print(lg, 'rungs', len(R), 'games', len({r['lk'] for r in R}), 'result fits', ok, 'empty tape', sum(not r['tr'] for r in R), 'res', collections.Counter(r['res'] for r in R), 'max order idx', max(o[r['lk']] for r in R))
        bs = [dict(b, new=r['new'], line=r['line']) for r in R if (b := sim(r, line=r['line']))]
        show(bs, lg + ' P'); show([b for b in bs if not b['new']], ' first 350'); show([b for b in bs if b['new']], ' later')
        print('  games with bets', len({b['lk'] for b in bs}), 'later', len({b['lk'] for b in bs if b['new']})); al += bs
    show(al, 'P all'); x = [b for b in al if b['new']]; show(x, 'P unseen'); print(len({b['lk'] for b in x})); pickle.dump(al, open('bt_cache/gap_kill/p.pkl', 'wb'))
