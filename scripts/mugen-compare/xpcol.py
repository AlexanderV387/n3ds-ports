#!/usr/bin/env python3
"""xpcol.py NAME [-v column from to]: xpcmp.py for the batteries of columns 45 wide (the afterimages), the colours seen in each at their heights. As xpcmp.py: each colour's box (left,top,right,bottom in the game's
320x240) and size in pixels, tick by tick from the first one seen, in MUGEN's
pictures and the simulator's; the runs of ticks where they differ."""
import glob, os, re, subprocess, sys
import numpy as np
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad'
exec(re.search(r'COLOURS=.*',open(S+'/tools/xpchar.py').read()).group(0))
name=sys.argv[1]; TOL=12
LEVEL=np.full(256,99,int)
for l,v in enumerate((0,132,255)): LEVEL[max(0,v-TOL):v+TOL+1]=l
CODE={sum((0,132,255).index(v)*w for v,w in zip(col,(1,3,9))):c for c,col in enumerate(COLOURS)}
def boxes(a,scale):
    code=LEVEL[a[...,0]]+3*LEVEL[a[...,1]]+9*LEVEL[a[...,2]]; code[:int(34*scale)]=99
    ys,xs=np.where((code>0)&(code<26)); k=code[ys,xs]*8+np.minimum(7,(xs/scale-10)//45).astype(int); out={}
    for v in np.unique(k):
        c=CODE.get(int(v)//8); m=k==v; n=int(m.sum())
        if c is None or n<4*scale: continue
        out[(int(v)%8,c)]=int(round(ys[m].min()/scale))
    return out
def seq(kind):
    r=[]
    for f in sorted(glob.glob(f'{S}/xp/{name}/{kind}/*')):
        a=np.array(Image.open(f).convert('RGB'))
        r.append(boxes(a,2) if kind=='m' else boxes(a[:240,40:360],1))
    first=next((i for i,b in enumerate(r) if b),None)
    if first is None: print('nothing seen in',kind); return []
    return r[first:]
m,s=seq('m'),seq('s')
def bad(k): return sum(m[t]!=s[t+k] for t in range(2,min(len(m),len(s)-k)))
k=min((0,1),key=bad); s=s[k:]; n=min(len(m),len(s)); print(name,n,'ticks'+(', MUGEN a tick ahead' if k else ''))
def fmt(b,h): return ' '.join('%d'%c for (q,c),y in sorted(b.items(),key=lambda x:-x[1]) if q==h) or '-'
v=[int(x) for x in sys.argv[3:]] if '-v' in sys.argv else None
for h in range(7):
    if not any(q==h for b in m+s for q,_ in b): continue
    bads=[t for t in range(n) if {c:y for (q,c),y in m[t].items() if q==h}!={c:y for (q,c),y in s[t].items() if q==h}]
    print('column',h,'ok' if not bads else '%d ticks differ: %s'%(len(bads),bads[:12]))
    if v and v[0]==h:
        for t in range(v[1],min(n,v[2]+1)): print('  %2d MUGEN %-40s| sim %s'%(t,fmt(m[t],h),fmt(s[t],h)))
