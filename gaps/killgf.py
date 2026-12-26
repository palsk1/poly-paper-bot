"""probe gap_killgf_x: raw lists + tapes of the evening of 23 Dec 2026 (events 24DEC and the open weeks) -> bt_cache/gap_killgf/"""
import sys, gzip, json, os; sys.path[:0] = [".", "gaps"]
import counts as C
os.makedirs("bt_cache/gap_killgf", exist_ok=True)
out = {}
for s in ("KXAAAGASD", "KXDIESELD", "KXAAAGASW", "KXDIESELW"):
    _, ms = C.one(s)
    for t, m in ms.items():
        if m["ev"].endswith("26DEC24"): out[t] = {"m": m, **C.tape_one(m)[1]}
    print(s, sum(x["m"]["s"] == s for x in out.values()), {x["m"]["res"] for x in out.values()}, {x["m"]["v"] for x in out.values()}, flush=True)
json.dump(out, gzip.open("bt_cache/gap_killgf/dec24.json.gz", "wt"))
