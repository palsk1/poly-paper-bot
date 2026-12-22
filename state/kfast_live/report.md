# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18887 coin-windows from 2026-11-10T10:30 to 2026-12-22T10:00 UTC (2365 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **268 of 18887** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 222 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13059 | 880 | 854 | 4 | 99.69c | $-22.49 | $-0.26 | needs ~3027 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10467 | 148 | 145 | 0 | 99.80c | $+1.36 | $+0.09 | needs ~2304 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13059 | 439 | 429 | 5 | 99.27c | $-19.92 | $-0.46 | needs ~895 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15931 | 3260 | 3222 | 32 | 98.90c | $+0.56 | $+0.00 | needs ~822 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10289 | 1157 | 1132 | 3 | 99.71c | $-9.27 | $-0.08 | needs ~2495 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15652 | 657 | 644 | 5 | 99.18c | $-5.03 | $-0.08 | needs ~675 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6226 | 6192 | 6152 | 462 | 92.65c | $-366.06 | $-0.64 | needs ~898 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 13059 | 880 | 825 | 4 | 99.69c | $-164.14 | $-0.20 | needs ~1963 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10467 | 148 | 140 | 0 | 99.81c | $+24.48 | $+0.17 | needs ~1181 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 13059 | 439 | 392 | 5 | 99.27c | $-211.35 | $-0.52 | needs ~872 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15931 | 3260 | 3129 | 32 | 98.93c | $-3.24 | $-0.00 | needs ~766 more bets with no loss |
| Buy now, 60 s left (z 4+) | 10289 | 1157 | 1096 | 3 | 99.72c | $-10.52 | $-0.01 | needs ~1413 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15652 | 657 | 626 | 5 | 99.20c | $-16.12 | $-0.03 | needs ~562 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 6226 | 6192 | 6094 | 462 | 92.78c | $-4287.19 | $-0.75 | needs ~968 more bets with no loss |

