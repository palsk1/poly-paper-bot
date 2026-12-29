# kc_maker_jump's cushion on currencies, gold and silver (29 Dec 2026)

Jan's ask: a card for fx and metals that works like `kc_maker_jump`. Paper only, the live fx bot is unchanged.

**Rule picked before the fresh days were read (committed 29 Dec):** `kc_maker_fxmetal_core`'s bid, bar 2.3 kept, a usual
move = the larger of the last 10 minutes' and the last hour's. Paper card `kc_maker_fxmetal_jump`.
Data when it was picked: currency pairs to 18 Dec, gold and silver to 27 Nov.

- **Copying the crypto card straight is worse.** With its lower bar (1.8) old rounds made +$234 against +$453 for today's fx rule.
- **With the fx bar kept it is the same money with fewer hits:** +$435, 35 lost bids instead of 62. The bids it skips were
  worth almost nothing: 956 bids, 27 of them lost, +$19 together.
- **Don't expect more money.** The difference a day against today's rule is about zero (luck range -$1.39 to +$0.90).
- Found by looking at 16 versions. A usual move that also counts the last 4 hours, bar 2.0, looked about as good.

Limits: the replay looks once a minute, the card every 15 seconds. Fills come from real trade lists, but only as if
we were first in line at our price.

Tool: `fxjump.py`.

<!-- tables -->
