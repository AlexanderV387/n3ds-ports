import re,sys
S='/tmp/claude-0/s/542574617194/scratchpad/cmp/'
def load(n,st):
    out=[]
    for l in open(S+n+'/mugen.txt'):
        if len(l.split(None,1))<2: continue
        v=[int(x) for x in re.findall(r'-?\d+',l.split(None,1)[1])]
        if len(v)>=9 and v[2]==st: out.append((v[3],v[5]/100,v[7]/100))
    return out
def sim(rows,vf,ft,lo,snap,big,y2=.25,noMin=0,high=-1000,floorT=0):
    yw=0;ny=0;res=[]
    if noMin: yw=ft*vf
    for t,y,c in rows:
        T=(y+ft)*vf
        if not noMin: T=min(0,T)
        for i in range(3):
            yw=yw*.85+T*.15
            if abs(T-yw)<y2: yw=T
            d=yw-ny
            if abs(d)<snap: ny=yw
            else:
                ny+=(.5 if d>0 else -.5)
                if abs(d)>big: ny+=(yw-ny)*vf/10
        ny=max(high,min(0,ny))
        res.append((t,y,c,ny))
    return res
if __name__=='__main__':
    for n,st,vf,ft,high in (('zcam_5604',5604,.2,0,-22),('zcam_5605',5605,.2,0,-22),('zcam_5604_b2',5604,.7,20,-80)):
        rows=load(n,st)
        for snap in (.5,.75,1,1.25,1.5,2):
            for big in (0,3,4,5,5.5,6,8):
              for noMin in (0,1):
                r=sim(rows,vf,ft,0,snap,big,noMin=noMin,high=high); e=[abs(a[2]-a[3]) for a in r]
                print(n,snap,big,noMin,'max %.2f sum %.2f'%(max(e),sum(e)))
