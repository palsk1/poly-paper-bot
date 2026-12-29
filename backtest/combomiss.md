# Combo house: what have we missed? (25 Dec 2026)

Jan: "research the Combo House now that there is a new model out. I want to see if we have missed something."
Data: everything our listener heard, 11 Nov-24 Dec (43 days, 197,525 sold parlays with a result, counted fairly).
Tool: `combomiss.py`. "Per $100" = per $100 of our own money at risk. Nothing live was changed.

## The short answer

1. **The house as we run it is still not worth real money.** We found no bug that hides a good result.
2. **We missed something else in the same place.** Other people buy a parlay from one pro and sell it to another pro
   about 3 seconds later, for more. Both prices are set before any game matters. Our log holds **21,918 such round
   trips in 43 days, 103 of them lost**. We had thrown away half the evidence, because the listener skips everyone
   who wants to sell.
3. **But it is small and it is shrinking.** All of it together was about $329 a day over the whole period and about
   **$68 a day in the last seven full days**, shared by 34 to 141 accounts a day.

## The find: buy from one pro, sell to another

How it works: an ordinary account can ask the pros for a price on any parlay, both to buy and to sell. The pros don't
agree with each other. Typical trip: buy at 23.0c, sell at 24.9c three seconds later, pay both fees, keep about 0.7c a share.

| | |
|---|---|
| Round trips, 11 Nov-24 Dec | 21,918, about 510 a day |
| Lost money | 103 (about 1 in 200) |
| Kept after both fees | $14,131 in total |
| Middle trip | $2.94 in, 11 cents out |
| Time between buy and sell | about 3 seconds |
| A day, whole period | $329 on average, $139 on a middle day |
| **A day, 18-24 Dec, everybody together** | **$84, $77, $57, $38, $55, $93, $69** |

Checks that it is real:

- **Same person on both sides: yes.** The public trade list (`combolosses.py buyers`, wallets kept as short hashes) shows
  13,390 trips since 2 Dec where one wallet did both sides, against 13,477 in our own log for about the same days.
- **They hardly ever get stuck.** The danger is buying and then finding no one to sell to. In 2,426 random other parlays these
  wallets had bought 8 and never sold 2. In the parlays where they do trade, about 3 in 100 positions kept some
  shares. In the last week those leftovers cost real money: counted to the end, the trips' $489 became $222. So more than
  half of the profit can go to leftovers in a bad week.
- **The odd price is the cheap buy, not the sale.** On two games they pay about 8c per $1 less than the single bets are
  worth, on one game 18c less (an ordinary buyer pays 1.5c more). They sell about 2c under, the same as every
  other seller gets. So one or more pros sell some parlays too cheaply. The day they fix that, it ends.
- 8 in 10 of all parlay sales back to the pros are this trick. It is not a side show there, it is the traffic.
- 9 in 10 trips are made before the games start, so it is a price difference and not a race on goals.

What we don't know, and paper can't tell us:

- **How many chances are left.** The log only shows trips somebody took. We may find that all are gone before we ask.
- Whether the pros' two prices can be seen before buying (it looks so, since almost no one gets stuck).
- Who the wallets are. 511 did at least one trip. Hundreds use exactly the same $2, so many may be one person with many accounts.
  We would use one account. The limit is 15 price requests a minute per account.

**Rough guess for one account:** $2 to $10 a day, nearer $2 if we are slow. The best single account made $3 to $21 a day in the
last week. Needs about $100, bets of $2 to $100. It stops growing at about $100 a ticket, and above $70 a day there is
nothing left to take. Bad day: one parlay we can't sell on, so $2 to $100 depending on the ticket.

**Next step if Jan wants it:** a listen-and-ask test on his server for a week: ask for a buy price and a sell price on the
same parlay, write both down, accept nothing. It answers the only open question: how often is there a gap when WE ask?
It needs a Polymarket account login on his server (his to make, never in this repo).
**Jan said yes the same day ("Ja bygg det"):** `quoter/asker.py`, start steps in `quoter/README.md`, pass rule in `backtest/combomiss_prereg.md`.

## Why the house itself still isn't good enough

**Taking the luck out.** Most of a parlay's result is whether favourites happened to win. Subtract each game's surprise and
what is left is what the house earns for being the house. (`combomiss.py luck`, the part after +- is the uncertainty.)

| Per $100 at risk | As it paid | Luck taken out |
|---|---|---|
| 3-6 games, all days | +$0.88 (+-0.64) | **+$0.70 (+-0.24)** |
| 3-6 games, from 14 Dec | -$3.02 | +$0.42 (+-0.54) |
| 2-4 games (main card) | -$1.78 | +$0.92 (+-0.20) |

- The bad week 14-20 Dec was mostly favourites winning. The pros lost $7 to $8 per $100 that week too.
- With 3-6 games there is a small real lead of about 70 cents per $100. At $1 a parlay that is about $3 a day on $300,
  with single days that swing about $33. Too little for too much noise.
- With 2 games, the "luck" was -$6.10 (+-1.33) and below $0 in every period. That isn't luck. The pros know when a single
  game's price is wrong and leave those sales to us. Don't read the main card's +$0.92 as money.

## What else was tested, and failed

Rules were written down first (`backtest/combomiss_prereg.md`), then scored once on 11-24 Dec.

| Idea | Search days | Check days | Answer |
|---|---|---|---|
| Only big tickets ($100+), 3-6 games | +$6.10 | **-$4.05** (exam's own count -$3.74) | Failed |
| Only tickets of $25+ | +$3.26 | -$5.08 | Failed |
| Parlays inside one game, copying the pros' price list | +$8.86 | **-$7.77** | Failed |
| Copy the pros' price list on ordinary parlays | no better than our own rule | not scored | Dropped |
| Use the pros' parlay price as a tip for the single games | loses $2 to $12 | not scored | Dropped: the price has moved 0.5c at most when we hear it, and the gap plus fee costs more |
| Buy parlays back from ordinary sellers | +$2 to +$7 (+-10) | not scored | Too few to say |
| Buy back "team wins + under 2.5 goals" | +$4.65 (+-2.8) on 313 | 7 parlays left since 11 Dec | The door has closed |
| Insure the house by betting on the single games | costs more than the lead | not scored | Dropped |

## Corrections to older notes

- `backtest/combos.md` said a user can't bet against parlays. That is out of date: a user can split $1 into both sides and sell the
  parlay through a price request, without the pros' 0.4-second race.
- `/v2/trades?condition=` wants the **first 64 characters** of a combo id. The full 66 answer "no trades", with no error.
- The listener skips price requests from sellers and doesn't save who asked (`requestor_public_id`). Both would be free to
  log. Not changed, since the listener is Jan's running test.

Trap: a list of finished round trips always looks too good, because the stuck ones aren't on it. Count what those
wallets bought and never sold before believing it.

Re-run: probe `cl_fetch`, probe `cl_buyers`, `python3 store.py pull bt_cache/cmbq`, then `combomiss.py luck | who | trips`.
