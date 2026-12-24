# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20039 coin-windows from 2026-11-10T10:30 to 2026-12-24T06:00 UTC (2493 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **281 of 20039** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13818 | 924 | 898 | 4 | 99.69c | $-21.80 | $-0.24 | needs ~3028 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11052 | 153 | 150 | 0 | 99.80c | $+1.39 | $+0.09 | needs ~2329 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13818 | 458 | 448 | 5 | 99.28c | $-18.74 | $-0.42 | needs ~882 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16886 | 3431 | 3391 | 35 | 98.90c | $-13.32 | $-0.04 | needs ~996 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10869 | 1218 | 1192 | 3 | 99.72c | $-8.84 | $-0.07 | needs ~2550 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16586 | 689 | 676 | 5 | 99.21c | $-4.73 | $-0.07 | needs ~700 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6600 | 6565 | 6525 | 491 | 92.63c | $-383.40 | $-0.63 | needs ~931 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13818 | 924 | 869 | 4 | 99.70c | $-154.65 | $-0.18 | needs ~1952 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11052 | 153 | 145 | 0 | 99.81c | $+25.10 | $+0.17 | needs ~1189 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13818 | 458 | 410 | 5 | 99.28c | $-200.20 | $-0.47 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16886 | 3431 | 3294 | 35 | 98.93c | $-139.04 | $-0.04 | needs ~932 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10869 | 1218 | 1156 | 3 | 99.72c | $-1.65 | $-0.00 | needs ~1410 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16586 | 689 | 658 | 5 | 99.23c | $-10.74 | $-0.02 | needs ~578 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6600 | 6565 | 6467 | 491 | 92.75c | $-4462.00 | $-0.74 | needs ~1001 more bets with no loss |

