# snd.py RAW T0 KEYS: when sounds start in a recording (44100 mono s16), and the keys
import sys,array
a=array.array('h',open(sys.argv[1],'rb').read()); t0=float(open(sys.argv[2]).read()); w=441
env=[max(abs(x) for x in a[i:i+w]) for i in range(0,len(a)-w,w)]
ev=[(float(l.split()[-1]),'KEY '+l.split()[0]) for l in open(sys.argv[3]) if ' at ' in l]
q=99
for i,e in enumerate(env):
    if e>150:
        if q>=8: n=next((k for k in range(i,len(env)) if max(env[k:k+8] or [0])<=150),len(env)); ev.append((t0+i/100,'sound %.2f s, peak %d, energy %d'%((n-i)/100,max(env[i:n] or [0]),sum(env[i:n])/max(1,n-i))))
        q=0
    else: q+=1
for t,s in sorted(ev): print('%.2f %s'%(t-t0,s))
