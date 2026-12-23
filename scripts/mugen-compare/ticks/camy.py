# offline model of MUGEN's camera y: per scene, error for (threshold, steps seeing P1's new, steps seeing P2's new)
import sys
S='/tmp/claude-0/s/542574617194/scratchpad/'
def load(n):
    rows={}
    names=open(S+'simul/%s.nm'%n).read().strip().split(',')
    for l in open(S+'simul/%s.txt'%n).read().split('\n')[1:]:
        l=l.split()
        if len(l)<10: continue
        r=dict(zip(names,l[3:])); 
        try: rows[int(r['gt'])]={k:float(r[k]) for k in ('st','Est','x','y','Ex','Ey','cx','cy')}
        except (ValueError,KeyError): pass
    return rows
def run(rows,thr,o1,o2,vf=.2,show=0):
    gs=sorted(rows); f=y=rows[gs[0]]['cy']/100+.005; bad=0; n=0; worst=[]
    for a,b in zip(gs,gs[1:]):
        if b!=a+1: f=y=rows[b]['cy']/100; continue
        A,B=rows[a],rows[b]
        for i in range(3):
            p1=B['y'] if i>=o1 else A['y']; p2=B['Ey'] if i>=o2 else A['Ey']
            t=min(p1,p2,0)/100*vf
            f=f*.85+t*.15
            if abs(t-f)<thr: f=t
            d=f-y
            if abs(d)<1: y=f
            else:
                y+=.5 if d>0 else -.5
                if abs(d)>=5.5: y+=(f-y)*vf/10
        e=abs(y-(B['cy']+.5)/100); n+=1
        if e>.012: bad+=1; worst.append((b,B['cy'],round(y*100,1)))
    return bad,n,worst
if __name__=='__main__':
    for n in sys.argv[1:]:
        r=load(n); print(n,len(r))
        res=[]
        for o1 in (0,1,2):
            for o2 in (0,1,2):
                for thr in (.1,.14,.16,1/6,.17,.18,.2,.21,.22,.25):
                    b=run(r,thr,o1,o2); res.append((b[0],o1,o2,round(thr,3),b[2][:4]))
        res.sort(key=lambda v:v[0]); print('\n'.join(map(str,res[:7])))
