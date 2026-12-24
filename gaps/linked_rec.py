#!/usr/bin/env python3
"""Gap 4: keep only the crypto books of our own recorder files (releases data-YYYYMMDD), best 5 levels, with the real
second each book was read. python3 gaps/linked_rec.py extract <from YYYYMMDD> <to> <out folder>  (runs anywhere)."""
import gzip
import io
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

KRE = re.compile(r'"tk":\s*"(KX(?:BTC|ETH|SOL|XRP|DOGE|BNB|HYPE|NEAR|ZEC|SOLE)(?:D|15M|E|MAXH|MINH)?)-')
PRE = re.compile(r"^(btc|eth|sol|xrp|doge|bnb|hype|zec|near)-updown-|^(bitcoin|ethereum|solana|xrp|dogecoin|bnb|hyperliquid)-(above|up-or-down|price)"
                 r"|^will-the-price-of-(bitcoin|ethereum|solana|xrp|dogecoin|bnb|hyperliquid)-be-")
R = "repos/palsk1/poly-paper-bot/releases"


def gh(*a):
    for _ in range(3):
        p = subprocess.run(["gh", "api", *a], capture_output=True)
        if p.returncode == 0:
            return p.stdout
    raise RuntimeError(p.stderr.decode()[:200])


def one(job):
    name, aid, out = job
    dst = os.path.join(out, name)
    if os.path.exists(dst):
        return name, 0
    try:
        raw = gh("-H", "Accept: application/octet-stream", f"{R}/assets/{aid}")
    except Exception as e:  # noqa
        return name, str(e)
    keep, toks = [], {}
    try:
        for ln in gzip.open(io.BytesIO(raw), "rt"):
            h = ln[:14]
            if "kbook" in h:
                if KRE.search(ln[:90]):
                    x = json.loads(ln)
                    x["yb"], x["nb"] = x["yb"][:5], x["nb"][:5]
                    keep.append(x)
            elif "pbook" in h:
                x = json.loads(ln)
                if x.get("tok") in toks:
                    keep.append({"k": "pbook", "t": x["t"], "rt": x.get("rt"), "s": toks[x["tok"]], "b": x["b"][:5], "a": x["a"][:5], "end": x.get("end")})
            elif "meta" in h:
                x = json.loads(ln)
                for v in x.get("poly") or []:
                    if isinstance(v, dict) and PRE.search(str(v.get("slug"))):
                        if v.get("o") in ("No", "Down"):   # trap: a paper track's open No position is recorded under the same slug
                            continue
                        toks[v["tok"]] = v["slug"]
            elif '"spot"' in h:
                keep.append(json.loads(ln))
    except (EOFError, OSError, json.JSONDecodeError) as e:
        keep.append({"k": "cut", "e": str(e)[:80]})
    with gzip.open(dst + ".tmp", "wt") as h:
        for x in keep:
            h.write(json.dumps(x, separators=(",", ":")) + "\n")
    os.replace(dst + ".tmp", dst)
    return name, len(keep)


def extract(a, b, out):
    os.makedirs(out, exist_ok=True)
    jobs = []
    for ln in gh("--paginate", R, "-q", '.[]|select(.tag_name|startswith("data-"))|.tag_name as $t|.assets[]|"\\($t) \\(.name) \\(.id)"').decode().split("\n"):
        p = ln.split()
        if len(p) == 3 and a <= p[0][5:] <= b and p[1].startswith("rec-"):
            jobs.append((p[1], p[2], out))
    print(len(jobs), "files", flush=True)
    with ProcessPoolExecutor(4) as ex:
        for i, (n, k) in enumerate(ex.map(one, jobs)):
            if i % 50 == 0 or isinstance(k, str):
                print(i, n, k, flush=True)


if __name__ == "__main__":
    extract(*sys.argv[2:5])
