# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 12551 coin-windows from 2026-11-10T10:30 to 2026-12-06T18:15 UTC (1661 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **183 of 12551** windows. Reading the Kalshi book takes about 140 ms (slowest 1 in 10: 225 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8858 | 635 | 616 | 2 | 99.65c | $-5.40 | $-0.09 | needs ~1616 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7189 | 107 | 105 | 0 | 99.80c | $+1.06 | $+0.10 | needs ~2178 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8858 | 332 | 322 | 3 | 99.23c | $-5.96 | $-0.18 | needs ~573 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10694 | 2330 | 2304 | 24 | 98.89c | $-9.81 | $-0.04 | needs ~836 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7076 | 857 | 838 | 3 | 99.71c | $-14.87 | $-0.18 | needs ~2848 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10517 | 473 | 464 | 3 | 99.07c | $+7.63 | $+0.17 | needs ~351 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4124 | 4100 | 4073 | 290 | 92.83c | $-154.34 | $-0.41 | needs ~536 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 8858 | 635 | 599 | 2 | 99.66c | $-10.69 | $-0.02 | needs ~1072 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 7189 | 107 | 102 | 0 | 99.80c | $+18.35 | $+0.18 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 8858 | 332 | 293 | 3 | 99.22c | $-70.09 | $-0.23 | needs ~553 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 10694 | 2330 | 2251 | 24 | 98.93c | $-110.28 | $-0.05 | needs ~808 more bets with no loss |
| Buy now, 60 s left (z 4+) | 7076 | 857 | 816 | 3 | 99.72c | $-86.95 | $-0.11 | needs ~1736 more bets with no loss |
| Buy now, 30 s left (z 4+) | 10517 | 473 | 450 | 3 | 99.09c | $+100.06 | $+0.22 | needs ~292 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4124 | 4100 | 4040 | 290 | 92.97c | $-1969.24 | $-0.52 | needs ~591 more bets with no loss |

