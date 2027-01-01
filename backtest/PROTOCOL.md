# Test before results: how a backtest lead becomes "worth real money"

Written 2026-11-09, before any holdout data was looked at. Change it only with Jan's OK, and never after seeing
the result it would change.

## 1. Every engine change passes the sanity checks first

`python3 btcheck.py selftest` (offline, ~15 s) and the `btcheck` probe on real data (`backtest/checks.md`):

- **Fair-coin world.** On fake markets where every price is exactly right, every strategy must lose its costs and
  no more. A planted bug (stop-loss booked at the stop price after a gap) must be caught.
- **Second simulator.** A separate, small simulator re-walks every trade from the raw price history. Entry, exit and
  profit must match the engine to a tenth of a cent.
- **Random entries** on the same real data, held to the end, should lose about the costs.

If one fails, no backtest number counts until it's fixed.

## 2. The decision number is the pessimistic one

- Fill = history price **+2c** (one tick worse than the old +1c main case) plus the taker fee.
- Entry **1 hour after** the signal. The "next recorded price" column is shown as a stress test.
- A take-profit seen above its target is booked **at the target** (history is 12-hourly; the live bot would have
  sold near the target, not at the higher price seen later).
- Thin markets (tiny volume, mention markets) are also shown at +5c.

## 3. A lead has to beat random entries with the same exits

Same hour, same days-to-end window, same price band, same take-profit and stop rules, same costs. If the
strategy doesn't beat those twins, the "edge" is in the band or the exits, not the signal.

## 4. Order of tests (never skip, never go back)

1. **Sweep** the parameters on the whole in-sample period (ends before 2026-11-10). Allowed: looking.
2. **Walk-forward on two halves** (split at the middle trade): pick the best setting on one half, score it on the other, and
   the other way round. Something that wins one half and loses the other is a regime bet, not an edge.
