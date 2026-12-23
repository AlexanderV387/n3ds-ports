# per tick, which of the 3 steps saw P2's new height (P1 on the ground): all combinations that give MUGEN's number
import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/542574617194/scratchpad/team'); import camy
def stepall(f,y,ts,thr=.2133,vf=.2):
    for t in ts:
        f=f*.85+t*.15
        if abs(t-f)<thr: f=t
        d=f-y
        if abs(d)<1: y=f
        else:
            y+=.5 if d>0 else -.5
            if abs(d)>=5.5: y+=(f-y)*vf/10
    return f,y
r=camy.load(sys.argv[1]); gs=sorted(r); lo,hi=int(sys.argv[2]),int(sys.argv[3])
states=[(r[gs[0]]['cy']/100+.005,)*2]
for a,b in zip(gs,gs[1:]):
    A,B=r[a],r[b]; new={}
    for (f,y) in states:
        for m in itertools.product((0,1),repeat=3):
            ts=[min(B['Ey'] if s else A['Ey'],B['y'],0)/100*.2 for s in m]
            f2,y2=stepall(f,y,ts)
            if abs(y2-(B['cy']+.5)/100)<=.0075: new.setdefault((round(f2,3),round(y2,3)),set()).add(''.join(map(str,m)))
    if lo<=b<=hi: print(b,int(B['st']),int(B['Est']),int(A['Ey']),int(B['Ey']),int(B['cy']),{k:sorted(v) for k,v in list(new.items())[:4]})
    if not new: new={(y,y):0 for y in (B['cy']/100+.005,)}
    states=list(new)
