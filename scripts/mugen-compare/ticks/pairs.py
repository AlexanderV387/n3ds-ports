# pairs.py RUN STATE T0 STEP N X0 X1 Y0 Y1 COLS OUT: MUGEN's picture over the simulator's at the same ticks from P1's first tick in STATE
import sys
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad/'; n=sys.argv[1]; st,t0,step,N,x0,x1,y0,y1,c=map(int,sys.argv[2:11]); out=sys.argv[11]
A={}; B={}
for l in open(S+'simul/%s.txt'%n).read().split('\n')[1:]:
    l=l.split()
    if len(l)>8: A[int(l[3])]=(int(l[0]),int(l[6]))
for l in open(S+'team/c_%s.txt'%n):
    l=l.split()
    if len(l)>8: B[int(l[2])]=int(l[5])
a0=min(g for g,(i,s) in A.items() if s==st); b0=min(g for g,s in B.items() if s==st)
w=1560//c; h=int(w*(y1-y0)/(x1-x0)); o=Image.new('RGB',(w*c,(2*h+6)*((N+c-1)//c)),(90,0,0))
for k in range(N):
    t=t0+k*step
    try:
        m=Image.open(S+'cont/%s/%d.png'%(n,A[a0+t][0])).convert('RGB').crop(((x0-160)*3+640,y0*3,(x1-160)*3+640,y1*3)).resize((w,h),0)
        s=Image.open(S+'team/c_%s_s/shot%05d.ppm'%(n,b0+t+1)).convert('RGB').crop((x0+40,y0,x1+40,y1)).resize((w,h),0)
    except Exception as e: continue
    o.paste(m,(k%c*w,k//c*(2*h+6))); o.paste(s,(k%c*w,k//c*(2*h+6)+h))
o.save(S+out)
