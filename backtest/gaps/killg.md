# Trying to break rule G, the late pump price bids (24 Dec 2026)

**Verdict: SURVIVES. But it pays about half the dollars a day the first report said.**

## The four numbers I believe (rough)

- **Most it makes a day on $300:** about $2 to $2.80 at $25 a rung (last 60 nights). At $10 a rung about $0.85 to $1.15.
  The first report said about $5. That is the nine-month average, and spring and September had twice as many bets.
- **Money needed:** $300. On a middle night about $50 is out lately ($98 over nine months).
- **Where it stops growing:** not re-measured. At $50 a rung the last 60 nights made $3.20 to $5.20 a day.
- **Bad day:** -$49 or -$50 has happened. One night in ten could cost $112 if the number lands in the worst spot. The most crowded night: $211.

## Own rebuild, from the raw lists

1,267 bets, 298 nights, 28 lost, +$4.57 per $100 (luck range +$3.80 to +$5.30). Sealed nights +$5.54.
The first report: +$4.66 and +$5.60. It counts each look as a bet (1,370). One rung and side = one bet gives 1,295 there.
1,199 bets are the same. The rest differ because I also count waiting money against the $150 and $300 limits, and the first
code only counts money already spent. No peeking found in the first code.

## Attacks, per $100

| Attack | All nights | Sealed |
|---|---|---|
| As claimed | +$4.57 | +$5.54 |
| Only sales below our price | +$4.50 | +$5.53 |
| Nothing in the first 10 minutes | +$4.41 | +$5.33 |
| A quarter of the contracts reach us | +$4.40 | +$5.35 |
| All three together | +$4.11 | +$5.06 |
| No waiting at all: buy now at the offer, fee paid | +$2.49 | +$4.07 |
| Buy now, 1c worse | +$1.91 | |

**The strongest proof is the buy-now row.** (No $150 or $300 limit in those two rows.) It needs no place in line. These rungs are simply priced too low. At the prices paid,
about 81 bets should have lost. 28 did. Buy-now is ahead in all three stretches since March, and +$3.69 in the last 60 nights.

- **Are sellers informed?** A little. Bids that filled whole lost 26 of 1,188. Bids that never filled lost 9 of 1,704.
- **Does the number leak?** No sign. AAA's new number was first seen at 08:11 UTC at the earliest. Trading stops at 04:59 or earlier
  (06:59 on some older diesel days).
- **Lists:** all results fit "number above rung". No rung listed twice. No night missing on the daily ladders.
- **One bet on the trend?** No. With yesterday's direction +$4.22, against it +$4.74. Two lost rungs in one night: 2 nights of 298.
- **Calm prices matter.** Gas moving much like the day before (within 1c): about +$5.70. Changing by 1c or more: about +$1.70. Still ahead.
- **Frozen page.** On 17 Dec AAA printed the day before's number again. That cost the diesel bet and, on the real books, the gas bet too: -$50.
  If it ever repeats, an average night's bets lose $32, a tenth of nights $71 or more.

## The contradiction: three looks win, looking every 5 minutes lost

Rebuilt on all four ladders from the recorder's full files, with the real line in front of us (nobody cancels). 37 nights from 10 Nov.

| Real books, 37 nights | Bets | Lost | Per $100 | Luck range |
|---|---|---|---|---|
| Three looks | 75 | 2 | +$3.33 | -$2.90 to +$6.70 |
| Three looks, only sales below us | 69 | 2 | +$2.99 | -$3.80 to +$6.70 |
| Three looks, average of 12 start minutes | | | +$3.76 | +$1.30 to +$5.30 |
| Every 5 minutes | 106 | 6 | +$0.61 | -$4.80 to +$5.20 |
| Buy now, real size at the offer | 104 | 2 | +$2.47 | -$1.80 to +$5.00 |

**Both are true.** Looking every 5 minutes makes nearly all the same bets (73) and adds 33 more. Those 33 lost $5.56 per $100 (4 lost).
They are rungs caught while sliding through 85c to 98c. Three looks mostly see rungs that sit still.
On all 300 nights every 5 minutes still made +$3.62, with 50 lost against 28. The extra bets are worth about nothing.
The -$3.00 was that, plus bad luck, on daily gas alone. My version of that test: -$0.94.
So the rule must stay at three looks. A faster bot makes it worse.

## Nights nobody had used

- 23 Dec evening: 3 bets, 3 won, +$3.70 (real books +$4.60). One night proves nothing.
- Monthly ladders on their last evening, waiting fee paid: 30 bets, 2 lost, -$0.12 per $100 (-$9.80 to +$7). No help, no harm.
- No other unused nights on these four ladders.

## Not known

- On the real books alone the luck range still touches zero. 37 nights are too few.
- How rivals answer our bid. In 22 of 45 cases somebody bid higher within the hour. A live paper card can't show that either.
- 8 or so nights are missing from the recorder. It was off, which has nothing to do with the result.
- Diesel numbers jump more: one night in ten lands 2.5c or more from the ladder's own guess. Only 5 months of diesel exist.

## Re-run

`gaps/killg.py`, `killg_attack.py`, `killg_books.py`, `killg_minute.py`, `killg_fair.py`, `killg_luck.py`, `killg_more.py`, `killg_fresh.py`.
The book tests need the ladder lines of the recorder's 01-04 UTC files in /tmp/killg/rec (see the top of `killg_books.py`).
