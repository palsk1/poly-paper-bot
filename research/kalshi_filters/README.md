# Two paper filters for Kalshi crypto

[Dashboard](https://palsk1.github.io/poly-paper-bot/#kalshi-filters) · [98¢ or higher](https://palsk1.github.io/poly-paper-bot/#kalshi-98) · [Two bids per direction](https://palsk1.github.io/poly-paper-bot/#kalshi-two)

Both experiments start with the first saved paper run after deployment on 20 December 2026. A partial first day is included and identified. Review the first six full weeks separately from 21 December through 31 January UTC. No earlier buys are part of either score. No live logs, orders, keys, private balances, new services or notifications are used by these cards.

The paper watcher records a common set of virtual orders in kc_filter_reference. Its rules inherit kc_maker_safe_usd with at most $6 per bid, a 2.0 minimum distance on spot and 2.3 after the dollar adjustment, against $300 in simulated starting cash without top-ups. The watch schedule is normally every five minutes and can be late. Only the last 0.75 to 5.5 minutes of an eligible round allow a bid. Different sampling times, order sizes and account limits prevent an exact match to real trading.

* **A** keeps every bid priced at 98 cents or higher, including 98 exactly. No limit on the number per direction.
* **B** keeps the first two YES bids and the first two NO bids across all coins per 15-minute expiry, at the underlying reference's own prices. A bid that goes unfilled still uses a slot. No 98-cent threshold here.
* **Base** is the unfiltered set of the same paper opportunities. Compare the three results over the same UTC days. Never sum them. For comparison with a different stake, look at net per $100 spent and the number of buys.

The paper engine records each proposed order before settlement. dashboard.py rebuilds both filtered portfolios at every page build from state/events.jsonl and the corresponding public paper track in state/tracks.json. Reading the journal in original file order breaks ties within a second. Only after selecting ranks do we join fills. A single order is keyed by its market ticker. Unexpected source gaps or conflicts stop scoring. Rebuilding the page never creates additional trades. The two cards keep their own $300 budgets with no top-ups, and new bids remain subject to the source balance too. Orders skipped by the reference for lack of cash cannot be reconstructed.

A closed bid can be partially filled. The watcher uses actual opposite-side taker volume below the bid, plus volume at the bid beyond the queue visible when placed. The recorded paper timestamp has one-second resolution. This cannot prove a real queue position or whether a quote disappeared before arrival. Resting orders assume no maker fee and no rebates. The cards use recorded cost, fees and net, excluding transfers and taxes. Incomplete tapes on buys are flagged. An empty order may have no tape completeness flag. Its release time is approximated as one minute past expiry after the watcher has resolved it. Pending bids have no profit yet. Drawdown uses the combined net per expiry. Balance equals initial cash plus settled profit, including capital reserved for open bids.

From the repository root run `python3 -B -m unittest research.kalshi_filters.test_cards`. This includes a mocked watch and partial-fill settlement with no exchange requests.
