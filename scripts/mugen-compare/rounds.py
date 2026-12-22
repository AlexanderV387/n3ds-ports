# rounds.py F: "clip" rows of a round's end, one line each time anything but the times changes
import sys,re
names=sys.argv[2].split(';'); t0=None; prev=None; seen=None
skip={'time','enemy,time','gametime'}
for l in open(sys.argv[1]):
    v=[int(x) for x in re.findall(r'-?\d+',l.replace('clip ','',1) if l.startswith('clip') else l.split(None,1)[1])]
    v=v[-(len(names)+1):] if len(v)>len(names) else v
    d=dict(zip(['stateno']+names,v))
    if d==seen: continue
    seen=d
    if d.get('roundstate')==3 and t0 is None: t0=d['gametime']
    k=tuple(x for n,x in zip(['stateno']+names,v) if n not in skip)
    if k!=prev and t0 is not None: print(d['gametime']-t0,' '.join(f'{n}={x}' for n,x in d.items()))
    prev=k
print('last',d['gametime']-(t0 or 0))
