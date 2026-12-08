# The Nasdaq "strategy I couldn't break": does it hold up? (8 Dec 2026)

Jan sent a forum post and a YouTube video (Algovibes) about a 5-minute trend rule on the Nasdaq 100.
Both say it made money every year from 2020 to 2026. Neither tested a single day before 2020.
So I rebuilt it and ran it on 2011 to 2019 as well: nine years the author never saw.

## The short answer

**It mostly holds up. But on a $300 bank it is worth about 20 cents a day, with dips of $50 to $100. Not worth building now.**

- The rule also made money in the nine unseen years. That is rare for an internet strategy, and a good sign.
- The shared exam says **"Promising, needs more bets"**. Not proven. Not "Looks real".
- The money is small and comes in lumps. 6 bets in 10 lose. A handful of big days make the whole profit.

## What "R" means

1 R = the money risked on one bet. With $3 risked a bet, +20 R is +$60. The rule's stop decides how many
index points 1 R is (about 58 points today).

## Did I rebuild it right? (2020 to Nov 2026, the years the post was tuned on)

| | The video | My rebuild |
|---|---|---|
| Bets | 1,020 | 1,080 |
| Won | 40 in 100 | 39 in 100 |
| Total | +197 R | +181 R |
| Win $ per lose $ | 1.40 | 1.33 |
| Simple exit (no trailing stop) | +270 R | +233 R |

Close enough, on different prices (they used futures, I used a broker's price-bet prices). So the rule is rebuilt right.
One difference: my 2020 is slightly behind (-3 R), theirs was ahead.

## The real test: 2011 to 2019, never seen by the post or the video

Cost: the same share of the price as a retail broker's gap today (1 point at 25,000), in every year.

| Year | Bets | Won | Result | At $3 a bet |
|---|---|---|---|---|
| 2011 | 176 | 36 in 100 | +9.7 R | +$29 |
| 2012 | 170 | 36 in 100 | +4.6 R | +$14 |
| 2013 | 157 | 35 in 100 | -5.6 R | -$17 |
| 2014 | 169 | 40 in 100 | +25.0 R | +$75 |
| 2015 | 166 | 36 in 100 | +14.8 R | +$44 |
| 2016 | 170 | 38 in 100 | +54.0 R | +$162 |
| 2017 | 187 | 35 in 100 | +21.8 R | +$65 |
| 2018 | 177 | 42 in 100 | +38.0 R | +$114 |
| 2019 | 165 | 38 in 100 | +18.6 R | +$56 |
| **2011-2019** | **1,542** | **37 in 100** | **+179.5 R** | **+$539 in 9 years** |
| 2020 | 156 | 37 in 100 | -2.6 R | -$8 |
| 2021 | 183 | 39 in 100 | +43.8 R | +$131 |
| 2022 | 176 | 39 in 100 | +43.9 R | +$132 |
| 2023 (5 months of prices missing) | 90 | 40 in 100 | +7.4 R | +$22 |
| 2024 | 175 | 38 in 100 | +55.9 R | +$168 |
| 2025 | 158 | 42 in 100 | +19.2 R | +$58 |
| 2026 (to Nov) | 142 | 38 in 100 | +13.8 R | +$41 |
| **2020-2026** | **1,080** | **39 in 100** | **+181.5 R** | **+$545 in under 7 years** |

Ahead in 8 of the 9 unseen years. Both halves of the unseen years are ahead. At twice the cost it is still +146 R, at three times +112 R.

**The shared exam on the unseen years:** +$11.80 per $100 risked on 1,542 bets, luck range +$5.09 to +$18.50,
verdict **"Promising, needs more bets"**. Worst case per $100 is -$2.47, so just short of proven.

## The four money lines (rough guesses)

- **Most it makes on an average day:** about 20 cents on a $300 bank at $3 risked a bet ($60 to $80 a year).
- **Money needed:** $300 works, at a broker that allows tiny bets (about 5 cents per index point).
- **Where it stops growing:** it doesn't, in practice. The Nasdaq is huge. Ten times the bank makes about ten times as much.
- **A bad day:** -$3 to -$9. **A bad stretch:** the deepest dip was 36 R before 2020 (about -$107 at $3 a bet) and 16 R since (about -$49). The video counted 304 days without a new high.

For comparison, the real Kalshi bot makes about $2.80 a day at $5 bids.

## The catches

1. **A few big days make everything.** Take away the best 1 bet in 20 and the unseen years turn from +180 R to -190 R. Miss a few big days (bot down, bad fill) and the year is gone.
2. **Old real costs would have killed it.** A broker's gap was about 1 point back when the Nasdaq stood at 2,500. At that cost 2011-2019 comes out at -11 R: break-even. It works today only because the index is ten times higher and the gap is still 1 point. By the letter of my written-down rule ("still ahead with 1.0 point extra a fill") the old years fail; at today's share of the price they pass.
3. **Half of it is not the entry rule.** Coin-flip directions at the same moments made +88 R in the unseen years (middle of 200 runs); the rule made +180 R and beat 191 of the 200. So the moments (a breakout past the usual noise) and the exits carry about half. The direction rule adds the rest.
4. **The paper's noise boundary does the work.** Without it the unseen years drop from +180 R to +99 R, and to about zero at twice the cost.
5. **Only the Nasdaq.** On the S&P 500 the same rule made +38 R in the unseen years and is behind at twice the cost. The video found the Russell 2000 loses. One market out of four is a thin base.
6. **Breakeven stop adds nothing** (+166 R against +180 R). The simple exit (hold to 15:55) did a little better (+196 R), as the video says.
7. **Soft spots in my test:** one free price source (histdata.com, sell-side prices only, 5 months of 2023 missing); the cost is a fixed share of the price, not each minute's real gap; stops are assumed to fill at the stop price; no real trade volume, so the paper's own rule uses a time average where the paper uses VWAP.

## The paper's own rule as a baseline

The paper (Zarattini, Aziz, Barbon) reports about +9.7 a year per 100 at plain size on the SPY fund, 2007-2024.
My rebuild on the price bets, 2011-2026: Nasdaq about +5.5 a year per 100 after costs (+6.5 before), ahead in both
periods. S&P 500 about +1.4 after costs (+3.2 before). Same direction as the paper, but weaker. My years miss
2008-2009, which were the paper's best, and I have no real volume. So: the idea reproduces, the size doesn't.

## What I had to guess

The post is cut off before the exits. The video's summary gave them: first stop 2 x the average candle size,
trailing stop 3.5 x behind the best price, flat at 15:55, entries 9:40 to 15:00. My guesses: average candle size =
ATR over 14 candles, fixed at entry; entry at the next minute's opening price; a new bet is allowed after one closes.
The rebuild matching the video's numbers says these guesses are close.

One change from the written-down plan: the first price source (Dukascopy, with real buy and sell prices) was too
slow to download from GitHub, so I used histdata.com and a fixed cost share. Said here so nobody thinks it was the plan.

## If Jan wants more

Trading it from Sweden means a price-bet (CFD) account at a broker with tiny bet sizes, and a bot awake from 15:40 to
22:00 Stockholm time every weekday. Futures don't fit $300: the smallest Nasdaq future risks about $116 a bet.
Nothing is built. A paper card on the dashboard is the cheap next step if Jan says go; it would take about a year
to say anything, at 150 bets a year.

Rules written down first: `backtest/nastrend_prereg.md`. Code: `outside/nastrend.py` (`run`). Prices: `bt_cache/out_nastrend/` in the price store.
