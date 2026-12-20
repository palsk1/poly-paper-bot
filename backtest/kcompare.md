# Every Kalshi crypto bid card next to the real bot (7 Dec 2026)

Jan's ask (7 Dec): "Based on all the kc maker crypto strategies data so far, would you tweak the live bot? kc mid fast seems to be raking in money. What cushion does it use and what does our live bot use?"

**Short answer: don't change the real bot yet.** kc_maker_mid_fast has 4 days behind it, two great days carry it, and with the real bot's "pause after 2 lost bids" rule it would have made $7.55 in those 4 days, not $68. The real bot is doing what its history said. Look again around 12 Dec, when the fresh-week replay is due.

Data: paper cards from `state/tracks.json` (finished bets, by finish day, up to the end of 6 Dec UTC); real bot from its own log (`kalshi-2026{11,12}.jsonl.gz` in palsk1/poly-live-logs), bought bids only. Verdicts from `exam.score` (live cards, rule fixed beforehand, so `prereg=True`).

## What "cushion" means

Every card bids on the side that is winning a 15-minute coin round, at 95c or more, in the last few minutes. The cushion asks: how far is the coin from the start price, counted in "usual moves until the close"? A cushion of 2.3 means the coin would need a move more than twice as big as usual to flip. A cushion of 1.5 lets it bid on closer calls: many more bids, but more of them lose.

## The settings side by side

