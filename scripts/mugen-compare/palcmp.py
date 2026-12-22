#!/usr/bin/env python3
"""palcmp.py NAME: each column's own sprite's colour, tick by tick, MUGEN | sim."""
import glob, sys, numpy as np
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad/xp/'
def seq(name,kind):
    sc=2 if kind=='m' else 1; r=[]
    for f in sorted(glob.glob(S+name+'/'+kind+'/*')):
        a=np.array(Image.open(f).convert('RGB')).astype(int); r.append(a if kind=='m' else a[:240,40:360])
    # the first tick: something new at the start of a column (the ground is black)
    first=next(i for i in range(len(r)) if any(r[i][202*sc,(30+45*k)*sc].any() for k in (0,1,5) ) )
    return [[tuple(int(v) for v in a[(202-8*(t%16))*sc,(30+45*k)*sc]) for k in range(6)] for t,a in enumerate(r[first:])]
m,s=seq(sys.argv[1],'m'),seq(sys.argv[1],'s')
for k in range(6):
    print('col',k); last=None
    for t in range(min(16,len(m),len(s))):
        l=(m[t][k],s[t][k])
        if l!=last: print('  t%d'%t,*l,'' if max(abs(x-y) for x,y in zip(*l))<5 else '  <<')
        last=l
