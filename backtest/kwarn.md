# Can a warning from several exchanges save the Kalshi bid from its rare losses?

Generated 2026-12-02T19:08Z. Paper only. Code: `kwarn.py`. Jan (2 Dec): "research a prediction algorithm to see if we could build one that actually helps. Test however much you want."

**Short answer: no.** We could build the warning, and it does see danger: when a coin has just jumped, a late flip is about twice as likely as the cushion alone says. But Kalshi's traders see the same thing, so the price of the safe side is already lower at those moments and a win pays more. Skipping the 'dangerous' bids throws away as much in wins as it saves in losses. In the sealed November test the best model skipped 1 bid in 10 and caught none of the 5 losses. Pulling a waiting bid does not work either, because the bid is filled within about a second, long before the price turns. Selling a filled bet when it drops is never better than holding. Two independent checkers (one tried about 16,000 skip rules, one hunted for bugs) came to the same answer. **What it changes: nothing in the real bot.**

## What was tested

- **History:** 16 Jul to 24 Nov 2026, all 7 coins, 87,000 windows. By the second: Kalshi's own settle number, Binance spot (price, volume, who started each trade), Binance futures (the same, from every trade), plus the options fear index (Deribit DVOL, by the minute) and futures open interest (5 minutes).
- **The table:** every 15 seconds from 5.5 minutes to 45 seconds left, 1.74 million looks, about 70 readings each, all as they stood one second before the look.
- **Readings, in groups:** the cushion measured five ways; how jumpy the last 10 s to 15 min were against the last hour; the biggest single-second jumps; the coin's own move and Bitcoin's move in the last 5-180 s; buyers against sellers on spot and futures; trading bursts; futures moving before spot; the other coins in the same round; the New York clock, weekday and minute of the hour; the fear index against real moves; open interest.
- **Not tested:** Coinbase, Kraken and Bitstamp order books by the second (no free history exists; they are what Kalshi's number is made of, and we have that number itself), Bybit and OKX (their trade files download fine, but Binance futures already lead every other exchange and showed nothing), and the new currency and metal windows (no outside second-by-second prices).

## 1. Do the readings change the odds of a late flip? Yes, the 'how jumpy is it right now' ones do

Every look with a cushion of 2.3 to 4 and 1-5 minutes left: 74,611 looks, 240 flips (1 in 311). Each reading is cut into fifths, low to high. 1.00 = as many flips as the cushion alone predicts; 2.00 = twice as many.

| Reading | Lowest fifth | 2nd | 3rd | 4th | Highest fifth |
|---|---|---|---|---|---|
| biggest 1-second jump of the last 10 minutes | 0.18 | 0.56 | 0.95 | 0.88 | 2.27 |
| options fear index against the coin's real moves | 0.82 | 0.35 | 0.57 | 1.04 | 2.20 |
| Bitcoin's biggest 1-second jump of the last 5 minutes | 0.38 | 0.64 | 0.85 | 1.01 | 1.95 |
| last 5 minutes jumpier than the last hour | 0.75 | 0.53 | 0.64 | 0.93 | 1.86 |
| last minute jumpier than the last hour | 1.25 | 0.38 | 0.69 | 0.76 | 1.78 |
| trading busier than usual (5 minutes, spot) | 0.44 | 0.61 | 0.90 | 1.10 | 1.68 |
| futures trading busier than usual (1 minute) | 0.76 | 0.54 | 0.81 | 1.04 | 1.72 |
| the coin's usual move (last hour) | 2.19 | 1.00 | 0.62 | 0.38 | 0.80 |
| minute of the hour | 1.01 | 1.41 | 1.18 | 0.82 | 0.47 |
| New York time of day | 1.02 | 1.17 | 0.81 | 0.59 | 1.42 |
| how many other coins lean the same way | 1.70 | 1.07 | - | - | 0.87 |
| buyers against sellers, spot, last minute | 0.90 | 1.16 | 0.91 | 0.93 | 1.11 |
| buyers against sellers, futures, last minute | 1.07 | 0.95 | 0.88 | 0.94 | 1.25 |
| futures moving before spot, last 30 s | 1.33 | 0.84 | 1.10 | 1.04 | 0.77 |
| the coin's own move, last 15 s | 1.23 | 0.96 | 1.07 | 0.77 | 0.96 |
| Bitcoin's move, last 15 s | 1.25 | 0.95 | 1.18 | 0.73 | 0.89 |
| open interest change, 15 minutes | 0.63 | 1.10 | 1.32 | 1.08 | 0.89 |

## 2. But Kalshi's price already knows: on the bot's own bids every fifth earns about the same

The bot's rule (cushion 2.3) on the minute history, 2026-07-16 to 2026-11-24: 7,134 filled bids, 37 lost, +$577.89 at $10 a bid (+$0.81 per $100). Each cell: lost bids / profit per bid in cents / average price paid. When a reading says 'danger', the price is lower, so a win pays more.

**The bot's rule (cushion 2.3)**

| Reading | Lowest fifth | 2nd | 3rd | 4th | Highest fifth |
|---|---|---|---|---|---|
| biggest 1-second jump of the last 10 minutes | 4 / +7.5c / 99.0c | 11 / +4.8c / 98.8c | 3 / +10.9c / 98.7c | 10 / +7.4c / 98.6c | 9 / +10.0c / 98.4c |
| Bitcoin's biggest 1-second jump of the last 5 minutes | 4 / +8.6c / 98.9c | 10 / +5.3c / 98.8c | 10 / +6.2c / 98.7c | 7 / +9.0c / 98.6c | 6 / +11.5c / 98.5c |
| options fear index against the coin's real moves | 11 / +4.4c / 98.8c | 2 / +10.4c / 98.8c | 3 / +10.4c / 98.8c | 7 / +9.0c / 98.6c | 14 / +6.3c / 98.4c |
| last 5 minutes jumpier than the last hour | 9 / +5.4c / 98.8c | 7 / +7.7c / 98.8c | 2 / +12.2c / 98.7c | 10 / +7.0c / 98.6c | 9 / +8.2c / 98.6c |
| trading busier than usual (5 minutes, spot) | 5 / +8.7c / 98.8c | 6 / +8.8c / 98.7c | 8 / +8.0c / 98.7c | 9 / +7.7c / 98.6c | 9 / +7.3c / 98.6c |
| futures trading busier than usual (1 minute) | 5 / +9.4c / 98.7c | 7 / +8.2c / 98.7c | 9 / +7.1c / 98.7c | 8 / +7.8c / 98.7c | 8 / +7.9c / 98.7c |
| buyers against sellers, spot, last minute | 5 / +10.0c / 98.7c | 10 / +6.2c / 98.7c | 4 / +10.2c / 98.7c | 11 / +5.8c / 98.7c | 7 / +8.3c / 98.7c |
| futures moving before spot, last 30 s | 6 / +10.0c / 98.6c | 9 / +6.2c / 98.8c | 11 / +6.0c / 98.6c | 7 / +7.4c / 98.8c | 4 / +10.9c / 98.6c |
| New York time of day | 10 / +6.7c / 98.6c | 10 / +5.0c / 98.8c | 7 / +7.5c / 98.8c | 2 / +12.2c / 98.7c | 8 / +8.9c / 98.6c |

**A softer bar (cushion 1.5), more bids and more losses to look at**

| Reading | Lowest fifth | 2nd | 3rd | 4th | Highest fifth |
|---|---|---|---|---|---|
| biggest 1-second jump of the last 10 minutes | 33 / +7.4c / 98.3c | 42 / +6.7c / 98.2c | 46 / +6.1c / 98.1c | 45 / +7.3c / 98.0c | 47 / +7.6c / 97.9c |
| Bitcoin's biggest 1-second jump of the last 5 minutes | 36 / +7.9c / 98.2c | 44 / +6.0c / 98.2c | 50 / +5.1c / 98.1c | 35 / +9.3c / 98.1c | 48 / +6.8c / 98.0c |
| options fear index against the coin's real moves | 38 / +6.5c / 98.3c | 36 / +8.0c / 98.2c | 42 / +6.6c / 98.2c | 50 / +5.8c / 98.0c | 47 / +8.1c / 97.9c |
| last 5 minutes jumpier than the last hour | 38 / +7.2c / 98.2c | 47 / +6.2c / 98.1c | 41 / +8.2c / 98.1c | 46 / +6.5c / 98.1c | 41 / +7.0c / 98.2c |
| trading busier than usual (5 minutes, spot) | 45 / +6.1c / 98.1c | 37 / +8.7c / 98.1c | 37 / +9.5c / 98.0c | 47 / +6.0c / 98.1c | 47 / +4.8c / 98.2c |
| futures trading busier than usual (1 minute) | 29 / +11.8c / 98.0c | 38 / +9.0c / 98.1c | 46 / +6.5c / 98.1c | 54 / +3.2c / 98.2c | 46 / +4.7c / 98.2c |
| buyers against sellers, spot, last minute | 44 / +7.4c / 98.0c | 43 / +6.9c / 98.1c | 31 / +9.9c / 98.2c | 52 / +4.1c / 98.1c | 43 / +6.8c / 98.1c |
| futures moving before spot, last 30 s | 48 / +6.5c / 98.0c | 42 / +6.5c / 98.2c | 45 / +7.0c / 98.1c | 41 / +6.4c / 98.2c | 37 / +8.7c / 98.1c |
| New York time of day | 41 / +8.0c / 98.1c | 49 / +4.5c / 98.2c | 39 / +6.8c / 98.2c | 46 / +6.7c / 98.1c | 38 / +9.1c / 98.0c |

## 3. A model that weighs everything together: skipping its 'riskiest' bids loses money

A tree model (LightGBM) learns 'will this bid lose?' from every filled bid before a month, then scores that month's bids. Each row gives it more to look at. Then the bot's own bids are ranked by the model and the riskiest 5, 10 or 20 in 100 are skipped. November was not looked at until every choice was made. $10 bids.

| What the model may look at | Month | Bids | Lost | No skipping | Skip 5 in 100 | Skip 10 in 100 | Skip 20 in 100 |
|---|---|---|---|---|---|---|---|
| What the bot knows today (Kalshi's price, the cushion, minutes left, coin) | September | 2,207 | 15 | +$191.20 | +$190.41 (11 lost) | +$167.37 (10 lost) | +$111.41 (10 lost) |
| What the bot knows today (Kalshi's price, the cushion, minutes left, coin) | October | 1,622 | 4 | +$132.44 | +$137.86 (1 lost) | +$120.75 (1 lost) | +$102.25 (0 lost) |
| What the bot knows today (Kalshi's price, the cushion, minutes left, coin) | November on (sealed until the end) | 1,095 | 5 | +$44.37 | +$29.65 (5 lost) | +$21.23 (5 lost) | +$5.60 (5 lost) |
| + Kalshi's own number and how the price got here | September | 2,207 | 15 | +$191.20 | +$173.01 (13 lost) | +$171.40 (10 lost) | +$138.25 (8 lost) |
| + Kalshi's own number and how the price got here | October | 1,622 | 4 | +$132.44 | +$117.87 (3 lost) | +$111.34 (2 lost) | +$94.37 (1 lost) |
| + Kalshi's own number and how the price got here | November on (sealed until the end) | 1,095 | 5 | +$44.37 | +$30.35 (5 lost) | +$20.89 (5 lost) | +$15.47 (4 lost) |
| + jumpiness of the last seconds and minutes | September | 2,207 | 15 | +$191.20 | +$156.52 (15 lost) | +$146.10 (13 lost) | +$124.12 (10 lost) |
| + jumpiness of the last seconds and minutes | October | 1,622 | 4 | +$132.44 | +$118.58 (3 lost) | +$110.74 (2 lost) | +$94.06 (1 lost) |
| + jumpiness of the last seconds and minutes | November on (sealed until the end) | 1,095 | 5 | +$44.37 | +$30.62 (5 lost) | +$20.51 (5 lost) | +$5.41 (5 lost) |
| + the clock and the options fear index | September | 2,207 | 15 | +$191.20 | +$157.26 (15 lost) | +$145.86 (13 lost) | +$135.09 (9 lost) |
| + the clock and the options fear index | October | 1,622 | 4 | +$132.44 | +$127.89 (2 lost) | +$111.08 (2 lost) | +$104.16 (0 lost) |
| + the clock and the options fear index | November on (sealed until the end) | 1,095 | 5 | +$44.37 | +$30.61 (5 lost) | +$20.55 (5 lost) | +$5.01 (5 lost) |
| + the other coins and Bitcoin as a lead | September | 2,207 | 15 | +$191.20 | +$157.20 (15 lost) | +$167.22 (11 lost) | +$136.63 (9 lost) |
| + the other coins and Bitcoin as a lead | October | 1,622 | 4 | +$132.44 | +$129.23 (2 lost) | +$121.20 (1 lost) | +$94.32 (1 lost) |
| + the other coins and Bitcoin as a lead | November on (sealed until the end) | 1,095 | 5 | +$44.37 | +$30.38 (5 lost) | +$20.48 (5 lost) | +$5.20 (5 lost) |
| + who is buying and selling, futures against spot, open interest (everything) | September | 2,207 | 15 | +$191.20 | +$157.26 (15 lost) | +$148.51 (13 lost) | +$119.06 (11 lost) |
| + who is buying and selling, futures against spot, open interest (everything) | October | 1,622 | 4 | +$132.44 | +$128.89 (2 lost) | +$112.79 (2 lost) | +$96.31 (1 lost) |
| + who is buying and selling, futures against spot, open interest (everything) | November on (sealed until the end) | 1,095 | 5 | +$44.37 | +$30.45 (5 lost) | +$20.90 (5 lost) | +$5.31 (5 lost) |

## 4. Letting the model pick the bids instead: no better than a plain cushion bar

Same models, but now they choose from every bid the plain rule could make (bid when the model's own odds say the bid is worth it). September to the end, $10 bids.

| Rule | Bids | Lost | Total | Per $100 | Worst day |
|---|---|---|---|---|---|
| No check at all (kc_maker) | 25,093 | 523 | +$564.44 | +$0.22 | -$69.64 |
| Cushion 1.5 (kc_maker_mid's kind) | 12,178 | 145 | +$767.59 | +$0.63 | -$19.35 |
| Cushion 2.0 | 6,540 | 46 | +$450.86 | +$0.69 | -$24.47 |
| The real bot's rule (2.3) | 4,924 | 24 | +$368.01 | +$0.75 | -$26.95 |
| Model on what the bot knows: bid when it expects more than 0.0c a share | 19,006 | 365 | +$668.64 | +$0.35 | -$59.39 |
| Model on what the bot knows: bid when it expects more than 0.4c a share | 12,519 | 285 | +$451.67 | +$0.36 | -$50.24 |
| Model on what the bot knows: bid when it expects more than 0.8c a share | 6,693 | 176 | +$339.79 | +$0.51 | -$52.14 |
| Model on everything: bid when it expects more than 0.0c a share | 19,168 | 381 | +$698.88 | +$0.36 | -$90.36 |
| Model on everything: bid when it expects more than 0.4c a share | 14,198 | 315 | +$687.72 | +$0.48 | -$89.46 |
| Model on everything: bid when it expects more than 0.8c a share | 9,821 | 245 | +$563.94 | +$0.57 | -$51.27 |

## 5. Selling a filled bet when its price drops: never better than holding

The bot's rule, every filled bid. If at a later minute our side's price is under the line, sell at the best buy price shown (with Kalshi's fee). Kind to the idea: it sells at the price seen, with no slip.

| Sell when our side drops under | Total at $10 bids | Sold | Of those, would have won | Would have lost |
|---|---|---|---|---|
| never (hold to the end) | +$577.89 | 0 | - | - |
| 90c | +$506.20 | 123 | 91 | 32 |
| 80c | +$543.58 | 69 | 40 | 29 |
| 70c | +$544.86 | 56 | 29 | 27 |
| 60c | +$562.78 | 42 | 16 | 26 |
| 50c | +$571.37 | 33 | 10 | 23 |
| 30c | +$579.33 | 19 | 2 | 17 |

## 7. The real bot's own lost bids

Real money so far: 1,554 filled bids, 4 lost, +$32.21 (+$0.50 per $100). For each lost bid: where the three best 'danger' readings stood among all the looks with a cushion of 2.3+ (100 = the most dangerous).

| Lost bid | Minutes left | Price | Biggest jump, last 10 min | Jumpier than the last hour (5 min) | Bitcoin's biggest jump, 5 min |
|---|---|---|---|---|---|
| HYPE 11-22 21:10 UTC | 5.0 | 96.2c | 70 | 52 | 86 |
| HYPE 11-22 21:27 UTC | 2.97 | 99.0c | 32 | 36 | 36 |
| DOGE 11-23 08:10 UTC | 4.82 | 97.9c | 56 | 22 | 83 |
| ETH 11-25 11:58 UTC | 1.49 | 99.8c | not in the history yet | | |

## 8. Two independent checkers

- **'Try to beat it'** (July to October only): about 16,600 versions. Single readings with a cut-off (2,880), hand-made flags and pairs of flags (data-release times, top of the hour, weekday, coin, falling bid, round danger, Bitcoin jump, jump and volume bursts, strike crossings; 12,988), and models. One skip rule survived both halves ('skip weekday windows closing 09:30-10:00 New York', +$7), and it is noise: three of its four early losses are one morning. The only thing that made more dollars was bidding more often with the same cushion (checking again every minute), which the real bot already does by looking every 15 seconds.
- **Bug hunt:** rebuilt 368 random rows from the raw files, all matched. Clocks line up to the second, Kalshi's number reproduces every result on the 6 coins checked, no reading peeks ahead. One real bug: the open-interest readings were scrambled (fixed, re-run, still nothing). The test can see real signal: the jump reading doubles the flip odds in both builds.

## 9. What the pros use, and why it does not help us here

- Kalshi settles on a CF Benchmarks index built from the order books of Coinbase, Kraken, Bitstamp, Gemini, LMAX and a few more. No Binance, no futures.
- Binance futures lead the other exchanges by about 0.3 to 2 seconds. Nothing leads by more today. Our bid is filled in about a second, so a 1-second head start can't save it.
- 'Who is buying' signals (order flow, book imbalance) work for a tenth of a second and are gone by 30 seconds. Our tables agree: every fifth looks the same.
- What does predict minutes ahead is jumpiness: jumps come in bunches, and some clock times are wild (US data at 08:30 New York, the Fed at 14:00). True in our data too, but it is exactly what Kalshi's price already carries.
- Funding rates, open interest and liquidation counts warn hours ahead at best, not minutes.
- Sources: CF Benchmarks methodology (docs.cfbenchmarks.com), Alexander et al. 2026 on price discovery, arXiv 2607.09426 and 2109.12142 on clock effects, arXiv 2607.27070 on cascades.

## 10. What it would change

- **Real bot: nothing.** No skip, no pull, no bail-out.
- **Ceiling of the idea:** $0 a day. A perfect warning would be worth about 40 cents of every dollar the bot makes (losses eat that much), but no reading gets any of it after the price is counted.
- **One old finding showed up again:** a softer cushion bar (1.5 instead of 2.3) made about twice the dollars on this history with a similar worst day. That is `kc_maker_mid`'s test (26 Nov), already running on paper. Not a new result and not part of this yes/no.
- **The speed box is not needed for this.** Its last upload was 2 Dec 05:44 UTC, so it may have stopped on its own.

## Exam line

- The bot's rule with the model's riskiest 1 in 10 skipped: {"id": "kc_maker_safe_usd_minus_the_warning_model_s_riskiest_1_in_10", "name": "kc_maker_safe_usd minus the warning model's riskiest 1 in 10 (kwarn)", "bets": 4431, "tries": 16700, "luck_tries": 17046, "src": "kwarn.py report", "note": "2 Dec, late-swing warning from several exchanges. Sep-24 Nov: +$287.78 with the skip against +$368.01 without (19 vs 24 lost). The skip costs money: dropped, the plain rule stays.", "groups": 4431, "events": 4431, "days": 85, "bunched": false, "staked": 44310.0, 
