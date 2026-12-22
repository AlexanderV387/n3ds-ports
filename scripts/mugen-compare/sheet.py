import glob,sys,numpy as np
from PIL import Image
n=sys.argv[1]; b=tuple(map(int,sys.argv[2].split(','))); ts=range(*map(int,sys.argv[3].split(','))); off=int(sys.argv[4]) if len(sys.argv)>4 else 0
S='/tmp/claude-0/s/542574617194/scratchpad/'
def load(k,crop): return [np.array(Image.open(f).convert('RGB'))[crop] for f in sorted(glob.glob(S+'xp/'+n+'/'+k+'/*'))]
M=load('m',np.s_[:]); G=load('s',np.s_[:240,40:360]); up=lambda a:np.kron(a,np.ones((2,2,1),np.uint8))
c=lambda a:a[b[1]*2:b[3]*2,b[0]*2:b[2]*2]
row=lambda t:np.concatenate([c(M[t]),c(up(G[t+off]))],0)
Image.fromarray(np.concatenate([row(t) for t in ts],1)).save(S+'sheet.png')
