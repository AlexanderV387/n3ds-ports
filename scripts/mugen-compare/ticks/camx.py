# offline model of MUGEN's camera x (black.def: 320 wide, tension 60, bounds +-150, screenleft/right 15, no zoom)
import sys; sys.path.insert(0,'/tmp/claude-0/s/542574617194/scratchpad/team'); import camy
H=160.; TEN=60.; BL,BR=-150.-H,150.+H; SL=SR=15.
def target(T,lo,hi):
    l,r=T-H,T+H; sl,br=BL,BR
    if lo<l+TEN: nl=max(lo-TEN,sl); r=max(r-(l-nl),min(hi+TEN,br)); l=nl
    elif hi>r-TEN: nr=min(hi+TEN,br); l=min(l-(r-nr),max(lo-TEN,sl)); r=nr
    ex=(r-l)-2*H
    if ex>1e-6:
        a=max(l+TEN-lo,0); b=max(hi-(r-TEN),0)
        if a>b: t=min(a-b,ex); r-=t; ex-=t
        elif b>a: t=min(b-a,ex); l+=t; ex-=t
        l+=ex/2; r-=ex/2
        if lo-l<SL:
            m=min(SL-(lo-l),max(l-sl,0))
            if r-hi<SR: m-=min(SR-(r-hi),max(br-r,0))
            l-=m; r-=m
        elif r-hi<SR:
            m=min(SR-(r-hi),max(br-r,0)); l+=m; r+=m
    return (l+r)/2
def run(rows,persist,late2,early,verbose=0,veluse=1):
    gs=sorted(rows); c=T=rows[gs[0]]['cx']/100; bad=[]
    for a,b in zip(gs,gs[1:]):
        A,B=rows[a],rows[b]
        if b!=a+1: c=T=B['cx']/100; continue
        for i in range(3):
            x1=(B if i>=early else A)['x']/100; x2=(B if i>=late2 else A)['Ex']/100
            v1=(B['x']-A['x'])/100; v2=(B['Ex']-A['Ex'])/100
            lo,hi=min(x1,x2),max(x1,x2); vl,vr=(v1,v2) if x1<=x2 else (v2,v1)
            T=target(T if persist else c,lo,hi)
            d=T-c; s=d*.05; m=c+s; left=T-m
            if abs(left)<=.1: m=T
            else: m+=.1 if left>0 else -.1
            s=m-c
            vl=0 if abs(vl)>10 else vl; vr=0 if abs(vr)>10 else vr
            if veluse:
                if s>0 and s<vr: m=min(c+vr,T)
                elif s<0 and s>vl: m=max(c+vl,T)
            c=m
        if abs(c-(B['cx']+.5)/100)>.012: bad.append((b,B['x'],B['Ex'],B['cx'],round(c*100,1),round(T*100,1)))
    return bad
if __name__=='__main__':
    for n in sys.argv[1:]:
        r=camy.load(n); print(n,len(r))
        for p in (0,1):
            for l2 in (0,1): b=run(r,p,l2,0); print(' persist',p,'late',l2,len(b),b[:4])
