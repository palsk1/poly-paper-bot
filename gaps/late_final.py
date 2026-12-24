"""Scores the two written rules (backtest/gaps/late_rule.md). python3 gaps/late_final.py [sealed]"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from late_model import *
import exam
def okW(r): return 85<=r["b"]<98 and r["z"]>=3 and r["left"]<=720
def okB(r): return 85<=r["b"]<98 and r["a"]<=98 and r["z"]>=2.5 and r["left"]<=1200
def lock(by):
    """one side a game: the first one that fits any rule"""
    for R in by.values():
        side=next((r["yes"] for r in R if r["z"]>=2.5 and r["b"]>=85),None)
        for r in R: r["same"]=side is None or r["yes"]==side
    return by
def wait(by,T,s,ok=okW,usd=25,worse=0): return bids(by,T,lambda r:r["same"] and ok(r),usd=usd,worse=worse,s=s)
def buyreal(by,T,s,ok=okB,usd=25,worse=0,win=60):
    B=[]
    for ev,R in by.items():
        d=T.get(ev)
        if not d: continue
        got=cost=0.;first=None
        for r in R:
            if not(r["same"] and ok(r)): continue
            want=int((usd-cost)/(r["a"]/100))
            if want<1: break
            i=bisect.bisect_left(d["ts"],r["t"]+1); q=0.
            while i<len(d["ts"]) and d["ts"][i]<r["t"]+win:
                _,yp,n,ty=d["tr"][i]; i+=1
                if bool(ty)==r["yes"] and (yp/10 if r["yes"] else 100-yp/10)<=r["a"]+1e-6: q+=n
            q=min(math.floor(q),want)
            if q>=1: got+=q; cost+=q*(r["a"]+worse)/100; first=first or r
        if got:
            p=cost/got; B.append(dict(ev=ev,t=first["t"],cost=cost+.07*got*p*(1-p),pay=got if first["win"] else 0.,px=p,r=first,s=s))
    return B
def buylate(by,s,ok=okB,usd=25,worse=0):
    """pay the higher of the offer seen and the offer a minute later; skip when that is over 98c"""
    B=[]
    for ev,R in by.items():
        for r in R:
            if not(r["same"] and ok(r)) or r["a1"] is None or max(r["a"],r["a1"])>98: continue
            p=(max(r["a"],r["a1"])+worse)/100; n=int(usd/p)
            B.append(dict(ev=ev,t=r["t"],cost=n*p+.07*n*p*(1-p),pay=float(n) if r["win"] else 0.,px=p,r=r,s=s)); break
    return B
def no5(B): return sorted(B,key=lambda b:b["pay"]-b["cost"])[:-5]
def days(*bys):
    x=[r["t"]//86400 for by in bys for R in by.values() for r in R]; return len(set(x))
if __name__=="__main__":
    parts=["pick"]+(["seal"] if "sealed" in sys.argv else [])
    D={(s,p):lock(prep(s,p=="seal")) for s in("nba","ncaamb","ncaawb") for p in parts}; T={s:tapes(s) for s in("nba","ncaamb","ncaawb")}
    def W(p,**k): return [b for s in T for q in p for b in wait(D[s,q],T[s],s,**k)]
    def Bn(p,f=buyreal,**k): return [b for q in p for b in (f(D["ncaawb",q],T["ncaawb"],"ncaawb",**k) if f is buyreal else f(D["ncaawb",q],"ncaawb",**k))]
    for p in parts:
        for s in T: print(p,s,"games",len(D[s,p]),"with tape",sum(e in T[s] for e in D[s,p]),"playing days",days(D[s,p]))
    dd={}
    for p in [[x] for x in parts]+([parts] if len(parts)>1 else []):
        dW=days(*[D[s,q] for s in T for q in p]); dB=days(*[D["ncaawb",q] for q in p]); nm="+".join(p)
        print(f"--- {nm}: W {dW} days, B {dB} days")
        print(" W      ",tl(W(p),dW)); print(" W 1c+  ",tl(W(p,worse=1),dW)); print(" W no5  ",tl(no5(W(p)),dW))
        for s in T: print("   W",s,tl([b for b in W(p) if b["s"]==s],dW))
        nc=lambda r:85<=r["b"]<98 and r["left"]<=720
        print(" W no cushion",tl(W(p,ok=nc),dW)); print(" W cushion under 3",tl(W(p,ok=lambda r:nc(r) and r["z"]<3),dW))
        print(" B      ",tl(Bn(p),dB)); print(" B 1c+  ",tl(Bn(p,worse=1),dB)); print(" B no5  ",tl(no5(Bn(p)),dB))
        print(" B offer a minute later",tl(Bn(p,buylate),dB)); print("     and 1c+",tl(Bn(p,buylate,worse=1),dB))
        nb=lambda r:85<=r["b"]<98 and r["a"]<=98 and r["left"]<=1200
        print(" B no cushion",tl(Bn(p,ok=nb),dB)); print(" B cushion under 2.5",tl(Bn(p,ok=lambda r:nb(r) and r["z"]<2.5),dB))
    if len(parts)>1:
        for nm,B in(("late W all",W(parts)),("late B all",Bn(parts))): exam.score(B,nm,tries=340,log=False)
