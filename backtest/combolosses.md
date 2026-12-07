# Combo house: every loss looked at for patterns (3 Dec 2026)

Jan, 2 Dec: "Review all combo house losses and thoroughly look for any pattern or strategy that would mitigate as
many as possible." Research only. Nothing on the listener or its locked pass rule (PROTOCOL 5c) was changed.

Run: `python3 store.py pull bt_cache/cmbq` then `python3 combolosses.py report` (10 seconds). Full tables:
`backtest/combolosses_tables.txt`. Rules written down before the check days were opened:
`backtest/combolosses_prereg.md`.

All numbers are "per $100 of our own money at risk", after everything (a combo house pays no fee). Dollars are at
$1 a parlay. The paper house puts up money on every parlay it would have won from the pros (rule `main`: 2-4 legs,
no same game, the legs' prices multiplied + 5%).

## Short answer

1. **The scoreboard is too rosy.** A parlay is booked as a house win the moment one leg loses, but as a loss only
   when its last game ends. So the parlays still "waiting" are mostly future losses. Counted fairly (only parlays
   whose last game started 12+ hours ago): **+$0.39 per $100 on 14,378 parlays**, not the +$1.04 on the card. The
   last week (25 Nov-1 Dec) is **-$1.24 per $100**: the house lost money.
2. **Half of all losses are 2-leg parlays, and 2-leg parlays lose money.** 1,435 of the 2,812 losses. Result:
   -$3.84 per $100 on 5,404 bets (lost in the search days AND in the check days). 3 and 4 legs: +$2.93 on 8,974.
3. **The worst leak is "stale" sales in live games.** In about 6 of every 100 sales, a leg moved against us by 5%+
   between our price and the buyer's yes (a goal, a break of serve). Those 377 sales lost $105. All the other 5,454
   sales of that week made $58. Buyers get 10 seconds to say yes, and they say yes when the price has gone stale.
4. **Selling the same 2-leg parlay again and again is poison.** The second time on: -$16.48 per $100 on 918 bets.
   Somebody keeps hitting a price that is wrong.
5. **No filter makes it a proven winner.** The best ones turn the last week from a loss into a small gain
   (+$0.58 to +$1.90 per $100), all "Ahead, but could be luck".

## Where the 2,812 losses sit

| Cut | Bets | Lost | Per $100 | What it means |
|---|---|---|---|---|
| 2 legs | 5,404 | 1,435 | **-$3.84** | loses, both periods |
| 3 legs | 4,838 | 858 | +$2.82 | fine, but about $0 in the last week |
| 4 legs | 4,136 | 519 | +$3.06 | fine in both periods |
| 2 legs, first time we sell that combo | 4,486 | 1,110 | -$1.25 | small loss |
| 2 legs, sold before | 918 | 325 | **-$16.48** | big loss |
| 2 legs, most likely leg at 70c or more | 1,690 | 888 | **-$13.19** | "two favourites" doubles: -$13.05 in the search days, -$13.45 in the check days |

**Why 2 legs?** The pros price 2-leg parlays tightly (about 2% above the legs; 3% to 5% for 3-4 legs). So when a
pro asks 5%+ more than the legs for a 2-leg parlay, he knows something our price doesn't (a leg just moved). We only
"win" those sales. Proof: the 2-leg parlays we won hit 28.0 times in 100 while their legs said 24.9. The ones the
pros kept hit 40.2 against 42.1. For 3 and 4 legs it is the other way round (17.0 real against 19.2).

**Stale sales (only measured since 25 Nov, when the listener began reading the legs again at the sale):**

| Legs moved between our price and the sale | Sales | Per $100 | Dollars |
|---|---|---|---|
| in our favour or not at all | 5,232 | +$1.23 | +$64 |
| against us, under 5% | 222 | -$2.62 | -$6 |
| against us, 5% or more | 377 | **-$27.75** | **-$105** |

372 of those 377 had a game already playing. This is the "last look" problem: big makers get one second to say no,
a new house doesn't. **But any quoter may cancel a quote before the buyer accepts** (Polymarket docs, "Market
Makers", cancel a quote). So a real house could watch its legs during the buyer's 10 seconds and pull the quote
when one jumps. That needs a live price feed and fast code; the table shows the most it could save, not what it
would save.

## What did NOT explain the losses

Sport (e-sports and tennis were a bit worse in both periods, about -$3, but not clearly), hour of the day (the bad
hours change from week to week), the buyer's ticket size, how far under the pro we were, before kick-off or in play
(before kick-off was worse in both periods: -$1.22 and -$2.21), same game under two names (27 cases), and too many
parlays on one game (a cap made things worse, not better). Bad days (17 Nov -$28, 29 Nov -$36) are busy days with
many small losses, not one game.

## The filters, on days they had never seen

Found on 11-22 Nov, written down, then scored once on 25 Nov-1 Dec (5,882 fair-counted bets).

| Rule | Search days | Check days | Losses avoided / wins given up (check days) | Verdict |
|---|---|---|---|---|
| `main` as it runs | +$1.51 | **-$1.24** | | losing week |
| P1: no 2-leg parlays | +$4.53 | +$0.58 | saves $553, gives up $459 | Ahead, but could be luck |
| P2: each exact combo only once | +$2.50 | -$0.42 | saves $148, gives up $98 | Behind, but could be bad luck |
| P3: P2 + no 2-leg with a 70c+ leg | +$3.26 | +$0.53 | saves $397, gives up $299 | Ahead, but could be luck |
| P4: 3 to 6 legs | +$3.70 | +$1.38 | (adds 5-6 legs) | Ahead, but could be luck |
| P5: 3 legs at +3%, 4 legs at +5% | +$6.62 | +$1.90 | (cheaper on 3 legs, wins more sales) | Ahead, but could be luck |

Every filter beat plain `main` on the check days, and all but P2 ended above $0. That is a real sign: dropping
2-leg parlays helps. But the gain shrank a lot (from about +$4 to about +$1), and the luck range of each still
reaches below $0. With the stale sales also taken out (a perfect quote-pulling bot), P1 would have made +$2.91 and
P4 +$2.77 per $100 in the check week. That is the hopeful end, not a promise.

## Ceiling for the best filter (rough guess)

For "3 to 6 legs" at $1 a parlay, about 1,200 sales on a full day:
- Most in an average day: about $15 if the check-week number holds (+$1.38 per $100), about $30 with perfect quote
  pulling. Could also be $0.
- Money needed: about $500-1,000 at $1 a parlay (same as before, `backtest/combo_money.md`).
- Where it stops growing: unknown; the pros may undercut once someone takes their sales.
- A bad day: about -$13 at $1 a parlay (plain `main`: -$36).

## What I would do (Jan decides, nothing changed)

1. Fix the scoreboard so it counts parlays fairly (only ones whose last game is over). It reads about $0.65 per
   $100 too high today. This is a counting fix, not a rule change; the locked 5c test was already read on 17 Nov.
2. Add paper side-scorecards for "3-6 legs" and "3-6 legs, stale sales taken out" from today on, like the
   pre-kick-off card. Fresh days are the only real test, and the listener already logs everything needed.
3. Do not put real money into the combo house as it runs. As it runs it lost money last week.

## Done after Jan's answer (3 Dec, "Both: fair count + new paper card", "I want best possible data")

- **Fair counting on the scoreboard** (`combos.ripe`, `state/quoter.json` "fair_count"): every combo card counts a
  parlay 12 hours after its last game started, won or lost. The main card drops to about +$0.40 per $100.
- **New paper card "Combo house, 3 to 6 games only"** (`combo_legs36`, `quoter.json` "legs36"): same price, no 2-leg
  parlays, only parlays sold from 3 Dec 00:00 UTC. It also keeps a "without stale sales" number.
- **Price paths in the listener** (`quoter.py` `watch`): each sold parlay is written with its legs' prices from our
  quote to the sale, so `python3 combolosses.py pull` can say how many stale sales a quote-pull would have caught
  in time. Needs one restart of the box (`sudo systemctl restart quoter`). Pricing is unchanged.

## Traps for the next dig

- "Settled so far" is biased towards house wins (see 1). Use `combolosses.load()`, which leaves young sales out.
- `after` lines only exist from 25 Nov, so the stale-sale numbers come from the check days alone (found by looking).
- Gamma takes 20 `clob_token_ids` in one call (repeat the parameter); 27,677 legs took 150 seconds.
- The 11-16 Nov logs only hold parlays sold 00:00-02:20 UTC; 22-25 Nov, 27-28 Nov and 1-2 Dec have gaps.

## Pull test on the price paths (7 Dec, Jan: "why aren't we testing this?")

The listener writes every sold parlay's leg prices from our quote to the sale since 3 Dec (`quoter.py` `watch`,
legs read about every 3.3 s, 1 in 10 gaps over 5 s; the sale comes a median 10.7 s after we see the request).
`python3 combolosses.py pull` (2-4 legs) plus the same cut for 2 legs and 3-6 legs, 3-6 Dec, fair count:

