# Coin launches: people think their coin comes sooner than it does (gap 7, 24 Dec 2026)

**Passes all six marks, but the untouched part is thin.** The sealed events are ahead because of a few good projects: take the best 5 of those 22 away and they lose. Paper only.

## The four numbers first (rough guesses)

- **Most a day:** about $1.10 on $300 at $25 a bet over three years, about 60 cents over the sealed months. Expect the lower one: today's books are thin.
- **Money needed:** $300. On average $234 is out, for about two months at a time.
- **Bet size where it stops growing:** about $25. In half of the bets, less than about $80 was spent on No in the whole day.
- **Bad day:** -$75 (three $25 bets lost on the same day). Many dates fall on the last day of a quarter, so a worse day is possible.

## The bet

Polymarket asks "Will X launch a token by March 31?" and "X airdrop by June 30?". The fans and airdrop hunters buy Yes. Launches slip. We buy **No**.

Exact rule: look once a day while 20 to 90 days are left to the date in the question. The first time Yes is at 20c to under 80c (middle of the newest trades), buy No, hold to the result. One bet per market.

Tiny example: Yes is at 60c. We pay 45c for No. The date passes with no coin: we get $1.

Price used: the worst price anyone paid for No in the next 24 hours, plus 1c, plus the fee (about nothing here).

## What happened

Per $100 bet. "Projects" is the honest count: all dates of one coin are one.

| Part | Bets | Projects | Won | Per $100 | First half / second half | Without best 5 projects |
|---|---|---|---|---|---|---|
| Picking dates (opened before 20 May 2026) | 172 | 80 | 140 | +$33.15 | +$39.64 / +$26.68 | +$20.73 |
| **Sealed (opened 20 May 2026 or later)** | 27 | 22 | 22 | **+$19.91** | -$11.67 / +$49.19 | **-$14.12** |
| All | 199 | 101 | 162 | +$31.35 | +$39.88 / +$22.93 | +$19.96 |
| All, 1c worse | 199 | 101 | 162 | +$28.63 | +$36.75 / +$20.61 | +$17.93 |
| All, 3c worse | 199 | 101 | 162 | +$23.71 | +$31.16 / +$16.35 | +$14.14 |
| All, buying Yes instead | 191 | 99 | 40 | -$67.64 | -$74.08 / -$61.29 | -$74.09 |

- Luck range for all: +$19.78 to +$42.92. Counting every date (33) as one bet instead of every project: +$18.41 to +$44.30.
- Luck range for the sealed part alone: -$13.57 to +$53.40. So the sealed part by itself proves little.
- The shared exam says "Looks real" for all dates and "Ahead, but could be luck" for the sealed part.
- Each half year since 2024 is ahead (+$17 to +$80 per $100).
- The $300 pot: $1.11 a day for all, $1.02 at 1c worse, $0.59 on the sealed part.

**A second site says the same (looked at after the test, not part of the pass).** Kalshi had a few of these in late 2025. Same rule at its real offers: 34 bets, +$27.52 per $100. They are mostly the same coins and nearly all end on the same few dates, so this is a nod, not proof. Kalshi has hardly any left.

## What to worry about

- **Where the money is.** No bought under 80c made +$47 per $100. No bought at 80c to 90c made about +$8, at 90c and up about +$5. When the gap between buyers and sellers was wide we paid 15c or more over the middle, and then the profit was only +$4 per $100.
- **The books are thin right now.** On 24 Dec nothing fits the 20 to 90 day window. The March 31 batch comes in from about 31 December. Seventeen of those have a middle price in our band, but the usual gap is 50c wide and $25 of No costs 77c to 95c on nearly all of them. At those prices expect $5 to $10 per $100 over three months, not $30.
- **Money is slow.** A bet takes about two months.
- **Coin markets move together.** In a hot market launches come on time. Late 2025 to 2026 was mostly a cold one. 2024 was ahead too.

## What failed on the picking dates (sealed part never opened)

- **Coin value one day after launch:** No made money in the first half of the bets (about +$30 per $100) and lost about the same in the second half. Yes lost too. Dropped.
- **Public sale totals:** No early on looks big (+$28 per $100, day 1 to 3), but five sales carry it. Without them -$11. Dropped.
- **IPO closing value ladders:** No loses $7 to $23 per $100. Dropped.

**Backward look:** the launches that beat us had little in common beforehand. Losses came at every price and every time left. A price that rose 5c in the week before was a weaker No (-$6 without its best 5), but that is 37 bets. Not used.

**Waiting instead of buying (after the test):** a No offer at the middle price filled 141 of 227 times and made +$55 per $100 for all, but only +$7 on the sealed part, on 16 bets. When it did not fill, No won 81 of 86 times: we miss the good ones. Not proven better.

Versions tried: about 1,000 boxes before the rule was written, about 15 looks after the seal was opened (none changed the rule).

## Traps

- The site's own end date is often a year or more after the date in the question. Read the date from the question.
- Count only markets whose date has passed. Otherwise the early Yes ones are in and the waiting ones are out.
- A launch market closes the day the coin comes, so never count time back from the close.
- With wide gaps the "middle price" is not a price. A live test must use the real offer.

## If it goes to paper

Same rule, real order book, at most $25, one bet per market. Worth writing down whether the No price is under 80c, since that is where the profit was. That is a new idea found after the seal, so it needs its own test.

## Not checked

Funding round values, pre-launch prices on other exchanges and the Bitcoin trend (they were for the coin value bets, which had already failed); "IPO by date" markets; the fact that real sellers of No may pull offers when they see us.

## Run it again

Fetch: probes `gap_launch_list`, `gap_launch_tapes_100`, `gap_launch_books`, `gap_launch_kalshi`. Data: `STORE_TAG=gap-store GITHUB_REPOSITORY=palsk1/poly-paper-bot python3 store.py pull bt_cache/gap_launch`.
Then `python3 gaps/launch_test.py run` (picking), `run sealed` (all), `kalshi`, `open`. Rule and seal: `backtest/gaps/launch_rule.md` (pushed before the look).
