# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 13955 coin-windows from 2026-11-10T10:30 to 2026-12-09T16:45 UTC (1817 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **194 of 13955** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 228 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9818 | 666 | 646 | 2 | 99.66c | $-5.18 | $-0.08 | needs ~1660 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7956 | 108 | 106 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2199 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9818 | 346 | 336 | 3 | 99.24c | $-5.24 | $-0.16 | needs ~571 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11870 | 2505 | 2479 | 24 | 98.92c | $+2.30 | $+0.01 | needs ~731 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7823 | 896 | 876 | 3 | 99.72c | $-14.70 | $-0.17 | needs ~2933 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11682 | 498 | 489 | 3 | 99.11c | $+7.82 | $+0.16 | needs ~366 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4548 | 4522 | 4493 | 321 | 92.75c | $-148.09 | $-0.35 | needs ~535 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 9818 | 666 | 628 | 2 | 99.67c | $-6.29 | $-0.01 | needs ~1084 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7956 | 108 | 103 | 0 | 99.80c | $+18.44 | $+0.18 | needs ~1191 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 9818 | 346 | 306 | 3 | 99.23c | $-63.24 | $-0.20 | needs ~552 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 11870 | 2505 | 2418 | 24 | 98.95c | $+9.92 | $+0.00 | needs ~700 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7823 | 896 | 852 | 3 | 99.72c | $-82.32 | $-0.10 | needs ~1755 more bets with no loss |
| Buy now, 30 s left (z 4+) | 11682 | 498 | 474 | 3 | 99.12c | $+103.80 | $+0.22 | needs ~300 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4548 | 4522 | 4457 | 321 | 92.90c | $-1968.60 | $-0.47 | needs ~597 more bets with no loss |

