# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 19751 coin-windows from 2026-11-10T10:30 to 2026-12-23T15:45 UTC (2461 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **276 of 19751** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13629 | 908 | 882 | 4 | 99.69c | $-22.18 | $-0.25 | needs ~3056 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10908 | 151 | 148 | 0 | 99.81c | $+1.36 | $+0.09 | needs ~2352 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13629 | 449 | 439 | 5 | 99.28c | $-19.28 | $-0.44 | needs ~887 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16653 | 3382 | 3342 | 34 | 98.90c | $-9.93 | $-0.03 | needs ~956 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10723 | 1197 | 1171 | 3 | 99.72c | $-9.10 | $-0.08 | needs ~2551 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16355 | 677 | 664 | 5 | 99.20c | $-4.88 | $-0.07 | needs ~692 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6496 | 6461 | 6421 | 481 | 92.65c | $-367.96 | $-0.62 | needs ~908 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13629 | 908 | 853 | 4 | 99.70c | $-158.98 | $-0.18 | needs ~1967 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10908 | 151 | 143 | 0 | 99.81c | $+24.75 | $+0.17 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13629 | 449 | 402 | 5 | 99.27c | $-205.20 | $-0.49 | needs ~866 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16653 | 3382 | 3246 | 34 | 98.93c | $-105.64 | $-0.03 | needs ~894 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10723 | 1197 | 1135 | 3 | 99.72c | $-5.60 | $-0.00 | needs ~1419 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16355 | 677 | 646 | 5 | 99.22c | $-13.01 | $-0.02 | needs ~573 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6496 | 6461 | 6363 | 481 | 92.77c | $-4303.81 | $-0.72 | needs ~977 more bets with no loss |

