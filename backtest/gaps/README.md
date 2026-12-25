# Rules for every test in the gap hunt (written 24 Dec 2026, before any result)

1. **Rule first.** Before a test looks at results on the sealed dates, its exact rule goes in
   `backtest/gaps/<name>_rule.md` and is pushed. The commit time is the proof.
2. **Sealed dates.** The newest third of the events (by date) is sealed. All choosing happens on the older two
   thirds. The sealed part is scored once, with one rule (at most two, both written down).
3. **Real prices.** Buying now: the real sell offer plus the fee. Waiting: only contracts really traded at or below
   our price after our order would have stood, by someone selling into it, behind whatever was already waiting at
   that price; never "touched means bought". Waiting-order fee where the series has one.
4. **No peeking.** Time counts from what was known then (open, planned end, scheduled start), never from the real
   close. No filter on final volume. A public number counts from when it was published, not the time it describes.
5. **Pass mark, all of these:** (a) ahead on the sealed dates; (b) ahead in both halves of all dates; (c) all dates
   together: the low end of the plain 90% luck range is above $0, linked bets counted as one; (d) still ahead paying
   1c more a share; (e) still ahead without its best 5 events; (f) at least $1 a day on a $300 bank.
6. **Count every version tried** and give the number to `exam.score(..., tries=N)`.
7. A miss is a miss. "Nearly" goes in the failed list with its number.