| Parlays | All sales | Pull at our price -2%, 0.5 s before the sale | Pull at our price, 1.5 s before | Pull at +5%, 3 s before |
|---|---|---|---|---|
| 2 legs | 1,347, **-$1.65** per $100 | +$2.12 (279 pulled) | +$1.37 (202 pulled) | +$1.11 (125 pulled) |
| 3-6 legs (`combo_legs36`) | 3,227, **+$1.69** | +$1.86 (423 pulled) | +$1.80 (247 pulled) | +$1.50 (128 pulled) |
| 2-4 legs (`main`) | 3,239, **+$0.55** | +$2.27 (609 pulled) | +$1.86 (404 pulled) | +$1.55 (236 pulled) |

The pulled 2-leg sales lost $16-29 per $100; the pulled 3-6 leg sales were about even. So pulling fixes most of the
2-leg leak and adds little to `combo_legs36` (that is why its card shows nearly the same number "without stale
sales"). `main` with pulling: first half +$0.51, second half +$3.25 per $100, both ahead.

Weak spots: 4 days, found by looking. We don't know the exact second the buyer said yes (hence the 0.5-3 s
gaps). Legs read every ~3 s here; a real house would want the price feed by the second, which would pull more
sales sooner. Polymarket's docs allow cancelling a quote before it is accepted, but nobody here has tried it live.
**Live score added (7 Dec, Jan: "Go"):** `combos.qstate` now writes `quoter.json` "pulled" (the main card's finished
sales since 3 Dec, as they ran and without the ones pulled in time, `combos.pulled_in_time`, 1.5 s gap), shown as
the dashboard card "Combo house, pulling stale prices" (`combo_pulled`). First reading (3-7 Dec logs): 3,080 sales,
+$1.16 per $100 as run, +$2.39 with 376 pulled. A score only; nothing is pulled for real.

