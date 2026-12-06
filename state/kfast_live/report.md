# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12506 coin-windows from 2026-11-10T10:30 to 2026-12-06T17:00 UTC (1656 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **182 of 12506** windows. Reading the Kalshi book takes about 141 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8825 | 631 | 612 | 2 | 99.65c | $-5.45 | $-0.09 | needs ~1613 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7163 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8825 | 330 | 320 | 3 | 99.23c | $-6.06 | $-0.19 | needs ~574 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10654 | 2322 | 2296 | 24 | 98.89c | $-10.09 | $-0.04 | needs ~837 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7051 | 853 | 835 | 3 | 99.71c | $-14.90 | $-0.18 | needs ~2846 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10479 | 473 | 464 | 3 | 99.07c | $+7.63 | $+0.17 | needs ~351 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4108 | 4084 | 4057 | 288 | 92.82c | $-143.57 | $-0.38 | needs ~519 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8825 | 631 | 595 | 2 | 99.66c | $-11.51 | $-0.02 | needs ~1072 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7163 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8825 | 330 | 292 | 3 | 99.22c | $-70.65 | $-0.23 | needs ~554 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10654 | 2322 | 2243 | 24 | 98.93c | $-113.40 | $-0.05 | needs ~810 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7051 | 853 | 813 | 3 | 99.72c | $-87.58 | $-0.11 | needs ~1738 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10479 | 473 | 450 | 3 | 99.09c | $+100.06 | $+0.22 | needs ~292 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4108 | 4084 | 4024 | 288 | 92.96c | $-1861.32 | $-0.49 | needs ~573 more bets with no loss |

