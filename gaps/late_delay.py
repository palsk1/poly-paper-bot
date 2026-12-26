"""How late are the free score feeds? From the live recording of 23-24 Dec 2026 (reads every 4 seconds).
For every new score: the play's own wall time (ESPN), first seen in Kalshi's live score, first seen on ESPN's scoreboard,
and when Kalshi's price moved. Run: python3 gaps/late_delay.py"""
import gzip, json, collections, statistics as S, bisect, glob
fn = sorted(glob.glob("bt_cache/gap_late/live_*.jsonl.gz"))[0]
R = [json.loads(l) for l in gzip.open(fn, "rt")]
meta = {r[2]: r[3] for r in R if r[1] == "meta"}
es, kl, px = [collections.defaultdict(list) for _ in range(3)]
for t, k, g, v in R:
    if k == "es": es[g].append((t, int(v[5] or 0), int(v[6] or 0), v))
    if k == "kl" and v.get("away_points") is not None: kl[g].append((t, int(v["away_points"]), int(v["home_points"]), v))
    if k == "px" and v[0]: px[g].append((t, (float(v[0]) + float(v[1])) * 50))
q = lambda x: f"n {len(x)} min {min(x):.0f} quarter {sorted(x)[len(x)//4]:.0f} middle {S.median(x):.0f} three quarters {sorted(x)[len(x)*3//4]:.0f} nine in ten {sorted(x)[len(x)*9//10]:.0f} max {max(x):.0f}"
# pair ESPN game with Kalshi milestone by the path of scores
de, dk, dks, moves = [], [], [], []
prof = collections.defaultdict(list)
for g, pl in meta["plays"].items():
    first = {}
    for w, n, c, a, h in pl: first.setdefault((a, h), w)
    se = {}
    for t, a, h, v in es[g]: se.setdefault((a, h), t)
    best = max(kl, key=lambda m: len({(a, h) for _, a, h, _ in kl[m]} & set(first)) - 0.5 * len({(a, h) for _, a, h, _ in kl[m]} - set(first)))
    sk, sv = {}, {}
    for t, a, h, v in kl[best]: sk.setdefault((a, h), t); sv.setdefault((a, h), v)
    ev = [m["ev"] for m in meta["ms"] if m["id"] == best][0]; tk = meta["mk"][ev]
    # YES = home or away?
    v0 = es[g][0][3]; yes_home = tk.endswith("-" + v0[2])
    t00 = min(se.values()); keys = [k for k in first if first[k] > t00 + 10]
    a_ = [se[k] - first[k] for k in keys if k in se]; b_ = [sk[k] - first[k] for k in keys if k in sk]
    c_ = [sv[k].get("score_last_updated_ts", 0) - first[k] for k in keys if k in sk]
    de += a_; dk += b_; dks += c_
    P = px[tk]; pt = [x[0] for x in P]
    mid = lambda t: P[bisect.bisect_right(pt, t) - 1][1] if pt and t >= pt[0] else None
    print(g, tk, "yes home", yes_home, len(P), "px;", len(a_), "scores")
    prev = None
    for k in sorted(first, key=lambda k: first[k]):
        if prev and k in keys:
            d = (k[1] - prev[1]) - (k[0] - prev[0]); d = d if yes_home else -d
            sg = 1 if d > 0 else -1
            for o in range(-60, 121, 5):
                m0, m1 = mid(first[k] + o - 5), mid(first[k] + o)
                if m0 is not None and m1 is not None and 5 < m0 < 95: prof[o].append(sg * (m1 - m0))
        prev = k
print("score seen in Kalshi's live score, seconds after the play:", q(dk)); print("   by Kalshi's own stamp:", q(dks)); print("seen on ESPN's scoreboard:", q(de))
print("price move toward the scoring team in each 5 s, seconds after the play:")
tot = sum(S.mean(v) for o, v in prof.items() if -40 <= o <= 60); cum = 0
for o in sorted(prof):
    cum += S.mean(prof[o]); print(f"  {o:+4d} s: {S.mean(prof[o]):+.3f}c  sum so far {cum:+.2f}  (n {len(prof[o])})")