| Card | Cushion | Price | Time left | Looks | Bid |
|---|---|---|---|---|---|
| **Real bot** (live/, Jan's AWS box) | 2.0 on Binance AND 2.3 after moving Binance onto Kalshi's price | 95c+ | 0.75-5.5 min | every ~15 s | a tenth of the account, max $20 (now about $8.70); pauses for the day after 2 lost bids |
| kc_maker_safe_usd (its paper twin) | 2.0 on Binance AND 2.0 on Kalshi's price | 95c+ | 0.75-5.5 min | every 5 min | $10 |
| **kc_maker_mid_fast** | **1.5 on Kalshi's price only** | 95c+ | 0.75-5.5 min | every 15 s | $10 |
| kc_maker_mid | 1.5 on Kalshi's price only | 95c+ | 0.75-5.5 min | every 5 min | $10 |
| kc_maker | none | 95c+ | 0.75-5.5 min | every 5 min | $10 |
| kc_maker_safe | 2.0 on Binance only | 95c+ | 0.75-5.5 min | every 5 min | $10 |
| kc_maker_safe_kprice | 2.0 on Kalshi's own settle number | 95c+ | 0.75-5.5 min | every 5 min | $10 |
| kc_maker_safe_usd_10m | 2.0 and 2.3 (like the real bot) | 90c+ | 0.75-10 min | every 5 min | $10 |
| kc_maker_pct | none | 95c+ | 0.75-5.5 min | every 5 min | a tenth of its pot ($250 start), max $100 |
| kc_maker_safe_usd_nobtc | real bot's rule, without Bitcoin | 95c+ | 0.75-5.5 min | every 5 min | $10 |
| kc_maker_safe_usd_new | real bot's rule, NEAR and Zcash only | 95c+ | 0.75-5.5 min | every 5 min | $10 |

All cards trade the same 7 coins (Bitcoin, ETH, SOL, XRP, DOGE, HYPE, BNB) unless the row says otherwise. Non-crypto cards (fxmetal, oil, temperature, natural gas) are left out.

## Results so far (from each card's start to 6 Dec)

| Card | Days | Avg a day | Worst day | Lost bids / bids | Per $100 bet | Exam |
|---|---|---|---|---|---|---|
| **Real bot** (bids $4 then $5-9) | 15 | +$3.55 | -$4.67 | 6 / 2,293 | +$0.47 | (real money) |
| kc_maker_safe_usd | 25 | +$3.01 | -$6.94 | 2 / 1,804 | +$0.42 | Looks real |
| **kc_maker_mid_fast** | 4 | +$17.06 | -$25.67 | 23 / 1,474 | +$0.47 | Ahead, but could be luck |
| kc_maker_mid | 11 | +$1.43 | -$46.19 | 14 / 1,570 | +$0.10 | Ahead, but could be luck |
| kc_maker | 28 | +$6.57 | -$27.64 | 74 / 6,182 | +$0.30 | |
| kc_maker_safe | 28 | +$5.06 | -$5.77 | 17 / 3,113 | +$0.46 | Looks real |
| kc_maker_safe_kprice | 18 | +$2.53 | -$7.47 | 7 / 1,666 | +$0.28 | |
| kc_maker_safe_usd_10m | 12 | +$3.84 | +$2.53 | 0 / 679 | +$0.69 | Looks real |
| kc_maker_pct ($250 pot) | 10 | -$3.36 | -$84.17 | 30 / 2,107 | -$0.08 | |
| kc_maker_safe_usd_nobtc | 10 | +$1.58 | +$0.26 | 0 / 408 | +$0.39 | |
| kc_maker_safe_usd_new | 10 | +$0.76 | +$0.10 | 0 / 195 | +$0.40 | |

"Per $100 bet" is the fair way to compare cards with different bid sizes: almost every card makes 40-50c per $100 it bets. The looser cards make more a day only because they bid more often, and they pay for it with bad days.

## The same 4 days for everyone (3-6 Dec)

| Card | 3 Dec | 4 Dec | 5 Dec | 6 Dec | Total | Lost bids |
|---|---|---|---|---|---|---|
| kc_maker_mid_fast | -$4.22 | +$54.97 | +$43.17 | -$25.67 | **+$68.25** | 23 |
| kc_maker_mid_fast with the real bot's 2-lost-bids pause | -$24.09 | +$21.45 | +$7.03 | +$3.16 | **+$7.55** | |
| kc_maker | | | | | +$27.25 | 10 |
| Real bot (bids $6-9) | +$0.17 | +$7.89 | +$9.43 | +$2.32 | **+$19.81** | 2 |
| kc_maker_safe | | | | | +$17.28 | 1 |
| kc_maker_safe_usd_10m | | | | | +$16.12 | 0 |
| kc_maker_mid (same rule as mid_fast, slow looks) | -$6.11 | -$4.57 | +$14.53 | +$2.80 | +$6.65 | 5 |
| kc_maker_safe_usd (paper twin) | -$6.94 | +$2.12 | +$3.60 | +$4.30 | +$3.08 | 1 |

## Why not copy kc_maker_mid_fast now

1. **Four days, two of them carry it.** 4 Dec +$55 and 5 Dec +$43; 3 Dec and 6 Dec lost. The second half of its bets made $0.01 per $100. The exam says it needs about 10,000 more bets (end of March) to know.
2. **The same rule looking slower was flat.** kc_maker_mid has the same 1.5 cushion and made +$1.43 a day over 11 days, with a -$46 day. The 6 Dec re-run of the history replay (`backtest/kfirst.md`) also found that looking faster adds nothing for the 1.5 cushion.
3. **It loses about 6 bids a day.** Each lost $10 bid costs about 22 winning bids. The real bot pauses after 2 lost bids a day, so on mid_fast's bets it would have stopped early on 3 of the 4 days: +$7.55 instead of +$68.
4. **Its losses sit exactly where the real bot refuses to bid.** 21 of its 23 lost bids had a cushion under 2.3. The other 2 (BTC 3 Dec 14:47, HYPE 6 Dec 17:32) were the same windows the real bot lost.
5. **Its profit by cushion zigzags**, which is what luck looks like: cushion under 1.75 made +$91.54 (7 lost), 1.75-2.0 lost $39.69 (11 lost), 2.0-2.3 made +$10.14, 2.3+ made +$6.26.

## What the real bot is doing

+$53 in 15 days, +47c per $100, 6 lost of 2,293 bought bids: right on its history (about 45-55c per $100, about one lost bid in 300-400). It also beat its own 5-minute paper twin on 3-6 Dec (+$19.81 at $6-9 bids against +$3.08 at $10), partly because looking every 15 s catches more safe bids and partly because the twin's one lost bid on 3 Dec cost it $6.94. Its daily dollars grow by themselves as the account grows, since every bid is a tenth of the account.

Rough ceiling (from `backtest/bigbets.md` and the 6 Dec `kpart.md`): about $15 a day at most, at about $700 in the account (bids about $70; past that, sellers run out). A bad day at that size is two lost bids, about -$140, before the pause kicks in. Today it makes about $3-9 a day on $87, and a bad day is about -$17.

## The one to watch

`kc_maker_safe_usd_10m`: the real bot's cushion, but also bidding from 10 minutes left and at 90c+. 12 days, 0 lost bids, +69c per $100 (the best of all cards), "Looks real", +$16.12 on 3-6 Dec against the paper twin's +$3.08. 0 lost bids in 679 is partly luck (the history says about one in 300-400). If it holds to about 20 Dec (about 1,200 bids), it is the first real-bot change worth asking Jan about. It looks every 5 minutes; the real bot would look every 15 s, which caught more close calls before, so it would need a fast-loop twin first.

## Recommendation

- Real bot: no change now. Keep the 2.3 cushion and the 2-lost-bids pause.
- kc_maker_mid_fast: keep running. Re-judge at the fresh-week replay (about 10-12 Dec) and again on about 20 Dec.
- If Jan wants to move sooner, the cheapest test is a paper card with the real bot's exact rule plus the 10-minute window (`kc_maker_safe_usd_10m` with 15-s looks), not a lower cushion.

## Re-check, 20 Dec (Jan asked for it on 7 Dec)

Fresh days only: 7-19 Dec (13 days), same method. It was a rough two weeks for every crypto card: the same moves hit them all at once (on 14 Dec 14:46 Bitcoin, ETH and SOL flipped together).

| Card | Bids | Lost bids | Total | Avg a day | Worst day | Per $100 bet | With the 2-lost-bids pause | Exam |
|---|---|---|---|---|---|---|---|---|
| **Real bot** (bids about $5-9) | 1,928 | 12 | **+$18.66** | +$1.44 | -$18.21 (14 Dec, 4 lost) | +$0.15 | (it has the pause) | (real money) |
| kc_maker_safe_usd (paper twin) | 950 | 4 | +$11.51 | +$0.89 | -$24.71 | +$0.12 | +$10.17 | Ahead, but could be luck |
| kc_maker_safe_usd_new (NEAR, Zcash) | 264 | 0 | +$10.21 | +$0.79 | +$0.41 | +$0.39 | +$10.21 | Ahead, but could be luck |
| **kc_maker_safe_usd_10m** | 813 | 6 | **-$3.93** | -$0.30 | -$43.43 | -$0.05 | +$13.65 | Behind, but could be bad luck |
| **kc_maker_mid_fast** | 4,764 | 96 | **-$3.53** | -$0.27 | -$48.71 | -$0.01 | +$42.35 | Behind, but could be bad luck |
| kc_maker_safe | 1,316 | 12 | -$3.00 | -$0.23 | -$38.03 | -$0.02 | +$12.61 | Behind, but could be bad luck |
| kc_maker_safe_usd_nobtc | 610 | 3 | -$3.10 | -$0.24 | -$17.40 | -$0.05 | -$3.79 | Behind, but could be bad luck |
| kc_maker_safe_kprice | 1,199 | 9 | -$7.82 | -$0.60 | -$42.69 | -$0.07 | -$14.56 | Behind, but could be bad luck |
| kc_maker | 2,717 | 42 | -$12.05 | -$0.93 | -$59.89 | -$0.05 | -$42.66 | Behind, but could be bad luck |
| kc_maker_mid | 1,927 | 27 | -$68.86 | -$5.30 | -$47.87 | -$0.36 | -$51.75 | Behind, but could be bad luck |
| kc_maker_pct ($250 pot) | 2,653 | 42 | -$136.29 | -$10.48 | -$141.09 | -$0.27 | -$118.62 | Behind, but could be bad luck |

Whole life so far: kc_maker_safe_usd_10m +$42.20 in 25 days (6 lost of 1,492, +29c per $100, "Ahead, but could be luck"); kc_maker_mid_fast +$64.73 in 17 days (119 lost of 6,238, +11c per $100, "Ahead, but could be luck"), all of it from its first 4 days.

What it means:
- **The 10-minute card is no longer a candidate.** Its 0 lost bids in 679 was luck, as feared: 6 lost in the next 813, and it gave back its lead. No reason to ask Jan for this change.
- **mid_fast's +$68 was the lucky start.** Over the fresh 13 days it made nothing on 4,764 bids with 96 lost. Its pause number (+$42) looks better, but only because its bad days come in bunches; it is still 17 days of a card that was flat once the lucky start ended.
- **The real bot came out on top of the group** in a bad stretch: +$18.66, while most paper cards lost. All 12 of its lost bids had a cushion of 2.3 or more, so no bigger cushion in this family would have dodged them cheaply.

**Recommendation: still no change to the real bot.** Nothing in the kc_maker family is better than what it runs. Next natural look is the 1 Jan decision.
