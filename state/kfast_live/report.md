# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 23036 coin-windows from 2026-11-10T10:30 to 2026-12-29T00:30 UTC (2826 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **335 of 23036** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 218 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15777 | 1096 | 1068 | 4 | 99.69c | $-18.04 | $-0.17 | needs ~2797 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12576 | 197 | 194 | 0 | 99.82c | $+1.56 | $+0.08 | needs ~2663 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15777 | 524 | 513 | 5 | 99.26c | $-13.24 | $-0.26 | needs ~780 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19346 | 3890 | 3847 | 38 | 98.91c | $-3.15 | $-0.01 | needs ~936 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12377 | 1478 | 1450 | 4 | 99.70c | $-11.73 | $-0.08 | needs ~2625 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18992 | 827 | 814 | 5 | 99.29c | $-1.49 | $-0.02 | needs ~733 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7651 | 7609 | 7566 | 555 | 92.78c | $-414.27 | $-0.59 | needs ~1021 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 15777 | 1096 | 1037 | 4 | 99.69c | $-103.93 | $-0.10 | needs ~1744 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 12576 | 197 | 187 | 0 | 99.82c | $+30.49 | $+0.16 | needs ~1235 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 15777 | 524 | 468 | 5 | 99.25c | $-146.69 | $-0.30 | needs ~758 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 19346 | 3890 | 3737 | 38 | 98.94c | $-26.81 | $-0.01 | needs ~850 more bets with no loss |
| Buy now, 60 s left (z 4+) | 12377 | 1478 | 1413 | 4 | 99.70c | $-10.12 | $-0.01 | needs ~1457 more bets with no loss |
| Buy now, 30 s left (z 4+) | 18992 | 827 | 796 | 5 | 99.30c | $+32.11 | $+0.04 | needs ~578 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 7651 | 7609 | 7502 | 555 | 92.90c | $-4801.90 | $-0.68 | needs ~1095 more bets with no loss |

