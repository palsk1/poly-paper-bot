# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18500 coin-windows from 2026-11-10T10:30 to 2026-12-21T21:00 UTC (2322 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **263 of 18500** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12777 | 860 | 834 | 4 | 99.69c | $-22.91 | $-0.27 | needs ~3049 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10243 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12777 | 430 | 420 | 5 | 99.27c | $-20.48 | $-0.49 | needs ~901 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15592 | 3206 | 3168 | 32 | 98.89c | $-3.19 | $-0.01 | needs ~855 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10069 | 1131 | 1106 | 3 | 99.71c | $-9.58 | $-0.09 | needs ~2491 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15318 | 641 | 629 | 5 | 99.17c | $-5.15 | $-0.08 | needs ~664 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6120 | 6086 | 6046 | 453 | 92.64c | $-344.21 | $-0.61 | needs ~861 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12777 | 860 | 805 | 4 | 99.69c | $-169.71 | $-0.21 | needs ~1982 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10243 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12777 | 430 | 384 | 5 | 99.27c | $-216.80 | $-0.55 | needs ~878 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15592 | 3206 | 3076 | 32 | 98.92c | $-42.62 | $-0.01 | needs ~802 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10069 | 1131 | 1070 | 3 | 99.71c | $-15.58 | $-0.01 | needs ~1424 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15318 | 641 | 611 | 5 | 99.18c | $-18.65 | $-0.03 | needs ~556 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6120 | 6086 | 5989 | 453 | 92.77c | $-4066.44 | $-0.73 | needs ~931 more bets with no loss |

