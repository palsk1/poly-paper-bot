# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 24449 coin-windows from 2026-11-10T10:30 to 2026-12-31T02:45 UTC (2983 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **360 of 24449** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 219 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16694 | 1142 | 1114 | 4 | 99.69c | $-17.34 | $-0.16 | needs ~2793 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13275 | 201 | 198 | 0 | 99.82c | $+1.57 | $+0.08 | needs ~2700 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16694 | 551 | 540 | 5 | 99.26c | $-11.73 | $-0.22 | needs ~767 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20494 | 4066 | 4023 | 40 | 98.90c | $-3.32 | $-0.01 | needs ~952 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13058 | 1537 | 1509 | 4 | 99.70c | $-11.38 | $-0.08 | needs ~2682 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20124 | 865 | 851 | 6 | 99.30c | $-10.10 | $-0.12 | needs ~935 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8103 | 8057 | 8013 | 592 | 92.76c | $-467.69 | $-0.63 | needs ~1110 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 16694 | 1142 | 1081 | 4 | 99.70c | $-93.85 | $-0.09 | needs ~1721 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 13275 | 201 | 190 | 0 | 99.82c | $+30.87 | $+0.16 | needs ~1238 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 16694 | 551 | 493 | 5 | 99.26c | $-131.92 | $-0.26 | needs ~745 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 20494 | 4066 | 3904 | 40 | 98.93c | $-25.80 | $-0.01 | needs ~856 more bets with no loss |
| Buy now, 60 s left (z 4+) | 13058 | 1537 | 1470 | 4 | 99.71c | $-1.81 | $-0.00 | needs ~1453 more bets with no loss |
| Buy now, 30 s left (z 4+) | 20124 | 865 | 832 | 6 | 99.31c | $-51.25 | $-0.06 | needs ~752 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 8103 | 8057 | 7942 | 592 | 92.88c | $-5365.19 | $-0.72 | needs ~1185 more bets with no loss |

