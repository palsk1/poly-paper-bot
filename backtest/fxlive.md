# The live fx bot's losses, by the second (14 Dec 2026)

Jan: "Check the losses and see if something is up. Don't just tell me it flipped."
Tools: `fxlive.py` (one window by the second, probe `nfx_fxlive_<ticker>:<side>:<unix>`), `fxvol.py` (history test).

## The real bot so far (11 Dec 16:11 UTC to 14 Dec 14:00 UTC)

- 133 real bids, 93 bought (always all 5 shares), 40 never filled (all would have won).
- 90 won (+$7.63), 3 lost (-$14.60). About -$7 in total.
- It followed its rule every time: only the 5 currency pairs, gold and silver; 1.5 to 5.5 minutes left; cushion 2.3+;
  price 95.4c+. No refused bid mattered (6 "post only cross" refusals = the price moved while sending).
- The paper card with the same rule (`kc_maker_fxmetal_core`, $10 bids) lost the same 3 windows plus one more
  (silver, 14 Dec 05:30 UTC, which the real bot never bid). So the real bot is not doing worse than paper.

## The 3 real losses

| Window (Stockholm) | Bid | Cushion at the bid | Filled | What happened |
|---|---|---|---|---|
| EUR/USD up, Fri 11 Dec 17:15-17:30 | Yes 98c, 5.4 min left | 2.73 (bot logged 2.66) | 5 in ~13 s | The dollar jumped against every pair at once (EUR -7.8, GBP -6.7, JPY +6.7 usual 1-minute moves). Crossed 77 s before the end, settled 1.7 pips under. |
| USD/CAD down, Mon 14 Dec 01:45-02:00 | No 96c, 2.35 min left | 2.55 | 5 in ~26 s | The dollar rose against everything in the last minute (all pairs and gold the same way). Crossed 18 s before the end, settled 0.4 pips over. |
| AUD/USD up, Mon 14 Dec 14:45-15:00 | Yes 98c, 5.3 min left | 3.25 | 5 in ~24 s | AUD fell 8.6 usual moves alone, EUR 4.6. Crossed 27 s before the end, settled 0.5 pips under. |

Checked in each: Kalshi's number was 0-2 s old at the bid (no stale feed), the fill was real (sellers in the trade
list at our price), the result matches Kalshi's settle value. No bug.

## One thing all 4 losses (3 real + the paper silver) share

The last hour was quieter than the 3 hours before it (0.61-0.74 times as jumpy). The cushion is measured on the last
hour only, so it came out big. Measured on the 3 hours before, it would have been under 2.3 every time
(2.02, 1.55, 2.29, 1.61).

## Does that hold on history? (`fxvol.py`, 1 Oct-27 Nov, 5,101 replayed bids, 48 lost, +$362 at $10)

| Last hour vs 3 h before | Bets | Lost | 1 lost in | P&L |
|---|---|---|---|---|
| under 0.6x | 607 | 12 | 51 | -$10.57 |
| 0.6-0.75x | 878 | 11 | 80 | +$45.75 |
| 0.75-1x | 1,533 | 13 | 118 | +$128.49 |
| 1-1.5x | 1,422 | 6 | 237 | +$164.68 |
| over 1.5x | 661 | 6 | 110 | +$33.63 |

Yes: a quiet hour loses 2-4 times as often. But skipping those bids gives up more wins than it saves:

| Skip rule | Oct half | Nov half | All |
|---|---|---|---|
| A: cushion on the 3 earlier hours under 2.3 | -$122 | +$10 | -$112 |
| B: last hour under 0.75x as jumpy | -$72 | +$37 | -$35 |
| A on currencies only | -$59 | +$8 | -$51 |

So no rule change. Only "under 0.6x" was itself a loser (-$10.57 on 607 bets), found by looking.

## Is 3 lost out of 93 out of line?

- History says about 1 loss in 106 bids. 93 bids would usually bring about 1 loss; 3 or more happens about 1 time in 17.
- The paper card: 4 lost of 147 since 11 Dec, about 1 time in 18. Same bad patch, same windows.
- The "3 lost of 854" number from 2-10 Dec (`fxcompare.md`) was the stretch the two cuts were picked on, so it was too rosy.
  1 in 106 is the honest number.
- Money: at 98c a win pays 10c and a loss costs $4.90, so it takes about 49 wins to pay one loss. At 1 in 106 the bot
  makes about 3c a bid; at 1 in 31 (so far) it loses.

Verdict: unlucky, not broken. Look again after about 300 real bids (about 1 week of weekdays).
