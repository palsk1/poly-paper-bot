"""Attacks on rule W after it passed: queue, delay, size, money out at once, seasons, losses one by one."""
import sys,os,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from late_final import *
SP=("nba","ncaamb","ncaawb")
def strict(by,T,s,ok=okW,usd=25,worse=0,lag=3,hold=60,share=1.,front1=False):
    """never first in line: only contracts sold BELOW our price count, also when we were in front. share = part of them we get"""
    B=[]
    for ev,R in by.items():
        d=T.get(ev)
        if not d: continue
        got=cost=0.;first=None
        for r in R:
            if not ok(r) or (first and r["yes"]!=first["yes"]): continue
            p=r["b"]+1 if r["a"]-r["b"]>1 else r["b"]
            want=int((usd-cost)/(p/100))
            if want<1: break
            i=bisect.bisect_left(d["ts"],r["t"]+lag); q=0.
            while i<len(d["ts"]) and d["ts"][i]<r["t"]+hold+lag:
                _,yp,n,ty=d["tr"][i]; i+=1
                if bool(ty)!=r["yes"] and (yp/10 if r["yes"] else 100-yp/10)<p-1e-6: q+=n
            q=min(math.floor(q*share),want)
            if q>=1: got+=q; cost+=q*(p+worse)/100; first=first or r
        if got:
            c=cost/got; B.append(dict(ev=ev,t=first["t"],cost=cost+FEE[s]*got*c*(1-c),pay=got if first["win"] else 0.,px=c,r=first,s=s,got=got,end=first["t"]+first["left"]*2.2+300))
    return B
if __name__=="__main__":
    T={s:tapes(s) for s in SP}; res={}
    for dl in (30,60,120):
        D={(s,q):prep(s,q=="seal",dl) for s in SP for q in("pick","seal")}
        if dl==60: K=D
        for q in(("pick",),("seal",),("pick","seal")):
            print(f"score {dl} s old",q,tl([b for s in SP for x in q for b in wait(D[s,x],T[s],s)],302 if len(q)>1 else 170))
    A=lambda f,q=("pick","seal"),**k:[b for s in SP for x in q for b in f(K[s,x],T[s],s,**k)]
    for q in(("pick",),("seal",),("pick","seal")):
        n=302 if len(q)>1 else 170
        print("only sold below us",q,tl(A(strict,q),n)); print("   and 1c+",tl(A(strict,q,worse=1),n)); print("   half of it",tl(A(strict,q,share=.5),n))
    for u in(10,25,50,100,250,500,1000): 
        B=A(wait,usd=u); C=A(strict,usd=u); print("size",u,tl(B,302),f"| strict {tl(C,302)} avg out ${sum(b['cost'] for b in C)/len(C):.0f}")
    B=A(wait); se=lambda b:("season 25/26" if b["t"]<1782000000 else "season 26/27")
    for k in("season 25/26","season 26/27"):
        for s in SP: print(k,s,line([b for b in B if se(b)==k and b["s"]==s]))
    print("months",*[f"{m} {sum(b['pay']-b['cost'] for b in B if time.strftime('%y-%m',time.gmtime(b['t']))==m):+.0f}" for m in sorted({time.strftime('%y-%m',time.gmtime(b['t'])) for b in B})])
    dy=collections.Counter()
    for b in B: dy[(b["t"]-8*3600)//86400]+=b["pay"]-b["cost"]
    print("worst days",[round(x) for x in sorted(dy.values())[:6]],"days with a bet",len(dy))
    ex=[(b["t"],b["cost"]) for b in B]+[(b["t"]+b["r"]["left"]*2.5+900,-b["cost"]) for b in B]; m=c=0
    for t,x in sorted(ex): c+=x; m=max(m,c)
    print("most money out at once $",round(m))
    # $300 bank: skip when full
    out=[];pnl=0;skip=0
    for b in sorted(B,key=lambda b:b["t"]):
        out=[o for o in out if o[0]>b["t"]]
        if sum(o[1] for o in out)+b["cost"]>300: skip+=1; continue
        out.append((b["t"]+b["r"]["left"]*2.5+900,b["cost"])); pnl+=b["pay"]-b["cost"]
    print("with $300: total",round(pnl),"a day",round(pnl/302,2),"skipped",skip)
    fr=lambda b:b["r"]["a"]-b["r"]["b"]>1
    print("in front",line([b for b in B if fr(b)])); print("joined",line([b for b in B if not fr(b)]))
    for lo,hi in((85,90),(90,95),(95,98)): print("price",lo,line([b for b in B if lo<=b["r"]["b"]<hi]))
    for lo,hi in((0,60),(60,180),(180,360),(360,720)): print("sec left",lo,hi,line([b for b in B if lo<=b["r"]["left"]<hi]))
    for b in B:
        if not b["pay"]: r=b["r"]; print("LOST",r["ev"],f"left {r['left']:.0f}s lead {r['L']} z {r['z']:.1f} bid {r['b']} ask {r['a']} ${b['cost']:.0f}")
