# left.py FILE N [DEPTH]: what the Nth fight left in the heap, by who made it (eve.sh with N3DS_SIM_TRACK=1; the inlined calls too)
import re,sys,subprocess,os,collections
S='/tmp/claude-0/s/542574617194/scratchpad/'; B=os.environ.get('BIN',S+'sim_pc'); base=0x555555554000
L=open(S+'camp/m/'+sys.argv[1]+'.txt',errors='replace').read().split('\n'); n=int(sys.argv[2]); D=int(sys.argv[3]) if len(sys.argv)>3 else 4
at=[i for i,l in enumerate(L) if 'since the mark still' in l][n-1]; print(L[at]); out=[]
for l in L[at+1:]:
    m=re.match(r'  +(\d+) ((?: ?0x[0-9a-f]+)+) \((\d+) blocks',l)
    if not m: break
    out.append((int(m[1]),int(m[3]),[int(a,16) for a in m[2].split()]))
A=sorted({a for o in out for a in o[2] if base<=a<base+0x10000000})
t=subprocess.run(['addr2line','-aCfie',B]+[hex(a-base-1) for a in A],capture_output=True,text=True).stdout.split('\n')
N={}; cur=None
for l in t:
    if l.startswith('0x'): cur=int(l,16)+base+1; N[cur]=[]; continue
    if cur is None or not l: continue
    N[cur].append(l)
F={}
for a,v in N.items():
    r=[]
    for f,w in zip(v[::2],v[1::2]):
        w=w.split(' ')[0]
        if '/usr/include' in w or '/bits/' in w or '??' in w or 'n3dssim.cpp' in w: continue
        r.append(re.sub(r'\(.*','',f)[-40:]+'@'+'/'.join(w.split('/')[-1:]))
    F[a]=r
T=collections.OrderedDict()
for b,c,f in out:
    k=' < '.join(sum((F.get(a,[]) for a in f),[])[:D]); x=T.setdefault(k,[0,0]); x[0]+=b; x[1]+=c
for k,x in sorted(T.items(),key=lambda x:-x[1][1]): print('%8d %4d  %s'%(x[0],x[1],k))
