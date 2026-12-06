# Plan: a crypto bot on Kraken (6 Dec 2026)

Jan's ask: "a plan for Kraken and what you'd do first", and "don't make Freqtrade your go-to if there are
better options". This is a plan only. Nothing is built, no account is needed yet, no money moves.

**Bank: judged on up to $2,000** (Jan, 6 Dec: "judge it by 2000 dollars max"; the money would come from his
CS2 skins, and maybe from the Kalshi bot if that goes well). We would still start small and step up.

Facts were checked on Kraken's own pages on 6 Dec 2026. Fees and rules change, so we check again before any
account or money. Every dollar number about profit below is a **rough guess** until a test says otherwise.

## The short version

1. **Kraken fixes the size problem, not the "does it win" problem.** On Kalshi a $50 bid is already big. On
   Kraken's Bitcoin market, $50,000 is small. But Bitcoin is also the most picked-over market in the world.
2. **Buying real coins on Kraken is expensive for a small account.** $100 in and out again costs $1.60 if we
   take the price on the screen, 80c if we wait in line both times. On the whole $2,000 that is $32 or $16
   per round. A bot that trades coins often is dead before it starts.
3. **Kraken's price bets are cheap.** (Kraken calls them futures or perps: a bet that a coin goes up or
   down, without owning the coin.) $100 in and out costs 10c, or 4c if we wait in line ($2 or 80c on the whole
   $2,000). That is 16 times cheaper. So the plan is built on price bets, with coins only where we must hold them.
4. **Tool: our own code first.** Freqtrade is the best tool for one kind of bot only (see the table). We
   pick the tool after we know which idea wins, not before.
5. **What I'd do first:** a 1-2 day history test of three simple ideas at Kraken's real fees, with the rules
   written down before looking. It costs nothing and needs no account. Most likely result, going by our own
   record: none of them passes. Then we have saved the money.

## What Kraken is for someone in Sweden (checked 6 Dec)

| Thing | Fact | Good or bad for us |
|---|---|---|
| Licence | EU crypto licence (MiCA) from Ireland's central bank, valid in all of the EU. The price bets run under a separate EU investment licence from Cyprus. | Good. It is the properly licensed way in. |
| Coins (spot) | About 450 coins for EU customers. Fee at our size: **40c per $100 waiting in line, 80c per $100 taking the screen price.** Kraken doubled this for small accounts in July 2026. Once we trade $2,500 of coins in a month it drops to 30c / 60c; the next step down needs $10,000 a month. | Bad. Too dear for frequent trading. |
| Cheaper coins | About 630 small, quiet coin pairs have a lower fee. At launch (2025) it was 23c waiting / 40c taking per $100; today's numbers must be re-read. | Slightly better, but these are the coins nobody trades. |
| Price bets (perps) | About 320 coins. Fee at our size: **2c per $100 waiting, 5c per $100 taking.** Open to people in Sweden after full ID check, a short knowledge quiz and a tax number. | Good. This is where a small bot can afford to trade. |
| Borrowing (leverage) | Up to 10 times your money on price bets. | We would use 1 time, at most 2. More is how accounts die. |
| Holding fee (funding) | Every hour, one side of a price bet pays the other a small fee. Usually people betting "up" pay people betting "down". | This is what the carry idea below collects. |
| Smallest order | About $1 on most price bets (from our 27 Nov check). | Good for any size we'd use. |
| Limits for bots | Kraken allows far more orders than we would ever send (dozens a minute per coin). | No problem. |
| Practice mode | Price bets have a free practice site with fake money and the real order system. Coins have none. Kraken's own command-line tool also has a paper mode on live prices. | Good. We can test our order code for free. |
| History | Every coin trade ever, free to download (big files, updated each quarter). Price-bet prices by the hour and all holding fees are public too. | Good. Enough for honest history tests. |
| Reach | Kraken's public price data answers from GitHub Actions (Binance does not). | Good. Research can run where everything else runs. |

Still to check before money (not needed for the history test):
- Which coins count as deposit for price bets, and at what haircut. This decides if the carry idea makes
  about $1.10 or about 60c a day on $2,000.
