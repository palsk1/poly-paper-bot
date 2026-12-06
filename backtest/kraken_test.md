# Kraken history test: 45 public chart bots, 12 slow ideas and 30 bots of my own (6 Dec 2026)

Jan, 6 Dec: "Run some tests". This is step 1 of `backtest/kraken_plan.md`. No account, no money, no key.
The rules were written down before any result was seen: `backtest/kraken_prereg.md`.

## The short version

**Nothing passed, twice.** First 57 known ideas, then 30 chart bots of my own (round two, further down). 57 ideas went in first. 10 looked good on the older months. On the six months they had never
seen, 5 of the 10 made a little money, 5 lost, and the exam calls every winner "Ahead, but could be luck".
The bar was "Looks real" or "Promising, needs more bets". No bot gets built from this.

One thing is worth knowing: the best of the bunch, a public chart bot called **UniversalMACD**, made
+$288 on a $2,000 bank in those six months, while plainly holding the same coins lost $269. That is about
$1.60 a day. It is a lead, not a find. Its own record is fading (see below).

## How the test worked

- **Where:** Kraken's price bets (a bet that a coin goes up or down, without owning the coin) on 23 big
  coins. Prices from Kraken itself, 1 January 2023 to 30 November 2026.
- **Money:** $2,000 bank, at most 5 bets open, $400 each, no borrowing.
- **Cost:** 8c per $100 each way (Kraken's 5c fee plus 3c for the gap between buyer and seller).
- **Picking months:** 1 Jan 2023 to 31 May 2026. A version is picked if it made money, made money in both
  halves, and had at least 100 bets.
- **Locked months:** 1 June to 30 November 2026. Looked at once, only for the picked versions.
- **Chart bots:** 45 public bots from Freqtrade's own collection, settings as published, no tuning.
- **Slow ideas (own code, one look a week):** trend rule, strong coins against weak coins, holding-fee signal.

## Picking months: what happened to the 45 chart bots

| What happened | How many |
|---|---|
| Lost money | 31 (21 of them lost most of the $2,000) |
| Made money in both halves, picked | 6 |
| Made money, but not in both halves | 5 |
| Did not run in this Freqtrade version | 3 |

For scale: in the same months, **just holding the 23 coins made +$2,499**. All six picked bots only bet
"up". So "it made money while coins went up" is not much of a compliment.

## Locked months (1 June to 30 November 2026): the score

Holding the 23 coins in these months: **-$269**.

| Version | Bets | Result on $2,000 | Per $100 bet | Exam verdict |
|---|---|---|---|---|
| ADXMomentum (chart bot, hourly) | 1,383 | +$522 | +9c | Ahead, but could be luck |
| AverageStrategy (chart bot, 4-hourly) | 206 | +$421 | +51c | Ahead, but could be luck |
| UniversalMACD (chart bot, 5-minute) | 150 | +$288 | +48c | Ahead, but could be luck |
| Trend rule, 30 days, up or nothing | 26 weeks | +$283 | +54c | Ahead, but could be luck |
| Trend rule, 60 days, up or nothing | 26 weeks | +$25 | +5c | Ahead, but could be luck |
| Trend rule, 10 days, up or nothing | 26 weeks | +$24 | +5c | Ahead, but could be luck |
| ReinforcedAverageStrategy (chart bot) | 86 | -$129 | -37c | Behind, but could be bad luck |
| CombinedBinHAndCluc (chart bot) | 291 | -$225 | -19c | Behind, but could be bad luck |
| PatternRecognition (chart bot) | 33 | -$257 | -$1.95 | Behind, but could be bad luck |
| Strong against weak coins, 7 days | 26 weeks | -$990 | -$1.90 | Losing |

The holding-fee idea could not be tested: Kraken only gives the last 12 months of holding fees, so it had
3 months of picking data. "Not enough history", not "it failed".

## Reading the three chart bots that came out ahead

I read their bets instead of trusting the totals (the earthquake lesson).

- **ADXMomentum: the biggest total, the thinnest lead.** It earns 9c per $100 bet. If every buy and sell
  goes 5c per $100 worse than the test assumed, the +$522 becomes -$30. August and September made $1,625;
  the other four months lost $1,096. Not believable.
- **AverageStrategy: five bets made it.** It won 44 of 206 bets. Its 5 best bets made $1,000, more than
  twice the whole profit. August and September made $1,592; October and November lost $1,066. In the
  picking months it lost $1,099 in 2025. A lottery ticket.
- **UniversalMACD: the steadiest.** Ahead in each of the six locked months ($10 to $108 a month), both
  halves ahead, 116 of 150 bets won. Still +$48 if every buy and sell goes 20c per $100 worse. No single
  bet carries it (its 5 best made $88).

**But UniversalMACD is fading.** By year on the same $2,000: 2023 +$1,397, 2024 +$963, 2025 +$101,
January to May 2026 -$513, then the locked months +$288. And it is the "many small wins, a few big losses"
kind: its 5 worst locked-month bets lost $324, and its worst day in the older months lost $383
(10 October 2025).

## The backward look: what did the good months have in common?

Every "up or nothing" version and every chart bot that came out ahead made its money in **August and
September 2026**, when coins rose, and gave much of it back in October and November, when they fell. So
the winners are mostly "be in the market when it rises, be out part of the time when it falls". That is
real, but it is one six-month stretch, and six months is one mood of the market. UniversalMACD is the only
one that also made money in the falling months.

The same picture in the older months: the 31 losing bots mostly bled out through the 16c round-trip cost
on thousands of small bets. Trading often is what kills them, not bad guesses.

## The best candidate, with its ceiling (rough guesses)

**UniversalMACD on Kraken price bets, $2,000 bank, 5 bets of $400.** Verdict: Ahead, but could be luck.

- **Most it makes on an average day:** about $1.60 (the locked months). The fading record says expect less.
- **Money needed in the account:** $2,000.
- **Bet size where it stops growing:** not soon. These 23 coins trade millions a day on Kraken, so bets
  of several thousand dollars would still fit. Size is not the problem here; proof is.
- **A bad day:** about -$95 in the locked months, up to -$385 in the older ones.

## Round two: 30 chart bots of my own (same evening)

Jan: "You tested known chart bots. I want you to create your own!", "Make several."

I wrote 30 rules of my own in two batches, nine different kinds, and tested them all at once. The code was
cut off at 1 June 2026, so it could not see the newest six months. Fills were harsher than Freqtrade's: the
rule decides at the end of an hour and gets the next hour's opening price.

| Kind of rule | Versions | 2023-2024 | Jan 2025-May 2026 |
|---|---|---|---|
| Breakout to a new high, only when Bitcoin is strong | 4 | 3 ahead | 2 ahead |
| Buy the dip in a rising coin | 4 | 3 ahead | all behind |
| Strongest coins of the week, only when Bitcoin is strong | 4 | all ahead | all behind |
| Pullback, then back up | 2 | both ahead | both behind |
| Follow Bitcoin's mood, 5 biggest coins | 2 | both ahead | both behind |
| Fade a sudden move | 8 | 4 ahead | all behind |
| Follow Bitcoin's jump in slower coins | 2 | both behind | about $0 |
| Quiet week, then a break either way | 2 | both ahead | 1 ahead |
| Coin cheap or dear against Bitcoin | 2 | both behind | both ahead |

**The pattern is loud: 20 of 30 made money in 2023-2024, and 6 of 30 did afterwards.** Almost anything
that buys coins looked clever while coins tripled. The "drops only" rules made $800 to $3,200 in the first
two years and lost $150 to $520 after.

**One rule of 30 was ahead in both stretches with 100+ bets: "quiet week, then a break, hold 3 days"**
(+$503, then +$91). Scored once on the locked months: **-$196 on 91 bets, "Behind, but could be bad luck".**
So my own bots did no better than the public ones. Nothing passed.

The nearest miss was "breakout to a 55-day high, up only" (+$1,355, then +$259), but it made only 62 bets
in three and a half years, under the 100 the rule asks for, so it was not scored.

**Three bugs, and every one of them made a bad rule look good.** This is the useful lesson of the night:

1. The mood rule peeked one hour into the future. It showed +$1,042 in the check months; honestly, -$626.
2. "Follow Bitcoin's jump" looked like a winner (+$596, +$258). All of it came from hours when nobody had
   traded the coin, so the "price" was an old one we could never have got. With a rule that the coin must
   have really traded that hour, it loses.
3. The "strongest coins" rules held bets for an hour instead of a week. They looked barely ahead and got
   picked; fixed, they lose $373 to $1,254 in the check months.

If a find shows up in crypto charts, assume a bug first. Three for three tonight.

## What the test can't see

- **Fills are too kind.** Freqtrade's history test assumes we buy and sell at the exact price the rule
  wants. Real orders slip. This hurts UniversalMACD most, because it trades 5-minute charts.
- **No holding fees before December 2025** (Kraken doesn't give them). These bots hold bets for hours, so
  the effect is small, but it is missing.
- **Only coins that exist today.** Coins that died are not in Kraken's list, which flatters every
  "bet up" rule a little.
- **57 ideas, one history.** With 57 tries, a few will look good by luck. The exam counts that, which is
  why none passed.

## What I'd do next

1. **Nothing built, nothing paid.** By the rule we set before looking, this test failed.
2. **If Jan wants to keep the door open, the cheap next step is a practice run:** UniversalMACD in
   Freqtrade's practice mode on Kraken's live prices, fake money, no key. It shows real fills, which is
   the one thing this test can't. It would take 2-3 months to say anything and needs a small always-on
   box, so it needs Jan's go.
3. **My honest read:** the Kalshi bid is still the only thing here that has made real money. I would not
   move money toward Kraken on this result.

## Files

- Rules written first: `backtest/kraken_prereg.md`. Plan: `backtest/kraken_plan.md`.
- Tool: `outside/krakenbot.py` (`raw`, `dl`, `bt`, `slow`, `ta`, `own`). Data: `bt_cache/out_krakenbot/` in the price store.
- Public bots: github.com/freqtrade/freqtrade-strategies, commit `0e5ccccd`. Freqtrade 2026.11.
- All 10 locked-month scores are in `backtest/ledger.md`.
