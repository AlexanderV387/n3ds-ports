import sys; sys.path.insert(0,'/tmp/claude-0/s/542574617194/scratchpad/sound')
from tones import *
for p in sys.argv[1:]:
    print(p); a=load('/tmp/claude-0/s/542574617194/scratchpad/sound/'+p); r=[]
    for f in F:
        e=env(a,f)/2610; on=e.sum(1)>.4; i=0
        while i<len(on):
            if on[i]:
                j=i
                while j<len(on) and on[j]: j+=1
                if j-i>5: r.append((i/100,f,'%d ticks'%((j-i)*.6),e[(i+j)//2].round(2)))
                i=j
            i+=1
    for x in sorted(r,key=lambda x:x[0]): print('  %.2fs %d %s %s'%x)
