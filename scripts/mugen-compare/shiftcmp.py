"""shiftcmp.py NAME...: xpcmp's boxes with every sprite of the simulator SHIFT ticks later (0 and 1)"""
import re,collections,subprocess,sys
for n in sys.argv[1:]:
    o=subprocess.run(['python3','xpcmp.py',n,'-v'],capture_output=True,text=True).stdout
    M,I={},{}
    for l in o.split('\n'):
        m=re.match(r'(\d+) (\d+) (.*?) \| (.*)',l)
        if not m: continue
        t,c=int(m[1]),int(m[2])
        for D,x in((M,m[3]),(I,m[4])):
            v=re.match(r'(-?[\d.]+),(-?[\d.]+)-(-?[\d.]+),(-?[\d.]+)',x); D[c,t]=tuple(map(float,v.groups())) if v else None
    for sh in (0,1):
        bad=collections.Counter(); ex=[]
        for (c,t),v in M.items():
            if t<5 or (c,t-sh) not in I: continue
            w=I[c,t-sh]
            if (v is None)!=(w is None) or v and max(abs(a-b) for a,b in zip(v,w))>1.6: bad[c]+=1; ex.append((c,t,v,w))
        print(n,'shift',sh,sum(bad.values()),dict(bad),ex[:6] if sh else '')
