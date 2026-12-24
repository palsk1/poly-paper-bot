# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20102 coin-windows from 2026-11-10T10:30 to 2026-12-24T04:45 UTC (2500 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **280 of 20102** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13851 | 925 | 899 | 4 | 99.69c | $-21.92 | $-0.24 | needs ~3057 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11077 | 152 | 149 | 0 | 99.80c | $+1.39 | $+0.09 | needs ~2313 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13851 | 456 | 446 | 5 | 99.28c | $-18.93 | $-0.42 | needs ~886 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16930 | 3438 | 3398 | 35 | 98.90c | $-13.83 | $-0.04 | needs ~1005 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10891 | 1223 | 1196 | 3 | 99.72c | $-8.73 | $-0.07 | needs ~2537 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16632 | 694 | 681 | 5 | 99.22c | $-4.65 | $-0.07 | needs ~703 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6625 | 6590 | 6550 | 492 | 92.61c | $-365.17 | $-0.60 | needs ~903 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13851 | 925 | 870 | 4 | 99.70c | $-155.35 | $-0.18 | needs ~1963 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11077 | 152 | 144 | 0 | 99.81c | $+25.01 | $+0.17 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13851 | 456 | 408 | 5 | 99.28c | $-201.86 | $-0.48 | needs ~864 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16930 | 3438 | 3301 | 35 | 98.93c | $-143.04 | $-0.04 | needs ~939 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10891 | 1223 | 1160 | 3 | 99.72c | $-0.29 | $-0.00 | needs ~1402 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16632 | 694 | 663 | 5 | 99.23c | $-9.63 | $-0.01 | needs ~579 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6625 | 6590 | 6492 | 492 | 92.73c | $-4280.75 | $-0.70 | needs ~973 more bets with no loss |