- If pairs priced in Kraken's own dollar coin (USDG) really trade at 0c waiting / 1c taking per $100, as one
  review site says. Kraken's own page only confirms it for swapping USDG to dollars. If true for Bitcoin, coins
  get cheap again.
- Euro deposit and withdrawal costs (bank transfer is usually free: a guess).

## Which ideas fit Kraken

Ranked by how much I believe in them for a bank of up to $2,000. Ceilings are rough guesses.

### 1. Trend rule on price bets (untested by us)

Plain version: once a day (or every few hours), bet "up" on coins that have been rising for weeks, "down" or
nothing on coins that have been falling. Hold for days. Published studies say this made money in crypto for
years; whether it still does after 2024, on Kraken's prices and fees, is exactly what the first test asks.

- Why it fits: few trades, so the 5c fee hardly matters. Bitcoin and Ethereum are deep, so size is no limit.
- Why it might fail: it is the best-known rule there is. It loses small many times and wins big rarely, so
  it can sit under water for months. It is a real bet on price, not a locked-in gap.
- **Most in an average day:** unknown until tested. If it made $20 a year per $100 (a good result for this
  kind of rule), that is about $1.10 a day on $2,000, so about $400 a year.
- **Money needed:** works from $100; $2,000 lets it hold 5-10 coins at once instead of 1-2.
- **Stops growing at:** far above $2,000 (hundreds of thousands on Bitcoin and Ethereum; a few thousand per
  coin on small coins).
- **A bad day:** -$100 to -$200 on $2,000 with no borrowing, when crypto jumps a lot against us. Worse on
  small coins. A bad month can be -$400.

### 2. Strong coins against weak coins (untested by us)

Bet "up" on the few coins doing best and "down" on the few doing worst, same dollars each side. The whole
market going up or down then matters less. Same data and same test as idea 1.

- **Most in an average day:** unknown until tested. Same order of size as idea 1.
- **Money needed:** $300 or more (needs 6-10 bets at once); $2,000 fits well.
- **Stops growing at:** a few thousand dollars, because it lives in small coins. So $2,000 is already near
  its best size.
- **A bad day:** -$70 to -$170 on $2,000, when one small coin doubles while we bet against it.

### 3. Holding-fee signal (untested by us)

When the hourly holding fee on a coin gets very high, the crowd is crowded on one side. Test: does betting
against the crowd (or with it) pay over the next days? We already hold 12 months of Kraken's holding fees for
36 coins from the 27 Nov dig (`outside/funding.py`).

- Ceilings: unknown until tested; only a few bets a week, so likely the smallest earner of the three.

### 4. Collect the holding fee: buy the coin, bet "down" on the same coin (tested 27 Nov, small)

Already tested in `backtest/outside_funding.md`: on the 3 Kraken coins with the fattest holding fee, switched
monthly, **+$46.76 on $300 over 9 months**, verdict "Too early to tell" (only 7 positions, rule found by
looking). Price moves cancel out, so it is the calmest idea here.

- **Most in an average day:** about $1.10 on $2,000 if the history repeats, or about 60c if the coin can't
  be used as deposit.
- **Money needed:** $300 or more; $2,000 fits (these price bets trade $100,000 to $1 million a day each).
- **Stops growing at:** about $5,000 to $10,000.
- **A bad day:** -$35 to -$100 on $2,000 (the fee dries up, a crazy price print, or Kraken removes the coin).
- New since that test: nothing got cheaper. The coin leg still costs 40c per $100 each way.
- Honest size check: 60c to $1.10 a day is $220 to $400 a year on $2,000. A savings account pays about $56
  on the same money. Real, but it rests on 7 positions found by looking, so it is not proven.

### Looked at and not worth our time

- **Being the shop on quiet coins** (waiting on both sides, earning the gap): at our size Kraken charges us
  23-40c per $100 instead of paying us, our 5 Polymarket versions lost $416, and the 27 Nov dig found the
  quiet Kraken coins are quiet because nobody trades them.
