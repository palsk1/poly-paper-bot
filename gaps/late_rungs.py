"""Rule S: rule W, unchanged, on spread and total rungs (bt_cache/gap_late/rungs_*). Rule file: backtest/gaps/late_rule.md"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from late_check import *
FULL={"nba":2880,"ncaamb":2400,"ncaawb":2400}
def load(s,kind,G):
    by,T={},{}
    for o in rj(f"bt_cache/gap_late/rungs_{s}_{kind}.json.gz",[]) or []:
        g=G.get(o["g"])
        if not g or not o["mins"] or o["tr"] is None: continue
        R=[]
        for m in o["mins"]:
            t,bid,ask=m[0],m[1],m[2]
            if bid is None or ask is None or not(0<bid<ask<=100) or ask-bid>10: continue
            k=bisect.bisect_right(g["w"],t-60)-1
            if k<0: continue
            w,left,lead,_=g["plays"][k]
            if left<=0 or left>720 or t-w>900: continue
            yes=bid+ask>100; b,a=(bid,ask) if yes else (100-ask,100-bid)
            if kind=="SPREAD": L=o["sg"]*lead-o["line"]
            else: L=g["tot"][k][1]*FULL[s]/(FULL[s]-left)-o["line"]
            L=L if yes else -L
            R.append(dict(ev=o["t"],g=o["g"],t=t,left=left,L=L,z=L/(SIG[s]*math.sqrt(left/60+.25)),b=b,a=a,yes=yes,win=(o["res"]=="yes")==yes,s=s))
        if R: by[o["t"]]=R; T[o["t"]]=dict(tr=o["tr"],ts=[x[0] for x in o["tr"]])
    return by,T
def show(nm,B,n):
    for b in B: b["ev"]=b["r"]["g"]
    if not B: print(nm,"none"); return
    c=exam.score(B,nm,tries=1,log=False,quiet=True)
    lo=c.get("lo") or c.get("luck") or ""
    print(nm,f"${sum(b['pay']-b['cost'] for b in B):+.0f} on {n} games,",len({b['ev'] for b in B}),"games bet;",line(B),"| by game",{k:(round(v,2) if isinstance(v,float) else v) for k,v in c.items() if k in("per100","lo100","hi100","verdict")})
if __name__=="__main__":
    allB=[];all1=[];ctl=[]
    for s in SP:
        G={g["ev"]:g for g in games(s)}
        for kind in("SPREAD","TOTAL"):
            by,T=load(s,kind,G); n=len({R[0]["g"] for R in by.values()})
            if not by: continue
            B=bids(by,T,okW,usd=25,s=s); C=bids(by,T,okW,usd=25,s=s,worse=1); N=bids(by,T,lambda r:85<=r["b"]<98,usd=25,s=s)
            allB+=B; all1+=C; ctl+=N
            show(f"{s} {kind}",B,n)
            for b in N: b["ev"]=b["r"]["g"]
            print("     no cushion",line(N)," avg $ in",round(sum(b['cost'] for b in B)/max(1,len(B)),1))
    show("ALL",allB,0); show("ALL 1c+",all1,0)
