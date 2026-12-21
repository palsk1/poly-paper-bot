# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18257 coin-windows from 2026-11-10T10:30 to 2026-12-21T12:00 UTC (2295 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **258 of 18257** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12628 | 850 | 824 | 4 | 99.69c | $-23.06 | $-0.28 | needs ~3047 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10130 | 143 | 140 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2242 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12628 | 426 | 416 | 5 | 99.27c | $-20.70 | $-0.50 | needs ~902 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15402 | 3170 | 3132 | 31 | 98.89c | $+4.29 | $+0.01 | needs ~766 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9957 | 1118 | 1093 | 3 | 99.71c | $-10.06 | $-0.09 | needs ~2548 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15134 | 634 | 622 | 4 | 99.16c | $+4.80 | $+0.08 | needs ~479 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6029 | 5995 | 5955 | 443 | 92.64c | $-308.07 | $-0.56 | needs ~805 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12628 | 850 | 795 | 4 | 99.69c | $-171.99 | $-0.21 | needs ~1985 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10130 | 143 | 135 | 0 | 99.81c | $+23.94 | $+0.18 | needs ~1168 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12628 | 426 | 381 | 5 | 99.27c | $-218.98 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15402 | 3170 | 3044 | 31 | 98.92c | $+31.29 | $+0.01 | needs ~717 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9957 | 1118 | 1057 | 3 | 99.72c | $-21.33 | $-0.02 | needs ~1458 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15134 | 634 | 604 | 4 | 99.18c | $+80.27 | $+0.13 | needs ~388 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6029 | 5995 | 5899 | 443 | 92.77c | $-3700.55 | $-0.67 | needs ~874 more bets with no loss |

