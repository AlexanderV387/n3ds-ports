# makes each file named in a .def/.cns with other case reachable: a link in the name asked for
import os,re,sys
root=sys.argv[1]
for d,_,fs in os.walk(root):
    for f in fs:
        if not f.lower().endswith('.def'): continue
        t=open(os.path.join(d,f),'rb').read().decode('latin1')
        for m in re.findall(r'(?im)^\s*[\w.]+\s*=\s*"?([^;"\r\n]+)',t):
            n=m.strip().replace('\\','/')
            if not n or len(n)>200: continue
            for base in (d,root+'/data',root):
                cur=base; parts=n.split('/'); ok=True
                for p in parts:
                    q=os.path.join(cur,p)
                    if not os.path.exists(q):
                        if not os.path.isdir(cur): ok=False;break
                        c=[x for x in os.listdir(cur) if x.lower()==p.lower()]
                        if not c: ok=False;break
                        try: os.symlink(c[0],q)
                        except OSError: ok=False;break
                    cur=q
                if ok: break
