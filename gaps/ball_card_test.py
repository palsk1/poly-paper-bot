#!/usr/bin/env python3
"""Offline test of the paper card kball_late: runs kball.py's own code (the looks, the cushion, the bids, the fills) over every
past game with the saved scores, minute quotes and trade lists as a fake Kalshi. Should land near rule W in backtest/gaps/ringer.md.
  python3 gaps/ball_card_test.py [nba|ncaamb|ncaawb]    (needs bt_cache/gap_kill/games.pkl; run it from the folder that holds bt_cache)
History has no line lengths, so a joined bid only gets contracts sold BELOW its price, as in the first test."""
import bisect, builtins, os, sys, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(H)]
import kill_sim
from kill_attack import ci
import kball, bot

S = {'nba': 'KXNBAGAME', 'ncaamb': 'KXNCAAMBGAME', 'ncaawb': 'KXNCAAWBGAME'}


class Old:
    """One finished game. AAA = away, BBB = home; the market we saved is one of them, the other is its mirror."""
    def __init__(self, g): self.g, self.now = g, 0
    def markets(self, ev): return [(ev + '-AAA', 'away', ''), (ev + '-BBB', 'home', '')]
    def same(self, tk): return tk.endswith('BBB') == (self.g['side'] == 'home')
    def book(self, tk):
        _, b, a, *_ = self.g['mins'][self.i]
        if b is None or a is None or not 0 < b < a < 100: return [], []
        y, n = [(b, 1e12)], [(100 - a, 1e12)]
        return (y, n) if self.same(tk) else (n, y)
    def trades(self, tk, t0, t1):
        s = self.same(tk)
        return [{'created_time': bot.dt.datetime.fromtimestamp(ts, bot.dt.timezone.utc).isoformat(), 'taker_side': 'yes' if bool(yes) == s else 'no',
                 'yes_price_dollars': round(yp / 1000 if s else 1 - yp / 1000, 4), 'count': q}
                for ts, yp, q, yes in self.g['tr'][bisect.bisect_left(self.tt, t0):bisect.bisect_right(self.tt, t1)]], True
    def fee(self, s, n, p): return 0.0 if s == 'KXNCAAWBGAME' else .0175 * n * p * (1 - p)


def one(g, r):
    if not g['plays'] or not g['mins'] or not g['tr'] or g['res'] not in ('yes', 'no'): return None
    if not kill_sim.sim(dict(g), zmin=2.9, fill='rule') and g['quick']: return None
    o = Old(g); o.tt = [t[0] for t in g['tr']]; ev = S[g['lg']] + '-26JAN01AAABBB'; b = kball.Ball(r, o); pl = sorted(g['plays'], key=lambda p: p[0]); k = 0
    for i, m in enumerate(g['mins']):
        while k < len(pl) and pl[k][0] <= m[0]:
            t, per, clk, aw, ho = pl[k]; b.feed(t, ev, 'inprogress', per, clk, aw, ho); k += 1
        o.i = i; b.look(m[0], ev); b.finish(m[0])
    b.finish(m[0] + 1000); f = b.d['filled'].values()
    if not f: return None
    win = (g['res'] == 'yes') == o.same(next(iter(f))['ticker']); n = sum(x['shares'] for x in f); c = sum(x['cost'] for x in f)
    return dict(lk=g['g'], cost=c, pnl=(n if win else 0) - c, win=win)


if __name__ == '__main__':
    lg = sys.argv[1] if len(sys.argv) > 1 else 'nba'; r = bot.rules_for(kball.TRACK); say, t0 = builtins.print, time.time(); G = kill_sim.cache()[lg]; A, B = [], []
    builtins.print = lambda *a, **k: None
    for g in G.values():
        w = kill_sim.sim(g)
        if w: A.append(w)
        g['quick'] = True; x = one(g, r)
        if x: B.append(x)
    builtins.print = say
    for n, bs in (('rule W', A), ("the card's code", B)):
        say(lg, n, 'games with a bet', len(bs), 'lost', sum(not x['win'] for x in bs), f"P&L ${sum(x['pnl'] for x in bs):+.2f}", ci(bs, 'lk'))
