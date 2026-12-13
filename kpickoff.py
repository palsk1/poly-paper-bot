"""Do faster players pick off the real Kalshi bid? (13 Dec 2026, Jan's ask)

The real bot's bids stay up until the window closes (cancelled only on a stop),
so every window that flips fills our bid, whoever sells to us.  This script splits
the real bot's results into (1) how often the windows we bid on flip and
(2) how much of the winning bids get filled, by period, price, cushion and bid size,
and counts how many losses the bid price itself expected (1 - price per bid).

Run: python3 kpickoff.py <kalshi-YYYYMM.jsonl.gz ...>   (from poly-live-logs release live-data)
Writes the tables under <!-- tables --> in backtest/kpickoff.md.
"""
import sys, json, gzip, collections, math, os

def load(files):
    S = {}
    for f in files:
        for l in gzip.open(f, 'rt'):
            d = json.loads(l)
            if d.get('k') == 'settled' and d.get('how') == 'real':
                S[d['key']] = d
    return [s for s in S.values() if s['placed'] >= '2026-11-23']  # 2.3 bar from 23 Nov

def lost(s): return s['result'] != s['side']

def period(s):
    p = s['placed']
    if p < '2026-12-06': return '1) 23 Nov-5 Dec (4-7 shares)'
    if p < '2026-12-11T14:45': return '2) 6-11 Dec (8-9 shares)'
    return '3) since 11 Dec 15:45 Stockholm (5 shares)'

def band(s):
    p = s['price']
    return 'under 98c' if p < .98 else '98-99c' if p < .99 else '99-99.5c' if p < .995 else '99.5c+'

def poisson_ge(k, m):
    return 1 - sum(math.exp(-m) * m**i / math.factorial(i) for i in range(k))

def afford(v):
    # how many losses the group's winning bids paid for (a loss costs about one whole bid)
    win = sum(s.get('pnl') or 0 for s in v if not lost(s))
    f = [s for s in v if s.get('filled')]
    return win / (sum(s['filled'] * s['price'] for s in f) / max(1, len(f)))

def table(B, keyf, title):
    g = collections.defaultdict(list)
    for s in B: g[keyf(s)].append(s)
    out = [f'\n### {title}\n', '| group | bids | lost | lost per 1,000 | losses its wins paid for | winners filled (of 100) | P&L | days |',
           '|---|---|---|---|---|---|---|---|']
    for k in sorted(g, key=str):
        v = g[k]; w = [s for s in v if not lost(s)]
        fl = sum(map(lost, v))
        wf = 100 * sum(s.get('filled', 0) for s in w) / max(1, sum(s['shares'] for s in w))
        out.append(f"| {k} | {len(v)} | {fl} | {1000*fl/len(v):.1f} | {afford(v):.1f} | {wf:.0f} | ${sum(s.get('pnl') or 0 for s in v):+.2f} | {len({s['day'] for s in v})} |")
    return out

def main(files):
    B = load(files)
    allb = len(B); fl = sum(map(lost, B)); unf = [s for s in B if not s.get('filled')]
    out = [f'Bids since 23 Nov: {allb}, lost {fl}; bids never filled: {len(unf)}, of which lost {sum(map(lost, unf))}.',
           f'Losses the bid price expected (sum of 1 - price): {sum(1-s["price"] for s in B):.1f}; losses the wins paid for: {afford(B):.1f}.']
    rate = fl / allb
    for k in sorted({period(s) for s in B}):
        v = [s for s in B if period(s) == k]; n = sum(map(lost, v)); m = rate * len(v)
        out.append(f'{k}: {n} lost, {m:.1f} expected at the overall rate, chance of {n}+ by luck {poisson_ge(n, m):.2f}')
    out += table(B, period, 'By period')
    out += table(B, lambda s: (period(s)[:2], 'cushion under 2.6' if (s.get('spot_z_usd') or 0) < 2.6 else 'cushion 2.6+'), 'Period and cushion')
    out += table(B, lambda s: (period(s)[:2], band(s)), 'Period and price')
    out += table(B, lambda s: (band(s), s['shares']), 'Price and bid size (shares)')
    out += table(B, lambda s: s['series'], 'Coin')
    d = collections.defaultdict(lambda: [0, 0, 0.0])
    for s in B:
        x = d[s['day']]; x[0] += 1; x[1] += lost(s); x[2] += s.get('pnl') or 0
    out += ['\n### Day by day\n', '| day (UTC) | bids | lost | P&L |', '|---|---|---|---|']
    out += [f'| {k} | {v[0]} | {v[1]} | ${v[2]:+.2f} |' for k, v in sorted(d.items())]
    txt = '\n'.join(out)
    print(txt)
    p = 'backtest/kpickoff.md'
    if os.path.exists(p):
        head = open(p).read().split('<!-- tables -->')[0]
        open(p, 'w').write(head + '<!-- tables -->\n\n' + txt + '\n')

if __name__ == '__main__':
    main(sys.argv[1:])
