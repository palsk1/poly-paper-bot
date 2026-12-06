# Does bidding sooner get the real Kalshi bid more safe fills? (3 Dec 2026)

**Run again on 6 Dec 2026 on the whole trade lists.** The first run (3 Dec) used trade lists that were saved empty for the busiest windows (two thirds of Bitcoin's, and most windows that flipped), so it bought too few bids, winners and losers alike. With the full lists the real rule at 20 s makes $3.65 a day at $5 bids (was $2.80) and looking every second $3.99 (was $3.35), with 5 losing windows instead of 4. The answer is the same: a small maybe, could be luck, real bot unchanged. The lower-bar rows behind the paper card `kc_maker_mid_fast` were run again too, same days, $5 bids, net a day at 20 s / 1 s looks (lost bids in brackets): bar 2.0 $4.11 (6) / $5.35 (9); bar 1.5 on both checks $7.92 (19) / $7.16 (31); kc_maker_mid style $9.10 (35) / $8.41 (55); no bar $10.48 (74) / $8.09 (118). So the lower bar still made more in this one good week, but with more lost bids than first counted, and looking every second no longer adds anything to it (it adds losing bids faster than winning ones).

Jan: "Can you backtest this now?" Short answer: **a small maybe, not worth touching the real bot for yet.**

## In short

- Data: 4,501 Kalshi 15-minute windows, 7 coins, 25 Nov 17:30 to 3 Dec 00:00 UTC (6.7 days). The speed box read each window's best bids every second, and Kalshi's whole trade list says what was really sold. The replay bids like the real bot (cushion 2.3, 95c+, 5.5 to 0.75 minutes left, $5 a bid) and is only bought when sellers really sold at its price after the bids that stood there first.
- **Looking every second instead of every 20 s: $3.99 a day instead of $3.65** at $5 bids. That is +0.34 a day. Day by day the gap is +0.29 a day, luck range -0.80 to +1.38: **ahead, but could be luck**.
- Why so little: the fast bot does win more (about 165 bids bought a day instead of 148), but it also catches every losing bid, every time. Two of the four losing windows passed the bar for only a few seconds. A slow bot often looks past those. So slowness works as a bit of free safety.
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
| every 1 s | 251 | 165 | 5.0 | $7.64 | $-3.65 | **$+3.99** | +0.49 |
| every 5 s | 237 | 164 | 4.3 | $6.92 | $-3.19 | **$+3.73** | +0.46 |
| every 10 s | 226 | 158 | 3.3 | $6.36 | $-2.45 | **$+3.90** | +0.50 |
| every 20 s (the real bot today) | 209 | 148 | 2.7 | $5.61 | $-1.97 | **$+3.65** | +0.50 |
| every 60 s | 166 | 121 | 1.5 | $3.97 | $-1.11 | **$+2.86** | +0.48 |
| every 5 min (the old paper bot) | 64 | 48 | 0.3 | $1.34 | $-0.24 | **$+1.10** | +0.47 |
| every 20 s + move the bid up when outbid | 209 | 166 | 2.5 | $5.67 | $-1.60 | **$+4.07** | +0.49 |
| every 1 s + move the bid up when outbid | 251 | 208 | 5.0 | $7.66 | $-3.68 | **$+3.98** | +0.39 |
| every 20 s, always alone in front (best case) | 209 | 180 | 2.7 | $6.26 | $-1.97 | **$+4.30** | +0.48 |
| every 1 s, always alone in front (best case) | 251 | 199 | 5.0 | $8.42 | $-3.65 | **$+4.77** | +0.49 |
| every 1 s, cushion 2.5 | 230 | 148 | 3.0 | $5.97 | $-2.19 | **$+3.79** | +0.52 |
| every 1 s, cushion 2.8 | 195 | 125 | 1.0 | $4.17 | $-0.74 | **$+3.43** | +0.56 |
| every 20 s, from 7 minutes left | 209 | 149 | 3.2 | $6.73 | $-2.33 | **$+4.40** | +0.60 |

Cushion 2.5 and 2.8 at 1 s were picked after seeing which windows lost, so they are not a test.

## Day by day, every second against every 20 s

| Day | Every 1 s | Every 20 s | Gap |
|---|---|---|---|
| 25 Nov | $+1.25 | $+1.02 | +0.23 |
| 26 Nov | $+1.73 | $+4.80 | -3.07 |
| 27 Nov | $+7.48 | $+5.36 | +2.12 |
| 28 Nov | $+8.46 | $+6.18 | +2.28 |
| 29 Nov | $-0.83 | $-2.41 | +1.58 |
| 30 Nov | $+2.04 | $+3.44 | -1.41 |
| 01 Dec | $+2.99 | $+3.54 | -0.55 |
| 02 Dec | $+3.62 | $+2.50 | +1.12 |

## The losing windows

In how many of the 6 runs each speed got caught:

| Window | 1 s | 5 s | 10 s | 20 s | 60 s |
|---|---|---|---|---|---|
| KXBNB15M-26NOV282000-00 | 6 | 6 | 6 | 5 | 3 |
| KXBTC15M-26NOV260915-15 | 6 | 2 | 2 | 0 | 0 |
| KXDOGE15M-26NOV290730-30 | 6 | 6 | 6 | 6 | 5 |
| KXHYPE15M-26NOV300800-00 | 6 | 6 | 2 | 2 | 0 |
| KXSOL15M-26DEC010615-15 | 6 | 6 | 4 | 3 | 1 |

## The real bot's own bids (numbers of 3 Dec, not run again on 6 Dec)

- All its real bids so far: 2,128. Never bought: 574, and 574 of those would have won. That is $12.64 left on the table next to $32.21 made. Every losing bid was bought.
- Check of the replay on the same days: the real bot bid in 1,422 of these windows, the replay at 20 s in 1,397, 1,209 the same. Of those the real bot got 906 bought, the replay 793. So the replay copies the real bot well.

## What it would change

Nothing now. The real bot's loop asks one coin after another and a round takes up to 12 s, so looking every second means rebuilding the loop. For about 50c a day that could be luck, that is not worth the risk on a bot that works. Worth another look when the bids are several times bigger, with more days recorded.

## Weak spots

- 6.7 days and 4 losing windows. One lost bid is $5, so the lost bids decide the result.
- The box saw only the best bid, once a second. Orders ahead of us that were pulled are not seen, which makes the replay a little harsh.
- The cushion is rebuilt from the box's Binance prices, not Binance's own 1-minute candles.

## Exam

The fast version as a bet list: Promising, needs more bets (1106 bets). That grades the Kalshi bid itself. The gain from speed is the day-by-day gap above: ahead, but could be luck.
