# tick.py NAME STATE: MUGEN's ticks (simul/NAME.txt) against the simulator's (team/c_NAME.txt), from P1's first tick in STATE; ticks missed by the capture are skipped (matched by gametime)
import sys,os
S='/tmp/claude-0/s/542574617194/scratchpad/'; n,st=sys.argv[1],int(sys.argv[2])
names=open(S+'simul/%s.nm'%n).read().strip().split(',')
def num(v):
    try: return float(v)
    except ValueError: return -9
A=[[num(v) for v in l.split()[3:]] for l in open(S+'simul/%s.txt'%n).read().split('\n')[1:] if l]
B=[[num(v) for v in l.split()[2:]] for l in open(S+'team/c_%s.txt'%n).read().split('\n') if l]
i=names.index('st'); a0=next(r for r in A if r[i]==st)[0]; b0=next(r for r in B if r[i]==st)[0]
B={r[0]-b0:r for r in B}; prev=set(); img0=None
print('offset',b0-a0)
for r in A:
    t=r[0]-a0; s=B.get(t)
    if s is None or t<0: continue
    d={names[k]:(int(r[k]),int(s[k])) for k in range(1,min(len(names),len(r),len(s))) if abs(r[k]-s[k])>(int(os.environ.get('TOL','12')) if names[k] in ('x','y','Ex','Ey','cx','cy') else 0)}
    if set(d)!=prev: print(int(t),'st',int(r[i]),d if d else 'same')
    prev=set(d)
