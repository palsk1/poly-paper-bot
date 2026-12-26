"""The one night nobody had used: evening of 23 Dec 2026 (events 24DEC). Rule G once, quotes and real books, then the 5-minute version."""
import sys, json, gzip; sys.path[:0] = ["gaps"]
import killg as K, killg_books as B
if __name__ == "__main__":
    ms = []
    for tk, x in json.load(gzip.open("bt_cache/gap_killgf/dec24.json.gz", "rt")).items():
        m = x["m"]
        if m["res"] in ("yes", "no"): ms.append(dict(tk=tk, s=m["s"], ev=m["ev"], k=m["k"], open=m["open"], close=m["close"], res=m["res"], v=m["v"], c=sorted(x["c"]), tr=sorted(x["tr"])))
    print(len(ms), "rungs", {(m["s"], m["v"]) for m in ms})
    r = K.run(ms, "clock"); K.show(r, "fresh night, hourly quotes"); 
    for x in r: print("  ", x["tk"], x["side"], x["px"], round(x["cost"], 1), x["win"])
    bk = B.Books()
    K.show(B.merge(B.sim(ms, bk, B.hourly, 3600)[0]), "fresh night, real books, 3 looks"); K.show(B.merge(B.sim(ms, bk, lambda m: B.every(m, 300), 300)[0]), "fresh night, real books, every 5 min")
