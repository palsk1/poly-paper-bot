# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18090 coin-windows from 2026-11-10T10:30 to 2026-12-20T21:15 UTC (2277 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **258 of 18090** windows. Reading the Kalshi book takes about 143 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12509 | 845 | 820 | 5 | 99.68c | $-32.88 | $-0.40 | needs ~3607 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10044 | 144 | 141 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2258 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12509 | 425 | 415 | 6 | 99.27c | $-30.59 | $-0.73 | needs ~1074 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15261 | 3158 | 3120 | 33 | 98.89c | $-17.76 | $-0.06 | needs ~1012 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9866 | 1117 | 1092 | 4 | 99.72c | $-20.61 | $-0.19 | needs ~3390 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14991 | 627 | 615 | 4 | 99.15c | $+4.68 | $+0.08 | needs ~476 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5982 | 5950 | 5911 | 440 | 92.63c | $-303.71 | $-0.55 | needs ~797 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12509 | 845 | 793 | 5 | 99.69c | $-270.55 | $-0.34 | needs ~2410 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10044 | 144 | 136 | 0 | 99.81c | $+24.03 | $+0.18 | needs ~1172 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12509 | 425 | 380 | 6 | 99.26c | $-317.84 | $-0.81 | needs ~1048 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15261 | 3158 | 3032 | 33 | 98.92c | $-187.86 | $-0.06 | needs ~957 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9866 | 1117 | 1056 | 4 | 99.72c | $-126.69 | $-0.12 | needs ~2025 more bets with no loss |
| Buy now, 30 s left (z 4+) | 14991 | 627 | 597 | 4 | 99.17c | $+78.54 | $+0.13 | needs ~387 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5982 | 5950 | 5857 | 440 | 92.77c | $-3655.45 | $-0.67 | needs ~867 more bets with no loss |

