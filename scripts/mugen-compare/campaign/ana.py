import re,glob,collections,sys
info={l.split('|')[0]:l.strip().split('|') for l in open('camp/done.txt')}
big=collections.Counter()
for f in sorted(info):
    t=open('camp/%s.txt'%f,errors='replace').read().splitlines()
    i=info[f]; out=[]
    if i[5]!='exit 0': out.append('EXIT '+i[5])
    phase=None; st=0; prev=None; stuck={}; lastlife=None; lifet=0; maxh=maxe=0; ko=None
    for l in t:
        if l.startswith('BIG'): big[int(l.split()[1].strip(':'))]+=1; continue
        if not l.startswith('frame') or ': eval' not in l: continue
        n=int(l[6:l.index(':')]); v=dict(re.findall(r'\[([^\]]+)\] = (-?\d+)',l)); v={k:int(x) for k,x in v.items()}
        if 'power' not in v: continue
        k=(v['roundstate'],v['roundno'])
        if k!=phase:
            if phase:
                d=n-st; lim={0:200,1:1500,2:7000,3:450,4:900}[phase[0]] if phase[0] in (0,1,2,3,4) else 0
                if d>lim: out.append('rs%d r%d %d ticks to frame %d: P1 %d (anim %d t %d ctrl %d) P2 %d (anim %d t %d ctrl %d)'%(phase[0],phase[1],d,n,prev['stateno'],prev['anim'],prev['time'],prev['ctrl'],prev['enemy,stateno'],prev['enemy,anim'],prev['enemy,time'],prev['enemy,ctrl']))
            phase=k; st=n; lifet=n
        life=(v['life'],v['enemy,life'])
        if life!=lastlife: 
            if phase[0]==2 and n-lifet>1500: out.append('no life lost for %d ticks to frame %d'%(n-lifet,n))
            lastlife=life; lifet=n
        for a,b,c in (('stateno','time','P1'),('enemy,stateno','enemy,time','P2')):
            if phase[0]==2 and v[b]>=900 and v[a] not in (0,) and (c,v[a]) not in stuck: stuck[c,v[a]]=n; out.append('%s %s over 900 ticks in state %d, anim %d, at frame %d (other in %d)'%(c,i[1] if c=='P1' else i[2],v[a],v['anim' if c=='P1' else 'enemy,anim'],n,v['enemy,stateno' if c=='P1' else 'stateno']))
        for a,c in (('pos x','P1'),('enemy,pos x','P2')):
            if abs(v[a])>2000 and (c,'far') not in stuck and phase[0]==2: stuck[c,'far']=1; out.append('%s pos x %d frame %d st %d'%(c,v[a],n,v['stateno' if c=='P1' else 'enemy,stateno']))
        maxh=max(maxh,v['numhelper']); maxe=max(maxe,v['numexplod']); prev=v
    if prev and n-st>({3:450,4:900}.get(phase[0],9999)): out.append('END in rs%d for %d: P1 %d P2 %d'%(phase[0],n-st,prev['stateno'],prev['enemy,stateno']))
    h=[int(x.split()[3]) for x in t if x.startswith('heap frame')]
    msgs=collections.Counter(re.sub(r'\d+','#',l)[:150] for l in t if re.search(r'(?i)error|fail|warn|assert|missing',l) and not l.startswith(('frame','team')))
    print(f,i[1],'/',i[2],'/',i[3],'heap %d-%d MB'%(h[0]//1024,h[-1]//1024) if h else '', 'helpers',maxh,'explods',maxe)
    for o in out: print('    **',o)
    for m,c in msgs.most_common(4): print('    msg x%d %s'%(c,m))
print('BIG',sorted((k,c) for k,c in big.items() if k>700000))
