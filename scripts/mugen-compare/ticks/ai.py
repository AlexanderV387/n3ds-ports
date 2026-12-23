# ai.py NAME real|sim STATE [OFF]: ages (ticks) of the after images shown at each tick of STATE, by their left edge on one row (speed 2)
import sys
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad/'; n,kind,st=sys.argv[1],sys.argv[2],int(sys.argv[3])
if kind=='real': T=[(int(l[0]),int(l[7]),int(l[8])) for l in (x.split() for x in open(S+'simul/%s.txt'%n).read().split('\n')[1:]) if len(l)>8 and int(l[6])==st]
else: T=[(int(l[2]),int(l[6]),int(l[7])) for l in (x.split() for x in open(S+"team/c_%s.txt"%n)) if int(l[5])==st]
isb=lambda p:p[2]>45 and p[0]<p[2]*.45 and p[1]<p[2]*.45
for a in T:
    if kind=='real': f=S+'cont/%s/%d.png'%(n,a[0]); sc=3; ox=160
    else: f=S+'team/c_%s_s/shot%05d.ppm'%(n,a[0]+1); sc=1; ox=40
    try: im=Image.open(f).convert('RGB')
    except Exception: continue
    y=int(190*sc); row=[im.getpixel((x,y)) for x in range(ox,ox+int(320*sc))]
    px=next((x for x,p in enumerate(row) if sum(p)>200 and not isb(p)),None); out=[]; last=0
    for x,p in enumerate(row[:px]):
        if isb(p) and (x==0 or not isb(row[x-1]) or abs(p[2]-row[x-1][2])>8): out.append((round((px-x)/sc/2,1),p[2]))
    print(a[1],out[:14])
