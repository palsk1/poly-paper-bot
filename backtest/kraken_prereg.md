# Kraken history test: the rules, written down before any result (6 Dec 2026)

Jan, 6 Dec: "Run some tests". Plan: `backtest/kraken_plan.md`. This file is committed **before** any test has
run (the download jobs are still running), so nothing here was picked after looking. Changes made later are
listed at the bottom with the reason.

## What is tested

Price bets (perps) on Kraken only. No borrowing: at most $2,000 of bets open on a $2,000 bank.

### A. Chart-signal bots (technical analysis), run in Freqtrade 2026.11

**The list: every strategy in Freqtrade's public collection** (github.com/freqtrade/freqtrade-strategies,
commit `0e5ccccd`, 5 Dec 2026), with their settings exactly as published. I don't pick favourites. Left out
only for these stated reasons:

- Not a strategy (samples, templates, order-placing helpers): AlmgrenChrissStrategy, TWAPStrategy, BreakEven,
  CustomStoplossWithPSAR, FixedRiskRewardLoss, InformativeSample, multi_tf, FSampleStrategy,
  DoesNothingStrategy, Freqtrade_backtest_validation_freqtrade1, TechnicalExampleStrategy,
  Strategy001_custom_exit (a copy of Strategy001), and the folder `lookahead_bias` (broken on purpose).
- Needs 1-minute or 12-hour charts, which we did not download: BinHV45, CCIStrategy, Low_BB,
  ReinforcedSmoothScalp, Scalp, SmoothScalp, GodStra.

That leaves **45**:
Bandtastic, Diamond, Heracles, HourBasedStrategy, MultiMa, PatternRecognition, PowerTower, Strategy001,
Strategy002, Strategy003, Strategy004, Strategy005, Supertrend, SwingHighToSky, TrendRiderStrategy,
UniversalMACD, hlhb, mabStra, FAdxSmaStrategy, FOttStrategy, FReinforcedStrategy, FSupertrendStrategy,
TrendFollowingStrategy, VolatilitySystem, ADXMomentum, ASDTSRockwellTrading, AdxSmas, AverageStrategy,
AwesomeMacd, BbandRsi, BinHV27, CMCWinner, ClucMay72018, CofiBitStrategy, CombinedBinHAndCluc, EMASkipPump,
MACDStrategy, MACDStrategy_crossed, MultiRSI, Quickie, ReinforcedAverageStrategy, ReinforcedQuickie, Simple,
SmoothOperator, TDSequentialStrategy.
One that won't load or run in this Freqtrade version is reported as "did not run", not fixed up.

Settings for all of them:
- Coins (fixed list, big and long-listed): BTC, ETH, SOL, XRP, DOGE, ADA, LINK, LTC, BCH, DOT, AVAX, ATOM, UNI,
  AAVE, XLM, TRX, NEAR, APT, ARB, OP, SUI, FIL, ETC. A coin with no Kraken history is simply absent.
