# aic.py NAME: MUGEN's against the simulator's ages (whole ticks) of ai.py, the ticks that differ
import subprocess,sys,re
S='/tmp/claude-0/s/542574617194/scratchpad/'
def get(n,k,s):
    d={}
    for l in subprocess.run(['python3',S+'team/ai.py',n,k,str(s)],capture_output=True,text=True).stdout.split('\n'):
        if l: t,_,r=l.partition(' '); d[int(t)]=sorted({int(float(a)+.3) for a,b in eval(r) if abs(float(a)-round(float(a)))<.2 and float(a)>0.6},reverse=True)
    return d
for s in (8000,8001,8002):
    a,b=get(sys.argv[1],'real',s),get(sys.argv[1],'sim',s); bad=[t for t in a if a[t]!=b.get(t)]
    print(sys.argv[1],s,len(a),len(b),'differ:',[(t,a[t],b.get(t)) for t in bad][:14])
