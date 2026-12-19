# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 17402 coin-windows from 2026-11-10T10:30 to 2026-12-19T08:00 UTC (2200 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **250 of 17402** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 224 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12077 | 797 | 773 | 4 | 99.68c | $-23.58 | $-0.30 | needs ~2974 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9720 | 141 | 138 | 0 | 99.80c | $+1.34 | $+0.10 | needs ~2227 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12077 | 407 | 397 | 5 | 99.26c | $-21.69 | $-0.54 | needs ~906 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14692 | 3033 | 2999 | 31 | 98.88c | $-6.14 | $-0.02 | needs ~865 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9551 | 1064 | 1039 | 3 | 99.71c | $-11.27 | $-0.11 | needs ~2646 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14448 | 604 | 592 | 4 | 99.13c | $+4.58 | $+0.08 | needs ~461 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5734 | 5703 | 5666 | 421 | 92.60c | $-266.58 | $-0.51 | needs ~734 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12077 | 797 | 746 | 4 | 99.69c | $-181.30 | $-0.24 | needs ~1975 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 9720 | 141 | 133 | 0 | 99.81c | $+23.67 | $+0.18 | needs ~1165 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12077 | 407 | 362 | 5 | 99.26c | $-229.06 | $-0.61 | needs ~883 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 14692 | 3033 | 2912 | 31 | 98.91c | $-74.14 | $-0.03 | needs ~816 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9551 | 1064 | 1005 | 3 | 99.72c | $-37.12 | $-0.04 | needs ~1534 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14448 | 604 | 575 | 4 | 99.14c | $+75.59 | $+0.13 | needs ~378 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5734 | 5703 | 5613 | 421 | 92.74c | $-3277.33 | $-0.62 | needs ~802 more bets with no loss |

