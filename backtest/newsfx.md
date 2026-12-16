# News vs the live bots' losses (16 Dec 2026)

Jan, 16 Dec: "research this year's news and compare them to market effects in both areas the live bots work in to
find pattern behaviour and to improve our warning system". Tools: `newscal.py` (calendar), `newsfx.py` (this report).

## How it was checked

- **News:** FXStreet's economic calendar, 1 Jan 2025 to 16 Dec 2026, 9,744 items with exact UTC time and impact
  (2,613 high impact). It's the only free calendar with history that GitHub can read: ForexFactory, Investing,
  Myfxbook, DailyFX and BLS answer 403.
- **Prices:** crypto = Binance 1-minute closes, 2025-2026, Bitcoin, ETH, SOL, XRP, DOGE, BNB. Currency pairs =
  Dukascopy 1-minute, 2026 (some pairs miss 70-90 days that failed to download). Gold and silver = Dukascopy, 2025-2026.
- **Bids:** made-up 15-minute rounds like Kalshi's. The live bots' cushion at each minute from 5 down to 2 minutes
  left (fx; down to 1 for crypto). The first look at 2.3 or more is a "bid", and a "flip" is a bid whose round ends on
  the other side (a loss). 218,000 crypto bids, 35,000 pair bids, 27,000 gold / silver bids.
- **Real prices as a check:** Kalshi's own fx prices and fills, Oct-Nov (`fxvol.bets()`, 5,197 bids), and the two
  real bots' own logs (crypto since 23 Nov, fx since 11 Dec).
- Breakeven: a 98c bid can afford about 20 flips per 1,000, a 97c bid about 30, a 99c bid about 10.

## What it found

1. **Scheduled news explains few losses.** The real crypto bot lost 15 bids since 23 Nov, and 14 came with no big
   scheduled US news in the hour. None of the real fx bot's 5 losses had big news for that pair in the hour.
2. **One sharp danger slot: a big release landing while the bid waits for the close.** Flips are about 4 times
   more common there (crypto 24 per 1,000, pairs 37, gold / silver 14). It held in 2025 and 2026 for crypto. But the
   slot is rare and the money is about even: crypto skipping it would have cost money in 2025 (+$757 per $100 of
   bids lost) and saved a little in late 2026; pairs cost $292 in Jan-Jun and saved $945 in Jul-Dec. Real crypto bot:
   20 such bids, 1 lost, -$8.25. **Not proven: no change.**
3. **Whole news days are only a little rougher.** On a day with big news for a pair's own currency, flips run about
   1.2-1.5 times normal (9-12 per 1,000), still well under the 20 a 98c bid can afford. So skipping the whole day
   for own-currency news (rule 2 of the morning skip check) gives up profitable bids. Busy US news days, a rough
   yesterday, or recent losses don't predict crypto losses either.
4. **The real pattern: the New York day change for currency pairs.** Pair rounds closing at 21:00-22:30 UTC
   (5 pm New York, when banks roll positions and prices get thin; 22:00-23:30 Stockholm in winter) flip about
   3 times as often:
   - Dukascopy 2026, Jan-Jun: 23 per 1,000 (1,211 bids). Jul-Dec: 29 per 1,000 (1,100 bids). Rest of the day 7-8.
   - Kalshi's own prices Oct-Nov: 204 bids, 6 lost (1 in 34), -$10.88 at $10 bids, while every other hour made money.
   - Real fx bot so far: 5 bids there, 0 lost (too few to say).
   - Gold and silver: Dukascopy shows the same hours rough, but Kalshi's own metal prices lost 0 of ~80 bids there
     (metals pause 22:00-23:00 UTC), so metals are left alone.
   Found by looking at 24 hours, but it held in both halves of the year and on Kalshi's own prices, and there is a
   plain reason for it.
5. **Trend direction doesn't help.** Bidding with or against the last 3-6 hours' move: no steady difference for
   pairs or metals. For crypto, bids WITH a strong trend flip a bit more (8-9 vs 6 per 1,000), still under breakeven.
6. **Crypto by hour:** the 00:00 UTC round (1.6x) and 20:00-22:00 UTC (1.3-1.5x, the US stock close) are a bit rougher,
   but still well under the 30 per 1,000 a 97c bid can afford. No change.

## What it changes

- **Proposed (needs Jan's "merge it"):** the real FX bot stops bidding on currency pairs for rounds closing
  21:00-22:30 UTC (poly-live-logs, `kalshi_fx.rollover`, `KFX_ROLLOVER_SKIP=0` undoes it). Rough guess at $5 bids:
  saves about $3 a month, but takes away a slot where 1 in 30-40 bids lose.
- **Suggested for the morning check:** drop the "own-currency news = skip the pair all day" part; keep the jumpy-day
  part. Jan's call (changing the rule resets the check's scorecard).
