"""tab.py NAME [FILE]: the tones of battery NAME by slot: MUGEN's recording (or FILE)"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/542574617194/scratchpad/sound')
import re,numpy as np,tones,batteries
from tones import *
n=sys.argv[1]; b=batteries.B[n]; f=sys.argv[2] if len(sys.argv)>2 else '/tmp/claude-0/s/542574617194/scratchpad/sound/%s.m'%n
REF=2100 if False else None
ev=events(f,[2,.5] if n in('s1',) else [])
# overtones and leaks out: below 7% of a louder one sounding then
ev=[e for e in ev if not any(o is not e and o[0]<=e[0]+3 and o[1]>=e[0] and e[3].sum()<.07*o[3].sum() for o in ev)]
# the first event aligned: tried on the slots' times, the best fit
at=sorted({t for t in b['at']}); T=[e[0]*.6 for e in ev]
best=max(((sum(min(abs(t-T[i]+a0-a) for a in at)<2.5 for t in T),-i,T[i]-a0) for i in range(len(T)) for a0 in at[:4]),default=None)
off=best[2]; ref=float(sys.argv[3]) if len(sys.argv)>3 else None
if not ref:
    vals=sorted(e[3].sum()/2 for e in ev if e[0]*.6-off>-3); ref=vals[len(vals)//2]
print('ref %.0f'%ref)
G=b['gap']
for i,s in enumerate(b['slots']):
    t0=at[0]+0; lo=b['t0']+G*i
    r=[]
    for e in ev:
        t=e[0]*.6-off
        if lo-6<=t<lo+G-6: r.append('%+.0f:t%s %.0ft %.2f/%.2f%s'%(t-lo,e[2],(e[1]-e[0])*.6-1.2,e[3][0]/ref,e[3][1]/ref,'' if abs(e[3]-e[4]).max()<.05*ref else '->%.2f/%.2f'%tuple(e[4]/ref)))
    d=' | '.join('%s%s'%('%+d '%dt if dt else '',w.replace('PlaySnd;value=','P ').replace('PosSet;','')) for dt,w in (s if isinstance(s,list) else [(0,s)]))
    print('%2d %-52s %s'%(i,d,'  '.join(r) or '-'))
