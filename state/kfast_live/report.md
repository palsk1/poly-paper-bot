# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18977 coin-windows from 2026-11-10T10:30 to 2026-12-22T13:45 UTC (2375 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **268 of 18977** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13112 | 882 | 856 | 4 | 99.69c | $-22.49 | $-0.26 | needs ~3034 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10503 | 148 | 145 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2304 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13112 | 439 | 429 | 5 | 99.27c | $-19.92 | $-0.46 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16008 | 3273 | 3234 | 32 | 98.89c | $+2.50 | $+0.01 | needs ~800 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10326 | 1161 | 1136 | 3 | 99.71c | $-9.25 | $-0.08 | needs ~2500 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15724 | 659 | 646 | 5 | 99.19c | $-5.03 | $-0.08 | needs ~677 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6252 | 6218 | 6178 | 462 | 92.65c | $-348.34 | $-0.61 | needs ~872 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13112 | 882 | 827 | 4 | 99.69c | $-163.96 | $-0.20 | needs ~1965 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10503 | 148 | 140 | 0 | 99.81c | $+24.48 | $+0.17 | needs ~1181 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13112 | 439 | 392 | 5 | 99.27c | $-211.35 | $-0.52 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16008 | 3273 | 3141 | 32 | 98.92c | $+16.04 | $+0.01 | needs ~744 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10326 | 1161 | 1100 | 3 | 99.72c | $-9.98 | $-0.01 | needs ~1413 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15724 | 659 | 628 | 5 | 99.20c | $-15.94 | $-0.03 | needs ~564 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6252 | 6218 | 6120 | 462 | 92.78c | $-4109.97 | $-0.72 | needs ~942 more bets with no loss |

