# Could kc_maker_fxmetal's losses have been avoided? (3 Dec 2026)

`k15x.py skips` (paper only; history from `bt_cache/nf/k15x/`, live bets from `state/tracks.json`). Jan: "Could the
fx metal losses have been avoided?"

## The live card so far (29 Nov 22:58 UTC to 3 Dec 14:43 UTC)

409 finished $10 bids, 5 lost, **+$21.56**. A win pays about 17c, a loss costs about $9.80, so one loss eats
about 56 wins. The 404 wins made about $70, the 5 losses cost $49.

| When (UTC) | Window | Side, price | Minutes left | Cushion | New York time of close |
|---|---|---|---|---|---|
| 30 Nov 12:12 | USD/CAD | No at 98c | 2.7 | 2.86 | 7:15 Mon |
| 2 Dec 13:14 | Palladium | Yes at 96c | 1.0 | 2.44 | 8:15 Wed (US ADP jobs) |
| 3 Dec 04:44 | Palladium | Yes at 98c | 1.0 | 2.57 | 23:45 Wed |
| 3 Dec 13:28 | Palladium | No at 97c | 1.75 | 2.53 | 8:30 Thu (US jobless claims) |
| 3 Dec 14:40 | Silver | Yes at 98.7c (behind others in line) | 5.0 | 2.33 | 9:45 Thu |

What they share: all 5 had a cushion under 3 (but so did 331 of the 404 wins), 3 were palladium (35 bets, history says
about 1 loss in 54 there), 3 closed at US data times, 2 were bids with a minute left.

## History check (58 days, 10 series, replayed like the 15-second loop)

Replay: first minute from 5 to 1 left where the rule passes, $10 bids, fills only from contracts really sold into
us. 8,349 bets, 108 lost, +$283 (+$4.91 a day). Each skip rule: bids skipped / of them lost / $ the skipped losses
cost / $ the skipped wins made / net (+ = the rule helps).

| Skip bids where... | History first half | Second half | Live card |
|---|---|---|---|
| cushion under 3 | 2904 / 34 / $332 / $541 / **-$208** | 3063 / 53 / $517 / $491 / **+$26** | 336 / 5 / $49 / $63 / **-$15** |
| cushion under 2.75 | 2228 / 25 / $245 / $434 / **-$189** | 2348 / 45 / $439 / $396 / **+$42** | 287 / 4 / $39 / $56 / **-$17** |
| 1.5 minutes or less left | 994 / 15 / $148 / $129 / **+$18** | 892 / 18 / $177 / $101 / **+$76** | 58 / 2 / $19 / $9 / **+$10** |
| 1.5 min or less AND cushion under 3 | 573 / 8 / $79 / $86 / **-$7** | 611 / 15 / $147 / $77 / **+$70** | 53 / 2 / $19 / $8 / **+$11** |
| palladium | 319 / 6 / $58 / $66 / **-$8** | 222 / 4 / $39 / $44 / **-$5** | 35 / 3 / $29 / $7 / **+$22** |
| palladium, platinum, copper | 926 / 19 / $185 / $191 / **-$6** | 682 / 20 / $195 / $129 / **+$66** | 65 / 3 / $29 / $14 / **+$15** |
| closes 17:00-17:59 New York | 109 / 4 / $39 / $23 / **+$16** | 94 / 5 / $49 / $23 / **+$26** | 8 / 0 / $0 / $3 / **-$3** |
| US data times (weekday closes 8:15-8:45, 9:45-10:15 NY) | 310 / 4 / $39 / $57 / **-$17** | 296 / 4 / $39 / $46 / **-$7** | 40 / 3 / $29 / $5 / **+$24** |
| price under 97c | 319 / 4 / $38 / $121 / **-$83** | 204 / 13 / $125 / $75 / **+$49** | 41 / 1 / $10 / $15 / **-$5** |

- Every replayed bid: 8,349 bets, +$283 (+$4.91 a day), exam "Ahead, but could be luck".
- Bids with more than 1.5 minutes left: 6,463 bets, 75 lost, +$378 (+$6.54 a day), exam "Looks real", both halves ahead.
- Only the last-minute bids: 1,886 bets, 33 lost, -$94 (-$1.63 a day), "Behind, but could be bad luck"; behind in 5 of
  9 weeks. Same idea from the 3-minute replay in `k15x.md`: one look at 3 minutes made +$287 on 3,970 bets, about the
  same money as the loop's 8,349.

## Verdict

- **News: no.** Palladium at US data times in history: 46 bets, 0 lost; all metals 346 bets, 4 lost, about the usual
  rate. The live cluster looks like chance.
- **Palladium: no.** History says palladium is about even; skipping it cost a little in both halves. 3 of 35 live is
  unlucky (about a 1 in 35 draw for that metal, but with 10 series, one bad series is not rare).
- **Higher cushion: no.** It would have caught all 5 live losses but given up more wins than it saved, live and in
  the first half of history.
- **The one lead: no bids in the last 1.5 minutes.** Helps in both history halves and on the live card (2 of 5 losses).
  Why it could be real: a window that only clears the bar in the last minute just had a move, and the cushion math
  shrinks with the time left, so it passes more easily. Found by looking (10 rules tried), small: about +$1.60 a day at
  $10 bids. The 17:00 New York hour (the daily FX/metals pause) also helped in history, but only ~200 bets.
- Ceiling (rough guess): about +$1.60 a day at $10 bids, +$8 at $50; no extra money needed (it only skips); stops
  growing where the card does (about $50-100 a bid); a bad day is unchanged or a bit better.

Nothing changed live. Jan picked "Twin card that stops at 1.5 min" (3 Dec): paper card `kc_maker_fxmetal_nolast` runs
beside kc_maker_fxmetal with the same rule but no bids with 1.5 minutes or less left; compare at the 12 Dec check.
