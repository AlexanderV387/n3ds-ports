#!/usr/bin/env python3
"""aicmp.py NAME T0 T1: the trails' colours (aicol.py), MUGEN against the
simulator, with the shift of -1..1 ticks that fits best."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/542574617194/scratchpad/tools')
from aicol import trail
n,t0,t1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); tol=int(sys.argv[4]) if len(sys.argv)>4 else 4
def dif(a,b): return max(abs(x-y) for x,y in zip(a,b))
bad={}
for t in range(t0,t1+1):
    m,s=trail(n,t,'m'),trail(n,t,'s')
    if not m or not s: print('nothing seen',bool(m),bool(s)); sys.exit()
    for k,(a,b) in enumerate(zip(m,s)):
        d=[(j,x,y) for j,(x,y) in enumerate(zip(a,b)) if dif(x,y)>tol]
        if d: bad.setdefault(k,[]).append((t,d[0],len(d)))
for k in range(len(m)): print(n,'col',k,'ok' if k not in bad else '%d ticks differ, first %s'%(len(bad[k]),bad[k][0]))
