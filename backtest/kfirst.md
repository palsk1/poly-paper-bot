# Does bidding sooner get the real Kalshi bid more safe fills? (3 Dec 2026)

Jan: "Can you backtest this now?" Short answer: **a small maybe, not worth touching the real bot for yet.**

## In short

- Data: 4,473 Kalshi 15-minute windows, 7 coins, 25 Nov 17:30 to 2 Dec 23:00 UTC (6.7 days). The speed box read each window's best bids every second, and Kalshi's whole trade list says what was really sold. The replay bids like the real bot (cushion 2.3, 95c+, 5.5 to 0.75 minutes left, $5 a bid) and is only bought when sellers really sold at its price after the bids that stood there first.
- **Looking every second instead of every 20 s: $3.35 a day instead of $2.80** at $5 bids. That is +0.54 a day. Day by day the gap is +0.45 a day, luck range -0.33 to +1.23: **ahead, but could be luck**.
- Why so little: the fast bot does win more (about 144 bids bought a day instead of 130), but it also catches every losing bid, every time. Two of the four losing windows passed the bar for only a few seconds. A slow bot often looks past those. So slowness works as a bit of free safety.
- Being first in line: if our bid always stood alone in front, that is worth about $0.60 a day more at $5 bids. That is the most a faster order could ever add, and no real bot gets all of it.
- Moving the bid up when someone outbids us: about +$0.40 a day at 20 s looks, nothing at 1 s. Could be luck too.
- All of it scales with the bid. At $20 bids multiply by four.

## What it can make at most (rough guess)

- Most in an average day: about +$0.50 on top of today, at $5 bids. Best case with every trick: about +$1.20.
- Money needed: nothing extra.
- Where it stops growing: with the bid size, same as the bot itself.
- A bad day: one more lost bid than the slow bot would have had, so about -$5 at $5 bids.

## The table

Averages of 6 runs with another starting moment of the loop, $5 a bid, per day over 6.7 days.

| Version | Windows bid in a day | Bought a day | Lost bids (whole stretch) | Won a day | Lost a day | **Net a day** | Per $100 bought |
|---|---|---|---|---|---|---|---|
| every 1 s | 251 | 144 | 4.0 | $6.30 | $-2.96 | **$+3.35** | +0.47 |
| every 5 s | 237 | 142 | 4.0 | $5.79 | $-2.97 | **$+2.82** | +0.40 |
| every 10 s | 226 | 137 | 3.0 | $5.35 | $-2.23 | **$+3.13** | +0.46 |
| every 20 s (the real bot today) | 209 | 130 | 2.7 | $4.78 | $-1.98 | **$+2.80** | +0.44 |
| every 60 s | 166 | 106 | 1.5 | $3.39 | $-1.12 | **$+2.28** | +0.43 |
| every 5 min (the old paper bot) | 64 | 42 | 0.2 | $1.15 | $-0.12 | **$+1.03** | +0.49 |
| every 20 s + move the bid up when outbid | 209 | 146 | 2.5 | $4.85 | $-1.61 | **$+3.24** | +0.45 |
| every 1 s + move the bid up when outbid | 251 | 182 | 4.0 | $6.42 | $-2.97 | **$+3.45** | +0.38 |
| every 20 s, always alone in front (best case) | 209 | 157 | 2.7 | $5.34 | $-1.98 | **$+3.36** | +0.43 |
| every 1 s, always alone in front (best case) | 251 | 173 | 4.0 | $6.97 | $-2.96 | **$+4.01** | +0.47 |
| every 1 s, cushion 2.5 | 230 | 130 | 2.0 | $4.98 | $-1.48 | **$+3.50** | +0.55 |
| every 1 s, cushion 2.8 | 195 | 108 | 1.0 | $3.46 | $-0.74 | **$+2.72** | +0.51 |
| every 20 s, from 7 minutes left | 209 | 131 | 3.2 | $5.73 | $-2.35 | **$+3.39** | +0.52 |

Cushion 2.5 and 2.8 at 1 s were picked after seeing which windows lost, so they are not a test.

## Day by day, every second against every 20 s

| Day | Every 1 s | Every 20 s | Gap |
|---|---|---|---|
| 25 Nov | $+0.70 | $+0.70 | +0.01 |
| 26 Nov | $+5.97 | $+4.37 | +1.60 |
| 27 Nov | $+6.56 | $+4.66 | +1.89 |
| 28 Nov | $+6.81 | $+5.26 | +1.56 |
| 29 Nov | $-2.30 | $-3.13 | +0.83 |
| 30 Nov | $+0.74 | $+2.60 | -1.87 |
| 01 Dec | $+1.46 | $+2.49 | -1.03 |
| 02 Dec | $+2.33 | $+1.70 | +0.63 |

## The losing windows

In how many of the 6 runs each speed got caught:

| Window | 1 s | 5 s | 10 s | 20 s | 60 s |
|---|---|---|---|---|---|
| KXBNB15M-26NOV282000-00 | 6 | 6 | 6 | 5 | 3 |
| KXDOGE15M-26NOV290730-30 | 6 | 6 | 6 | 6 | 5 |
| KXHYPE15M-26NOV300800-00 | 6 | 6 | 2 | 2 | 0 |
| KXSOL15M-26DEC010615-15 | 6 | 6 | 4 | 3 | 1 |

## The real bot's own bids

- All its real bids so far: 2,128. Never bought: 574, and 574 of those would have won. That is $12.64 left on the table next to $32.21 made. Every losing bid was bought.
- Check of the replay on the same days: the real bot bid in 1,422 of these windows, the replay at 20 s in 1,397, 1,209 the same. Of those the real bot got 906 bought, the replay 793. So the replay copies the real bot well.

## What it would change

Nothing now. The real bot's loop asks one coin after another and a round takes up to 12 s, so looking every second means rebuilding the loop. For about 50c a day that could be luck, that is not worth the risk on a bot that works. Worth another look when the bids are several times bigger, with more days recorded.

## Weak spots

- 6.7 days and 4 losing windows. One lost bid is $5, so the lost bids decide the result.
- The box saw only the best bid, once a second. Orders ahead of us that were pulled are not seen, which makes the replay a little harsh.
- The cushion is rebuilt from the box's Binance prices, not Binance's own 1-minute candles.

## Exam

The fast version as a bet list: Ahead, but could be luck (953 bets). That grades the Kalshi bid itself. The gain from speed is the day-by-day gap above: ahead, but could be luck.
