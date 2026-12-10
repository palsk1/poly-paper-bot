# Kalshi's hourly temperature rounds (7 Dec 2026)

Jan: "Merge it and do the weather dig." The stocks dig (`backtest/kstocks.md`) could not test these rounds, because
Kalshi's number for them is not one clean price. This dig does.

**Short answer: this is the best new lead in a while, and the weather feed it needs is free.** The real bot's late bid
works here even with Kalshi's slow number. With a faster number that Kalshi itself hands out for free, it does about
well over half again as much and gets the shared exam's "Looks real". All four cities are in (New York, Miami, Los
Angeles, Chicago; Miami was added the same night and turned out to be the best of the four). Nothing is built: a paper
card is Jan's call.

## The four plain lines (rough guess, four cities, history only)

- **Most it can make on an average day:** about $4.60 at $10 bids, $8.70 at $20, $19 at $50, $31 at $100.
- **Money needed in the account:** about $150 at $10 bids, about $600 at $50 bids (several bets are open at once,
  money comes back within the hour).
- **Where it stops growing:** not yet at $100 a bid (still about $1.04 per $100 there, against $1.21 at $10).
- **A bad day:** about minus $5 at $10 bids, minus $30 at $50, minus $63 at $100.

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

All four cities, by minutes left and the likely side's best buy price:

| Minutes left | 85-89c | 90-94c | 95-96c | 97-98c | 99c |
|---|---|---|---|---|---|
| 10 | 1 in 11 | 1 in 23 | 1 in 50 | 1 in 121 | 1 in 710 |
| 5 | 1 in 11 | 1 in 35 | 1 in 44 | 1 in 126 | 1 in 1,051 |
| 2 | 1 in 13 | 1 in 27 | 1 in 65 | 1 in 257 | 1 in 1,122 |

What it means: a 97c bet needs to lose less than 1 time in 33 to pay. It loses 1 in 120 to 1 in 260. The likely side is
priced too low here.

## The real bot's bid, unchanged

5 to 1 minutes left, likely side's best buy price 95c or more, bid 1c in front, cushion 2.3, hold to the result. Fills
only from contracts really sold into the bid. 45 days (23 Oct to 6 Dec), four cities.

| Cushion measured on | Bets | Lost | Total at $10 | A day | Per $100 | Worst day | Exam |
|---|---|---|---|---|---|---|---|
| Kalshi's finished number (5-6 min old) | 1,391 | 8 | +$128.21 | +$2.85 | +$0.97 | -$6.80 | Promising, needs more bets |
| **Kalshi's per-thermometer feed (about 2.5 min old, real arrival times)** | **1,817** | **8** | **+$206.07** | **+$4.58** | **+$1.21** | **-$5.08** | **Looks real** |
| A feed only 1 minute old (what a paid direct line might give) | 2,259 | 8 | +$329.10 | +$7.31 | +$1.55 | -$2.93 | not scored |

- With the slow number: first half of the days +$4.43 a day, second half +$1.34. Ahead in 6 of 7 weeks. Good, but the
  second half is much thinner.
- With the faster free feed: first half +$5.02 a day, second half +$4.16. Ahead in 7 of 7 weeks. The fresher number
  finds more safe bets (1,817 against 1,391) and loses no more of them.
- By city with the slow number: Miami +$1.47 a day (497 bets, 1 lost), New York +$1.01 (519 bets, 3 lost), Chicago
  +$0.35 (168, 1 lost), Los Angeles +$0.03 (207, 3 lost).

Bigger bids with the free feed: $20 bids +$8.67 a day, $50 +$18.84, $100 +$30.83 (worst day -$63).

## Other settings (574 to 639 per feed)

First half of the days picks, second half checks.

- **Slow number:** 619 of 639 settings ahead in the first half, 570 ahead in both. The first-half winner (bid 90c+,
  cushion 1.5, from 15 minutes out) made +$11.52 a day and then only +$1.80 a day on the fresh half, "Ahead, but could
  be luck". Same lesson as the stocks dig: the best setting of a sweep is the luckiest one.
