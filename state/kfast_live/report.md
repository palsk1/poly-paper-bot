# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20156 coin-windows from 2026-11-10T10:30 to 2026-12-24T11:30 UTC (2506 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **285 of 20156** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 221 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13879 | 930 | 904 | 4 | 99.69c | $-21.77 | $-0.24 | needs ~3042 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11095 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13879 | 460 | 450 | 5 | 99.28c | $-18.64 | $-0.41 | needs ~882 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16968 | 3450 | 3409 | 35 | 98.90c | $-12.83 | $-0.04 | needs ~994 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10907 | 1219 | 1192 | 3 | 99.72c | $-8.85 | $-0.07 | needs ~2551 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16668 | 695 | 682 | 5 | 99.22c | $-4.72 | $-0.07 | needs ~706 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6656 | 6621 | 6581 | 494 | 92.64c | $-384.55 | $-0.63 | needs ~936 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13879 | 930 | 875 | 4 | 99.70c | $-153.84 | $-0.17 | needs ~1956 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11095 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13879 | 460 | 412 | 5 | 99.28c | $-199.20 | $-0.47 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 16968 | 3450 | 3312 | 35 | 98.93c | $-133.03 | $-0.04 | needs ~928 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10907 | 1219 | 1156 | 3 | 99.72c | $-1.66 | $-0.00 | needs ~1409 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16668 | 695 | 664 | 5 | 99.23c | $-10.17 | $-0.02 | needs ~581 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6656 | 6621 | 6523 | 494 | 92.77c | $-4476.44 | $-0.73 | needs ~1007 more bets with no loss |