- Side note: `seasonal.py` (PR 320) uses rounds that start one minute late (:01, :16...). Its relative findings are
  unchanged by that, but the fix is `first + 60` instead of `first + 61`.

## Ceiling (rough guess)

- Most it can make: it saves money rather than makes it, about $3 a month at $5 pair bids.
- Money needed: none extra.
- Where it stops growing: scales with bid size (at $20 bids, about $12 a month).
- Bad day: none. It only removes about 6 pair bids a day.

## Full tables (`python3 newsfx.py`)

news: 9,595 events, 2,613 high impact

## crypto (BTCUSDT, ETHUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, BNBUSDT)

### Time since the newest big (high-impact) news for that market

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| news lands after the bid, before the close | 1,109 | 27 | 24.3 | 3.84x |
| 5-15 min after | 1,243 | 14 | 11.3 | 1.78x |
| 15-30 min after | 961 | 6 | 6.2 | 0.98x |
| 30-60 min after | 1,774 | 3 | 1.7 | 0.27x |
| 1-2 hours after | 3,823 | 24 | 6.3 | 0.99x |
| 2-4 hours after | 6,887 | 36 | 5.2 | 0.82x |
| no big news in 4 hours | 202,049 | 1272 | 6.3 | 0.99x |
| all | 217,861 | 1382 | 6.3 | 1.00x |

### News within the hour: which kind

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| US prices (CPI / PCE / PPI) | 639 | 14 | 21.9 | 2.24x |
| US retail sales | 321 | 6 | 18.7 | 1.91x |
| US GDP | 222 | 4 | 18.0 | 1.84x |
| Fed rate decision / statement | 296 | 3 | 10.1 | 1.03x |
| Other US | 1,713 | 15 | 8.8 | 0.89x |
| US jobs (payrolls, unemployment) | 368 | 3 | 8.2 | 0.83x |
| Fed chair / Fed speakers | 422 | 3 | 7.1 | 0.73x |
| US ISM / PMI | 1,121 | 2 | 1.8 | 0.18x |
| all | 5,102 | 50 | 9.8 | 1.00x |

### By hour (UTC) of the close

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| 0 | 9,585 | 97 | 10.1 | 1.60x |
| 1 | 9,300 | 57 | 6.1 | 0.97x |
| 2 | 8,898 | 47 | 5.3 | 0.83x |
| 3 | 9,009 | 47 | 5.2 | 0.82x |
| 4 | 9,144 | 57 | 6.2 | 0.98x |
| 5 | 9,295 | 63 | 6.8 | 1.07x |
| 6 | 9,480 | 59 | 6.2 | 0.98x |
| 7 | 9,287 | 55 | 5.9 | 0.93x |
| 8 | 9,280 | 55 | 5.9 | 0.93x |
| 9 | 8,987 | 46 | 5.1 | 0.81x |
| 10 | 8,739 | 36 | 4.1 | 0.65x |
| 11 | 8,937 | 49 | 5.5 | 0.86x |
| 12 | 9,259 | 78 | 8.4 | 1.33x |
| 13 | 9,366 | 68 | 7.3 | 1.14x |
| 14 | 9,385 | 84 | 9.0 | 1.41x |
| 15 | 8,864 | 32 | 3.6 | 0.57x |
| 16 | 8,588 | 50 | 5.8 | 0.92x |
| 17 | 9,104 | 45 | 4.9 | 0.78x |
| 18 | 8,717 | 34 | 3.9 | 0.61x |
| 19 | 8,813 | 36 | 4.1 | 0.64x |
| 20 | 8,794 | 73 | 8.3 | 1.31x |
| 21 | 9,061 | 88 | 9.7 | 1.53x |
| 22 | 9,116 | 70 | 7.7 | 1.21x |
| 23 | 8,853 | 56 | 6.3 | 1.00x |
| all | 217,861 | 1382 | 6.3 | 1.00x |

### By weekday

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| Mon | 31,079 | 167 | 5.4 | 0.85x |
| Tue | 30,846 | 188 | 6.1 | 0.96x |
| Wed | 31,516 | 165 | 5.2 | 0.83x |
| Thu | 31,322 | 194 | 6.2 | 0.98x |
| Fri | 31,094 | 231 | 7.4 | 1.17x |
| Sat | 30,670 | 253 | 8.2 | 1.30x |
| Sun | 31,334 | 184 | 5.9 | 0.93x |
| all | 217,861 | 1382 | 6.3 | 1.00x |

