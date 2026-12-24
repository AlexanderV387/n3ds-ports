# walls.py FILE [N]: the blocks between the heap's big free pieces, by who made them (Nth "after the fight")
import re,sys,subprocess,os
S='/tmp/claude-0/s/542574617194/scratchpad/'; B=os.environ.get('BIN',S+'sim_pc'); base=0x555555554000
L=open(S+'camp/m/'+sys.argv[1]+'.txt',errors='replace').read().split('\n')
want=int(sys.argv[2]) if len(sys.argv)>2 else 1; n=0; on=0; out=[]
for l in L:
    if 'n3dssim: heap' in l:
        on='after the fight' in l
        if on: n+=1; on=n==want
        if on: print(l)
    elif on and l.startswith('  '): out.append(l)
    elif on: on=0
A=sorted({int(a,16) for l in out for a in re.findall(r'0x[0-9a-f]+',l) if base<=int(a,16)<base+0x10000000})
r=subprocess.run(['addr2line','-Cfse',B]+[hex(a-base-1) for a in A],capture_output=True,text=True).stdout.split('\n')
N={a:(re.sub(r'\(.*','',r[2*i])[-60:],r[2*i+1]) for i,a in enumerate(A)}
skip=re.compile(r'std::|__gnu|_Rb_tree|operator|^new|allocate|_M_|main|gtest|Run')
for l in out:
    m=re.match(r'    (\d+) bytes:(.*)',l)
    if not m: print(l); continue
    f=[N[int(a,16)] for a in m[2].split() if int(a,16) in N]
    f=[x for x in f if not skip.search(x[0])] or f
    print('     ',m[1],' < '.join('%s@%s'%x for x in f[:6]))
