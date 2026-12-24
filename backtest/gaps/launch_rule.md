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

## The one rule (written 24 Dec 2026, before the sealed events were opened)

- **Markets:** Polymarket "Will X launch a token by <date>" and "X airdrop by <date>" (family `date` in `gaps/launch_test.py`; questions with "not" are left out).
- **The date** is the one in the question, not the site's end date (that is often a year or more later).
- **When:** look once a day, from one hour after the market opens, while 20 to 90 days are left to that date.
- **Buy No** the first time Yes is priced at 20c to under 80c. Price = middle of the newest trade on each side, no older than 2 days.
- **Cost:** the worst price anyone paid for No in the next 24 hours, plus 1c, plus the site's fee. If nobody bought No in those 24 hours, no bet that day, look again the next day.
- **Hold** to the result. One bet per market. All markets of one project are one group in the luck count.
- **Only markets whose date passed before 24 Dec 2026** count. Otherwise the early "yes, it launched" ones would be in and the still waiting ones out.
- **Dollars a day:** a $300 pot, $25 a bet at most, never more than what people really spent on No in those 24 hours, no bet under $5, no bet without free cash.
- Versions looked at before this pick: about 1,000 boxes (four families, both sides, price bands, moments).
- No second rule. Coin value (No ahead in the first half, well behind in the second), public sales (a few big wins carry it) and IPO ladders (No loses) already fail on the picking dates and their sealed events stay closed.
