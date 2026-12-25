# Soccer during the game on Kalshi (24 Dec 2026)

**Verdict: FAILS.** Waiting on the safe side late, the trick that worked in basketball, looked good on the older games
and lost on the sealed ones. Goals do not make prices jump too far. Draws tick down at a fair price.

- **Most it can make a day:** nothing we can count on. All dates together $1.35 a day at $50 a game, but the sealed games lost $2.11 a day.
- **Money needed:** $300 ($50 a game).
- **Where it stops growing:** about $250 a game on the older games. Rough guess, and it no longer matters.
- **Bad day:** -$100 at $50 a game (two lost games).

Data: 7,474 games in 28 leagues and cups, 9 Aug 2025 to 22 Dec 2026, Kalshi prices by the minute, ESPN goal times.
For the waiting test also 16 million real trades from the last part of the games. Sealed: games from 1 Sep 2026 on.

## The rule that got closest (T)

From about minute 65 to 90, bid on "the team that is behind does not win", at 80c to under 98c.
Bid only when a goal model says it is worth 2.5c or more above the best bid, and the price did not just drop.
Up to $50 a game, held to the end. Rule M is the same on any side of the two team markets at 85c+ with a 4c gap.
Exact words: `soccer_rule.md`, pushed before the sealed games were scored.

| Dollars per $100 | T games | T | T luck range | M games | M | M luck range |
|---|---|---|---|---|---|---|
| Older games (chosen here) | 752 | +$2.72 | +$1.29 to +$4.16 | 698 | +$3.41 | +$1.43 to +$5.38 |
| **Sealed games** | 287 | **-$1.70** | -$4.96 to +$1.55 | 245 | **-$1.86** | -$5.92 to +$2.21 |
| All | 1,039 | +$1.43 | +$0.04 to +$2.83 | 943 | +$1.98 | +$0.17 to +$3.80 |
| All, first / second half | | +$2.78 / +$0.20 | | | +$3.28 / +$0.75 | |
| All, 1c more | | +$0.35 | -$1.03 to +$1.73 | | +$0.85 | -$0.94 to +$2.65 |
| All, without best 5 games | | +$1.32 | -$0.08 to +$2.72 | | +$1.89 | +$0.06 to +$3.71 |
| All, never first in line | | +$1.24 | -$0.28 to +$2.75 | | +$2.21 | +$0.27 to +$4.15 |

T lost 33 of 752 older games and 28 of 287 sealed games. The losses are real comebacks, two late goals by the team behind.
Bids with no gap asked, any side at 85c+: -$1.32 per $100 on 4,300 older games, -$1.91 on 2,107 sealed games.
The model did sort good from bad on the older games. On the sealed ones the "trailing team" part of that was gone.

## After a goal

Prices are done moving within about a minute. From 60 seconds after ESPN's stamp the middle price drifts less than 1c
in the next 10 minutes for goals before the 45th minute (+0.6c for an underdog that takes the lead first).
The buy-sell gap is about 2c and the fee comes on top. Buying either side at the offer lost in nearly every group.
Best group: the draw after the favourite goes one up in minutes 45 to 70, +$11.42 per $100 on 806 bets, luck range -$2.26 to +$25.09. One of about 80 groups, so luck.
Trap: after minute 70 the drift numbers look big because finished markets lose their quotes. Don't use them.

## Level games ticking down

The draw price follows the clock within a cent or two at 0-0 and 1-1, minute 5 to 90.
Buying the draw: -$7.54 per $100 before half-time at 0-0, -$0.56 from minute 75. Betting against it: -$3.62 and -$14.41.

## Control: draws bought the day before (the soccer_draw paper card)

Every Kalshi match in 40 leagues and cups since August 2025, no volume filter: 11,042 draw markets, one look at the hourly price nearest
24 hours before the planned kick-off, bought at the real offer plus fee, 15c to 50c.

| Which games | Bets | Per $100 | Luck range |
|---|---|---|---|
| **All games (fair test)** | 10,282 | **-$8.51** | -$11.11 to -$5.92 |
| All games, 1c more | 10,282 | -$11.89 | -$14.38 to -$9.40 |
| Buy-sell gap 3c or less | 8,714 | -$6.21 | -$9.07 to -$3.35 |
| Draw at 22 to 32c | 8,092 | -$6.33 | -$9.20 to -$3.46 |
| Games from 10 Nov 2026 | 1,297 | -$4.33 | -$11.88 to +$3.22 |
| Cheating: final volume 10,000+ | 8,456 | +$3.79 | +$0.81 to +$6.77 |
| Cheating: final volume 100,000+ | 3,159 | +$28.12 | +$22.78 to +$33.46 |

Draws came in 25.5 times in 100 and the middle price was 25.3c. That is a fair price, and the gap plus fee is the loss.
Keep only markets that ended up busy and a big fake profit appears: a draw market trades a lot late exactly when the game is still level.
So a list filtered by final volume can make soccer_draw look good with nothing behind it. This is Kalshi, not Polymarket, where the card bets.
It shows the trap is big enough to explain the card's history, not that Polymarket draws are fair. Polymarket's full list needs the same test.

## Versions and traps

- About 420 versions looked at. All choosing on the older games.
- ESPN lists only goals that stood. A goal later ruled out makes the price dip while the list already "knows". Both rules skip a side whose bid fell 4c+ in 10 minutes.
- Minute prices alone flattered the bid (+$2.20 per $100 for a 4c gap against +$1.39 on real trades).
- Added time is worth nothing here: +$0.12 per $100 for a 3c gap. We don't know how much is left, others do.
- Waiting costs a fee in EPL, La Liga, Serie A, Bundesliga, Ligue 1, Champions League and World Cup. Free in the rest.
- Left out: about 3,000 games in smaller leagues where ESPN gives no clock times, 37 cup games with extra time.

## Not checked

Polymarket during the game. Totals and both-teams-to-score markets. Live order books: our place in line is guessed from trades.

## Re-run

`STORE_TAG=gap-store GITHUB_REPOSITORY=palsk1/poly-paper-bot python3 store.py pull bt_cache/gap_soccer`, same with `gap-store-soccer`,
`mkdir -p /tmp/soccer`, `python3 gaps/soccer_look.py build` (then `goal 60`, `level`, `late`), `gaps/soccer_tape.py look` and `final`, `gaps/soccer_draw.py`.
