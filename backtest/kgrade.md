# My own grade of every Kalshi bid card (8 Dec 2026)

Jan (8 Dec): "Review all kc maker paper strategies and oil gas and metals if they are not in the top 10 and grade them
yourself outside of the dashboard. Some of them seem insanely good, I know its early but still. And they are not even
betting as often as an AWS bot would."

Numbers: every finished paper bet in `state/tracks.json` up to 8 Dec 18:30 UTC, $10 bids (kc_maker_pct: a tenth of its
pot). "A day" = total divided by days since the first bet. "Wins one loss eats" = average loss / average win: a $10 bid
that loses costs about $9.70, a win pays 5-40c. Real bot: its own log (release `live-data`, private repo).
Report only: nothing changed.

## The grades

Grades: **Strong** = weeks of bets, few losses, history agrees. **Promising** = ahead and history agrees, needs more
weeks. **Too early** = under a week or under ~300 bets: the number means almost nothing yet. **Weak** = little money or
big swings for the money.

### Not in the dashboard top 10

| Card | Days | Bets | Lost | Total | A day | Wins one loss eats | History said (a day at $10) | Grade |
|---|---|---|---|---|---|---|---|---|
| kc_take_natgas (gas, buy now) | 1.7 | 107 | 1 | +$31.92 | +$19.12 | 25 | +$2.88, "could be luck" | Too early. Best start of all, but expect closer to $3 a day |
| kc_maker_fxmetal_nosmall | 1.7 | 260 | 3 | +$19.32 | +$11.51 | 51 | about +$7 (gold, silver, FX) | Too early, looks good. Its parent below is the real evidence |
| kc_maker_oil_26 (oil, bar 2.6) | 0.6 | 26 | 0 | +$3.91 | +$6.57 | - | about +$2.50 | Too early |
| kc_maker_oil (oil, bar 2.3) | 1.7 | 81 | 3 | -$12.70 | -$7.57 | 46 | +$1.84 | Too early, behind. Can afford 1 loss in 46 bets, has 1 in 27 |
| kc_maker_temp (weather, fast feed) | 1.2 | 7 | 0 | +$1.94 | +$1.63 | - | +$4.58 | Too early. **Red flag: far fewer bets than history** (see below) |
| kc_maker_temp_slow | 1.2 | 2 | 0 | +$0.60 | +$0.50 | - | +$2.85 | Too early, same red flag |
| kc_maker_safe_usd_nobtc | 11 | 479 | 0 | +$18.86 | +$1.72 | - | - | Promising but small |
| kc_maker_safe_usd_new (NEAR, Zcash) | 11 | 230 | 0 | +$9.28 | +$0.85 | - | +$0.19 | Weak: safe, but tiny |
| kc_maker_pct ($250, bid = a tenth of pot) | 11 | 2,469 | 33 | +$16.52 | +$1.47 | 72 | - | Weak: worst day -$84, best two days +$109. Same rule as kc_maker with bigger bids, so bigger swings |
| kc_maker_early | stopped 12 Nov | 355 | 26 | -$70.36 | - | 18 | - | Dropped (stopped) |

### In the top 10 (for completeness)

