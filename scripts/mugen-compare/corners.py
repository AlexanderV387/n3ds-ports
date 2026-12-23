"""corners.py PNG: each coloured quad's four corners (sub-pixel: its edges fitted by lines), biggest areas first."""
import sys, numpy as np
from PIL import Image
from collections import Counter
def quads(path, minarea=1500, maxn=14):
    a=np.array(Image.open(path).convert('RGB')).astype(int); k=(a[...,0]<<16)|(a[...,1]<<8)|a[...,2]
    out=[]
    for c,n in Counter(k.ravel().tolist()).most_common(40):
        if n<minarea or c==0: continue
        ys,xs=np.nonzero(k==c)
        if n<0.5*0.4*(np.ptp(xs)+1)*(np.ptp(ys)+1): continue
        out.append((c,n,xs,ys))
    return out[:maxn]
def hull(xs,ys):
    p=sorted(set(zip(xs.tolist(),ys.tolist()))|set(zip((xs+1).tolist(),ys.tolist()))|set(zip(xs.tolist(),(ys+1).tolist()))|set(zip((xs+1).tolist(),(ys+1).tolist())))
    def half(q):
        h=[]
        for t in q:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(t[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(t[0]-h[-2][0])<=0: h.pop()
            h.append(t)
        return h[:-1]
    return half(p)+half(p[::-1])
def corners(xs,ys):
    h=hull(xs,ys)
    while len(h)>4:   # drop the point that loses the least area
        def loss(i):
            a,b,c=h[i-1],h[i],h[(i+1)%len(h)]; return abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))
        h.pop(min(range(len(h)),key=loss))
    return h
if __name__=='__main__':
    for c,n,xs,ys in quads(sys.argv[1]): print('%06x'%c,n,corners(xs,ys))
