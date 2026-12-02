#!/usr/bin/env python3
"""Who took the offers the real speed bot missed? (2 Dec 2026, backtest/speedcheck.md "Who took them")

python3 whotook.py <live log .jsonl.gz ...> -- <speed box log .jsonl.gz ...>

Lines up every real order of live/pspeed_live.py (rows `buy` / `order_failed`, release live-data) with the speed
box's recording of the same window (rows `bk` top of the Up book, `tr` trades with Polymarket's own match time `e`,
release speed-data). For each killed order it follows the offer the bot saw until it is gone (our side's best price
above ask + 1c, or under 5 shares) and sorts it:
  bought   trades took half or more of the shares shown        (another buyer got there first)
  pulled   trades took under a fifth                           (the seller cancelled)
  mixed    in between
Down's book is Up's mirrored (Down ask = 1 - Up bid). Both boxes' clocks agree to 1-2 ms (checked on Binance ticks).
"""
import collections, gzip, json, sys

EPS = 1e-9


def side_top(x, side):
    if side == "Up":
        return x["ba"], x["as"]
    return (None if x["bb"] is None else round(1 - x["bb"], 4)), x["bs"]


def takes(x, side, lim):
    """shares a trade took from our side's offers at lim or cheaper"""
    if x["o"] == side and x["sd"] == "BUY" and x["p"] <= lim + EPS:
        return x["s"]
    if x["o"] != side and x["sd"] == "SELL" and 1 - x["p"] <= lim + EPS:
        return x["s"]
    return 0


def load(live_files, box_files):
    orders = []
    for f in live_files:
        for line in gzip.open(f, "rt"):
            if line.strip():
                r = json.loads(line)
                if r.get("live") and r.get("k") in ("order_failed", "buy"):
                    orders.append(r)
    wins = {o["w"] for o in orders}
    rows = collections.defaultdict(list)
    for f in box_files:
        for line in gzip.open(f, "rt"):
            if '"bk"' not in line and '"tr"' not in line:
                continue
            try:
                x = json.loads(line)
            except ValueError:
                continue
            if x.get("c", "btc") == "btc" and x.get("w") in wins:
                rows[x["w"]].append(x)
    return orders, rows


def sort_order(o, rs):
    h, side, lim = o["heard_ms"], o["side"], o["ask"] + 0.01
    ms = o.get("ms") or o.get("order_ms") or 0
    bks = [x for x in rs if x["k"] == "bk"]
    trs = [x for x in rs if x["k"] == "tr"]
    rec = {"k": o["k"], "ms": ms, "cls": "nodata"}
    before = [x for x in bks if x["r"] <= h]
    if not before or sum(1 for x in bks if h - 3000 < x["r"] < h + ms) < 2:
        return rec
    p0, s0 = side_top(before[-1], side)
    if p0 is None or p0 > lim + EPS or (s0 or 0) < 5:
        return rec                                   # the box never saw the offer (blind first seconds before 27 Nov)
    gone = None
    for x in bks:
        if x["r"] <= h:
            continue
        if x["r"] > h + max(ms, 3000):
            break
        p, s = side_top(x, side)
        if p is None or p > lim + EPS or (s or 0) < 5:
            gone = x["r"]
            break
    end = gone or h + max(ms, 3000)
    tk = [(int(x["e"]) - h, takes(x, side, lim)) for x in trs if h < x["r"] <= end + 40 and takes(x, side, lim) > 0]
    vol = sum(v for _, v in tk)
    rec.update(gone=(gone - h if gone else None), first=(min(e for e, _ in tk) if tk else None))
    rec["cls"] = "there" if gone is None else "bought" if vol >= 0.5 * s0 else "pulled" if vol < 0.2 * s0 else "mixed"
    return rec


def main(argv):
    cut = argv.index("--")
    orders, rows = load(argv[:cut], argv[cut + 1:])
    out = [sort_order(o, rows.get(o["w"], [])) for o in orders]
    for k in ("order_failed", "buy"):
        print(k, dict(collections.Counter(r["cls"] for r in out if r["k"] == k)))
    f = [r for r in out if r["k"] == "order_failed" and r["cls"] in ("bought", "pulled", "mixed")]
    for ms in (100, 185, 250, 350, 500, 800):
        print(f"offer gone within {ms} ms of hearing the jump: {sum(1 for r in f if r['gone'] <= ms)} of {len(f)}")
    b = sorted(r["first"] for r in f if r["cls"] == "bought")
    print("first other buyer matched (ms after we heard):", b)
    print("matched before our order could be (150 ms hold):", sum(1 for x in b if x <= 150), "of", len(b))


if __name__ == "__main__":
    main(sys.argv[1:])
