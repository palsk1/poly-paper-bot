"""One bet a game: each minute the rule holds, a bid stands for one minute at bid+1c (bid if no room); filled only if the
price fell THROUGH it in that minute (hard version). Taker = first minute the rule holds, buy at the ask."""
import sys,os,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from late_tab import *
def load_rows(s,maxleft=720,delay=60):
    fn=f"/tmp/late_{s}_{delay}.pkl"
    if os.path.exists(fn): return pickle.load(open(fn,"rb"))
    gs=games(s); c=cut(gs,s); R=rows([g for g in gs if g["t0"]<c],s,delay,maxleft)
    pickle.dump((R,c,len(gs)),open(fn,"wb")); return R,c,len(gs)
def fee(c,mk): return (0.0175 if mk else 0.07)*c*(1-c)
def sim(R,ok,maker=True):
    done=set(); B=[]
    for r in R:
        if r["ev"] in done or not ok(r): continue
        if maker:
            if r["f"]!=1: continue
            c=r["p"]/100
        else:
            if r["a"]>=100: continue
            c=r["a"]/100
        done.add(r["ev"]); B.append(dict(ev=r["ev"],t=r["t"],cost=(c+fee(c,maker))*100,pay=100. if r["win"] else 0.,px=c,r=r))
    return B
def line(B):
    if not B: return "none"
    n=len(B); x=[b["pay"]-b["cost"] for b in B]; C=sum(b["cost"] for b in B); r=sum(x)/C
    se=math.sqrt(sum((b["pay"]-b["cost"]-r*b["cost"])**2 for b in B))/C
    h=sorted(B,key=lambda b:b["t"]); a=h[:n//2]; z=h[n//2:]
    f=lambda q: sum(b["pay"]-b["cost"] for b in q)/max(1,sum(b["cost"] for b in q))*100
    return f"{n} bets lost {sum(b['pay']==0 for b in B)} avg {sum(b['px'] for b in B)/n*100:.1f}c {r*100:+.2f} [{(r-1.645*se)*100:+.2f},{(r+1.645*se)*100:+.2f}] halves {f(a):+.2f}/{f(z):+.2f}"
if __name__=="__main__":
    for s in sys.argv[1:]:
        R,c,n=load_rows(s); print("==",s,n,"games, picking before",time.strftime("%Y-%m-%d",time.gmtime(c)),flush=True)
        for lo,hi in ((85,90),(90,95),(95,98),(98,100),(90,98)):
            for z0,z1 in ((-9,9),(-9,1.5),(1.5,2),(2,2.5),(2.5,99)):
                ok=lambda r: lo<=r["b"]<hi and z0<=r["z"]<z1
                print(f" {lo}-{hi} z{z0}-{z1} wait: {line(sim(R,ok))}\n{'':18} buy: {line(sim(R,ok,False))}")