- **Free faster feed:** 574 of 574 settings ahead in the first half, and all 574 ahead in the second half too. The
  first-half winner (bid 90c+, cushion 1.5 with the trend counted in, 15 to 1 minutes) made +$16.55 a day, then +$8.82
  on the fresh half, "Promising, needs more bets". Its 10-minute version over the whole period: +$10.66 a day at $10,
  but 73 lost of 4,218 and a worst day of -$26 (-$314 at $100 bids), so the real bot's 2.3 cushion is the calmer pick.
- **No cushion at all** (bid 90c+, 1c in front, 6 to 1 minutes): +$7.10 a day at $10 but 142 lost bets, worst day -$61,
  and it shrinks to +$4.80 a day at $100 bids with a worst day of -$674. The cushion is what makes it safe to size up.
- **Buying right away** (paying the gap and the fee) is about $0 everywhere. The money is in waiting.

## How late may the feed be?

Real rule, $10 bids, first half | second half of the days:

| The number we see is | First half a day | Second half a day |
|---|---|---|
| 1 minute old | +$7.90 | +$6.75 |
| 2 minutes old | +$6.75 | +$4.72 |
| Kalshi's free per-thermometer feed (real times, mostly 3 minutes at the look) | +$5.02 | +$4.16 |
| 4 minutes old | +$5.49 | +$2.67 |
| 6 minutes old (Kalshi's finished number) | +$4.43 | +$1.34 |

Every minute counts. A paid direct line to the thermometers could add about half again, but that is a later
question (Synoptic sells one; price not checked).

## Backward look: who really made money late?

Every real trade of the last 10 minutes, four cities, both parties. "In a hurry" = crossed the gap and paid the fee.
"Waiting" = their resting order was hit, no fee.

| Own side bought at | In a hurry, per $100 | Waiting, per $100 |
|---|---|---|
| 95-99c (last 10 to 5 min) | -$1.18 | +$1.23 |
| 95-99c (5 to 2 min) | -$1.11 | +$1.19 |
| 95-99c (last 2 min) | -$2.60 | +$1.13 |
| 90-95c (all three stretches) | -$0.08 to -$3.84 | +$2.76 to +$3.56 |
| under 50c (10 to 5 min) | -$11.31 | +$3.94 |

This is the strongest part, because it needs no guess about our fills. People who really waited with a bid on the
likely side at 95c+ made about $1.20 per $100 on 5.2 million contracts, in every stretch. The people in a hurry lose
in almost every row. Waiting on the likely side is the same side of the trade our bot takes.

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

## What happened next

Jan picked "Build both paper cards" (7 Dec). Two paper cards run it in the 15-second loop next to the fx metals cards:
`kc_maker_temp` (cushion on the free faster feed) and `kc_maker_temp_slow` (cushion on Kalshi's slow finished number).
$100 paper pot each, $10 bids, the real bot's bid unchanged. First compare about 21 Dec. The live cards count fills more
strictly than this history test, so expect smaller numbers.

## If Kalshi closes the faster feed (checked 7 Dec, Jan's ask)

The faster feed is not a leak: Kalshi lists it in its own API papers ("Get Weather Index", with the
unfinished minutes), so closing it is less likely than feared. If it goes anyway, in order:

1. **Kalshi's finished number** (5-6 minutes old). Free, and `kc_maker_temp_slow` already runs on it.
   History: +$2.85 a day at $10 against +$4.58 for the faster feed.
2. **wethr.net "Hourly Index API".** A weather site for bettors that rebuilds Kalshi's number itself,
   "usually 2 to 3 minutes before Kalshi publishes the minute", about the speed of the feed we use now.
   $99 a month (Developer plan). It is their guess, not Kalshi's number, and it never shows the
   single thermometers. Not tested by us.
3. **Synoptic Data, the firm Kalshi buys from.** Same thermometers (ids like KLGA1M). Paid business
   plans only, price on request; the free plan is for US students. The instant line is only in the
   dearer plans. Readings reach Synoptic 2-5 minutes after the minute, so not faster than today.
   Synoptic calls this feed "experimental", with outages of hours to days.
4. **NOAA's MADIS** (the government source behind Synoptic). Free with a form and about a week's wait,
   but it is worked through in 5-minute batches and one of its own pages says the public only gets
   every fifth minute. Slower than Kalshi's finished number: no use.
5. **Normal airport reports (METAR)**, free, about once an hour. Only good as a sanity check.

The one-minute archive at Iowa State is 12-36 hours late (history only).

In money: the faster feed is worth about $1.70 a day more than the slow number at $10 bids, and $99 a
month is about $3.30 a day. So a paid source only pays from roughly $25 bids up. Rough guess.
The same thermometers going silent (Synoptic outage) hits every source at once; then Kalshi falls
back to hourly airport reports and the cards simply make no bids (newest number too old).

## Hobby weather stations as an early warning (7 Dec, Jan's idea: "a research grade thermometer at the airport")

Jan's idea: put our own thermometer at the airport and be minutes ahead. The free version of it: hobby stations
already stand near every one of the 23 airports. Ambient Weather's public map (no key) shows 4 to 50 live ones
within about 5 km of each, with a fresh reading every minute, about 1 minute old. It keeps no history, so two live
recordings were made on 7 Dec (08:02-12:27 and 12:48-17:13 UTC: US night, sunrise and morning), about 690 stations
and 243,000 readings, next to Kalshi's official per-thermometer feed. `python3 wxhour.py hobby score`,
`backtest/wxhour_hobby_run.txt`.

**Answer: no help. Dropped.**

- The official thermometers report in **whole degrees Celsius**. Each one sits still and then jumps a full step
  (1.8 Fahrenheit degrees). In the two minutes our feed has not shown yet, the city number moves 0.11-0.33 F, and
  nearly all of that is such steps. The real air (the hobby stations) moves 0.01-0.15 F in the same time.
- Adding the hobby stations' move to our newest number: the miss stays the same in 6 of 8 city-rounds and shrinks a
  little in two (New York by day 0.131 -> 0.126 F, Los Angeles by day 0.325 -> 0.311 F). Too small to move a bid.
- Letting the hobby stations call the next official step (lined up at every step before): they called a step 2,483
  times and were right 284 times, about 1 in 9. "Nothing changed" was right 15,084 times of 16,160; with the hobby
  call 13,201. The miss on the city number got bigger in every city, day and night, from a fifth more (Chicago at
  night) to more than double (Miami at night).

Why: a hobby station a few km away differs from the airport's by more than the half degree that decides a step, and
that difference drifts with sun, wind and sea breeze. The same would hit an own thermometer outside the fence: the
official one rounds to whole degrees, and "about right" is not enough to know which side of a rounding line it is on.

Limits: one day, no weather front passed. A front would move everything by several degrees at once, and there
hobby stations probably do warn early, but those are also the hours when the rule's cushion already keeps the cards
out. Don't redo without a front day or a faster official source.

## Why so few bets (8 Dec, Jan: "check why weather is trading so little")

`python3 wxhour.py livecheck` (probe `nfx_wxhour_livecheck`) downloads the newest hours and replays the history rule
on the hours the live cards ran (7 Dec 13:00 to 8 Dec 17:00 UTC, 28 hours, four cities), next to the cards' real bids.

| Card | History rule, bets that really traded | Live card, bids | Live card, bought |
|---|---|---|---|
| kc_maker_temp (feed) | 23 | 29 | 7 |
| kc_maker_temp_slow | 16 | 18 | 2 |

- The live cards bid the right rungs: 27 of 29 live bids are rungs the history rule also picked.
- They missed 17 rungs that history bought, and 14 of those were 99c bids where nobody sat on the other side of the
  book (listed ask $1.00). The history test joined the 99c bid there; the live code skipped any rung with an empty far
  side. Miami was hit hardest (1 live bid against 7 traded history bets): its safe rungs mostly sit at 99c / $1.00.
- **Bug fix (same day):** for the weather cards an empty far side now means ask $1.00, so they join the 99c bid like
  the history test (`bot.kmaker_place`). Other kc cards are unchanged.
- Smaller causes: Kalshi answered "too many requests" on about 1 in 14 of the weather list calls (the shared 15-second
  loop reads 20+ series at once), and 3 missed rungs were 96-98c bids at a different minute.
- Money: a 99c bet makes 10c on a $10 bid and loses $9.90 when it flips, so the fix adds many bets but little money.
  These 28 hours were also quieter than the 45-day history (about 20 bets a day against about 40).

## 10 Dec check: do the weather and oil cards work? (Jan: "Is weather and oil paper working as intended?")

`python3 wxhour.py livecheck` (probe `nfx_wxhour_livecheck`) again, now on all hours 7 Dec 13:00 to 10 Dec 20:00 UTC.

| Card | History rule on the same hours, bets that really traded | Live card, bought |
|---|---|---|
| kc_maker_temp (feed) | 64 | 55 |
| kc_maker_temp_slow | 46 | 39 |

- The cards work: the live card got 86 in 100 of the bets the history rule would have had on the same hours. Most of the
  misses are from 7-8 Dec, before the 8 Dec fix (99c bids with nobody selling); since then only 3 were missed.
- These days are quiet: the history rule itself gives about 19 bets a day here against about 40 a day over the 45-day
  test. So "few bets" is the weather, not the code.
- The one big loss (New York, 9 Dec 9 AM, the "below 41" side at 98c, cushion 2.4-2.6) was taken by the history rule too,
  on both cushions. The morning warmed faster than the last hour's moves said. A real swing, not a bug.
- **Trend check (tested, not changed):** counting the last 30 minutes' trend into the cushion (`feed+drift`) made +$5.36
  a day instead of +$4.52 at $10 over the 47 days (1,938 bets, 6 lost, against 1,852 bets, 8 lost), but all of the
  extra came in the first half (second half +$3.83 against +$3.84 a day). Not worth a change.
- **Money tied up:** both cards bid many rungs at once and most 99c bids never fill (about 1 in 30 live), so up to $386
  sat in waiting bids. The $100 paper pot ran dry on 8 Dec while no bet was lost, and the bot added $300 ("3 refills").
  The P&L is right; the refills only mean the pot is too small for this card. A real weather bot at $10 bids would need
  about $400 in the account, or a cap on how many rungs it bids at once.
- **Bug fix (10 Dec):** the 15-second loop listed every series on every look, also when none of its rounds could be bid
  (temperature rounds close only on the full hour). Kalshi answered "too many requests" 854 times in one 6-hour run
  (13:14-19:00 UTC), on Bitcoin, S&P, euro, copper and temperature lists. Now a series is listed only when its next close
  is inside a card's minutes-left range (`bot.kmaker_window_near`): the weather cards now list in 21 of 240 looks an hour
  instead of every look in the loop's 10-minute windows, the oil and metal cards in 96 of 240. Rules unchanged.

Oil, same day (state/tracks.json): `kc_maker_oil` (bar 2.3) 208 bets, 5 lost, -$8.55 since 7 Dec; -$20.11 on day one,
+$11.56 on 8-10 Dec. `kc_maker_oil_26` (bar 2.6) 117 bets, 1 lost, +$7.88 since 8 Dec, about +$2.60 a day, right on the
history's +$2.50. Both bid about 40-60 times a trading day, more than history's ~26. A win pays 15-20c on $10, a loss
costs about $9.70, so one loss eats 50-65 wins: that is why the money grows slowly. Working as intended; compare the two
about 21 Dec.

## Traps

- `live_data/events/{event}` for these rounds gives `v` as a bundle (`temp_f`, `status`), not a number.
- City ids: `nyc`, `miami`, `chicago`, `la-coastal` (not `la`).
- Batch price candles answer empty for these series; one call per step works (slow: about 50 minutes a city).
- Kalshi's temperature number goes back about 44 days; prices and trades go back to 10 Sep.
- The early part of each hour's number is whole degrees (older, coarser points). Only the last hour matters here.

Code: `python3 wxhour.py look` (probe `nfx_wxhour_look`), `fetch <series>` (probe `nfx_wxhour_fetch_<series>`, one
city a run), `feed` (live look at the per-thermometer feed), `lat` (its history with arrival times), `run [log]`.
Data `bt_cache/nf/wxhour/` in the price store. Full printout: `backtest/wxhour_run.txt`.
