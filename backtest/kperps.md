# Kalshi's "Invest" page: perps with leverage (3 Dec 2026)

Script: `outside/kperps.py` (probes `out_kperps_docs`, `out_kperps_scan`, `out_kperps_fetch`, then `report`
locally; data in the price store, `bt_cache/out_kperps/`). Research only. No account, no key, no orders.
Jan's ask: "deep research about Kalshi's invest page. It's up or down with up to 14x leverage."

**Short answer for Jan: nothing here for us. Don't put money in.** It is a well-built casino table for guessing
whether a price goes up or down, with borrowed money. Our one working trick (wait with a patient bid, pay no fee)
does not exist here: on this page the patient side pays a fee that is bigger than the gap it earns.

The four lines (rough guesses), for the best idea found (collect the "funding" on Bitcoin with a hedge):
- Most it makes in an average day: **about 4 cents** on $300 (measured, 184 days). A savings account pays 2 cents.
- Money needed: $300, half on Kalshi and half in the coin somewhere else.
- Bet size where it stops growing: it doesn't stop, it is just small at any size we have.
- A bad day: about -$5 to -$10 if a price spike closes the Kalshi side before the hedge is fixed.

## What it is, in plain words

- A **perp** is a bet on a price with no end date. You pick "Buy" (price goes up) or "Short" (price goes down).
- **Leverage** means borrowed size. With $100 of your own money at 14x you hold a $1,440 bet. A move of $1 in
  every $100 then wins or loses you $14.40.
- 143 markets on 3 Dec: 103 stocks, 19 coins, 6 metals, 6 currency pairs (new that day), 4 oil and gas, 5 indexes.
- It is big. About $2.7 billion changed hands in the last 24 hours, $929 million of it Bitcoin.
  Stock perps opened on 5 Nov, Bitcoin in June, gold and silver in September.

| Kind | Top leverage on 3 Dec | Traded in 24 h | Gap between buy and sell price, per $100 |
|---|---|---|---|
| Stocks (NVIDIA, Tesla...) | 1.5x to 5x | $614 million | about 4c (NVIDIA 2c) |
| Coins | 1.6x to 5.7x (Bitcoin 5.7x) | $1,756 million | Bitcoin and Ether 0.6c, small coins 2-14c |
| Metals | 4.5x to 14.4x (**gold is the 14x**) | $156 million | gold 0.3c, silver 4c |
| Indexes (US 500, US Tech 100) | 10x to 12x | $136 million | about 1c |
| Oil and gas | 3.5x to 6.8x | $6 million | 2-8c |
| Currency pairs (EUR/USD, USD/JPY...) | **26x to 42x** | $2 million | 1-4c |

The little lightning number next to each name on Jan's screenshot is that market's top leverage.

## The rules that matter

1. **Fee.** 12c per $100 of the *whole bet* when you take a price, 5c per $100 when you wait with an order. Paid
   when you open and again when you close. Cheaper only from $100,000 traded in a month. (Kalshi fee list, 7 Jul 2026.)
   - The fee is on the borrowed size, not on your own money. Gold at 14.4x: $100 of your money holds $1,440.
     Open and close by taking prices: **$3.46 gone** before the price has moved. Bitcoin at 5.7x: $1.37.
2. **Funding.** A payment between the two sides that keeps the perp near the real price. When the perp trades above
   the real price, buyers pay shorts. Coins: every 8 hours. Everything else: once a day (stocks at 4 PM New York).
   It is not a fee to Kalshi. Top size: $2 per $100 per payment ($1 for oil and gas). Tiny gaps count as zero.