Ceiling (rough guess): `main` with pulling about $15 a day at $1 a parlay (about 800 sales a day), money needed
about $300-1,000, a bad day about -$15.

## Losers of the 3-6 games card (7 Dec evening, Jan: "find any patterns of the losers in legs36")

3,812 finished `combo_legs36` parlays, 3-7 Dec, fair count (`combolosses.load()`), 431 lost, +$2.33 per $100
(+$89 at $1 a parlay). Cut 12 ways; nothing clearly bad, most pockets inside their luck range:

| Cut | Sales | Per $100 |
|---|---|---|
| 3 games / 4 / 5 / 6 | 1,184 / 1,042 / 814 / 772 | +$4.34 / +$0.75 / +$2.05 / +$1.69 |
| our price under 5c / 5-10c / 10-20c / 20-30c / 30-50c / 50c+ | 1,441 / 776 / 820 / 349 / 294 / 132 | +$0.34 / +$1.82 / +$0.80 / +$5.47 / +$1.73 / +$29.63 |
| we were 20%+ under the pro | 525 | **-$2.12** (+-0.99) |
| mixed sports in one parlay | 652 | -$2.29 (+-3.83) |
| sold 6-12 UTC | 667 | -$2.06 (+-2.48) |
| a game moved 5%+ against us before the sale | 153 | -$1.92 (-$3 at $1) |
| all games before kick-off / 3+ playing | 1,056 / 1,521 | +$3.41 / +$0.35 |

Typical losing parlay was priced 24c, typical winner 7c: the house loses the likelier ones, as expected. Not the
cause: ticket size, games already playing, the same combo sold again, single sports. 3 Dec (-$31 at $1) was many
small losses. No filter added. The "20%+ under the pro" cut is written down for one re-check on 21 Dec
(`combolosses_prereg.md`); everything else here counts as found by looking.

**Real money, rough guess (Jan asked the same evening):** about 900 sales a day, about 750 open at once, so about
$750 tied up to take every sale at $1 a parlay; $300 takes about half, roughly $5-12 a day; bad day about -$30;
a bad week could take $100 of $300. Needs Polymarket keys on Jan's box, code that SENDS signed quotes within 0.4 s
(not built; the box only listens), money in the wallet and a Sweden legal check. Every accepted quote binds us (no
last look for small quoters). Paper until about 21 Dec, then maybe $300 at $1 a parlay.
