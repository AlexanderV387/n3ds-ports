# the camera's height with four players (Simul): from which of a tick's steps each one's new height counts (0 to n), against MUGEN's numbers
import sys,itertools
S='/tmp/claude-0/s/542574617194/scratchpad/'; K=('y','Py','Ey','Qy')
def load(n):
    nm=open(S+'simul/%s.nm'%n).read().strip().split(','); R={}
    for l in open(S+'simul/%s.txt'%n).read().split('\n')[1:]:
        try: r=dict(zip(nm,[float(v) for v in l.split()[3:]])); R[int(r['gt'])]=r; r['cy']
        except (ValueError,KeyError): pass
    return R
def step(f,y,t,vf=.2,thr=.2133):
    f=f*.85+t*.15
    if abs(t-f)<thr: f=t
    d=f-y
    if abs(d)<1: return f,f
    y+=.5 if d>0 else -.5
    if abs(d)>=5.5: y+=(f-y)*vf/10
    return f,y
def run(rows,o,n):
    gs=sorted(rows); f=y=rows[gs[0]]['cy']/100+.005; bad=[];c=0;since=0
    for a,b in zip(gs,gs[1:]):
        A,B=rows[a],rows[b]
        if b!=a+1: f=y=B['cy']/100+.005; since=0; continue
        for i in range(n):
            f,y=step(f,y,min([0]+[(B if i>=k else A)[c_] for k,c_ in zip(o,K)])/100*.2)
        since+=1; e=abs(y-(B['cy']+.5)/100)
        if since>12: c+=1
        if since>12 and e>.012: bad.append((b,B['cy'],round(y*100,1)))
    return len(bad),c,bad
if __name__=='__main__':
    for n in sys.argv[1:]:
        rows=load(n); print(n,len(rows)); res=[]
        for steps in (3,5):
            for o in itertools.product(range(steps+1),repeat=4): res.append((run(rows,o,steps)[:2],steps,o))
        res.sort(); print(*res[:14],sep='\n')
