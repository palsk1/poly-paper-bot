"""Attack f: a real $300 pot, W + P together, bids taken in time order, cash back 15 minutes after the last play."""
from kill_sim import *
from kill_p import rungs
def run(G, RS, usd, pot=300., glim=None, lo='2026-10-24', hi='2026-12-23', fill='rule', worse=0):
    """glim = most dollars on one game over W and all its rungs. Returns stats."""
    al = [dict(b, k='W') for lg in LG for g in G[lg].values() if (b := sim(g, usd=usd, fill=fill, worse=worse))] if G else []
    al += [dict(b, k='P') for r in RS if (b := sim(r, line=r['line'], usd=usd, fill=fill, worse=worse))]
    al = [b for b in al if lo <= b['day'] <= hi]; al.sort(key=lambda b: b['t'])
    out = []; cash = pot; skip = 0; dy = collections.Counter(); gm = collections.Counter(); mx = 0; tot = 0; games = collections.Counter(); staked = 0
    for b in al:
        for o in [o for o in out if o[0] <= b['t']]: cash += o[1]; gm[o[2]] -= o[3]; out.remove(o)
        room = min(pot, cash) if cash < pot else cash
        if room < b['cost'] or (glim and gm[b['lk']]+b['cost'] > glim+.01): skip += 1; continue
        cash -= b['cost']+b['fee']; out.append((b['end']+900, (b['n'] if b['win'] else 0), b['lk'], b['cost'])); gm[b['lk']] += b['cost']
        mx = max(mx, sum(o[3] for o in out)); dy[b['day']] += b['pnl']; games[b['lk']] += b['pnl']; staked += b['cost']; tot += b['pnl']
    d0, d1 = (datetime.date.fromisoformat(x) for x in (lo, hi)); n = (d1-d0).days+1
    return dict(usd=usd, bets=len(al)-skip, skipped=skip, pnl=round(tot, 2), per_day=round(tot/n, 2), per100=round(100*tot/max(1, staked), 2), most_out=round(mx), worst_day=round(min(dy.values(), default=0), 1), worst_game=round(min(games.values(), default=0), 1))
if __name__ == '__main__':
    G = cache(); RS = [r for lg in LG for r in rungs(lg, G)]
    for u in (5, 10, 25):
        for f, w in (('rule', 0), ('below', 0), ('below', 1)):
            print(f, w, 'W', run(G, [], u, fill=f, worse=w)); print('      P (sampled games)', run(None, RS, u, fill=f, worse=w)); print('      both', run(G, RS, u, fill=f, worse=w)); print('      both, one bet size a game', run(G, RS, u, glim=u, fill=f, worse=w))
