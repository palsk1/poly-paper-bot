# BTC · Last minute

Separate paper account on the [dashboard](https://palsk1.github.io/poly-paper-bot/#btc60). Score 30 complete UTC days from 21 December 2026 through 19 January 2027. Historical results stay outside the account. No orders, broker keys, third-party accounts or paid data.

## What is frozen

Decide once per Kalshi BTC 15-minute market with 60 seconds left. The exchange settles using its own index, described in the [contract terms](https://assets.kalshi.com/contract_terms/CRYPTO15M.pdf). Use the market threshold recorded before the decision. Estimate BTC in dollars from the median last received price of at least two of the kr, cb, bs and cl feeds, no older than ten one-second buckets relative to the last completed second. This proxy can differ from the index. Estimate volatility from 144 five-second log changes in Binance BTC over the preceding 720 seconds. Reject gaps over 30 seconds in the input window, a final Binance price over five buckets old and the first round of each UTC day.

Divide the difference between this USD estimate and the threshold by the threshold times volatility per square root second times √29. Compare it to 1,282 historical errors in errors.json from 25 November through 9 December 2026, settled before 10 December. Each error is the estimated USD price less the final settlement value, divided by the same scale at the time. The constant 29 is 20 for the variance of a one-minute average under a random walk plus 9 for index error. It cancels between calibration and prediction. YES probability equals (one plus the number of errors at or below today's standardized difference) divided by 1,284. No daily retraining.

Choose YES above the current midpoint, NO otherwise. Require a two-sided, uncrossed book up to two seconds old, a price of 10–90 cents, ten contracts on offer and estimated profit of at least two cents per contract after [Kalshi fees](https://kalshi.com/docs/kalshi-fee-schedule.pdf). Charge 0.07 × 10 × price × (1 − price), rounded up to a full cent per order to match the historical experiment. This is conservative compared with finer rounding. No partial orders, slippage beyond the first level, balance constraint or market impact.

The headline uses two seconds. Check the last book received by arrival, updated after the signal, still two-sided, up to two seconds old, with ten contracts at the initial ask or better. Hold to resolution. Independently replay the same signals at five seconds, including the pessimistic case of paying the full original limit. A missed opportunity at two seconds can still count at five seconds and vice versa.

## Trade support and interpretation

For five-second book fills use [public trades](https://docs.kalshi.com/api-reference/market/get-trades) to check if at least ten contracts in the same taker direction traded at the displayed price or better, or at the original price limit or better, separately before and after the hypothetical arrival. Windows are half-open, 250 ms or one second on each side. Other buyers can consume liquidity. This retrospective check uses future prints, so it never controls entry or the primary ledger. A missing feed is flagged for retry. A successful response with no prints gives no supporting volume.

The paper checks require 30 complete days, 90% daily observation coverage, no missing settlements or missing trade windows, at least 100 settled fills at each of two and five seconds, positive net even excluding the best day in both book cases and the five-second full-limit case, plus positive five-second net at full limit with one-second trade support. Passing warrants more paper testing only. No account is eligible for automatic real trading.

Daily coverage is the number of rounds with required inputs and a recent book, including one-sided books, divided by the union of listed and observed eligible rounds. The next column counts two-sided books. One-sided markets are skipped for execution. The daily job runs separately, reuses only a verified [public recording](https://github.com/palsk1/poly-paper-bot/releases/tag/speed-data) when available, and writes state/btc60.json. It ingests up to two completed days at a time and retries through 26 January. Published paper results can change when a missing recording arrives. A trade window cannot establish an actual fill.

From the repository root, run `python3 -m unittest research.btc60.test_btc60` for offline tests. `python3 -m research.btc60.collect` reads public data and updates this paper account locally. Requires Python 3.11+, Node 22+ and curl.
