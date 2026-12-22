"""zoommodel.py STATE STAGE [-v]: a model of MUGEN 1.1's camera against a capture (zoomcmp.sh)"""
import re,sys
S='/tmp/claude-0/s/542574617194/scratchpad'
st,sg=int(sys.argv[1]),sys.argv[2]
t=open(f'{S}/run/assets/stages/{sg}.def').read()
def g(k,d): m=re.search(r'(?mi)^ *%s *= *(-?[\d.]+)'%k,t); return float(m.group(1)) if m else d
zo,zi=g('zoomout',1),max(g('zoomin',1),g('zoomout',1)); ten=g('tension',60); bl,br=g('boundleft',0),g('boundright',0); bh,bw=g('boundhigh',0),g('boundlow',0); vf=g('verticalfollow',.2); ft=g('floortension',0); sl,sr=g('screenleft',15),g('screenright',15)
th,tn=g('tensionhigh',None),g('tensionlow',None); YT=th is not None and tn is not None; zoff=g('zoffset',200)
H=160.; mL,mR=bl-H/zo,br+H/zo
R=[]
for l in open(f'{S}/cmp/zcam_{st}_{sg}/mugen.txt'):
    v=[int(x) for x in re.findall(r'-?\d+',(l.split(None,1)+[''])[1])]
    if len(v)>=18 and v[2]==st: R.append(v[3:])
def target(T,lo,hi,top):
    ms=zi
    if YT: ms=min(ms,max(240/(tn-(top-th)),zo))
    c=(T[0]+T[1])/2; tl,tr=c-H/ms,c+H/ms
    if tl<mL: tr+=mL-tl; tl=mL
    if tr>mR: tl=max(tl+mR-tr,mL); tr=mR
    if lo<tl+ten: n=max(lo-ten,mL); tr=max(tr-(tl-n),min(hi+ten,mR)); tl=n
    elif hi>tr-ten: n=min(hi+ten,mR); tl=min(tl-(tr-n),max(lo-ten,mL)); tr=n
    if tr-tl>2*H/zo+1e-6:
        a=max(tl+ten-lo,0); b=max(hi-(tr-ten),0); d=(tr-tl)-2*H/zo
        if a>b: q=min(a-b,d); tr-=q; d-=q
        elif b>a: q=min(b-a,d); tl+=q; d-=q
        tl+=d/2; tr-=d/2
        if lo-tl<sl:
            d=min(sl-(lo-tl),tl-mL)
            if tr-hi<sr: d-=min(sr-(tr-hi),mR-tr)
            tl-=d; tr-=d
        elif tr-hi<sr: d=min(sr-(tr-hi),mR-tr); tl+=d; tr+=d
    return tl,tr
def smooth(o,t,vl,vr):
    n=o
    for i in range(3):
        o=n; n+=(t-n)*.05; a=t-n
        n= t if abs(a)<=.1 else n+(.1 if a>0 else -.1)
        if 0<n-o<vr: n=min(o+vr,t)
        elif 0>n-o>vl: n=max(o+vl,t)
    return n
W=lambda v:(v[1]+v[4])/100
c,z=R[0][4]/100,R[0][3]/1e4; L,Rr=c-H/z,c+H/z; T=(L,Rr); px=W(R[0]); y=fy=ft*vf; bad=0; pt=R[0][0]-1
for i,v in enumerate(R):
    lo_=W(v); en=v[14]/100+(v[4]/100-v[6]/20); lo,hi=min(lo_,en),max(lo_,en)
    vx=0 if st in(5605,5613) or abs(lo_-px)>9 else lo_-px; px=lo_
    for skipped in range(v[0]-pt):
        T=target(T,lo,hi,min(v[2]/100,0)); vl,vr=(vx,0) if lo_<en else (0,vx)
        L,Rr=smooth(L,T[0],vl,vr),smooth(Rr,T[1],vl,vr); z=2*H/(Rr-L); c=(L+Rr)/2
        if YT:
            Y=zoff*(T[1]-T[0])/2/H+min(v[2]/100,0)-th
            for k in range(3):
                y=(y+Y)*.5
                if abs(Y-y)<2.5: y=Y; break
                y+=2.5 if Y>y else -2.5
        else:
            Y=(min(v[2]/100,0)+ft)*vf
            for k in range(3):
                fy=fy*.85+Y*.15
                if abs(Y-fy)<.25: fy=Y
                if abs(y-fy)<1: y=fy
                else:
                    d=fy-y; y+=.5 if d>0 else -.5
                    if abs(d)>=5.5: y+=(fy-y)*vf/10
            y=min(max(y,bh),bw)
    pt=v[0]; cy=min(max(y,bh),bw)
    e=(abs(z*1e4-v[3])>6,abs(c*100-v[4])>6,abs(cy*z*100-v[5])>6)
    if any(e) or '-v' in sys.argv:
        bad+=any(e)
        if bad<14 or '-v' in sys.argv: print(v[0],'pos',lo_,v[2]/100,'zoom %d %d cam %d %d y %d %d'%(z*1e4,v[3],c*100,v[4],cy*z*100,v[5]),'T %.2f %.2f'%T)
print(st,sg,len(R),'ticks',bad,'wrong')
if '-e' in sys.argv:
    p=None
    for v in R:
        z=v[3]/1e4; c=v[4]/100; a,b=c-160/z,c+160/z; en=v[14]/100+(v[4]/100-v[6]/20)
        print(v[0],'lo %.2f hi %.2f L %.2f R %.2f'%(W(v),en,a,b),'d %.2f %.2f'%(a-p[0],b-p[1]) if p else ''); p=(a,b)
