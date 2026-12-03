# Can a warning from several exchanges save the Kalshi bid from its rare losses?

Generated 2026-12-02T19:53Z. Paper only. Code: `kwarn.py`. Jan (2 Dec): "research a prediction algorithm to see if we could build one that actually helps. Test however much you want."

**Short answer: no.** We could build the warning, and it does see danger: when a coin has just jumped, a late flip is about twice as likely as the cushion alone says. But Kalshi's traders see the same thing, so the price of the safe side is already lower at those moments and a win pays more. Skipping the 'dangerous' bids throws away as much in wins as it saves in losses. In the sealed November test the best model skipped 1 bid in 10 and caught none of the 5 losses. Pulling a waiting bid does not work either, because the bid is filled within a few seconds, long before the price turns. Selling a filled bet when it drops is never better than holding. Two independent checkers (one tried about 16,000 skip rules, one hunted for bugs) came to the same answer. **What it changes: nothing in the real bot.**

## What was tested

- **History:** 13 Jul to 2 Dec 2026, all 7 coins, 94,000 windows. By the second: Kalshi's own settle number, Binance spot (price, volume, who started each trade), Binance futures (the same, from every trade), plus the options fear index (Deribit DVOL, by the minute) and futures open interest (5 minutes).
- **The table:** every 15 seconds from 5.5 minutes to 45 seconds left, 1.88 million looks, about 70 readings each, all as they stood one second before the look.
- **Readings, in groups:** the cushion measured five ways; how jumpy the last 10 s to 15 min were against the last hour; the biggest single-second jumps; the coin's own move and Bitcoin's move in the last 5-180 s; buyers against sellers on spot and futures; trading bursts; futures moving before spot; the other coins in the same round; the New York clock, weekday and minute of the hour; the fear index against real moves; open interest.
- **Not tested:** Coinbase, Kraken and Bitstamp order books by the second (no free history exists; they are what Kalshi's number is made of, and we have that number itself), Bybit and OKX (their trade files download fine, but Binance futures already lead every other exchange and showed nothing), and the new currency and metal windows (no outside second-by-second prices).

## 1. Do the readings change the odds of a late flip? Yes, the 'how jumpy is it right now' ones do

Every look with a cushion of 2.3 to 4 and 1-5 minutes left: 79,361 looks, 247 flips (1 in 321). Each reading is cut into fifths, low to high. 1.00 = as many flips as the cushion alone predicts; 2.00 = twice as many.

| Reading | Lowest fifth | 2nd | 3rd | 4th | Highest fifth |
|---|---|---|---|---|---|
| biggest 1-second jump of the last 10 minutes | 0.18 | 0.62 | 0.93 | 0.85 | 2.28 |
| options fear index against the coin's real moves | 0.80 | 0.34 | 0.65 | 1.01 | 2.18 |
| Bitcoin's biggest 1-second jump of the last 5 minutes | 0.44 | 0.62 | 0.83 | 1.03 | 1.93 |
| last 5 minutes jumpier than the last hour | 0.73 | 0.52 | 0.70 | 0.92 | 1.85 |
| last minute jumpier than the last hour | 1.22 | 0.40 | 0.67 | 0.78 | 1.80 |
| trading busier than usual (5 minutes, spot) | 0.41 | 0.70 | 0.89 | 1.07 | 1.68 |
| futures trading busier than usual (1 minute) | 0.73 | 0.57 | 0.79 | 1.07 | 1.70 |
| the coin's usual move (last hour) | 2.20 | 0.97 | 0.69 | 0.35 | 0.77 |
| minute of the hour | 1.03 | 1.39 | 1.17 | 0.84 | 0.48 |
| New York time of day | 0.99 | 1.17 | 0.77 | 0.59 | 1.47 |
| how many other coins lean the same way | 1.71 | 1.07 | - | - | 0.87 |
| buyers against sellers, spot, last minute | 0.89 | 1.12 | 0.94 | 0.92 | 1.12 |
| buyers against sellers, futures, last minute | 1.11 | 0.90 | 0.86 | 0.97 | 1.26 |
| futures moving before spot, last 30 s | 1.35 | 0.82 | 1.09 | 1.04 | 0.77 |
| the coin's own move, last 15 s | 1.25 | 0.92 | 1.04 | 0.75 | 1.01 |
| Bitcoin's move, last 15 s | 1.28 | 0.91 | 1.18 | 0.71 | 0.92 |
| open interest change, 15 minutes | 0.62 | 1.09 | 1.33 | 1.07 | 0.93 |

## 2. But Kalshi's price already knows: on the bot's own bids every fifth earns about the same

The bot's rule (cushion 2.3) on the minute history, 2026-07-13 to 2026-12-02: 7,533 filled bids, 38 lost, +$608.70 at $10 a bid (+$0.81 per $100). Each cell: lost bids / profit per bid in cents / average price paid. When a reading says 'danger', the price is lower, so a win pays more.

**The bot's rule (cushion 2.3)**

| Reading | Lowest fifth | 2nd | 3rd | 4th | Highest fifth |
|---|---|---|---|---|---|
| biggest 1-second jump of the last 10 minutes | 5 / +6.8c / 99.0c | 10 / +5.6c / 98.8c | 4 / +10.3c / 98.7c | 10 / +7.6c / 98.6c | 9 / +10.1c / 98.4c |
| Bitcoin's biggest 1-second jump of the last 5 minutes | 4 / +8.6c / 98.9c | 10 / +5.5c / 98.8c | 10 / +6.5c / 98.7c | 8 / +8.3c / 98.7c | 6 / +11.5c / 98.5c |
| options fear index against the coin's real moves | 11 / +4.6c / 98.8c | 2 / +10.3c / 98.9c | 3 / +10.4c / 98.8c | 8 / +8.4c / 98.6c | 14 / +6.6c / 98.4c |
| last 5 minutes jumpier than the last hour | 9 / +5.6c / 98.8c | 7 / +7.8c / 98.8c | 3 / +11.4c / 98.7c | 10 / +7.2c / 98.6c | 9 / +8.3c / 98.6c |
| trading busier than usual (5 minutes, spot) | 5 / +8.6c / 98.8c | 7 / +8.3c / 98.7c | 8 / +8.1c / 98.7c | 9 / +7.8c / 98.6c | 9 / +7.6c / 98.7c |
| futures trading busier than usual (1 minute) | 6 / +8.7c / 98.7c | 6 / +9.1c / 98.7c | 10 / +6.7c / 98.7c | 8 / +7.9c / 98.7c | 8 / +8.0c / 98.7c |
| buyers against sellers, spot, last minute | 6 / +9.4c / 98.7c | 10 / +6.3c / 98.7c | 4 / +10.2c / 98.7c | 11 / +6.0c / 98.7c | 7 / +8.4c / 98.7c |
| futures moving before spot, last 30 s | 6 / +10.0c / 98.6c | 9 / +6.3c / 98.8c | 12 / +5.6c / 98.7c | 7 / +7.5c / 98.8c | 4 / +10.9c / 98.7c |
| New York time of day | 10 / +6.9c / 98.7c | 11 / +4.7c / 98.8c | 7 / +7.6c / 98.8c | 2 / +12.1c / 98.7c | 8 / +9.0c / 98.6c |

**A softer bar (cushion 1.5), more bids and more losses to look at**

| Reading | Lowest fifth | 2nd | 3rd | 4th | Highest fifth |
|---|---|---|---|---|---|
| biggest 1-second jump of the last 10 minutes | 37 / +6.7c / 98.4c | 47 / +5.9c / 98.2c | 47 / +6.4c / 98.1c | 48 / +7.0c / 98.0c | 50 / +7.3c / 98.0c |
| Bitcoin's biggest 1-second jump of the last 5 minutes | 39 / +7.4c / 98.2c | 46 / +6.0c / 98.2c | 52 / +5.3c / 98.1c | 39 / +8.7c / 98.1c | 53 / +6.0c / 98.0c |
| options fear index against the coin's real moves | 41 / +6.2c / 98.3c | 40 / +7.3c / 98.2c | 46 / +6.1c / 98.2c | 52 / +5.9c / 98.0c | 50 / +7.9c / 97.9c |
| last 5 minutes jumpier than the last hour | 38 / +7.7c / 98.2c | 51 / +5.6c / 98.1c | 44 / +7.8c / 98.1c | 49 / +6.3c / 98.1c | 47 / +5.9c / 98.2c |
| trading busier than usual (5 minutes, spot) | 46 / +6.3c / 98.2c | 42 / +7.8c / 98.1c | 41 / +8.9c / 98.0c | 51 / +5.6c / 98.1c | 50 / +4.6c / 98.2c |
| futures trading busier than usual (1 minute) | 31 / +11.6c / 98.0c | 41 / +8.5c / 98.1c | 48 / +6.5c / 98.1c | 57 / +3.2c / 98.2c | 52 / +3.6c / 98.3c |
| buyers against sellers, spot, last minute | 47 / +7.1c / 98.1c | 44 / +7.1c / 98.1c | 36 / +9.0c / 98.2c | 53 / +4.6c / 98.1c | 50 / +5.5c / 98.1c |
| futures moving before spot, last 30 s | 53 / +5.8c / 98.0c | 45 / +6.2c / 98.2c | 47 / +7.0c / 98.1c | 43 / +6.4c / 98.2c | 41 / +8.0c / 98.1c |
| New York time of day | 42 / +8.3c / 98.1c | 57 / +2.7c / 98.2c | 41 / +7.0c / 98.2c | 47 / +6.9c / 98.1c | 43 / +8.3c / 98.1c |

## 3. A model that weighs everything together: skipping its 'riskiest' bids loses money

A tree model (LightGBM) learns 'will this bid lose?' from every filled bid before a month, then scores that month's bids. Each row gives it more to look at. Then the bot's own bids are ranked by the model and the riskiest 5, 10 or 20 in 100 are skipped. November was not looked at until every choice was made. $10 bids.

| What the model may look at | Month | Bids | Lost | No skipping | Skip 5 in 100 | Skip 10 in 100 | Skip 20 in 100 |
|---|---|---|---|---|---|---|---|
| What the bot knows today (Kalshi's price, the cushion, minutes left, coin) | September | 2,207 | 15 | +$191.20 | +$191.59 (11 lost) | +$169.18 (10 lost) | +$111.29 (10 lost) |
| What the bot knows today (Kalshi's price, the cushion, minutes left, coin) | October | 1,622 | 4 | +$132.44 | +$138.24 (1 lost) | +$121.02 (1 lost) | +$102.46 (0 lost) |
| What the bot knows today (Kalshi's price, the cushion, minutes left, coin) | November on (sealed until the end) | 1,339 | 5 | +$64.08 | +$46.08 (5 lost) | +$35.91 (5 lost) | +$16.12 (5 lost) |
| + Kalshi's own number and how the price got here | September | 2,207 | 15 | +$191.20 | +$180.98 (12 lost) | +$189.11 (8 lost) | +$135.25 (8 lost) |
| + Kalshi's own number and how the price got here | October | 1,622 | 4 | +$132.44 | +$117.98 (3 lost) | +$111.77 (2 lost) | +$94.45 (1 lost) |
| + Kalshi's own number and how the price got here | November on (sealed until the end) | 1,339 | 5 | +$64.08 | +$47.14 (5 lost) | +$36.29 (5 lost) | +$28.73 (4 lost) |
| + jumpiness of the last seconds and minutes | September | 2,207 | 15 | +$191.20 | +$156.31 (15 lost) | +$145.45 (13 lost) | +$113.46 (11 lost) |
| + jumpiness of the last seconds and minutes | October | 1,622 | 4 | +$132.44 | +$129.39 (2 lost) | +$111.53 (2 lost) | +$104.97 (0 lost) |
| + jumpiness of the last seconds and minutes | November on (sealed until the end) | 1,339 | 5 | +$64.08 | +$47.66 (5 lost) | +$36.47 (5 lost) | +$17.69 (5 lost) |
| + the clock and the options fear index | September | 2,207 | 15 | +$191.20 | +$167.41 (14 lost) | +$135.61 (14 lost) | +$144.51 (8 lost) |
| + the clock and the options fear index | October | 1,622 | 4 | +$132.44 | +$128.49 (2 lost) | +$110.52 (2 lost) | +$94.51 (1 lost) |
| + the clock and the options fear index | November on (sealed until the end) | 1,339 | 5 | +$64.08 | +$46.73 (5 lost) | +$35.36 (5 lost) | +$17.74 (5 lost) |
| + the other coins and Bitcoin as a lead | September | 2,207 | 15 | +$191.20 | +$165.54 (14 lost) | +$156.14 (12 lost) | +$134.60 (9 lost) |
| + the other coins and Bitcoin as a lead | October | 1,622 | 4 | +$132.44 | +$129.08 (2 lost) | +$110.80 (2 lost) | +$94.92 (1 lost) |
| + the other coins and Bitcoin as a lead | November on (sealed until the end) | 1,339 | 5 | +$64.08 | +$46.89 (5 lost) | +$35.08 (5 lost) | +$17.36 (5 lost) |
| + who is buying and selling, futures against spot, open interest (everything) | September | 2,207 | 15 | +$191.20 | +$156.58 (15 lost) | +$136.41 (14 lost) | +$136.86 (9 lost) |
| + who is buying and selling, futures against spot, open interest (everything) | October | 1,622 | 4 | +$132.44 | +$129.09 (2 lost) | +$111.72 (2 lost) | +$95.11 (1 lost) |
| + who is buying and selling, futures against spot, open interest (everything) | November on (sealed until the end) | 1,339 | 5 | +$64.08 | +$47.23 (5 lost) | +$35.38 (5 lost) | +$18.15 (5 lost) |

## 4. Letting the model pick the bids instead: no better than a plain cushion bar

Same models, but now they choose from every bid the plain rule could make (bid when the model's own odds say the bid is worth it). September to the end, $10 bids.

| Rule | Bids | Lost | Total | Per $100 | Worst day |
|---|---|---|---|---|---|
| No check at all (kc_maker) | 27,003 | 564 | +$596.23 | +$0.22 | -$69.64 |
| Cushion 1.5 (kc_maker_mid's kind) | 12,901 | 156 | +$768.39 | +$0.60 | -$24.07 |
| Cushion 2.0 | 6,879 | 48 | +$463.91 | +$0.67 | -$24.47 |
| The real bot's rule (2.3) | 5,168 | 24 | +$387.72 | +$0.75 | -$26.95 |
| Model on what the bot knows: bid when it expects more than 0.0c a share | 20,119 | 384 | +$727.94 | +$0.36 | -$58.18 |
| Model on what the bot knows: bid when it expects more than 0.4c a share | 12,824 | 293 | +$478.27 | +$0.37 | -$60.15 |
| Model on what the bot knows: bid when it expects more than 0.8c a share | 6,834 | 184 | +$326.64 | +$0.48 | -$34.43 |
| Model on everything: bid when it expects more than 0.0c a share | 20,220 | 405 | +$704.86 | +$0.35 | -$90.66 |
| Model on everything: bid when it expects more than 0.4c a share | 14,659 | 324 | +$742.90 | +$0.51 | -$90.61 |
| Model on everything: bid when it expects more than 0.8c a share | 10,025 | 249 | +$610.98 | +$0.61 | -$50.95 |

## 5. Selling a filled bet when its price drops: never better than holding

The bot's rule, every filled bid. If at a later minute our side's price is under the line, sell at the best buy price shown (with Kalshi's fee). Kind to the idea: it sells at the price seen, with no slip.

| Sell when our side drops under | Total at $10 bids | Sold | Of those, would have won | Would have lost |
|---|---|---|---|---|
| never (hold to the end) | +$608.70 | 0 | - | - |
| 90c | +$529.09 | 128 | 96 | 32 |
| 80c | +$567.42 | 71 | 42 | 29 |
| 70c | +$571.33 | 57 | 30 | 27 |
| 60c | +$589.25 | 43 | 17 | 26 |
| 50c | +$602.17 | 33 | 10 | 23 |
| 30c | +$610.14 | 19 | 2 | 17 |

## 6. Pulling a waiting bid: there is nothing to pull, the bid is filled within a few seconds

Kalshi's real trade lists by the second, 02 Nov to 24 Nov. For each paper bid: seconds until someone sold that many contracts at our price or lower (whole seconds, so read 3 s as '1 to 3').

| Bids | Contracts sold to us | Ended | Bids | Got hit | Half were hit within | 9 in 10 within |
|---|---|---|---|---|---|---|
| The bot's rule (cushion 2.3) | 1 | won | 604 | 97 in 100 | 4 s | 26 s |
| The bot's rule (cushion 2.3) | 1 | lost | 1 | 100 in 100 | 4 s | 4 s |
| The bot's rule (cushion 2.3) | 50 | won | 604 | 94 in 100 | 7 s | 41 s |
| The bot's rule (cushion 2.3) | 50 | lost | 1 | 100 in 100 | 5 s | 5 s |
| Cushion 1.5 | 1 | won | 1,525 | 96 in 100 | 3 s | 28 s |
| Cushion 1.5 | 1 | lost | 24 | 100 in 100 | 5 s | 19 s |
| Cushion 1.5 | 50 | won | 1,525 | 90 in 100 | 6 s | 39 s |
| Cushion 1.5 | 50 | lost | 24 | 100 in 100 | 10 s | 26 s |
| Every bid of the plain rule | 1 | won | 3,396 | 94 in 100 | 3 s | 23 s |
| Every bid of the plain rule | 1 | lost | 85 | 100 in 100 | 3 s | 21 s |
| Every bid of the plain rule | 50 | won | 3,396 | 86 in 100 | 5 s | 34 s |
| Every bid of the plain rule | 50 | lost | 85 | 100 in 100 | 7 s | 29 s |

An independent check on 17-24 Nov (2,109 bids, 44 lost) found the same: half the bids were hit within 1 second, winners and losers alike, and for the losers the first 10c drop in price came a typical 39 seconds after the bid. The fill came before the drop in 44 of 44.

## 7. The real bot's own lost bids

Real money so far: 1,554 filled bids, 4 lost, +$32.21 (+$0.50 per $100). For each lost bid: where the three best 'danger' readings stood among all the looks with a cushion of 2.3+ (100 = the most dangerous).

| Lost bid | Minutes left | Price | Biggest jump, last 10 min | Jumpier than the last hour (5 min) | Bitcoin's biggest jump, 5 min |
|---|---|---|---|---|---|
| HYPE 11-22 21:10 UTC | 5.0 | 96.2c | 70 | 52 | 86 |
| HYPE 11-22 21:27 UTC | 2.97 | 99.0c | 33 | 36 | 36 |
| DOGE 11-23 08:10 UTC | 4.82 | 97.9c | 56 | 22 | 83 |
| ETH 11-25 11:58 UTC | 1.49 | 99.8c | 29 | 10 | 15 |

## 8. Two independent checkers

- **'Try to beat it'** (July to October only): about 16,600 versions. Single readings with a cut-off (2,880), hand-made flags and pairs of flags (data-release times, top of the hour, weekday, coin, falling bid, round danger, Bitcoin jump, jump and volume bursts, strike crossings; 12,988), and models. One skip rule survived both halves ('skip weekday windows closing 09:30-10:00 New York', +$7), and it is noise: three of its four early losses are one morning. The only thing that made more dollars was bidding more often with the same cushion (checking again every minute), which the real bot already does by looking every 15 seconds.
- **Bug hunt:** rebuilt 368 random rows from the raw files, all matched. Clocks line up to the second, Kalshi's number reproduces every result on the 6 coins checked, no reading peeks ahead. One real bug: the open-interest readings were scrambled (fixed, re-run, still nothing). The test can see real signal: the jump reading doubles the flip odds in both builds.

## 9. What the pros use, and why it does not help us here

- Kalshi settles on a CF Benchmarks index built from the order books of Coinbase, Kraken, Bitstamp, Gemini, LMAX and a few more. No Binance, no futures.
- Binance futures lead the other exchanges by about 0.3 to 2 seconds. Nothing leads by more today. Our bid is filled within a few seconds and we look every 15, so a 1-second head start can't save it.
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

- The bot's rule with the model's riskiest 1 in 10 skipped: {"id": "kc_maker_safe_usd_minus_the_warning_model_s_riskiest_1_in_10", "name": "kc_maker_safe_usd minus the warning model's riskiest 1 in 10 (kwarn)", "bets": 4651, "tries": 16700, "luck_tries": 17046, "src": "kwarn.py report", "note": "2 Dec, late-swing warning from several exchanges. Sep-24 Nov: +$299.22 with the skip against +$387.72 without (19 vs 24 lost). The skip costs money: dropped, the plain rule stays.", "groups": 4651, "events": 4651, "days": 93, "bunched": false, "staked": 46510.0, 
