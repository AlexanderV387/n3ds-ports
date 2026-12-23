import re,subprocess,sys
S='/tmp/claude-0/s/542574617194/scratchpad'
f=sys.argv[1]; B=0x555555554000
st={}; order=[]; seen0=False
rows=[]
for l in open('%s/fail/%s.txt'%(S,f),errors='replace'):
    if l.startswith('frame 0'): seen0=True
    m=re.match(r'n3dssim: request (\d+) of (\d+) bytes[^:]*:(.*)',l)
    if m: rows.append((int(m[1]),int(m[2]),[int(x,16) for x in m[3].split()],seen0))
ad=sorted({a for r in rows for a in r[2] if B<=a<B+0x10000000})
o=subprocess.run(['addr2line','-Cfse',S+'/sim_camp']+[hex(a-B-1) for a in ad],capture_output=True,text=True).stdout.split('\n')
nm={a:(o[2*i].split('(')[0].split('::')[-1]+'@'+o[2*i+1].split(' ')[0]) for i,a in enumerate(ad)}
for n,s,c,d in rows:
    k=' < '.join(nm[a] for a in c if a in nm)
    k=' < '.join(k.split(' < ')[:6])
    e=st.setdefault((k,d),[0,s,s,n,n]); e[0]+=1; e[1]=min(e[1],s); 
    if s>e[2]: e[2]=s; e[4]=n
out=open('%s/fail/%s.sites'%(S,f),'w')
for (k,d),e in sorted(st.items(),key=lambda x:x[1][3]):
    print('FIGHT' if d else 'load ',e[0],'x',e[1],'-',e[2],'#%d'%e[4],k); out.write('%d\n'%e[4])