3. **Being closed out ("liquidation").** You must put up a deposit. If your loss eats about a quarter of it, Kalshi
   closes the bet for you with a market order, 24 hours a day. You get back what is left (about three quarters,
   minus the fee and whatever the rushed sale costs). No extra penalty is listed. In a crash you can lose more than
   the deposit ("losses in black swan scenarios can exceed posted margin", Kalshi's own words).
   - The numbers from Kalshi's API: you open with 1.3 times the "must keep" deposit, and you are closed at 1.0 times.
4. **Order kinds.** Wait at a price, take now, wait-only, close-only, take-profit, stop-loss, trailing stop.
5. **Hours.** Coins, gold and silver never close. The rest: Sunday 6 PM to Friday 5 PM New York. Stocks and oil
   also pause 5-6 PM. A stop-loss does nothing while a market is closed.
6. **Smallest bet.** About $5 on Bitcoin (one contract). Stocks and currency pairs allow parts of a contract, so cents.
7. **Money.** The perps account is separate from the prediction balance. You move money between them yourself.
8. **API.** Prices, order lists, trades, funding history: public, no key (`/trade-api/v2/margin/...`). Orders need
   a key, like the prediction side. A bot is possible. That is not the problem.

## How fast top leverage gets you closed out

Opened at a random hour at the top leverage, history from each market's first day. "Closed out" means the price
moved far enough against you to eat a quarter of the deposit.

| Market | Move that closes you | Buy: closed within a day | Buy: within a week | Short: within a day | Short: within a week |
|---|---|---|---|---|---|
| Gold, 14.4x | $1.60 per $100 | 30 of 100 | 89 of 100 | 18 of 100 | 51 of 100 |
| US Tech 100, 11x | $2.00 | 42 of 100 | 87 of 100 | 22 of 100 | 69 of 100 |
| US 500, 12-15x | $1.60-1.90 | 19 of 100 | 64 of 100 | 6 of 100 | 33 of 100 |
| Silver, 7x | $3.00-3.30 | 23 of 100 | 81 of 100 | 14 of 100 | 45 of 100 |
| Bitcoin, 6x | $3.80-4.10 | 9 of 100 | 45 of 100 | 7 of 100 | 38 of 100 |
| NVIDIA, 3-4x | $5.50-7.20 | 46 of 100 | 92 of 100 | 9 of 100 | 40 of 100 |
| EUR/USD, 38x | about 60c | too new (opened 3 Dec) | | | |

Buys look worse than shorts because prices fell in these weeks, not because shorting is safer. Read it as: at top
leverage **most bets are closed out inside a week, whichever side you pick**. Being right about the direction in
the end does not help if the price wobbles the wrong way first. At 38x on a currency pair a wobble of 60 cents in
$100 is a normal afternoon.

## The ideas, tested

**1. Collect the funding (short the perp, own the real thing).** Shorts were paid on most days:

| Market | Shorts got, per $100 a day | Days | Days it went the other way |
|---|---|---|---|
| Bitcoin | 2.5c | 184 | very few (but zero on half the payments) |
| Gold | 2.7c | 84 | 6 in 100 |
| Silver | 2.3c | 84 | none |
| US 500 / US Tech 100 | 0.9c / 1.0c | 58 / 50 | 14-28 in 100 |
| Ether | -0.1c (shorts paid) | 184 | |
| Big stocks | 0 to 0.8c | 28 | |

It moves a lot by month (Bitcoin: 0.8c in July, 5.0c in October, 1.9c in November; gold 4.5c in November, 1.2c now).
- $150 short on Kalshi + $150 of Bitcoin held elsewhere, 3 Jun-3 Dec: **+$7.00 of funding**, about $1.56 of fees,
  so about **+$5.44 in six months on $300. 4 cents a day.** Gold the same way: 4c a day. Before Swedish tax, which
  takes most of it (the winning side is taxed in full, the losing side only counts 70 in 100).
- Exam: "Ahead, but could be luck" (+$0.01 per $100 a day; one bad event wipes out years of it).
- Without the hedge it is just a bet that the price falls. A normal day moves an unhedged $150 of Bitcoin by $1.63,
  forty times the funding. Bitcoin's worst day in the data: -$17.
- Same answer as the 27 Nov funding dig on Binance, Hyperliquid and Kraken. **Dropped.**

**2. Perp against the real price.** By the second, last 12 hours, 13 markets: the perp sat within 5c per $100 of the
real price nine times in ten (Bitcoin, Ether, gold, NVIDIA; currency pairs within 2c). A round trip costs 24c.
The gap was bigger than 24c in almost none of 28,000 seconds on Bitcoin, 6 in 1,000 on Solana. **Nothing to grab.**

**3. Wait with patient orders (what works for us on the 15-minute windows).** There, waiting is free and the price
gap is 1c on a $1 bet. Here, waiting costs 5c per $100 each way (10c for a round trip) and the gap you would earn
is 0.3c (gold), 0.6c (Bitcoin), 1c (indexes), 2-4c (stocks, currency pairs). **You pay more than you earn in every
market.** Only firms trading $30 million+ a month get the fee down to about 1c. Dropped by arithmetic.

**4. Two near-twins inside Kalshi (short one, buy the other, collect the funding difference).**
- US Tech 100 against QQQ: +0.6c a day per $100, 28 days, 8 days negative. Four fees to get in and out cost 20-48c,
  so one to two months just to earn the fees back. The two prices wobble 18c apart on a normal day.
- US 500 against SPY: -0.2c a day. Gold against silver: not twins at all (drifted $16 apart per $100).
- Too small, too few days. Dropped.

**5. Does funding tell where the price goes next?** 7,500 coin payments, 1,000 stock days: after "buyers pay",
"shorts pay" or "zero", the next move is the same within luck. No.

**6. Hedging the 15-minute bots with a perp** (the real Kalshi bid, `kc_maker_fxmetal`). Those bets win about 40c
on $10 and lose $9.60 when the price crosses the line in the last minutes. That crossing is a move of a few cents
per $100. To win $9.60 back from a move that small the perp bet would have to be tens of thousands of dollars,
and its fee alone ($10-50) is more than the 40c we are protecting. **No.** And "do other markets warn us in time"
was already answered no on 2 Dec (`backtest/kwarn.md`); the perp is one more copy of the same price.

**7. The 7-a-year bonus.** Kalshi pays 7 per 100 a year on money in the perps account, for accounts that hold open
bets in 8 named perps (Bitcoin, Ether, Solana, HYPE, gold, silver, US 500, US Tech 100). On $300: $21 a year,
6 cents a day, and you must hold about $450 of open bets to get it. Written for US customers, can end with a
week's notice. Not worth the risk of the open bets.

**Backward look (what would have won):** short everything at low leverage from November, because stocks, coins and
metals all fell. That is one lucky month of direction, not a rule. Nothing else stood out.

## Can Jan use it from Sweden?

- **Not clear, and I can't check it from here.** Kalshi's own pages say perps are for US residents, and for
  "eligible jurisdictions, to the extent permitted". One outside site reports a sign-up message seen in Ireland:
  "In your region, Kalshi is available for Perpetuals trading only". Jan's account shows the page, but seeing the
  page is not the same as being let into the perps account: that needs an application with questions, and Kalshi
  can say no.
- **EU rules.** For ordinary customers the EU caps this kind of bet at 2x on coins, 5x on stocks, 20x on gold and
  indexes, 30x on the main currency pairs, and the seller must hold an EU licence. Kalshi offers 5.7x on Bitcoin and
  42x on USD/CAD and has no EU licence that I found. The rule aims at the seller, not the customer. Not legal
  advice; Jan handles this part himself.
- **Tax in Sweden:** wins taxed 30 in 100, losses count only 70 in 100. A strategy of many small wins and losses
  around zero loses after tax.

## What is reusable

- `outside/kperps.py fetch` pulls everything public in about 8 minutes (143 markets, every funding payment since
  3 Jun, hourly prices since each start, 1-minute prices of 13 markets for 5 days, trades, the per-second gap to the
  real price for 12 hours).
- Kalshi's perps feed gives a free per-second price for gold, silver, EUR/USD, USD/JPY and the indexes
  (`reference_price` in `/margin/markets/<ticker>`), no key.

## Traps

- Prices are per contract, not per coin (Bitcoin contract = 0.0001 BTC, stock contract = 0.02 share).
- The fee list page on kalshi.com shows only prediction fees; the perps fees are in the PDF.
- Funding of exactly 0 is common (tiny gaps are rounded to zero), so "average funding" hides long flat stretches.
- XRP's hourly prices hold one wild print (a $62 "day" on $150); check single prints before trusting a worst day.
- The top leverage changes without notice (gold showed 13.7x to 15.2x on different days).

## Second look: the currency pairs only (10 Dec, `python3 outside/kperps.py fx`, Jan's screenshot of the Currencies tab)

One week of data (3-10 Dec): EUR/USD, USD/JPY, USD/CAD, GBP/USD, AUD/USD (EUR/CHF is listed but has no prices yet).
Top leverage 26x (USD/JPY) to 43x (EUR/USD buys). EUR/USD trades about $9.6 million a day, the rest $0.5-2 million.
The real price is Pyth's FX feed. Trading Sunday 6 PM to Friday 5 PM New York, funding once a day at 11 AM New York.

**Short answer for Jan: still nothing.** The pairs move too little for the fee, the funding is tiny, and the leverage
mostly just gets you closed out faster.

| Pair | Gap buy/sell per $100 | Normal 1-hour move | Normal 1-day move | Funding, average per $100 a day | Top leverage: closed out within 3 days (buy / short) |
|---|---|---|---|---|---|
| EUR/USD | 1.8c | 4.6c | 12.9c | 0.15c (longs pay) | 14 of 83 / 22 of 83 |
| USD/JPY | 0.6c | 4.3c | 21.2c | -0.63c (one day of -4.4c) | 37 of 66 / 0 of 66 |
| USD/CAD | 0.7c | 4.9c | 23.9c | 0.16c | 22 of 41 / 10 of 41 |
| GBP/USD | 2.3c | 4.6c | 15.4c | -0.05c (6 of 7 days zero) | 0 / 0 |
| AUD/USD | 1.5c | 7.5c | 19.8c | 0.03c (6 of 7 days zero) | 11 of 26 / 0 of 26 |

What was tested:
1. **Fee against moves.** Taking a price in and out costs 24c per $100 of the whole bet plus the gap. A normal hour moves
   4-8c, a normal day 13-24c. So the price has to move more than a whole normal day your way just to pay the fee.
2. **Fade or follow a quick move** (15-min move of 10c/20c/40c+, hold 1 hour, real fees): 12 of 15 versions lose 4-77c per $100;
   the 3 "winners" are 1-2 bets each. Nothing.
3. **Perp against the real price, by the second, last 24 hours:** 99 in 100 seconds within 6c per $100, never once 24c+
   in 86,400 seconds per pair. Nothing to grab.
4. **Collect the funding (the "carry").** Kalshi's own filing says the funding should settle near the interest-rate gap
   between the two currencies. Measured: 0.15c per $100 a day on EUR/USD. On $300 at 10x ($3,000 bet) that is about 4-5c
   a day, and the fee to get in and out ($7.20) takes about 5 months to earn back, while a normal day swings the bet by
   about $4. Hedging it elsewhere pays the same interest gap back, so a safe version earns about zero.
5. **Weekend reopen:** real currencies are closed too, the Sunday open jumped 0-3c per $100. Nothing.
6. **Patient orders:** 5c per $100 each way to wait, the gap you would earn is 0.6-2.3c. Loses by arithmetic, as on 3 Dec.

Four lines (rough guess, best idea = carry on EUR/USD at 10x): most it makes about 4-5c a day on $300; money needed $300;
no size where it stops, it is just small; a bad day about -$10 to -$15 (a 40-50c move per $100 on $3,000), and a 2-3
point move closes the whole $300.
