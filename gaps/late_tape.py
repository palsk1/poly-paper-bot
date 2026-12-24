"""Bids on real trade lists. Every minute the rule holds a bid stands for the next minute (from 3 s after the look):
in front (bid+1c) when there is room, else at the best bid and then only trades BELOW our price count (line in front unknown).
Fills = contracts really sold into it. One position a game, up to USD dollars, held to the end."""
import sys,os,pickle,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from late_sim import *
FEE={"nba":.0175,"ncaamb":.0175,"wnba":.0175,"ncaawb":0.,"nhl":.0175,"nfl":.0175,"ncaaf":.0175}
def tapes(s):
    T={}
    for f in sorted(glob.glob(f"bt_cache/gap_late/tr_{s}_*.json.gz")): T.update(rj(f,{}) or {})
    for ev in T: T[ev]["ts"]=[x[0] for x in T[ev]["tr"]]
    return T
def allrows(s,sealed=False,delay=60,maxleft=1200):
    fn=f"/tmp/latet_{s}_{delay}_{int(sealed)}.pkl"
    if os.path.exists(fn): return pickle.load(open(fn,"rb"))
    gs=games(s); c=cut(gs,s); R=rows([g for g in gs if (g["t0"]>=c if sealed else g["t0"]<c)],s,delay,maxleft)
    byt={(g["ev"],m[0]):m for g in gs for m in g["mins"]}
    for r in R:
        m=byt[(r["ev"],r["t"])]; r["yes"]=m[1]+m[2]>100
    by=collections.defaultdict(list)
    for r in R: by[r["ev"]].append(r)
    pickle.dump(dict(by),open(fn,"wb")); return dict(by)
def bids(by,T,ok,usd=10,worse=0,s="nba",joinok=True,tick=1,hold=60,lag=3):
    B=[]
    for ev,R in by.items():
        d=T.get(ev)
        if not d: continue
        got=0.;cost=0.;fee_=0.;first=None
        for r in R:
            if not ok(r) or (first and r["yes"]!=first["yes"]): continue
            front=r["a"]-r["b"]>tick; p=(r["b"]+tick if front else r["b"])
            if not front and not joinok: continue
            want=usd/(p/100)-got
            if usd-cost<1: break
            i=bisect.bisect_left(d["ts"],r["t"]+lag)
            want=int((usd-cost)/(p/100))
            q=0.
            while i<len(d["ts"]) and d["ts"][i]<r["t"]+hold+lag:
                ts,yp,n,ty=d["tr"][i]; i+=1
                if bool(ty)==r["yes"]: continue
                px=yp/10 if r["yes"] else 100-yp/10
                if px<p-1e-6 or (front and px<=p+1e-6): q+=n
            q=min(q,want)
            if q>0:
                pp=(p+worse)/100; got+=q; cost+=q*pp; fee_+=FEE[s]*q*pp*(1-pp)
                first=first or r
            if want<=q: break
        if got>0: B.append(dict(ev=ev,t=first["t"],cost=cost+fee_,pay=got if first["win"] else 0.,px=cost/got,r=first,s=s))
    return B
def takes(by,ok,usd=10,worse=0,s="nba",mx=99):
    B=[]
    for ev,R in by.items():
        for i,r in enumerate(R):
            if not ok(r) or r["a"]>mx: continue
            p=(r["a"]+worse)/100
            if p>=1: continue
            n=int(usd/p); B.append(dict(ev=ev,t=r["t"],cost=n*p+math.ceil(7*n*p*(1-p)-1e-9)/100,pay=float(n) if r["win"] else 0.,px=p,r=r,s=s)); break
    return B
def tot(B): return f"${sum(b['pay']-b['cost'] for b in B):+.0f} "+line(B)
if __name__=="__main__":
    for s in sys.argv[1:]:
        by,T=allrows(s),tapes(s); print("==",s,len(by),"games",len(T),"tapes",sum(1 for e in by if e in T),flush=True)
        for lo,hi in ((85,90),(90,95),(95,98),(98,100),(90,98)):
            for z0,z1 in ((-9,99),(1,1.5),(1.5,2),(2,2.5),(2.5,3),(3,99),(2.5,99)):
                ok=lambda r: lo<=r["b"]<hi and z0<=r["z"]<z1 and r["left"]<=720
                print(f" {lo}-{hi} z{z0}-{z1} wait {tot(bids(by,T,ok,s=s))} | buy {tot(takes(by,ok,s=s))}")
