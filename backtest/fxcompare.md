# Which fx metals paper card is best? (10 Dec, Jan asked)

Jan: "Which fx metals paper is best if you assume they all continue the way they do so far.
Some has gone longer and are graded higher just because of that."

Cards: `kc_maker_fxmetal` (since 28 Nov, 15-s loop since 2 Dec), `kc_maker_fxmetal_nolast`
(since 3 Dec, no bids with 1.5 min or less left), `kc_maker_fxmetal_nosmall` (since 7 Dec, no
copper / platinum / palladium). All $10 bids. Source: `state/tracks.json` closed bets, grouped by
the day the bid was placed. The weekend crumbs (5-6 Dec) are folded into the totals, not counted as days.

## Fair test 1: the same 4 days, 7-10 Dec, all on the 15-s loop

| card | bets | lost | lost per 100 | cents per $100 | $ a day | rough 90% range a day |
|---|---|---|---|---|---|---|
| fxmetal | 711 | 6 | 0.84 | 1.09 | 18.71 | +/- 14.58 |
| nolast | 620 | 4 | 0.65 | 1.36 | 20.34 | +/- 13.14 |
| nosmall | 576 | 4 | 0.69 | 1.14 | 15.78 | +/- 8.95 |
| both cuts (rebuilt from fxmetal's bets) | 476 | 1 | 0.21 | 1.64 | 18.88 | +/- 5.21 |

## Fair test 2: all 7 fast trading days, 2-10 Dec, rebuilt from fxmetal's own bets

Each card's rule applied to fxmetal's 15-s bets (checked on 7-10 Dec: the rebuilt cuts land within a
few bets and a few dollars of the real cards).

| version | bets | lost | lost per 100 | cents per $100 | $ a day | rough 90% range a day |
|---|---|---|---|---|---|---|
| fxmetal (all) | 1,270 | 13 | 1.02 | 0.95 | 16.64 | +/- 8.11 |
| like nolast | 1,058 | 8 | 0.76 | 1.27 | 18.43 | +/- 7.07 |
| like nosmall | 1,030 | 6 | 0.58 | 1.30 | 18.48 | +/- 4.52 |
| both cuts | 854 | 3 | 0.35 | 1.58 | 18.67 | +/- 2.98 |
| small metals alone | 240 | 7 | 2.92 | -0.57 | -1.84 | |
| last 1.5 min alone | 212 | 5 | 2.36 | -0.62 | -1.79 | |

Slow loop (fxmetal 29 Nov-1 Dec, every 5 min): 117 bets in 5 days, 0.29 cents per $100, $0.67 a day.
That is why fxmetal's "since start" average on the dashboard is pulled down, and why the same-days
table above is the fair one.

## Reading

- Dollars a day: all three are within about $2-4 of each other, and a day swings by $10-15, so
  the dollar ranking is NOT settled on 4-7 days.
- Lost bets per 100: this part is solid. Small metals lose about 3 in 100, last-minute bids about
  2.4 in 100, everything else about 0.35 in 100. Each lost bet costs about $9.75, a win pays about
  19c, so a bet that loses more than 2 in 100 is a money loser. History says the same (fxloss.md:
  last-minute bids -$94 in 58 days; smallmetals.md: the three small metals together $0 in 65 days).
- Ranking if each keeps going as so far: 1. nolast (by a nose), 2. nosmall (steadiest of the three
  real cards), 3. fxmetal. Best of all would be both cuts together: same dollars a day, a third
  of the lost bets, the smallest swings. No card has both cuts; that is Jan's call.
- Found by looking (two cuts chosen after seeing losses), so "both cuts" is promising, not proven.

## Jan's answer (11 Dec)

"Do a new card with that rule." Paper card `kc_maker_fxmetal_core` (7 coins, no bids with 1.5 min or
less left, $10, fast loop only) from 11 Dec. The other three cards are untouched. First compare about 21 Dec.
