# Gap 7, coin launches: what is sealed, and the final rules (written before looking)

24 Dec 2026. Paper only.

**Sealed part, fixed before any price was looked at.** Four families of Polymarket events, each cut by the time the event opened:

| Family | Events with a finished market | Picking | Sealed | Sealed from (event opened, UTC) |
|---|---|---|---|---|
| Coin value (FDV) one day after launch | 108 | 72 | 36 | 2026-03-03 16:58 |
| Coin launch / airdrop by a date | 172 | 114 | 58 | 2026-05-20 20:00 |
| Public sale: total commitments | 44 | 29 | 15 | 2026-07-08 13:50 |
| Company IPO closing market cap ladders | 81 | 54 | 27 | 2026-05-28 02:37 |

`gaps/launch_test.py` refuses to load sealed events unless asked. All ladders, dates and re-listed events of one project are one bet group.

**Final rules:** added below, and pushed, before the sealed events are opened.
