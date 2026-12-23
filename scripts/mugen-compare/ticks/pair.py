# pair.py RUN MFIRST SDIR SFIRST N X0 X1 Y0 Y1 [cols]: MUGEN's pictures over the simulator's, the same part of the 4:3 screen (320x240 px of it)
import sys
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad/'; run,mf,sd,sf,n,x0,x1,y0,y1=sys.argv[1],*[int(a) if i!=1 else a for i,a in enumerate(sys.argv[2:10])]
c=int(sys.argv[10]) if len(sys.argv)>10 else 8; w=1560//c; h=int(w*(y1-y0)/(x1-x0))
o=Image.new('RGB',(w*c,(2*h+8)*((n+c-1)//c)),(60,0,0))
for k in range(n):
    m=Image.open(S+'cont/%s/%d.png'%(run,mf+k)).convert('RGB').resize((427,267) if 0 else (1280,800))
    m=m.crop((int((x0-160)*3+640),int(y0*3),int((x1-160)*3+640),int(y1*3))).resize((w,h),0)
    s=Image.open(S+'team/%s/shot%05d.ppm'%(sd,sf+k)).convert('RGB').crop((x0+40,y0,x1+40,y1)).resize((w,h),0)
    o.paste(m,(k%c*w,k//c*(2*h+8))); o.paste(s,(k%c*w,k//c*(2*h+8)+h))
o.save(S+'x.png')
