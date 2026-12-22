#!/usr/bin/env python3
"""fxcmp.py NAME X0,Y0,X1,Y1...: whole pictures: each box's difference (0..255 a
lit pixel) between MUGEN's and the simulator's, by the best shift in ticks;
fxcmp.png: MUGEN over the simulator over the difference, every 3 ticks"""
import glob,sys,numpy as np
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad'; n=sys.argv[1]
def m(f): a=np.array(Image.open(f).convert('RGB')).astype(float); return a.reshape(240,2,320,2,3).mean((1,3))
def s(f): return np.array(Image.open(f).convert('RGB')).astype(float)[:240,40:360]
M=[m(f) for f in sorted(glob.glob(f'{S}/xp/{n}/m/*'))]; G=[s(f) for f in sorted(glob.glob(f'{S}/xp/{n}/s/*'))]
B=[tuple(map(int,b.split(','))) for b in sys.argv[2:]]
cut=lambda a,b:a[b[1]:b[3],b[0]:b[2]]
def first(L): return next(i for i,a in enumerate(L) if any(cut(a,b).max()>60 for b in B))

# where most boxes agree on the start: the tick P1 leaves its stand (it is not drawn in 5555)
def gone(L): return next(i for i,a in enumerate(L) if np.abs(a[34:200]-L[0][34:200]).sum(2).max(1).sum()>4000)
fm,fs=gone(M),gone(G); M,G=M[fm:],G[fs:]; print(n,'first',fm,fs)
for b in B:
    r=[]
    for sh in range(-2,3):
        d=[]
        for t in range(2,min(len(M),len(G))-2):
            a,g=cut(M[t],b),cut(G[t+sh],b); lit=(np.maximum(a,g).max(2)>16).sum(); d.append((np.abs(a-g).sum()/3/lit if lit else 0,lit))
        r.append((sum(x*l for x,l in d)/max(1,sum(l for _,l in d)),sh,d))
    e,sh,d=min(r,key=lambda x:x[0]); print(b,'shift',sh,'mean %.1f'%e,' '.join('%d'%x for x,_ in d[:40]))
T=list(range(0,min(len(M),len(G)),3))[:12]
o=np.concatenate([np.concatenate([M[t],G[t],np.abs(M[t]-G[t])],0) for t in T[:int(6)]],1)
Image.fromarray(o.clip(0,255).astype('uint8')).save(S+'/fxcmp.png')
