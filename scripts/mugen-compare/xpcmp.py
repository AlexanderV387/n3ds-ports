#!/usr/bin/env python3
"""xpcmp.py NAME [-v]: each colour's box (left,top,right,bottom in the game's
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
    ys,xs=np.where((code>0)&(code<27)&(code!=26)); k=code[ys,xs]; out={}
    for v in np.unique(k):
        c=CODE.get(int(v)); m=k==v; n=int(m.sum())
        if c is None or n<4*scale: continue
        x,y=xs[m],ys[m]; out[c]=(x.min()/scale,y.min()/scale,(x.max()+1)/scale,(y.max()+1)/scale,n/scale/scale)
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
# the first tick may be missing in MUGEN's pictures: the shift that fits best
def off(a,b):
    if (a is None)!=(b is None): return True
    return a is not None and (max(abs(x-y) for x,y in zip(a[:4],b[:4]))>1.01 or abs(a[4]-b[4])>max(8,a[4]*.15))
def bad(k): return sum(off(m[t].get(c),s[t+k].get(c)) for t in range(2,min(len(m),len(s)-k)) for c in range(len(COLOURS)))
k=min((0,1),key=bad); s=s[k:]; n=min(len(m),len(s)); print(name,n,'ticks'+(', MUGEN a tick ahead' if k else ''))
def fmt(b): return 'none' if b is None else '%g,%g-%g,%g n%g'%b
for c in range(len(COLOURS)):
    runs=[]; seen=0
    for t in range(n):
        a,b=m[t].get(c),s[t].get(c); seen|=a is not None or b is not None
        isBad=off(a,b)
        if isBad:
            if runs and runs[-1][1]==t-1: runs[-1][1]=t
            else: runs.append([t,t,a,b])
        if '-v' in sys.argv and (len(sys.argv)<4 or c==int(sys.argv[3])) and (len(sys.argv)<5 or int(sys.argv[4])<=t<=int(sys.argv[5])): print(t,c,fmt(a),'|',fmt(b))
    if not seen: continue
    print('%2d %s'%(c,'ok' if not runs else ''),*['\n    t%d-%d MUGEN %s | sim %s'%(x[0],x[1],fmt(x[2]),fmt(x[3])) for x in runs[:4]])
