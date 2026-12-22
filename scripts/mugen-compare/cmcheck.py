#!/usr/bin/env python3
"""cmcheck.py NAME: the ticks where the commands /F /B /D /U /x /a /y /b
(the first eight) do not say what the script holds: a key lost."""
import sys
S='/tmp/claude-0/s/542574617194/scratchpad/cm/'
def rows(p):
    out=[]
    for l in open(p):
        f=l.split(); out.append([int(x) for x in f[1:] if x!='|'])
    return out
def script(name,n):
    ev={int(l.split(':')[0]):frozenset(x for x in l.strip().split(':')[1].split(',') if x) for l in open(S+name+'.keys')}
    h=frozenset(); out=[]
    for k in range(n):
        h=ev.get(k,h); out.append(h)
    return out
if __name__=='__main__':
    m=rows(S+sys.argv[1]+'.m'); s=script(sys.argv[1],len(m)); bad=0
    for k,(r,h) in enumerate(zip(m,s)):
        want=0; d=h&set('UDLR')
        for i,c in enumerate('RLDUxayb'):
            if (c in 'RLDU' and d=={c}) or (c not in 'RLDU' and c in h): want|=1<<i
        if r[3]&255!=want: bad+=1; bad<9 and print('tick',k,sorted(h),'seen',bin(r[3]&255),'want',bin(want))
    print(len(m),'ticks',bad,'bad')
