# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24653 coin-windows from 2026-11-10T10:30 to 2026-12-31T11:00 UTC (3006 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **362 of 24653** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16844 | 1147 | 1119 | 4 | 99.69c | $-17.32 | $-0.15 | needs ~2802 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13395 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16844 | 553 | 542 | 5 | 99.27c | $-11.63 | $-0.21 | needs ~766 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20678 | 4084 | 4041 | 40 | 98.90c | $-1.31 | $-0.00 | needs ~931 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13173 | 1543 | 1515 | 4 | 99.70c | $-11.38 | $-0.08 | needs ~2693 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20309 | 872 | 858 | 6 | 99.30c | $-10.05 | $-0.12 | needs ~941 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8143 | 8097 | 8053 | 595 | 92.76c | $-469.15 | $-0.62 | needs ~1113 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16844 | 1147 | 1086 | 4 | 99.70c | $-93.22 | $-0.08 | needs ~1723 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13395 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16844 | 553 | 495 | 5 | 99.26c | $-130.92 | $-0.26 | needs ~744 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20678 | 4084 | 3922 | 40 | 98.93c | $-5.07 | $-0.00 | needs ~835 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13173 | 1543 | 1476 | 4 | 99.71c | $-1.27 | $-0.00 | needs ~1455 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20309 | 872 | 839 | 6 | 99.32c | $-50.17 | $-0.06 | needs ~756 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8143 | 8097 | 7982 | 595 | 92.88c | $-5382.06 | $-0.72 | needs ~1188 more bets with no loss |

