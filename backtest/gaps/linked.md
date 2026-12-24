# Crypto bets that end at the same second (gap 4)

**Answer: no. FAIL.** The price gaps are real but they live for seconds, not minutes. Waiting orders get run over.
Written 24 Dec 2026. Paper only.

**Ceiling (rough guesses).** Most a day: about $10 on paper for Rule 1 if every offer is hit the instant we see it, about
$1 if we come a minute later, and $2 to $6 a day in December. Money needed: about $60 out at once. Bet size where it
stops growing: about $10 a bet (middle $8 to $9; few shares are on offer). A bad day: about -$50 to -$75.

## The idea
Kalshi's hourly ladder ("Bitcoin above $47,000 at 3 PM"), Kalshi's 15-minute round, Polymarket's hourly ladder and
Polymarket's up / down rounds can all end at the same second. Different people price them. Do the prices disagree enough
to pay us?

## Rule 1: Polymarket's hourly ladder priced by Kalshi's
Rule in `linked_rule.md`: buy at the offer when it is 5c+ under Kalshi's price after the fee, at two looks in a row,
at most $20, hold. The first helper's scoring script was never saved, so it was coded again (`gaps/linked_r1.py`).

| | Bets | Hours | Made per $100 | Luck range | Without best 5 hours |
|---|---|---|---|---|---|
| Picking dates (10 Nov to 8 Dec) | 206 | 122 | +$24.01 | -$1.13 to +$49.15 | -$49 |
| Sealed dates (9 to 23 Dec), scored once | 29 | 22 | +$17.34 | -$71 to +$106 | -$125 |
| - sealed, before Polymarket's move (14 Dec) | 8 | 5 | -$43.69 | | |
| - sealed, after the move | 21 | 17 | +$38.51 | -$75 to +$152 | -$83 |
| All dates | 235 | 144 | +$23.30 | -$0.93 to +$47.54 | -$25 |
| All, paying 1c more a share | 235 | 144 | +$19.55 | -$3.84 to +$42.94 | -$82 |
| First half / second half | 111 / 124 | 72 / 72 | +$35.84 / +$10.19 | | |
| All, without the peek (see traps) | 230 | 132 | +$22.39 | -$2.12 to +$46.89 | -$66 |

Fees: our own bot noted the site's fee on every bet: 0.07 until 20 Nov, 0.01 from 21 Nov. The table uses those. I had pinned
0.07 for all dates before opening the sealed ones, and only then checked the dates. With 0.07 everywhere: sealed +$7.84 on
19 bets, all +$29.58 on 178 bets (low end +$0.08), without best five -$17. With 0.01 everywhere (wrong for November's
first weeks) it would have looked like a pass: all +$27.57, without best five +$181. That is not the true fee.

**Why it fails:** 5 good hours out of 144 are the whole profit, and those are long shots bought at 9c to 28c. The sealed
two weeks hold 29 bets, so they prove nothing alone. And it is gone if we come late:

| No-peek version, all dates | Bets | Made per $100 |
|---|---|---|
| Bought at the offer in the recording | 230 | +$22.39 |
| Bought 1 minute later, at the price then | 216 | +$1.88 |
| Bought 2 minutes later, at the price then | 205 | -$2.97 |

A minute later the offer costs 6.6c more on average.

## Were the gaps really there?
Yes, but for seconds. Two recordings on 24 Dec:
- 11:25 to 12:40 UTC, both sites and Binance read together every 2 seconds, 14,670 offers compared. The middle offer was
  3.1c too dear. An offer 5c+ too cheap opened 4 times. The gaps were seen for 0, 2, 2 and 4 seconds, and the offers were
  gone after 2 to 6 seconds. Shares on offer: 5, 5, 6 and 55. None lasted the minute that Rule 1's two looks span.
- 03:52 to 06:43 UTC. That recording had no Kalshi books (a bug in our recorder), so Kalshi came from the minute recorder,
  in the parts where the hourly ladder was listed. 8 openings; the offers stood 1 to 18 seconds, middle 15 shares.

