"""runcmp.py NAME TICKS [SHIFT]: each colour's runs along the middle row of its first band, MUGEN's and the simulator's"""
import sys,glob,re,numpy as np
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad'
exec(re.search(r'COLOURS=.*',open(S+'/tools/xpchar.py').read()).group(0))
n=sys.argv[1]; sh=int(sys.argv[3]) if len(sys.argv)>3 else 0
def runs(a,k):
    out={}
    for c,col in enumerate(COLOURS):
        m=(np.abs(a.astype(int)-col).max(2)<12); m[:int(36*k)]=0
        r=np.where(m.sum(1)>3*k)[0]
        if len(r)<4*k: continue
        e=r[0]
        while e<len(m) and m[e].sum()>3*k: e+=1
        y=(r[0]+e)//2; d=np.diff(np.concatenate([[0],m[y].astype(int),[0]])); a0=np.where(d==1)[0]; a1=np.where(d==-1)[0]
        out[c]='y %g-%g: '%(r[0]/k,e/k)+' '.join('%g-%g'%(x/k,z/k) for x,z in zip(a0,a1))
    return out
M=sorted(glob.glob(f'{S}/xp/{n}/m/*')); I=sorted(glob.glob(f'{S}/xp/{n}/s/*'))
for t in map(int,sys.argv[2].split(',')):
    a=runs(np.array(Image.open(M[t]).convert('RGB')),2); b=runs(np.array(Image.open(I[t-sh]).convert('RGB'))[:240,40:360],1)
    for c in sorted(set(a)|set(b)): print(t,c,'M',a.get(c)); print(t,c,'S',b.get(c))
