#!/usr/bin/env python3
"""aicol.py NAME TICK [m|s]: for each column, the colours of the cells up the
trail (newest first) at that tick after the first one seen."""
import glob, sys, numpy as np
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad/xp/'
def trail(name,t,kind,cols=6):
    l=sorted(glob.glob(S+name+'/'+kind+'/*')); sc=2 if kind=='m' else 1; first=None
    def img(f):
        a=np.array(Image.open(f).convert('RGB')).astype(int)
        return a if kind=='m' else a[:240,40:360]
    for i,f in enumerate(l):
        a=img(f)
        if abs(a[202*sc,30*sc]-np.array([0,132,255])).max()<14: first=i; break
    if first is None: return None
    a=img(l[first+t]); r=[]
    for k in range(cols):
        r.append([tuple(int(v) for v in a[int((202-8*j)*sc),int((30+45*k)*sc)]) for j in range(t,-2,-1)])
    return r
if __name__=='__main__':
    n,t=sys.argv[1],int(sys.argv[2])
    for kind in (sys.argv[3:] or ['m','s']):
        r=trail(n,t,kind)
        print(kind,'nothing' if r is None else '')
        for k,c in enumerate(r or []): print('  col',k,*c)