So a minute recorder catches a few of these by chance, and Rule 1 on paper buys them as if we stood there at that second.
Both recordings are one quiet morning: they show how long gaps last, not how much money there is.

## Sure pairs on Kalshi (test a)
Two bets on the same number that must pay $1 together, bought for less than $1 after fees. 840 hours of our minute
recorder, 9 Nov to 24 Dec, about 2.4 million pair looks. Read within a second of each other: 27 looks, $37.40 in total,
under $1 a day. Three of them make $21. The live recording (7,206 looks in the last 15 minutes of an hour) found none. The rest of the "gaps" came from reading the two books at different seconds.

## Waiting orders (test c)
Our free bid stands at the other market's price minus a margin. It fills only when somebody really sold below it.
Picking dates only; the sealed dates were not opened because every version loses.

| Where we wait | Priced from | Best version | Its result per $100 | Worst version |
|---|---|---|---|---|
| Kalshi hourly ladder, Ethereum | Kalshi 15-minute round | only near the start price, 5c under, no delay | +$0.99 (luck) | -$9.50 |
| the same, 1 second or more late | | near the start price, 3c under, 2 s | -$5.42 or worse | -$9.50 |
| Polymarket hourly ladder | Kalshi hourly ladder | 5c under, 5 s | -$0.79 | -$10.62 |
| Polymarket 1-hour up / down | Kalshi hourly ladder | 5c under, 3 s | -$5.65 | -$14.85 |

Bitcoin on the Kalshi ladder was only checked on 10 to 23 Nov (305 hours; each hour has thousands of trades to fetch).
Same story: buying or waiting at a price from the very same second looks good (up to +$21 per $100), two seconds later
every one of the 16 versions loses (-$1.15 to -$5.95). Nobody gets the very same second, so this is a pure speed race.

Our price itself is good: on 2,830 checks it forecasts as well as the last Polymarket trade (both are right on average to
a cent or two). But people sell into our bid just after Bitcoin moved, before our price has moved.

## Versions tried
About 200 by the first helper, about 170 by me: 3 fee settings, 4 ways to time Binance, one or two looks, 2 delays, 128
versions on Kalshi's ladder, 25 on Polymarket and the cuts by price, coin and reading time. About 370 in all.

## Traps
- **The recorder's time stamp on Polymarket books is late.** It is written when the whole batch is back, 0 to 23 seconds
  after the last Kalshi read (middle 4). "Binance 3 seconds before the stamp" can be after the book: a peek at the future.
  `linked_poly.py` now also keeps a price known before the batch was asked for. It did not change the answer here.
- The recorder writes a book only when it changed. "The next look" in the file is the next CHANGE, not the next minute.
- `/markets/orderbooks` at Kalshi needs one `tickers=` per market. Joined with commas it answers an error or an empty book.
- The first helper's own trap: using Kalshi's read before AND after keeps only the bets where the price came back.
- Polymarket lists today's fee on old markets.
- The gap-store release was full on 24 Dec 11:22 UTC (950 files): one 150-minute recording was lost. The live script now prints its answer itself.

## Run again
`python3 -m gaps.linked_rec extract 20261108 20261224 bt_cache/rec_linked`, `python3 -m gaps.linked_poly build <from> <to> x.pkl`,
`python3 -m gaps.linked_r1 pres x.pkl`, `python3 gaps/linked_raw.py <folder>` then `python3 gaps/linked_delay.py <folder>`,
`python3 -m gaps.linked_wait ladder|ud1h 20261110 20261208 5,8`, `python3 -m gaps.linked_sim pick ETH`,
`python3 -m gaps.linked_books bt_cache/rec_linked`, `python3 -m gaps.linked_live a|b <live file>`.
Data: `bt_cache/gap_linked` in release gap-store, plus `bt_cache/kc` and `bt_cache/nf/kwarn`.
