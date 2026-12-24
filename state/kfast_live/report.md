# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20039 coin-windows from 2026-11-10T10:30 to 2026-12-24T03:00 UTC (2493 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **280 of 20039** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13813 | 920 | 894 | 4 | 99.69c | $-21.98 | $-0.25 | needs ~3053 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11051 | 152 | 149 | 0 | 99.80c | $+1.39 | $+0.09 | needs ~2313 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13813 | 455 | 445 | 5 | 99.28c | $-18.98 | $-0.43 | needs ~886 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16881 | 3427 | 3387 | 35 | 98.90c | $-14.58 | $-0.04 | needs ~1011 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10869 | 1218 | 1192 | 3 | 99.72c | $-8.84 | $-0.07 | needs ~2550 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16585 | 692 | 679 | 5 | 99.22c | $-4.67 | $-0.07 | needs ~701 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6601 | 6566 | 6526 | 491 | 92.62c | $-378.60 | $-0.62 | needs ~924 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13813 | 920 | 865 | 4 | 99.70c | $-156.35 | $-0.18 | needs ~1963 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11051 | 152 | 144 | 0 | 99.81c | $+25.01 | $+0.17 | needs ~1186 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13813 | 455 | 407 | 5 | 99.28c | $-202.36 | $-0.48 | needs ~865 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16881 | 3427 | 3290 | 35 | 98.93c | $-150.87 | $-0.05 | needs ~946 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10869 | 1218 | 1156 | 3 | 99.72c | $-1.65 | $-0.00 | needs ~1410 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16585 | 692 | 661 | 5 | 99.23c | $-9.99 | $-0.01 | needs ~578 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6601 | 6566 | 6468 | 491 | 92.75c | $-4414.23 | $-0.73 | needs ~993 more bets with no loss |

