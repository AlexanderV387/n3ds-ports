#!/usr/bin/env python3
"""cmcmp.py NAME: the commands active each tick, the simulator's (cm/NAME.log) against MUGEN's (cm/NAME.m)"""
import os,sys,collections
sys.path.insert(0,'/tmp/claude-0/s/542574617194/scratchpad/tools')
from cmdata import *
nm=sys.argv[1]; m=rows(S+nm+'.m'); sim={}
import re
for l in open(S+nm+'.log',errors='replace'):
    if l.startswith('clip '):
        v=[int(x) for x in re.findall(r'-?\d+',re.split('[a-zA-Z]',l[5:])[0])]
        if len(v)==len(m[0]) and v[0]==1: sim[v[1]]=v
bad=collections.Counter(); ex={}; n=0; col=0
for k,r in enumerate(m):
    if r[1]!=m[0][1]+k or len(r)!=len(m[0]): continue
    s=sim.get(r[1])
    if not s: continue
    n+=1; col+=r[2]!=s[2]
    if r[2]!=s[2] and col<4: print('   col3 at',k,r[2],s[2])
    for i in range(len(NAMES)):
        a=r[3+i//10]>>i%10&1; b=s[3+i//10]>>i%10&1
        if a!=b: bad[i]+=1; ex.setdefault(i,[]).append('+-'[b]+str(k))
print(nm,n,'ticks compared,',len(bad),'commands wrong,',sum(bad.values()),'ticks; facing/pause wrong',col)
for i in sorted(bad)[:int(os.environ.get('MAX','12'))]: print('  %-26s %3d  %s'%(NAMES[i],bad[i],' '.join(ex[i][:10])))