### By cushion at the bid

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| 2.2 | 28,848 | 270 | 9.4 | 1.48x |
| 2.4 | 51,587 | 473 | 9.2 | 1.45x |
| 2.6 | 39,402 | 240 | 6.1 | 0.96x |
| 2.8 | 29,157 | 140 | 4.8 | 0.76x |
| 3.0 | 21,015 | 98 | 4.7 | 0.74x |
| 3.2 | 14,702 | 68 | 4.6 | 0.73x |
| 3.4 | 10,003 | 37 | 3.7 | 0.58x |
| 3.6 | 23,147 | 56 | 2.4 | 0.38x |
| all | 217,861 | 1382 | 6.3 | 1.00x |

## currency pairs (EURUSD, GBPUSD, USDJPY, USDCAD, AUDUSD)

### Time since the newest big (high-impact) news for that market

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| news lands after the bid, before the close | 380 | 14 | 36.8 | 4.22x |
| 5-15 min after | 527 | 5 | 9.5 | 1.09x |
| 15-30 min after | 333 | 0 | 0.0 | 0.00x |
| 30-60 min after | 561 | 4 | 7.1 | 0.82x |
| 1-2 hours after | 1,159 | 4 | 3.5 | 0.40x |
| 2-4 hours after | 2,148 | 12 | 5.6 | 0.64x |
| no big news in 4 hours | 30,153 | 269 | 8.9 | 1.02x |
| all | 35,263 | 308 | 8.7 | 1.00x |

### News within the hour: which kind

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| Fed rate decision / statement | 76 | 3 | 39.5 | 3.09x |
| Fed chair / Fed speakers | 82 | 3 | 36.6 | 2.87x |
| US prices (CPI / PCE / PPI) | 191 | 5 | 26.2 | 2.05x |
| Central bank decision (non-US) | 251 | 4 | 15.9 | 1.25x |
| Other US | 328 | 4 | 12.2 | 0.96x |
| US ISM / PMI | 283 | 3 | 10.6 | 0.83x |
| US retail sales | 96 | 1 | 10.4 | 0.82x |
| Prices (non-US) | 109 | 0 | 0.0 | 0.00x |
| Other non-US | 199 | 0 | 0.0 | 0.00x |
| US jobs (payrolls, unemployment) | 88 | 0 | 0.0 | 0.00x |
| all | 1,803 | 23 | 12.8 | 1.00x |

### By hour (UTC) of the close

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| 0 | 1,705 | 19 | 11.1 | 1.28x |
| 1 | 1,599 | 13 | 8.1 | 0.93x |
| 2 | 1,428 | 3 | 2.1 | 0.24x |
| 3 | 1,461 | 7 | 4.8 | 0.55x |
| 4 | 1,411 | 9 | 6.4 | 0.73x |
| 5 | 1,643 | 18 | 11.0 | 1.25x |
| 6 | 1,915 | 14 | 7.3 | 0.84x |
| 7 | 1,679 | 22 | 13.1 | 1.50x |
| 8 | 1,561 | 12 | 7.7 | 0.88x |
| 9 | 1,351 | 10 | 7.4 | 0.85x |
| 10 | 1,371 | 6 | 4.4 | 0.50x |
| 11 | 1,578 | 18 | 11.4 | 1.31x |
| 12 | 1,823 | 13 | 7.1 | 0.82x |
| 13 | 1,555 | 7 | 4.5 | 0.52x |
| 14 | 1,491 | 14 | 9.4 | 1.08x |
| 15 | 1,458 | 7 | 4.8 | 0.55x |
| 16 | 1,296 | 3 | 2.3 | 0.27x |
| 17 | 1,312 | 9 | 6.9 | 0.79x |
| 18 | 1,408 | 8 | 5.7 | 0.65x |
| 19 | 1,373 | 7 | 5.1 | 0.58x |
| 20 | 1,263 | 13 | 10.3 | 1.18x |
| 21 | 1,315 | 36 | 27.4 | 3.13x |
| 22 | 996 | 24 | 24.1 | 2.76x |
| 23 | 1,271 | 16 | 12.6 | 1.44x |
| all | 35,263 | 308 | 8.7 | 1.00x |

### By weekday

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| Mon | 6,998 | 45 | 6.4 | 0.74x |
| Tue | 7,042 | 63 | 8.9 | 1.02x |
| Wed | 7,161 | 70 | 9.8 | 1.12x |
| Thu | 6,964 | 59 | 8.5 | 0.97x |
| Fri | 6,424 | 67 | 10.4 | 1.19x |
| Sun | 674 | 4 | 5.9 | 0.68x |
| all | 35,263 | 308 | 8.7 | 1.00x |

### By cushion at the bid

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| 2.2 | 5,254 | 80 | 15.2 | 1.74x |
| 2.4 | 9,137 | 94 | 10.3 | 1.18x |
| 2.6 | 6,715 | 57 | 8.5 | 0.97x |
| 2.8 | 4,726 | 30 | 6.3 | 0.73x |
| 3.0 | 3,219 | 19 | 5.9 | 0.68x |
| 3.2 | 2,092 | 13 | 6.2 | 0.71x |
| 3.4 | 1,367 | 2 | 1.5 | 0.17x |
| 3.6 | 2,753 | 13 | 4.7 | 0.54x |
| all | 35,263 | 308 | 8.7 | 1.00x |