3. **Holdout, once.** Markets ending **2026-11-10 or later** are kept out of every check (btcheck drops them). From
   **2026-12-21** the `btholdout` probe scores the pre-registered tests below, once (it refreshes the
   cache first). Its log is committed as `backtest/holdout.md`; once that file exists, `btholdout` refuses to run again. No rule changes between now and then for these tests, and don't rerun `calib.py` or `backtest.py` slices about
   mention markets or panic fades on data past 2026-11-10 before then (those tools don't hold the holdout back).
   **Used 2026-12-22 02:18 UTC** (`holdout21.py score`, all seven rules once): result and notes in `backtest/holdout.md`.

## 5. Pre-registered holdout tests (fixed now)

| Test | Rule | Pass bar |
|---|---|---|
| `mention_no` | NO at 25-90c, first time a "will X say Y" market is within 7 days of its end, one bet per event, +2c + fee, held | ahead, and band low end above -$5 per $100 |
| `panic_fade_10c` | engine, 2c + 1 hour later, take-profit at the target | ahead, and band low end above -$5 per $100 |
| `soccer_draw` (added 2026-11-10, `census.py`) | YES on a soccer full-time draw priced 15-50c 24h before kickoff, filled at the first real buy of it before kickoff +1c + fee, held. Not in `btholdout` yet: score with the census sports fetch on games from 2026-11-10 on | ahead, and band low end above -$5 per $100 |
| `boring_no` (added 2026-11-10, Jan's OK, `winners.py`) | Topic "other" (`calib.topic`), the first time No's last traded price is at 90-97c with more than 30 days to the end date: wait 5 minutes, take the next real $100+ buy of No within 6 hours, +1c + fee, $25 a bet, one bet per market, no bet if that buy is more than 2c outside the band. Exactly `winners.rule_bets` with `PRESETS[2]`. Not in `btholdout` yet: fetch trade lists (`informed.py`) for markets ending 2026-11-10 or later, then `winners.py drill` | ahead, and band low end above -$5 per $100 |
| `crypto_no` (added 2026-11-10, Jan's OK, `winners.py`) | Topic "crypto price", the first time No is at 70-90c with 3-7 days to the end date, same fill rule. Exactly `winners.rule_bets` with `PRESETS[0]`. Scored the same way | ahead, and band low end above -$5 per $100 |
| `soccer_draw_mid` (secondary, added 2026-11-10, `digs.py draws`) | Same as `soccer_draw` but only draws priced 22-32c and only outside the big leagues (slugs epl, lal, sea, bun, fl1, ucl, uel). Found by slicing in-sample data, so it only counts if `soccer_draw` also passes | ahead at +1c |
| `soccer_draw_nofree` (secondary, added 2026-11-26, `drawsharp.py`) | Same as `soccer_draw` but only leagues whose Polymarket slug prefix is NOT in `drawsharp.COVERED` or `drawsharp.BIG` (leagues with no free bookmaker odds history: Colombia, Brazil Serie B, Korea, Egypt, World Cup qualifiers, Libertadores and the like). Found by slicing in-sample data (+$10.95 per $100 on 2,370 bets vs -$0.70 / -$9.80 in the other leagues), so it only counts if `soccer_draw` also passes. List fixed before any game from 2026-11-10 on was looked at | ahead at +1c |
| `combo_moving` (added 2026-11-10, Jan's OK, `combo.py`) | The everything-together model, "moving prices only, no clock" version, frozen: same 14 inputs and settings as `combo.fit` (random_state 1), learned on every usable market that ended before 2026-11-10, only on market-days where the price moved 0.2c or more since the day before. Judged on noons from 2026-11-10 on, markets ending 2026-11-10 or later, events it never learned from, moving prices only. Bets when its chance is 12c or more above the cost (chart + `yesno.POLY_EXTRA` + fee, cost 5-95c), one bet per market at the first such noon, $25. Counted at the first real buy within 3 hours +1c + fee (`exam.fills`); bets nobody could buy don't count. Exactly `combo.holdout()` (probe `btcomboholdout`, after a fresh fetch of markets ending 2026-11-10 or later) | ahead, and band low end above -$5 per $100 |
| `cs2_fav_day` (added 2026-11-11, `cs2.py`) | Polymarket CS2 match winner (slug `cs2-`, market type moneyline): the team whose chart price is 70-97c 24 hours before the listed start, filled at the first real buy of that team within 3 hours and before the start, +1c + fee, $25, held to the result. Exactly `cs2.py` rule `fav24`: `CS2_HOLDOUT=1 python3 cs2.py exam fav24` after fresh fetches (census sports fetch, `cs2_fetch`, `cs2_ai`), games from 2026-11-10 on | ahead, and band low end above -$5 per $100 |
| `cs2_fav_day_b` (secondary, added 2026-11-11) | Same, only bo3.gg tier B tournaments (rule `fav24b`). Found by slicing in-sample data, so it only counts if `cs2_fav_day` also passes | ahead at +1c |

A pass is not proof. It means the lead survived one fresh look and the live paper track is worth watching to
2027-01-01. The money decision still uses the live trust score (90% bar, many strategies tested).

## 5b. Pre-registered live test: kc_maker_safe (fixed 2026-11-10, Jan's OK)

Written before the result, from `backtest/kcdepth.md` (probe `btkcdepth`, run 42823059046). Don't move it.

- **What counts:** the live paper track `kc_maker_safe` (state/tracks.json), closed bets only, from its start on
  2026-11-09 19:00 UTC, with its rules as they are today. A rule change restarts the count.
- **When:** once, at the first daily look after the **2,500th** closed live bet (about 1 Dec at ~115 bets a day).
  No earlier verdict: peeking at 300 / 600 / 1,000 / 1,500 bets is fine for interest, but none of them counts.
- **Pass:** live P&L above **+$0.22 per $100** staked (all closed bets, $10 paper orders).
  A break-even rule passes this about 10 times in 100; if the 60-day backtest (+$0.57) is right, about 96 in 100.
- **Fail:** at or below +$0.22. Then kc_maker_safe is not the money pick.
- A pass still leaves two open checks before real money: whether $25-100 orders fill the same, and whether Kalshi
  takes a Swedish account (Jan's job).
- **Fill rule fix (2026-11-10, Jan: "Fix it", `backtest/bigbets.md`):** this is a bug fix in how a paper bid is
  counted as filled, not a rule change, so the count does not restart. From then on the bot counts only contracts
  really sold at our price (after the queue) or below. Bets closed before the fix were counted the old, kinder way,
  so at scoring time **every** closed bet is re-scored on its real trade tape with the fixed rule (probe
  `big_kalshi`, the "$10" row), and that number is the one compared with +$0.22. Pass bar unchanged.

- **Result (written down 2026-12-22): PASS.** The 2,500th closed bet came in on 1 Dec 02:17 UTC: 14 lost, +$118.02,
  **+$0.48 per $100**. The official tape re-score was not run, but it can't change the pass: only 119 bets closed before
  the fill fix, and with all their wins counted as $0 it is still +$0.43. Bets 2,501-4,648 (to 21 Dec): 19 lost, -$1.72.

## 5c. Pre-registered live test: paper combo quoter (fixed 2026-11-11, Jan's OK)

Written before the first live request (`quoter/`, `backtest/combos.md`). Rules are in `quoter/quoter.py` RULES; a
change restarts the count.

- **What counts:** rule `main` (2-4 legs, no same-game legs, legs x 1.05), requests seen on Jan's server (AWS Lightsail Stockholm) from
  2026-11-11 12:17 UTC, the first clean run. A bet counts only when our would-be quote was ready before the deadline and below the price the
  winning pro really got, and once every leg has settled. $25 at risk per bet.
- **When:** once, at 1 Jan 2027 or after **1,000** settled bets, whichever is first. Peeks before that don't count.
- **Pass:** above **+$1.00 per $100 at risk** and both halves (by time) ahead.
- **Fail:** anything else. Then combos stay a paper idea.
- A pass still leaves the real-money checks: a 0.4 s real quoter, the 15% "too many rejects" rule, Polymarket's
  terms for Sweden, and Jan's key on his own server.
- **Result (read 2026-11-17 morning review, `state/quoter.json`): PASS.** The 1,000th settled bet came in on 17 Nov
  (sold 01:18 UTC). First 1,000 by sale time: +$390.96 on $25,000 at risk = **+$1.56 per $100**, halves +$1.38 / +$1.75,
  both ahead. All 1,134 settled at the time of reading: +$4.50 per $100 (halves +$2.11 / +$6.90). Caveats: nearly all of the first
  1,000 are a night-only slice (sold ~00:00-05:00 UTC, mostly US evening sports): the 15 Nov fix went live with Jan's 16 Nov
  restart, but that day's file was already full, so full days only count from 17 Nov 00:00 UTC. And one
  night (16-17 Nov, +$1,491 on 252 bets) moved the total from -$0.81 to +$4.50 per $100. The real-money checks above remain.

## 5d. Pre-registered live test: kalshi_patient (fixed 2026-11-12, Jan's OK)

Written before the first live bet (`khouse.py`, `backtest/khouse.md`). The history says +$1.42 per $100 on 971 bets,
"Ahead, but could be luck", and the band was picked after looking, so only live bets can settle it.

- **What counts:** every finished `kalshi_patient` bet from the track's first run, rules as in config
  `kalshi_patient` (a rule change restarts the count). Bets on the same event count once.
- **When:** once, on 1 Jan 2027. Peeks before that don't count.
- **Pass:** 1,000 or more finished bets, ahead, and the low end of the luck range above $0.
- **Stop early:** after 500 finished bets, if the high end of the luck range is below $0.
- **Anything else:** not proven, keep it on paper.
- A pass still leaves a tiny real-money test (paper can't see other robots stepping in front of our order) and
  Jan's check that he may trade on Kalshi from Sweden.
- **Result (read once, 1 Jan 2027): FAILED.** 2,402 finished bets on 1,058 events, -$0.62 per $100 at $25 a bet, luck range
  -$1.55 to +$0.31. Not proven, stays on paper.

## 5e. Proposed live test: postcount_no (written 2026-11-12, NOT locked: waiting for Jan's OK)

Written before the first live bet (`tweets.py`, `backtest/tweets.md`). The history says +$4.16 per $100 on 825 bets,
"Promising, needs more bets", but the rule (No only, No at 10c or more) was picked after looking, and it made only
+$1.53 on the count windows opened later. Only live bets can settle it.

- **What counts:** every finished `postcount_no` bet from the track's first run, rules as in config `postcount_no`
  (a rule change restarts the count). Bets in the same count window count once.
- **When:** once, on 1 Jan 2027. Peeks before that don't count.
- **Pass:** 150 or more finished bets, ahead, and the low end of the luck range above -$5 per $100 (the same bar
  as the holdout tests in section 5).
- **Honest note:** at about 3 bets a day this cannot be proven by 1 Jan; a pass only means "still alive".
- **Anything else:** not proven, keep it on paper.

## 5f. Proposed live test: word_no (written 2026-11-13, NOT locked: waiting for Jan's OK)

Written before the first live bet (`mentions.py`, `backtest/mentions.md`). The history says +$15.25 per $100 on 533
bets since April 2026, "Promising, needs more bets", but the rule was picked after looking at 85 versions and there
is no untouched test set (the same months were used to find it). Only live bets can settle it.

- **What counts:** every finished `word_no` bet from the track's first run, rules as in config `word_no` (a rule
  change restarts the count). Bets in the same event count once.
- **When:** once, on 1 Jan 2027. Peeks before that don't count.
- **Pass:** 150 or more finished bets, ahead, and the low end of the luck range above -$5 per $100 (the same bar
  as the holdout tests in section 5).
- **Side check:** `mention_no` (blind No, no word record) runs next to it. If both do the same, the word record adds
  nothing.
- **Anything else:** not proven, keep it on paper.

## 5g. Proposed live test: stock_no (written 2026-11-13, NOT locked: waiting for Jan's OK)

Written before the first live bet (`stocks.py comb`, `backtest/stocks_comb.md`). The history says +$5.33 per $100 on
339 bets when a buy costs the worst price of the next 15 minutes + 2c, and -$5.58 when it costs the worst price of
the next 2 hours. The rule was picked after looking at about 150 cuts. Only live bets at real asks can settle it.

- **What counts:** every finished `stock_no` bet from the track's first run, rules as in config `stock_no` (a rule
  change restarts the count). Bets on the same stock and day count once.
- **When:** once, on 1 Jan 2027. Peeks before that don't count.
- **Pass:** 150 or more finished bets, ahead, and the low end of the luck range above -$5 per $100 (the same bar
  as the holdout tests in section 5).
- **If it buys fewer than 150:** not proven. That alone says the asks are too far from the last price to use it.
- **Anything else:** not proven, keep it on paper.

## 5h. Proposed live test: trump_week + trump_week_k (written 2026-11-16, NOT locked: waiting for Jan's OK)

Written before the first live bet (`speeches.py`, `backtest/speeches.md`, `backtest/speeches_kalshi.md`). The history
says +$24.21 per $100 on 150 Polymarket bets and +$33.80 per $100 on 318 Kalshi bets, both "Promising, needs more
bets". The rule was found on Polymarket by looking at about 50 versions and then run unchanged on Kalshi. Only live
bets at real offers can settle it.

- **What counts:** every finished bet of `trump_week` and `trump_week_k` from their first run, counted together,
  rules as in config (a rule change restarts the count). Bets in the same week count once.
- **When:** once, when 100 bets have finished (about 30 a month, so around late February 2027). On 1 Jan 2027 there
  is a first look, which only says "on track" or "off track".
- **Pass:** 100 or more finished bets, ahead, and the low end of the luck range above -$5 per $100 (the same bar
  as the holdout tests in section 5).
- **Side check:** the Kalshi track's own "what $10 / $25 / $50 / $100 would have bought" numbers say how much money
  really fits.
- **Anything else:** not proven, keep it on paper.

## 5i. Live test: tennis_set_w + tennis_set (written 2026-11-23, LOCKED 2026-12-25, Jan's OK)

**Locked 25 Dec 2026** (Jan picked the option "lock the tennis test's rules before January"). The text below is word for word
what was written on 23 Nov. Honest note: it was locked after a look on 22 Dec, when `tennis_set` stood at +$2.10 per
$100 on 259 bets. No bar was moved because of that. `tennis_set_w` had no finished bets yet. From now on neither the bars nor the two
tracks' rules change before their one scoring.

Written before the first live bet (`tennis.py`, `backtest/tennis.md`). The history says +$6.96 per $100 on 1,402
women's main tour bets and +$2.45 per $100 on 6,469 bets on all four tours, "Promising, needs more bets". Found by
looking (130 cuts), and gone when each share costs 2c more. Only live bets at real offers can settle it.

- **What counts:** every finished bet of each track from its first run, rules as in config (a rule change restarts
  the count). The two tracks are scored separately; the women's matches are in both.
- **When:** `tennis_set_w` once, at 300 finished bets (about 4 a day in season and almost none in December, so
  around April 2027). `tennis_set` once, at 1,000 finished bets (about 12 a day, so around March 2027). On
  1 Jan 2027 there is a first look, which only says "on track" or "off track".
- **Pass:** `tennis_set_w`: ahead, and the low end of the luck range above -$5 per $100. `tennis_set`: ahead, and
  the low end of the luck range above -$2 per $100 (more bets, so a tighter bar).
- **Rule change 23 Nov, 10:45 UTC (Jan's OK):** the bot never pays more than the sell price it saw (a price limit, like a real order). The first 12 bets were made without it; the count for this test starts at the change.
- **Side check:** the live bot buys 0 to about 15 minutes after the set (the history test: 7 minutes). Compare the
  price really paid with the history's 63c average, and the "what $10 / $25 / $50 / $100 would have bought" numbers.
- **Anything else:** not proven, keep it on paper.

## 6. Keep it simple

Rule-based only. No machine learning on top of a signal that hasn't passed 1-4: it would just fit the noise better.
