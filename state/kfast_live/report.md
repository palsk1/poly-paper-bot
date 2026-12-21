# Fast Kalshi paper bot (last 45 seconds)

Live paper test, `kfastlive.py`. 18077 coin-windows from 2026-11-10T10:30 to 2026-12-21T01:00 UTC (2275 closes watched). Paper only, nothing is really bought.

Binance guessed Kalshi's result wrong on **254 of 18077** windows. Reading the Kalshi book takes about 144 ms (slowest 1 in 10: 223 ms).

P&L is after Kalshi's fee. "Full" = how often the whole order got filled. The proof line uses the repo's rule: one loss costs about a dollar a contract, so losses have to be rarer than what one bet earns, with 90% confidence.

## Orders of 10 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12520 | 840 | 815 | 4 | 99.69c | $-23.09 | $-0.28 | needs ~3021 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10065 | 142 | 139 | 0 | 99.80c | $+1.35 | $+0.10 | needs ~2226 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12520 | 425 | 415 | 5 | 99.27c | $-20.75 | $-0.50 | needs ~903 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15263 | 3148 | 3110 | 31 | 98.89c | $+1.53 | $+0.00 | needs ~796 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9889 | 1107 | 1082 | 3 | 99.71c | $-10.51 | $-0.10 | needs ~2606 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15003 | 631 | 619 | 4 | 99.16c | $+4.70 | $+0.08 | needs ~479 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5957 | 5925 | 5886 | 436 | 92.65c | $-292.48 | $-0.53 | needs ~782 more bets with no loss |

## Orders of 100 contracts

| Test | Chances | Bought | Full | Lost | Avg price | P&L | P&L per $100 | Proof |
|---|---|---|---|---|---|---|---|---|
| Buy now, 45 s left, Binance very sure (z 4+) (main) | 12520 | 840 | 788 | 4 | 99.69c | $-173.10 | $-0.22 | needs ~1979 more bets with no loss |
| Buy now, 45 s left, Binance extremely sure (z 6+) (main) | 10065 | 142 | 134 | 0 | 99.81c | $+23.85 | $+0.18 | needs ~1164 more bets with no loss |
| Wait at 99.5c, 45 s left (z 4+) (main) | 12520 | 425 | 380 | 5 | 99.27c | $-219.48 | $-0.56 | needs ~880 more bets with no loss |
| Wait at 99.8c, 45 s left (z 2+) (main) | 15263 | 3148 | 3022 | 31 | 98.92c | $+4.26 | $+0.00 | needs ~745 more bets with no loss |
| Buy now, 60 s left (z 4+) | 9889 | 1107 | 1046 | 3 | 99.72c | $-26.69 | $-0.03 | needs ~1493 more bets with no loss |
| Buy now, 30 s left (z 4+) | 15003 | 631 | 601 | 4 | 99.18c | $+79.08 | $+0.13 | needs ~389 more bets with no loss |
| Control: buy the favourite at 45 s, no Binance | 5957 | 5925 | 5832 | 436 | 92.79c | $-3542.16 | $-0.65 | needs ~851 more bets with no loss |

