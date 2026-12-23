"""tones.py FILE [--sim]: the tones in a recording (44100 stereo s16): when each starts and ends (ticks from the first), how loud at each side
(against the first one's), and where within it the sides change."""
import sys,numpy as np
F=[500,700,980,1372,1921,2689]; H=441; TH=110
def load(p): return np.frombuffer(open(p,'rb').read()[:len(open(p,'rb').read())//4*4],'<i2').reshape(-1,2).astype(float)
def env(a,f):
    n=len(a); t=np.arange(n); W=882
    z=a*np.exp(-2j*np.pi*f*t/44100)[:,None]
    c=np.vstack([np.zeros((1,2)),np.cumsum(z,0)]); i=np.arange(0,n-W,H)
    return 2*np.abs(c[i+W]-c[i])/W       # each 10 ms, amplitude at L and R
def events(p,extra=()):
    a=load(p); ev=[]
    fs=F+[m*500 for m in extra]; E=[env(a,f) for f in fs]
    c=np.cumsum(np.concatenate([[0],(a**2).sum(1)])); i=np.arange(0,len(a)-882,H); tot=(c[i+882]-c[i])/882
    pure=sum((e**2).sum(1)/2 for e in E)/(tot+1)>.6      # the tones alone: not the announcer
    b=np.nonzero(tot>1e4)[0]                              # from the last silence of .5 s before the first long pure stretch
    st=next((k for k in range(len(pure)-12) if pure[k:k+12].all() and tot[k:k+12].min()>1e3),0)
    for k,f in list(enumerate(F))+[('%gx'%m,m*500) for m in extra]:
        e=E[fs.index(f)]; s=e.sum(1); on=s>TH; i=max(0,st-1)
        while i<len(on):
            if not on[i]: i+=1; continue
            j=i
            while j<len(on) and on[j]: j+=1
            if j-i>=3:
                q=(j-i)//4+1; ev.append([i,j,k,e[i+2:i+2+max(1,min(6,j-i-3))].mean(0),e[max(i,j-2-min(6,max(1,j-i-3))):j-2].mean(0) if j-i>4 else e[i:j].mean(0)])
            i=j
    ev.sort(key=lambda v:v[0]); return ev
def show(ev,ref=None,gap=30):
    if not ev: print('silence'); return
    ref=ref or ev[0][3].sum()/2; t0=ev[0][0]; last=None
    for i,j,k,a,b in ev:
        s='%7.1f tone %-4s %5.1f ticks  L %.2f R %.2f'%((i-t0)*.6,k,(j-i)*.6-1.2,a[0]/ref,a[1]/ref)
        if abs(a-b).max()>.06*ref: s+='  -> L %.2f R %.2f'%(b[0]/ref,b[1]/ref)
        print(s)
if __name__=='__main__':
    ev=events(sys.argv[1],[2,.5] if 's1' in sys.argv[1] else []); print('ref',ev and ev[0][3]); show(ev)