| Card | Days | Bets | Lost | Total | A day | Wins one loss eats | Grade |
|---|---|---|---|---|---|---|---|
| kc_maker_safe_usd_10m | 13.5 | 778 | 0 | +$52.43 | +$3.88 | - | Strong (0 lost, every day ahead). Re-judge ~20 Dec |
| kc_maker_safe_usd (real bot's twin) | 26 | 1,931 | 2 | +$82.41 | +$3.16 | 187 | Strong (the real bot proves it) |
| kc_maker_safe | 29 | 3,274 | 18 | +$143.46 | +$4.96 | 100 | Promising |
| kc_maker_safe_kprice | 19 | 1,823 | 7 | +$56.57 | +$2.94 | 143 | Promising |
| kc_maker_fxmetal (metals + FX) | 9 | 1,019 | 11 | +$82.70 | +$9.38 | 52 | Promising, the best new family. Drop copper, platinum, palladium for real money (`backtest/smallmetals.md`) |
| kc_maker_fxmetal_nolast | 5 | 496 | 4 | +$61.31 | +$12.18 | 47 | Promising, never had a losing day yet |
| kc_maker | 29 | 6,557 | 77 | +$210.77 | +$7.28 | 66 | Weak-ish: worst day -$28, the 4-month history was "could be luck" |
| kc_maker_mid_fast | 5.3 | 2,127 | 33 | +$106.52 | +$20.20 | 48 | Too swingy: two days made +$99, 33 lost in 5 days |
| kc_maker_mid | 12 | 1,835 | 16 | +$24.54 | +$2.05 | 98 | Weak: worst day -$46 |

**Why the "insanely good" ones are not as good as they look.** A card that wins 50 times and then loses once is at
zero. Natgas wins about 39c and loses about $9.70, so one loss eats 25 wins. In 107 bets it lost once; at its history
rate it would lose about 1 in 30. Two more losses would take half its total. Two days is far too short to tell those
apart. Also, on these cards live paper has run 2 to 10 times kinder than history in the past (`backtest/kplain.md`).

## Do the cards bet less than an AWS bot would?

Two kinds of card:

- **The new ones already look as fast as the AWS bot.** Oil, gas, metals, FX, weather and `kc_maker_mid_fast` run in
  the `kfxfast.py` loop: a look every 15 seconds in the last 5.5 minutes of every window. The real AWS bot does about
  35 rounds per 10 minutes (one every ~17 s). The loop was up 98 of every 100 minutes from 3 to 8 Dec (one 3-hour hole
  on 7 Dec evening). So their counts are already roughly what an AWS bot would get; no boost to expect.
- **The older crypto cards look only every 5 minutes** (`kc_maker`, `_safe`, `_safe_usd`, `_10m`, `_kprice`, `_mid`,
  `_pct`, `_new`, `_nobtc`). They miss many windows. Three side-by-side checks of the same rule at both speeds:

| Same rule | Every 5 min | Every 15 s | More bets | Money per $100 |
|---|---|---|---|---|
| Real bot vs its paper twin `kc_maker_safe_usd`, 27 Nov-8 Dec | about 65 bets a day | about 160 a day (real bot) | 2.5x | the same: 43c vs 50c |
| `kc_maker_fxmetal` before / after it joined the loop | about 50 a day | about 205 a day | 4x | went up |
| `kc_maker_mid` vs `kc_maker_mid_fast`, 4-8 Dec | about 150 a day | about 385 a day | 2.5x | +$21 vs +$111 over the same 5 days, but 29 lost bets against 5 |

What that means for the grades:

- **Cards with the real bot's 2.3 cushion** (`_safe_usd`, `_10m`, `_nobtc`, `_new`): about 2.5 times the bets at
  the same money per bet, so roughly 2.5 times the dollars a day. `kc_maker_safe_usd` would go from about $3.20 to about
  $8 a day at $10 bids. The real bot already shows this. Grades stay the same; the dollars grow. Rough guess.
- **Cards with low or no cushion** (`kc_maker`, `_mid`, `_pct`): more bets, but faster looks also catch every losing
  window (`backtest/kfirst.md`). More bets and bigger swings, no better grade.

## Red flag: the weather cards bet far less than their history

History (`backtest/wxhour.md`): about 40 filled bets a day with the fast feed, about 31 with the slow number. Live in its
first 28 hours: `kc_maker_temp` placed 29 bids and 7 filled, `kc_maker_temp_slow` 18 bids and 2 filled. The history
counts fills kindly, but 1 bet in 6 is too big a gap to be only that. Worth a check before the 21 Dec compare (not done
here).

## What I'd do

Nothing yet. Next look dates as planned: `_10m` about 20 Dec, oil / oil 2.6 / natgas / nosmall / weather about 21 Dec.
If Jan ever adds real money beyond the crypto bot, the best evidence today is `kc_maker_fxmetal` without the three small
metals (gold, silver, FX), then `kc_maker_safe_usd_10m`.
