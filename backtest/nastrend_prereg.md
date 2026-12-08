# Nasdaq "noise-filtered intraday trend" strategy: rules written down before the first run

Written 8 Dec 2026, before any price file had been opened. Nothing below was changed after the results came in.

## The claim

A forum post ("The Strategy I Couldn't Break") and a YouTube video (Algovibes) say a 5-minute trend rule on the
Nasdaq 100 made money every year from January 2020 to November 2026: 1,020 trades, +197 "R" (1 R = the money
risked on one trade), 4 trades in 10 win. Both tests start in 2020. Nobody showed the years before.

## Prices

Dukascopy's free 1-minute BID and ASK candles of its Nasdaq 100 price bet (USATECHIDXUSD) and S&P 500 price bet
(USA500IDXUSD), from the first year it has to today. This is a real broker's price bet (CFD), the kind Jan could
trade from Sweden, and the gap between BID and ASK is the real cost at each minute. Built into 5-minute BID
candles on New York time, nights included.

## The post's rule (P0, the main test)

On finished 5-minute BID candles, nights included in the averages:

1. Close above EMA16 (average of about the last 16 candles).
2. EMA16 above its value 3 candles earlier.
3. Close above the highest high of the 8 candles before the signal candle.
4. ER20 above 0.40: (distance travelled over 20 candles) / (sum of the 20 single steps).
5. Close above the upper noise boundary of the paper: max(today's 9:30 open, yesterday's 16:00 close) x (1 + s),
   where s for this time of day is the average, over the last 14 trading days, of how far the price was from
   that day's 9:30 open at the same time of day.

Sell bets are the mirror. Signal candles must finish between 9:40 and 15:00 New York time.

- **Entry:** at the open of the next 1-minute candle. Buy bets pay the ASK, sell bets get the BID.
- **First stop:** 2 x ATR14 (average size of the last 14 five-minute candles, read at the signal) from the entry.
- **Trailing stop:** 3.5 x the same ATR behind the best price since entry. The stop in force is the tighter of the two.
- Stops are checked every minute on the BID (buy bets) or ASK (sell bets). A jump through the stop fills at the worse price.
- **End of day:** everything is closed at 15:55 New York time, BID for buy bets, ASK for sell bets. Nothing is held overnight, so no overnight fee.
- One bet at a time. After a bet is closed a new signal the same day may open another.

**What I had to guess** (the post is cut off, the video gives the outline): ATR length 14 and fixed at entry; the
exact entry price (next candle's open); that a new bet is allowed the same day; "average candle range" = ATR.

## Other versions, fixed now (5 in all)

- **P1 breakeven:** P0, and once the bet is 1 R ahead the stop moves to the entry price.
- **P2 simple exit:** P0 without the trailing stop (first stop, else hold to 15:55). The video says this one did better.
- **P3 no noise boundary:** P0 without rule 5 (does the paper's part add anything?).
- **P4 coin flip:** P0's entry moments with a random direction, 200 runs (how much comes from the exits alone?).

## Costs

- The real BID/ASK gap of every fill is always paid.
- Stress: 0.5 and 1.0 index points extra per fill (a typical retail broker's Nasdaq gap is 1 to 2 points in main hours).

## The paper's own rule, as a baseline (B0)

Zarattini, Aziz & Barbon, "current band + VWAP" at plain 1x size: look at 10:00, 10:30, ... 15:30. Buy above the
upper boundary, sell below the lower. Close a buy bet at a look where the price is under max(upper boundary,
VWAP), mirror for sell bets, flat at 16:00. On the S&P 500 price bet (the paper used the SPY fund) and on the
Nasdaq. VWAP here uses Dukascopy's tick counts, not real exchange volume: a known soft spot. The paper reports
about +9.7 a year per 100 at 1x with a Sharpe of 1.24 on 2007-2024; mine should land in that area if the code is right.

## How it is judged

- **2020 to Nov 2026** is the stretch the post was tuned on. It only tells us if I rebuilt the rule right (about 150 trades a year, about 4 in 10 winning).
- **Everything before 2020** is the real test: the post and the video never saw it.
- "Holds up" needs all of: P0 ahead before 2020 after the real gap; still ahead with 1.0 point extra per fill; and the shared exam (`exam.py`, 5 tries) says at least "Promising, needs more bets" on the pre-2020 years.
- Anything less is "does not hold up" or "could be luck", said plainly.
- Money view on a $300 bank: $3 risked a trade (1 R = $3).
