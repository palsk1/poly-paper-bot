# Player bets, halves, team totals: sell the "over" by waiting (24 Dec 2026, idea 5)

**Answer: FAIL. No card.** It worked on NFL player bets until 24 November and lost on the sealed four weeks after.
The reason shows in the prices: the wide gap it lived on has closed.

## The ceiling first (rough guess)

- **Most in an average day:** about $0 now. (Over the whole test: +$2.61 a day on a $300 pot. On the sealed weeks: -$5.84.)
- **Money needed:** $300. NFL bets come in lumps, mostly on Sunday, so the pot is full on Sunday and idle the rest of the week.
- **Bet size where it stops growing:** about $25. With $10 offers we really buy $6.64, with $50 offers $18.56, with $200 only $35.
- **Bad day:** -$89 on the $300 pot. One game day in ten was worse than -$44. Bets on one game win and lose together.

## The rule (written and pushed before the sealed dates were scored: `props_rule.md`)

Kalshi NFL receiving yards, rushing yards and catches. Waiting orders are free there. Every hour from 24 to 3 hours before
kickoff: if the gap is 3c to 10c and our price is 25c to under 90c, offer to sell Yes 1c under the best offer, $10, for one
hour. Hold to the result. Rule B is the same with gaps of 2c to 10c. Only real trades at our price or higher count.

| dollars per $100 bet | bets | games | rule A | luck range | bets | rule B | luck range |
|---|---|---|---|---|---|---|---|
| picking dates (Oct 2025 to 24 Nov 2026) | 2,073 | 327 | +$9.95 | +4.40 to +15.49 | 3,051 | +$9.33 | +4.56 to +14.09 |
| **sealed dates (25 Nov to 22 Dec 2026)** | 514 | 60 | **-$5.39** | -15.67 to +4.90 | 1,308 | **-$0.14** | -8.96 to +8.67 |
| all dates | 2,587 | 387 | +$7.06 | +2.14 to +11.99 | 4,359 | +$6.59 | +2.37 to +10.82 |
| all, 1c worse a share | | | +$4.73 | -0.08 to +9.54 | | +$4.29 | +0.16 to +8.42 |
| all, without the best 5 games | | | +$3.99 | -0.42 to +8.41 | | +$3.44 | -0.22 to +7.11 |
| all, first half / second half | | | +$8.60 / +$5.00 | | | +$9.60 / +$4.80 | |

Sealed, 1c worse: A -$7.42, B -$2.29. Sealed, without the best 5 games: A -$15.10, B -$9.68.
The exam says "Promising, needs more bets" for A on all dates and "Behind, but could be bad luck" on the sealed ones.

**Pass marks:** (a) ahead on the sealed dates: **no**. (b) both halves: yes. (c) low end above $0: yes. (d) 1c worse: yes.
(e) without best 5: yes. (f) $1 a day: yes over all dates, no on the sealed ones. One "no" is a fail.

## Why it stopped: the gap closed

| 3 hours before kickoff | average gap | markets with a 3c+ gap | middle price | Yes came in | our price minus the middle an hour later |
|---|---|---|---|---|---|
| Oct to Dec 2025 | 5.3c to 5.8c | 85 to 92 in 100 | 51 to 52c | 46 to 50 in 100 | +1.9c to +2.5c |
| Sep 2026 | 1.7c | 17 in 100 | 53c | 53 in 100 | +0.8c |
| Oct to Nov 2026 | 1.3c to 1.4c | 7 in 100 | 54c | 50 to 52 in 100 | +0.5c |
| Dec 2026 | 1.3c | 5 in 100 | 53c | 57 in 100 | +0.3c |

Last season a patient seller earned about 2c a share. Now it is a third of a cent. What was left is a plain bet that
"overs" miss. That won in October and November and lost in December (Yes came in 57 times in 100). Four weeks are too few to
say overs are no longer too dear. They are enough to say this rule did not pass.
Same story as the waiting side on "what will X say" bets (`backtest/kmentions.md`): it paid while few quoted, then faded.

## Everything else looked at (picking dates only)

- **Other sports, same waiting offer, 24 to 3 hours before:** NBA and women's basketball together -$0.62 per $100 (1,935 bets),
  hockey -$4.91 (259). In all sports together +$3.06, all of it from the NFL.
- **Where to stand:** 1c under the best offer +$1.67, joining the best offer -$0.92, middle of the gap -$0.09, 1c above the buyers
  -$2.29 (all sports, to the start). The mirror (wait to buy Yes) lost $2 to $7.
- **After the start, first hour:** -$16.48 per $100. The price ran 6c against us within the hour. Never leave these offers in.
- **Being bought on news:** we were not hurt by it before the game. Sold offers did a bit worse than if every offer had been
  bought (+$13 against +$17 in the first sample), and the price did not run against us in the next hour.
- **Fair price from the main lines** (125 NBA games, 25 college football games; oldest two thirds): main total and spread
  place team totals and halves within 2c of Kalshi's own middle price in football, 2c to 7c in basketball, and guess no better. Waiting
  2c+ inside that price: NBA +$0.89 (sell Yes, 388 bets) and +$7.25 (buy Yes, 229 bets), luck ranges from -$14 to +$26. Buying now where it
  disagrees by 2c+: NBA -$2.91, college -$8.93. No lead, so no rule and their sealed games were never opened.
- **Free money between linked bets:** 0 cases in 415,000 hourly looks at neighbouring rungs (Yes on the easier line + No on the harder
  line for under $1), all dates.
- **"Protected" player bets:** if the player leaves and does not play after half time, the bet is paid out at the price before the
  game, unless he already made it. So Protected Yes can never be worth less than plain Yes. In 59,866 looks (25 NBA games) you could
  never buy Protected Yes + plain No for under $1 with fees. Their middle price is even 0.8c lower, but the gap eats it.
- **Backward look:** within the rule, winners sat on the lower lines, prices of 60c+, and 8 to 16 hours before kickoff. On the sealed weeks only 8 to 16
  hours (+$14.00 on 192 bets) and 60c+ (+$6.00 on 177) stayed ahead. Found by looking, small, one season. Not a lead to trade.

About 130 versions tried in all (picking 95, linked prices 30, backward look 6 cuts).

## What is not certain

- A first helper worked on this and lost its notes. It had downloaded part of the sealed weeks. Its commit says "first look on old dates only" and none
  of its scripts score them, but we can't prove it.
- Random markets, not all: about 7,300 of the picking dates and 7,200 of the 17,278 sealed ones. The pot numbers are based on those.
- Players who never played are paid at a "fair price" and are left out (about 7 in 100 listings are not a plain Yes or No).
- Prices are read once an hour. A rival who steps in front of our offer is not in the test, so real life would be a bit worse.
- Halves and team totals for the NFL and college basketball were not tested, and no baseball or women's basketball exists on the sealed dates.

## Run it again

    STORE_TAG=gap-store python3 store.py pull bt_cache/gap_props ; python3 store.py pull bt_cache/pp
    python3 gaps/props_wait.py pick      # first look, old dates
    python3 gaps/props_wait.py sealed    # the main table
    python3 gaps/props_wait.py after     # the gap by month, the $300 pot, bet sizes
    python3 gaps/props_locks.py          # linked bets at the real sell price
    probe gap_props_big_new_2500_20261125_20261225_KXNFLRECYDS_KXNFLRSHYDS_KXNFLREC   # the fetch

**Trap:** a big sample does not mean much evidence. 7,200 sealed markets are only 61 NFL games, and one Sunday moves everything.
