#!/usr/bin/env python3
"""Does a too-quiet last hour make the fx cushion too big? (14 Dec, after the live fx bot's losses, fxlive.py)

PAPER ONLY. History from bt_cache/nf/k15x (python3 store.py pull bt_cache/nf/k15x), 1 Oct - 27 Nov.

All four fx losses of 11-14 Dec had a last hour quieter than the 3 hours before it (0.61-0.74 times as jumpy); with
the 3 earlier hours the cushion would have been under 2.3 every time. That was found by looking at 4 losses, so this
replays kc_maker_fxmetal_core (5 fx pairs, gold, silver; first minute from 5 to 2 left where cushion >= 2.3; 95c+;
$10 bids; real-trade fills) on history the losses never saw, and scores two skip rules on both halves:

  A  "slow cushion": also measure the cushion with the 3 hours before the last hour; skip if that one is under 2.3
  B  "quiet hour": skip if the last hour is under 0.75 times as jumpy as the 3 hours before

    python3 fxvol.py          # tables to stdout
"""
import math

import k15x

CORE = ["KXEURUSD15M", "KXGBPUSD15M", "KXUSDJPY15M", "KXUSDCAD15M", "KXAUDUSD15M", "KXGOLD15M", "KXSILVER15M"]
EPS = 1e-9


def sd(mins, t_end, n):
    rets = []
    for i in range(n):
        a, b = mins.get(t_end - 60 * (i + 1)), mins.get(t_end - 60 * i)
        if a and b:
            rets.append(math.log(b / a))
    if len(rets) < n // 2:
        return None
    return math.sqrt(sum(r * r for r in rets) / len(rets))


def bets():
    out = []
    for s in CORE:
        ws = k15x.load(s)
        allm = {}
        for w in ws:
            for k, v in w["kv"].items():
                if k % 60 == 0 and v:
                    allm[k] = v
        first = {}
        for mnt in (5, 4, 3, 2):
            for r in k15x.maker_rows(ws, mnt, 0.95):
                if r["tk"] in first or r["z"] is None or r["z"] < 2.3:
                    continue
                first[r["tk"]] = r
        for r in first.values():
            got = min(int(10 / r["price"] + EPS), int(r["sold"] or 0))
            if got < 1:
                continue
            t = r["t"]
            s1, s3 = sd(allm, t, 60), sd(allm, t - 3600, 180)
            ratio = s1 / s3 if s1 and s3 else None
            z_slow = r["z"] * s1 / s3 if ratio else None
            out.append({"s": s, "close": r["close"], "won": r["won"], "price": r["price"], "z": r["z"], "m": r["m"],
                        "ratio": ratio, "z_slow": z_slow, "cost": got * r["price"],
                        "pnl": (got if r["won"] else 0) - got * r["price"]})
    return out


def money(x):
    return f"-${-x:,.2f}" if x < 0 else f"+${x:,.2f}"


def main():
    bs = [b for b in bets() if b["ratio"] is not None]
    bs.sort(key=lambda b: b["close"])
    mid = bs[len(bs) // 2]["close"]
    days = (bs[-1]["close"] - bs[0]["close"]) / 86400
    print(f"History replay of kc_maker_fxmetal_core, 1 Oct - 27 Nov: {len(bs)} bets, {sum(not b['won'] for b in bs)} lost, "
          f"{money(sum(b['pnl'] for b in bs))} at $10 bids over {days:.0f} days.\n")
    print("How jumpy the last hour was against the 3 hours before, and how often bids lost:\n")
    print("| Last hour vs 3 h before | Bets | Lost | 1 lost in | P&L |")
    print("|---|---|---|---|---|")
    for lo, hi, name in ((0, 0.6, "under 0.6x"), (0.6, 0.75, "0.6-0.75x"), (0.75, 1.0, "0.75-1x"), (1.0, 1.5, "1-1.5x"),
                         (1.5, 99, "over 1.5x")):
        g = [b for b in bs if lo <= b["ratio"] < hi]
        lost = sum(not b["won"] for b in g)
        print(f"| {name} | {len(g)} | {lost} | {len(g) / lost if lost else float('inf'):.0f} | {money(sum(b['pnl'] for b in g))} |")
    rules = {"A: slow cushion under 2.3": lambda b: b["z_slow"] < 2.3,
             "B: last hour under 0.75x as jumpy": lambda b: b["ratio"] < 0.75,
             "A on currencies only": lambda b: b["z_slow"] < 2.3 and b["s"] not in ("KXGOLD15M", "KXSILVER15M")}
    print("\n| Skip bids where... | Half | Skipped | Lost among them | Losses saved | Wins given up | Net |")
    print("|---|---|---|---|---|---|---|")
    for name, f in rules.items():
        for hn, g in (("1 Oct-", [b for b in bs if b["close"] < mid]), ("-27 Nov", [b for b in bs if b["close"] >= mid]),
                      ("all", bs)):
            sk = [b for b in g if f(b)]
            saved = -sum(b["pnl"] for b in sk if not b["won"])
            gave = sum(b["pnl"] for b in sk if b["won"])
            print(f"| {name} | {hn} | {len(sk)} | {sum(not b['won'] for b in sk)} | ${saved:.2f} | ${gave:.2f} | "
                  f"**{money(saved - gave)}** |")
    print("\nLosses one by one (series, cushion, slow cushion, ratio, minutes left, price):")
    for b in bs:
        if not b["won"]:
            print(f"  {b['s']:<13} z {b['z']:.2f}  slow {b['z_slow']:.2f}  ratio {b['ratio']:.2f}  {b['m']} min  "
                  f"{b['price'] * 100:.1f}c")


if __name__ == "__main__":
    main()
