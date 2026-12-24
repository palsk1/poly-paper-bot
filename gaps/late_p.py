"""Rule P: rule W on point spreads. Old games (found there) and new blind games (the sealed part) apart."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import late_rungs as LR
from late_rungs import *
def one(new,s,G,**k):
    """by, tapes of the old or the new games in one file"""
    old=LR.rj
    LR.rj=lambda p,d=None:[o for o in old(p,d) if bool(o.get("part"))==new] if "/rungs_" in p else old(p,d)
    try: return load(s,"SPREAD",G)
    finally: LR.rj=old
def rep(nm,B,days):
    for b in B: b["ev"]=b["r"]["g"]
    if not B: print(nm,"none"); return
    c=exam.score(B,nm,tries=380,log=False,quiet=True); g=collections.defaultdict(list)
    for b in B: g[b["ev"]].append(b)
    print(f"{nm}: ${sum(b['pay']-b['cost'] for b in B):+.0f}, {len(B)} rungs in {len(g)} games, lost {sum(not b['pay'] for b in B)} in {len({b['ev'] for b in B if not b['pay']})} games, per $100 {c['per100']:+.2f} [{c['lo100']:+.2f},{c['hi100']:+.2f}] halves {line(B).split('halves')[1]} | {c['verdict']}")
    return g
if __name__=="__main__":
    X={"old":[],"new":[]}
    for s in SP:
        G={g["ev"]:g for g in games(s)}
        for part in("old","new"):
                by,T=one(part=="new",s,G)
                if not by: continue
                 X[part].append((s,by,T)); print(s,part,"games with rungs",len({R[0]["g"] for R in by.values()}),"rungs",len(by),"days",len({R[0]["t"]//86400 for R in by.values()}))
    for nm,parts in(("old",("old",)),("NEW (sealed)",("new",)),("all",("old","new"))):
        Y=[y for p in parts for y in X[p]]
        A=lambda f,**k:[b for s,by,T in Y for b in f(by,T,s,**k)]
        W=lambda by,T,s,**k:bids(by,T,k.pop("ok",okW),usd=25,s=s,**k)
        B=A(W); g=rep(nm,B,0)
        for s in SP: rep("   "+s,[b for b in B if b["s"]==s],0)
        rep("   1c more",A(W,worse=1),0); rep("   only sold below us",A(strict),0); rep("   only sold below us, 1c more",A(strict,worse=1),0)
        v=sorted(g.values(),key=lambda q:-sum(b["pay"]-b["cost"] for b in q))[5:]; rep("   without best 5 games",[b for q in v for b in q],0)
        rep("   no cushion asked",A(W,ok=lambda r:85<=r["b"]<98),0); rep("   cushion under 3",A(W,ok=lambda r:85<=r["b"]<98 and r["z"]<3),0)
    print("rungs a game bet",S.mean(len(q) for q in g.values()),"most $ in one game",max(sum(b["cost"] for b in q) for q in g.values()))
    dy=collections.Counter()
    for b in B: dy[(b["t"]-8*3600)//86400]+=b["pay"]-b["cost"]
    print("worst days",[round(x) for x in sorted(dy.values())[:5]])
    for b in B:
        if not b["pay"]: r=b["r"]; print("LOST",b["s"],b["ev"],f"left {r['left']:.0f}s past the line {r['L']} z {r['z']:.1f} bid {r['b']} yes {r['yes']}")
