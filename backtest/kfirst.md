# Does bidding sooner get the real Kalshi bid more safe fills? (3 Dec 2026)

## Four weeks live, 3-29 Dec (30 Dec 2026): the lower bar did not hold up

Jan asked on 10 Dec to look again on 30 Dec. By window close day, real money for the real bot, paper $10 bids for the cards:

| card | 3-9 Dec | 10-16 | 17-23 | 24-29 | total | lost / bought | per $100 |
|---|---|---|---|---|---|---|---|
| Real bot (bar 2.3, real money) | +19.16 | +12.13 | -7.12 | +17.92 | **+$42.08** | 22 / 4,089 | +16c |
| kc_maker_mid_fast (bar 1.5, 15 s) | +112.49 | -42.23 | -70.19 | -9.58 | **-$9.51** | 183 / 9,629 | -1c |
| same, with the 2-lost-bids pause | +73.56 | +17.52 | -98.41 | -29.85 | -$37.18 | 75 / 3,733 | |
| kc_maker_mid (bar 1.5, 5 min) | -0.37 | -17.01 | -101.72 | +40.35 | -$78.75 | 50 / 4,110 | -19c |
| kc_maker_mid_10m_fast (bar 1.5, 90c+, from 10 min) | -58.49 | -74.44 | +132.21 | -35.72 | -$36.45 | 286 / 7,894 | -5c |
| kc_maker_safe_usd_10m (real bar, from 10 min, 5 min looks) | +27.85 | -20.05 | +8.82 | +19.87 | +$36.49 | 7 / 1,595 | +23c |
| kc_maker_safe_usd_10m_fast (real bar, from 10 min, 15 s) | +5.30 | +7.03 | +13.92 | +64.77 | +$91.02 | 20 / 2,858 | +32c |

- **The first week was the good one; the next three gave it all back.** Exam on mid_fast's live bets: "Behind, but could be bad luck", -1c per $100, first half +15c, second half -17c.
- **The pause doesn't rescue it.** The pause only counts a lost bid once its window is over (15 minutes later), so bids keep going in until then. Counted that way: -$37. (Counting the loss the moment the bid is placed shows +$162, but that looks into the future and is wrong.)
- **Verdict: drop the lower bar for the real bot.** The real bar 2.3 stays. The one card worth watching is `kc_maker_safe_usd_10m_fast` (the real bar, from 10 minutes, fast looks): +$91, 20 lost of 2,858, "Ahead, but could be luck".
- No live card ever ran "1.5 on both checks". The replay liked it, but the Kalshi-only 1.5 bar failed live, and that is no reason to try a near twin.

## Re-test on the fresh week, 3-9 Dec (10 Dec 2026)

The written-down re-test: exactly the same table, on 4,641 windows the replay had never seen (3-9 Dec, 7 coins, 6.9 days, every trade list complete, none empty). $5 bids, net a day, lost bids in the week in brackets. The real bot's own rule is the first row.

| bar | 20 s looks | 1 s looks | 15 s looks | 5 min looks |
|---|---|---|---|---|
| 2.3 (real bot) | $0.88 (8) | -$0.05 (13) | $0.78 (9) | $0.85 (1) |
| 2.0 | $3.18 (9) | $1.83 (17) | | |
| 1.5 on both checks | $7.74 (25) | $9.92 (37) | | |
| 1.5 on Kalshi's scale only (kc_maker_mid) | $6.61 (40) | $6.29 (61) | $5.20 (45) | $0.30 (10) |
| no bar | $6.57 (78) | $5.41 (122) | | |

What it means:

- **The lower bar won again, on a week it never saw.** Bar 1.5 made about $5-9 a day more than the real bar at $5 bids, both weeks. Week one (25 Nov-2 Dec): $7.92 against $3.65. Week two: $7.74 against $0.88. Two out of two.
- **But it loses far more bids.** 25-60 lost bids a week against about 8. And one bad day (6 Dec) took $7-35 back. The real bot pauses for the day after 2 lost bids; at bar 1.5 that pause would hit most days.
- **"Every 15-20 s" is what matters, not "every second".** At bar 1.5, 5-minute looks made $0.30 a day, 15-20 s looks $5-7. Looking every second added nothing (it adds losing bids as fast as winners). Same as week one.
- **Bar 1.5 on both checks (Binance AND Kalshi's scale) beat kc_maker_mid's bar both weeks** with a third fewer lost bids ($7.74 with 25 lost, against $6.61 with 40). If a lower bar ever goes real, this is the safer version.
- **The real rule had a weak week** ($0.88 a day at $5 bids). The real money agrees: +$19 over the 7 days.

### The live paper cards, same days (3-9 Dec, by window close day)

| card | 3 | 4 | 5 | 6 | 7 | 8 | 9 | total | lost / bought |
|---|---|---|---|---|---|---|---|---|---|
| Real bot (real money, ~$5-9 bids) | +0.17 | +7.89 | +9.43 | +2.32 | +1.14 | -1.85 | +0.06 | **+$19.16** | 5 / 1,172 |
| kc_maker_mid_fast (bar 1.5, 15 s, $10) | -4.22 | +54.97 | +43.17 | -25.67 | -5.73 | +31.14 | +18.83 | **+$112.49** | 40 / 2,542 |
| same bets with the real bot's 2-lost-bids pause | -14.28 | +20.82 | +16.57 | +3.16 | +2.16 | +35.49 | +28.26 | +$92.18 | 14 / 1,171 |
| kc_maker_mid (bar 1.5, 5 min, $10) | -6.11 | -4.57 | +14.53 | +2.80 | -3.01 | -4.88 | +0.87 | -$0.37 | 10 / 1,038 |
| kc_maker_safe_usd_10m (real bar, from 10 min, $10) | +2.59 | +4.39 | +3.79 | +5.35 | +3.66 | +2.91 | +5.16 | +$27.85 | 0 / 437 |

(3 Dec is a part day for mid_fast: it started about 11:44 UTC.) The live cards line up with the replay: same rule, 15 s looks +$112, 5-minute looks about $0. Exam on mid_fast's live bets: +45c per $100, "Ahead, but could be luck", luck range -14c to +$1.05, both halves ahead; it needs about 1,800 more bets (about 30 Dec) to be sure.

**Verdict:** the lower bar with fast looks keeps coming out ahead (two replay weeks + one live week), but it is a bumpier ride, and the 2-lost-bids pause cuts a big part of it. Not yet enough to change the real bot. Decide together with the 10-minute question around 20 Dec. Ceiling (rough guess): about $8 a day at $5 bids, ~$30 a day at $20 bids; account needed about $200 at $20 bids; a bad day about -$7 at $5 bids, -$35 at $20.

---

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
