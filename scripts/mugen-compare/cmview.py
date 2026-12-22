import sys
from cmdata import *
from cmtok import Model
D=load(sys.argv[1]); m=Model()
one=[i for i,n in enumerate(NAMES) if ',' not in n and '+' not in n and ' ' not in n and n[0]!='/']
R=[tuple(map(int,r.split('-'))) for r in sys.argv[2:]]
for k,(h,a,f) in enumerate(D):
    w=m.step(h,f%10!=0)
    if any(x<=k<y for x,y in R):
        g=[NAMES[i] for i in one if i in a] if a is not None else []
        print(k,'R' if f else 'L',(''.join(sorted(h)) or '-').ljust(4),'pop',str(m.e).ljust(14),'saw',' '.join(g).ljust(36),'model',' '.join(x for x in sorted(w) if x in NAMES))
    if any(k==y for x,y in R): print()