- **Speed** (Binance moves, we hit Kraken a blink later): we lost that race on Polymarket with a box next
  door. On Kraken the other side is professional firms sitting in the same building as the exchange.
- **Gaps between exchanges, loops, stablecoins:** tested 27 Nov, fees never beaten. Kraken's fees went up
  since. Dropped stays dropped.
- **Grid bots and "buy the dip" bots** (what most YouTube crypto bots are): not a lead. They are a bet that
  the price goes sideways. They win small for months and then give it all back in one slide.

## The tools, compared honestly

| Tool | What it really is | Good at | Bad at | Use it? |
|---|---|---|---|---|
| **Our own code** (Python, like the rest of the repo) | What we have: Kraken fee and price fetchers, the shared exam, the price store, and for real money the `live/` safety kit (caps, stop switches, phone commands, self-test, real-vs-paper compare). | Research and honest history tests. Odd ideas like the two-legged carry. We know every line. | We write the Kraken order plumbing ourselves. | **Yes, for all research and the first paper tests.** |
| **ccxt** | Not a bot. A free library that speaks to 100+ exchanges, Kraken coins and Kraken price bets included, and knows Kraken's practice site. | Saves us writing the login and order calls. | One more thing that can change under us. | **Yes, as a part inside our own code, when we first send orders.** |
| **Freqtrade** | A complete free bot for one kind of idea: "look at price charts, buy when the signal says so, sell on a rule". Has history tests, practice mode, phone control. Supports Kraken coins and Kraken price bets. | Chart-signal bots like idea 1. Mature, big community, saves weeks. | Can't do two-legged trades (idea 4) or waiting-order ideas. Its history test uses chart bars, not real fills, and its "find the best settings" button is a machine for fooling yourself. | **Only if idea 1 passes our own test first.** Then it is truly the best tool to run it, and we'd check its numbers against ours. |
| **Hummingbot** | A free bot for being the shop (waiting on both sides). | Shop-keeping, gaps between exchanges. | Has Kraken coins only, no Kraken price bets. Those are the two idea kinds we just ruled out. | **No.** |
| **NautilusTrader** | A professional-grade engine. Same code for history test and live, Kraken coins and price bets, practice site supported. | The most exact history tests of any free tool. | Heavy to learn and run. Too much machine for a first test. | **Not now.** Worth a look if a slow rule works and we want to run it at $2,000 or more with exact fills. |
| **Kraken's own command-line tool** | Kraken's official tool: prices, orders, a paper mode. | Quick checks by hand, testing an order. | It sends orders; it does not decide anything. | **Maybe, as a helper.** |

So the answer to "is Freqtrade the best?": for a chart-signal bot, yes. For everything else, no. We don't
know yet which kind we need, and the tool that picks the idea for us is the wrong way round.

## What I'd do first, step by step

Each step needs Jan's "go". Nothing here touches the Kalshi and Polymarket work or the 1 Jan decision.

**Step 1: history test (1-2 days of my time, $0, no account).**
- Pull Kraken's price-bet history for all ~320 coins (hourly prices and holding fees) into the price store
  with a new mode of `outside/funding.py`. No new tool.
- Write the rules for ideas 1, 2 and 3 down **before** looking at results (like `kmentions_prereg.md`). Pick
  settings on the older half, score once on the newer half.
- Count Kraken's real fee, the gap between buyer and seller, and the holding fee on every bet.
- Every idea sits the shared exam (`exam.py`), gets its line in the list of ideas tried, and gets the four
  ceiling lines. Also the backward look: what did the best months have in common?
- Report one best candidate, or "nothing passed".

**Step 2: paper (only if step 1 finds something; 4-8 weeks).**
- A paper card on the dashboard like any other strategy, run from GitHub Actions on Kraken's public prices.
- In parallel, the same bot on Kraken's practice site with fake money, to prove our order code works.
- The carry idea (number 4) could start as a paper card at any time, because it needs about 6 more months
  of evidence anyway and the clock only starts when it runs. Needs Jan's go like any new track.

