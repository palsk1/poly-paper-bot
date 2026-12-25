# Trying to break the late basketball bids (24 Dec 2026)

**Verdict: rule W (which team wins) HOLDS UP, but one cent worse takes away much of it. Rule P (point spreads) BREAKS.**
Everything was rebuilt from the raw lists with new code. Nothing is built as a bot. Runner-up behind pump prices.

## The four numbers I believe (rough, rule W)

- **Most it makes a day:** about $2 over the whole test at $25 a game. In busy season (24 Oct to 23 Dec) $3.47 a day, $3.14 if we are never first in line, $1.82 if each share also costs 1c more.
- **Money needed:** $300. At most $150 was out at once.
- **Where it stops growing:** about $250 a game, not re-measured.
- **Bad day:** -$45 at $25 a game.

## Rule W, dollars per $100

| Test | Per $100 |
|---|---|
| Own rebuild, 2,238 bets, 41 lost | +$1.65 (luck range +$1.14 to +$2.16) |
| Never first in line | +$1.52 |
| 1c worse a share | +$0.62 |
| Both together | +$0.49 |

April to June loses. December so far: 117 bets, 4 lost, +$1.56.
The weak spots: with under 2 minutes left it makes nothing (-$0.06, 5 of the 11 losses). Leads of 4 to 7 points lost $4.77 per $100.
Both were found by looking, so they are not part of the rule.

## Rule P (the same bid on point spreads)

It was +$2.21 on the games it was first checked on. On 738 newer spread rungs it lost $0.66 per $100, and the NBA part lost $1.88.
One comeback (Cleveland at New York, 19 May) hit ten rungs at once. **Dropped as written.**
Only one rung a game (P1, written down before the newest games were opened): +$1.69 on new games, but not good at 1c worse. A maybe, not a card.

## Not known

- Whether a slow bot really sees the score in time. The test uses ESPN's own time stamps. A live recording of scores and
  order books on a busy evening is planned for 25 Dec (`gaps/kill_live.py`).

Re-run: `gaps/kill_w.py`, `kill_attack.py`, `kill_bank.py`, `kill_pall.py`.
