# Kalshi's hourly temperature rounds (7 Dec 2026)

Jan: "Merge it and do the weather dig." The stocks dig (`backtest/kstocks.md`) could not test these rounds, because
Kalshi's number for them is not one clean price. This dig does.

**Short answer: this is the best new lead in a while, and the weather feed it needs is free.** The real bot's late bid
works here even with Kalshi's slow number. With a faster number that Kalshi itself hands out for free, it does about
twice as well and gets the shared exam's "Looks real". Three cities so far (New York, Los Angeles, Chicago); Miami's
history is still downloading and gets added. Nothing is built: a paper card is Jan's call.

## The four plain lines (rough guess, three cities, history only)

- **Most it can make on an average day:** about $2.70 at $10 bids, $5 at $20, $11 at $50, $17 at $100.
- **Money needed in the account:** about $100 at $10 bids, about $500 at $50 bids (several bets are open at once,
  money comes back within the hour).
- **Where it stops growing:** not yet at $100 a bid (still about $0.90 per $100 there, against $1.11 at $10).
- **A bad day:** about minus $7 at $10 bids, minus $37 at $50, minus $81 at $100.

## What these bets are

- Every hour, in four cities: "Will New York be at 47 degrees or above at 6 PM?" About ten steps, one degree apart.
  Each bet lives one hour. Series: `KXTEMPNYCHS` (New York), `KXTEMPMIAH` (Miami), `KXTEMPLAXHS` (Los Angeles),
  `KXTEMPCHIHS` (Chicago). Older twins (`KXTEMPNYCH`, `KXTEMPAUSH`, `KXTEMPDCH` ...) no longer run.
- They trade well: New York about 375,000 contracts a day, Miami 220,000, Los Angeles 130,000, Chicago 65,000.
- The answer is the "Kalshi Weather Index": the plain average of a handful of airport thermometers (8 around New York,
  5 in the other cities), read every minute. Source: Synoptic Data. Rules: `assets.kalshi.com/contract_terms/NYCWINDEX.pdf`.
- **The catch:** Kalshi publishes each minute's finished number 5 minutes late. So at the bell, the number on Kalshi's
  page is 5 to 6 minutes old.
- **The find:** Kalshi also has a public address that shows each thermometer's reading as it arrives
  (`/live_data/weather/{city}?detailed=true`, no key, no login). Readings arrive about 2 minutes 20 seconds after their
  minute (97 in 100 within 3 minutes, measured on 45 days). The finished number is exactly the average of those readings
  (checked: the difference is 0.00 on every day). So anyone can know the number about 2.5 minutes after the fact,
  instead of 5 to 6. Free.

## How often does the likely side still lose?

All three cities, by minutes left and the likely side's best buy price:

| Minutes left | 85-89c | 90-94c | 95-96c | 97-98c | 99c |
|---|---|---|---|---|---|
| 10 | 1 in 11 | 1 in 23 | 1 in 46 | 1 in 114 | 1 in 732 |
| 5 | 1 in 12 | 1 in 35 | 1 in 40 | 1 in 131 | 1 in 742 |
| 2 | 1 in 12 | 1 in 29 | 1 in 71 | 1 in 214 | 1 in 1,578 |

What it means: a 97c bet needs to lose less than 1 time in 33 to pay. It loses 1 in 130 to 1 in 200. The likely side is
priced too low here.

## The real bot's bid, unchanged

5 to 1 minutes left, likely side's best buy price 95c or more, bid 1c in front, cushion 2.3, hold to the result. Fills
only from contracts really sold into the bid. 45 days (23 Oct to 6 Dec), three cities.

| Cushion measured on | Bets | Lost | Total at $10 | A day | Per $100 | Worst day | Exam |
|---|---|---|---|---|---|---|---|
| Kalshi's finished number (5-6 min old) | 894 | 7 | +$62.08 | +$1.38 | +$0.73 | -$8.00 | Promising, needs more bets |
| **Kalshi's per-thermometer feed (about 2.5 min old, real arrival times)** | **1,176** | **6** | **+$122.36** | **+$2.72** | **+$1.11** | **-$6.60** | **Looks real** |
| A feed only 1 minute old (what a paid direct line might give) | 1,483 | 4 | +$222.13 | +$4.94 | +$1.60 | -$2.62 | Looks real |

- With the slow number: first half of the days +$2.58 a day, second half +$0.23. Ahead in 6 of 7 weeks. Good, but the
  second half is thin.
- With the faster free feed: first half +$2.90 a day, second half +$2.54. Ahead in 7 of 7 weeks. The fresher number
  finds more safe bets (1,176 against 894) and still loses one fewer.
- By city with the slow number: New York +$1.01 a day (519 bets, 3 lost), Chicago +$0.35 (168, 1 lost), Los Angeles
  +$0.03 (207, 3 lost).

Bigger bids with the free feed: $20 bids +$5.12 a day, $50 +$10.85, $100 +$17.05 (worst day -$81).