- Bank $2,000, at most 5 bets open at once, $400 a bet, no borrowing (leverage 1).
- Cost: **8c per $100 each way** (Kraken's 5c taking fee + 3c for the gap between buyer and seller, a guess).
  Kraken's real hourly holding fee is counted by Freqtrade.
- Chart size, stop-loss, take-profit and "can bet down" exactly as each strategy file says.
- Freqtrade's "find the best settings" search (hyperopt) is **not used**.

### B. Three slow ideas, our own code (`outside/krakenbot.py`), hourly Kraken prices

Same 23 coins unless said, same 8c cost each way, real holding fee counted.

1. **Trend rule.** Every day at 00:00 UTC, for each coin: if its price is above where it was N days ago, bet
   up, else bet down (version "up or nothing": else no bet). Equal dollars per coin, $2,000 in total.
   N is 10, 30 or 60. **6 versions.**
2. **Strong against weak.** Every Monday 00:00 UTC rank the coins by their move over the last N days (N is 7
   or 30). Bet up on the top 5 and down on the bottom 5, $200 each ("follow"), or the other way round
   ("fade"). **4 versions.**
3. **Holding-fee signal.** Every day at 00:00 UTC, on every Kraken perp that traded $1 million a day or more
   over the last 30 days: when its average holding fee of the last 24 hours is in the top tenth of its own
   last 90 days, bet down for 3 days ("against the crowd") or up ("with the crowd"), $200 a bet, at most 10
   open. **2 versions.**

So **57 tries** in all (45 + 12). The exam gets `tries=57`.

## Older months pick, newest months judge

- **Locked months: 1 June to 30 November 2026.** Nothing is looked at there until the picks are final.
- **Picking months: from the first Kraken data (January 2023 or later) to 31 May 2026.**
- **A version is picked** if, in the picking months, it (a) made money after costs, (b) made money in both
  halves of those months, and (c) placed at least 100 bets (for B: ran at least 100 weeks, or all weeks there
  are if fewer).
- Every picked version is then scored **once** on the locked months with the shared exam (`exam.score`).
  For A, one bet = one closed Freqtrade trade. For B, one bet = one week of the whole rule's profit on its
  $2,000.
- **It passes** only if the exam says "Looks real" or "Promising, needs more bets" on the locked months.
  "Ahead, but could be luck" is reported as exactly that, not as a pass.
- For scale, the report also shows what plainly holding the same coins made in both periods. Crypto rose a
  lot in these years, so a bot that only bets up can look clever by doing nothing special.

## What a pass would and would not mean

A pass means "worth a paper card", nothing more. No account, no money. Freqtrade fills bets at the next
bar's opening price, which is kinder than real life on 5-minute charts; a pass on 5-minute charts would need
a re-check on real trade-by-trade prices before it is believed.

## Known weak spots (known before running)

- Kraken's list only shows perps that still exist, so idea B3 misses coins that were removed. The 23 big
  coins of the other tests are not affected.
- The 3c guess for the buyer-seller gap is fair for Bitcoin and too kind for small coins.
- 57 tries on one history: a couple will look good by luck. That is what the locked months are for.

## Changes after this was written

1. **6 Dec, 21:05 Stockholm, after the downloads, before any locked month was looked at.** Kraken hands out
   only the last 12 months of hourly holding fees (from 3 Dec 2025). So:
   - For bets before 3 Dec 2025 no holding fee is counted (A and B alike). Over the year we do have, people
     betting up on these 23 coins were on average *paid* about $3.70 a year per $100, so this is small there;
     in hot markets people betting up usually pay, which would shave the up-only rules in 2023-2025.
   - Idea B3 (holding-fee signal) can only start in March 2026, which leaves about 12 picking weeks. That is
     far under the 100 weeks the rule asks for, so **B3 is "not enough history"**, whatever it shows. A first
     run had also counted "no fee data" as "fee was zero" (a bug, fixed before this note); the numbers in the
     report are from the fixed version.
2. Kraken lists 195 dollar perps today (not about 320; the rest are other contract kinds), including some
   share-price perps. B3's "every Kraken perp" means those 195.

## The picks (6 Dec, 22:35 Stockholm, written before the locked months were run)

From the picking months (1 Jan 2023 to 31 May 2026), by the rule above:

- **Chart-signal bots, 6 of 45 picked:** ADXMomentum, CombinedBinHAndCluc, ReinforcedAverageStrategy,
  UniversalMACD, AverageStrategy, PatternRecognition. All six only bet up.
  31 lost money (21 of them lost most of the $2,000), 5 made money but not in both halves (VolatilitySystem,
  TrendFollowingStrategy, MultiMa, FSupertrendStrategy, ClucMay72018), 3 did not run in this Freqtrade version
  (Heracles, FOttStrategy, FReinforcedStrategy).
- **Slow ideas, 4 of 12 picked:** trend 10 / 30 / 60 days "up or nothing", strong against weak 7 days "follow".
- For scale: plainly holding the 23 coins made +$2,499 on $2,000 in the same months.

These 10 are now scored once on 1 June to 30 November 2026.

## My own chart bots (6 Dec, 23:10 Stockholm; Jan: "I want you to create your own", "Make several")

Written before the locked months are run for any of them. Code: `outside/krakenbot.py own`.

- **30 rules of my own, in two batches** (16 + 14), all designed with the price data cut off at 1 June 2026,
  so the code could not see the locked months. I do know from the first test that coins rose in Aug-Sep 2026
  and fell in Oct-Nov; that knowledge can't be un-known, so the second batch was built not to lean on direction.
- **Kinds:** breakout with Bitcoin's mood, dip in a trend, strongest coins with the mood, pullback then back,
  mood only, fade a sudden move, follow Bitcoin's jump, quiet week then a break, coin against Bitcoin.
- **Same money as before:** $2,000, 5 bets of $400, no borrowing, 8c per $100 each way. Harsher fills than
  Freqtrade: the rule decides at an hour's close and gets the next hour's opening price.
- **Pick rule:** profit above $0 in the design months (2023-2024) AND in the check months (Jan 2025-May 2026),
  at least 100 bets.
- **Two bugs found and fixed before this was written, both of which had made rules look good:**
  the mood rule peeked one hour ahead (it looked +$1,042 in the check months, really -$626); and "follow
  Bitcoin's jump" made all its money in hours when nobody traded the coin, at prices we could not have got.
  Fix: no bet unless at least $20,000 traded in the signal hour. After the fix it loses.
- **Picked, 5 of 30:** strongest coins 7 days with the mood (up only; up and down), strongest coins 30 days
  with the mood (up only; up and down), quiet week then a break (hold 3 days). The four "strongest coins"
  picks are ahead by $3 to $260, which is as good as nothing.
- These 5 are scored once on 1 June to 30 November 2026. The exam counts 87 tries (57 + 30).

**Correction, 6 Dec 23:30 Stockholm.** A third bug: the four "strongest coins" rules held each bet for one hour
instead of one week (the weekly exit was set to the wrong hour). Their locked-months numbers (-$129 to -$168)
describe that broken rule and are thrown away. With the bug fixed, all four lose money in the check months
(-$373 to -$1,254), so none is picked and none was run on the locked months. That leaves **one honest pick of
30: "quiet week then a break, hold 3 days"**, which the bug did not touch.

## Round three: all coins, other information (7 Dec, 00:00 Stockholm; Jan: "you're just giving up?")

Written before the locked months are run. Code: `outside/krakenbot.py r3`.

- **18 rules**, built with the data cut at 1 June 2026: bet against new listings (3), a day with 5 times
  the usual trading (4), the crowd's holding fee (4), strong against weak among the small coins (4), a new
  55-day high on any coin (1), bet up after a crash day (2).
- **All 149 crypto price bets** on Kraken (stocks, gold, currencies left out), not just the 23 biggest. A coin
  counts once it has 31 days of history and traded $50,000 a day on average over the last 30 days.
- **Cost by how much a coin trades**, from a live look at every bet's buyer-seller gap on 6 Dec
  (`krakenbot.py gaps`): 11c per $100 each way for coins trading $1 million+ a day, 14c for $250,000+, 17c below.
  Holding fees counted where Kraken gives them (from Dec 2025).
- **Decided at 00:00 UTC, traded at the 01:00 price.** $2,000 bank, no borrowing.
- **Pick rule:** ahead in 2023-2024 AND in Jan 2025-May 2026, bets on at least 200 days. The four fee rules
  only have six months of history (Dec 2025-May 2026): ahead in both three-month halves.
- **Bug hunt done first:** bets opened on an hour with no trade are 3 to 53 per rule and don't carry the profit.
- **Picked, 3 of 18:** small coins strong against weak 30 days (follow); new 55-day high, out at a 20-day low;
  crash day, bet up for 3 days. No fee rule was picked.
- Known weak spots, before looking: one coin (Zcash) made more than the whole profit of the 55-day-high rule;
  all three make their money on the busy coins and lose on the quiet ones.
- These 3 are scored once on 1 June to 30 November 2026. The exam counts 105 tries (87 + 18).
