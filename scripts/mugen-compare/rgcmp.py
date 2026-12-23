import glob,sys,numpy as np
from PIL import Image
S='/tmp/claude-0/s/542574617194/scratchpad/xp/'+sys.argv[1]+'/'
P=[(320,370),(375,370),(320,440),(375,440),(330,408)]
def seq(k):
    r=[]
    for f in sorted(glob.glob(S+k+'/*')):
        a=np.array(Image.open(f).convert('RGB')).astype(int)
        r.append([tuple(int(v) for v in (a[y,x] if k=='m' else a[y//2,40+x//2])) for x,y in P])
    i=next(i for i,v in enumerate(r) if v[0]!=r[0][0]); return r[i:]
D=int(sys.argv[3]) if len(sys.argv)>3 else 0
m,s=seq('m')[D:],seq('s')[D:]
names=sys.argv[2].split() if len(sys.argv)>2 else 'plain A A1 S AS128D128 AS64D192 AS256D128 t:add t:add1 t:sub t:128,128 t:200,100 t:none t:default palfx+mul palfx-color0 explod explod+shadow'.split()
for i,n in enumerate(names):
    t=2*i+1
    if t<len(m) and t<len(s): print('%-13s'%n,'M',*m[t]); print(' '*13,'S',*s[t], '' if max(abs(u-v) for a,b in zip(m[t],s[t]) for u,v in zip(a,b))<=8 else '   <--')
