# Late in the day, bet on what the thermometer (or the dry sky) has all but settled

24 Dec 2026. Research only. Scripts `gaps/temp*.py`. Rules written before the sealed days were fetched:
`temp_rule.md` (temperature), `temp_rain_rule.md` (rain).

**Short answer.** Daily temperature: FAIL. Great on the picking days, a small loss on the sealed days.
Daily rain on Kalshi, waiting on No: passes every mark as written, but only just. The sealed days made about a fifth of
what the picking days made, and alone they could be luck. Worth a paper card, not money.

## The four numbers (rain, waiting on No; rough guesses)

| | All days | Sealed days only (believe this one) |
|---|---|---|
| Average day, $10 a market | $2.60 | $0.96 |
| Average day, $25 a market, $300 in the account | $6.50 | $2.77 |
| Money needed at $10 a market | about $260 at the busiest moment | same |
| Bet size where it stops growing | not reached at $100 a market in the test, but our own bid would change the market long before that | same |
| Bad day at $10 a market | 1 day in 20 worse than -$9; worst -$23 | 1 in 20 worse than -$10; worst -$23 |

## Rain: the rule

Kalshi KXRAIN, "more than 0 inches of rain today", 22 cities until September, 44 different ones since. Every hour from 05:00 to 23:00 local
standard time: if the best bid for No is 85c to 98.5c and the offer is 2c or more above it, bid 1c more than the best bid, for an hour.
Pull it a minute after the offer has dropped 3c. $10 at most a market. Only No. Hold. Waiting is free here. No weather reading is used.

| Per $100 bet | Bets | Lost | Result | Luck range (by city and day) | By whole day | 1c worse | Without best 5 | A day at $10 |
|---|---|---|---|---|---|---|---|---|
| Picking, 57 days | 562 | 11 | +$5.89 | +$4.66 to +$6.96 | low end +$4.67 | +$4.76 | +$5.80 | $5.44 |
| **Sealed, 99 days** | 786 | 41 | **+$1.27** | -$0.03 to +$2.57 | low end -$0.03 | +$0.20 | +$1.17 | $0.96 |
| All, 156 days | 1,348 | 52 | +$3.17 | +$2.20 to +$4.09 | low end +$2.06 | +$2.07 | +$3.12 | $2.60 |

Both halves of all days are ahead (+$4.72, +$1.02). September to December: +$1.03, +$0.60, +$1.92, +$1.60, no month behind.
Shared exam: "Looks real" (all days, picking days included, so it flatters). Buying No at once instead: +$3.32 picking, +$0.02 sealed. Dead.
Betting Yes late in the day lost $7 to $10 per $100 on the picking days: people pay up when clouds show.

## Temperature: the rule and why it failed

Kalshi's 48 daily high and low series. The side that is winning now, and would still win if the day went 1 degree further. Bid 85c or more,
offer 4c or more above it, afternoon for highs, early morning and evening for lows. Bid 1c more, one hour, $10.

| Per $100 bet | Bets | Lost | Result | Luck range | 1c worse | Without best 5 | A day at $10 |
|---|---|---|---|---|---|---|---|
| Picking, 174 days | 4,105 | 180 | +$3.51 | +$2.83 to +$4.18 | +$2.39 | +$3.45 | $6.67 |
| **Sealed, 50 days** (every second day) | 1,221 | 94 | **-$0.58** | -$2.26 to +$1.14 | -$1.65 | -$0.82 | -$1.13 |
| All, 224 days | 5,326 | 274 | +$2.58 | +$1.98 to +$3.25 | +$1.47 | +$2.53 | $4.93 |

- Every month from January to June was well ahead. It faded from July: about +$1 in July, August and September. October flat, November -$3.22, December -$1.48.
- Not a data fault. Our final reading gave a different answer from Kalshi in about 1 bucket in 100, before and after. 83 of the 94 lost
  sealed bets were real weather: the temperature moved further than usual.
- Kalshi changed the source to The Weather Company in mid August. From then on the rule is at +$0.58, could be luck.

**The other questions.** A side that is already settled is almost never on sale under 98.5c (565 of 156,370 hourly looks on Kalshi, 2 or 3 bets on Polymarket).
No on an impossible bucket is not a free lunch: those few Kalshi bets lost about $1 per $100 waiting and $7 buying, because the station's report and
the official number differ now and then. Buying the likely side at the offer on Kalshi lost about 30c per $100.

**Polymarket temperature** (18 sample days, April to September, all cities, real trades). Waiting on the winning side with 1 degree to spare:
-$0.73 per $100 on 1,580 bets. With a 4c gap +$1.62 on 354, could be luck, second half behind. Buying at once -$1.40. US and foreign cities alike. No lead.
Old order books don't exist, so the best bid was guessed from the last sale, and only sales below our price counted. That is a strict test.

## Versions tried

75 for Kalshi temperature, 28 for rain, about 20 for Polymarket.

## Traps

- Polymarket labels: the bot's `wx_bucket` gives edges in Celsius with half degrees, also for US cities. Without turning them back, "settled" sides seemed to lose.
- The tape list holds only markets with a side at 85c to 98.5c at an hourly look. Bids under 85c look far too good there (+$4 to +$7), because we only see the ones that later rose.
- The 5-minute station feed (Iowa) has no temperatures for these airports, only "M".
- KXRAIN closes at local standard midnight whether it rained or not, so counting back from the close is safe there.
- One storm covers many cities. Look at the whole-day luck range too.
- The shared `gap-store` release is full (950 files): new files are dropped with only a warning. The sealed rain file is in the release `gap-temp-store`.

## Not checked

Rain with a radar or station reading as a cushion. Kalshi's order line at our price (we bid 1c above it, so nobody should be ahead, but a rival bot can outbid us).
Snow. New York's older rain series (KXRAINNYC, ended in July) with real fills. Whether the rain edge keeps shrinking.

## Run again

`STORE_TAG=gap-store python3 store.py pull bt_cache/gap_temp`, the same with `STORE_TAG=gap-temp-store`, `python3 store.py pull wx_cache`, then
`python3 gaps/temp_rain_final.py` and `python3 gaps/temp_final.py`. Polymarket: `python3 gaps/temp_poly.py`.
