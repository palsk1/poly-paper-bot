# The gap map: what we have tried, and what we never looked at (24 Dec 2026)

Built from every report in `backtest/`, `LEARNINGS.md` and a live list of every open market on both sites
(`gaps/scan.py`, 24 Dec 03:15 UTC, release `gap-store`).

How to read a box: **tried** = tested and still alive or running on paper. **dropped** = tested and failed.
**NEW** = never looked at, tested in this hunt (the number points to the list below). **-** = makes no sense there.

| Kind of market | Waiting offers | Slow prices | Linked markets that disagree | Rules people misread | Forecast from free data | Rewards |
|---|---|---|---|---|---|---|
| Crypto, 5 and 15 minutes | tried (the real bot) | dropped (speed race) | **NEW 4** | - | dropped | dropped |
| Crypto, hourly to monthly | dropped | dropped | **NEW 4** | - | dropped (options prices) | dropped |
| Currencies, metals, oil, 15 minutes | tried (real bot, paper cards) | dropped | - | - | dropped (news) | - |
| Stock index, gold, oil, gas: daily and weekly close | **NEW 3** | **NEW 3** | - | - | dropped (stocks only) | - |
| Pump prices (gas, diesel), ship traffic, weekly counts | **NEW 8** | **NEW 8** | - | **NEW 8** | gas dropped, ships **NEW 8** | - |
| Temperature, hourly | tried (paper cards) | dropped | - | - | tried | - |
| Temperature and rain, daily (about 50 cities) | **NEW 2** | **NEW 2** | - | - | dropped (forecasts) | - |
| Sports, winner before the game | tried (`sport_bid`) | dropped | dropped (both sites, bookies) | - | dropped | dropped |
| Sports, winner late in the game | **NEW 1** | dropped (tennis alive) | - | - | **NEW 1** | - |
| Soccer in play | **NEW 6** | **NEW 6** | - | - | - | - |
| Player bets, halves, quarters, team totals | **NEW 5** | - | **NEW 5** | - | dropped | - |
| Combos | dropped | - | dropped | - | dropped | - |
| Coin launches (value on day one, airdrops) | - | - | **NEW 7** | **NEW 7** | **NEW 7** | - |
| Rotten Tomatoes, live review count | **NEW 9** | **NEW 9** | - | - | **NEW 9** | - |
| Words people say, post counts | dropped | dropped | dropped | - | tried (paper cards) | - |
| Elections, Fed, inflation | dropped | - | dropped | dropped | dropped | dropped |
| Copying wallets | - | dropped | - | - | - | - |

## The nine new ideas: who loses the money, and why they keep doing it

The one thing that made real money so far is a patient offer on the side that is nearly certain, checked with a
number from outside the site. The person on the other side sells a near-sure winner a little early to get the cash
back. So most of these take that same trick to places it has not been.

| # | Idea | Who loses, and why | Rough most a day | How fast to prove | Our speed enough? |
|---|---|---|---|---|---|
| 1 | Late in a game, wait to buy the side that is far ahead | Holders who cash out to bet the next game; losers who hedge | $5 | weeks, many games a day | needs a score feed, to check |
| 2 | Daily temperature and rain, wait on what the thermometer has all but settled | Holders freeing cash; long-shot buyers | $3 | weeks, 50 cities a day | yes |
| 3 | Daily and weekly closes (index, gold, oil), same trick | Same | $2 | months, few closes | yes |
| 4 | Two crypto windows that end at the same second but are priced apart | People who look at one window only | $3 | days | doubtful |
| 5 | Player bets and halves: wait to sell the "over" to fans | Fans pay about $13 per $100 too much for overs | $5 | weeks | yes |
| 6 | Soccer in play: goals and ticking-down draws | Excited buyers after a goal | $2 | weeks | needs a score feed, to check |
| 7 | Coin launch value and airdrop dates | Hopeful coin holders overpay | $1 | months, slow | yes |
| 8 | Pump prices, ship traffic, weekly counts | People who do not read the public number | $1 | months | yes |
| 9 | Rotten Tomatoes: work out the score from the reviews in so far | Fans of the film | $2 | months, about 5 films a week | yes |

The dollars are guesses made before any test. Results: `LEARNINGS.md` and `backtest/gaps/`.
