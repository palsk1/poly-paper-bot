# BTC and ETH 15-minute markets · paper only

Does a small correction to the market probability survive fees and delayed execution? Compare two separate hypothetical accounts, a logistic correction (primary) and a Gaussian model (comparison). Both use ten contracts. Neither submits orders. No account data, keys, changes to other strategies or server processes.

## Frozen forward test

Score 30 UTC dates, 21 December 2026 through 19 January 2027 inclusive. Keep both models unchanged. Start with zero P&L, report gross profit, fees, net, cost, worst day, missed signals and pending outcomes separately. Do not add the two accounts together. Report missing days. Never treat missing files or missing outcomes as zero return.

Keep the primary candidate for further paper testing only if all 30 days are accounted for, there are at least 100 settled simulated buys, net remains positive excluding the best day, and the 1 s, 2 s, 3 s and original-limit-price tests are positive. Report results even if the rule fails. Check day-block uncertainty and drawdowns before interpreting results. A pass has no effect on any other code.

## Rule

Use the public [speed-data recordings](https://github.com/palsk1/poly-paper-bot/releases/tag/speed-data) and public Kalshi market results. Decision at 180 seconds to close. Use local receipt times. Require a two-sided Kalshi book seen within five seconds both now and 30 seconds earlier. The Binance proxy uses the mean over the minute before opening and five-second log changes over the first twelve minutes. Skip missing price histories, including the first 15-minute window if its reference would require yesterday's file. The reference differs from the settlement index. Recorded depth can disappear.

Gaussian probability uses a standard normal CDF of log spot relative to reference, divided by volatility per square root second times sqrt(140). This approximates the variance to the final one-minute average. Logistic correction adds a linear adjustment to the log odds at the market midpoint. It uses distance, volatility, book imbalance, 30-second movement and asset. Fixed weights were fitted on 2,556 BTC/ETH observations from 25 November through 9 December 2026 settled before 10 December, with 300 gradient steps of size 0.5 from zero, mean log loss and L2 gradient 0.02 times weight. No refit on test dates.

Buy only at 10–90 cents with at least two cents of model edge per contract after [Kalshi taker fees](https://kalshi.com/docs/kalshi-fee-schedule.pdf). Model fees as 0.07 × quantity × p × (1 − p) with total cost rounded up to 0.0001 USD. A simulated fill requires adequate displayed size at both times and a post-signal book update by the two-second mark at or below the initial ask. Hold to resolution. No deeper levels, partial fills, market impact or capital constraints. Alternative delays, sizes and paying the full limit are stress scenarios on the same signals. The immediate scenario uses the original quote.

## Run from this directory

The existing daily job runs collect.py with no trading credentials. It adds results to state/btc_eth_15m.json for up to two days per run, including retries through 26 January. Only completed days from the frozen period appear in the [dashboard](https://palsk1.github.io/poly-paper-bot/#btc-eth). Each card shows gross volume, fees, settled net profit, drawdown by settlement window and sensitivity to delay. Pending outcomes and days below 90% coverage are retried. Coverage uses the union of listed settled markets and observed rounds after the first window (normally 190, fewer during maintenance). Missing or thin days suppress the uncertainty range. The bootstrap resamples adjacent pairs of days, wrapping at the end. Seven days is the display minimum, not a significance threshold. The separate manual workflow exports CSV diagnostics only.

Requires Python 3.11+, Node 22+ and curl. The only network step downloads public history. Use completed dates only. Local outputs are ignored by Git.

```sh
python test_paper.py
python getday.py 20261219
python paper.py 20261219
```

December 19 is a historical smoke test. Use one getday.py call per date, then supply those dates together to paper.py to aggregate. Files ending in signals.csv contain hypothetical decisions, ledger.csv contains settled base-case fills and summary.csv contains the sensitivity table. Pending trades are excluded from net. Dates without usable observations need a data check before interpretation.
