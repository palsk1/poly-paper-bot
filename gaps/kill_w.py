import sys; sys.path.insert(0,'gaps'); from kill_fresh import *
G=cache(); f=[dict(g,lg='nba') for g in L(D+'gap_kill/fresh_nba.json.gz') if g['g'] not in G['nba']]
items=[g for lg in ('nba','ncaamb','ncaawb') for g in G[lg].values()]+f
for k in ({},dict(fill='below'),dict(worse=1),dict(fill='below',worse=1)):
    bs=[b for g in items if (b:=sim(g,**k))]; line(bs,'W all known games '+str(k))
    line([b for b in bs if b['day'][5:7] in('04','05','06')],'   April-June (both years)'); line([b for b in bs if '2025-10'<=b['day'][:7]<='2026-03'],'   season 25/26'); line([b for b in bs if b['day']>='2026-10'],'   season 26/27')
    for lg in('nba','ncaamb','ncaawb'): line([b for b in bs if b['lg']==lg],'   '+lg)
    cum=mx=dd=0
    for b in sorted(bs,key=lambda b:b['t']): cum+=b['pnl']; mx=max(mx,cum); dd=max(dd,mx-cum)
    print('   deepest dip $%.0f'%dd)