## gold + silver (Gold, Silver)

### Time since the newest big (high-impact) news for that market

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| news lands after the bid, before the close | 280 | 4 | 14.3 | 1.71x |
| 5-15 min after | 327 | 2 | 6.1 | 0.73x |
| 15-30 min after | 233 | 1 | 4.3 | 0.51x |
| 30-60 min after | 391 | 4 | 10.2 | 1.23x |
| 1-2 hours after | 811 | 4 | 4.9 | 0.59x |
| 2-4 hours after | 1,501 | 6 | 4.0 | 0.48x |
| no big news in 4 hours | 23,908 | 208 | 8.7 | 1.04x |
| all | 27,453 | 229 | 8.3 | 1.00x |

### News within the hour: which kind

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| Fed chair / Fed speakers | 81 | 3 | 37.0 | 4.15x |
| US prices (CPI / PCE / PPI) | 125 | 3 | 24.0 | 2.69x |
| US retail sales | 58 | 1 | 17.2 | 1.93x |
| Other US | 338 | 2 | 5.9 | 0.66x |
| US ISM / PMI | 203 | 1 | 4.9 | 0.55x |
| Other non-US | 212 | 0 | 0.0 | 0.00x |
| Fed rate decision / statement | 54 | 0 | 0.0 | 0.00x |
| US jobs (payrolls, unemployment) | 67 | 0 | 0.0 | 0.00x |
| all | 1,233 | 11 | 8.9 | 1.00x |

### By hour (UTC) of the close

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| 0 | 1,292 | 6 | 4.6 | 0.56x |
| 1 | 1,471 | 14 | 9.5 | 1.14x |
| 2 | 1,066 | 4 | 3.8 | 0.45x |
| 3 | 1,138 | 4 | 3.5 | 0.42x |
| 4 | 1,015 | 7 | 6.9 | 0.83x |
| 5 | 1,496 | 23 | 15.4 | 1.84x |
| 6 | 1,221 | 11 | 9.0 | 1.08x |
| 7 | 1,195 | 5 | 4.2 | 0.50x |
| 8 | 1,227 | 10 | 8.1 | 0.98x |
| 9 | 1,096 | 8 | 7.3 | 0.88x |
| 10 | 1,158 | 10 | 8.6 | 1.04x |
| 11 | 1,170 | 7 | 6.0 | 0.72x |
| 12 | 1,434 | 18 | 12.6 | 1.50x |
| 13 | 1,392 | 12 | 8.6 | 1.03x |
| 14 | 1,261 | 9 | 7.1 | 0.86x |
| 15 | 1,053 | 2 | 1.9 | 0.23x |
| 16 | 996 | 1 | 1.0 | 0.12x |
| 17 | 1,076 | 3 | 2.8 | 0.33x |
| 18 | 1,106 | 6 | 5.4 | 0.65x |
| 19 | 1,171 | 9 | 7.7 | 0.92x |
| 20 | 998 | 3 | 3.0 | 0.36x |
| 21 | 435 | 9 | 20.7 | 2.48x |
| 22 | 839 | 19 | 22.6 | 2.71x |
| 23 | 1,147 | 29 | 25.3 | 3.03x |
| all | 27,453 | 229 | 8.3 | 1.00x |

### By weekday

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| Mon | 5,562 | 43 | 7.7 | 0.93x |
| Tue | 5,568 | 40 | 7.2 | 0.86x |
| Wed | 5,554 | 54 | 9.7 | 1.17x |
| Thu | 5,628 | 47 | 8.4 | 1.00x |
| Fri | 4,823 | 39 | 8.1 | 0.97x |
| Sun | 318 | 6 | 18.9 | 2.26x |
| all | 27,453 | 229 | 8.3 | 1.00x |

### By cushion at the bid

| | signals | flips | per 1,000 | vs usual |
|---|---|---|---|---|
| 2.2 | 3,938 | 37 | 9.4 | 1.13x |
| 2.4 | 7,112 | 78 | 11.0 | 1.31x |
| 2.6 | 5,176 | 48 | 9.3 | 1.11x |
| 2.8 | 3,641 | 29 | 8.0 | 0.95x |
| 3.0 | 2,400 | 13 | 5.4 | 0.65x |
| 3.2 | 1,657 | 3 | 1.8 | 0.22x |
| 3.4 | 1,078 | 4 | 3.7 | 0.44x |
| 3.6 | 2,451 | 17 | 6.9 | 0.83x |
| all | 27,453 | 229 | 8.3 | 1.00x |
