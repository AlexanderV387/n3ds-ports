"""trap.py NAME TICKS [SHIFT]: each colour's runs on the row under its top and the one over its bottom, MUGEN's and the simulator's"""
import sys,glob,re,numpy as np
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad'
exec(re.search(r'COLOURS=.*',open(S+'/tools/xpchar.py').read()).group(0))
n=sys.argv[1]; sh=int(sys.argv[3]) if len(sys.argv)>3 else 1
def runs(a,k):
    out={}
    for c,col in enumerate(COLOURS):
        m=(np.abs(a.astype(int)-col).max(2)<12); m[:int(36*k)]=0
        r=np.where(m.sum(1)>3*k)[0]
        if len(r)<4*k: continue
        def w(y):
            d=np.diff(np.concatenate([[0],m[y].astype(int),[0]])); return ' '.join('%g-%g'%(x/k,z/k) for x,z in zip(np.where(d==1)[0],np.where(d==-1)[0]))
        out[c]='y %g-%g top %s | bottom %s'%(r[0]/k,(r[-1]+1)/k,w(r[0]+k),w(r[-1]-k))
    return out
M=sorted(glob.glob(f'{S}/xp/{n}/m/*')); I=sorted(glob.glob(f'{S}/xp/{n}/s/*'))
for t in map(int,sys.argv[2].split(',')):
    a=runs(np.array(Image.open(M[t]).convert('RGB')),2); b=runs(np.array(Image.open(I[t-sh]).convert('RGB'))[:240,40:360],1)
    for c in sorted(set(a)|set(b)): print(t,c,'M',a.get(c)); print(t,c,'S',b.get(c))