## Other settings (565 to 620 per feed)

First half of the days picks, second half checks.

- **Slow number:** 607 of 620 settings ahead in the first half, 414 ahead in both. But the first-half winner (bid 90c+,
  cushion 1.5, from 15 minutes out) made +$8.73 a day and then lost $2.48 a day on the fresh half. Same lesson as the
  stocks dig: the best setting of a sweep is the luckiest one.
- **Free faster feed:** 565 of 565 settings ahead in the first half, 547 ahead in both halves. All ten first-half
  winners stayed ahead. The first-half winner (bid 90c+, cushion 1.5 with the trend counted in, 15 to 1 minutes) made
  +$11.82 a day, then +$3.48 on the fresh half, "Ahead, but could be luck". It loses more often (51 lost of 2,914 in
  the 10-minute version, worst day -$24 at $10), so the real bot's 2.3 cushion is the calmer pick.
- **No cushion at all** (bid 90c+, 1c in front, 6 to 1 minutes): +$4.53 a day at $10 but 103 lost bets, worst day -$62,
  and it turns negative at $100 bids. The cushion is what makes it safe to size up.
- **Buying right away** (paying the gap and the fee) is about $0 everywhere. The money is in waiting.

## How late may the feed be?

Real rule, $10 bids, first half | second half of the days:

| The number we see is | First half a day | Second half a day |
|---|---|---|
| 1 minute old | +$5.39 | +$4.50 |
| 2 minutes old | +$4.21 | +$2.87 |
| Kalshi's free per-thermometer feed (real times, mostly 3 minutes at the look) | +$2.90 | +$2.54 |
| 4 minutes old | +$3.25 | +$1.23 |
| 6 minutes old (Kalshi's finished number) | +$2.58 | +$0.23 |

Every minute counts. A paid direct line to the thermometers could roughly double it again, but that is a later
question (Synoptic sells one; price not checked).

## Backward look: who really made money late?

Every real trade of the last 10 minutes, three cities, both parties. "In a hurry" = crossed the gap and paid the fee.
"Waiting" = their resting order was hit, no fee.

| Own side bought at | In a hurry, per $100 | Waiting, per $100 |
|---|---|---|
| 95-99c (last 10 to 5 min) | -$0.15 | +$1.09 |
| 95-99c (5 to 2 min) | -$0.53 | +$1.18 |
| 95-99c (last 2 min) | -$2.43 | +$1.10 |
| 90-95c (all three stretches) | -$0.74 to -$4.30 | +$2.97 to +$3.35 |
| under 50c (10 to 5 min) | -$12.46 | -$0.63 |

This is the strongest part, because it needs no guess about our fills. People who really waited with a bid on the
likely side at 95c+ made about $1.10 per $100 on 3.2 million contracts, in every stretch. The losers are people
buying long shots in a hurry. That is the same side of the trade our bot takes.

## Why believe it less

- **45 days only.** Kalshi keeps its temperature number about 44 days back, so there is no older history to check on.
- **Found by looking.** The real rule was fixed before the data, but the feed idea and its timing came from this dig.
- **Bets in one hour are linked.** If New York cools fast, several steps lose together. The exam counts by hour and day.
- **Fills are counted kindly:** every contract sold at our price or lower after our bid counts as ours, as in all the
  other bid tests. The real bot gets a little less.
- **The pros see more.** A 1-minute-old number is clearly better than ours. We would be the slower fish, picking up
  what the fast ones leave. It still paid in history.
- **One thermometer down** makes the number jump ("degraded" minutes: about 1 in 10 in New York, 1 in 5 in Chicago).
  The test includes them.
- The per-thermometer feed must keep showing unfinished minutes. Kalshi could switch that off any day.
- A real bot would need money in the right part of the Kalshi account (these sit in "exchange index" 0, not Crypto).

## What I would do

A paper card with the real bot's rule and the free faster feed, next to a twin on the slow number, in the same
15-second loop as the fx metals cards. Two weeks of paper tells us if the fills are real. Jan decides.

## Traps

- `live_data/events/{event}` for these rounds gives `v` as a bundle (`temp_f`, `status`), not a number.
- City ids: `nyc`, `miami`, `chicago`, `la-coastal` (not `la`).
- Batch price candles answer empty for these series; one call per step works (slow: about 50 minutes a city).
- Kalshi's temperature number goes back about 44 days; prices and trades go back to 10 Sep.
- The early part of each hour's number is whole degrees (older, coarser points). Only the last hour matters here.

Code: `python3 wxhour.py look` (probe `nfx_wxhour_look`), `fetch <series>` (probe `nfx_wxhour_fetch_<series>`, one
city a run), `feed` (live look at the per-thermometer feed), `lat` (its history with arrival times), `run [log]`.
Data `bt_cache/nf/wxhour/` in the price store. Full printout: `backtest/wxhour_run.txt`.
