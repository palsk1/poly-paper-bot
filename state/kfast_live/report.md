# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 15053 coin-windows from 2026-11-10T10:30 to 2026-12-13T09:15 UTC (1939 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **212 of 15053** windows. Reading the Kalshi book takes about 145 ms (slowest 1 in 10: 227 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10525 | 730 | 707 | 3 | 99.67c | $-14.44 | $-0.20 | needs ~2312 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8500 | 128 | 125 | 0 | 99.81c | $+1.13 | $+0.09 | needs ~2417 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10525 | 372 | 362 | 4 | 99.25c | $-13.75 | $-0.38 | needs ~742 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12755 | 2711 | 2681 | 26 | 98.90c | $+7.12 | $+0.03 | needs ~690 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8353 | 967 | 944 | 3 | 99.72c | $-13.55 | $-0.14 | needs ~2873 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12551 | 541 | 531 | 3 | 99.13c | $+9.92 | $+0.19 | needs ~349 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4967 | 4941 | 4908 | 353 | 92.74c | $-182.07 | $-0.40 | needs ~597 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 10525 | 730 | 688 | 3 | 99.68c | $-94.32 | $-0.14 | needs ~1535 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 8500 | 128 | 122 | 0 | 99.81c | $+20.80 | $+0.17 | needs ~1233 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 10525 | 372 | 331 | 4 | 99.25c | $-148.54 | $-0.43 | needs ~721 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 12755 | 2711 | 2610 | 26 | 98.93c | $+58.66 | $+0.02 | needs ~652 more bets with no loss |
| Buy now, 60 s left (z 4+) | 8353 | 967 | 919 | 3 | 99.73c | $-66.19 | $-0.07 | needs ~1694 more bets with no loss |
| Buy now, 30 s left (z 4+) | 12551 | 541 | 515 | 3 | 99.14c | $+127.31 | $+0.24 | needs ~278 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 4967 | 4941 | 4870 | 353 | 92.89c | $-2349.59 | $-0.51 | needs ~663 more bets with no loss |

