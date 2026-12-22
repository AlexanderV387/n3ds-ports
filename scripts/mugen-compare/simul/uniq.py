# The rows of a reading where anything but the times changes.
import sys
skip={'img','time'}|set(sys.argv[2].split(',') if len(sys.argv)>2 else [])
last=None
rows=[l.split() for l in open(sys.argv[1])]
h=rows[0]; w=[max(len(r[i]) if i<len(r) else 0 for r in rows) for i in range(len(h))]
for v in rows:
    k=[x for n,x in zip(h,v) if n not in skip]
    if k!=last: print(' '.join(x.rjust(w[i]) for i,x in enumerate(v)))
    last=k
