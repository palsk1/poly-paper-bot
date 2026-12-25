# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 20489 coin-windows from 2026-11-10T10:30 to 2026-12-25T00:15 UTC (2543 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **288 of 20489** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 220 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14105 | 938 | 911 | 4 | 99.69c | $-21.75 | $-0.24 | needs ~3060 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11276 | 154 | 151 | 0 | 99.80c | $+1.40 | $+0.09 | needs ~2326 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14105 | 462 | 452 | 5 | 99.28c | $-18.54 | $-0.41 | needs ~881 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17250 | 3502 | 3460 | 35 | 98.90c | $-6.51 | $-0.02 | needs ~925 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11094 | 1234 | 1207 | 3 | 99.72c | $-8.75 | $-0.07 | needs ~2565 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16940 | 706 | 693 | 5 | 99.22c | $-4.29 | $-0.06 | needs ~704 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6761 | 6724 | 6683 | 501 | 92.65c | $-388.74 | $-0.62 | needs ~945 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 14105 | 938 | 882 | 4 | 99.70c | $-152.95 | $-0.17 | needs ~1960 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 11276 | 154 | 146 | 0 | 99.81c | $+25.28 | $+0.17 | needs ~1188 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 14105 | 462 | 414 | 5 | 99.28c | $-198.20 | $-0.46 | needs ~861 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 17250 | 3502 | 3361 | 35 | 98.93c | $-69.52 | $-0.02 | needs ~859 more bets with no loss |
| Buy now, 60 s left (z 4+) | 11094 | 1234 | 1171 | 3 | 99.72c | $+0.55 | $+0.00 | needs ~1408 more bets with no loss |
| Buy now, 30 s left (z 4+) | 16940 | 706 | 675 | 5 | 99.24c | $-5.00 | $-0.01 | needs ~578 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6761 | 6724 | 6625 | 501 | 92.78c | $-4519.04 | $-0.73 | needs ~1016 more bets with no loss |