**Step 3: small real money (only if paper matches the history; Jan decides).**
- $100 to $200 of the $2,000, no borrowing, on Jan's own server with Jan's own key. The key may trade but **can't
  withdraw**, and only works from that server's address. Claude never sees it (hard rule 2).
- Reuse the `live/` safety kit: day stop, total stop, phone stop, self-test, real next to paper twin.
- 2-4 weeks side by side. Jan was burned before by paper that didn't match real; this step exists for that.

**Step 4: more money only if real and paper agree.** Raise in steps ($500, $1,000, $2,000), re-check each
time. The full $2,000 goes in only after real money has matched paper at the smaller sizes.

One thing Jan could do now for free, if he wants: open the Kraken account and do the ID check and the
price-bet quiz. That takes days and costs nothing, and it shows what a Swedish account is really offered.
His call; nothing in step 1 waits on it.

## What it costs

- Kraken account: free. Fees as in the table.
- Server: none for steps 1 and 2. Step 3 fits on the box Jan already has.
- Tools: all free.
- My time: step 1 is one normal dig.
- Tax paperwork: every sale is a line on form K4, wins taxed 30 in 100, losses count only 70 in 100. A bot
  that trades daily makes hundreds of lines a year. Jan handles tax himself; idea 1 (few trades) is the
  kindest here, and it is a reason to prefer slow rules over busy ones.

## Risks, plainly

1. **No lead exists.** Most likely outcome. Of about 100 ideas on our list, a handful earned "Looks real",
   and those were in small odd markets where we had an angle. Bitcoin is the opposite of a small odd market.
2. **A history test that flatters.** Crypto went up a lot in the years the data covers. A rule that just
   "held coins" looks clever. The test must beat plain holding and beat doing nothing, on months it never saw.
3. **Borrowing.** Price bets let you borrow 10 times. One bad night then empties the account. We stay at 1.
4. **Real price swings.** Ideas 1-3 are real bets. $2,000 can be $1,600 a week later with nothing broken.
5. **The exchange.** Money on an exchange is not in a bank. Kraken is licensed and old (2011), which helps,
   but only keep there what the bot needs.
6. **A bot awake all night with real orders.** Bugs cost money. Hence practice site, caps and stop switches.
7. **Rules change.** Kraken doubled small-account coin fees in July 2026 with little notice. EU rules on
   price bets for ordinary customers could tighten too.

## What this reuses from the repo

- `outside/funding.py`: already reads Kraken price-bet holding fees, hourly prices and coin prices.
- `outside/crossx.py`: already reads Kraken's order books next to 7 other exchanges.
- `exam.py` and `backtest/ledger.md`: the same exam and the same list for every idea.
- `store.py`: the shared price store for the history files.
- The speed box's per-second Binance and Coinbase prices, and `outside/hlbid.py`'s Hyperliquid recordings:
  outside prices to compare Kraken against.
- `live/`: the whole real-money safety kit, and `dashboard.ext_row` for showing a new kind of test as a
  normal card.
- Lessons that carry over: read the biggest wins one by one; rules found by looking need unseen weeks;
  count fills at prices people really paid; state the ceiling up front.

## Sources (read 6 Dec 2026)

- Licences: support.kraken.com "Where is Kraken licensed or regulated?", kraken.com/legal/eea-terms
- Fees: kraken.com/pro/fees, support.kraken.com "Cross-platform fee tiers" (the July 2026 change),
  "Spot trading pairs eligible for maker fee rebates", "How do stablecoin/FX fees work?"
- Price bets for EU customers: support.kraken.com "Derivatives eligibility requirements (EEA)",
  "Derivatives margin schedule & maximum leverage for EEA clients", "Multi-collateral Derivatives contracts"
- Bot limits: docs.kraken.com "Spot Trading Limits", "Spot REST Rate Limits"
- Tools: freqtrade.io "Exchange-specific notes", hummingbot.org/exchanges/kraken,
  nautilustrader.io/docs/latest/integrations/kraken, docs.ccxt.com, docs.kraken.com/home/cli
- Our own earlier work: `backtest/outside_funding.md`, `backtest/outside_crossx.md`, `backtest/hlbid.md`,
  `backtest/kperps.md`
