#!/usr/bin/env python3
"""Idea 5, second part: straight mispricings between linked player bets and ladders at the real sell offers, hourly.
(1) Protected Yes + plain No (can never pay under $1: Protected only adds a refund when the player leaves at half time);
(2) neighbouring rungs: Yes on the easier line + No on the harder line (never under $1). Fee included."""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import props_linked as pl
fee = lambda p: .07 * p * (1 - p)


def run(kinds=("nba", "cfb", "prot")):
    for kind in kinds:
        gs = pl.games(kind)
        n = hits = 0
        best, per = [], collections.Counter()
        nP = 0
        dif, hitP = [], []
        for g, G in gs.items():
            lad = collections.defaultdict(list)
            for t, m in G["m"].items():
                x = re.search(r"^(.*?)(\d+(?:\.\d+)?)$", t)
                if x and m["q"]:
                    lad[(x.group(1))].append((float(x.group(2)), t, m))
            for v in lad.values():
                v.sort(key=lambda z: z[0])
                for (l1, t1, a), (l2, t2, b) in zip(v, v[1:]):
                    for h in a["q"].keys() & b["q"].keys():
                        if h > G["S"]:
                            continue
                        n += 1
                        c = a["q"][h][1] + 1 - b["q"][h][0]
                        c += fee(a["q"][h][1]) + fee(b["q"][h][0])
                        if c < .999:
                            hits += 1
                            per[g] += 1
                            best.append((round(1 - c, 3), t1, t2, round((G["S"] - h) / 3600, 1)))
            if kind == "prot":
                for t, m in G["m"].items():
                    if "PROT" not in m["s"]:
                        continue
                    p = G["m"].get(t.replace("PROT", ""))
                    if not p:
                        continue
                    for h in m["q"].keys() & p["q"].keys():
                        if h > G["S"]:
                            continue
                        nP += 1
                        (b1, a1), (b2, a2) = m["q"][h], p["q"][h]
                        dif.append((b1 + a1) / 2 - (b2 + a2) / 2)
                        c = a1 + 1 - b2 + fee(a1) + fee(b2)
                        if c < .999:
                            hitP.append((round(1 - c, 3), t, round((G["S"] - h) / 3600, 1)))
        print(kind, "neighbour looks", n, "cheap", hits, "games", len(per), "biggest", sorted(best)[::-1][:4])
        if nP:
            dif.sort()
            print("  protected vs plain looks", nP, "cheap", len(hitP), sorted(hitP)[::-1][:5], "| middle price gap: average",
                  round(100 * sum(dif) / nP, 2), "c, median", round(100 * dif[nP // 2], 2), "c; protected cheaper in", sum(x < -.001 for x in dif))


if __name__ == "__main__":
    run()
