# dust.py NAME real|sim: the ticks at which a new cloud appears (white-grey blob at the feet's line between the players), with E's state and time
import sys
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad/'; n,kind=sys.argv[1:3]
rows=[]
if kind=='real':
    for l in open(S+'simul/%s.txt'%n).read().split('\n')[1:]:
        l=l.split()
        if len(l)>20: rows.append((l[0],[int(float(v)) if v.replace('-','').replace('.','').isdigit() else -9 for v in l[3:]]))
else:
    for l in open(S+'team/c_%s.txt'%n):
        l=l.split()
        if len(l)>20: rows.append((int(l[2])+1,[int(float(v)) for v in l[2:]]))
last=0
for f,v in rows:
    st,Est,Et,Ex=v[3],v[12],v[13],v[14]
    if not 5000<=Est<=5030 and Est!=0: continue
    try: im=Image.open(S+('cont/%s/%s.png'%(n,f) if kind=='real' else 'team/c_%s_s/shot%05d.ppm'%(n,f))).convert('RGB')
    except Exception: continue
    sc,ox=(3,160) if kind=='real' else (1,40)
    c=0
    for y in range(201,204):
        for x in range(150,250):
            p=im.getpixel((int((x+.5)*sc)+ox,int((y+.5)*sc)))
            if min(p)>90 and max(p)-min(p)<30: c+=1
    if c and not last: print('st',st,'E',Est,Et,'Ex',Ex,'gt',v[0])
    last=c
